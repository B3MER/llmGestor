import argparse
import ast
import json
import os
import shutil
import subprocess
import sys
import time

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "common")))
from schema import emit_json, make_result


def find_ruff(abs_path):
    direct = shutil.which("ruff")
    if direct:
        return direct
    exe_cand = os.path.join(os.path.dirname(sys.executable), "ruff")
    if os.path.exists(exe_cand):
        return exe_cand
    cur = os.path.dirname(abs_path)
    while cur and cur != os.path.dirname(cur):
        for venv_name in (".venv", "venv"):
            cand = os.path.join(cur, venv_name, "bin", "ruff")
            if os.path.exists(cand):
                return cand
        if os.path.exists(os.path.join(cur, "Pipfile")) and shutil.which("pipenv"):
            res = subprocess.run(["pipenv", "--venv"], cwd=cur, capture_output=True, text=True)
            if res.returncode == 0 and res.stdout.strip():
                cand = os.path.join(res.stdout.strip(), "bin", "ruff")
                if os.path.exists(cand):
                    return cand
        cur = os.path.dirname(cur)
    return None


def find_project_root(abs_path, explicit_root=None):
    if explicit_root and os.path.isdir(explicit_root):
        return os.path.abspath(explicit_root)
    markers = ("pyproject.toml", "ruff.toml", ".ruff.toml", "Pipfile", "setup.cfg", "setup.py", "manage.py", ".git")
    cur = os.path.dirname(abs_path)
    while cur and cur != os.path.dirname(cur):
        if any(os.path.exists(os.path.join(cur, m)) for m in markers):
            return cur
        cur = os.path.dirname(cur)
    return os.path.dirname(abs_path)


def run_ruff_check(ruff_bin, abs_path, project_root):
    res = subprocess.run([ruff_bin, "check", "--output-format", "json", abs_path], cwd=project_root, capture_output=True, text=True)
    if not res.stdout.strip():
        return []
    try:
        items = json.loads(res.stdout)
    except json.JSONDecodeError:
        return [{"line": 0, "message": res.stdout.strip()}]
    return [
        {
            "line": (item.get("location") or {}).get("row", 0),
            "code": item.get("code", ""),
            "message": f"{item.get('code', '')} {item.get('message', '')}".strip(),
        }
        for item in items
    ]


def find_unused_imports(tree):
    imported = {}
    used = set()
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            for alias in node.names:
                name = alias.asname or alias.name.split(".")[0]
                imported[name] = node.lineno
        elif isinstance(node, ast.ImportFrom):
            for alias in node.names:
                if alias.name == "*":
                    continue
                name = alias.asname or alias.name
                imported[name] = node.lineno
        elif isinstance(node, ast.Name):
            used.add(node.id)
        elif isinstance(node, ast.Attribute) and isinstance(node.value, ast.Name):
            used.add(node.value.id)
    return [
        {"line": line, "symbol": sym, "message": f"Import sin uso: {sym}"}
        for sym, line in sorted(imported.items(), key=lambda item: item[1])
        if sym not in used and not sym.startswith("_")
    ]


def run_tool(file_path, mode="check", root=None):
    t0 = time.perf_counter()
    abs_path = os.path.abspath(file_path)
    if not os.path.exists(abs_path):
        return make_result("ERROR", "python", file_path, "organizador_de_codigo", diagnostics=[{"message": "Archivo no encontrado"}])

    with open(abs_path, "r", encoding="utf-8") as f:
        source = f.read()

    try:
        tree = ast.parse(source, filename=abs_path)
    except SyntaxError as exc:
        dt = int((time.perf_counter() - t0) * 1000)
        return make_result(
            "FAIL",
            "python",
            file_path,
            "organizador_de_codigo",
            diagnostics=[{"line": exc.lineno or 0, "message": str(exc.msg)}],
            duration_ms=dt,
        )

    changed = False
    diagnostics = []
    project_root = find_project_root(abs_path, root)
    ruff_bin = find_ruff(abs_path) if mode in ("check", "fix") else None

    if mode == "fix" and ruff_bin:
        before_bytes = source.encode("utf-8")
        subprocess.run([ruff_bin, "check", "--fix", abs_path], cwd=project_root, capture_output=True, text=True)
        subprocess.run([ruff_bin, "format", abs_path], cwd=project_root, capture_output=True, text=True)
        with open(abs_path, "rb") as f:
            changed = f.read() != before_bytes
        with open(abs_path, "r", encoding="utf-8") as f:
            tree = ast.parse(f.read(), filename=abs_path)

    if mode in ("check", "fix"):
        if ruff_bin:
            diagnostics = run_ruff_check(ruff_bin, abs_path, project_root)
            status = "FAIL" if diagnostics else "PASS"
        else:
            diagnostics = [{"message": "ruff no encontrado en PATH ni entorno virtual"}]
            status = "FLOOR_MISSING"
    else:
        diagnostics = find_unused_imports(tree)
        status = "PASS" if not diagnostics else "WARN"

    dt = int((time.perf_counter() - t0) * 1000)
    return make_result(status, "python", file_path, "organizador_de_codigo", diagnostics=diagnostics, changed=changed, duration_ms=dt)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("file")
    parser.add_argument("--mode", choices=["check", "fix", "unused"], default="check")
    parser.add_argument("--root", default=None)
    args = parser.parse_args()
    res = run_tool(args.file, args.mode, args.root)
    emit_json(res)
    sys.exit(1 if res["status"] in ("FAIL", "ERROR") else 0)

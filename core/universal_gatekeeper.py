import argparse
import json
import os
import re
import subprocess
import sys
import time

GESTOR_ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
SCRIPTS_DIR = os.path.join(GESTOR_ROOT, "scripts")
if SCRIPTS_DIR not in sys.path:
    sys.path.insert(0, SCRIPTS_DIR)

import project_resolver

TEST_FILE_RE = re.compile(r"(^|/)(test_[^/]+\.py|[^/]+_test\.py|[^/]+\.(test|spec)\.(ts|tsx|js|jsx))$")
SKIP_MARKER_RE = re.compile(r"^\+.*(@unittest\.skip|pytest\.mark\.skip|\.skip\(|xit\(|xdescribe\()")


def check_test_integrity(repo_root):
    if not repo_root or not os.path.exists(os.path.join(repo_root, ".git")):
        return []
    tampered = []
    status_res = subprocess.run(["git", "status", "--porcelain"], cwd=repo_root, capture_output=True, text=True)
    if status_res.returncode == 0:
        for line in status_res.stdout.splitlines():
            if len(line) < 4:
                continue
            path_part = line[3:].strip().split(" -> ")[-1]
            if TEST_FILE_RE.search(path_part):
                tampered.append({"file": path_part, "reason": f"test_status:{line[:2].strip()}"})

    diff_res = subprocess.run(["git", "diff", "-U0"], cwd=repo_root, capture_output=True, text=True)
    if diff_res.returncode == 0:
        current_file = None
        for line in diff_res.stdout.splitlines():
            if line.startswith("+++ b/"):
                current_file = line[6:].strip()
            elif current_file and TEST_FILE_RE.search(current_file) and SKIP_MARKER_RE.search(line):
                tampered.append({"file": current_file, "reason": "added_skip_marker"})
    return tampered


def resolve_target(target_path, explicit_root=None):
    if explicit_root:
        abs_root = os.path.abspath(explicit_root)
        abs_file = os.path.abspath(os.path.join(abs_root, target_path)) if not os.path.isabs(target_path) else os.path.abspath(target_path)
        return None, abs_root, abs_root, abs_file

    abs_candidate = os.path.abspath(target_path)
    configs = project_resolver.load_all_configs()
    if os.path.exists(abs_candidate):
        match = project_resolver.find_ancestor_root_match(abs_candidate, configs)
        if match:
            proj_name, matched_root, _ = match
            cfg = configs.get(proj_name, {})
            sub_root = matched_root
            for _, sub_info in cfg.get("subprojects", {}).items():
                cand = os.path.abspath(os.path.join(matched_root, sub_info.get("path", "")))
                if abs_candidate == cand or abs_candidate.startswith(cand + os.sep):
                    sub_root = cand
                    break
            return proj_name, matched_root, sub_root, abs_candidate

    for proj_name, cfg in configs.items():
        for root in cfg.get("roots", []):
            cand = os.path.abspath(os.path.join(root, target_path))
            if os.path.exists(cand):
                sub_root = root
                for _, sub_info in cfg.get("subprojects", {}).items():
                    sub_abs = os.path.abspath(os.path.join(root, sub_info.get("path", "")))
                    if cand.startswith(sub_abs + os.sep):
                        sub_root = sub_abs
                        break
                return proj_name, root, sub_root, cand

    return None, os.getcwd(), os.getcwd(), abs_candidate


def run_organizer(abs_file, sub_root, fix_mode):
    mode = "fix" if fix_mode else "check"
    if abs_file.endswith(".py"):
        tool = [sys.executable, os.path.join(GESTOR_ROOT, "tools", "python", "organizador_de_codigo.py"), abs_file, "--mode", mode]
        if sub_root:
            tool.extend(["--root", sub_root])
        return subprocess.run(tool, capture_output=True, text=True)
    if abs_file.endswith((".ts", ".tsx", ".js", ".jsx")):
        tool = ["node", os.path.join(GESTOR_ROOT, "tools", "typescript", "organizador_de_codigo.mjs"), abs_file, "--mode", mode]
        if sub_root:
            tool.extend(["--root", sub_root])
        return subprocess.run(tool, capture_output=True, text=True)
    return None


def run_gatekeeper(target_path, explicit_root=None, fix_mode=False):
    t0 = time.perf_counter()
    proj_name, repo_root, sub_root, abs_file = resolve_target(target_path, explicit_root)

    if not os.path.exists(abs_file):
        print(json.dumps({"status": "ERROR", "file": target_path, "message": f"Archivo no encontrado: {abs_file}"}))
        sys.exit(1)

    tampered = check_test_integrity(repo_root)
    if tampered:
        print(json.dumps({"status": "FAIL_TEST_TAMPERING", "project": proj_name, "file": target_path, "tampered_tests": tampered}, ensure_ascii=False))
        sys.exit(1)

    rel_from_sub = os.path.relpath(abs_file, sub_root).replace("\\", "/")
    org_res = run_organizer(abs_file, sub_root, fix_mode)
    if org_res and org_res.returncode != 0:
        print(json.dumps({"status": "FAIL", "project": proj_name, "file": rel_from_sub, "organizer": org_res.stdout.strip() or org_res.stderr.strip()}, ensure_ascii=False))
        sys.exit(1)

    if abs_file.endswith(".py"):
        res = subprocess.run([sys.executable, "-m", "py_compile", abs_file], capture_output=True, text=True)
        dt = int((time.perf_counter() - t0) * 1000)
        if res.returncode == 0:
            print(json.dumps({"status": "PASS", "project": proj_name, "language": "python", "file": rel_from_sub, "error_count": 0, "duration_ms": dt}))
            sys.exit(0)
        errors = [l.strip() for l in res.stderr.splitlines() if l.strip()]
        print(json.dumps({"status": "FAIL", "project": proj_name, "language": "python", "file": rel_from_sub, "error_count": len(errors), "errors": errors, "duration_ms": dt}, indent=2))
        sys.exit(1)

    if abs_file.endswith((".ts", ".tsx", ".js", ".jsx")):
        tsconfig = os.path.join(sub_root, "tsconfig.json")
        if not os.path.exists(tsconfig):
            print(json.dumps({"status": "ERROR", "project": proj_name, "file": rel_from_sub, "message": f"tsconfig.json no encontrado en {sub_root}"}))
            sys.exit(1)
        local_tsc = os.path.join(sub_root, "node_modules", ".bin", "tsc")
        tsc_bin = local_tsc if os.path.exists(local_tsc) else "tsc"
        res = subprocess.run([tsc_bin, "--noEmit"], cwd=sub_root, capture_output=True, text=True)
        dt = int((time.perf_counter() - t0) * 1000)
        all_lines = res.stdout.splitlines() + res.stderr.splitlines()
        prefix_re = re.compile(rf"^{re.escape(rel_from_sub)}(\(\d+,\d+\)|:\d+:\d+):")
        matching = [l.strip() for l in all_lines if prefix_re.match(l.strip())]
        if matching:
            print(json.dumps({"status": "FAIL", "project": proj_name, "language": "typescript", "file": rel_from_sub, "error_count": len(matching), "errors": matching, "duration_ms": dt}, indent=2))
            sys.exit(1)
        if res.returncode != 0 and not matching:
            other_errors = [l.strip() for l in all_lines if "error TS" in l]
            if not other_errors:
                print(json.dumps({"status": "FAIL", "project": proj_name, "language": "typescript", "file": rel_from_sub, "error_count": 1, "errors": [l.strip() for l in all_lines if l.strip()][:5], "duration_ms": dt}, indent=2))
                sys.exit(1)
        print(json.dumps({"status": "PASS", "project": proj_name, "language": "typescript", "file": rel_from_sub, "error_count": 0, "duration_ms": dt}))
        sys.exit(0)

    print(json.dumps({"status": "ERROR", "project": proj_name, "file": target_path, "message": "Extension no soportada por gatekeeper"}))
    sys.exit(1)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("target")
    parser.add_argument("root", nargs="?", default=None)
    parser.add_argument("--fix", action="store_true")
    args = parser.parse_args()
    run_gatekeeper(args.target, args.root, fix_mode=args.fix)

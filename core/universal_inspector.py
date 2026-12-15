import json
import os
import subprocess
import sys

GESTOR_ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
SCRIPTS_DIR = os.path.join(GESTOR_ROOT, "scripts")
if SCRIPTS_DIR not in sys.path:
    sys.path.insert(0, SCRIPTS_DIR)

import project_resolver


def resolve_path_and_root(target_path, explicit_root=None):
    if explicit_root:
        abs_root = os.path.abspath(explicit_root)
        abs_file = os.path.abspath(os.path.join(abs_root, target_path)) if not os.path.isabs(target_path) else os.path.abspath(target_path)
        return os.path.relpath(abs_file, abs_root), abs_root, abs_file

    abs_candidate = os.path.abspath(target_path)
    configs = project_resolver.load_all_configs()
    match = project_resolver.find_ancestor_root_match(abs_candidate, configs)
    if match:
        _, matched_root, _ = match
        return os.path.relpath(abs_candidate, matched_root), matched_root, abs_candidate

    for _, cfg in configs.items():
        for root in cfg.get("roots", []):
            cand = os.path.abspath(os.path.join(root, target_path))
            if os.path.exists(cand):
                return os.path.relpath(cand, root), root, cand

    return target_path, os.getcwd(), abs_candidate


def inspect_file(target_path, explicit_root=None):
    rel_path, repo_root, full_path = resolve_path_and_root(target_path, explicit_root)
    if not os.path.exists(full_path):
        print(json.dumps({"error": f"File not found: {full_path}"}))
        sys.exit(1)

    status_res = subprocess.run(["git", "status", "--porcelain", rel_path], cwd=repo_root, capture_output=True, text=True)
    is_untracked = status_res.returncode == 0 and status_res.stdout.lstrip().startswith("??")

    if is_untracked:
        with open(full_path, "r", encoding="utf-8", errors="ignore") as f:
            lines = [l.strip() for l in f.read().splitlines() if l.strip()]
        print(json.dumps({"file": rel_path, "diff_present": True, "untracked": True, "lines_added": len(lines), "lines_removed": 0, "summary": lines[:5]}, indent=2))
        return

    res = subprocess.run(["git", "diff", rel_path], cwd=repo_root, capture_output=True, text=True)
    if res.returncode != 0:
        print(json.dumps({"error": res.stderr.strip() or "git diff failed"}))
        sys.exit(1)

    diff_lines = res.stdout.splitlines()
    added = [l[1:].strip() for l in diff_lines if l.startswith("+") and not l.startswith("+++")]
    removed = [l[1:].strip() for l in diff_lines if l.startswith("-") and not l.startswith("---")]

    print(json.dumps({
        "file": rel_path,
        "diff_present": len(diff_lines) > 0,
        "lines_added": len(added),
        "lines_removed": len(removed),
        "summary": added[:5] if added else [],
    }, indent=2))


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print(json.dumps({"error": "Uso: python3 universal_inspector.py <ruta_archivo> [raiz_proyecto]"}))
        sys.exit(1)
    inspect_file(sys.argv[1], sys.argv[2] if len(sys.argv) > 2 else None)

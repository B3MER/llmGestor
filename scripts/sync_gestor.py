import argparse
import os
import re
import subprocess
import sys
from typing import Dict, List, Set

GESTOR_ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
LOG_ENTRY_PATTERN = re.compile(r"(?=^### \[)", re.MULTILINE)


def run_git(args: List[str]) -> subprocess.CompletedProcess[str]:
    return subprocess.run(["git", *args], cwd=GESTOR_ROOT, capture_output=True, text=True)


def list_colliding_untracked_files(remote_ref: str) -> List[str]:
    untracked_res = run_git(["ls-files", "--others", "--exclude-standard"])
    if untracked_res.returncode != 0 or not untracked_res.stdout.strip():
        return []
    untracked = {line.strip() for line in untracked_res.stdout.splitlines() if line.strip()}

    remote_tree_res = run_git(["ls-tree", "-r", "--name-only", remote_ref])
    if remote_tree_res.returncode != 0 or not remote_tree_res.stdout.strip():
        return []
    remote_files: Set[str] = {line.strip() for line in remote_tree_res.stdout.splitlines() if line.strip()}

    return sorted(untracked.intersection(remote_files))


def extract_log_sections(content: str) -> List[str]:
    parts = LOG_ENTRY_PATTERN.split(content.strip())
    return [part.strip() for part in parts if part.strip().startswith("### [")]


def merge_log_markdown(remote_content: str, local_content: str) -> str:
    remote_header = LOG_ENTRY_PATTERN.split(remote_content.strip())[0].strip()
    local_header = LOG_ENTRY_PATTERN.split(local_content.strip())[0].strip()
    header = remote_header or local_header

    merged_sections: List[str] = []
    seen: Set[str] = set()
    for section in extract_log_sections(remote_content) + extract_log_sections(local_content):
        if section not in seen:
            seen.add(section)
            merged_sections.append(section)

    merged_sections.sort(key=lambda s: s.split("]", 1)[0])
    blocks = [header] + merged_sections if header else merged_sections
    return "\n\n".join(blocks) + "\n"


def restore_colliding_files(saved_files: Dict[str, str]) -> None:
    for rel_path, local_content in saved_files.items():
        abs_path = os.path.join(GESTOR_ROOT, rel_path)
        if not os.path.exists(abs_path):
            os.makedirs(os.path.dirname(abs_path), exist_ok=True)
            with open(abs_path, "w", encoding="utf-8") as f:
                f.write(local_content)
            continue

        with open(abs_path, "r", encoding="utf-8") as f:
            remote_content = f.read()

        if remote_content == local_content:
            continue

        if rel_path.endswith(".log.md"):
            merged = merge_log_markdown(remote_content, local_content)
            with open(abs_path, "w", encoding="utf-8") as f:
                f.write(merged)
        else:
            backup_path = f"{abs_path}.local.bak"
            with open(backup_path, "w", encoding="utf-8") as f:
                f.write(local_content)
            print(f"Conflicto no-log en {rel_path}; copia local guardada en {backup_path}.")


def sync(message: str | None = None, pull_only: bool = False) -> None:
    if not os.path.exists(os.path.join(GESTOR_ROOT, ".git")):
        print("Error: ~/llmGestor no es un repositorio Git inicializado.")
        sys.exit(1)

    fetch = run_git(["fetch", "--all", "--prune"])
    if fetch.returncode != 0:
        print(fetch.stderr.strip())
        sys.exit(fetch.returncode)

    branch_res = run_git(["rev-parse", "--abbrev-ref", "HEAD"])
    branch = branch_res.stdout.strip() or "main"

    remote_branch = run_git(["ls-remote", "--heads", "origin", branch])
    if remote_branch.returncode == 0 and remote_branch.stdout.strip():
        remote_ref = f"origin/{branch}"
        colliding_files = list_colliding_untracked_files(remote_ref)
        saved_files: Dict[str, str] = {}
        for rel_path in colliding_files:
            abs_path = os.path.join(GESTOR_ROOT, rel_path)
            with open(abs_path, "r", encoding="utf-8") as f:
                saved_files[rel_path] = f.read()
            os.remove(abs_path)

        pull = run_git(["pull", "--rebase", "--autostash", "origin", branch])
        if pull.returncode != 0:
            restore_colliding_files(saved_files)
            print(pull.stderr.strip() or pull.stdout.strip())
            sys.exit(pull.returncode)

        if saved_files:
            restore_colliding_files(saved_files)
            print(f"Fusionados {len(saved_files)} archivos sin seguimiento con {remote_ref}.")

    if pull_only:
        print(f"Sync pull completado en rama {branch}.")
        return

    status = run_git(["status", "--porcelain"])
    if status.stdout.strip():
        add = run_git(["add", "-A"])
        if add.returncode != 0:
            print(add.stderr.strip())
            sys.exit(add.returncode)
        commit_msg = message or "chore(llmgestor): sync state and skills"
        commit = run_git(["commit", "-m", commit_msg])
        if commit.returncode != 0:
            print(commit.stderr.strip() or commit.stdout.strip())
            sys.exit(commit.returncode)

    push = run_git(["push", "-u", "origin", branch])
    if push.returncode != 0:
        print(push.stderr.strip() or push.stdout.strip())
        sys.exit(push.returncode)
    print(f"Sync completado en origin/{branch}.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("-m", "--message", default=None)
    parser.add_argument("--pull-only", action="store_true")
    args = parser.parse_args()
    sync(message=args.message, pull_only=args.pull_only)

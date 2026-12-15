import argparse
import os
import subprocess
import sys

GESTOR_ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))


def run_git(args):
    return subprocess.run(["git", *args], cwd=GESTOR_ROOT, capture_output=True, text=True)


def sync(message=None, pull_only=False):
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
        pull = run_git(["pull", "--rebase", "--autostash", "origin", branch])
        if pull.returncode != 0:
            print(pull.stderr.strip() or pull.stdout.strip())
            sys.exit(pull.returncode)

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

import argparse
import glob
import hashlib
import json
import os
import subprocess
import sys
import time
from datetime import datetime

GESTOR_ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
RUNS_DIR = os.path.join(GESTOR_ROOT, "bench", "runs")


def sha256_file(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(65536), b""):
            h.update(chunk)
    return h.hexdigest()


def collect_test_hashes(test_patterns):
    hashes = {}
    for pattern in test_patterns:
        for path in sorted(glob.glob(pattern, recursive=True)):
            if os.path.isfile(path):
                hashes[os.path.abspath(path)] = sha256_file(path)
    return hashes


def collect_ast_metrics(files):
    totals = {"files": 0, "loc_effective": 0, "branches": 0, "complexity_approx": 0, "functions": 0, "imports": 0}
    per_file = {}
    for path in files:
        abs_path = os.path.abspath(path)
        if not os.path.exists(abs_path):
            continue
        if abs_path.endswith(".py"):
            tool = [sys.executable, os.path.join(GESTOR_ROOT, "tools", "python", "ast_metrics.py"), abs_path]
        elif abs_path.endswith((".ts", ".tsx", ".js", ".jsx")):
            tool = ["node", os.path.join(GESTOR_ROOT, "tools", "typescript", "ast_metrics.mjs"), abs_path]
        else:
            continue
        res = subprocess.run(tool, capture_output=True, text=True)
        if res.returncode == 0 and res.stdout.strip():
            data = json.loads(res.stdout.strip())
            per_file[abs_path] = data
            totals["files"] += 1
            for k in ("loc_effective", "branches", "complexity_approx", "functions", "imports"):
                totals[k] += int(data.get(k, 0))
    return totals, per_file


def run_benchmark_cmd(cmd, warmup=1, runs=5):
    if not cmd:
        return None
    for _ in range(max(0, warmup)):
        subprocess.run(cmd, shell=True, capture_output=True, text=True)
    timings = []
    last_code = 0
    for _ in range(max(1, runs)):
        t0 = time.perf_counter()
        res = subprocess.run(cmd, shell=True, capture_output=True, text=True)
        timings.append((time.perf_counter() - t0) * 1000.0)
        last_code = res.returncode
    return {
        "cmd": cmd,
        "runs": len(timings),
        "last_exit_code": last_code,
        "min_ms": round(min(timings), 2),
        "avg_ms": round(sum(timings) / len(timings), 2),
        "max_ms": round(max(timings), 2),
    }


def cmd_snapshot(args):
    os.makedirs(RUNS_DIR, exist_ok=True)
    totals, per_file = collect_ast_metrics(args.files)
    test_hashes = collect_test_hashes(args.tests)
    perf = run_benchmark_cmd(args.cmd, warmup=args.warmup, runs=args.runs)
    payload = {
        "timestamp": datetime.now().isoformat(),
        "label": args.label,
        "code_metrics": totals,
        "files": per_file,
        "test_hashes": test_hashes,
        "performance": perf,
    }
    out_path = args.out or os.path.join(RUNS_DIR, f"{args.label}.json")
    with open(out_path, "w", encoding="utf-8") as f:
        json.dump(payload, f, indent=2, ensure_ascii=False)
    print(json.dumps({"status": "OK", "snapshot": out_path, "code_metrics": totals, "test_count": len(test_hashes), "performance": perf}, ensure_ascii=False))


def cmd_compare(args):
    with open(args.before, "r", encoding="utf-8") as f:
        before = json.load(f)
    with open(args.after, "r", encoding="utf-8") as f:
        after = json.load(f)

    b_tests = before.get("test_hashes", {})
    a_tests = after.get("test_hashes", {})
    tampered = []
    for path, h in b_tests.items():
        if path not in a_tests:
            tampered.append({"file": path, "reason": "deleted"})
        elif a_tests[path] != h:
            tampered.append({"file": path, "reason": "modified"})

    b_code = before.get("code_metrics", {})
    a_code = after.get("code_metrics", {})
    code_delta = {
        k: a_code.get(k, 0) - b_code.get(k, 0)
        for k in ("loc_effective", "branches", "complexity_approx", "functions", "imports")
    }

    perf_delta = None
    b_perf = before.get("performance")
    a_perf = after.get("performance")
    if b_perf and a_perf:
        diff_ms = round(a_perf["avg_ms"] - b_perf["avg_ms"], 2)
        pct = round((diff_ms / b_perf["avg_ms"]) * 100.0, 2) if b_perf["avg_ms"] > 0 else 0.0
        perf_delta = {
            "before_avg_ms": b_perf["avg_ms"],
            "after_avg_ms": a_perf["avg_ms"],
            "delta_ms": diff_ms,
            "delta_pct": pct,
        }

    status = "FAIL_TEST_TAMPERING" if tampered else "PASS"
    if a_perf and a_perf.get("last_exit_code", 0) != 0 and status == "PASS":
        status = "FAIL_CMD"

    print(
        json.dumps(
            {
                "status": status,
                "test_tampering": tampered,
                "code_delta": code_delta,
                "performance_delta": perf_delta,
            },
            ensure_ascii=False,
        )
    )
    sys.exit(0 if status == "PASS" else 1)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    sub = parser.add_subparsers(dest="action", required=True)

    p_snap = sub.add_parser("snapshot")
    p_snap.add_argument("--label", required=True)
    p_snap.add_argument("--files", nargs="*", default=[])
    p_snap.add_argument("--tests", nargs="*", default=[])
    p_snap.add_argument("--cmd", default=None)
    p_snap.add_argument("--warmup", type=int, default=1)
    p_snap.add_argument("--runs", type=int, default=5)
    p_snap.add_argument("--out", default=None)

    p_cmp = sub.add_parser("compare")
    p_cmp.add_argument("--before", required=True)
    p_cmp.add_argument("--after", required=True)

    parsed = parser.parse_args()
    if parsed.action == "snapshot":
        cmd_snapshot(parsed)
    else:
        cmd_compare(parsed)

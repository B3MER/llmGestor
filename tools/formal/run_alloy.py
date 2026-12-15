import json
import os
import shutil
import subprocess
import sys
import time

GESTOR_ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
ALLOY_JAR = os.path.join(GESTOR_ROOT, "tools", "formal", "jars", "org.alloytools.alloy.dist.jar")


def run_alloy(spec_path):
    t0 = time.perf_counter()
    abs_spec = os.path.abspath(spec_path)
    if not os.path.exists(abs_spec):
        return {"status": "ERROR", "tool": "alloy", "message": f"Spec no encontrado: {abs_spec}"}

    java_bin = shutil.which("java")
    if not java_bin or not os.path.exists(ALLOY_JAR):
        missing = [x for x, ok in [("java", bool(java_bin)), (ALLOY_JAR, os.path.exists(ALLOY_JAR))] if not ok]
        return {"status": "FLOOR_MISSING", "tool": "alloy", "spec": spec_path, "missing": missing}

    res = subprocess.run([java_bin, "-jar", ALLOY_JAR, "exec", "-o", "-", abs_spec], capture_output=True, text=True)
    dt = int((time.perf_counter() - t0) * 1000)
    out = (res.stdout or "") + "\n" + (res.stderr or "")
    has_cex = (
        "counterexample" in out.lower()
        or "solution index" in out.lower()
        or ("sat" in out.lower() and "unsat" not in out.lower())
    )
    if res.returncode != 0 or has_cex:
        lines = [l.strip() for l in out.splitlines() if l.strip()][:8]
        return {"status": "COUNTEREXAMPLE" if has_cex else "FAIL", "tool": "alloy", "spec": spec_path, "summary": lines, "duration_ms": dt}
    return {"status": "PASS", "tool": "alloy", "spec": spec_path, "duration_ms": dt}


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print(json.dumps({"status": "ERROR", "message": "Uso: run_alloy.py <spec.als>"}))
        sys.exit(1)
    result = run_alloy(sys.argv[1])
    print(json.dumps(result, ensure_ascii=False))
    sys.exit(0 if result["status"] == "PASS" else 1)

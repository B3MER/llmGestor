import json
import os
import shutil
import subprocess
import sys
import time

GESTOR_ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
TLA_JAR = os.path.join(GESTOR_ROOT, "tools", "formal", "jars", "tla2tools.jar")


def run_tla(spec_path, cfg_path=None):
    t0 = time.perf_counter()
    abs_spec = os.path.abspath(spec_path)
    if not os.path.exists(abs_spec):
        return {"status": "ERROR", "tool": "tla_plus", "message": f"Spec no encontrado: {abs_spec}"}

    java_bin = shutil.which("java")
    if not java_bin or not os.path.exists(TLA_JAR):
        missing = [x for x, ok in [("java", bool(java_bin)), (TLA_JAR, os.path.exists(TLA_JAR))] if not ok]
        return {"status": "FLOOR_MISSING", "tool": "tla_plus", "spec": spec_path, "missing": missing}

    cmd = [java_bin, "-XX:+UseParallelGC", "-cp", TLA_JAR, "tlc2.TLC", "-deadlock", "-cleanup", "-workers", "auto"]
    if cfg_path:
        cmd.extend(["-config", os.path.abspath(cfg_path)])
    cmd.append(abs_spec)

    res = subprocess.run(cmd, cwd=os.path.dirname(abs_spec), capture_output=True, text=True)
    dt = int((time.perf_counter() - t0) * 1000)
    out = (res.stdout or "") + "\n" + (res.stderr or "")
    if res.returncode == 0 and "No error has been found" in out:
        return {"status": "PASS", "tool": "tla_plus", "spec": spec_path, "duration_ms": dt}

    lines = [l.strip() for l in out.splitlines() if l.strip()][-15:]
    status = "COUNTEREXAMPLE" if "Invariant" in out and "violated" in out else "FAIL"
    return {"status": status, "tool": "tla_plus", "spec": spec_path, "summary": lines, "duration_ms": dt}


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print(json.dumps({"status": "ERROR", "message": "Uso: run_tla.py <spec.tla> [spec.cfg]"}))
        sys.exit(1)
    result = run_tla(sys.argv[1], sys.argv[2] if len(sys.argv) > 2 else None)
    print(json.dumps(result, ensure_ascii=False))
    sys.exit(0 if result["status"] == "PASS" else 1)

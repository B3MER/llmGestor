import json
import os
import shutil
import subprocess
import sys
import urllib.request

GESTOR_ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
DEPS_PATH = os.path.join(GESTOR_ROOT, "dependencies.json")


def check_java():
    java_bin = shutil.which("java")
    if not java_bin:
        return False, "Java JDK >= 17 no encontrado en PATH (requerido para TLA+ y Alloy)."
    res = subprocess.run([java_bin, "-version"], capture_output=True, text=True)
    out = (res.stderr or res.stdout).strip().splitlines()
    return True, out[0] if out else "java ok"


def setup(download=False):
    with open(DEPS_PATH, "r", encoding="utf-8") as f:
        deps = json.load(f)

    java_ok, java_info = check_java()
    formal_cfg = deps.get("formal", {})
    status_map = {}

    for key, info in formal_cfg.items():
        jar_rel = info["jar"]
        jar_abs = os.path.join(GESTOR_ROOT, jar_rel)
        os.makedirs(os.path.dirname(jar_abs), exist_ok=True)
        if not os.path.exists(jar_abs) and download:
            urllib.request.urlretrieve(info["url"], jar_abs)
        status_map[key] = {
            "jar": jar_rel,
            "present": os.path.exists(jar_abs),
        }

    overall = "PASS" if java_ok and all(v["present"] for v in status_map.values()) else "FLOOR_MISSING"
    print(json.dumps({"status": overall, "java_ok": java_ok, "java_info": java_info, "tools": status_map}, ensure_ascii=False))
    sys.exit(0 if overall == "PASS" else 1)


if __name__ == "__main__":
    setup(download="--download" in sys.argv)

import json
import os
import shutil
import sys

GESTOR_ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
DEPS_PATH = os.path.join(GESTOR_ROOT, "dependencies.json")

ALLOY_KEYWORDS = {
    "permiso", "permisos", "rol", "roles", "topologia", "canal", "canales",
    "broadcast", "relacion", "relaciones", "contrato", "estructura", "duplicado",
    "suscripcion", "vista", "cliente", "emisor",
}
TLA_KEYWORDS = {
    "concurrencia", "concurrente", "race", "ws", "websocket", "rafaga", "token",
    "refresh", "lock", "409", "retry", "reintento", "orden", "secuencia", "estado",
    "offline", "cola",
}


def select_tools(intention):
    tokens = {t.strip(".,:;()[]{}").lower() for t in (intention or "").split() if t.strip()}
    use_alloy = bool(tokens & ALLOY_KEYWORDS)
    use_tla = bool(tokens & TLA_KEYWORDS)
    if not use_alloy and not use_tla:
        use_alloy = True
        use_tla = True
    selected = []
    if use_alloy:
        selected.append("alloy")
    if use_tla:
        selected.append("tla_plus")
    return selected


def check_runtime(selected):
    with open(DEPS_PATH, "r", encoding="utf-8") as f:
        deps = json.load(f)
    formal_cfg = deps.get("formal", {})
    java_bin = shutil.which("java")
    missing = []
    if not java_bin:
        missing.append("java (>=17)")
    for tool in selected:
        jar_rel = formal_cfg.get(tool, {}).get("jar", "")
        if not jar_rel or not os.path.exists(os.path.join(GESTOR_ROOT, jar_rel)):
            missing.append(jar_rel or tool)
    return missing


if __name__ == "__main__":
    intention = " ".join(sys.argv[1:])
    selected = select_tools(intention)
    missing = check_runtime(selected)
    print(json.dumps({
        "status": "READY" if not missing else "FLOOR_MISSING",
        "selected": selected,
        "missing": missing,
    }, ensure_ascii=False))
    sys.exit(0 if not missing else 1)

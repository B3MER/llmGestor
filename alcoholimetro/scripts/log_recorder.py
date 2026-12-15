import os
import sys
from datetime import datetime

GESTOR_ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
GLOBAL_ROOT = os.path.abspath(os.path.join(GESTOR_ROOT, ".."))
SCRIPTS_DIR = os.path.join(GLOBAL_ROOT, "scripts")
if SCRIPTS_DIR not in sys.path:
    sys.path.insert(0, SCRIPTS_DIR)

from project_resolver import normalize_rel_path

LOGS_DIR = os.path.join(GESTOR_ROOT, "project_logs")


def detect_recurrence(full_log_path, title):
    if not os.path.exists(full_log_path):
        return None
    with open(full_log_path, "r", encoding="utf-8") as f:
        entries = [line for line in f if line.startswith("### [")]
    if len(entries) >= 3:
        return (
            f"💡 [PATRÓN RECURRENTE] `{os.path.basename(full_log_path)}` acumula {len(entries)} intervenciones. "
            f"Evalúa extraer helper en `project_functions/` o registrar regla con `refine_skill.py`."
        )
    return None


def record_log(rel_path, title, zones, changes, reason, status):
    project_name = os.path.basename(GESTOR_ROOT)
    canonical_rel = normalize_rel_path(project_name, rel_path)
    base, _ = os.path.splitext(canonical_rel)
    full_log_path = os.path.join(LOGS_DIR, f"{base}.log.md")
    os.makedirs(os.path.dirname(full_log_path), exist_ok=True)

    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M")
    entry = (
        f"\n### [{timestamp}] — {title}\n"
        f"- **Zonas afectadas**: {zones}\n"
        f"- **Cambio realizado**: {changes}\n"
        f"- **Motivo**: {reason}\n"
        f"- **Estado**: {status}\n"
    )

    is_new = not os.path.exists(full_log_path)
    with open(full_log_path, "a", encoding="utf-8") as f:
        if is_new:
            f.write(f"# Registro de Modificaciones: {os.path.basename(canonical_rel)}\n")
        f.write(entry)

    print(f"Log registrado con éxito en: {full_log_path}")
    warning = detect_recurrence(full_log_path, title)
    if warning:
        print(warning)


if __name__ == "__main__":
    if len(sys.argv) < 7:
        print("Uso: python3 log_recorder.py <ruta_archivo> <titulo> <zonas_afectadas> <cambio_realizado> <motivo> <estado>")
        sys.exit(1)

    record_log(
        rel_path=sys.argv[1],
        title=sys.argv[2],
        zones=sys.argv[3],
        changes=sys.argv[4],
        reason=sys.argv[5],
        status=sys.argv[6],
    )

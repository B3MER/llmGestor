import argparse
import json
import os
import subprocess
import sys

GESTOR_ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
FORMAL_DIR = os.path.dirname(__file__)
if FORMAL_DIR not in sys.path:
    sys.path.insert(0, FORMAL_DIR)

from compile_model import compile_project
from run_alloy import run_alloy
from run_tla import run_tla
from selector import select_tools


def render_mermaid(project, scenarios_data):
    lines = [f"# Diagrama de Escenarios Formales: {project}\n", "```mermaid", "flowchart LR"]
    lines.append('    Backend["Backend (ViewSets / Signals / WS)"]')
    for sc in scenarios_data.get("scenarios", []):
        sid = sc["id"]
        tools = "+".join(sc.get("tools", []))
        lines.append(f'    {sid}["{sc["name"]} ({tools})"]')
        lines.append(f"    Backend --> {sid}")
        for inv in sc.get("invariants", []):
            iid = f"{sid}_{inv}".replace("-", "_")
            lines.append(f'    {iid}["Invariante: {inv}"]')
            lines.append(f"    {sid} --> {iid}")
    lines.append("```")
    return "\n".join(lines) + "\n"


def run_scenarios(project, scenario_id=None, execute=False, write_diagram=False):
    specs_dir = os.path.join(GESTOR_ROOT, project, "specs")
    sc_path = os.path.join(specs_dir, "scenarios.json")
    if not os.path.exists(sc_path):
        print(json.dumps({"status": "ERROR", "message": f"No existe {sc_path}"}))
        sys.exit(1)

    with open(sc_path, "r", encoding="utf-8") as f:
        data = json.load(f)

    if write_diagram:
        diag_path = os.path.join(specs_dir, "flow_diagram.md")
        with open(diag_path, "w", encoding="utf-8") as f:
            f.write(render_mermaid(project, data))

    if execute:
        extract_script = os.path.join(GESTOR_ROOT, project, "scripts", "extract_flow.py")
        if os.path.exists(extract_script):
            subprocess.run([sys.executable, extract_script], capture_output=True, text=True)
        model_json = os.path.join(specs_dir, "flow_model.json")
        if os.path.exists(model_json):
            compile_project(project)

    results = []
    for sc in data.get("scenarios", []):
        if scenario_id and sc["id"] != scenario_id:
            continue
        tools = sc.get("tools") or select_tools(sc.get("description", ""))
        item = {"id": sc["id"], "tools": tools, "checks": []}
        if execute:
            if "alloy" in tools and sc.get("alloy_spec"):
                item["checks"].append(run_alloy(os.path.join(specs_dir, sc["alloy_spec"])))
            if "tla_plus" in tools and sc.get("tla_spec"):
                cfg = os.path.join(specs_dir, sc["tla_cfg"]) if sc.get("tla_cfg") else None
                item["checks"].append(run_tla(os.path.join(specs_dir, sc["tla_spec"]), cfg))
        results.append(item)

    overall = "PLAN_ONLY" if not execute else "PASS"
    for r in results:
        for c in r["checks"]:
            if c["status"] == "FLOOR_MISSING" and overall == "PASS":
                overall = "FLOOR_MISSING"
            elif c["status"] not in ("PASS", "FLOOR_MISSING"):
                overall = "FAIL"
                break

    print(json.dumps({"status": overall, "project": project, "scenarios": results}, ensure_ascii=False))
    sys.exit(0 if overall in ("PASS", "PLAN_ONLY") else 1)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("project")
    parser.add_argument("--id", default=None)
    parser.add_argument("--run", action="store_true")
    parser.add_argument("--diagram", action="store_true")
    args = parser.parse_args()
    run_scenarios(args.project, scenario_id=args.id, execute=args.run, write_diagram=args.diagram)

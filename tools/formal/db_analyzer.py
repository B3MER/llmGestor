import json
import os
import sys

GESTOR_ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
FORMAL_DIR = os.path.dirname(__file__)
if FORMAL_DIR not in sys.path:
    sys.path.insert(0, FORMAL_DIR)

from run_tla import run_tla


def classify_growth(n_low, q_low, n_high, q_high, dup_high):
    if n_high <= n_low or n_high <= 1:
        return "O(1)" if dup_high == 0 else "O(N)"
    delta_n = n_high - n_low
    delta_q = q_high - q_low
    if delta_q <= 0:
        return "O(1)"
    ratio = delta_q / float(delta_n)
    if ratio >= 0.8 and delta_q >= 3:
        if ratio > max(3.0, n_low + 1.0) and delta_q > delta_n * 2:
            return "O(N^2)"
        return "O(N)"
    if delta_q <= 2 and dup_high == 0:
        return "O(log N)"
    return "O(N)" if dup_high > 1 else "O(1)"


def validate_db_ir(model):
    schema_path = os.path.join(FORMAL_DIR, "db_ir_schema.json")
    with open(schema_path, "r", encoding="utf-8") as f:
        schema = json.load(f)
    errors = []
    for k in schema["required_root_keys"]:
        if k not in model:
            errors.append(f"Falta clave raiz '{k}'")
    for idx, ep in enumerate(model.get("endpoints", [])):
        for k in schema["endpoint_required_keys"]:
            if k not in ep:
                errors.append(f"endpoints[{idx}] falta '{k}'")
    return errors


def analyze_db_project(project):
    specs_dir = os.path.join(GESTOR_ROOT, project, "specs")
    model_path = os.path.join(specs_dir, "db_model.json")
    if not os.path.exists(model_path):
        print(json.dumps({"status": "ERROR", "message": f"No existe {model_path}"}))
        sys.exit(1)

    with open(model_path, "r", encoding="utf-8") as f:
        model = json.load(f)

    ir_errors = validate_db_ir(model)
    if ir_errors:
        print(json.dumps({"status": "ERROR", "message": "DB IR invalido", "errors": ir_errors}, ensure_ascii=False))
        sys.exit(1)

    findings = []
    has_non_constant = False
    has_unbounded = False

    for ep in model["endpoints"]:
        growth = classify_growth(
            ep["n_low"],
            ep["queries_low"],
            ep["n_high"],
            ep["queries_high"],
            ep["duplicate_queries_high"],
        )
        ep["growth_class"] = growth
        if growth in ("O(N)", "O(N^2)"):
            has_non_constant = True
        if ep["unbounded_scan"]:
            has_unbounded = True
        if growth != "O(1)" or ep["unbounded_scan"] or ep["duplicate_queries_high"] > 0:
            findings.append({
                "endpoint": ep["name"],
                "url": ep["url"],
                "growth_class": growth,
                "n_low": ep["n_low"],
                "queries_low": ep["queries_low"],
                "n_high": ep["n_high"],
                "queries_high": ep["queries_high"],
                "duplicate_queries_high": ep["duplicate_queries_high"],
                "unbounded_scan": ep["unbounded_scan"],
                "avg_ms": ep["avg_ms"],
                "payload_kb": ep["payload_kb"],
            })

    tla_path = os.path.join(specs_dir, "db_invariants.tla")
    cfg_path = os.path.join(specs_dir, "db_invariants.cfg")
    with open(tla_path, "w", encoding="utf-8") as f:
        f.write("\n".join([
            "---- MODULE db_invariants ----",
            "CONSTANTS HasNonConstantGrowth, HasUnboundedScan",
            "VARIABLES linearFound, unboundedFound",
            "Init == /\\ linearFound = HasNonConstantGrowth /\\ unboundedFound = HasUnboundedScan",
            "Next == UNCHANGED <<linearFound, unboundedFound>>",
            "AllEndpointsConstantTime == linearFound = FALSE",
            "NoUnboundedTableScans == unboundedFound = FALSE",
            "====",
            "",
        ]))
    with open(cfg_path, "w", encoding="utf-8") as f:
        f.write("\n".join([
            "CONSTANTS",
            f"    HasNonConstantGrowth = {'TRUE' if has_non_constant else 'FALSE'}",
            f"    HasUnboundedScan = {'TRUE' if has_unbounded else 'FALSE'}",
            "INIT Init",
            "NEXT Next",
            "INVARIANT AllEndpointsConstantTime",
            "INVARIANT NoUnboundedTableScans",
            "",
        ]))

    tla_res = run_tla(tla_path, cfg_path)
    out_report = os.path.join(specs_dir, "db_report.json")
    report = {
        "status": tla_res["status"],
        "project": project,
        "total_endpoints": len(model["endpoints"]),
        "findings": findings,
        "tla": tla_res,
    }
    with open(out_report, "w", encoding="utf-8") as f:
        json.dump(report, f, indent=2, ensure_ascii=False)

    print(json.dumps(report, ensure_ascii=False))
    sys.exit(0 if tla_res["status"] == "PASS" else 1)


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print(json.dumps({"status": "ERROR", "message": "Uso: db_analyzer.py <proyecto>"}))
        sys.exit(1)
    analyze_db_project(sys.argv[1])

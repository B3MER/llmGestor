import argparse
import json
import os
import sys
from typing import Any


VERIFIER_DIR = os.path.dirname(os.path.abspath(__file__))
if VERIFIER_DIR not in sys.path:
    sys.path.insert(0, VERIFIER_DIR)

from adapters.capability_detector import scan_repository
from adapters.python_ast_adapter import extract_python_ir
from adapters.ts_ast_adapter import extract_ts_ir
from engines.formal_bridge import run_formal_engines
from rules import (
    no_broadcast_amplification,
    no_double_fetch_on_focus,
    no_dual_trigger_echo,
    no_lost_update,
    no_n_plus_one_and_unbounded,
    no_optimistic_drift,
    no_request_race,
    no_silent_offline_drop,
    no_thundering_herd,
    no_transient_param_cascade,
    no_unprotected_listener,
    pre_commit_ws_race,
)
from schema_validator import validate_ir


ALL_RULES = (
    no_double_fetch_on_focus.evaluate,
    no_transient_param_cascade.evaluate,
    no_request_race.evaluate,
    no_unprotected_listener.evaluate,
    no_thundering_herd.evaluate,
    no_optimistic_drift.evaluate,
    no_broadcast_amplification.evaluate,
    no_dual_trigger_echo.evaluate,
    no_silent_offline_drop.evaluate,
    pre_commit_ws_race.evaluate,
    no_lost_update.evaluate,
    no_n_plus_one_and_unbounded.evaluate,
)


def verify_project(project_root: str, run_formal: bool = True) -> dict[str, Any]:
    abs_root = os.path.abspath(project_root)
    if not os.path.isdir(abs_root):
        return {
            "schema_version": "1.1.0",
            "project_root": abs_root,
            "summary": "ERROR",
            "errors": [{"file": abs_root, "line": 0, "message": "Project root directory not found."}],
            "floor_missing": [],
            "capabilities": {
                "has_frontend_lifecycle": False,
                "has_realtime_ws": False,
                "has_backend_orm": False,
            },
            "stats": {},
            "formal_engines": {},
            "findings": [],
        }

    inventory = scan_repository(abs_root)
    py_res = extract_python_ir(abs_root, inventory.py_files)
    ts_res = extract_ts_ir(abs_root, inventory.ts_files)

    errors: list[dict[str, Any]] = []
    errors.extend(py_res["errors"])
    errors.extend(ts_res["errors"])

    floor_missing: list[str] = []
    if ts_res["status"] == "FLOOR_MISSING":
        floor_missing.extend(ts_res["missing"])

    ir: dict[str, Any] = {
        "schema_version": "1.1.0",
        "project_root": abs_root,
        "capabilities": inventory.capabilities,
        "screen_lifecycle": ts_res["screen_lifecycle"],
        "client_resilience": ts_res["client_resilience"],
        "realtime_channels": py_res["realtime_channels"],
        "mutations_and_locks": py_res["mutations_and_locks"],
        "data_queries": py_res["data_queries"],
    }

    ir_errors = validate_ir(ir)
    for err in ir_errors:
        errors.append({"file": "ir_schema.json", "line": 0, "message": err})

    findings: list[dict[str, Any]] = []
    if not ir_errors:
        for rule_fn in ALL_RULES:
            findings.extend(rule_fn(ir))

    formal_results: dict[str, Any] = {}
    if run_formal and not ir_errors:
        formal_results = run_formal_engines(ir)
        for engine_name, engine_res in formal_results.items():
            if engine_res.get("status") == "FLOOR_MISSING":
                for item in engine_res.get("missing", []):
                    floor_missing.append(f"{engine_name}:{item}")
            elif engine_res.get("status") == "ERROR":
                errors.append({
                    "file": engine_name,
                    "line": 0,
                    "message": engine_res.get("message", "Formal engine error"),
                })

    has_formal_fail = any(
        res.get("status") in ("FAIL", "COUNTEREXAMPLE")
        for res in formal_results.values()
    )

    if errors:
        summary = "ERROR"
    elif floor_missing:
        summary = "FLOOR_MISSING"
    elif findings or has_formal_fail:
        summary = "FAIL"
    else:
        summary = "PASS"

    return {
        "schema_version": "1.1.0",
        "project_root": abs_root,
        "summary": summary,
        "capabilities": inventory.capabilities,
        "stats": {
            "python_files": len(inventory.py_files),
            "ts_files": len(inventory.ts_files),
            "screens_analyzed": len(ir["screen_lifecycle"]),
            "realtime_channels": len(ir["realtime_channels"]),
            "mutations_and_locks": len(ir["mutations_and_locks"]),
            "data_queries": len(ir["data_queries"]),
            "findings_count": len(findings),
        },
        "errors": errors,
        "floor_missing": sorted(set(floor_missing)),
        "formal_engines": formal_results,
        "findings": findings,
        "_ir": ir,
    }


def main() -> None:
    parser = argparse.ArgumentParser(description="Agnostic Systems Verifier Orchestrator")
    parser.add_argument("project_root", help="Path to target repository root")
    parser.add_argument("--skip-formal", action="store_true", help="Skip Alloy/TLA+ formal engines")
    parser.add_argument("--emit-ir", help="Optional path to write generated IR JSON")
    args = parser.parse_args()

    report = verify_project(args.project_root, run_formal=not args.skip_formal)
    ir_data = report.pop("_ir", None)

    if args.emit_ir and ir_data is not None:
        with open(args.emit_ir, "w", encoding="utf-8") as f:
            json.dump(ir_data, f, indent=2, ensure_ascii=False)

    print(json.dumps(report, indent=2, ensure_ascii=False))

    if report["summary"] == "PASS":
        sys.exit(0)
    if report["summary"] == "FLOOR_MISSING":
        sys.exit(2)
    sys.exit(1)


if __name__ == "__main__":
    main()

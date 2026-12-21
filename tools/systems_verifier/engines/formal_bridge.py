import json
import os
import sys
import tempfile
from typing import Any


GESTOR_ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", ".."))
FORMAL_DIR = os.path.join(GESTOR_ROOT, "tools", "formal")
if FORMAL_DIR not in sys.path:
    sys.path.insert(0, FORMAL_DIR)

from db_analyzer import classify_growth, validate_db_ir
from rules import no_dual_trigger_echo
from run_alloy import run_alloy
from run_tla import run_tla


def _build_alloy_spec(ir: dict[str, Any]) -> str:
    scopes_by_event: dict[str, set[str]] = {}
    for ch in ir["realtime_channels"]:
        scopes_by_event.setdefault(ch["event"], set()).add(ch["scope"])

    has_dup_broadcast = any(
        "global" in s and "scoped" in s for s in scopes_by_event.values()
    )
    has_unprotected_screen = any(
        not s["focus_guarded_listeners"] for s in ir["screen_lifecycle"]
    )

    lines = [
        "sig Scope {}",
        "one sig Global, Scoped extends Scope {}",
        "sig Event { scopes: set Scope }",
        "sig Screen { focusGuarded: one Int }",
    ]
    if has_dup_broadcast:
        lines.append("one sig ViolatingEvent extends Event {}")
        lines.append("fact { Global in ViolatingEvent.scopes and Scoped in ViolatingEvent.scopes }")
    else:
        lines.append("fact { all e: Event | not (Global in e.scopes and Scoped in e.scopes) }")

    if has_unprotected_screen:
        lines.append("one sig UnprotectedScreen extends Screen {}")
        lines.append("fact { UnprotectedScreen.focusGuarded = 0 }")
    else:
        lines.append("fact { all s: Screen | s.focusGuarded = 1 }")

    lines.extend([
        "assert NoDuplicateBroadcast {",
        "    all e: Event | not (Global in e.scopes and Scoped in e.scopes)",
        "}",
        "assert NoUnprotectedMountedScreen {",
        "    all s: Screen | s.focusGuarded = 1",
        "}",
        "check NoDuplicateBroadcast for 4",
        "check NoUnprotectedMountedScreen for 4",
    ])
    return "\n".join(lines) + "\n"


def _build_tla_spec(ir: dict[str, Any]) -> tuple[str, str]:
    has_dual_echo = bool(no_dual_trigger_echo.evaluate(ir))

    has_silent_offline = any(
        not mut["has_offline_fallback"]
        for screen in ir["screen_lifecycle"]
        for mut in screen["offline_mutations"]
    )

    has_pre_commit = any(
        not ch["in_on_commit"]
        for ch in ir["realtime_channels"]
    )

    tla = "\n".join([
        "---- MODULE systems_invariants ----",
        "CONSTANTS DualEchoFound, SilentOfflineFound, PreCommitWsFound",
        "VARIABLES dualEcho, silentOffline, preCommitWs",
        "Init == /\\ dualEcho = DualEchoFound /\\ silentOffline = SilentOfflineFound /\\ preCommitWs = PreCommitWsFound",
        "Next == UNCHANGED <<dualEcho, silentOffline, preCommitWs>>",
        "NoDualTriggerEcho == dualEcho = FALSE",
        "OfflineNeverDropped == silentOffline = FALSE",
        "PostCommitBroadcast == preCommitWs = FALSE",
        "====",
        "",
    ])
    cfg = "\n".join([
        "CONSTANTS",
        f"    DualEchoFound = {'TRUE' if has_dual_echo else 'FALSE'}",
        f"    SilentOfflineFound = {'TRUE' if has_silent_offline else 'FALSE'}",
        f"    PreCommitWsFound = {'TRUE' if has_pre_commit else 'FALSE'}",
        "INIT Init",
        "NEXT Next",
        "INVARIANT NoDualTriggerEcho",
        "INVARIANT OfflineNeverDropped",
        "INVARIANT PostCommitBroadcast",
        "",
    ])
    return tla, cfg


def _synthesize_db_model(ir: dict[str, Any]) -> dict[str, Any]:
    endpoints = [
        {
            "name": dq["endpoint"],
            "url": dq["endpoint"],
            "status_code": 200,
            "n_low": 0,
            "queries_low": 0,
            "n_high": 0,
            "queries_high": 0,
            "duplicate_queries_high": 0,
            "unbounded_scan": not dq["has_pagination"] and not dq.get("is_aggregate_summary", False),
            "avg_ms": 0.0,
            "payload_kb": 0.0,
        }
        for dq in ir["data_queries"]
    ]
    return {
        "project": os.path.basename(ir["project_root"]) or "project",
        "endpoints": endpoints,
    }


def _run_db_model_check(ir: dict[str, Any], tmp_dir: str) -> dict[str, Any]:
    if not ir["capabilities"]["has_backend_orm"]:
        return {"status": "SKIPPED_NOT_APPLICABLE", "tool": "db_analyzer"}

    candidate = os.path.join(ir["project_root"], "db_model.json")
    if os.path.exists(candidate):
        try:
            with open(candidate, "r", encoding="utf-8") as f:
                model = json.load(f)
        except (OSError, json.JSONDecodeError) as exc:
            return {"status": "ERROR", "tool": "db_analyzer", "message": str(exc)}
    else:
        model = _synthesize_db_model(ir)
        candidate = os.path.join(tmp_dir, "db_model.json")
        with open(candidate, "w", encoding="utf-8") as f:
            json.dump(model, f, indent=2, ensure_ascii=False)

    ir_errors = validate_db_ir(model)
    if ir_errors:
        return {"status": "ERROR", "tool": "db_analyzer", "errors": ir_errors}

    findings = []
    for ep in model["endpoints"]:
        growth = classify_growth(
            ep["status_code"],
            ep["n_low"],
            ep["queries_low"],
            ep["n_high"],
            ep["queries_high"],
            ep["duplicate_queries_high"],
        )
        if growth in ("UNPROFILED_HTTP_ERROR", "O(N)", "O(N^2)", "INSUFFICIENT_SAMPLE") or ep["unbounded_scan"]:
            findings.append({
                "endpoint": ep["name"],
                "url": ep["url"],
                "growth_class": growth,
                "unbounded_scan": ep["unbounded_scan"],
            })
    return {
        "status": "PASS" if not findings else "FAIL",
        "tool": "db_analyzer",
        "findings": findings,
    }


def run_formal_engines(ir: dict[str, Any]) -> dict[str, Any]:
    results: dict[str, Any] = {}
    with tempfile.TemporaryDirectory(prefix="sv_formal_") as tmp_dir:
        als_path = os.path.join(tmp_dir, "invariants.als")
        with open(als_path, "w", encoding="utf-8") as f:
            f.write(_build_alloy_spec(ir))
        results["alloy"] = run_alloy(als_path)

        tla_path = os.path.join(tmp_dir, "systems_invariants.tla")
        cfg_path = os.path.join(tmp_dir, "systems_invariants.cfg")
        tla_text, cfg_text = _build_tla_spec(ir)
        with open(tla_path, "w", encoding="utf-8") as f:
            f.write(tla_text)
        with open(cfg_path, "w", encoding="utf-8") as f:
            f.write(cfg_text)
        results["tla_plus"] = run_tla(tla_path, cfg_path)
        results["db_analyzer"] = _run_db_model_check(ir, tmp_dir)

    return results

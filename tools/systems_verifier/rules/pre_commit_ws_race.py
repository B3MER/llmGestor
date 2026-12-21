from typing import Any


def evaluate(ir: dict[str, Any]) -> list[dict[str, Any]]:
    if not (ir["capabilities"]["has_realtime_ws"] and ir["capabilities"]["has_backend_orm"]):
        return []
    findings: list[dict[str, Any]] = []
    for ch in ir["realtime_channels"]:
        if not ch["in_on_commit"]:
            findings.append({
                "rule": "pre_commit_ws_race",
                "severity": "CRITICAL",
                "category": "realtime_ws",
                "location": ch["source"],
                "line": ch.get("line", 0),
                "message": (
                    f"WebSocket event '{ch['event']}' emitted without transaction.on_commit guard."
                ),
            })
    return findings

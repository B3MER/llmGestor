from typing import Any


def evaluate(ir: dict[str, Any]) -> list[dict[str, Any]]:
    if not (ir["capabilities"]["has_realtime_ws"] and ir["capabilities"]["has_frontend_lifecycle"]):
        return []
    findings: list[dict[str, Any]] = []
    for screen in ir["screen_lifecycle"]:
        for mut in screen["offline_mutations"]:
            if not mut["has_offline_fallback"]:
                findings.append({
                    "rule": "no_silent_offline_drop",
                    "severity": "HIGH",
                    "category": "realtime_ws",
                    "location": screen["view"],
                    "line": mut.get("line", 0),
                    "message": (
                        f"Mutation '{mut['resource']}' lacks local invalidation or WebSocket "
                        "offline fallback in onSuccess."
                    ),
                })
    return findings

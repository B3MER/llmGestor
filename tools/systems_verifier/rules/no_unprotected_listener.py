from typing import Any


def evaluate(ir: dict[str, Any]) -> list[dict[str, Any]]:
    if not ir["capabilities"]["has_frontend_lifecycle"]:
        return []
    findings: list[dict[str, Any]] = []
    for screen in ir["screen_lifecycle"]:
        if not screen["focus_guarded_listeners"]:
            unprotected = [
                l for l in screen.get("ws_listeners", [])
                if not l["has_focus_guard"]
            ]
            line = unprotected[0].get("line", 0) if unprotected else 0
            findings.append({
                "rule": "no_unprotected_listener",
                "severity": "HIGH",
                "category": "frontend_lifecycle",
                "location": screen["view"],
                "line": line,
                "message": "View registers event/WS listener without a focus guard.",
            })
    return findings

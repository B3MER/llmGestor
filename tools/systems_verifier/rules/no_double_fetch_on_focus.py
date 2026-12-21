from typing import Any


def evaluate(ir: dict[str, Any]) -> list[dict[str, Any]]:
    if not ir["capabilities"]["has_frontend_lifecycle"]:
        return []
    findings: list[dict[str, Any]] = []
    for screen in ir["screen_lifecycle"]:
        focus_keys = {
            q["resource_key"]
            for q in screen["declarative_queries"]
            if q["enabled_on_focus"]
        }
        for ref in screen["imperative_refetches"]:
            if ref["resource_key"] in focus_keys:
                findings.append({
                    "rule": "no_double_fetch_on_focus",
                    "severity": "HIGH",
                    "category": "frontend_lifecycle",
                    "location": screen["view"],
                    "line": ref.get("line", 0),
                    "message": (
                        f"Resource '{ref['resource_key']}' has both focus-enabled declarative query "
                        f"and imperative {ref['trigger']} refetch."
                    ),
                })
    return findings

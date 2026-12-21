from typing import Any


def evaluate(ir: dict[str, Any]) -> list[dict[str, Any]]:
    if not ir["capabilities"]["has_frontend_lifecycle"]:
        return []
    findings: list[dict[str, Any]] = []
    for screen in ir["screen_lifecycle"]:
        for mut in screen["form_mutations"]:
            if mut["method"].upper() == "PATCH" and not mut["uses_dirty_fields"]:
                findings.append({
                    "rule": "no_optimistic_drift",
                    "severity": "MEDIUM",
                    "category": "frontend_lifecycle",
                    "location": screen["view"],
                    "line": mut.get("line", 0),
                    "message": "Partial PATCH mutation does not restrict payload using dirtyFields.",
                })
            if not mut["has_error_rollback"]:
                findings.append({
                    "rule": "no_optimistic_drift",
                    "severity": "HIGH",
                    "category": "frontend_lifecycle",
                    "location": screen["view"],
                    "line": mut.get("line", 0),
                    "message": "Optimistic mutation lacks onError cache rollback.",
                })
    return findings

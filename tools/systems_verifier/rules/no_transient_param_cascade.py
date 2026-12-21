from typing import Any


def evaluate(ir: dict[str, Any]) -> list[dict[str, Any]]:
    if not ir["capabilities"]["has_frontend_lifecycle"]:
        return []
    findings: list[dict[str, Any]] = []
    for screen in ir["screen_lifecycle"]:
        query_deps: set[str] = set()
        for q in screen["declarative_queries"]:
            for dep in q["param_deps"]:
                query_deps.add(dep)
        for eff in screen["param_sync_effects"]:
            if eff["target_var"] in query_deps:
                findings.append({
                    "rule": "no_transient_param_cascade",
                    "severity": "HIGH",
                    "category": "frontend_lifecycle",
                    "location": screen["view"],
                    "line": eff["line"],
                    "message": (
                        f"Effect mutates '{eff['target_var']}' which is a reactive parameter "
                        "dependency of a declarative query."
                    ),
                })
    return findings

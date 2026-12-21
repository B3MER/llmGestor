from typing import Any


def evaluate(ir: dict[str, Any]) -> list[dict[str, Any]]:
    if not ir["capabilities"]["has_frontend_lifecycle"]:
        return []
    findings: list[dict[str, Any]] = []
    for screen in ir["screen_lifecycle"]:
        for q in screen["declarative_queries"]:
            if q["param_deps"] and not q["uses_abort_signal"] and not q["key_covers_params"]:
                findings.append({
                    "rule": "no_request_race",
                    "severity": "MEDIUM",
                    "category": "frontend_lifecycle",
                    "location": screen["view"],
                    "line": q.get("line", 0),
                    "message": (
                        f"Query '{q['resource_key']}' depends on variable params {q['param_deps']} "
                        "without AbortSignal or full queryKey coverage."
                    ),
                })
    return findings

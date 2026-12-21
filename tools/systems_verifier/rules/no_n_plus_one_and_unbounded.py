from typing import Any


def evaluate(ir: dict[str, Any]) -> list[dict[str, Any]]:
    if not ir["capabilities"]["has_backend_orm"]:
        return []
    findings: list[dict[str, Any]] = []
    for dq in ir["data_queries"]:
        if not dq["has_pagination"] and not dq.get("is_aggregate_summary", False):
            findings.append({
                "rule": "no_unbounded_query",
                "severity": "MEDIUM",
                "category": "backend_orm",
                "location": dq["endpoint"],
                "line": 0,
                "message": f"List/queryset endpoint '{dq['endpoint']}' has no pagination configured.",
            })
        if not dq["eager_relations"] and dq.get("uses_relations", True):
            findings.append({
                "rule": "no_n_plus_one",
                "severity": "MEDIUM",
                "category": "backend_orm",
                "location": dq["endpoint"],
                "line": 0,
                "message": (
                    f"List/queryset endpoint '{dq['endpoint']}' declares no eager_relations "
                    "(select_related/prefetch_related)."
                ),
            })
    return findings

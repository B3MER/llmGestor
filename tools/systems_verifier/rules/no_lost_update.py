from typing import Any


def evaluate(ir: dict[str, Any]) -> list[dict[str, Any]]:
    if not ir["capabilities"]["has_backend_orm"]:
        return []
    findings: list[dict[str, Any]] = []
    for mut in ir["mutations_and_locks"]:
        if not mut["uses_row_lock"] and not mut["validates_version"]:
            findings.append({
                "rule": "no_lost_update",
                "severity": "HIGH",
                "category": "backend_orm",
                "location": mut["handler"],
                "line": mut.get("line", 0),
                "message": (
                    f"Mutation handler '{mut['handler']}' lacks both row-level lock "
                    "(select_for_update) and optimistic version validation."
                ),
            })
    return findings

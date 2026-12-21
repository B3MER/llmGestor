from typing import Any


def evaluate(ir: dict[str, Any]) -> list[dict[str, Any]]:
    if not ir["capabilities"]["has_realtime_ws"]:
        return []
    scopes_by_event: dict[str, set[str]] = {}
    channels_by_event: dict[str, list[dict[str, Any]]] = {}
    for ch in ir["realtime_channels"]:
        ev = ch["event"]
        scopes_by_event.setdefault(ev, set()).add(ch["scope"])
        channels_by_event.setdefault(ev, []).append(ch)

    findings: list[dict[str, Any]] = []
    for ev, scopes in scopes_by_event.items():
        if "global" in scopes and "scoped" in scopes:
            sample = channels_by_event[ev][0]
            findings.append({
                "rule": "no_broadcast_amplification",
                "severity": "HIGH",
                "category": "realtime_ws",
                "location": sample["source"],
                "line": sample.get("line", 0),
                "message": (
                    f"Event '{ev}' is emitted on both 'global' and 'scoped' channels, "
                    "causing N+1 broadcast amplification."
                ),
            })
    return findings

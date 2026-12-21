from typing import Any


def _event_matches(backend_event: str, listener_event: str) -> bool:
    if backend_event == listener_event:
        return True
    if ":" in backend_event:
        resource, _, _ = backend_event.partition(":")
        if resource == listener_event:
            return True
    return False


def evaluate(ir: dict[str, Any]) -> list[dict[str, Any]]:
    if not (ir["capabilities"]["has_realtime_ws"] and ir["capabilities"]["has_frontend_lifecycle"]):
        return []
    realtime_channels = ir.get("realtime_channels", [])
    events_by_source: dict[str, list[str]] = {}
    for ch in realtime_channels:
        events_by_source.setdefault(ch["source"], []).append(ch["event"])

    findings: list[dict[str, Any]] = []
    for screen in ir["screen_lifecycle"]:
        target_listeners: dict[str, list[dict[str, Any]]] = {}
        for listener in screen.get("ws_listeners", []):
            for inv in listener.get("invalidates", []):
                target_listeners.setdefault(inv, []).append(listener)
        for target_key, listeners in target_listeners.items():
            if len(listeners) <= 1:
                continue
            events = [l["event"] for l in listeners]
            if realtime_channels:
                same_source_echo = False
                for src_events in events_by_source.values():
                    if len(src_events) < 2:
                        continue
                    matched_listener_events = {
                        ev for ev in events if any(_event_matches(be, ev) for be in src_events)
                    }
                    if len(matched_listener_events) > 1:
                        same_source_echo = True
                        break
                if not same_source_echo:
                    continue
            findings.append({
                "rule": "no_dual_trigger_echo",
                "severity": "MEDIUM",
                "category": "realtime_ws",
                "location": screen["view"],
                "line": listeners[1].get("line", 0),
                "message": (
                    f"Multiple WS listeners ({events}) invalidate the same query '{target_key}' "
                    "in the same view."
                ),
            })
    return findings

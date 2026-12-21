from typing import Any


def evaluate(ir: dict[str, Any]) -> list[dict[str, Any]]:
    if not ir["capabilities"]["has_frontend_lifecycle"]:
        return []
    findings: list[dict[str, Any]] = []
    resilience = ir["client_resilience"]
    if resilience["has_http_refresh_interceptor"] and not resilience["single_flight_refresh"]:
        findings.append({
            "rule": "no_thundering_herd",
            "severity": "HIGH",
            "category": "frontend_lifecycle",
            "location": "client_resilience",
            "line": 0,
            "message": "HTTP 401 refresh interceptor detected without single-flight promise lock.",
        })
    if ir["capabilities"]["has_realtime_ws"] and not resilience["ws_dedup_subscribe"]:
        findings.append({
            "rule": "no_thundering_herd",
            "severity": "MEDIUM",
            "category": "realtime_ws",
            "location": "client_resilience",
            "line": 0,
            "message": "Realtime WS client lacks subscription deduplication on reconnect.",
        })
    return findings

import json
import os
import shutil
import subprocess
from typing import Any


EXTRACT_SCRIPT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "ts_extract.js")


def extract_ts_ir(project_root: str, ts_files: list[str]) -> dict[str, Any]:
    default_resilience = {
        "has_http_refresh_interceptor": False,
        "single_flight_refresh": False,
        "ws_dedup_subscribe": False,
    }
    if not ts_files:
        return {
            "status": "OK",
            "missing": [],
            "screen_lifecycle": [],
            "client_resilience": default_resilience,
            "errors": [],
        }

    node_bin = shutil.which("node")
    if not node_bin:
        return {
            "status": "FLOOR_MISSING",
            "missing": ["node"],
            "screen_lifecycle": [],
            "client_resilience": default_resilience,
            "errors": [],
        }

    payload = json.dumps({
        "project_root": project_root,
        "files": ts_files,
    })

    proc = subprocess.run(
        [node_bin, EXTRACT_SCRIPT],
        input=payload,
        capture_output=True,
        text=True,
    )

    if not proc.stdout.strip():
        return {
            "status": "ERROR",
            "missing": [],
            "screen_lifecycle": [],
            "client_resilience": default_resilience,
            "errors": [{
                "file": "ts_extract.js",
                "line": 0,
                "message": proc.stderr.strip() or f"Node exited with code {proc.returncode}",
            }],
        }

    try:
        data = json.loads(proc.stdout)
    except json.JSONDecodeError as exc:
        return {
            "status": "ERROR",
            "missing": [],
            "screen_lifecycle": [],
            "client_resilience": default_resilience,
            "errors": [{
                "file": "ts_extract.js",
                "line": 0,
                "message": f"Invalid JSON from ts_extract.js: {exc}",
            }],
        }

    return {
        "status": data.get("status", "OK"),
        "missing": data.get("missing", []),
        "screen_lifecycle": data.get("screen_lifecycle", []),
        "client_resilience": data.get("client_resilience", default_resilience),
        "errors": data.get("errors", []),
    }

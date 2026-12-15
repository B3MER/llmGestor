import json


def make_result(status, language, file_path, tool, metrics=None, diagnostics=None, changed=False, duration_ms=0):
    return {
        "status": status,
        "language": language,
        "file": str(file_path),
        "tool": tool,
        "changed": changed,
        "metrics": metrics or {},
        "diagnostics": diagnostics or [],
        "duration_ms": duration_ms,
    }


def emit_json(payload):
    print(json.dumps(payload, ensure_ascii=False))

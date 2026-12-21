import json
import os
import sys
from typing import Any


SCHEMA_PATH = os.path.join(os.path.dirname(os.path.abspath(__file__)), "ir_schema.json")


def _matches_type(value: Any, expected_type: Any) -> bool:
    if isinstance(expected_type, list):
        return any(_matches_type(value, t) for t in expected_type)
    if expected_type == "object":
        return isinstance(value, dict)
    if expected_type == "array":
        return isinstance(value, list)
    if expected_type == "string":
        return isinstance(value, str)
    if expected_type == "boolean":
        return isinstance(value, bool)
    if expected_type == "integer":
        return isinstance(value, int) and not isinstance(value, bool)
    if expected_type == "number":
        return isinstance(value, (int, float)) and not isinstance(value, bool)
    if expected_type == "null":
        return value is None
    return True


def _validate_node(value: Any, schema: dict[str, Any], path: str, errors: list[str]) -> None:
    if "type" in schema and not _matches_type(value, schema["type"]):
        errors.append(f"{path}: expected type {schema['type']}, got {type(value).__name__}")
        return

    if "const" in schema and value != schema["const"]:
        errors.append(f"{path}: expected const {schema['const']!r}, got {value!r}")

    if "enum" in schema and value not in schema["enum"]:
        errors.append(f"{path}: value {value!r} not in enum {schema['enum']!r}")

    if isinstance(value, dict):
        for req_key in schema.get("required", []):
            if req_key not in value:
                errors.append(f"{path}.{req_key}: missing required property")
        props = schema.get("properties", {})
        for key, prop_schema in props.items():
            if key in value:
                _validate_node(value[key], prop_schema, f"{path}.{key}", errors)

    if isinstance(value, list) and "items" in schema:
        item_schema = schema["items"]
        for idx, item in enumerate(value):
            _validate_node(item, item_schema, f"{path}[{idx}]", errors)


def validate_ir(ir_data: dict[str, Any], schema_path: str = SCHEMA_PATH) -> list[str]:
    with open(schema_path, "r", encoding="utf-8") as f:
        schema = json.load(f)
    errors: list[str] = []
    _validate_node(ir_data, schema, "$", errors)
    return errors


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print(json.dumps({"status": "ERROR", "message": "Usage: schema_validator.py <ir.json>"}))
        sys.exit(1)
    target_path = sys.argv[1]
    if not os.path.exists(target_path):
        print(json.dumps({"status": "ERROR", "message": f"File not found: {target_path}"}))
        sys.exit(1)
    with open(target_path, "r", encoding="utf-8") as f:
        data = json.load(f)
    validation_errors = validate_ir(data)
    result = {
        "status": "PASS" if not validation_errors else "FAIL",
        "errors": validation_errors,
    }
    print(json.dumps(result, ensure_ascii=False))
    sys.exit(0 if not validation_errors else 1)

import ast
import os
import sys

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "common")))
from schema import emit_json


def analyze_file(file_path):
    abs_path = os.path.abspath(file_path)
    with open(abs_path, "r", encoding="utf-8") as f:
        source = f.read()

    lines = source.splitlines()
    effective_loc = sum(1 for line in lines if line.strip() and not line.lstrip().startswith("#"))
    tree = ast.parse(source, filename=abs_path)

    branches = 0
    functions = 0
    classes = 0
    imports = 0

    for node in ast.walk(tree):
        if isinstance(node, (ast.If, ast.For, ast.AsyncFor, ast.While, ast.ExceptHandler, ast.With, ast.AsyncWith, ast.IfExp)):
            branches += 1
        elif isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef)):
            functions += 1
        elif isinstance(node, ast.ClassDef):
            classes += 1
        elif isinstance(node, (ast.Import, ast.ImportFrom)):
            imports += 1

    return {
        "file": str(file_path),
        "language": "python",
        "loc_total": len(lines),
        "loc_effective": effective_loc,
        "branches": branches,
        "complexity_approx": branches + 1,
        "functions": functions,
        "classes": classes,
        "imports": imports,
    }


if __name__ == "__main__":
    if len(sys.argv) < 2:
        emit_json({"status": "ERROR", "message": "Uso: ast_metrics.py <file>"})
        sys.exit(1)
    emit_json(analyze_file(sys.argv[1]))

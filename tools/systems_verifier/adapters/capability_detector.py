import os
from dataclasses import dataclass


IGNORED_DIRS = {
    "node_modules",
    ".git",
    "__pycache__",
    ".venv",
    "venv",
    "env",
    ".expo",
    "dist",
    "build",
    ".ruff_cache",
    ".next",
    ".turbo",
    ".gradle",
    "migrations",
    "coverage",
}

ORM_INDICATORS = (
    "django",
    "rest_framework",
    "sqlalchemy",
    "sqlmodel",
    "tortoise",
    "peewee",
    "fastapi",
)

WS_INDICATORS = (
    "WebSocket",
    "channels",
    "group_send",
    "channel_layer",
    "socket.io",
    "onopen",
    "onmessage",
    "emitir_ws",
    "onResource",
    "AsyncWebsocketConsumer",
    "WebsocketConsumer",
)


@dataclass(frozen=True)
class RepoInventory:
    project_root: str
    py_files: list[str]
    ts_files: list[str]
    capabilities: dict[str, bool]


def scan_repository(project_root: str) -> RepoInventory:
    abs_root = os.path.abspath(project_root)
    py_files: list[str] = []
    ts_files: list[str] = []
    has_orm = False
    has_ws = False

    for current_root, dirs, files in os.walk(abs_root):
        dirs[:] = sorted(
            d for d in dirs
            if d not in IGNORED_DIRS and not d.startswith(".")
        )
        rel_dir = os.path.relpath(current_root, abs_root)
        if "android/app/build" in rel_dir or "android/build" in rel_dir or "ios/build" in rel_dir:
            dirs[:] = []
            continue

        for filename in sorted(files):
            full_path = os.path.join(current_root, filename)
            if filename.endswith(".py"):
                py_files.append(full_path)
                if not has_orm or not has_ws:
                    content = _safe_read_head(full_path)
                    if not has_orm and any(ind in content for ind in ORM_INDICATORS):
                        has_orm = True
                    if not has_ws and any(ind in content for ind in WS_INDICATORS):
                        has_ws = True
            elif (filename.endswith(".ts") or filename.endswith(".tsx")) and not filename.endswith(".d.ts"):
                ts_files.append(full_path)
                if not has_ws:
                    content = _safe_read_head(full_path)
                    if any(ind in content for ind in WS_INDICATORS):
                        has_ws = True

    capabilities = {
        "has_frontend_lifecycle": len(ts_files) > 0,
        "has_realtime_ws": has_ws,
        "has_backend_orm": has_orm,
    }
    return RepoInventory(
        project_root=abs_root,
        py_files=py_files,
        ts_files=ts_files,
        capabilities=capabilities,
    )


def _safe_read_head(path: str, limit: int = 16384) -> str:
    try:
        with open(path, "r", encoding="utf-8", errors="ignore") as f:
            return f.read(limit)
    except OSError:
        return ""

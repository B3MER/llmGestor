import json
import os
import sys
import tempfile
from datetime import datetime

GESTOR_ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))


def get_state_path(project):
    return os.path.join(GESTOR_ROOT, project, "session_state.json")


def load_state(project):
    p = get_state_path(project)
    if not os.path.exists(p):
        return {
            "project": project,
            "queue": [],
            "completed": [],
            "active_file": None,
            "locked_files": {},
            "updated_at": datetime.now().isoformat(),
        }
    with open(p, "r", encoding="utf-8") as f:
        return json.load(f)


def save_state(project, state):
    p = get_state_path(project)
    parent = os.path.dirname(p)
    os.makedirs(parent, exist_ok=True)
    state["updated_at"] = datetime.now().isoformat()
    fd, tmp_path = tempfile.mkstemp(dir=parent, prefix=".state_", suffix=".tmp")
    try:
        with os.fdopen(fd, "w", encoding="utf-8") as f:
            json.dump(state, f, indent=2)
        os.replace(tmp_path, p)
    except Exception:
        if os.path.exists(tmp_path):
            os.remove(tmp_path)
        raise


def handle_tracker():
    if len(sys.argv) < 3:
        print(json.dumps({"status": "ERROR", "message": "Uso: python3 session_tracker.py <proyecto> <accion> [args...]"}))
        sys.exit(1)

    project = sys.argv[1]
    action = sys.argv[2]
    state = load_state(project)

    if action == "status":
        print(json.dumps(state, indent=2))
        return

    if action == "init_queue":
        files_str = sys.argv[3] if len(sys.argv) > 3 else ""
        state["queue"] = [f.strip() for f in files_str.split(",") if f.strip()]
        state["completed"] = []
        state["active_file"] = None
        state["locked_files"] = {}
        save_state(project, state)
        print(json.dumps({"status": "OK", "queue_size": len(state["queue"])}))
        return

    if action == "lock":
        target = sys.argv[3]
        agent = sys.argv[4] if len(sys.argv) > 4 else "default_agent"
        if target in state["locked_files"]:
            holder = state["locked_files"][target]["agent"]
            if holder != agent:
                print(json.dumps({"status": "LOCKED", "holder": holder, "message": f"Bloqueado por {holder}"}))
                sys.exit(1)
        state["locked_files"][target] = {"agent": agent, "locked_at": datetime.now().isoformat()}
        state["active_file"] = target
        save_state(project, state)
        print(json.dumps({"status": "OK", "locked": target}))
        return

    if action == "unlock":
        target = sys.argv[3]
        state["locked_files"].pop(target, None)
        if state["active_file"] == target:
            state["active_file"] = None
        save_state(project, state)
        print(json.dumps({"status": "OK", "unlocked": target}))
        return

    if action == "complete":
        target = sys.argv[3]
        if target in state["queue"]:
            state["queue"].remove(target)
        if target not in state["completed"]:
            state["completed"].append(target)
        state["locked_files"].pop(target, None)
        if state["active_file"] == target:
            state["active_file"] = None
        save_state(project, state)
        print(json.dumps({"status": "OK", "completed": target, "remaining_in_queue": len(state["queue"])}))
        return

    if action == "refine":
        target = sys.argv[3]
        agent = sys.argv[4] if len(sys.argv) > 4 else "default_agent"
        if target in state["locked_files"]:
            holder = state["locked_files"][target]["agent"]
            if holder != agent:
                print(json.dumps({"status": "LOCKED", "holder": holder, "message": f"En refinamiento por {holder}"}))
                sys.exit(1)
        state["locked_files"][target] = {"agent": agent, "mode": "refine", "locked_at": datetime.now().isoformat()}
        if "refinements" not in state:
            state["refinements"] = []
        state["refinements"].append({"file": target, "agent": agent, "refined_at": datetime.now().isoformat()})
        save_state(project, state)
        print(json.dumps({"status": "OK", "mode": "refine", "locked": target}))
        return

    if action == "end_refine":
        target = sys.argv[3]
        state["locked_files"].pop(target, None)
        save_state(project, state)
        print(json.dumps({"status": "OK", "mode": "end_refine", "unlocked": target}))
        return

    print(json.dumps({"status": "ERROR", "message": f"Accion desconocida: {action}"}))
    sys.exit(1)


if __name__ == "__main__":
    handle_tracker()

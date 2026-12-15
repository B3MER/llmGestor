import json
import os
import re
import sys

GESTOR_ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))


def safe_id(name):
    return re.sub(r"[^a-zA-Z0-9_]", "_", name)


def compile_alloy(model, out_als):
    mutations = model.get("mutations", [])
    views = model.get("views", [])

    event_sigs = []
    fact_lines = []

    for m in mutations:
        eid = "Ev_" + safe_id(m["name"])
        event_sigs.append(eid)
        if m.get("emits_global"):
            fact_lines.append(f"    {eid} in EventEmitter.emitsOnGlobal")
        if m.get("emits_scoped"):
            fact_lines.append(f"    {eid} in EventEmitter.emitsOnCommission")

    view_sigs = []
    for v in views:
        vid = "View_" + safe_id(v["name"])
        view_sigs.append(vid)
        runtime = "WebClient" if v.get("keeps_tabs_mounted") else "MobileClient"
        guard = "True" if v.get("has_focus_guard") else "False"
        fact_lines.append(f"    {vid}.runtime = {runtime}")
        fact_lines.append(f"    {vid}.hasFocusGuard = {guard}")

    als_lines = [
        "module compiled_topology",
        "",
        "abstract sig Channel {}",
        "one sig GlobalBroadcast extends Channel {}",
        "sig CommissionChannel extends Channel {}",
        "",
        "abstract sig ClientRuntime {",
        "    subscribed: set Channel,",
        "    keepsTabsMounted: one Bool",
        "}",
        "one sig MobileClient, WebClient extends ClientRuntime {}",
        "",
        "abstract sig Bool {}",
        "one sig True, False extends Bool {}",
        "",
        "sig ScreenView {",
        "    runtime: one ClientRuntime,",
        "    hasFocusGuard: one Bool",
        "}",
    ]
    for vs in view_sigs:
        als_lines.append(f"one sig {vs} extends ScreenView {{}}")

    als_lines.extend([
        "",
        "one sig EventEmitter {",
        "    emitsOnGlobal: set DomainEvent,",
        "    emitsOnCommission: set DomainEvent",
        "}",
        "",
        "abstract sig DomainEvent {}",
    ])
    for es in event_sigs:
        als_lines.append(f"one sig {es} extends DomainEvent {{}}")

    als_lines.extend([
        "",
        "fact RuntimeConfig {",
        "    MobileClient.keepsTabsMounted = False",
        "    WebClient.keepsTabsMounted = True",
        "    GlobalBroadcast in WebClient.subscribed",
        "    some cc: CommissionChannel | cc in WebClient.subscribed",
    ])
    als_lines.extend(fact_lines)
    als_lines.extend([
        "}",
        "",
        "pred NoDuplicateBroadcast {",
        "    all e: DomainEvent |",
        "        not (e in EventEmitter.emitsOnGlobal and e in EventEmitter.emitsOnCommission and",
        "             some c: ClientRuntime | GlobalBroadcast in c.subscribed and some cc: CommissionChannel | cc in c.subscribed)",
        "}",
        "",
        "pred NoUnprotectedMountedScreen {",
        "    all s: ScreenView |",
        "        s.runtime.keepsTabsMounted = True implies s.hasFocusGuard = True",
        "}",
        "",
        "assert TopologySafe {",
        "    NoDuplicateBroadcast and NoUnprotectedMountedScreen",
        "}",
        "",
        f"check TopologySafe for {max(5, len(event_sigs) + len(view_sigs) + 2)}",
        "",
    ])

    with open(out_als, "w", encoding="utf-8") as f:
        f.write("\n".join(als_lines))


def compile_tla(model, specs_dir):
    mutations = model.get("mutations", [])
    views = model.get("views", [])
    offline_checks = model.get("offline_mutations", [])

    max_fanout = 1
    fanout_details = []
    for m in mutations:
        emitted = set(m.get("emitted_resources", []))
        for v in views:
            q_counts = {}
            for listener in v.get("listeners", []):
                if listener["resource"] in emitted:
                    for qk in listener.get("invalidates", []):
                        q_counts[qk] = q_counts.get(qk, 0) + 1
            for qk, cnt in q_counts.items():
                if cnt > max_fanout:
                    max_fanout = cnt
                if cnt > 1:
                    fanout_details.append(f"{m['name']}->{v['name']}:{qk}={cnt}")

    all_offline_ok = "TRUE" if all(o.get("has_offline_fallback", False) for o in offline_checks) else "FALSE"

    fanout_tla = "\n".join([
        "---- MODULE concurrency_fanout ----",
        "EXTENDS Naturals",
        "CONSTANTS MaxMutations, MaxFanoutPerMutation",
        "VARIABLES mutations, webGets",
        "Init == /\\ mutations = 0 /\\ webGets = 0",
        "MutateOnline ==",
        "    /\\ mutations < MaxMutations",
        "    /\\ mutations' = mutations + 1",
        "    /\\ webGets' = webGets + MaxFanoutPerMutation",
        "Next == MutateOnline",
        "AtMostOneGetPerMutation == webGets <= mutations",
        "====",
        "",
    ])
    fanout_cfg = "\n".join([
        "CONSTANTS",
        "    MaxMutations = 2",
        f"    MaxFanoutPerMutation = {max_fanout}",
        "INIT Init",
        "NEXT Next",
        "INVARIANT AtMostOneGetPerMutation",
        "",
    ])

    offline_tla = "\n".join([
        "---- MODULE concurrency_offline ----",
        "EXTENDS Naturals",
        "CONSTANTS AllOfflineFallbacksPresent",
        "VARIABLES offlineOk",
        "Init == offlineOk = AllOfflineFallbacksPresent",
        "Next == UNCHANGED offlineOk",
        "OfflineNeverDropped == offlineOk = TRUE",
        "====",
        "",
    ])
    offline_cfg = "\n".join([
        "CONSTANTS",
        f"    AllOfflineFallbacksPresent = {all_offline_ok}",
        "INIT Init",
        "NEXT Next",
        "INVARIANT OfflineNeverDropped",
        "",
    ])

    with open(os.path.join(specs_dir, "concurrency_fanout.tla"), "w", encoding="utf-8") as f:
        f.write(fanout_tla)
    with open(os.path.join(specs_dir, "concurrency_fanout.cfg"), "w", encoding="utf-8") as f:
        f.write(fanout_cfg)
    with open(os.path.join(specs_dir, "concurrency_offline.tla"), "w", encoding="utf-8") as f:
        f.write(offline_tla)
    with open(os.path.join(specs_dir, "concurrency_offline.cfg"), "w", encoding="utf-8") as f:
        f.write(offline_cfg)

    return max_fanout, all_offline_ok == "TRUE", fanout_details


def validate_ir(model):
    schema_path = os.path.join(GESTOR_ROOT, "tools", "formal", "ir_schema.json")
    if not os.path.exists(schema_path):
        return []
    with open(schema_path, "r", encoding="utf-8") as f:
        schema = json.load(f)
    errors = []
    for k in schema.get("required_root_keys", []):
        if k not in model:
            errors.append(f"Falta clave raiz '{k}'")
    for idx, m in enumerate(model.get("mutations", [])):
        for k in schema.get("mutation_required_keys", []):
            if k not in m:
                errors.append(f"mutations[{idx}] falta '{k}'")
    for idx, v in enumerate(model.get("views", [])):
        for k in schema.get("view_required_keys", []):
            if k not in v:
                errors.append(f"views[{idx}] falta '{k}'")
    for idx, o in enumerate(model.get("offline_mutations", [])):
        for k in schema.get("offline_mutation_required_keys", []):
            if k not in o:
                errors.append(f"offline_mutations[{idx}] falta '{k}'")
    return errors


def compile_project(project):
    specs_dir = os.path.join(GESTOR_ROOT, project, "specs")
    model_path = os.path.join(specs_dir, "flow_model.json")
    if not os.path.exists(model_path):
        print(json.dumps({"status": "ERROR", "message": f"No existe {model_path}"}))
        sys.exit(1)

    with open(model_path, "r", encoding="utf-8") as f:
        model = json.load(f)

    ir_errors = validate_ir(model)
    if ir_errors:
        print(json.dumps({"status": "ERROR", "message": "IR invalido", "errors": ir_errors}, ensure_ascii=False))
        sys.exit(1)

    out_als = os.path.join(specs_dir, "topology.als")
    compile_alloy(model, out_als)
    max_fanout, offline_ok, fanout_details = compile_tla(model, specs_dir)

    print(json.dumps({
        "status": "OK",
        "project": project,
        "max_fanout": max_fanout,
        "fanout_details": fanout_details,
        "all_offline_fallbacks_present": offline_ok,
    }, ensure_ascii=False))


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print(json.dumps({"status": "ERROR", "message": "Uso: compile_model.py <proyecto>"}))
        sys.exit(1)
    compile_project(sys.argv[1])

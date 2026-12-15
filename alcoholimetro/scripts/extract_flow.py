import ast
import json
import os
import re
import sys

GESTOR_ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
SCRIPTS_DIR = os.path.join(GESTOR_ROOT, "scripts")
if SCRIPTS_DIR not in sys.path:
    sys.path.insert(0, SCRIPTS_DIR)

import project_resolver


def read_text(path):
    if not os.path.exists(path):
        return ""
    with open(path, "r", encoding="utf-8") as f:
        return f.read()


def discover_router_resources(backend_root):
    viewset_to_resource = {}
    for root, _, files in os.walk(backend_root):
        if "urls.py" not in files:
            continue
        src = read_text(os.path.join(root, "urls.py"))
        try:
            tree = ast.parse(src)
        except SyntaxError:
            continue
        for node in ast.walk(tree):
            if isinstance(node, ast.Call) and isinstance(node.func, ast.Attribute) and node.func.attr == "register":
                if len(node.args) >= 2:
                    raw_route = node.args[0].value if isinstance(node.args[0], ast.Constant) else None
                    vs_name = node.args[1].id if isinstance(node.args[1], ast.Name) else None
                    basename = None
                    for kw in node.keywords:
                        if kw.arg == "basename" and isinstance(kw.value, ast.Constant):
                            basename = kw.value.value
                    res_name = basename or raw_route
                    if vs_name and isinstance(res_name, str):
                        viewset_to_resource[vs_name] = res_name
    return viewset_to_resource


def discover_signals(backend_root):
    model_to_emits = {}
    for root, _, files in os.walk(backend_root):
        if "signals.py" not in files:
            continue
        src = read_text(os.path.join(root, "signals.py"))
        try:
            tree = ast.parse(src)
        except SyntaxError:
            continue

        fn_emits = {}
        for node in tree.body:
            if isinstance(node, ast.FunctionDef):
                emits = []
                for sub in ast.walk(node):
                    if isinstance(sub, ast.Call) and isinstance(sub.func, ast.Name) and sub.func.id == "emitir_ws":
                        if len(sub.args) >= 3 and isinstance(sub.args[2], ast.Constant) and isinstance(sub.args[2].value, str):
                            emits.append(sub.args[2].value)
                fn_emits[node.name] = emits

        for node in tree.body:
            if isinstance(node, ast.FunctionDef) and node.decorator_list:
                senders = []
                for dec in node.decorator_list:
                    if isinstance(dec, ast.Call):
                        for kw in dec.keywords:
                            if kw.arg == "sender" and isinstance(kw.value, ast.Name):
                                senders.append(kw.value.id)
                called_emits = list(fn_emits.get(node.name, []))
                for sub in ast.walk(node):
                    if isinstance(sub, ast.Call) and isinstance(sub.func, ast.Name) and sub.func.id in fn_emits:
                        called_emits.extend(fn_emits[sub.func.id])
                for s in senders:
                    model_to_emits.setdefault(s, [])
                    for e in called_emits:
                        if e not in model_to_emits[s]:
                            model_to_emits[s].append(e)
    return model_to_emits


def infer_model_from_class(cls_node):
    for stmt in cls_node.body:
        if isinstance(stmt, ast.Assign):
            for tgt in stmt.targets:
                if isinstance(tgt, ast.Name) and tgt.id == "model" and isinstance(stmt.value, ast.Name):
                    return stmt.value.id
                if isinstance(tgt, ast.Name) and tgt.id == "queryset":
                    if isinstance(stmt.value, ast.Call) and isinstance(stmt.value.func, ast.Attribute):
                        if isinstance(stmt.value.func.value, ast.Attribute) and isinstance(stmt.value.func.value.value, ast.Name):
                            return stmt.value.func.value.value.id
    return None


def extract_backend_mutations(backend_root):
    viewset_to_resource = discover_router_resources(backend_root)
    model_to_emits = discover_signals(backend_root)
    mutations = []

    for root, _, files in os.walk(backend_root):
        if "viewsets.py" not in files:
            continue
        src = read_text(os.path.join(root, "viewsets.py"))
        try:
            tree = ast.parse(src)
        except SyntaxError:
            continue

        for node in tree.body:
            if not isinstance(node, ast.ClassDef):
                continue
            if node.name not in viewset_to_resource:
                continue
            res_name = viewset_to_resource[node.name]
            model_name = infer_model_from_class(node)

            has_with_ws = any(
                isinstance(d, ast.Call) and isinstance(d.func, ast.Name) and d.func.id == "with_ws"
                for d in node.decorator_list
            )
            emits_global = False
            emits_scoped = has_with_ws
            for sub in ast.walk(node):
                if isinstance(sub, ast.Call) and isinstance(sub.func, ast.Name):
                    if sub.func.id == "emitir_ws_global":
                        emits_global = True
                    elif sub.func.id == "emitir_ws":
                        emits_scoped = True

            emitted = [res_name]
            if model_name and model_name in model_to_emits:
                for se in model_to_emits[model_name]:
                    if se not in emitted:
                        emitted.append(se)

            mutations.append({
                "name": res_name,
                "viewset": node.name,
                "model": model_name,
                "emits_global": emits_global,
                "emits_scoped": emits_scoped,
                "emitted_resources": emitted,
            })

    return mutations


def extract_balanced_block(src, start_idx):
    depth = 0
    for i in range(start_idx, len(src)):
        if src[i] == "{":
            depth += 1
        elif src[i] == "}":
            depth -= 1
            if depth == 0:
                return src[start_idx : i + 1]
    return ""


def extract_frontend_views(frontend_root):
    views_root = os.path.join(frontend_root, "App", "view")
    views = []
    offline_mutations = []

    for root, _, files in os.walk(views_root):
        for fname in sorted(files):
            if not fname.endswith(".tsx"):
                continue
            fpath = os.path.join(root, fname)
            rel_view = os.path.relpath(fpath, views_root).replace("\\", "/")
            src = read_text(fpath)
            is_web = fname.endswith(".web.tsx")

            if "onResource(" in src:
                ws_effects = re.findall(
                    r"useEffect\(\(\)\s*=>\s*\{(.*?registrosService\.onResource.*?)\},\s*\[([^\]]*)\]\)",
                    src,
                    re.S,
                )
                has_focus_guard = any("if (!isFocused) return" in body for body, _ in ws_effects)

                listeners = []
                for body, _ in ws_effects:
                    fn_invalidates = {}
                    for fn_m in re.finditer(r"const\s+(\w+)\s*=\s*\(\)\s*=>\s*\{(.*?)\};", body, re.S):
                        qkeys = re.findall(r"invalidateQueries\(\{\s*queryKey:\s*\[\s*'([^']+)'", fn_m.group(2))
                        fn_invalidates[fn_m.group(1)] = qkeys

                    for on_m in re.finditer(r"onResource\(\s*'([^']+)'\s*,\s*(\w+|\(\)\s*=>\s*\{.*?\})\s*\)", body, re.S):
                        res = on_m.group(1)
                        handler = on_m.group(2).strip()
                        if handler in fn_invalidates:
                            qkeys = fn_invalidates[handler]
                        else:
                            qkeys = re.findall(r"invalidateQueries\(\{\s*queryKey:\s*\[\s*'([^']+)'", handler)
                        listeners.append({"resource": res, "invalidates": qkeys})

                views.append({
                    "name": rel_view,
                    "keeps_tabs_mounted": is_web,
                    "has_focus_guard": has_focus_guard,
                    "listeners": listeners,
                })

            seen_handlers = set()
            for m in re.finditer(r"useMutation\(\s*\{", src):
                mut_block = extract_balanced_block(src, m.end() - 1)
                if "invalidateQueries" not in mut_block and "onSuccess" in mut_block:
                    on_succ = re.search(r"onSuccess\s*:\s*(\([^)]*\)\s*=>\s*\{|\w+)", mut_block)
                    if on_succ:
                        ref = on_succ.group(1).strip()
                        if ref.isidentifier():
                            seen_handlers.add(ref)
                            fn_m = re.search(rf"const\s+{re.escape(ref)}\s*=\s*\([^)]*\)\s*=>\s*\{{", src)
                            if fn_m:
                                fn_body = extract_balanced_block(src, fn_m.end() - 1)
                                offline_mutations.append({
                                    "view": rel_view,
                                    "handler": ref,
                                    "has_offline_fallback": "readyState !== 1" in fn_body,
                                })

            for jsx_m in re.finditer(r"onSuccess=\{\s*(\w+)\s*\}", src):
                ref = jsx_m.group(1).strip()
                if ref in seen_handlers:
                    continue
                seen_handlers.add(ref)
                fn_m = re.search(rf"const\s+{re.escape(ref)}\s*=\s*\([^)]*\)\s*=>\s*\{{", src)
                if fn_m:
                    fn_body = extract_balanced_block(src, fn_m.end() - 1)
                    if "invalidateQueries" in fn_body and "readyState !== 1" not in fn_body:
                        offline_mutations.append({
                            "view": rel_view,
                            "handler": ref,
                            "has_offline_fallback": False,
                        })

    return views, offline_mutations


def main():
    configs = project_resolver.load_all_configs()
    cfg = configs.get("alcoholimetro", {})
    roots = cfg.get("roots", [])
    if not roots:
        print(json.dumps({"status": "ERROR", "message": "No root for alcoholimetro"}))
        sys.exit(1)
    repo_root = roots[0]
    backend_root = os.path.join(repo_root, "backend")
    frontend_root = os.path.join(repo_root, "android-frontend")

    mutations = extract_backend_mutations(backend_root)
    views, offline_mutations = extract_frontend_views(frontend_root)

    out_path = os.path.join(GESTOR_ROOT, "alcoholimetro", "specs", "flow_model.json")
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    with open(out_path, "w", encoding="utf-8") as f:
        json.dump({
            "project": "alcoholimetro",
            "mutations": mutations,
            "views": views,
            "offline_mutations": offline_mutations,
        }, f, indent=2, ensure_ascii=False)

    print(json.dumps({
        "status": "OK",
        "mutations": len(mutations),
        "views": len(views),
        "offline_mutations": len(offline_mutations),
        "output": out_path,
    }, ensure_ascii=False))


if __name__ == "__main__":
    main()

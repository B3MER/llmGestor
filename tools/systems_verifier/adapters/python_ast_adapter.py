import ast
import os
from typing import Any


WS_CALL_NAMES = (
    "emitir_ws",
    "emitir_ws_global",
    "group_send",
    "send_ws",
    "broadcast_ws",
    "emit_ws",
)

HTTP_MUTATION_METHOD_NAMES = {
    "update",
    "partial_update",
    "destroy",
    "patch",
    "put",
    "delete",
}

HOOK_MUTATION_METHOD_NAMES = {
    "perform_update",
    "perform_destroy",
}

VERSION_ATTR_NAMES = {
    "update_at",
    "updated_at",
    "version",
    "etag",
    "if_match",
    "HTTP_409_CONFLICT",
}

RELATIONAL_SERIALIZER_FIELDS = {
    "StringRelatedField",
    "SlugRelatedField",
    "PrimaryKeyRelatedField",
    "HyperlinkedRelatedField",
    "SerializerMethodField",
    "ManyRelatedField",
}

RELATIONAL_MODEL_FIELDS = {
    "ForeignKey",
    "OneToOneField",
    "ManyToManyField",
}

PERSISTENCE_CALL_NAMES = {
    "save",
    "update",
    "create",
    "create_user",
    "get_or_create",
    "update_or_create",
    "bulk_create",
    "bulk_update",
    "delete",
    "soft_delete",
    "perform_update",
    "perform_create",
    "perform_destroy",
    "set",
    "add",
    "remove",
    "clear",
}


def _get_call_name(node: ast.Call) -> str:
    if isinstance(node.func, ast.Name):
        return node.func.id
    if isinstance(node.func, ast.Attribute):
        return node.func.attr
    return ""


def _get_full_attr_name(node: ast.AST) -> str:
    if isinstance(node, ast.Name):
        return node.id
    if isinstance(node, ast.Attribute):
        base = _get_full_attr_name(node.value)
        return f"{base}.{node.attr}" if base else node.attr
    return ""


def _is_ws_emitter_name(name: str) -> bool:
    lower = name.lower()
    return any(lower == w or lower.startswith(w) or lower.endswith(w) for w in WS_CALL_NAMES)


def _is_on_commit_call(node: ast.Call) -> bool:
    return _get_call_name(node) == "on_commit"


def _extract_callback_targets(call_node: ast.Call) -> list[str]:
    targets: list[str] = []
    for arg in call_node.args:
        if isinstance(arg, ast.Name):
            targets.append(arg.id)
        elif isinstance(arg, ast.Attribute) and isinstance(arg.value, ast.Name) and arg.value.id == "self":
            targets.append(f"self.{arg.attr}")
        elif isinstance(arg, ast.Call) and _get_call_name(arg) == "partial" and arg.args:
            first = arg.args[0]
            if isinstance(first, ast.Name):
                targets.append(first.id)
            elif isinstance(first, ast.Attribute) and isinstance(first.value, ast.Name) and first.value.id == "self":
                targets.append(f"self.{first.attr}")
        elif isinstance(arg, ast.Lambda):
            for sub in ast.walk(arg.body):
                if isinstance(sub, ast.Call):
                    if isinstance(sub.func, ast.Name):
                        targets.append(sub.func.id)
                    elif isinstance(sub.func, ast.Attribute) and isinstance(sub.func.value, ast.Name) and sub.func.value.id == "self":
                        targets.append(f"self.{sub.func.attr}")
    return targets


def _extract_ws_event_and_scope(call_node: ast.Call, func_name: str) -> tuple[str, str]:
    str_args: list[str] = []
    for arg in call_node.args:
        if isinstance(arg, ast.Constant) and isinstance(arg.value, str):
            str_args.append(arg.value)
        elif isinstance(arg, ast.Dict):
            for k, v in zip(arg.keys, arg.values):
                if isinstance(k, ast.Constant) and k.value in ("type", "event", "evento"):
                    if isinstance(v, ast.Constant) and isinstance(v.value, str):
                        str_args.append(v.value)
    for kw in call_node.keywords:
        if kw.arg in ("event", "evento", "type", "recurso") and isinstance(kw.value, ast.Constant) and isinstance(kw.value.value, str):
            str_args.append(kw.value.value)

    lower_func = func_name.lower()
    is_global = "global" in lower_func or "broadcast" in lower_func
    if not is_global and str_args:
        first_lower = str_args[0].lower()
        if first_lower in ("global", "broadcast", "all"):
            is_global = True

    scope = "global" if is_global else "scoped"
    if len(str_args) >= 3:
        event = f"{str_args[1]}:{str_args[2]}"
    elif len(str_args) == 2:
        event = f"{str_args[0]}:{str_args[1]}"
    elif len(str_args) == 1:
        event = str_args[0]
    else:
        event = func_name
    return event, scope


def _is_action_mutation(node: ast.FunctionDef | ast.AsyncFunctionDef) -> bool:
    for dec in node.decorator_list:
        if isinstance(dec, ast.Call) and _get_call_name(dec) == "action":
            for kw in dec.keywords:
                if kw.arg == "methods" and isinstance(kw.value, (ast.List, ast.Tuple)):
                    for elt in kw.value.elts:
                        if isinstance(elt, ast.Constant) and isinstance(elt.value, str):
                            if elt.value.lower() in ("patch", "put", "delete", "post"):
                                return True
    return False


def _analyze_mutation_body(
    method_node: ast.FunctionDef | ast.AsyncFunctionDef,
    class_methods: dict[str, ast.FunctionDef | ast.AsyncFunctionDef],
) -> tuple[bool, bool, bool]:
    visited: set[str] = set()
    stack: list[ast.AST] = [method_node]
    uses_lock = False
    validates_ver = False
    has_persistence = False

    while stack:
        current = stack.pop()
        for sub in ast.walk(current):
            if isinstance(sub, ast.Call):
                cname = _get_call_name(sub)
                if cname in ("select_for_update", "with_for_update"):
                    uses_lock = True
                if cname in PERSISTENCE_CALL_NAMES:
                    has_persistence = True
                if isinstance(sub.func, ast.Attribute) and isinstance(sub.func.value, ast.Call):
                    if _get_call_name(sub.func.value) == "super":
                        has_persistence = True
                if isinstance(sub.func, ast.Attribute) and isinstance(sub.func.value, ast.Name) and sub.func.value.id == "self":
                    helper_name = sub.func.attr
                    if helper_name in class_methods and helper_name not in visited:
                        visited.add(helper_name)
                        stack.append(class_methods[helper_name])
            elif isinstance(sub, ast.Attribute) and sub.attr in VERSION_ATTR_NAMES:
                validates_ver = True
            elif isinstance(sub, ast.Name) and sub.id in VERSION_ATTR_NAMES:
                validates_ver = True
            elif isinstance(sub, ast.Constant):
                if sub.value == 409 or (isinstance(sub.value, str) and sub.value in VERSION_ATTR_NAMES):
                    validates_ver = True
    return uses_lock, validates_ver, has_persistence


def _has_orm_python_iteration(list_node: ast.FunctionDef | ast.AsyncFunctionDef | None) -> bool:
    if list_node is None:
        return False
    for sub in ast.walk(list_node):
        if isinstance(sub, (ast.For, ast.comprehension)):
            iter_calls = {_get_call_name(c) for c in ast.walk(sub.iter) if isinstance(c, ast.Call)}
            if iter_calls & {"all", "filter", "exclude", "select_related", "prefetch_related", "get_queryset"}:
                if not (iter_calls & {"values", "values_list"}):
                    return True
    return False


def _detect_aggregate_summary(list_node: ast.FunctionDef | ast.AsyncFunctionDef | None) -> bool:
    if list_node is None:
        return False
    if _has_orm_python_iteration(list_node):
        return False
    uses_list_pagination = False
    uses_many_serializer = False
    uses_aggregate = False
    returns_dict = False

    for sub in ast.walk(list_node):
        if isinstance(sub, ast.Call):
            cname = _get_call_name(sub)
            if cname in ("paginate_queryset", "get_paginated_response"):
                uses_list_pagination = True
            elif cname in ("aggregate", "count", "exists"):
                uses_aggregate = True
            for kw in sub.keywords:
                if kw.arg == "many" and isinstance(kw.value, ast.Constant) and kw.value.value is True:
                    uses_many_serializer = True
        elif isinstance(sub, ast.Return) and sub.value is not None:
            if isinstance(sub.value, ast.Dict):
                returns_dict = True
            elif isinstance(sub.value, ast.Call):
                if any(isinstance(a, ast.Dict) for a in sub.value.args):
                    returns_dict = True
                for kw in sub.value.keywords:
                    if kw.arg == "data" and isinstance(kw.value, ast.Dict):
                        returns_dict = True
    if uses_list_pagination or uses_many_serializer:
        return False
    return uses_aggregate or returns_dict


class _ModuleVisitor(ast.NodeVisitor):
    def __init__(self, rel_path: str, has_global_pagination: bool) -> None:
        self.rel_path = rel_path
        self.has_global_pagination = has_global_pagination
        self.realtime_channels: list[dict[str, Any]] = []
        self.data_queries: list[dict[str, Any]] = []
        self.class_pagination_meta: dict[str, dict[str, Any]] = {}
        self.view_classes: list[dict[str, Any]] = []
        self.class_mutation_meta: dict[str, dict[str, Any]] = {}
        self.model_relations: dict[str, tuple[list[str], bool]] = {}
        self.serializer_relations: dict[str, tuple[list[str], bool]] = {}
        self._class_stack: list[str] = []
        self._func_stack: list[str] = []
        self._on_commit_depth = 0
        self._on_commit_callbacks: set[str] = set()

    def _collect_on_commit_callbacks(self, node: ast.AST) -> None:
        for child in ast.walk(node):
            if isinstance(child, ast.Call) and _is_on_commit_call(child):
                for target in _extract_callback_targets(child):
                    self._on_commit_callbacks.add(target)

    def visit_Module(self, node: ast.Module) -> None:
        self._collect_on_commit_callbacks(node)
        self.generic_visit(node)

    def visit_ClassDef(self, node: ast.ClassDef) -> None:
        self._class_stack.append(node.name)
        is_consumer = node.name.endswith("Consumer")
        if not is_consumer:
            self._inspect_class(node)
        self.generic_visit(node)
        self._class_stack.pop()

    def _inspect_class(self, node: ast.ClassDef) -> None:
        base_names = [_get_full_attr_name(b) for b in node.bases]
        short_bases = [b.split(".")[-1] for b in base_names]

        is_serializer = node.name.endswith("Serializer") or any("Serializer" in b for b in short_bases)
        if is_serializer:
            has_rel = False
            for sub in ast.walk(node):
                if isinstance(sub, ast.Call):
                    cname = _get_call_name(sub)
                    if cname in RELATIONAL_SERIALIZER_FIELDS or cname.endswith("Serializer"):
                        has_rel = True
                        break
                    for kw in sub.keywords:
                        if kw.arg == "source" and isinstance(kw.value, ast.Constant) and isinstance(kw.value.value, str):
                            if "." in kw.value.value:
                                has_rel = True
                                break
                elif isinstance(sub, ast.Assign):
                    for t in sub.targets:
                        if isinstance(t, ast.Name) and t.id == "depth":
                            if isinstance(sub.value, ast.Constant) and isinstance(sub.value.value, int) and sub.value.value > 0:
                                has_rel = True
                                break
            self.serializer_relations[node.name] = (short_bases, has_rel)
            return

        is_model = any(b in ("Model", "Plantilla", "AbstractUser") or b.endswith("Model") for b in short_bases)
        if is_model:
            has_rel = False
            for sub in ast.walk(node):
                if isinstance(sub, ast.Call) and _get_call_name(sub) in RELATIONAL_MODEL_FIELDS:
                    has_rel = True
                    break
            self.model_relations[node.name] = (short_bases, has_rel)
            return

        looks_like_view = any(
            any(suffix in b for suffix in ("ViewSet", "APIView", "View", "Mixin"))
            for b in base_names
        )
        has_queryset = False
        has_list_behavior = False
        explicit_pagination_none = False
        explicit_pagination_set = False
        uses_paginate_queryset = False
        eager_relations: list[str] = []
        serializer_names: list[str] = []
        model_names: list[str] = []

        class_methods: dict[str, ast.FunctionDef | ast.AsyncFunctionDef] = {}
        for item in node.body:
            if isinstance(item, (ast.FunctionDef, ast.AsyncFunctionDef)):
                class_methods[item.name] = item
                if item.name in ("get_queryset", "list"):
                    has_list_behavior = True
            elif isinstance(item, ast.Assign):
                for target in item.targets:
                    if isinstance(target, ast.Name):
                        if target.id == "queryset":
                            has_queryset = True
                            if isinstance(item.value, ast.Call) and isinstance(item.value.func, ast.Attribute):
                                if isinstance(item.value.func.value, ast.Attribute) and isinstance(item.value.func.value.value, ast.Name):
                                    model_names.append(item.value.func.value.value.id)
                        elif target.id == "model" and isinstance(item.value, ast.Name):
                            model_names.append(item.value.id)
                        elif target.id == "serializer_class" and isinstance(item.value, ast.Name):
                            serializer_names.append(item.value.id)
                        elif target.id == "pagination_class":
                            if isinstance(item.value, ast.Constant) and item.value.value is None:
                                explicit_pagination_none = True
                            else:
                                explicit_pagination_set = True

        get_ser_node = class_methods.get("get_serializer_class")
        if get_ser_node is not None:
            for sub in ast.walk(get_ser_node):
                if isinstance(sub, ast.Name) and sub.id.endswith("Serializer"):
                    if sub.id not in serializer_names:
                        serializer_names.append(sub.id)

        has_relation_query_hints = False
        for sub in ast.walk(node):
            if isinstance(sub, ast.Call):
                cname = _get_call_name(sub)
                if cname in ("select_related", "prefetch_related"):
                    has_relation_query_hints = True
                    for arg in sub.args:
                        if isinstance(arg, ast.Constant) and isinstance(arg.value, str):
                            if arg.value not in eager_relations:
                                eager_relations.append(arg.value)
                elif cname == "paginate_queryset":
                    uses_paginate_queryset = True

        self.class_pagination_meta[node.name] = {
            "bases": short_bases,
            "explicit_none": explicit_pagination_none,
            "explicit_set": explicit_pagination_set or uses_paginate_queryset,
        }

        method_locks: dict[str, dict[str, Any]] = {}
        for method_name, method_node in class_methods.items():
            is_http_mut = method_name in HTTP_MUTATION_METHOD_NAMES or _is_action_mutation(method_node)
            is_hook_mut = method_name in HOOK_MUTATION_METHOD_NAMES
            if is_http_mut or is_hook_mut:
                uses_lock, validates_ver, has_persistence = _analyze_mutation_body(method_node, class_methods)
                if not has_persistence:
                    continue
                method_locks[method_name] = {
                    "uses_row_lock": uses_lock,
                    "validates_version": validates_ver,
                    "line": method_node.lineno,
                    "is_http": is_http_mut,
                }

        if looks_like_view or has_queryset:
            self.class_mutation_meta[node.name] = {
                "rel_path": self.rel_path,
                "bases": short_bases,
                "methods": method_locks,
            }

        is_base_mixin = "mixin" in node.name.lower() and not has_queryset and not model_names
        if (looks_like_view or has_queryset) and (has_queryset or has_list_behavior) and not is_base_mixin:
            is_non_list_only = any(
                b.endswith(("CreateAPIView", "DestroyAPIView", "RetrieveAPIView", "UpdateAPIView"))
                for b in base_names
            ) and not any("List" in b or "ViewSet" in b for b in base_names) and "list" not in class_methods
            if not is_non_list_only:
                is_agg = _detect_aggregate_summary(class_methods.get("list") or class_methods.get("get"))
                self.data_queries.append({
                    "endpoint": f"{self.rel_path}:{node.name}",
                    "class_name": node.name,
                    "has_pagination": False,
                    "eager_relations": eager_relations,
                    "is_aggregate_summary": is_agg,
                    "serializer_names": serializer_names,
                    "model_names": model_names,
                    "has_relation_query_hints": has_relation_query_hints,
                })

    def visit_FunctionDef(self, node: ast.FunctionDef) -> None:
        self._visit_func(node)

    def visit_AsyncFunctionDef(self, node: ast.AsyncFunctionDef) -> None:
        self._visit_func(node)

    def _visit_func(self, node: ast.FunctionDef | ast.AsyncFunctionDef) -> None:
        self._func_stack.append(node.name)
        is_consumer = bool(self._class_stack and self._class_stack[-1].endswith("Consumer"))
        is_ws_impl = _is_ws_emitter_name(node.name)
        if not is_consumer and not is_ws_impl:
            was_callback = (
                node.name in self._on_commit_callbacks
                or f"self.{node.name}" in self._on_commit_callbacks
            )
            if was_callback:
                self._on_commit_depth += 1
            self.generic_visit(node)
            if was_callback:
                self._on_commit_depth -= 1
        self._func_stack.pop()

    def visit_Call(self, node: ast.Call) -> None:
        if _is_on_commit_call(node):
            self._on_commit_depth += 1
            self.generic_visit(node)
            self._on_commit_depth -= 1
            return

        func_name = _get_call_name(node)
        if func_name and _is_ws_emitter_name(func_name):
            in_consumer = bool(self._class_stack and self._class_stack[-1].endswith("Consumer"))
            if not in_consumer:
                event, scope = _extract_ws_event_and_scope(node, func_name)
                source_parts = [self.rel_path]
                if self._class_stack:
                    source_parts.append(self._class_stack[-1])
                if self._func_stack:
                    source_parts.append(self._func_stack[-1])
                self.realtime_channels.append({
                    "source": ":".join(source_parts),
                    "event": event,
                    "scope": scope,
                    "in_on_commit": self._on_commit_depth > 0,
                    "line": node.lineno,
                })
        self.generic_visit(node)


def _detect_global_pagination(py_files: list[str]) -> bool:
    for path in py_files:
        if os.path.basename(path) != "settings.py":
            continue
        try:
            with open(path, "r", encoding="utf-8") as f:
                content = f.read()
            if "DEFAULT_PAGINATION_CLASS" in content:
                return True
        except OSError:
            continue
    return False


def _resolve_inherited_pagination(
    class_name: str,
    class_meta: dict[str, dict[str, Any]],
    has_global_pagination: bool,
    visited: set[str] | None = None,
) -> bool:
    if visited is None:
        visited = set()
    if class_name in visited:
        return has_global_pagination
    visited.add(class_name)
    meta = class_meta.get(class_name)
    if not meta:
        return has_global_pagination
    if meta["explicit_none"]:
        return False
    if meta["explicit_set"]:
        return True
    for base in meta["bases"]:
        base_meta = class_meta.get(base)
        if base_meta:
            if base_meta["explicit_none"]:
                return False
            if base_meta["explicit_set"]:
                return True
            if _resolve_inherited_pagination(base, class_meta, False, visited):
                return True
    return has_global_pagination


def _resolve_bool_hierarchy(
    name: str,
    table: dict[str, tuple[list[str], bool]],
    visited: set[str] | None = None,
) -> bool | None:
    if visited is None:
        visited = set()
    if name in visited or name not in table:
        return None
    visited.add(name)
    bases, own_flag = table[name]
    if own_flag:
        return True
    for base in bases:
        res = _resolve_bool_hierarchy(base, table, visited)
        if res is True:
            return True
    return False


def _resolve_method_in_hierarchy(
    class_name: str,
    method_name: str,
    class_mutation_meta: dict[str, dict[str, Any]],
    visited: set[str] | None = None,
) -> dict[str, Any] | None:
    if visited is None:
        visited = set()
    if class_name in visited or class_name not in class_mutation_meta:
        return None
    visited.add(class_name)
    meta = class_mutation_meta[class_name]
    if method_name in meta["methods"]:
        return meta["methods"][method_name]
    for base in meta["bases"]:
        found = _resolve_method_in_hierarchy(base, method_name, class_mutation_meta, visited)
        if found is not None:
            return found
    return None


def extract_python_ir(project_root: str, py_files: list[str]) -> dict[str, Any]:
    realtime_channels: list[dict[str, Any]] = []
    mutations_and_locks: list[dict[str, Any]] = []
    data_queries: list[dict[str, Any]] = []
    errors: list[dict[str, Any]] = []
    class_meta: dict[str, dict[str, Any]] = {}
    class_mutation_meta: dict[str, dict[str, Any]] = {}
    model_relations: dict[str, tuple[list[str], bool]] = {}
    serializer_relations: dict[str, tuple[list[str], bool]] = {}

    has_global_pagination = _detect_global_pagination(py_files)

    for path in py_files:
        rel_path = os.path.relpath(path, project_root)
        try:
            with open(path, "r", encoding="utf-8") as f:
                source = f.read()
            tree = ast.parse(source, filename=path)
        except SyntaxError as exc:
            errors.append({
                "file": rel_path,
                "line": exc.lineno or 0,
                "message": f"Python SyntaxError: {exc.msg}",
            })
            continue
        except OSError as exc:
            errors.append({
                "file": rel_path,
                "line": 0,
                "message": f"Read error: {exc}",
            })
            continue

        visitor = _ModuleVisitor(rel_path, has_global_pagination)
        visitor.visit(tree)
        realtime_channels.extend(visitor.realtime_channels)
        data_queries.extend(visitor.data_queries)
        class_meta.update(visitor.class_pagination_meta)
        class_mutation_meta.update(visitor.class_mutation_meta)
        model_relations.update(visitor.model_relations)
        serializer_relations.update(visitor.serializer_relations)

    for cname, cmeta in class_mutation_meta.items():
        rel_path = cmeta["rel_path"]
        resolved_update = _resolve_method_in_hierarchy(cname, "update", class_mutation_meta)
        resolved_partial = _resolve_method_in_hierarchy(cname, "partial_update", class_mutation_meta)
        resolved_destroy = _resolve_method_in_hierarchy(cname, "destroy", class_mutation_meta)
        has_protected_update = bool(
            (resolved_update and (resolved_update["uses_row_lock"] or resolved_update["validates_version"]))
            or (resolved_partial and (resolved_partial["uses_row_lock"] or resolved_partial["validates_version"]))
        )
        has_protected_destroy = bool(
            resolved_destroy and (resolved_destroy["uses_row_lock"] or resolved_destroy["validates_version"])
        )

        for method_name, m_info in cmeta["methods"].items():
            if not m_info["is_http"]:
                if method_name == "perform_update" and has_protected_update:
                    continue
                if method_name == "perform_destroy" and has_protected_destroy:
                    continue
            mutations_and_locks.append({
                "handler": f"{rel_path}:{cname}.{method_name}",
                "uses_row_lock": m_info["uses_row_lock"],
                "validates_version": m_info["validates_version"],
                "line": m_info["line"],
            })

    for dq in data_queries:
        cname = dq.pop("class_name")
        ser_names = dq.pop("serializer_names")
        mod_names = dq.pop("model_names")
        has_hints = dq.pop("has_relation_query_hints")

        dq["has_pagination"] = _resolve_inherited_pagination(cname, class_meta, has_global_pagination)

        if dq["eager_relations"] or has_hints:
            dq["uses_relations"] = True
        elif dq.get("is_aggregate_summary", False):
            dq["uses_relations"] = False
        else:
            ser_flags = [_resolve_bool_hierarchy(s, serializer_relations) for s in ser_names]
            known_ser_flags = [f for f in ser_flags if f is not None]
            mod_flags = [_resolve_bool_hierarchy(m, model_relations) for m in mod_names]
            known_mod_flags = [f for f in mod_flags if f is not None]

            if any(f is True for f in known_ser_flags):
                dq["uses_relations"] = True
            elif known_ser_flags and all(f is False for f in known_ser_flags):
                dq["uses_relations"] = False
            elif known_mod_flags and all(f is False for f in known_mod_flags):
                dq["uses_relations"] = False
            else:
                dq["uses_relations"] = True

    return {
        "realtime_channels": realtime_channels,
        "mutations_and_locks": mutations_and_locks,
        "data_queries": data_queries,
        "errors": errors,
    }

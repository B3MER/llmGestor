import json
import os
import sys
import time
from collections import Counter

GESTOR_ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
SCRIPTS_DIR = os.path.join(GESTOR_ROOT, "scripts")
if SCRIPTS_DIR not in sys.path:
    sys.path.insert(0, SCRIPTS_DIR)

import project_resolver


def normalize_sql(sql):
    idx = sql.find("FROM ")
    return sql[idx : idx + 120] if idx != -1 else sql[:120]


def discover_api_list_routes():
    from django.urls import URLPattern, URLResolver, get_resolver

    discovered = []
    seen_urls = set()

    def walk(patterns, prefix=""):
        for p in patterns:
            if isinstance(p, URLResolver):
                walk(p.url_patterns, prefix + str(p.pattern))
            elif isinstance(p, URLPattern):
                full = "/" + (prefix + str(p.pattern)).lstrip("/")
                full = full.replace("^", "").replace("$", "")
                if not full.startswith("/api/v1/"):
                    continue
                if "<" in full or "(?P<" in full or "." in full or "schema" in full or "usuarios" in full:
                    continue
                if full in seen_urls:
                    continue
                cb = p.callback
                cls = getattr(cb, "cls", None)
                actions = getattr(cb, "actions", {})
                if cls and "get" in actions:
                    seen_urls.add(full)
                    discovered.append((p.name or full, full, cls))

    walk(get_resolver().url_patterns)
    return discovered


def measure_request(client, url):
    from django.db import connection, reset_queries
    from django.test.utils import CaptureQueriesContext

    reset_queries()
    t0 = time.perf_counter()
    with CaptureQueriesContext(connection) as ctx:
        resp = client.get(url)
    dt_ms = round((time.perf_counter() - t0) * 1000.0, 2)
    queries = ctx.captured_queries
    counts = Counter(normalize_sql(q["sql"]) for q in queries)
    dups = sum(c - 1 for c in counts.values() if c > 1)
    size_kb = round(len(resp.content) / 1024.0, 2)

    n_rows = 0
    try:
        data = resp.json()
        inner = data.get("data", data) if isinstance(data, dict) else data
        if isinstance(inner, dict) and "results" in inner:
            n_rows = len(inner["results"])
        elif isinstance(inner, list):
            n_rows = len(inner)
        elif isinstance(inner, dict):
            n_rows = 1
    except Exception:
        pass

    return resp.status_code, n_rows, len(queries), dups, dt_ms, size_kb


def main():
    configs = project_resolver.load_all_configs()
    cfg = configs.get("alcoholimetro", {})
    roots = cfg.get("roots", [])
    if not roots:
        print(json.dumps({"status": "ERROR", "message": "No root for alcoholimetro"}))
        sys.exit(1)

    backend_root = os.path.join(roots[0], "backend")
    if backend_root not in sys.path:
        sys.path.insert(0, backend_root)
    os.environ.setdefault("DJANGO_SETTINGS_MODULE", "core.settings")

    import django
    django.setup()

    from django.contrib.auth import get_user_model
    from rest_framework.test import APIClient

    admin_user = get_user_model().objects.filter(is_superuser=True, is_active=True).first()
    if not admin_user:
        print(json.dumps({"status": "ERROR", "message": "No active superuser"}))
        sys.exit(1)

    client = APIClient()
    client.force_authenticate(user=admin_user)

    routes = discover_api_list_routes()
    endpoints = []

    for name, url, cls in routes:
        has_paginator = getattr(cls, "pagination_class", None) is not None
        code_low, n_low, q_low, _, _, _ = measure_request(client, f"{url}?page_size=1")
        code_high, n_high, q_high, dup_high, ms_high, kb_high = measure_request(client, f"{url}?page_size=25")
        if code_high == 400:
            from Registros.models import AlcJornada
            j_num = AlcJornada.objects.filter(activo=True).order_by("-jornada_activa", "-jornada").values_list("jornada", flat=True).first()
            if j_num is not None:
                code_low, n_low, q_low, _, _, _ = measure_request(client, f"{url}?jornada={j_num}&page_size=1")
                code_high, n_high, q_high, dup_high, ms_high, kb_high = measure_request(client, f"{url}?jornada={j_num}&page_size=25")

        unbounded = (not has_paginator) and n_high >= 25
        endpoints.append({
            "name": name,
            "url": url,
            "status_code": code_high,
            "n_low": n_low,
            "queries_low": q_low,
            "n_high": n_high,
            "queries_high": q_high,
            "duplicate_queries_high": dup_high,
            "unbounded_scan": unbounded,
            "avg_ms": ms_high,
            "payload_kb": kb_high,
        })

    out_path = os.path.join(GESTOR_ROOT, "alcoholimetro", "specs", "db_model.json")
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    with open(out_path, "w", encoding="utf-8") as f:
        json.dump({"project": "alcoholimetro", "endpoints": endpoints}, f, indent=2, ensure_ascii=False)

    print(json.dumps({"status": "OK", "endpoints": len(endpoints), "output": out_path}, ensure_ascii=False))


if __name__ == "__main__":
    main()

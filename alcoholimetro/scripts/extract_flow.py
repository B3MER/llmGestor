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


def extract_backend_mutations(backend_root):
    viewsets_src = read_text(os.path.join(backend_root, "Registros", "viewsets.py"))
    signals_src = read_text(os.path.join(backend_root, "Registros", "signals.py"))

    signal_models = set()
    for m in re.finditer(r"@receiver\(\[post_save,\s*post_delete\],\s*sender=(\w+)\)", signals_src):
        signal_models.add(m.group(1))

    signal_emits = []
    sync_block = re.search(r"def _sincronizar_avanzada_en_commit.*?(?=\ndef |\Z)", signals_src, re.S)
    if sync_block:
        for em in re.finditer(r'emitir_ws\([^,]+,\s*[^,]+,\s*"([^"]+)"', sync_block.group(0)):
            signal_emits.append(em.group(1))

    resource_map = {
        "AlcJornadaViewSet": ("jornada", "AlcJornada"),
        "AlcUbicacionComisionViewSet": ("jornada-comision", "AlcUbicacionComision"),
        "AlcJornadaPersonalViewSet": ("jornada-personal", "AlcJornadaPersonal"),
        "AlcJornadaPersonalApoyoViewSet": ("jornada-personal-apoyo", "AlcJornadaPersonalApoyo"),
        "AlcIncidenciaViewSet": ("jornada-incidencia", "AlcIncidencia"),
        "AlcIncidenciaTransporteViewSet": ("jornada-incidencia-transporte", "AlcIncidenciaTransporte"),
        "AlcConductorViewSet": ("jornada-conductor", "AlcConductor"),
        "AlcVehiculoCiudadanoViewSet": ("jornada-vehiculo-ciudadano", "AlcVehiculoCiudadano"),
        "AlcPruebaViewSet": ("jornada-prueba", "AlcPrueba"),
        "AlcRemisionViewSet": ("jornada-remision", "AlcRemision"),
        "AlcOntarioViewSet": ("jornada-ontario", "AlcOntario"),
        "AlcDesignadoViewSet": ("jornada-designado", "AlcDesignado"),
    }

    mutations = []
    class_blocks = re.split(r"(?=^class |\n@with_ws)", viewsets_src, flags=re.M)
    for blk in class_blocks:
        cls_match = re.search(r"class\s+(\w+)\(", blk)
        if not cls_match:
            continue
        cls_name = cls_match.group(1)
        if cls_name not in resource_map:
            continue
        res_name, model_name = resource_map[cls_name]
        emits_global = "emitir_ws_global(" in blk
        emits_scoped = "@with_ws(" in blk or "emitir_ws(" in blk
        emitted = [res_name]
        if model_name in signal_models:
            for se in signal_emits:
                if se not in emitted:
                    emitted.append(se)
        mutations.append({
            "name": res_name,
            "viewset": cls_name,
            "emits_global": emits_global,
            "emits_scoped": emits_scoped,
            "emitted_resources": emitted,
        })
    return mutations


def extract_frontend_views(frontend_root):
    jornadas_dir = os.path.join(frontend_root, "App", "view", "jornadas")
    views = []
    offline_mutations = []

    for root, _, files in os.walk(jornadas_dir):
        for fname in sorted(files):
            if not (fname.endswith("Inicial.tsx") or fname.endswith("Inicial.web.tsx")):
                continue
            fpath = os.path.join(root, fname)
            src = read_text(fpath)
            is_web = fname.endswith(".web.tsx")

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
                "name": fname,
                "keeps_tabs_mounted": is_web,
                "has_focus_guard": has_focus_guard,
                "listeners": listeners,
            })

            save_m = re.search(r"const\s+handleSuccessSave\s*=\s*\(\)\s*=>\s*\{(.*?)\};", src, re.S)
            if save_m:
                body = save_m.group(1)
                has_ws_fallback = "readyState !== 1" in body
                offline_mutations.append({
                    "view": fname,
                    "handler": "handleSuccessSave",
                    "has_offline_fallback": has_ws_fallback,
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

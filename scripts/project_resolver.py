import os
import sys
import json
from pathlib import Path

BASE_GESTOR = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))

PROJECT_ANCHORS = [
    ".git",
    "package.json",
    "manage.py",
    "pyproject.toml",
    "Pipfile",
    "Cargo.toml",
    "go.mod",
]

def load_all_configs():
    configs = {}
    if not os.path.exists(BASE_GESTOR):
        return configs
    for entry in os.listdir(BASE_GESTOR):
        proj_dir = os.path.join(BASE_GESTOR, entry)
        if os.path.isdir(proj_dir):
            cfg_path = os.path.join(proj_dir, "project_config.json")
            local_cfg_path = os.path.join(proj_dir, "project_config.local.json")
            if os.path.exists(cfg_path):
                try:
                    with open(cfg_path, "r", encoding="utf-8") as f:
                        cfg = json.load(f)
                    if os.path.exists(local_cfg_path):
                        with open(local_cfg_path, "r", encoding="utf-8") as lf:
                            local_cfg = json.load(lf)
                        if "roots" in local_cfg:
                            cfg["roots"] = local_cfg["roots"]
                    configs[entry] = cfg
                except Exception:
                    pass
            elif entry not in ("core", "scripts", "skills", "tools", "bench", ".git"):
                configs[entry] = {"project": entry, "roots": []}
    return configs

def normalize_rel_path(project, target_path, configs=None):
    if configs is None:
        configs = load_all_configs()
    cfg = configs.get(project, {})
    roots = [os.path.abspath(r) for r in cfg.get("roots", [])]
    subprojects = [s.get("path", "").strip("/") for s in cfg.get("subprojects", {}).values() if s.get("path")]

    raw_abs = os.path.abspath(target_path) if os.path.isabs(target_path) else None
    if raw_abs:
        for r in roots:
            if raw_abs == r or raw_abs.startswith(r + os.sep):
                return os.path.relpath(raw_abs, r).replace("\\", "/")
            if raw_abs.lower().startswith((r + os.sep).lower()):
                return raw_abs[len(r) + 1 :].replace("\\", "/")

    clean = target_path.replace("\\", "/").lstrip("/")
    for r in roots:
        r_clean = r.replace("\\", "/").lstrip("/")
        if clean.lower().startswith(r_clean.lower() + "/"):
            clean = clean[len(r_clean) + 1 :]
            break

    if any(clean == sp or clean.startswith(sp + "/") for sp in subprojects):
        return clean

    for r in roots:
        for sp in subprojects:
            cand = os.path.join(r, sp, clean)
            if os.path.exists(cand):
                return f"{sp}/{clean}"

    return clean


def check_direct_index_match(target_path, configs):
    clean_target = target_path.strip("/")
    base, ext = os.path.splitext(clean_target)
    md_target = f"{base}.md"
    
    for proj, cfg in configs.items():
        idx_file = os.path.join(BASE_GESTOR, proj, "project_index", md_target)
        resp_file = os.path.join(BASE_GESTOR, proj, "project_responsability", md_target)
        if os.path.exists(idx_file) or os.path.exists(resp_file):
            return {
                "status": "EXISTING",
                "project": proj,
                "rel_path": clean_target,
                "matched_root": cfg.get("roots", [""])[0] if cfg.get("roots") else "",
                "action": "dispatch"
            }
    return None

def find_ancestor_root_match(abs_path, configs):
    p = Path(abs_path)
    parents = [p] if p.is_dir() else []
    parents.extend(p.parents)
    
    for parent in parents:
        parent_str = str(parent.resolve())
        for proj, cfg in configs.items():
            roots = [os.path.abspath(r) for r in cfg.get("roots", [])]
            for r in roots:
                if parent_str == r:
                    rel_to_root = os.path.relpath(abs_path, r)
                    return proj, r, rel_to_root
    return None, None, None

def find_nearest_project_anchor(abs_path):
    p = Path(abs_path)
    parents = [p] if p.is_dir() else []
    parents.extend(p.parents)
    
    user_home = str(Path.home())
    
    for parent in parents:
        parent_str = str(parent.resolve())
        if parent_str == user_home or parent_str == "/":
            break
        for anchor in PROJECT_ANCHORS:
            if (parent / anchor).exists():
                return parent_str, parent.name
    return None, None

def expand_project_scope(project, rel_path, abs_path):
    proj_dir = os.path.join(BASE_GESTOR, project)
    base, ext = os.path.splitext(rel_path)
    md_name = f"{base}.md"
    
    resp_path = os.path.join(proj_dir, "project_responsability", md_name)
    idx_path = os.path.join(proj_dir, "project_index", md_name)
    
    os.makedirs(os.path.dirname(resp_path), exist_ok=True)
    os.makedirs(os.path.dirname(idx_path), exist_ok=True)
    
    if not os.path.exists(resp_path):
        is_backend = "backend" in rel_path or ext == ".py"
        arch_type = "Django Endpoint / Service" if is_backend else "Frontend Module"
        resp_content = f"""# Contrato Anatómico de Responsabilidad: {os.path.basename(rel_path)}

## 1. Identidad y Clasificación
- **Ruta**: `{rel_path}`
- **Tipo Arquitectónico**: `{arch_type}`
- **Origen de Auto-Ampliación**: Registrado por `project_resolver.py`

---

## 2. Qué TIENE PERMITIDO HACER
- Respetar los contratos e interfaces del proyecto `{project}`.
- Implementar lógica de dominio dentro de los límites anatómicos del módulo.

---

## 3. Qué TIENE ESTRICTAMENTE PROHIBIDO HACER
- ❌ PROHIBIDO re-implementar funciones existentes en `project_functions/`.
- ❌ PROHIBIDO introducir fallbacks ciegos o acoplamientos no declarados.
- ❌ PROHIBIDO romper la compatibilidad con el resto del sistema.
"""
        with open(resp_path, "w", encoding="utf-8") as f:
            f.write(resp_content)
            
    if not os.path.exists(idx_path):
        idx_content = f"""# Índice Semántico de Dependencias: {os.path.basename(rel_path)}

- **Archivo fuente**: [`{rel_path}`]({abs_path})
- **Estado**: Auto-ampliado por Travesía Retrospectiva en `llmGestor`.
"""
        with open(idx_path, "w", encoding="utf-8") as f:
            f.write(idx_content)

def resolve(target_input, auto_expand=True):
    configs = load_all_configs()
    
    direct_match = check_direct_index_match(target_input, configs)
    if direct_match:
        return direct_match
        
    abs_candidate = os.path.abspath(target_input)
    if not os.path.exists(abs_candidate):
        for proj, cfg in configs.items():
            for root in cfg.get("roots", []):
                possible_abs = os.path.join(root, target_input)
                if os.path.exists(possible_abs):
                    abs_candidate = possible_abs
                    break
                for sub in cfg.get("subprojects", {}).values():
                    sub_abs = os.path.join(root, sub.get("path", ""), target_input)
                    if os.path.exists(sub_abs):
                        abs_candidate = sub_abs
                        break
                if os.path.exists(abs_candidate):
                    break
            if os.path.exists(abs_candidate):
                break
                
    proj, matched_root, rel_to_root = find_ancestor_root_match(abs_candidate, configs)
    if proj:
        base, ext = os.path.splitext(rel_to_root)
        md_name = f"{base}.md"
        idx_file = os.path.join(BASE_GESTOR, proj, "project_index", md_name)
        
        if os.path.exists(idx_file):
            return {
                "status": "EXISTING",
                "project": proj,
                "rel_path": rel_to_root,
                "matched_root": matched_root,
                "action": "dispatch"
            }
        else:
            if auto_expand:
                expand_project_scope(proj, rel_to_root, abs_candidate)
            return {
                "status": "EXPANSION",
                "project": proj,
                "rel_path": rel_to_root,
                "matched_root": matched_root,
                "action": "expand"
            }
            
    anchor_dir, anchor_name = find_nearest_project_anchor(abs_candidate)
    if anchor_dir:
        rel_to_anchor = os.path.relpath(abs_candidate, anchor_dir)
        return {
            "status": "NEW_PROJECT_REQUIRED",
            "project": anchor_name,
            "rel_path": rel_to_anchor,
            "root_candidate": anchor_dir,
            "action": "bootstrap"
        }
        
    return {
        "status": "UNKNOWN",
        "project": None,
        "rel_path": target_input,
        "action": "manual_review"
    }

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Uso: python3 project_resolver.py <ruta_archivo>")
        sys.exit(1)
        
    res = resolve(sys.argv[1])
    print(json.dumps(res, indent=2))

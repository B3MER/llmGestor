import os
import sys
import shutil

BASE_GESTOR = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))

def bootstrap(project_name, source_path=None):
    project_dir = os.path.join(BASE_GESTOR, project_name)
    os.makedirs(project_dir, exist_ok=True)
    
    subdirs = [
        "project_responsability",
        "project_index",
        "project_functions",
        "project_logs",
        "skills",
        "specs",
        "scripts",
        "validators",
        "testers"
    ]
    for d in subdirs:
        os.makedirs(os.path.join(project_dir, d), exist_ok=True)
        
    # 1. Project Init
    init_file = os.path.join(project_dir, f"{project_name}_init.md")
    init_content = f"""# Orquestador del Proyecto: `{project_name}`

Punto de entrada para cualquier tarea sobre el proyecto `{project_name}`.

## 1. Despacho JIT (Just-In-Time)
Para intervenir un archivo en `{project_name}`, ejecuta:
```bash
python3 ~/llmGestor/{project_name}/scripts/scope_resolver.py <ruta_archivo> "<intencion>"
```

## 2. Límites y Reglas
- Consulta `~/llmGestor/{project_name}/PROJECT_RULES.md` para la lógica del negocio.
- Consulta `~/llmGestor/{project_name}/responsability_rules_idea.md` para contratos canónicos.
- Prohibido inventar funciones que ya existan en `project_functions/`.

## 3. Cierre y Trazabilidad (Definition of Done)
1. Validar exclusivamente con gatekeeper (cero ruido de tsc global):
```bash
python3 ~/llmGestor/core/universal_gatekeeper.py <ruta_archivo> --fix
```
2. Para flujos de servicios/concurrencia, generar `<proyecto>/scripts/extract_flow.py` conforme a `~/llmGestor/tools/formal/ir_schema.json` y validar con:
```bash
python3 ~/llmGestor/tools/formal/scenarios.py {project_name} --run --diagram
```
2. Al finalizar con 0 errores:
```bash
python3 ~/llmGestor/{project_name}/scripts/log_recorder.py "<ruta_archivo>" "<Titulo>" "<Zonas>" "<Cambio>" "<Motivo>" "<Estado>"
```
"""
    with open(init_file, "w", encoding="utf-8") as f:
        f.write(init_content)
        
    # 2. Configuración y Raíces (project_config.json)
    cfg_file = os.path.join(project_dir, "project_config.json")
    if not os.path.exists(cfg_file):
        roots = [os.path.abspath(source_path)] if source_path else []
        cfg_data = {
            "project": project_name,
            "roots": roots,
            "description": f"Configuración y raíces indexadas para {project_name}"
        }
        with open(cfg_file, "w", encoding="utf-8") as f:
            import json
            json.dump(cfg_data, f, indent=2)

    # 3. Template PROJECT_RULES.md
    rules_file = os.path.join(project_dir, "PROJECT_RULES.md")
    if not os.path.exists(rules_file):
        with open(rules_file, "w", encoding="utf-8") as f:
            f.write(f"""# Manifiesto de Lógica de Negocio y Ciclo Operativo: `{project_name}`

## 1. Propósito Fundamental del Negocio
Describe aquí la misión crítica y problemática real que resuelve `{project_name}`.

## 2. Ciclo de Vida Operativo (Paso a Paso)
1. Inicio y Entrada de Datos.
2. Procesamiento y Transformación.
3. Persistencia y Validaciones.
4. Salida y Cierre.

## 3. Problemáticas Críticas del Negocio
Riesgos de integridad, condiciones de red o infraestructura.

## 4. Roadmap
- Pasado: Origen del proyecto.
- Presente: Estado actual de desarrollo.
- Futuro: Siguientes hitos.
""")

    # 3. Scripts: scope_resolver.py
    scope_script = os.path.join(project_dir, "scripts", "scope_resolver.py")
    scope_code = f"""import os
import sys

GESTOR_ROOT = "{project_dir}"
RESP_DIR = os.path.join(GESTOR_ROOT, "project_responsability")
INDEX_DIR = os.path.join(GESTOR_ROOT, "project_index")
LOGS_DIR = os.path.join(GESTOR_ROOT, "project_logs")
FUNCS_DIR = os.path.join(GESTOR_ROOT, "project_functions")

def resolve_scope(rel_path, intention=""):
    ext = os.path.splitext(rel_path)[1]
    md_name = rel_path.replace(ext, ".md")
    log_name = rel_path.replace(ext, ".log.md")
    
    resp_path = os.path.join(RESP_DIR, md_name)
    index_path = os.path.join(INDEX_DIR, md_name)
    log_path = os.path.join(LOGS_DIR, log_name)
    
    output = []
    output.append(f"# Paquete de Contexto Agéntico ({project_name}): {{os.path.basename(rel_path)}}\\n")
    
    if os.path.exists(resp_path):
        with open(resp_path, "r", encoding="utf-8") as f:
            output.append("## 1. Contrato Anatómico (Límites Duros)")
            output.append(f.read().strip())
            output.append("\\n---\\n")
            
    output.append("## 2. Historial Reciente de Modificaciones (Caja Negra)")
    if os.path.exists(log_path):
        with open(log_path, "r", encoding="utf-8") as f:
            lines = f.readlines()
            tail_lines = lines[-25:] if len(lines) > 25 else lines
            output.append("".join(tail_lines).strip())
    else:
        output.append("Sin modificaciones previas registradas.")
    output.append("\\n---\\n")
    
    output.append("## 3. Funciones Canónicas en Scope")
    if os.path.exists(FUNCS_DIR):
        funcs = os.listdir(FUNCS_DIR)
        matched = []
        for fn in funcs:
            if fn.endswith(".md"):
                fn_name = fn.replace(".md", "")
                if (intention and intention.lower() in fn_name.lower()):
                    matched.append(fn)
        if matched:
            for fn in matched:
                with open(os.path.join(FUNCS_DIR, fn), "r", encoding="utf-8") as f:
                    output.append(f.read().strip())
                    output.append("\\n")
        else:
            output.append("Funciones canónicas disponibles en project_functions/.")
    output.append("\\n---\\n")
    return "\\n".join(output)

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Uso: python3 scope_resolver.py <ruta_archivo> [intencion]")
        sys.exit(1)
    print(resolve_scope(sys.argv[1], sys.argv[2] if len(sys.argv) > 2 else ""))
"""
    with open(scope_script, "w", encoding="utf-8") as f:
        f.write(scope_code)

    # 4. Scripts: log_recorder.py
    log_script = os.path.join(project_dir, "scripts", "log_recorder.py")
    log_code = f"""import os
import sys
from datetime import datetime

GESTOR_ROOT = "{project_dir}"
LOGS_DIR = os.path.join(GESTOR_ROOT, "project_logs")

def record_log(rel_path, title, zones, changes, reason, status):
    ext = os.path.splitext(rel_path)[1]
    log_name = rel_path.replace(ext, ".log.md")
    full_log_path = os.path.join(LOGS_DIR, log_name)
    os.makedirs(os.path.dirname(full_log_path), exist_ok=True)
    
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M")
    entry = f\"\"\"
### [{{timestamp}}] — {{title}}
- **Zonas afectadas**: {{zones}}
- **Cambio realizado**: {{changes}}
- **Motivo**: {{reason}}
- **Estado**: {{status}}
\"\"\"
    is_new = not os.path.exists(full_log_path)
    with open(full_log_path, "a", encoding="utf-8") as f:
        if is_new:
            f.write(f"# Registro de Modificaciones: {{os.path.basename(rel_path)}}\\n")
        f.write(entry)
    print(f"Log registrado en: {{full_log_path}}")

if __name__ == "__main__":
    if len(sys.argv) < 7:
        print("Uso: python3 log_recorder.py <ruta> <titulo> <zonas> <cambio> <motivo> <estado>")
        sys.exit(1)
    record_log(sys.argv[1], sys.argv[2], sys.argv[3], sys.argv[4], sys.argv[5], sys.argv[6])
"""
    with open(log_script, "w", encoding="utf-8") as f:
        f.write(log_code)

    print(f"Proyecto agéntico '{project_name}' creado exitosamente en {project_dir}")

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Uso: python3 bootstrap_project.py <nombre_proyecto> [ruta_codigo_fuente]")
        sys.exit(1)
    bootstrap(sys.argv[1], sys.argv[2] if len(sys.argv) > 2 else None)

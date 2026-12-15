import os
import sys
import subprocess
from project_resolver import normalize_rel_path, resolve

BASE_GESTOR = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))

def dispatch():
    if len(sys.argv) < 2:
        print("Uso: python3 dispatcher.py [<nombre_proyecto>|auto] <ruta_archivo> [intencion]")
        print("     python3 dispatcher.py <ruta_archivo> [intencion]")
        sys.exit(1)
        
    arg1 = sys.argv[1]
    
    if arg1 == "auto":
        if len(sys.argv) < 3:
            print("Error: falta ruta del archivo")
            sys.exit(1)
        target_path = sys.argv[2]
        intention = sys.argv[3] if len(sys.argv) > 3 else ""
        resolved = resolve(target_path)
    elif os.path.isdir(os.path.join(BASE_GESTOR, arg1)) and len(sys.argv) >= 3 and not ("/" in arg1 or "\\" in arg1 or "." in arg1):
        project = arg1
        target_path = sys.argv[2]
        intention = sys.argv[3] if len(sys.argv) > 3 else ""
        resolved = {
            "status": "EXISTING",
            "project": project,
            "rel_path": normalize_rel_path(project, target_path),
            "action": "dispatch"
        }
    else:
        target_path = arg1
        intention = sys.argv[2] if len(sys.argv) > 2 else ""
        resolved = resolve(target_path)
        
    status = resolved.get("status")
    project = resolved.get("project")
    rel_path = resolved.get("rel_path")
    
    if status == "NEW_PROJECT_REQUIRED":
        print(f"⚠️ [NUEVO PROYECTO REQUERIDO] El archivo '{target_path}' no pertenece a ningún proyecto indexado.")
        print(f"Raíz detectada: {resolved.get('root_candidate')}")
        print(f"Para inicializarlo ejecuta: python3 ~/llmGestor/scripts/bootstrap_project.py {project} {resolved.get('root_candidate')}")
        sys.exit(1)
        
    if status == "UNKNOWN" or not project:
        print(f"❌ Error: No se pudo resolver ningún proyecto para '{target_path}'.")
        sys.exit(1)
        
    if status == "EXPANSION":
        print(f"ℹ️ [AMPLIACIÓN] El archivo fue identificado en '{project}' y añadido a su índice anatómico.\n")
        
    project_dir = os.path.join(BASE_GESTOR, project)
    resolver = os.path.join(project_dir, "scripts", "scope_resolver.py")
    if not os.path.exists(resolver):
        print(f"❌ Error: No se encontró scope_resolver.py en {project_dir}/scripts/")
        sys.exit(1)
        
    cmd = [sys.executable, resolver, rel_path, intention]
    result = subprocess.run(cmd, capture_output=True, text=True)
    if result.returncode == 0:
        print(result.stdout)
    else:
        print(result.stderr)
        sys.exit(result.returncode)

if __name__ == "__main__":
    dispatch()

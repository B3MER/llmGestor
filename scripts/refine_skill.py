import os
import sys
import argparse

BASE_GESTOR = "/home/sheimo/llmGestor"

def get_skill_path(project, category, skill_name):
    if not skill_name.endswith(".skill.md"):
        skill_name = f"{skill_name}.skill.md"
    return os.path.join(BASE_GESTOR, project, "skills", category, skill_name)

def list_skills(project):
    skills_dir = os.path.join(BASE_GESTOR, project, "skills")
    if not os.path.exists(skills_dir):
        print(f"No hay directorio de skills en el proyecto '{project}'.")
        return
    print(f"Skills registrados en {project}:")
    for root, _, files in os.walk(skills_dir):
        for f in files:
            if f.endswith(".skill.md"):
                rel = os.path.relpath(os.path.join(root, f), skills_dir)
                print(f"  - {rel}")

def show_skill(path):
    if not os.path.exists(path):
        print(f"❌ Error: No existe el skill en {path}")
        sys.exit(1)
    with open(path, "r", encoding="utf-8") as f:
        print(f.read())

def create_skill(path, title, triggers, golden_path, anti_patterns):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    content = f"""# Skill: {title}

## 1. Triggers de Carga
{triggers}

---

## 2. El Patrón Dorado (Golden Path)
{golden_path}

---

## 3. Anti-Patrones Prohibidos
{anti_patterns}
"""
    with open(path, "w", encoding="utf-8") as f:
        f.write(content)
    print(f"✅ Skill creado exitosamente en {path}")

def append_to_section(path, section_title, item_text):
    if not os.path.exists(path):
        print(f"❌ Error: El skill no existe en {path}. Crea el skill primero con --create.")
        sys.exit(1)
        
    with open(path, "r", encoding="utf-8") as f:
        content = f.read()
        
    if section_title not in content:
        print(f"❌ Error: Sección '{section_title}' no encontrada en {path}")
        sys.exit(1)
        
    parts = content.split(section_title)
    # Inserta justo después del título de la sección
    subparts = parts[1].split("---", 1)
    updated_section = subparts[0].rstrip() + f"\n- {item_text}\n\n"
    new_content = parts[0] + section_title + updated_section
    if len(subparts) > 1:
        new_content += "---" + subparts[1]
        
    with open(path, "w", encoding="utf-8") as f:
        f.write(new_content)
    print(f"✅ Regla añadida a '{section_title}' en {path}")

def main():
    parser = argparse.ArgumentParser(description="Gestor y Curador Dinámico de Skills para llmGestor")
    parser.add_argument("project", help="Nombre del proyecto (ej: alcoholimetro)")
    parser.add_argument("category", nargs="?", default="", help="Categoría del skill (ej: forms, queries)")
    parser.add_argument("skill_name", nargs="?", default="", help="Nombre del skill (ej: error_binding)")
    parser.add_argument("--list", action="store_true", help="Listar todos los skills del proyecto")
    parser.add_argument("--show", action="store_true", help="Mostrar el contenido del skill")
    parser.add_argument("--create", help="Crear nuevo skill con el título dado")
    parser.add_argument("--add-anti-patron", help="Añadir un anti-patrón prohibido")
    parser.add_argument("--add-golden", help="Añadir una directriz al patrón dorado")
    
    args = parser.parse_args()
    
    if args.list:
        list_skills(args.project)
        return
        
    if not args.category or not args.skill_name:
        print("Uso: python3 refine_skill.py <project> <category> <skill_name> [opciones]")
        sys.exit(1)
        
    path = get_skill_path(args.project, args.category, args.skill_name)
    
    if args.show:
        show_skill(path)
    elif args.create:
        create_skill(path, args.create, "- Triggers a definir", "Directrices a definir", "- Anti-patrones a definir")
    elif args.add_anti_patron:
        append_to_section(path, "## 3. Anti-Patrones Prohibidos", f"❌ {args.add_anti_patron}")
    elif args.add_golden:
        append_to_section(path, "## 2. El Patrón Dorado (Golden Path)", f"✅ {args.add_golden}")
    else:
        show_skill(path)

if __name__ == "__main__":
    main()
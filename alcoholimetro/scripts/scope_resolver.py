import fnmatch
import os
import re
import sys

GESTOR_ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
GLOBAL_ROOT = os.path.abspath(os.path.join(GESTOR_ROOT, ".."))
RESP_DIR = os.path.join(GESTOR_ROOT, "project_responsability")
INDEX_DIR = os.path.join(GESTOR_ROOT, "project_index")
LOGS_DIR = os.path.join(GESTOR_ROOT, "project_logs")
FUNCS_DIR = os.path.join(GESTOR_ROOT, "project_functions")
PROJECT_SKILLS_DIR = os.path.join(GESTOR_ROOT, "skills")
GLOBAL_SKILLS_DIR = os.path.join(GLOBAL_ROOT, "skills")


def tokenize(text):
    return [t for t in re.split(r"[^a-zA-Z0-9_áéíóúñ]+", (text or "").lower()) if len(t) >= 3]


def parse_skill_triggers(head_text):
    file_globs = []
    intent_tokens = set()
    for line in head_text.splitlines():
        low = line.lower()
        if "archivos" in low and ":" in line:
            raw = line.split(":", 1)[1]
            for part in raw.replace("`", "").split(","):
                g = part.strip()
                if g:
                    file_globs.append(g)
        elif "intenci" in low and ":" in line:
            intent_tokens.update(tokenize(line.split(":", 1)[1]))
    return file_globs, intent_tokens


def summarize_skill(skill_path, content):
    lines = [l.rstrip() for l in content.splitlines() if l.strip()]
    summary = [f"Ruta: `{skill_path}`"]
    for line in lines[1:16]:
        if line.startswith(("#", "-", "*", "1.", "2.", "3.")):
            summary.append(line)
    return "\n".join(summary)


def resolve_skills(rel_path, intention):
    candidates = {}
    base_name = os.path.basename(rel_path)
    intent_tokens = set(tokenize(intention))

    for source_tag, skills_dir in (("global", GLOBAL_SKILLS_DIR), ("project", PROJECT_SKILLS_DIR)):
        if not os.path.exists(skills_dir):
            continue
        for root, _, files in os.walk(skills_dir):
            for f in sorted(files):
                if not f.endswith(".skill.md"):
                    continue
                skill_path = os.path.join(root, f)
                skill_name = f.replace(".skill.md", "").lower()
                category = os.path.basename(root).lower()
                try:
                    with open(skill_path, "r", encoding="utf-8") as sf:
                        content = sf.read().strip()
                except Exception:
                    continue

                head = "\n".join(content.splitlines()[:15])
                file_globs, trigger_tokens = parse_skill_triggers(head)
                matched = False

                for g in file_globs:
                    if fnmatch.fnmatch(base_name, g) or fnmatch.fnmatch(rel_path, g):
                        matched = True
                        break

                if not matched and intent_tokens:
                    name_tokens = set(tokenize(skill_name) + tokenize(category)) | trigger_tokens
                    if intent_tokens & name_tokens:
                        matched = True
                    elif any(tok in head.lower() for tok in intent_tokens):
                        matched = True

                if matched:
                    candidates[f] = (source_tag, skill_path, summarize_skill(skill_path, content))

    return list(candidates.items())


def resolve_functions(index_path, intention):
    if not os.path.exists(FUNCS_DIR):
        return []
    index_content = ""
    if os.path.exists(index_path):
        with open(index_path, "r", encoding="utf-8") as f:
            index_content = f.read()

    intent_tokens = tokenize(intention)
    results = []
    for fn_file in sorted(os.listdir(FUNCS_DIR)):
        if not fn_file.endswith(".md"):
            continue
        fn_name = fn_file[:-3]
        in_index = fn_name in index_content
        in_intent = any(tok in fn_name.lower() for tok in intent_tokens)
        if in_index or in_intent:
            fn_path = os.path.join(FUNCS_DIR, fn_file)
            with open(fn_path, "r", encoding="utf-8") as f:
                lines = [l.strip() for l in f.read().splitlines() if l.strip()]
            desc = next((l for l in lines[1:6] if not l.startswith("#")), "")
            results.append(f"- `{fn_name}` ({fn_path}): {desc[:120]}")
    return results[:6]


def resolve_scope(rel_path, intention=""):
    base, _ = os.path.splitext(rel_path)
    md_name = f"{base}.md"
    log_name = f"{base}.log.md"

    board_path = os.path.join(GESTOR_ROOT, "PIZARRON.md")
    resp_path = os.path.join(RESP_DIR, md_name)
    index_path = os.path.join(INDEX_DIR, md_name)
    log_path = os.path.join(LOGS_DIR, log_name)

    output = [f"# Paquete de Contexto Agéntico (JIT Scope): {rel_path}\n"]

    if os.path.exists(board_path):
        with open(board_path, "r", encoding="utf-8") as f:
            output.append("## 0. Pizarrón de Notas entre Agentes (LEER ANTES DE CONTINUAR)")
            output.append(f.read().strip())
            output.append("\n---\n")

    if os.path.exists(resp_path):
        with open(resp_path, "r", encoding="utf-8") as f:
            output.append("## 1. Contrato Anatómico (Límites Duros)")
            output.append(f.read().strip())
            output.append("\n---\n")
    else:
        output.append(f"> ⚠️ Sin contrato de responsabilidad para `{rel_path}`.\n")

    output.append("## 2. Historial Reciente de Modificaciones (Caja Negra)")
    if os.path.exists(log_path):
        with open(log_path, "r", encoding="utf-8") as f:
            lines = f.readlines()
            tail_lines = lines[-25:] if len(lines) > 25 else lines
            output.append("".join(tail_lines).strip())
    else:
        output.append("Sin modificaciones registradas previas.")
    output.append("\n---\n")

    output.append("## 3. Funciones Canónicas en Scope")
    funcs = resolve_functions(index_path, intention)
    output.extend(funcs if funcs else ["Sin funciones canónicas coincidentes."])
    output.append("\n---\n")

    skills = resolve_skills(rel_path, intention)
    output.append("## 4. Skills y Patrones Canónicos en Scope")
    if skills:
        for fname, (src, _, summary) in skills[:4]:
            output.append(f"### [{src}] {fname}")
            output.append(summary)
    else:
        output.append("Sin skills coincidentes.")
    output.append("\n---\n")

    output.append("## 5. Herramientas del Ciclo")
    output.append(f"- Validar: `python3 {GLOBAL_ROOT}/core/universal_gatekeeper.py <archivo> --fix`")
    output.append(f"- Benchmark: `python3 {GLOBAL_ROOT}/bench/bench.py snapshot|compare ...`")
    output.append(f"- Registrar: `python3 {GESTOR_ROOT}/scripts/log_recorder.py {rel_path} ...`")

    return "\n".join(output)


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Uso: python3 scope_resolver.py <ruta_relativa_archivo> [intencion]")
        sys.exit(1)
    print(resolve_scope(sys.argv[1], sys.argv[2] if len(sys.argv) > 2 else ""))

# Contrato Anatómico de Responsabilidad: `usePersonalWorkspace.js`

## 1. Identidad y Clasificación
- **Ruta Canónica**: `frontend/src/views/personal/state/usePersonalWorkspace.js`
- **Clasificación**: `Scoped Workspace Provider`
- **Proyecto**: `alcoholimetro` (`CSA`)

## 2. Qué TIENE PERMITIDO HACER
- Orquestar e inyectar (`provide`/`inject`) permisos reactivos desde `useAppStore().user`, criterios de filtro, maquina de modal, queries, catalogos, mutaciones y notificaciones `Toast`.

## 3. Qué TIENE ESTRICTAMENTE PROHIBIDO HACER
- ❌ PROHIBIDO: Acoplar renderizado HTML o exponer estado global fuera del arbol de la vista `Personal`.

## 4. Conformidad Declarativa
- Debe cumplir con `agentic_pragmatism_standards.skill.md`.

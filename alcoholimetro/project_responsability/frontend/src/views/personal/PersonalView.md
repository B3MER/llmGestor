# Contrato Anatómico de Responsabilidad: `PersonalView.vue`

## 1. Identidad y Clasificación
- **Ruta Canónica**: `frontend/src/views/personal/PersonalView.vue`
- **Clasificación**: `Macro Orchestrator View`
- **Proyecto**: `alcoholimetro` (`CSA`)

## 2. Qué TIENE PERMITIDO HACER
- Proveer `PersonalWorkspace`, renderizar indicadores adaptativos (`InfoCard` en >= 640px y `Badge` en < 640px) y estructurar el layout macro (`Title`, `PersonalFilterBar`, `PersonalCollectionSection`, `PersonalModalShell`, `ConfirmDialog`, `Toast`).

## 3. Qué TIENE ESTRICTAMENTE PROHIBIDO HACER
- ❌ PROHIBIDO: Declarar consultas HTTP, mutaciones, formularios inline o Prop Drilling hacia sub-secciones.

## 4. Conformidad Declarativa
- Debe cumplir con `agentic_pragmatism_standards.skill.md, ui_ux_layout_agent.blueprint.md`.

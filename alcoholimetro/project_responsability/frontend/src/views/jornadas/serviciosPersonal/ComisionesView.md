# Contrato Anatómico de Responsabilidad: `ComisionesView.vue`

## 1. Identidad y Clasificación
- **Ruta Canónica**: `frontend/src/views/jornadas/serviciosPersonal/ComisionesView.vue`
- **Clasificación**: `Macro Orchestrator View`
- **Proyecto**: `alcoholimetro` (`CSA`)

## 2. Qué TIENE PERMITIDO HACER
- Proveer `ComisionesWorkspace` y estructurar el layout macro (`Header`, `ComisionFilterBar`, `ComisionCollectionSection`, `ComisionModalShell`, `ConfirmDialog`, `Toast`).

## 3. Qué TIENE ESTRICTAMENTE PROHIBIDO HACER
- ❌ PROHIBIDO: Declarar consultas, mutaciones, formularios inline o Prop Drilling hacia sub-secciones.

## 4. Conformidad Declarativa
- Debe cumplir con `jornadas.blueprint.md`, `ui_ux_layout_agent.blueprint.md`.

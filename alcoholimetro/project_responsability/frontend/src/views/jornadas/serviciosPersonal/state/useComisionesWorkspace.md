# Contrato Anatómico de Responsabilidad: `useComisionesWorkspace.js`

## 1. Identidad y Clasificación
- **Ruta Canónica**: `frontend/src/views/jornadas/serviciosPersonal/state/useComisionesWorkspace.js`
- **Clasificación**: `Scoped Workspace Facade (Provide/Inject)`
- **Proyecto**: `alcoholimetro` (`CSA`)

## 2. Qué TIENE PERMITIDO HACER
- Ensamblar contexto de jornada, Criteria, FSM, CQRS y escucha explícita de eventos WS `deleted` bajo inyección tipada por `Symbol`.

## 3. Qué TIENE ESTRICTAMENTE PROHIBIDO HACER
- ❌ PROHIBIDO: Contener reglas de validación de formularios, lógica de dominio de servidor o marcado visual.

## 4. Conformidad Declarativa
- Debe cumplir con `jornadas.blueprint.md`, `agentic_pragmatism_standards.skill.md`.

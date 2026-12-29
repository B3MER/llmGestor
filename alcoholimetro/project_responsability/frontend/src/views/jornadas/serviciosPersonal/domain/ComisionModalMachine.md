# Contrato Anatómico de Responsabilidad: `ComisionModalMachine.js`

## 1. Identidad y Clasificación
- **Ruta Canónica**: `frontend/src/views/jornadas/serviciosPersonal/domain/ComisionModalMachine.js`
- **Clasificación**: `OOP Finite State Machine`
- **Proyecto**: `alcoholimetro` (`CSA`)

## 2. Qué TIENE PERMITIDO HACER
- Gobernar transiciones cerradas del modal mediante IDs canónicos (`comisionId`, `jornadaPersonalId`), guarda `isDirty`, estado `hasConflict` y reacción a bajas WS.

## 3. Qué TIENE ESTRICTAMENTE PROHIBIDO HACER
- ❌ PROHIBIDO: Clonar objetos mutables del listado, observar listas de caché con `watch()` o invocar `ResourceController`.

## 4. Conformidad Declarativa
- Debe cumplir con `jornadas.blueprint.md`, `agentic_pragmatism_standards.skill.md`.

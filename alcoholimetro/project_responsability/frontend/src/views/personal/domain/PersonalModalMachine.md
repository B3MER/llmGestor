# Contrato Anatómico de Responsabilidad: `PersonalModalMachine.js`

## 1. Identidad y Clasificación
- **Ruta Canónica**: `frontend/src/views/personal/domain/PersonalModalMachine.js`
- **Clasificación**: `Modal State Machine`
- **Proyecto**: `alcoholimetro` (`CSA`)

## 2. Qué TIENE PERMITIDO HACER
- Gobernar las transiciones de un unico `OverlayModal` (`CLOSED`, `DETAIL`, `CREATE`, `EDIT`), retorno contextual (`returnMode`), bandera `isDirty`, estado `hasConflict` (`409`) y errores de servidor.

## 3. Qué TIENE ESTRICTAMENTE PROHIBIDO HACER
- ❌ PROHIBIDO: Permitir modales apilados o ejecutar peticiones de red directamente.

## 4. Conformidad Declarativa
- Debe cumplir con `agentic_pragmatism_standards.skill.md, error_binding.skill.md`.

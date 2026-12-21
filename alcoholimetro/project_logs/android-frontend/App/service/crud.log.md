# Registro de Modificaciones: crud.ts

### [2026-12-04 13:22] — Fusionar crudApi en createService
- **Zonas afectadas**: createService
- **Cambio realizado**: Eliminar capa intermedia crudApi y usar api directo
- **Motivo**: Reducir abstraccion innecesaria
- **Estado**: ok

### [2026-12-18 08:18] — Tipar count, actives e inactives en ApiResponse
- **Zonas afectadas**: ApiResponse
- **Cambio realizado**: Agregados campos opcionales count, actives e inactives
- **Motivo**: Contrato estricto para respuestas paginadas con conteo de estado
- **Estado**: PASS

# Registro de Modificaciones: schemas.ts

### [2026-12-04 13:39] — Transformaciones de payload en schemas Zod
- **Zonas afectadas**: schemas de incidencias
- **Cambio realizado**: Agregar transformaciones trim, uppercase, Number y reglas condicionales en schemas Zod
- **Motivo**: Evitar armado manual de payloads y eliminar limpiarPayload
- **Estado**: ok

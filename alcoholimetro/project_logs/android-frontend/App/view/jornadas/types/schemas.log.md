# Registro de Modificaciones: schemas.ts

### [2026-12-04 13:39] — Transformaciones de payload en schemas Zod
- **Zonas afectadas**: schemas de incidencias
- **Cambio realizado**: Agregar transformaciones trim, uppercase, Number y reglas condicionales en schemas Zod
- **Motivo**: Evitar armado manual de payloads y eliminar limpiarPayload
- **Estado**: ok

### [2026-12-21 12:10] — Alineacion de schemas de jornadas con validadores del backend
- **Zonas afectadas**: schemas.ts
- **Cambio realizado**: Aplicar validaciones de solo letras, alfanumericos, placas, CURP, RFC, telefono y rangos
- **Motivo**: Evitar 400 Bad Request por campos sin validar
- **Estado**: ok

### [2026-12-21 12:23] — Simplificacion de schemas llamando directamente a builders de validators.ts
- **Zonas afectadas**: schemas.ts
- **Cambio realizado**: Reemplazar .refine inline y superRefine redundantes por builders de validators.ts
- **Motivo**: Reducir verbosidad y duplicacion
- **Estado**: ok

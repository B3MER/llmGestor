# Registro de Modificaciones: useComisionCatalogs.js

### [2026-12-27 14:08] — Consultas lazy y remotas de catalogos de Comision y JornadaPersonal
- **Zonas afectadas**: useComisionCatalogs
- **Cambio realizado**: Carga diferida de catalogos estaticos y remotos con search e include_id sobre ResourceController
- **Motivo**: Separar catalogos respecto a consultas operativas manteniendo SRP y limite de lineas
- **Estado**: 0 errores, prettier y vite build PASS.

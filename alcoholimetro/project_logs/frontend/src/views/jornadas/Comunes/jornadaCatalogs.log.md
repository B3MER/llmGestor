# Registro de Modificaciones: jornadaCatalogs.js

### [2026-12-27 13:56] — Catalogos visuales inmutables de dominio Jornada y Comision
- **Zonas afectadas**: TURNO_COMISION_ID, TURNOS_COMISION, ESTADOS_COMISION, ROLES_JORNADA_PERSONAL
- **Cambio realizado**: Definicion de constantes puras de turno, estado booleano y roles de JornadaPersonal sin helpers fallback
- **Motivo**: Reemplazar helpers prohibidos de constants.js manteniendo SSOT y Zero Fallbacks
- **Estado**: 0 errores, prettier y vite build PASS.

# Registro de Modificaciones: jornadaController.js

### [2026-12-27 01:51] — Contexto reactivo de jornada y comisiones
- **Zonas afectadas**: useJornadaComisionContext, acquire/release, comisionesQuery
- **Cambio realizado**: Leases WS system/1 y comision/0; filtro GET usando jornadaActiva.jornada.
- **Motivo**: Separar filtro GET por numero de jornada y escritura POST por PK.
- **Estado**: npm run build 0 errores.

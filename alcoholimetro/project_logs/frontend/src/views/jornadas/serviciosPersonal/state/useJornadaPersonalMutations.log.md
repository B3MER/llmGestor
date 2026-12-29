# Registro de Modificaciones: useJornadaPersonalMutations.js

### [2026-12-27 14:08] — Capa CQRS de mutaciones Single-Flight para JornadaPersonal
- **Zonas afectadas**: useJornadaPersonalMutations
- **Cambio realizado**: Asignacion, edicion parcial y retiro de JornadaPersonal con sincronizacion reactiva de personal_count
- **Motivo**: Aislar comandos atomicos de JornadaPersonal bajo SRP y DDD
- **Estado**: 0 errores, prettier y vite build PASS.

# Registro de Modificaciones: useComisionQueries.js

### [2026-12-27 14:08] — Capa CQRS de lecturas operativas e hidratacion aislada
- **Zonas afectadas**: useComisionQueries
- **Cambio realizado**: Listado paginado server-side con envelope canonico, diff WS de IDs, jornada-personal bajo demanda e hidratacion aislada
- **Motivo**: Eliminar descarga masiva de jornada-personal y colision SerializerL vs SerializerR
- **Estado**: 0 errores, prettier y vite build PASS.

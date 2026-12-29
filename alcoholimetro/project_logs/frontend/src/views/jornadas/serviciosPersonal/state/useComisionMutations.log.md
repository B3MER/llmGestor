# Registro de Modificaciones: useComisionMutations.js

### [2026-12-27 14:08] — Capa CQRS de mutaciones Single-Flight para Comision
- **Zonas afectadas**: useComisionMutations
- **Cambio realizado**: Creacion, edicion parcial con ResourceController.patch({ baseline, version }) y retiro de Comision reconciliados via RealtimeCacheBridge
- **Motivo**: Eliminar waterfall create->retrieve y duplicacion de extractDirtyFields
- **Estado**: 0 errores, prettier y vite build PASS.

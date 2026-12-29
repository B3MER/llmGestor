# Registro de Modificaciones: cacheSync.js

### [2026-12-26 12:08] — Cache reactivo y puente determinista WebSocket
- **Zonas afectadas**: CacheKeyFactory, ReactiveQueryCache, RealtimeCacheBridge
- **Cambio realizado**: Claves jerarquicas, perfiles reference/transactional, reconciliacion quirurgica WS y coalescencia en reconexion
- **Motivo**: Aplicacion de cache_sync.blueprint.md
- **Estado**: 0 errores, verificado.

### [2026-12-26 12:26] — Migracion a estandar de industria @tanstack/vue-query
- **Zonas afectadas**: createServiceQueryClient, CacheKeys, RealtimeCacheBridge
- **Cambio realizado**: Reemplazo del motor artesanal de cache reactiva por QueryClient oficial de TanStack y puente WS ligero
- **Motivo**: Adopcion de estandar de industria y eliminacion de reinvencion de la rueda
- **Estado**: 0 errores, verificado.

### [2026-12-27 01:51] — Normalizacion canonica y reconexion acotada
- **Zonas afectadas**: CacheKeys, RealtimeCacheBridge.normalizeResource, scheduleReconnectSync
- **Cambio realizado**: Extraccion de basename en claves de cache y reconexion filtrada por canal.
- **Motivo**: Alinear CacheKeys con eventos WS del backend y markStaticResource.
- **Estado**: npm run build 0 errores.

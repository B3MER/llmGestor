# Responsabilidad Anatómica: `frontend/src/services/cacheSync.js`

- **QUÉ hace:** Configura `@tanstack/vue-query` (`CacheKeys`, `createServiceQueryClient`) y `RealtimeCacheBridge` con índice dinámico `channelResources`, reconciliación acotada por canal en reconexión (`scheduleReconnectSync`) y direccionamiento explícito `subscribe`/`unsubscribe` por `path`/`channelTarget`.
- **QUÉ tiene PROHIBIDO:** Invalidar canales ajenos ante reconexión de un canal puntual o hardcodear listas cerradas de recursos.
- **Conformidad:** `~/llmGestor/skills/services/cache_sync.blueprint.md` y `~/llmGestor/skills/services/concurrency.blueprint.md` (§2.1).

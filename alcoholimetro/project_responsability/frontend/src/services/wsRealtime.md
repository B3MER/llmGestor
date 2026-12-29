# Responsabilidad Anatómica: `frontend/src/services/wsRealtime.js`

- **QUÉ hace:** Registro multicanal WebSocket por conteo de referencias (`acquire` / `release` idempotente de un solo uso), máquina de 5 estados aislada por canal, *backoff + jitter*, *heartbeat*, captura de token previo para `onUnauthorized(failedToken)` y bus unificado con metadatos `{ path, scope, channel, anchorId }`.
- **QUÉ tiene PROHIBIDO:** Cerrar canales hermanos al abrir uno nuevo, difundir `subscribe(ids)` a ciegas entre múltiples canales activos, o importar caché/UI.
- **Conformidad:** `~/llmGestor/skills/services/ws_realtime.blueprint.md` y `~/llmGestor/skills/services/concurrency.blueprint.md` (§2.1).

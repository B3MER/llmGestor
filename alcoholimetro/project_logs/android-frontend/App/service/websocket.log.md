# Registro de Modificaciones: websocket.ts

### [2026-11-29 15:33] — Soporte determinista para ID numérico 0 en ruta WebSocket
- **Zonas afectadas**: WebSocketClient.connect (línea 43)
- **Cambio realizado**: Sustitución de evaluación truthy id ? por verificación explícita id !== '' && id !== null && id !== undefined
- **Motivo**: Permitir conexión a canal con ID 0 para global_broadcast sin omitir el segmento en la URL
- **Estado**: 0 errores en gatekeeper, verificado

### [2026-12-04 10:32] — Sincronizacion de presencia editing en WS
- **Zonas afectadas**: onmessage, onclose
- **Cambio realizado**: Actualizar useEditingStore en editing_start, editing_stop, updated, deleted y onclose
- **Motivo**: Mantener estado de edicion sincronizado
- **Estado**: ok

### [2026-12-04 12:20] — Homologar WS a {resource, event, data}
- **Zonas afectadas**: onmessage, send
- **Cambio realizado**: Leer resource, event, data directamente sin endsWith/split y enviar {resource, event, data}
- **Motivo**: Alinear contrato WS con backend
- **Estado**: ok

### [2026-12-04 12:23] — Eliminar concatenacion : en WebSocketClient
- **Zonas afectadas**: listeners, emit, on, off, onResource, onmessage
- **Cambio realizado**: Indexar listeners por resource y event directamente sin strings con :
- **Motivo**: Evaluar llaves directas sin parsing
- **Estado**: ok

### [2026-12-04 12:31] — Acceso directo a llaves WS sin fallback ??
- **Zonas afectadas**: ws.onmessage
- **Cambio realizado**: Separar data.recurso_id para editing y data.id para updated/deleted
- **Motivo**: Cumplir regla Zero Fallbacks
- **Estado**: ok

### [2026-12-04 13:22] — Eliminar wrappers globales ws* no usados
- **Zonas afectadas**: exports
- **Cambio realizado**: Remover wsConnect, wsDisconnect, wsOn, wsOff, wsOnResource, wsOnReconnectSync, wsSend, wsSubscribe, wsUnsubscribe
- **Motivo**: Limpiar codigo muerto
- **Estado**: ok

<<<<<<< Updated upstream
### [2026-12-15 14:13] — Deduplicacion de IDs en subscribe
- **Zonas afectadas**: wsService.subscribe
- **Cambio realizado**: Filtrar nuevosIds contra setActual para enviar solo faltantes
- **Motivo**: Evitar reenvio de suscripciones duplicadas en refetches
- **Estado**: PASS

### [2026-12-21 12:48] — Resiliencia WS movil: heartbeat, backoff y refresh de token
- **Zonas afectadas**: WebSocketClient
- **Cambio realizado**: Agregar ping/pong, backoff exponencial con jitter, refresh en 4401 y server_ts para sync_since
- **Motivo**: Evitar sockets colgados y tokens expirados
- **Estado**: ok
=======
### [2026-12-18 22:54] — WS URL dinamica desde useServerConfigStore
- **Zonas afectadas**: getWsBaseUrl
- **Cambio realizado**: Leida URL activa desde useServerConfigStore
- **Motivo**: Reconectar WebSocket al cambiar servidor de pruebas
- **Estado**: 0 errores, verificado.
>>>>>>> Stashed changes

# Registro de Modificaciones: wsRealtime.js

### [2026-12-26 12:08] — Cliente WebSocket con maquina de estados finitos
- **Zonas afectadas**: RealtimeSocketClient
- **Cambio realizado**: FSM de 5 estados, secuencia monotonica, backoff exponencial con jitter, heartbeat acotado, cola idempotente y bus tipado
- **Motivo**: Aplicacion de ws_realtime.blueprint.md
- **Estado**: 0 errores, verificado.

### [2026-12-26 12:26] — Simplificacion KISS de RealtimeClient
- **Zonas afectadas**: RealtimeClient
- **Cambio realizado**: Eliminacion de colas salientes especulativas y mapas duplicados, manteniendo FSM de 5 estados, backoff+jitter y heartbeat
- **Motivo**: Erradicacion de god module respetando ws_realtime.blueprint.md
- **Estado**: 0 errores, verificado.

### [2026-12-27 01:51] — Multicanal WS y resolucion estricta
- **Zonas afectadas**: ChannelConnection, RealtimeClient.resolveChannelPath, subscribe, connect, state
- **Cambio realizado**: Registro multicanal con acquire/release, resolucion univoca de canal y estado DISCONNECTED.
- **Motivo**: Cumplimiento de concurrency.blueprint.md y eliminacion de fallbacks silenciosos.
- **Estado**: npm run build 0 errores.

# Registro de Modificaciones: mixinWS.py

### [2026-12-04 10:32] — Eventos WS editing_start y editing_stop
- **Zonas afectadas**: WSConsumer
- **Cambio realizado**: Manejar editing:start/stop en receive y limpiar locks en disconnect
- **Motivo**: Permitir aviso de tarjeta en edicion sin trabar registros
- **Estado**: ok

### [2026-12-04 11:24] — Snapshot y TTL de presencia editing en WS
- **Zonas afectadas**: WSConsumer, ACTIVE_EDITING
- **Cambio realizado**: Guardar edits activos con TTL 300s y enviar snapshot en connect y subscribe
- **Motivo**: Permitir que nuevas sesiones o reconexiones vean tarjetas en edicion activas
- **Estado**: ok

### [2026-12-04 12:20] — Homologar WS a resource, event, data y reducir duplicacion
- **Zonas afectadas**: emitir_ws, WSConsumer, with_ws
- **Cambio realizado**: Estandarizar canal_id, recurso_id y sobre {resource, event, data}; extraer helpers _to_int, _build_ws_payload, _send_group_sync, _clear_editing_entry, _update_subscriptions, _wrap_mutation
- **Motivo**: Eliminar parsing fragil y reducir codigo duplicado
- **Estado**: ok

### [2026-12-04 12:23] — Eliminar concatenacion : en WS
- **Zonas afectadas**: emitir_ws, emitir_ws_global, with_ws
- **Cambio realizado**: Enviar siempre {resource, event, data} directo sin split ni strings con :
- **Motivo**: Contrato WS limpio por llaves
- **Estado**: ok

### [2026-12-04 12:31] — Eliminar fallback payload.get(message)
- **Zonas afectadas**: WSConsumer.receive
- **Cambio realizado**: Leer event y data directos validando isinstance(data, dict)
- **Motivo**: Cumplir regla Zero Fallbacks
- **Estado**: ok

### [2026-12-16 09:15] — Envolver emisiones WS en transaction.on_commit
- **Zonas afectadas**: wrapper y destroy de with_ws
- **Cambio realizado**: Agregado transaction.on_commit en emitir_ws de create/update/destroy
- **Motivo**: Evitar pre-commit WS race cuando el ViewSet usa transaction.atomic
- **Estado**: PASS

### [2026-12-21 12:48] — Blindaje WS con JWT, Redis y heartbeat
- **Zonas afectadas**: WSConsumer, JWTAuthMiddleware, _guardar_editing_redis
- **Cambio realizado**: Autenticacion JWT, autorizacion por canal, presencia en Redis con TTL, logging y ping/pong
- **Motivo**: Escalar a multi-proceso y redes moviles inestables
- **Estado**: ok

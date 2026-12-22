# Contrato Anatómico de Responsabilidad: ws/

## 1. Identidad y Clasificación
- **Ruta Canónica**: `backend/Helpers/ws/` (`auth.py`, `presence.py`, `emitter.py`, `consumer.py`, `__init__.py`)
- **Subsistema**: `backend` (Django Channels / Redis)
- **Tipo Arquitectónico**: `Realtime WebSocket Subsystem`
- **Descripción**: Middleware JWT ASGI, presencia en Redis con TTL, Consumer y decorador `@with_ws`
- **Proyecto**: `alcoholimetro` (`CSA`)

---

## 2. Qué TIENE PERMITIDO HACER
- Autenticar conexiones WS vía JWT (`JWTAuthMiddleware`) y validar acceso al canal mediante `registrar_autorizador_ws`.
- Gestionar presencia de edición en Redis (`ws:editing:*`) usando `mget` y TTL.
- Emitir eventos tras `transaction.on_commit` con `server_ts` y logging real de errores.

---

## 3. Qué TIENE ESTRICTAMENTE PROHIBIDO HACER
- ❌ PROHIBIDO almacenar presencia o canales en diccionarios en RAM en lugar de Redis.
- ❌ PROHIBIDO importar modelos de `Registros` directamente dentro de `Helpers/ws/`.
- ❌ PROHIBIDO silenciar excepciones con `except Exception: pass` sin log.

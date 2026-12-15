# Contrato Anatómico de Responsabilidad: mixinWS.py

## 1. Identidad y Clasificación
- **Ruta Canónica**: `backend/Helpers/mixinWS.py`
- **Subsistema**: `backend` (Django REST Framework / Python)
- **Tipo Arquitectónico**: `WebSocket Infrastructure & Event Broker`
- **Descripción**: Manejador Centralizado de WebSockets, Channels Consumer y Decorador with_ws
- **Proyecto**: `alcoholimetro` (`CSA`)

---

## 2. Qué TIENE PERMITIDO HACER
- Administrar canales y suscripciones dinámicas en WSConsumer (subscribe/unsubscribe de IDs).
- Emitir eventos a grupos de canales con emitir_ws y a global_broadcast con emitir_ws_global.
- Decorar viewsets con with_ws para filtrado sync_since y emisión estándar.

---

## 3. Qué TIENE ESTRICTAMENTE PROHIBIDO HACER
- ❌ PROHIBIDO enviar payloads que no sean serializables por DjangoJSONEncoder.
- ❌ PROHIBIDO emitir eventos a nombres de canales no registrados en CANALES_PERMITIDOS.
- ❌ PROHIBIDO mutar parámetros del consumer fuera del protocolo WebSocket establecido.

---

## 4. Protocolo de Ejecución para el Agente
1. Verificar conformidad con los límites duros antes de cualquier edición.
2. Comprobar que no se violen las prohibiciones de la sección 3.
3. Validar con gatekeeper (python3 ~/llmGestor/core/universal_gatekeeper.py backend/Helpers/mixinWS.py).
4. Registrar micro-resumen mediante log_recorder.py al concluir.

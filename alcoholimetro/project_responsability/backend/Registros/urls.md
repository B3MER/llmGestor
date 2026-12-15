# Contrato Anatómico de Responsabilidad: urls.py

## 1. Identidad y Clasificación
- **Ruta Canónica**: `backend/Registros/urls.py`
- **Subsistema**: `backend` (Django REST Framework / Python)
- **Tipo Arquitectónico**: `URL & WebSocket Routing`
- **Descripción**: Enrutador REST y Endpoints WebSocket de Registros
- **Proyecto**: `alcoholimetro` (`CSA`)

---

## 2. Qué TIENE PERMITIDO HACER
- Registrar ViewSets en el DefaultRouter con basenames canónicos.
- Exponer rutas para WSConsumer con parámetros de canal e identificador.

---

## 3. Qué TIENE ESTRICTAMENTE PROHIBIDO HACER
- ❌ PROHIBIDO registrar endpoints duplicados o basenames conflictivos con otros módulos.

---

## 4. Protocolo de Ejecución para el Agente
1. Verificar conformidad con los límites duros antes de cualquier edición.
2. Comprobar que no se violen las prohibiciones de la sección 3.
3. Validar con gatekeeper (python3 ~/llmGestor/core/universal_gatekeeper.py backend/Registros/urls.py).
4. Registrar micro-resumen mediante log_recorder.py al concluir.

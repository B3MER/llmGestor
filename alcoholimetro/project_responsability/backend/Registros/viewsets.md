# Contrato Anatómico de Responsabilidad: viewsets.py

## 1. Identidad y Clasificación
- **Ruta Canónica**: `backend/Registros/viewsets.py`
- **Subsistema**: `backend` (Django REST Framework / Python)
- **Tipo Arquitectónico**: `REST API ViewSet Orchestrator`
- **Descripción**: Orquestador de Endpoints REST y Emisión WebSocket de Registros de Alcoholimetría
- **Proyecto**: `alcoholimetro` (`CSA`)

---

## 2. Qué TIENE PERMITIDO HACER
- Orquestar operaciones CRUD y endpoints DRF mediante TemplateViewset.
- Despachar eventos WebSocket cumpliendo con realtime_sync.skill.md (doble emisión para recursos raíz; emisión de hoja para recursos hijos).
- Delegar la serialización a los serializers canónicos del módulo.
- Filtrar consultas mediante clases FilterSet declarativas.
- Formatear respuestas mediante ok_response, created_response, bad_request_response.

---

## 3. Qué TIENE ESTRICTAMENTE PROHIBIDO HACER
- ❌ PROHIBIDO emitir eventos WebSocket a IDs inexistentes o a su propio ID recién nacido antes de estar suscrito.
- ❌ PROHIBIDO duplicar eventos de WebSocket (evitar colisiones entre @with_ws automático y llamadas manuales en perform_*).
- ❌ PROHIBIDO poner lógica de creación en perform_update.
- ❌ PROHIBIDO alterar la firma de serializers de lectura (*SerializerR) rompiendo compatibilidad con el frontend.

---

## 4. Protocolo de Ejecución para el Agente
1. Verificar conformidad con los límites duros antes de cualquier edición.
2. Comprobar que no se violen las prohibiciones de la sección 3.
3. Validar con gatekeeper (python3 ~/llmGestor/core/universal_gatekeeper.py backend/Registros/viewsets.py).
4. Registrar micro-resumen mediante log_recorder.py al concluir.

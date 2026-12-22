# Contrato Anatómico de Responsabilidad: drf_base.py

## 1. Identidad y Clasificación
- **Ruta Canónica**: `backend/Helpers/drf_base.py`
- **Subsistema**: `backend` (Django REST Framework / Python)
- **Tipo Arquitectónico**: `DRF Base ViewSet & Architecture Framework`
- **Descripción**: BaseViewSet, Autenticación JWT, Permisos, Paginación y Control Optimista (`update_at`)
- **Proyecto**: `alcoholimetro` (`CSA`)

---

## 2. Qué TIENE PERMITIDO HACER
- Proveer `BaseViewSet` con autenticación JWT, paginación y soft-delete.
- Verificar concurrencia optimista mediante `verificar_version_update_at`.
- Formatear respuestas homogéneas (`ok_response`, `created_response`, `conflict_response`).

---

## 3. Qué TIENE ESTRICTAMENTE PROHIBIDO HACER
- ❌ PROHIBIDO descartar el payload devuelto por `perform_create` o `perform_update` cuando `verbose=True`.
- ❌ PROHIBIDO realizar borrado físico cuando el modelo cuenta con `soft_delete_field` activo.
- ❌ PROHIBIDO alojar I/O de archivos o lógica de WebSockets aquí (pertenecen a `media.py` y `Helpers/ws/`).

---

## 4. Protocolo de Ejecución para el Agente
1. Verificar conformidad con los límites duros antes de cualquier edición.
2. Registrar micro-resumen mediante `log_recorder.py` al concluir.

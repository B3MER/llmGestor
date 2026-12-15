# Contrato Anatómico de Responsabilidad: mixinsDJRF.py

## 1. Identidad y Clasificación
- **Ruta Canónica**: `backend/Helpers/mixinsDJRF.py`
- **Subsistema**: `backend` (Django REST Framework / Python)
- **Tipo Arquitectónico**: `DRF Base ViewSet & Architecture Framework`
- **Descripción**: Plantilla Base de ViewSets, Manejo de Autenticación, Paginación y Respuestas Estandarizadas
- **Proyecto**: `alcoholimetro` (`CSA`)

---

## 2. Qué TIENE PERMITIDO HACER
- Proveer TemplateViewset con autenticación JWT, ordenamiento y soft-delete.
- Soportar creación masiva y unitaria con transacciones atómicas.
- Integrar paginación personalizada y respuestas homogeneizadas.

---

## 3. Qué TIENE ESTRICTAMENTE PROHIBIDO HACER
- ❌ PROHIBIDO descartar el payload devuelto por perform_create o perform_update si los clientes esperan data en respuesta 200/201.
- ❌ PROHIBIDO realizar borrado físico cuando el modelo cuenta con soft_delete_field activo.

---

## 4. Protocolo de Ejecución para el Agente
1. Verificar conformidad con los límites duros antes de cualquier edición.
2. Comprobar que no se violen las prohibiciones de la sección 3.
3. Validar con gatekeeper (python3 ~/llmGestor/core/universal_gatekeeper.py backend/Helpers/mixinsDJRF.py).
4. Registrar micro-resumen mediante log_recorder.py al concluir.

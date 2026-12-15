# Contrato Anatómico de Responsabilidad: response.py

## 1. Identidad y Clasificación
- **Ruta Canónica**: `backend/Helpers/response.py`
- **Subsistema**: `backend` (Django REST Framework / Python)
- **Tipo Arquitectónico**: `HTTP Response Standardizer`
- **Descripción**: Fábrica de Respuestas HTTP Estandarizadas de la API
- **Proyecto**: `alcoholimetro` (`CSA`)

---

## 2. Qué TIENE PERMITIDO HACER
- Generar respuestas consistentes (ok_response, created_response, bad_request_response, etc.).
- Garantizar que toda respuesta incluya llaves message, code y data.

---

## 3. Qué TIENE ESTRICTAMENTE PROHIBIDO HACER
- ❌ PROHIBIDO devolver respuestas HTTP con códigos discordantes al estándar REST.

---

## 4. Protocolo de Ejecución para el Agente
1. Verificar conformidad con los límites duros antes de cualquier edición.
2. Comprobar que no se violen las prohibiciones de la sección 3.
3. Validar con gatekeeper (python3 ~/llmGestor/core/universal_gatekeeper.py backend/Helpers/response.py).
4. Registrar micro-resumen mediante log_recorder.py al concluir.

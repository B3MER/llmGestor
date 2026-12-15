# Contrato Anatómico de Responsabilidad: validators.py

## 1. Identidad y Clasificación
- **Ruta Canónica**: `backend/Helpers/validators.py`
- **Subsistema**: `backend` (Django REST Framework / Python)
- **Tipo Arquitectónico**: `Validation Rules Engine`
- **Descripción**: Validadores Reutilizables de Modelo y Serializador
- **Proyecto**: `alcoholimetro` (`CSA`)

---

## 2. Qué TIENE PERMITIDO HACER
- Validar formatos específicos (RFC, CURP, placas, números de empleado).
- Lanzar ValidationError con mensajes claros y descriptivos.

---

## 3. Qué TIENE ESTRICTAMENTE PROHIBIDO HACER
- ❌ PROHIBIDO capturar errores de validación silenciándolos sin notificación al cliente.

---

## 4. Protocolo de Ejecución para el Agente
1. Verificar conformidad con los límites duros antes de cualquier edición.
2. Comprobar que no se violen las prohibiciones de la sección 3.
3. Validar con gatekeeper (python3 ~/llmGestor/core/universal_gatekeeper.py backend/Helpers/validators.py).
4. Registrar micro-resumen mediante log_recorder.py al concluir.

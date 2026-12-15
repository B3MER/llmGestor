# Contrato Anatómico de Responsabilidad: signals.py

## 1. Identidad y Clasificación
- **Ruta Canónica**: `backend/Registros/signals.py`
- **Subsistema**: `backend` (Django REST Framework / Python)
- **Tipo Arquitectónico**: `Django Signals Broker`
- **Descripción**: Señales Django para Efectos Transaccionales Asíncronos
- **Proyecto**: `alcoholimetro` (`CSA`)

---

## 2. Qué TIENE PERMITIDO HACER
- Escuchar eventos post_save y post_delete atómicos.
- Usar transaction.on_commit para coordinar tareas secundarias.

---

## 3. Qué TIENE ESTRICTAMENTE PROHIBIDO HACER
- ❌ PROHIBIDO introducir ciclos infinitos de guardado con save() recursivos.
- ❌ PROHIBIDO realizar operaciones bloqueantes de red síncronas en el handler de la señal.

---

## 4. Protocolo de Ejecución para el Agente
1. Verificar conformidad con los límites duros antes de cualquier edición.
2. Comprobar que no se violen las prohibiciones de la sección 3.
3. Validar con gatekeeper (python3 ~/llmGestor/core/universal_gatekeeper.py backend/Registros/signals.py).
4. Registrar micro-resumen mediante log_recorder.py al concluir.

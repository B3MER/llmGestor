# Contrato Anatómico de Responsabilidad: filters.py

## 1. Identidad y Clasificación
- **Ruta Canónica**: `backend/Registros/filters.py`
- **Subsistema**: `backend` (Django REST Framework / Python)
- **Tipo Arquitectónico**: `Django FilterSet Layer`
- **Descripción**: Filtros Declarativos Django-Filter para Registros
- **Proyecto**: `alcoholimetro` (`CSA`)

---

## 2. Qué TIENE PERMITIDO HACER
- Definir filtros declarativos por fecha, jornada, comision, turno y campos booleanos.
- Optimizar consultas evitando filtros n+1.

---

## 3. Qué TIENE ESTRICTAMENTE PROHIBIDO HACER
- ❌ PROHIBIDO mutar registros dentro de los métodos de filtrado.
- ❌ PROHIBIDO omitir el filtrado por campo activo cuando aplique soft delete.

---

## 4. Protocolo de Ejecución para el Agente
1. Verificar conformidad con los límites duros antes de cualquier edición.
2. Comprobar que no se violen las prohibiciones de la sección 3.
3. Validar con gatekeeper (python3 ~/llmGestor/core/universal_gatekeeper.py backend/Registros/filters.py).
4. Registrar micro-resumen mediante log_recorder.py al concluir.

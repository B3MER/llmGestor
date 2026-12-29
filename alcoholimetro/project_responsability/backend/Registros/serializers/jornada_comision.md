# Contrato Anatómico de Responsabilidad: `jornada_comision.py`

## 1. Identidad y Clasificación
- **Ruta Canónica**: `backend/Registros/serializers/jornada_comision.py`
- **Clasificación**: `Domain Serializers Layer`
- **Proyecto**: `alcoholimetro` (`CSA`)

## 2. Qué TIENE PERMITIDO HACER
- Serializar y validar `AlcJornada`, `AlcUbicacionComision`, `AlcJornadaPersonal` y `AlcJornadaPersonalApoyo` exponiendo campos SSOT (`descripcion`, `servicio_tipo_id`, `ubicacion_completa`, `personal_count`).

## 3. Qué TIENE ESTRICTAMENTE PROHIBIDO HACER
- ❌ PROHIBIDO: Omitir validaciones transaccionales de comisión abierta/unicidad o duplicar reglas de dominio de `Registros.models`.

## 4. Conformidad Declarativa
- Debe cumplir con `agentic_pragmatism_standards.skill.md`.

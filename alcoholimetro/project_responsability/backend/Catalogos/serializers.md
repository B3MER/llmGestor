# Contrato Anatómico de Responsabilidad: `serializers.py`

## 1. Identidad y Clasificación
- **Ruta Canónica**: `backend/Catalogos/serializers.py`
- **Clasificación**: `Domain Serializers Layer`
- **Proyecto**: `alcoholimetro` (`CSA`)

## 2. Qué TIENE PERMITIDO HACER
- Serializar catálogos exponiendo `descripcion` canónica desde `descripcion_opcion` y validar entradas con `Helpers.validators`.

## 3. Qué TIENE ESTRICTAMENTE PROHIBIDO HACER
- ❌ PROHIBIDO: Duplicar formateo que pertenece al modelo o introducir efectos colaterales en serialización.

## 4. Conformidad Declarativa
- Debe cumplir con `agentic_pragmatism_standards.skill.md`.

# Contrato Anatómico de Responsabilidad: `filters.py`

## 1. Identidad y Clasificación
- **Ruta Canónica**: `backend/Helpers/filters.py`
- **Clasificación**: `Cross-Cutting FilterSet Infrastructure`
- **Proyecto**: `alcoholimetro` (`CSA`)

## 2. Qué TIENE PERMITIDO HACER
- Proveer filtros transversales por palabras e inclusión priorizada de opción activa (`include_id`) respetando `get_queryset()`.

## 3. Qué TIENE ESTRICTAMENTE PROHIBIDO HACER
- ❌ PROHIBIDO: Mutar registros en consultas, omitir restricciones de seguridad del queryset base o acoplar reglas de negocio de una app específica.

## 4. Conformidad Declarativa
- Debe cumplir con `agentic_pragmatism_standards.skill.md`.

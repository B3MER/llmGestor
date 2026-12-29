# Contrato Anatómico de Responsabilidad: `filters.py`

## 1. Identidad y Clasificación
- **Ruta Canónica**: `backend/Catalogos/filters.py`
- **Clasificación**: `Django FilterSet Layer`
- **Proyecto**: `alcoholimetro` (`CSA`)

## 2. Qué TIENE PERMITIDO HACER
- Declarar filtros server-side (`activo`, `search`, `include_id` y atributos relacionales) para catálogos.

## 3. Qué TIENE ESTRICTAMENTE PROHIBIDO HACER
- ❌ PROHIBIDO: Mutar estado, duplicar utilidades de `Helpers.filters` o introducir consultas N+1.

## 4. Conformidad Declarativa
- Debe cumplir con `agentic_pragmatism_standards.skill.md`.

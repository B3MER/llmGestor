# Contrato Anatómico de Responsabilidad: `ComisionFilterCriteria.js`

## 1. Identidad y Clasificación
- **Ruta Canónica**: `frontend/src/views/jornadas/serviciosPersonal/domain/ComisionFilterCriteria.js`
- **Clasificación**: `OOP Criteria / Query Object`
- **Proyecto**: `alcoholimetro` (`CSA`)

## 2. Qué TIENE PERMITIDO HACER
- Encapsular filtros server-side, paginación, debounce único con `onScopeDispose`, reseteo atómico de página y serialización `toQueryParams`.

## 3. Qué TIENE ESTRICTAMENTE PROHIBIDO HACER
- ❌ PROHIBIDO: Filtrar colecciones en memoria (`.filter()`), importar componentes visuales o ejecutar peticiones HTTP.

## 4. Conformidad Declarativa
- Debe cumplir con `agentic_pragmatism_standards.skill.md`.

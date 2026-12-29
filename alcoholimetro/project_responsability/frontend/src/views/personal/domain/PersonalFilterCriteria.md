# Contrato Anatómico de Responsabilidad: `PersonalFilterCriteria.js`

## 1. Identidad y Clasificación
- **Ruta Canónica**: `frontend/src/views/personal/domain/PersonalFilterCriteria.js`
- **Clasificación**: `Filter Specification / Query Object`
- **Proyecto**: `alcoholimetro` (`CSA`)

## 2. Qué TIENE PERMITIDO HACER
- Gestionar criterios reactivos de busqueda (`search` con debounce y limpieza en `onScopeDispose`), `activo`, `cargoId`, `areaAdscripcionId`, paginacion y serializacion limpia `toQueryParams`.

## 3. Qué TIENE ESTRICTAMENTE PROHIBIDO HACER
- ❌ PROHIBIDO: Inyectar opciones sinteticas (`TODOS`), ejecutar llamadas HTTP o acoplar componentes de UI.

## 4. Conformidad Declarativa
- Debe cumplir con `agentic_pragmatism_standards.skill.md`.

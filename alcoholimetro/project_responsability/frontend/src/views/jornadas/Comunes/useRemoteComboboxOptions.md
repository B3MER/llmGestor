# Contrato Anatómico de Responsabilidad: `useRemoteComboboxOptions.js`

## 1. Identidad y Clasificación
- **Ruta Canónica**: `frontend/src/views/jornadas/Comunes/useRemoteComboboxOptions.js`
- **Clasificación**: `Remote Searchable Catalog Composable`
- **Proyecto**: `alcoholimetro` (`CSA`)

## 2. Qué TIENE PERMITIDO HACER
- Consultar catálogos paginados vía `ResourceController` con `AbortSignal`, debounce limpiado en `onScopeDispose` y fijación de opción seleccionada (`include_id`).

## 3. Qué TIENE ESTRICTAMENTE PROHIBIDO HACER
- ❌ PROHIBIDO: Concatenar etiquetas en cliente con `.map()`, usar `mergeCurrentOption` o dejar timers activos fuera del `effectScope`.

## 4. Conformidad Declarativa
- Debe cumplir con `resource_crud.blueprint.md`, `agentic_pragmatism_standards.skill.md`.

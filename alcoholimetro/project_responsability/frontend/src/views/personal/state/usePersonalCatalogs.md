# Contrato Anatómico de Responsabilidad: `usePersonalCatalogs.js`

## 1. Identidad y Clasificación
- **Ruta Canónica**: `frontend/src/views/personal/state/usePersonalCatalogs.js`
- **Clasificación**: `Remote Catalog Composable`
- **Proyecto**: `alcoholimetro` (`CSA`)

## 2. Qué TIENE PERMITIDO HACER
- Proveer selectores remotos perezosos (`useRemoteComboboxOptions`) para `catalogos/cargo` y `catalogos/adscripcion` con `include_id` anclado tanto en filtros como en formulario.

## 3. Qué TIENE ESTRICTAMENTE PROHIBIDO HACER
- ❌ PROHIBIDO: Cargar catalogos masivos sin busqueda remota o disparar peticiones cuando el panel/modal esta cerrado.

## 4. Conformidad Declarativa
- Debe cumplir con `agentic_pragmatism_standards.skill.md, cache_sync.blueprint.md`.

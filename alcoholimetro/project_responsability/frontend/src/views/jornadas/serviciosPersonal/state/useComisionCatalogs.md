# Contrato Anatómico de Responsabilidad: `useComisionCatalogs.js`

## 1. Identidad y Clasificación
- **Ruta Canónica**: `frontend/src/views/jornadas/serviciosPersonal/state/useComisionCatalogs.js`
- **Clasificación**: `CQRS Lazy Catalog Queries`
- **Proyecto**: `alcoholimetro` (`CSA`)

## 2. Qué TIENE PERMITIDO HACER
- Orquestar catálogos diferidos y buscables (`servicio`, `sector` independiente para filtro y formulario, `codigo_postal`, `personal`, `vehiculo`).

## 3. Qué TIENE ESTRICTAMENTE PROHIBIDO HACER
- ❌ PROHIBIDO: Descargar catálogos al montar la vista antes de abrir filtros/modal o compartir estado de búsqueda entre barra de filtros y formulario.

## 4. Conformidad Declarativa
- Debe cumplir con `resource_crud.blueprint.md`, `jornadas.blueprint.md`.

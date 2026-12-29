# Contrato Anatómico de Responsabilidad: `ComisionFilterBar.vue`

## 1. Identidad y Clasificación
- **Ruta Canónica**: `frontend/src/views/jornadas/serviciosPersonal/components/ComisionFilterBar.vue`
- **Clasificación**: `Filter Section Component`
- **Proyecto**: `alcoholimetro` (`CSA`)

## 2. Qué TIENE PERMITIDO HACER
- Capturar criterios de filtrado server-side enlazados a `ComisionFilterCriteria` con alineación `items-start`.

## 3. Qué TIENE ESTRICTAMENTE PROHIBIDO HACER
- ❌ PROHIBIDO: Filtrar datos localmente o compartir estado efímero de búsqueda con formularios del modal.

## 4. Conformidad Declarativa
- Debe cumplir con `forms.blueprint.md`, `jornadas.blueprint.md`.

# Contrato Anatómico de Responsabilidad: `ComisionCollectionSection.vue`

## 1. Identidad y Clasificación
- **Ruta Canónica**: `frontend/src/views/jornadas/serviciosPersonal/components/ComisionCollectionSection.vue`
- **Clasificación**: `Collection & Pagination Section Component`
- **Proyecto**: `alcoholimetro` (`CSA`)

## 2. Qué TIENE PERMITIDO HACER
- Proyectar `CardSkeleton`, error de carga, estados `Empty` bifurcados, `ResponsiveGrid` de `ComisionCard` y `Pagination`.

## 3. Qué TIENE ESTRICTAMENTE PROHIBIDO HACER
- ❌ PROHIBIDO: Contener lógica de red, recalcular conteos de personal o mezclar estados vacíos con y sin filtros.

## 4. Conformidad Declarativa
- Debe cumplir con `list.blueprint.md`, `skeletons.blueprint.md`, `jornadas.blueprint.md`.

# Contrato Anatómico de Responsabilidad: `PersonalCollectionSection.vue`

## 1. Identidad y Clasificación
- **Ruta Canónica**: `frontend/src/views/personal/components/PersonalCollectionSection.vue`
- **Clasificación**: `Collection Section Presentation Component`
- **Proyecto**: `alcoholimetro` (`CSA`)

## 2. Qué TIENE PERMITIDO HACER
- Bifurcar estados de carga (`CardSkeleton`), error de red (`Reintentar`), vacio con filtros (`Limpiar filtros`), padron vacio (`Nuevo personal`) y grilla responsiva (`ResponsiveGrid` + `Pagination`).

## 3. Qué TIENE ESTRICTAMENTE PROHIBIDO HACER
- ❌ PROHIBIDO: Mezclar estados vacios ambiguos o realizar consultas HTTP propias.

## 4. Conformidad Declarativa
- Debe cumplir con `agentic_pragmatism_standards.skill.md, list.blueprint.md`.

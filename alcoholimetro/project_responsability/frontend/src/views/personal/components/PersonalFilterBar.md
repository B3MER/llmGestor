# Contrato Anatómico de Responsabilidad: `PersonalFilterBar.vue`

## 1. Identidad y Clasificación
- **Ruta Canónica**: `frontend/src/views/personal/components/PersonalFilterBar.vue`
- **Clasificación**: `Filter Bar Presentation Component`
- **Proyecto**: `alcoholimetro` (`CSA`)

## 2. Qué TIENE PERMITIDO HACER
- Renderizar buscador compacto, controles de limpieza/apertura de panel/alta condicionada a `canCreate`, y panel colapsable con grid `items-start` para `Estado` (solo `is_superuser`), `Cargo` y `Area de adscripcion`.

## 3. Qué TIENE ESTRICTAMENTE PROHIBIDO HACER
- ❌ PROHIBIDO: Ejecutar llamadas HTTP directas o mostrar filtro de `Inactivos` a usuarios no superusuarios.

## 4. Conformidad Declarativa
- Debe cumplir con `agentic_pragmatism_standards.skill.md, forms.blueprint.md`.

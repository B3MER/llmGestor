# Contrato Anatómico de Responsabilidad: `PersonalCard.vue`

## 1. Identidad y Clasificación
- **Ruta Canónica**: `frontend/src/views/personal/components/PersonalCard.vue`
- **Clasificación**: `Domain Card Presentation Component`
- **Proyecto**: `alcoholimetro` (`CSA`)

## 2. Qué TIENE PERMITIDO HACER
- Presentar un elemento de personal respetando la jerarquia posicional de `ComisionCard.vue` (`border-l-4` `check-foreground`/`uncheck-foreground`, cabecera con icono + nombre + acciones `Pencil`/`Trash2`/`RotateCcw`, fila de `Badge`, cargo/adscripcion y pie con `ChevronRight`).

## 3. Qué TIENE ESTRICTAMENTE PROHIBIDO HACER
- ❌ PROHIBIDO: Usar tokens `day`/`night`, `primary`/`secondary` o `static`, o ejecutar mutaciones directamente.

## 4. Conformidad Declarativa
- Debe cumplir con `agentic_pragmatism_standards.skill.md, list.blueprint.md`.

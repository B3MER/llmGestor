# Contrato Anatómico de Responsabilidad: `PersonalDetailPanel.vue`

## 1. Identidad y Clasificación
- **Ruta Canónica**: `frontend/src/views/personal/components/PersonalDetailPanel.vue`
- **Clasificación**: `Detail Panel Presentation Component`
- **Proyecto**: `alcoholimetro` (`CSA`)

## 2. Qué TIENE PERMITIDO HACER
- Renderizar la ficha operativa de solo lectura en el modal usando `Badge` de estatus, acciones rapidas (`Pencil`, `Trash2`, `RotateCcw`) y `KeyValueList` sin exponer metadatos internos (`id`, `version`).

## 3. Qué TIENE ESTRICTAMENTE PROHIBIDO HACER
- ❌ PROHIBIDO: Exponer `ID` o `version`, incluir inputs editables o ejecutar mutaciones directamente.

## 4. Conformidad Declarativa
- Debe cumplir con `agentic_pragmatism_standards.skill.md, list.blueprint.md`.

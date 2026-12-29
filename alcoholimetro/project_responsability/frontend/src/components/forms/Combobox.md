# Contrato Anatómico de Responsabilidad: `Combobox.vue`

## 1. Identidad y Clasificación
- **Ruta Canónica**: `frontend/src/components/forms/Combobox.vue`
- **Clasificación**: `Adaptive Form Control Component`
- **Proyecto**: `alcoholimetro` (`CSA`)

## 2. Qué TIENE PERMITIDO HACER
- Renderizar selector buscable sobre `FieldShell` con búsqueda local o remota (`remoteSearch`, `update:search`), retención de etiqueta seleccionada y aislamiento de tecla `Escape`.

## 3. Qué TIENE ESTRICTAMENTE PROHIBIDO HACER
- ❌ PROHIBIDO: Ejecutar llamadas HTTP directas, dejar listeners globales tras desmontar o propagar `Escape` hacia modales padres cuando el desplegable está abierto.

## 4. Conformidad Declarativa
- Debe cumplir con `forms.blueprint.md`, `agentic_pragmatism_standards.skill.md`.

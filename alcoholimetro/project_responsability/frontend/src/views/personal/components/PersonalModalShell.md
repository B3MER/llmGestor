# Contrato Anatómico de Responsabilidad: `PersonalModalShell.vue`

## 1. Identidad y Clasificación
- **Ruta Canónica**: `frontend/src/views/personal/components/PersonalModalShell.vue`
- **Clasificación**: `Modal Shell Presentation Component`
- **Proyecto**: `alcoholimetro` (`CSA`)

## 2. Qué TIENE PERMITIDO HACER
- Contener en un unico `OverlayModal` los modos `DETAIL`, `CREATE` y `EDIT`, con navegacion de retorno (`ArrowLeft`), manejo de error de carga y pie `ActionBar`.

## 3. Qué TIENE ESTRICTAMENTE PROHIBIDO HACER
- ❌ PROHIBIDO: Montar multiples `OverlayModal` simultaneos o permitir cierre por backdrop cuando `isDirty` o `isSaving` estan activos.

## 4. Conformidad Declarativa
- Debe cumplir con `agentic_pragmatism_standards.skill.md, layout.blueprint.md`.

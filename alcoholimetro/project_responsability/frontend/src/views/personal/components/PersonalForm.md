# Contrato Anatómico de Responsabilidad: `PersonalForm.vue`

## 1. Identidad y Clasificación
- **Ruta Canónica**: `frontend/src/views/personal/components/PersonalForm.vue`
- **Clasificación**: `Mutation Form Presentation Component`
- **Proyecto**: `alcoholimetro` (`CSA`)

## 2. Qué TIENE PERMITIDO HACER
- Gestionar el formulario `vee-validate` + `zod` para alta y edicion con `ModalFormFeedback` (`409` y banner inline), mapeo de `fieldErrors` (`useFormServerErrors`), `Combobox` remotos y grid `items-start`.

## 3. Qué TIENE ESTRICTAMENTE PROHIBIDO HACER
- ❌ PROHIBIDO: Ejecutar llamadas HTTP directas fuera del workspace o usar `items-end` en grids con `FieldShell`.

## 4. Conformidad Declarativa
- Debe cumplir con `agentic_pragmatism_standards.skill.md, mutation_form.skill.md, error_binding.skill.md`.

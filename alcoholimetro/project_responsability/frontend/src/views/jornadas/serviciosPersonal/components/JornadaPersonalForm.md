# Contrato Anatómico de Responsabilidad: `JornadaPersonalForm.vue`

## 1. Identidad y Clasificación
- **Ruta Canónica**: `frontend/src/views/jornadas/serviciosPersonal/components/JornadaPersonalForm.vue`
- **Clasificación**: `VeeValidate + Zod Entity Form (JornadaPersonal)`
- **Proyecto**: `alcoholimetro` (`CSA`)

## 2. Qué TIENE PERMITIDO HACER
- Gestionar asignación y edición de roles/vehículo de `JornadaPersonal` con `Combobox` remotos y validación compuesta de roles en Zod.

## 3. Qué TIENE ESTRICTAMENTE PROHIBIDO HACER
- ❌ PROHIBIDO: Invocar `useQueryClient`, concatenar opciones en cliente o usar terminología ambigua (`unidades`).

## 4. Conformidad Declarativa
- Debe cumplir con `forms.blueprint.md`, `jornadas.blueprint.md`, `agentic_pragmatism_standards.skill.md`.

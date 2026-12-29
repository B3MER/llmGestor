# Contrato Anatómico de Responsabilidad: `ComisionForm.vue`

## 1. Identidad y Clasificación
- **Ruta Canónica**: `frontend/src/views/jornadas/serviciosPersonal/components/ComisionForm.vue`
- **Clasificación**: `VeeValidate + Zod Entity Form (Comision)`
- **Proyecto**: `alcoholimetro` (`CSA`)

## 2. Qué TIENE PERMITIDO HACER
- Gestionar captura sintáctica, `baseline` determinista, fijación `pinSelectedId` en catálogos remotos y envío parcial de `Comision`.

## 3. Qué TIENE ESTRICTAMENTE PROHIBIDO HACER
- ❌ PROHIBIDO: Invocar `useQueryClient`, usar `mergeCurrentOption` o relajar validaciones requeridas en edición.

## 4. Conformidad Declarativa
- Debe cumplir con `forms.blueprint.md`, `jornadas.blueprint.md`, `agentic_pragmatism_standards.skill.md`.

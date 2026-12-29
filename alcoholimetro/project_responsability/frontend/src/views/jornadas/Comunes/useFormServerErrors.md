# Contrato Anatómico de Responsabilidad: `useFormServerErrors.js`

## 1. Identidad y Clasificación
- **Ruta Canónica**: `frontend/src/views/jornadas/Comunes/useFormServerErrors.js`
- **Clasificación**: `Form Error Adapter Composable`
- **Proyecto**: `alcoholimetro` (`CSA`)

## 2. Qué TIENE PERMITIDO HACER
- Enlazar reactivamente `ServiceError.fieldErrors` hacia `setErrors` de VeeValidate y proyectar `bannerError` determinista.

## 3. Qué TIENE ESTRICTAMENTE PROHIBIDO HACER
- ❌ PROHIBIDO: Duplicar estado con `ref` mutables, ocultar errores de dominio no mapeados o interceptar conflictos `409`.

## 4. Conformidad Declarativa
- Debe cumplir con `agentic_pragmatism_standards.skill.md`.

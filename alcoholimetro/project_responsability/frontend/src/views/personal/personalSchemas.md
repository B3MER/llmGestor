# Contrato Anatómico de Responsabilidad: `personalSchemas.js`

## 1. Identidad y Clasificación
- **Ruta Canónica**: `frontend/src/views/personal/personalSchemas.js`
- **Clasificación**: `Domain Contract & Schema Mapper`
- **Proyecto**: `alcoholimetro` (`CSA`)

## 2. Qué TIENE PERMITIDO HACER
- Definir constantes de estado y permisos Django (`Registros.*_personal`), esquema Zod `personalSchema` alineado con `PersonalSerializerCU`, formateador de nombre completo y adaptadores `buildPersonalInitialValues` / `toPersonalWritePayload`.

## 3. Qué TIENE ESTRICTAMENTE PROHIBIDO HACER
- ❌ PROHIBIDO: Realizar peticiones de red, mutar estado reactivo de Vue o incluir valores sinteticos como `TODOS`.

## 4. Conformidad Declarativa
- Debe cumplir con `agentic_pragmatism_standards.skill.md, mutation_form.skill.md`.

# Contrato Anatómico de Responsabilidad: `comisionSchemas.js`

## 1. Identidad y Clasificación
- **Ruta Canónica**: `frontend/src/views/jornadas/serviciosPersonal/comisionSchemas.js`
- **Clasificación**: `Zod Syntactic Contracts & Form Hydrators`
- **Proyecto**: `alcoholimetro` (`CSA`)

## 2. Qué TIENE PERMITIDO HACER
- Definir `comisionSchema`, `jornadaPersonalSchema` e inicializadores deterministas desde contratos `*SerializerR`.

## 3. Qué TIENE ESTRICTAMENTE PROHIBIDO HACER
- ❌ PROHIBIDO: Relajar llaves foráneas requeridas con `.nullable()` defensivo en edición o usar helpers polimórficos sobre relaciones planas.

## 4. Conformidad Declarativa
- Debe cumplir con `jornadas.blueprint.md`, `agentic_pragmatism_standards.skill.md`.

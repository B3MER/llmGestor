# Contrato Anatómico de Responsabilidad: `jornadaCatalogs.js`

## 1. Identidad y Clasificación
- **Ruta Canónica**: `frontend/src/views/jornadas/Comunes/jornadaCatalogs.js`
- **Clasificación**: `Immutable Visual Domain Catalogs`
- **Proyecto**: `alcoholimetro` (`CSA`)

## 2. Qué TIENE PERMITIDO HACER
- Declarar catálogos inmutables de turnos, estados booleanos de comisión y metadatos visuales de roles de `JornadaPersonal`.

## 3. Qué TIENE ESTRICTAMENTE PROHIBIDO HACER
- ❌ PROHIBIDO: Definir helpers polimórficos defensivos (`obtenerIdO`, `obtenerDescripcionO`, `unwrap*`) u opciones sintéticas `'TODOS'`.

## 4. Conformidad Declarativa
- Debe cumplir con `jornadas.blueprint.md`, `agentic_pragmatism_standards.skill.md`.

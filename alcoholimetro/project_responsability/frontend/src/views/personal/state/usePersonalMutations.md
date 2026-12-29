# Contrato Anatómico de Responsabilidad: `usePersonalMutations.js`

## 1. Identidad y Clasificación
- **Ruta Canónica**: `frontend/src/views/personal/state/usePersonalMutations.js`
- **Clasificación**: `Mutation State Composable`
- **Proyecto**: `alcoholimetro` (`CSA`)

## 2. Qué TIENE PERMITIDO HACER
- Ejecutar `create`, `patch` parcial (`baseline` + `version` con manejo de `EMPTY_PATCH` y `409 CONFLICT`), baja logica `remove` (`version`) y reactivacion `POST .../activar/` (`version`), invalidando `CacheKeys.lists(personalResource.path)`.

## 3. Qué TIENE ESTRICTAMENTE PROHIBIDO HACER
- ❌ PROHIBIDO: Enviar payloads completos en `PATCH`, asumir respuesta verbosa en `create` (`data: null`) o silenciar errores de servidor.

## 4. Conformidad Declarativa
- Debe cumplir con `agentic_pragmatism_standards.skill.md, mutation_form.skill.md, concurrency.blueprint.md`.

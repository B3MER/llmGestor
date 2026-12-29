# Contrato Anatómico de Responsabilidad: `useJornadaPersonalMutations.js`

## 1. Identidad y Clasificación
- **Ruta Canónica**: `frontend/src/views/jornadas/serviciosPersonal/state/useJornadaPersonalMutations.js`
- **Clasificación**: `CQRS Atomic Command Layer (JornadaPersonal)`
- **Proyecto**: `alcoholimetro` (`CSA`)

## 2. Qué TIENE PERMITIDO HACER
- Ejecutar asignación, `patch` parcial (`{ baseline, version }`) y retiro Single-Flight de `JornadaPersonal`, actualizando reactivamente `personal_count` de la comisión padre.

## 3. Qué TIENE ESTRICTAMENTE PROHIBIDO HACER
- ❌ PROHIBIDO: Permitir envíos concurrentes mientras `isPending` esté activo o mutar estado visual fuera de `ComisionModalMachine`.

## 4. Conformidad Declarativa
- Debe cumplir con `resource_crud.blueprint.md`, `concurrency.blueprint.md`.

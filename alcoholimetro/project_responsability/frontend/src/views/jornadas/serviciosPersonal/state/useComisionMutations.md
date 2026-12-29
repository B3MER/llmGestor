# Contrato Anatómico de Responsabilidad: `useComisionMutations.js`

## 1. Identidad y Clasificación
- **Ruta Canónica**: `frontend/src/views/jornadas/serviciosPersonal/state/useComisionMutations.js`
- **Clasificación**: `CQRS Atomic Command Layer (Comision)`
- **Proyecto**: `alcoholimetro` (`CSA`)

## 2. Qué TIENE PERMITIDO HACER
- Ejecutar creación, `patch` parcial (`{ baseline, version }`) y retiro Single-Flight de `Comision`, reconciliando caché en 1 viaje HTTP vía `RealtimeCacheBridge`.

## 3. Qué TIENE ESTRICTAMENTE PROHIBIDO HACER
- ❌ PROHIBIDO: Encadenar `create -> retrieve`, recalcular `extractDirtyFields` fuera de `ResourceController.patch` o disparar `refetch` circulares en `409`.

## 4. Conformidad Declarativa
- Debe cumplir con `resource_crud.blueprint.md`, `concurrency.blueprint.md`.

# Contrato Anatómico de Responsabilidad: `useComisionQueries.js`

## 1. Identidad y Clasificación
- **Ruta Canónica**: `frontend/src/views/jornadas/serviciosPersonal/state/useComisionQueries.js`
- **Clasificación**: `CQRS Operational Read Layer`
- **Proyecto**: `alcoholimetro` (`CSA`)

## 2. Qué TIENE PERMITIDO HACER
- Ejecutar lecturas con `{ signal }` conservando sobres canónicos, sincronizar suscripciones WS de IDs visibles, cargar `jornada-personal` bajo demanda e hidratar edición en queryKey aislada.

## 3. Qué TIENE ESTRICTAMENTE PROHIBIDO HACER
- ❌ PROHIBIDO: Descargar masivamente `jornada-personal` por jornada, agrupar con `new Map()` en memoria o mezclar `SerializerL` con `SerializerR`.

## 4. Conformidad Declarativa
- Debe cumplir con `cache_sync.blueprint.md`, `ws_realtime.blueprint.md`, `jornadas.blueprint.md`.

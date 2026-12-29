# Contrato Anatómico de Responsabilidad: `useJornadaContext.js`

## 1. Identidad y Clasificación
- **Ruta Canónica**: `frontend/src/views/jornadas/Comunes/useJornadaContext.js`
- **Clasificación**: `Shared Domain Context Composable`
- **Proyecto**: `alcoholimetro` (`CSA`)

## 2. Qué TIENE PERMITIDO HACER
- Consultar `registros/jornada` conservando el sobre canónico para `RealtimeCacheBridge`, resolver jornada activa/seleccionada y gestionar el canal WS `'system'` con `onScopeDispose`.

## 3. Qué TIENE ESTRICTAMENTE PROHIBIDO HACER
- ❌ PROHIBIDO: Acoplar consultas o paginación de sub-recursos (`jornada-comision`) o transformar el sobre del caché rompiendo `mutateEnvelopeList`.

## 4. Conformidad Declarativa
- Debe cumplir con `jornadas.blueprint.md`, `cache_sync.blueprint.md`.

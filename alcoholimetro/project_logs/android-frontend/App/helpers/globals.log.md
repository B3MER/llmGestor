# Registro de Modificaciones: globals.ts

### [2026-12-01 10:47] — Centralizacion de utilidades de formulario y useServerErrors
- **Zonas afectadas**: globals.ts, index.ts
- **Cambio realizado**: Agregados useServerErrors, esValorVacio, limpiarPayload, obtenerIdO y obtenerDescripcionO en @/App/helpers
- **Motivo**: Evitar logica dispersa en types/index.ts y centralizar errores de servidor por campo
- **Estado**: 0 errores

### [2026-12-01 10:53] — Migracion de esTurnoDiurno y esTurnoNocturno a globals
- **Zonas afectadas**: globals.ts, index.ts
- **Cambio realizado**: Agregadas esTurnoDiurno y esTurnoNocturno en @/App/helpers y removidas de types/index.ts
- **Motivo**: Dejar types/index.ts libre de funciones utilitarias
- **Estado**: 0 errores

### [2026-12-01 11:31] — Agregado hook useRefreshControl
- **Zonas afectadas**: globals.ts, index.ts
- **Cambio realizado**: Hook useRefreshControl para centralizar pull-to-refresh manual y isRefetching
- **Motivo**: Estandarizar RefreshControl en pantallas *Inicial
- **Estado**: 0 errores

### [2026-12-04 07:41] — Manejo de 409 Conflict en errorHandler
- **Zonas afectadas**: errorHandler
- **Cambio realizado**: AlertaPill warning especifica para HTTP 409
- **Motivo**: Notificar conflicto de edicion concurrente
- **Estado**: 0 errores

### [2026-12-04 13:17] — Eliminar funcion muerta debounce
- **Zonas afectadas**: debounce
- **Cambio realizado**: Remover debounce de globals.ts y su export en index.ts
- **Motivo**: Eliminar codigo muerto sin uso en la app
- **Estado**: ok

### [2026-12-04 13:39] — Eliminar limpiarPayload y esValorVacio
- **Zonas afectadas**: globals.ts, helpers/index.ts
- **Cambio realizado**: Remover limpiarPayload y esValorVacio sin uso tras mover transformaciones a Zod
- **Motivo**: Reducir codigo muerto en helpers
- **Estado**: ok

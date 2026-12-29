# Registro de Modificaciones: jornadaActual.ts

### [2026-12-09 09:04] — Consulta de comisiones abiertas para técnicos entre jornadas
- **Zonas afectadas**: consultarComisionesJornada
- **Cambio realizado**: Técnicos consultan servicio_activo=True independiente de jornadaIdActual; admin filtra por jornadaIdActual
- **Motivo**: Permitir a técnicos seguir viendo puntos en bahía aunque inicie una nueva jornada
- **Estado**: Completado

### [2026-12-11 13:59] — Helper formatearOpcionComision
- **Zonas afectadas**: jornadaActual.ts
- **Cambio realizado**: Agregado formatearOpcionComision ({servicio} - {clave} (Diurno/Nocturno))
- **Motivo**: Homologar selects de punto/comisión en vistas PC
- **Estado**: OK

### [2026-12-14 10:21] — Helper consultarResumenJornada
- **Zonas afectadas**: EMPTY_RESUMEN_JORNADA y consultarResumenJornada
- **Cambio realizado**: Centralizado fetch de jornada-resumen para vistas web
- **Motivo**: Evitar duplicación en 3.1, 3.2, 3.3 y 3.4
- **Estado**: OK

### [2026-12-14 10:28] — Actualizar EMPTY_RESUMEN_JORNADA
- **Zonas afectadas**: EMPTY_RESUMEN_JORNADA
- **Cambio realizado**: Reemplazados campos redundantes por no_infractores
- **Motivo**: Alinear contrato con backend
- **Estado**: OK

### [2026-12-15 07:42] — KISS/Zero Fallbacks en jornadaActual.ts
- **Zonas afectadas**: consultarResumenJornada y consultarComisionesJornada
- **Cambio realizado**: Quitado fallback en consultarResumenJornada y lógica de permisos en consultarComisionesJornada
- **Motivo**: Delegar reglas de permisos al backend
- **Estado**: OK

### [2026-12-15 11:22] — Evitar rafaga WS en Web (isFocused + debounce)
- **Zonas afectadas**: useEffect WS
- **Cambio realizado**: Se agrego guarda isFocused y crearInvalidacionDebounced(200ms) en listeners WS Web
- **Motivo**: Evitar 4+ GET /jornada-resumen/ simultaneos ante 1 PATCH movil
- **Estado**: OK

### [2026-12-18 21:06] — Renombrado a formatoComision sin parentesis
- **Zonas afectadas**: formatoComision
- **Cambio realizado**: Renombrado formatearOpcionComision a formatoComision y cambiado retorno a base turno sin parentesis
- **Motivo**: Estandarizar formato de comision en una sola linea
- **Estado**: 0 errores, verificado.

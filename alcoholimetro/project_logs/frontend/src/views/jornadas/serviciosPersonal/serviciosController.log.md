# Registro de Modificaciones: serviciosController.js

### [2026-12-27 01:51] — Controlador serviciosPersonal y Toast
- **Zonas afectadas**: useServiciosPersonalController, showToast, retrieve, mutations
- **Cambio realizado**: Hidratacion retrieve(id), extractDirtyFields, 409 CONFLICT y variantes Toast validas.
- **Motivo**: Evitar undefined style.container en Toast y soportar flat_relations.
- **Estado**: npm run build 0 errores.

### [2026-12-27 02:07] — Filtros opcionales con null sin TODOS
- **Zonas afectadas**: TURNO_FILTRO_OPTIONS, ESTADO_FILTRO_OPTIONS, sectoresFiltroOptions, resetFilters
- **Cambio realizado**: Eliminacion de opcion sintetica TODOS usando null y placeholder + clearable, manteniendo Jornada en jornadaActiva.
- **Motivo**: Regla Zero Fallbacks y estandar de filtros en PROJECT_RULES.md.
- **Estado**: npm run build 0 errores.

### [2026-12-27 02:40] — Auditoria 5 iteraciones: contratos, WS, fieldErrors y UX
- **Zonas afectadas**: jornadaController, serviciosSchemas, serviciosController, FormBodies, ServicioCard, ServicioModal, ServiciosPersonalView
- **Cambio realizado**: Coord null, fieldErrors en formularios, diff WS unsubscribe, limpieza timer, eventos deleted sin falsos positivos y empty states.
- **Motivo**: Resolucion integral de hallazgos P0 y P1 de las 5 iteraciones.
- **Estado**: npm run build 0 errores.

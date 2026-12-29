# Registro de Modificaciones: IncidenciasInicial.web.tsx

### [2026-12-11 13:54] — Vista PC de Incidencias (módulo 3.3 solo lectura)
- **Zonas afectadas**: IncidenciasInicial.web.tsx
- **Cambio realizado**: Implementado Title, InfoCard, filtros Jornada/Punto/Resultado/Buscar, tarjetas IncidenciaCard solo lectura, Pagination servidor y WS estable
- **Motivo**: Crear interfaz web solo lectura para módulo 3.3 Incidencias
- **Estado**: OK

### [2026-12-11 13:59] — Formato de punto con turno y Sheet IncidenciasInfo
- **Zonas afectadas**: opcionesComision, IncidenciaCard, IncidenciasInfo
- **Cambio realizado**: Conectado formatearOpcionComision y apertura de IncidenciasInfo al seleccionar tarjeta
- **Motivo**: Homologar select de punto y habilitar vista de detalle en Incidencias PC
- **Estado**: OK

### [2026-12-14 10:21] — InfoCards desde jornada-resumen
- **Zonas afectadas**: InfoCard y WS
- **Cambio realizado**: Conectados InfoCards a resumen_consolidado (pruebas/negativas/positivos) e invalidación WS
- **Motivo**: Mantener KPIs independientes de Resultado y Buscar
- **Estado**: OK

### [2026-12-14 10:28] — InfoCards desde aplicaciones/no_infractores/infractores
- **Zonas afectadas**: InfoCards
- **Cambio realizado**: Conectados KPIs a aplicaciones, no_infractores e infractores
- **Motivo**: Usar campos canónicos de resumen_consolidado
- **Estado**: OK

### [2026-12-14 14:58] — Esperar jornadaIdActual en jornada-resumen
- **Zonas afectadas**: useQuery jornada-resumen
- **Cambio realizado**: Agregado !cargandoJornadas && jornadaIdActual !== null en enabled
- **Motivo**: Evitar petición jornada-resumen sin ?jornada= en técnicos
- **Estado**: OK

### [2026-12-15 09:14] — Inline de variables y funciones de un solo uso (A.2)
- **Zonas afectadas**: Componente/utilidad
- **Cambio realizado**: Se eliminaron variables, wrappers y constantes de un solo uso pasandolas inline
- **Motivo**: Simplificacion sin afectar memoizacion ni logica de negocio
- **Estado**: OK

### [2026-12-15 11:22] — Evitar rafaga WS en Web (isFocused + debounce)
- **Zonas afectadas**: useEffect WS
- **Cambio realizado**: Se agrego guarda isFocused y crearInvalidacionDebounced(200ms) en listeners WS Web
- **Motivo**: Evitar 4+ GET /jornada-resumen/ simultaneos ante 1 PATCH movil
- **Estado**: OK

### [2026-12-15 11:27] — Agregar guarda isFocused en listeners WS Web
- **Zonas afectadas**: useEffect WS
- **Cambio realizado**: Se agrego if (!isFocused) return en listeners WS de pantallas web (y uso de consultarResumenJornada en AvanzadaInicial.web)
- **Motivo**: Evitar peticiones duplicadas de pestañas web ocultas sin crear sobre-logica
- **Estado**: OK

<<<<<<< Updated upstream
### [2026-12-17 15:23] — Homologar vista web con estandar Inicial.web
- **Zonas afectadas**: hayFiltrosActivos, contenedor de filtros, memo
- **Cambio realizado**: Extraido hayFiltrosActivos, alineado contenedor con items-end y envuelto export en memo
- **Motivo**: Cumplir estandar Inicial.web
- **Estado**: PASS

### [2026-12-18 13:03] — Renderizar tarjetas de incidencias en WebCardGrid
- **Zonas afectadas**: IncidenciasInicialWeb
- **Cambio realizado**: Envuelto listado y skeleton en WebCardGrid cols=3
- **Motivo**: Adaptar 3.3 web a grilla responsive de tarjetas
- **Estado**: PASS

### [2026-12-18 13:46] — Migracion de WebCardGrid a CardGrid
- **Zonas afectadas**: IncidenciasInicialWeb
- **Cambio realizado**: Reemplazado import y uso de WebCardGrid por CardGrid tras revertir unificacion 3.3.
- **Motivo**: Compatibilidad con CardGrid en stage
- **Estado**: PASS
=======
### [2026-12-18 21:06] — Actualizado import y uso de formatoComision
- **Zonas afectadas**: opcionesComision
- **Cambio realizado**: Renombrado formatearOpcionComision a formatoComision
- **Motivo**: Homologar con utilitario estandar
- **Estado**: 0 errores, verificado.
>>>>>>> Stashed changes

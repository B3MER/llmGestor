# Registro de Modificaciones: AvanzadaInicial.web.tsx

### [2026-12-11 15:36] — Vista PC de Avanzada (módulo 3.4 solo lectura)
- **Zonas afectadas**: AvanzadaInicial.web.tsx
- **Cambio realizado**: Implementado Title, InfoCard, filtros Jornada/Punto/Vista, tablas Consolidado General y Desglose de Pruebas, TransporteTable solo lectura, Pagination 25/50/100 y WS estable
- **Motivo**: Crear interfaz web solo lectura para módulo 3.4 Avanzada
- **Estado**: OK

### [2026-12-14 09:24] — Consumir /jornada-incidencia/resumen/ y DataTable
- **Zonas afectadas**: AvanzadaInicial.web.tsx
- **Cambio realizado**: Reemplazadas 3 consultas y cálculos en JS por 1 petición a jornada-incidencia/resumen y DataTable para transportes
- **Motivo**: Delegar cálculo completo al backend
- **Estado**: OK

### [2026-12-14 09:33] — Quitar tipo_transporte_id de TransporteResumenItem
- **Zonas afectadas**: TransporteResumenItem y DataTable
- **Cambio realizado**: Eliminado tipo_transporte_id y usado item.tipo_transporte en keyExtractor
- **Motivo**: Alinear contrato limpio con endpoint resumen
- **Estado**: OK

### [2026-12-14 09:43] — Apuntar a jornada-resumen
- **Zonas afectadas**: useQuery resumen
- **Cambio realizado**: Cambiado endpoint a jornada-resumen
- **Motivo**: Consumir endpoint dedicado de resumen
- **Estado**: OK

### [2026-12-14 09:52] — Agregar accessor en COLUMNAS_TRANSPORTE
- **Zonas afectadas**: COLUMNAS_TRANSPORTE
- **Cambio realizado**: Agregado accessor a cada columna de DataTable
- **Motivo**: Corregir celdas N/A en Desglose por Tipo de Transporte
- **Estado**: OK

### [2026-12-14 10:03] — Restaurar optimizaciones 71f4513/2176dfd y usar tipos canónicos
- **Zonas afectadas**: AvanzadaInicial.web.tsx
- **Cambio realizado**: Restaurados isSuperUser, jornadaIdActual desde caché, queryKey catalogo, listeners WS sin useFocusEffect, header Filtros con Limpiar filtros e importación desde ../types
- **Motivo**: Evitar peticiones en cascada/dobles y cumplir contrato de tipos
- **Estado**: OK

### [2026-12-14 10:05] — Eliminar Pagination en Avanzada PC
- **Zonas afectadas**: AvanzadaInicial.web.tsx
- **Cambio realizado**: Eliminado Pagination, estados paginaActual/pageSize y slice de transportes; DataTable consume resumen.transportes directo
- **Motivo**: Simplificar vista agrupada sin paginación innecesaria
- **Estado**: OK

### [2026-12-14 10:21] — Actualizar claves resumen_consolidado y resumen_transporte
- **Zonas afectadas**: AvanzadaInicial.web.tsx
- **Cambio realizado**: Actualizado acceso a resumen_consolidado y resumen_transporte
- **Motivo**: Alinear con nuevo contrato de jornada-resumen
- **Estado**: OK

### [2026-12-14 10:28] — Actualizar EMPTY_RESUMEN
- **Zonas afectadas**: EMPTY_RESUMEN
- **Cambio realizado**: Reemplazados campos redundantes por no_infractores
- **Motivo**: Alinear contrato con backend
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
### [2026-12-15 14:13] — Deduplicacion de listeners WS y cobertura de conductor
- **Zonas afectadas**: useEffect listeners WS
- **Cambio realizado**: Eliminados unsubPrueba/Remision/Ontario/Designado y agregado unsubConductor
- **Motivo**: Evitar rafagas multiples de GET jornada-resumen y cubrir cambios de conductor
- **Estado**: PASS

### [2026-12-17 15:23] — Homologar vista web con estandar Inicial.web
- **Zonas afectadas**: hayFiltrosActivos, contenedor de filtros, memo
- **Cambio realizado**: Extraido hayFiltrosActivos, alineado contenedor con items-end y envuelto export en memo
- **Motivo**: Cumplir estandar Inicial.web
- **Estado**: PASS

### [2026-12-25 07:24] — Pase quirurgico POO KISS DRY sin fallbacks
- **Zonas afectadas**: Servicios, queries, mutaciones y tipado estricto
- **Cambio realizado**: Migrado a ApiResource/ApiGateway/RealtimeClient con AbortSignal, eliminado useRefreshControl/obtenerIdO/obtenerDescripcionO/casts as/any y fallbacks ciegos
- **Motivo**: Homologacion final pre-produccion POO + KISS + Zero Fallbacks
- **Estado**: 0 errores tsc --noEmit, verificado.
=======
### [2026-12-18 21:06] — Actualizado import y uso de formatoComision
- **Zonas afectadas**: opcionesComision
- **Cambio realizado**: Renombrado formatearOpcionComision a formatoComision
- **Motivo**: Homologar con utilitario estandar
- **Estado**: 0 errores, verificado.
>>>>>>> Stashed changes

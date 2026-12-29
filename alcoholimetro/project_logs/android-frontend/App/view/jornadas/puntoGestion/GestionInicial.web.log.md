# Registro de Modificaciones: GestionInicial.web.tsx

### [2026-12-11 13:35] — Vista PC de Estado de Fuerza (solo lectura)
- **Zonas afectadas**: GestionInicial.web.tsx
- **Cambio realizado**: Implementado Title, 6 InfoCard, filtros Jornada/Punto/Grupo, tarjetas AlcoholimetroPersonal/ApoyoCard sin edición/borrado, Pagination 25/50/100 y WS estable
- **Motivo**: Cumplir estructura PC de Estado de Fuerza
- **Estado**: OK

### [2026-12-11 13:46] — Formato homologado en select de puntos
- **Zonas afectadas**: opcionesComision
- **Cambio realizado**: Cambiado formato a {servicio} - {clave}
- **Motivo**: Homologar selects de punto con variable - clave
- **Estado**: OK

### [2026-12-11 13:59] — Usar formatearOpcionComision en select Punto/Comisión
- **Zonas afectadas**: opcionesComision
- **Cambio realizado**: Conectado formatearOpcionComision con turno Diurno/Nocturno
- **Motivo**: Homologar formato de puntos en Estado de Fuerza PC
- **Estado**: OK

### [2026-12-14 10:21] — InfoCards desde jornada-resumen
- **Zonas afectadas**: InfoCard y WS
- **Cambio realizado**: Conectados InfoCards a resumen_fuerza e invalidación WS
- **Motivo**: Mantener KPIs independientes de filtro Grupo
- **Estado**: OK

### [2026-12-14 10:59] — Enviar page_size: 200 en Estado de Fuerza
- **Zonas afectadas**: useQuery jornada-personal y jornada-personal-apoyo
- **Cambio realizado**: Agregado page_size: 200 a ambas consultas
- **Motivo**: Evitar corte de PaginacionMediana (25) frente a los InfoCard
- **Estado**: OK

### [2026-12-14 11:10] — Quitar page_size redundante
- **Zonas afectadas**: useQuery jornada-personal y jornada-personal-apoyo
- **Cambio realizado**: Eliminado page_size: 100 explícito al usar el default de PaginacionGrande
- **Motivo**: Evitar parámetro redundante en consultas
- **Estado**: OK

### [2026-12-14 11:24] — Enviar unicos=true cuando comisionFiltro es TODOS
- **Zonas afectadas**: useQuery jornada-personal y jornada-personal-apoyo
- **Cambio realizado**: Agregado params.unicos = true cuando comisionIdFiltro es null
- **Motivo**: Mostrar personal único en Estado de Fuerza global
- **Estado**: OK

### [2026-12-14 11:35] — Pasar puntoLabel a ApoyoCard y AlcoholimetroPersonal
- **Zonas afectadas**: comisionLabelMap y listado
- **Cambio realizado**: Mapeado comision id con formatearOpcionComision y pasado como puntoLabel
- **Motivo**: Mostrar punto - clave (turno) en cada tarjeta de Estado de Fuerza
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

### [2026-12-18 13:03] — Renderizar tarjetas de estado de fuerza en WebCardGrid
- **Zonas afectadas**: GestionInicialWeb
- **Cambio realizado**: Envuelto listado y skeleton en WebCardGrid cols=3
- **Motivo**: Adaptar 3.2 web a grilla responsive de tarjetas
- **Estado**: PASS

### [2026-12-18 13:46] — Migracion de WebCardGrid a CardGrid
- **Zonas afectadas**: GestionInicialWeb
- **Cambio realizado**: Reemplazado import y uso de WebCardGrid por CardGrid tras revertir unificacion 3.2.
- **Motivo**: Compatibilidad con CardGrid en stage
- **Estado**: PASS

### [2026-12-25 07:24] — Pase quirurgico POO KISS DRY sin fallbacks
- **Zonas afectadas**: Servicios, queries, mutaciones y tipado estricto
- **Cambio realizado**: Migrado a ApiResource/ApiGateway/RealtimeClient con AbortSignal, eliminado useRefreshControl/obtenerIdO/obtenerDescripcionO/casts as/any y fallbacks ciegos
- **Motivo**: Homologacion final pre-produccion POO + KISS + Zero Fallbacks
- **Estado**: 0 errores tsc --noEmit, verificado.
=======
### [2026-12-18 19:14] — Orden de InfoCards en web 3.2
- **Zonas afectadas**: Resumen InfoCards
- **Cambio realizado**: Ordenado InfoCards: Estado de fuerza -> Unidades -> Alcoholimetro -> UPC -> UPM -> Ateneas
- **Motivo**: Homologar orden con movil
- **Estado**: 0 errores, verificado.

### [2026-12-18 21:06] — Actualizado import y uso de formatoComision
- **Zonas afectadas**: comisionesMap, opcionesComision
- **Cambio realizado**: Renombrado formatearOpcionComision a formatoComision
- **Motivo**: Homologar con utilitario estandar
- **Estado**: 0 errores, verificado.
>>>>>>> Stashed changes

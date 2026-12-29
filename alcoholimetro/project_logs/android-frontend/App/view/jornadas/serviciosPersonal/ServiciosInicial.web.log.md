# Registro de Modificaciones: ServiciosInicial.web.tsx

### [2026-12-11 10:31] — Modulo 3.1 web en formato tabla y panel
- **Zonas afectadas**: ServiciosInicialWeb
- **Cambio realizado**: Implementa vista de escritorio para 3.1 con InfoCard, Pills, buscador, tabla de servicios con guard de presencia y reutilizacion de formularios/detalle sobre Sheet.web
- **Motivo**: Habilitar CRUD 3.1 en PC
- **Estado**: Completado

### [2026-12-11 11:43] — Estructura web 3.1 con Title, filtros en Card y Pagination
- **Zonas afectadas**: ServiciosInicialWeb
- **Cambio realizado**: Usa Title, JornadaInfoHeader nativo, Card de filtros con SelectInput de jornada y turno, TextInput de busqueda, boton Nuevo servicio, AlcoholimetroServicioCard y Pagination
- **Motivo**: Alinear interfaz 3.1 web al flujo solicitado
- **Estado**: Completado

### [2026-12-11 11:50] — Ajuste InfoCard y filtros PC
- **Zonas afectadas**: KPIs y barra de filtros
- **Cambio realizado**: Restaurada fila horizontal de 4 InfoCard y alineados Jornada, Turno, Buscar y Nuevo servicio a h-[38px]
- **Motivo**: Homologar diseño PC de 3.1 Servicios y Personal
- **Estado**: OK

### [2026-12-11 11:59] — Responsive filtros y sin texto Activa
- **Zonas afectadas**: opcionesJornada y Card filtros
- **Cambio realizado**: Quitado texto (Activa) y ajustado wrap responsive en filtros PC
- **Motivo**: Evitar desbordamiento horizontal en pantallas angostas
- **Estado**: OK

### [2026-12-11 12:11] — Filtros en una sola fila con TextInput y Button
- **Zonas afectadas**: Card de filtros
- **Cambio realizado**: Usado TextInput de components y Button en la misma fila flex-row items-end
- **Motivo**: Alineación horizontal en PC sin saltos de línea
- **Estado**: OK

### [2026-12-11 12:31] — Alineación estable con error o limit en filtros
- **Zonas afectadas**: Card de filtros
- **Cambio realizado**: Cambiado items-end por items-start y mt-6 en Button
- **Motivo**: Evitar que error o maxLength desalineen los campos en la fila
- **Estado**: OK

### [2026-12-11 12:46] — Paginación dinámica 25/50/100
- **Zonas afectadas**: Estado pageSize y Pagination
- **Cambio realizado**: Reemplazado PAGE_SIZE fijo por estado pageSize (25 default) conectado a Pagination
- **Motivo**: Permitir cambiar cantidad de registros mostrados en PC
- **Estado**: OK

### [2026-12-11 13:02] — Filtros y paginación conectados al backend
- **Zonas afectadas**: Filtros Card, useQuery jornada-comision y Pagination
- **Cambio realizado**: Quitado Buscar; agregados Turno (servicio_tipo), Servicio (servicio_activo), Sector (Comboboxes), Código Postal (debounce 350ms) y paginación servidor con page/page_size/count
- **Motivo**: Filtrado y paginación real en servidor
- **Estado**: OK

### [2026-12-11 13:13] — WS estable con diff subscribe/unsubscribe y filtros en 2 filas
- **Zonas afectadas**: Conexión WS y Card de filtros
- **Cambio realizado**: Separado connect estable de diff subscribe/unsubscribe al filtrar; filtros en fila 1 responsive y botón Nuevo servicio abajo a la derecha
- **Motivo**: Evitar reconexiones WS al filtrar y mejorar layout responsive
- **Estado**: OK

### [2026-12-11 13:17] — Conexión WS fija en 0 y keepPreviousData
- **Zonas afectadas**: useQuery jornada-comision y connect WS
- **Cambio realizado**: Conectado WS comision/0/ una sola vez al enfocar y agregado placeholderData: keepPreviousData
- **Motivo**: Eliminar WSDISCONNECT/WSCONNECT al filtrar o paginar
- **Estado**: OK

### [2026-12-11 13:46] — Soft delete activo=true en sector
- **Zonas afectadas**: sectoresCatalogo
- **Cambio realizado**: Agregado activo: true en catalogosGet adscripcion
- **Motivo**: Evitar mostrar sectores eliminados en select de filtro
- **Estado**: OK

### [2026-12-14 10:21] — InfoCards desde jornada-resumen
- **Zonas afectadas**: InfoCard y WS
- **Cambio realizado**: Conectados InfoCards a resumen_servicios e invalidación WS
- **Motivo**: Mantener KPIs independientes de filtros de lista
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
### [2026-12-17 13:02] — Agregar cierre/inicio de jornada en barra de acciones web
- **Zonas afectadas**: useMutation jornada/alternar y barra Filtros
- **Cambio realizado**: Agregados botones Finalizar/Iniciar jornada para isSuperUser junto a Nuevo servicio con fallback offline
- **Motivo**: Permitir control de jornada desde web siguiendo flujo UX del selector
- **Estado**: PASS

### [2026-12-17 15:23] — Homologar vista web con estandar Inicial.web
- **Zonas afectadas**: hayFiltrosActivos, Button Nuevo servicio, contenedor de filtros, memo
- **Cambio realizado**: Extraido hayFiltrosActivos, agregado icon={Plus} en Nuevo servicio, alineado contenedor con items-end y envuelto export en memo
- **Motivo**: Cumplir estandar Inicial.web
- **Estado**: PASS

### [2026-12-17 15:38] — Corregir alineacion de Codigo Postal en fila de filtros con items-start
- **Zonas afectadas**: ServiciosInicialWeb filtros
- **Cambio realizado**: Cambiado items-end por items-start en el contenedor de filtros
- **Motivo**: Evitar que el contador 0/5 desplace el input hacia arriba
- **Estado**: PASS

### [2026-12-17 15:47] — Retirar icono de boton Nuevo servicio
- **Zonas afectadas**: ServiciosInicialWeb
- **Cambio realizado**: Eliminado icon={Plus} de Nuevo servicio
- **Motivo**: Homologar botones de creacion web sin icono
- **Estado**: PASS

### [2026-12-18 13:03] — Renderizar tarjetas de servicios en WebCardGrid
- **Zonas afectadas**: ServiciosInicialWeb
- **Cambio realizado**: Envuelto listado y skeleton en WebCardGrid cols=3
- **Motivo**: Adaptar 3.1 web a grilla responsive de tarjetas
- **Estado**: PASS

### [2026-12-18 13:46] — Migracion de WebCardGrid a CardGrid
- **Zonas afectadas**: ServiciosInicialWeb
- **Cambio realizado**: Reemplazado import y uso de WebCardGrid por CardGrid tras revertir unificacion 3.1.
- **Motivo**: Compatibilidad con CardGrid en stage
- **Estado**: PASS

### [2026-12-21 12:10] — Bloquear creacion y edicion en jornada finalizada para no superusuarios
- **Zonas afectadas**: handleEditComision, Nuevo servicio
- **Cambio realizado**: Validar jornadaSeleccionada.jornada_activa antes de abrir modal
- **Motivo**: Evitar 400 Bad Request al intentar editar puntos en jornadas cerradas
- **Estado**: ok

### [2026-12-25 07:24] — Pase quirurgico POO KISS DRY sin fallbacks
- **Zonas afectadas**: Servicios, queries, mutaciones y tipado estricto
- **Cambio realizado**: Migrado a ApiResource/ApiGateway/RealtimeClient con AbortSignal, eliminado useRefreshControl/obtenerIdO/obtenerDescripcionO/casts as/any y fallbacks ciegos
- **Motivo**: Homologacion final pre-produccion POO + KISS + Zero Fallbacks
- **Estado**: 0 errores tsc --noEmit, verificado.
=======
### [2026-12-18 21:06] — Estandarizado formatoComision en alerta de eliminacion
- **Zonas afectadas**: alertaBasica
- **Cambio realizado**: Reemplazada concatenacion manual por formatoComision(comision)
- **Motivo**: Estandarizar formato de comision en una sola linea
- **Estado**: 0 errores, verificado.
>>>>>>> Stashed changes

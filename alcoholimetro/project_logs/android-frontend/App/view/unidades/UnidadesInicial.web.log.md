# Registro de Modificaciones: UnidadesInicial.web.tsx

### [2026-12-17 13:51] — Vista principal de Unidades con filtros, KPIs y WS en vivo
- **Zonas afectadas**: UnidadesInicialWeb
- **Cambio realizado**: Implementada vista con busqueda debounced, filtros por catalogo, confirmacion de baja y listener WS unidad
- **Motivo**: Gestion integral de unidades oficiales en web
- **Estado**: PASS

### [2026-12-17 14:41] — Corregir extraccion de resp.data y resp.count en queryFn de unidad
- **Zonas afectadas**: queryFn unidad
- **Cambio realizado**: Extraer results desde resp.data (array) y count desde resp.count retornando { results, count }
- **Motivo**: Corregir TypeError unidadesPage.results is undefined
- **Estado**: PASS

### [2026-12-17 14:54] — Integrar UnidadesInfoWeb al dar clic en fila
- **Zonas afectadas**: Estados infoVisible/infoId y render
- **Cambio realizado**: Conectado handleInfo con UnidadesInfoWeb y salto directo a edicion
- **Motivo**: Mostrar ficha con imagen al seleccionar unidad
- **Estado**: PASS

### [2026-12-17 15:05] — Filtro TODOS e invalidacion post-mutacion
- **Zonas afectadas**: estadoFiltro, limpiarFiltros, hayFiltrosActivos, mutationDelete
- **Cambio realizado**: Cambiado estadoFiltro inicial/limpieza a TODOS y forzada invalidacion de ['unidad'] y ['detail', 'unidad'] en mutationDelete.onSuccess
- **Motivo**: Mostrar unidades activas e inactivas y refrescar tabla tras mutaciones sin WS
- **Estado**: PASS

### [2026-12-17 15:11] — Agregar mutacion y confirmacion para activar unidades inactivas
- **Zonas afectadas**: mutationActivate, handleActivate, UnidadesTablaWeb
- **Cambio realizado**: Agregada mutacion PATCH con activo: true y confirmacion alertaBasica para reactivar unidades inactivas
- **Motivo**: Permitir reactivar unidades desactivadas desde la tabla
- **Estado**: PASS

### [2026-12-17 15:23] — Homologar filtros y boton Limpiar filtros con estandar Inicial.web
- **Zonas afectadas**: Button Limpiar filtros, SelectInput, Comboboxes
- **Cambio realizado**: Eliminado variant=ghost de Limpiar filtros y corregido onChange de Estado/Marca/TipoUso/Estatus para extraer opt.id sin fallback
- **Motivo**: Corregir bug [object Object] en 3 filtros y homologar boton Limpiar filtros
- **Estado**: PASS

### [2026-12-17 15:38] — Alinear fila de filtros con items-start
- **Zonas afectadas**: UnidadesInicialWeb filtros
- **Cambio realizado**: Cambiado items-end por items-start en el contenedor de filtros
- **Motivo**: Homologar alineacion superior en filas responsive
- **Estado**: PASS

### [2026-12-17 15:47] — Retirar icono de boton Nueva unidad
- **Zonas afectadas**: UnidadesInicialWeb
- **Cambio realizado**: Eliminado icon={Plus} de Nueva unidad
- **Motivo**: Homologar botones de creacion web sin icono
- **Estado**: PASS

### [2026-12-17 15:51] — Consumir resumen real de servidor en InfoCards
- **Zonas afectadas**: UnidadesInicialWeb
- **Cambio realizado**: Reemplazado conteo por pagina por query ['unidad', 'resumen', filtrosConsulta] contra unidad/resumen
- **Motivo**: Mostrar total, activas e inactivas reales del filtro activo
- **Estado**: PASS

### [2026-12-18 08:18] — Leer actives e inactives de la respuesta paginada unica
- **Zonas afectadas**: UnidadesInicialWeb
- **Cambio realizado**: Eliminado segundo useQuery de resumen y leidos count/actives/inactives directo de GET unidad
- **Motivo**: Reducir a 1 sola peticion HTTP por consulta de filtros
- **Estado**: PASS

### [2026-12-18 10:16] — Reemplazar UnidadesTablaWeb por UnidadesCardsWeb
- **Zonas afectadas**: UnidadesInicialWeb
- **Cambio realizado**: Sustituido import y render de UnidadesTablaWeb por UnidadesCardsWeb tras eliminar UnidadesTabla.web.tsx
- **Motivo**: Mostrar unidades en tarjetas
- **Estado**: PASS

### [2026-12-18 10:23] — Igualar ancho responsive de todos los filtros de Unidades
- **Zonas afectadas**: UnidadesInicialWeb filtros
- **Cambio realizado**: Homologados los 5 filtros con min-w-[180px] flex-1
- **Motivo**: Dar el mismo ancho responsive a todos los filtros superiores
- **Estado**: PASS

### [2026-12-25 07:24] — Pase quirurgico POO KISS DRY sin fallbacks
- **Zonas afectadas**: Servicios, queries, mutaciones y tipado estricto
- **Cambio realizado**: Migrado a ApiResource/ApiGateway/RealtimeClient con AbortSignal, eliminado useRefreshControl/obtenerIdO/obtenerDescripcionO/casts as/any y fallbacks ciegos
- **Motivo**: Homologacion final pre-produccion POO + KISS + Zero Fallbacks
- **Estado**: 0 errores tsc --noEmit, verificado.

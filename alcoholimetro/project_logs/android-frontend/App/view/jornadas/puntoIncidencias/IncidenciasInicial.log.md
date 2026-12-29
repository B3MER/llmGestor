# Registro de Modificaciones: IncidenciasInicial.tsx

### [2026-12-08 10:06] — Integración de Sheet Conductores y Vehículos en Opciones
- **Zonas afectadas**: opcionesMenu, pendientesSheetVisible, handleDeleteConductor, handleDeleteVehiculo
- **Cambio realizado**: Agregada opción en menú flotante y conexión de edición/eliminación para conductores y vehículos sin prueba
- **Motivo**: Gestionar registros pendientes desde Opciones sin mezclar pills de pruebas
- **Estado**: Completado

### [2026-12-10 10:23] — Eliminacion de modal duplicado y useCallback en 3.3
- **Zonas afectadas**: IncidenciasInicial
- **Cambio realizado**: Retira comisionInfoVisible y AlcoholimetroServicioGestion duplicado y envuelve abrirDetalle/handleEditPrueba/handleDeletePrueba con useCallback
- **Motivo**: Optimizar rendimiento y eliminar trabajo muerto en 3.3
- **Estado**: Completado

### [2026-12-10 10:34] — Montaje condicional de sheets y forms en 3.3
- **Zonas afectadas**: Render de modales
- **Cambio realizado**: Monta IncidenciasInfo, IncidenciasTicketForm, IncidenciasPendientesSheet, IncidenciasConductorForm e IncidenciasVehiculoForm solo cuando estan visibles
- **Motivo**: Reducir uso de RAM en reposo
- **Estado**: Completado

### [2026-12-10 13:25] — Restaura montaje directo de sheets en 3.3
- **Zonas afectadas**: Render de modales
- **Cambio realizado**: Retira envoltura condicional {visible && ...} para conservar animacion de cierre de Sheet
- **Motivo**: Recuperar transicion suave de cierre
- **Estado**: Completado

### [2026-12-01 10:18] — Orquestacion de retrieve e invalidacion en IncidenciasInicial
- **Zonas afectadas**: IncidenciasInicial.tsx
- **Cambio realizado**: Consulta retrieve con registrosGetId para jornada-prueba e invalidacion en onSuccess
- **Motivo**: Alinear modulo 3.4 con patron List/Detail y Smart Container
- **Estado**: 0 errores

### [2026-12-01 11:18] — Aislamiento de queryKey detail y refetchType none
- **Zonas afectadas**: IncidenciasInicial.tsx
- **Cambio realizado**: Cambio a ['detail', ...] y refetchType: 'none' al invalidar
- **Motivo**: Evitar refetch duplicado de retrieve por WS y cierre de modal
- **Estado**: 0 errores

### [2026-12-01 13:18] — Centralizacion de orquestacion de conductor y vehiculo en IncidenciasInicial
- **Zonas afectadas**: IncidenciasInicial.tsx
- **Cambio realizado**: Movimiento de queries de listas, retrieve de conductor/vehiculo, deletes, WS y modales desde IncidenciasTicketForm
- **Motivo**: Cumplir regla de separacion Smart Container vs Mutation Leaf en 3.4
- **Estado**: 0 errores

### [2026-12-02 08:40] — Guard wsService.socket?.readyState !== 1 en onSuccess de conductor y vehiculo
- **Zonas afectadas**: IncidenciasInicial.tsx
- **Cambio realizado**: Condicionamiento de invalidacion activa de prueba/listas en onSuccess a wsService.socket?.readyState !== 1
- **Motivo**: Evitar doble GET de jornada-prueba/{id} cuando el WebSocket ya esta abierto
- **Estado**: 0 errores

### [2026-12-02 08:44] — Guard WS en deletePruebaMutation
- **Zonas afectadas**: IncidenciasInicial.tsx
- **Cambio realizado**: Condicionamiento de invalidateQueries en deletePruebaMutation a wsService.socket?.readyState !== 1
- **Motivo**: Evitar doble GET de jornada-prueba al eliminar con WS activo
- **Estado**: 0 errores

### [2026-12-02 08:55] — Refresco WS de formularios abiertos de conductor y vehiculo
- **Zonas afectadas**: IncidenciasInicial.tsx
- **Cambio realizado**: Invalidacion de ['detail', 'jornada-conductor', conductorEditId] y ['detail', 'jornada-vehiculo-ciudadano', vehiculoEditId] en listeners WS cuando los modales estan abiertos
- **Motivo**: Actualizar en vivo los formularios de edicion de conductor y vehiculo ante cambios de otros usuarios
- **Estado**: 0 errores

### [2026-12-02 09:10] — Refresco WS de ticket abierto en 3.4
- **Zonas afectadas**: IncidenciasInicial.tsx
- **Cambio realizado**: Invalidacion condicional de ['detail', 'jornada-prueba', ticketEditId] en unsubPrueba
- **Motivo**: Sincronizar formulario de ticket abierto ante cambios remotos
- **Estado**: 0 errores

### [2026-12-04 10:15] — Invalidaciones detail WS con refetchType none
- **Zonas afectadas**: useEffect listeners WS
- **Cambio realizado**: Usar refetchType: 'none' en detail de jornada-prueba, jornada-conductor y jornada-vehiculo-ciudadano
- **Motivo**: Evitar GET extra al cerrar y proteger edicion en curso para 409
- **Estado**: ok

### [2026-12-04 13:39] — Usar item.es_infractor del backend
- **Zonas afectadas**: esRegistroPendiente, stats
- **Cambio realizado**: Eliminar esRegistroInfractor duplicada y leer item.es_infractor
- **Motivo**: Fuente unica de verdad en backend
- **Estado**: ok

### [2026-12-07 10:32] — Invalidar listas pendientes al cambiar jornada-prueba
- **Zonas afectadas**: unsubPrueba
- **Cambio realizado**: Agregar invalidateQueries con refetchType: 'none' para jornada-conductor y jornada-vehiculo-ciudadano
- **Motivo**: Evitar cache obsoleto de pendientes tras crear/eliminar ticket sin generar GET extra al cerrar
- **Estado**: ok

### [2026-12-07 11:23] — Tipar listas de conductores y vehiculos como OptionItem
- **Zonas afectadas**: listaConductores, listaVehiculos
- **Cambio realizado**: Consumir formato {id, descripcion} de SerializerO
- **Motivo**: Alinear con SelectInput y SerializerO
- **Estado**: ok

### [2026-12-14 11:54] — InfoCards móvil desde jornada-resumen
- **Zonas afectadas**: stats y useQuery
- **Cambio realizado**: Conectados InfoCards a resumen_consolidado (aplicaciones/infractores/no_infractores)
- **Motivo**: Eliminar cálculo manual en JS en móvil 3.3
- **Estado**: OK

### [2026-12-15 09:14] — Inline de variables y funciones de un solo uso (A.2)
- **Zonas afectadas**: Componente/utilidad
- **Cambio realizado**: Se eliminaron variables, wrappers y constantes de un solo uso pasandolas inline
- **Motivo**: Simplificacion sin afectar memoizacion ni logica de negocio
- **Estado**: OK

<<<<<<< Updated upstream
### [2026-12-15 14:13] — Fallback offline en handleSuccessSave
- **Zonas afectadas**: handleSuccessSave
- **Cambio realizado**: Agregado if (wsService.socket?.readyState !== 1) invalidando jornada-prueba y jornada-resumen
- **Motivo**: Garantizar actualizacion de lista y resumen cuando el WS esta desconectado
- **Estado**: PASS

### [2026-12-18 13:40] — Unificacion movil y web 3.3
- **Zonas afectadas**: IncidenciasInicial
- **Cambio realizado**: Absorbida variante IncidenciasInicial.web.tsx con CardGrid, IncidenciasFiltros, Title y Pagination; eliminado .web.tsx.
- **Motivo**: Eliminar duplicacion de codigo en 3.3 conservando FlatList movil
- **Estado**: PASS
=======
### [2026-12-18 21:51] — Listado completo y filtrado local para SelectInput
- **Zonas afectadas**: opcionesMenu, listaConductores, listaVehiculos, IncidenciasTicketForm
- **Cambio realizado**: Quitado sin_prueba: true; filtrado local ticket_numero === null para SelectInput; renombrado menu a Conductores y Vehiculos
- **Motivo**: Visualizar todos los conductores y vehiculos del punto y mantener selects solo con disponibles
- **Estado**: 0 errores, verificado.
>>>>>>> Stashed changes

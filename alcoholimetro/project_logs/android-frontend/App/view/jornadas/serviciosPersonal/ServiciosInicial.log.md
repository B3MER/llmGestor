# Registro de Modificaciones: ServiciosInicial.tsx

### [2026-12-08 10:46] — Respaldo de caché sin WebSocket en 3.1
- **Zonas afectadas**: ServiciosPuntoForm.onSuccess, ServiciosPersonalForm.onSuccess
- **Cambio realizado**: Invalidación condicionada a wsService.socket?.readyState !== 1
- **Motivo**: Mantener UI sincronizada cuando falla WebSocket
- **Estado**: Completado

### [2026-12-09 12:53] — Conexion WS sin jornada seleccionada
- **Zonas afectadas**: useEffect de conexion WS
- **Cambio realizado**: Elimina bloqueo por jornadaIdActual === null para conectar comision/0 y escuchar global_broadcast
- **Motivo**: Recibir inicio de jornada en tiempo real desde estado Sin jornada
- **Estado**: Completado

### [2026-12-10 10:14] — Memoizacion de header, stats, handlers y loading en 3.1
- **Zonas afectadas**: ServiciosInicial
- **Cambio realizado**: Memoiza statsGrupos, pillsHeader, headerComponent, handlers con useCallback y desacopla loading de cargandoPersonal
- **Motivo**: Optimizar rendimiento de 3.1 sin alterar logica ni WS
- **Estado**: Completado

### [2026-12-10 10:34] — Montaje condicional de sheets en 3.1
- **Zonas afectadas**: Render de formularios e info
- **Cambio realizado**: Monta ServiciosPuntoForm, ServiciosPersonalForm y ServiciosInfo solo cuando estan visibles
- **Motivo**: Reducir uso de RAM en reposo
- **Estado**: Completado

### [2026-12-10 13:25] — Restaura montaje directo de sheets en 3.1
- **Zonas afectadas**: Render de formularios e info
- **Cambio realizado**: Retira envoltura condicional {visible && ...} para conservar animacion de cierre de Sheet
- **Motivo**: Recuperar transicion suave de cierre
- **Estado**: Completado

### [2026-12-01 09:56] — Orquestacion de retrieve para edicion en ServiciosInicial
- **Zonas afectadas**: ServiciosInicial.tsx
- **Cambio realizado**: Consultas useQuery con registrosGetId para jornada-comision y jornada-personal en edicion
- **Motivo**: Separar fetch de listado (L) vs detalle para edicion (R) en modulo 3.1
- **Estado**: 0 errores

### [2026-12-01 10:10] — Centralizacion de invalidateQueries en onSuccess del padre
- **Zonas afectadas**: ServiciosInicial.tsx
- **Cambio realizado**: Invalidacion de queries detail de comision y personal dentro de onSuccess de los formularios
- **Motivo**: Mantener propiedad del cache exclusivamente en el Smart Container
- **Estado**: 0 errores

### [2026-12-01 11:18] — Aislamiento de queryKey detail y refetchType none
- **Zonas afectadas**: ServiciosInicial.tsx
- **Cambio realizado**: Cambio a ['detail', ...] y refetchType: 'none' al invalidar
- **Motivo**: Evitar refetch duplicado de retrieve por WS y cierre de modal
- **Estado**: 0 errores

### [2026-12-02 09:10] — Refresco WS de detalle abierto en 3.1
- **Zonas afectadas**: ServiciosInicial.tsx
- **Cambio realizado**: Invalidacion condicional de ['detail', 'jornada-comision', comisionEditId] y ['detail', 'jornada-personal', personalEditId] en listeners WS
- **Motivo**: Sincronizar formularios abiertos ante cambios remotos
- **Estado**: 0 errores

### [2026-12-04 07:41] — Invalidacion WS refetchType none en 3.1
- **Zonas afectadas**: ServiciosInicial.tsx
- **Cambio realizado**: Cambio de invalidacion WS de detail a refetchType: none
- **Motivo**: Evitar GET extra y sobrescritura de formulario abierto
- **Estado**: 0 errores

### [2026-12-04 13:33] — Separar ComisionList y JornadaPersonalList en 3.1
- **Zonas afectadas**: useQuery, handlers
- **Cambio realizado**: Usar ComisionList y JornadaPersonalList para listados en lugar de *Read
- **Motivo**: Alinear contratos de lista vs detalle
- **Estado**: ok

### [2026-12-14 11:54] — InfoCards móvil desde jornada-resumen
- **Zonas afectadas**: statsGrupos y useQuery
- **Cambio realizado**: Conectados InfoCards a resumen_servicios e invalidación WS
- **Motivo**: Eliminar cálculo manual en JS en móvil 3.1
- **Estado**: OK

### [2026-12-15 09:14] — Inline de variables y funciones de un solo uso (A.2)
- **Zonas afectadas**: Componente/utilidad
- **Cambio realizado**: Se eliminaron variables, wrappers y constantes de un solo uso pasandolas inline
- **Motivo**: Simplificacion sin afectar memoizacion ni logica de negocio
- **Estado**: OK

### [2026-11-30 08:54] — Condicionamiento de conexión WebSocket a carga de datos
- **Zonas afectadas**: useEffect WebSocket connection
- **Cambio realizado**: Se agregaron guard clauses para cargandoJornadas, cargandoComisiones y jornadaIdActual antes de conectar
- **Motivo**: Evitar conexión prematura al canal 0 y reconexión inmediata al canal real
- **Estado**: PASS

<<<<<<< Updated upstream
### [2026-12-16 09:15] — Eliminar double-fetch on focus en useFocusEffect
- **Zonas afectadas**: useFocusEffect
- **Cambio realizado**: Eliminadas llamadas redundantes refetchQueries sobre jornada-comision y jornada-personal manteniendo subscribe/unsubscribe
- **Motivo**: Evitar 2x GET al regresar de 3.2 a 3.1 cuando useQuery ya usa enabled: isFocused
- **Estado**: PASS

### [2026-12-18 13:40] — Unificacion movil y web 3.1
- **Zonas afectadas**: ServiciosInicial
- **Cambio realizado**: Absorbida variante ServiciosInicial.web.tsx con CardGrid, ServiciosFiltros, Title y Pagination; eliminado .web.tsx.
- **Motivo**: Eliminar duplicacion de codigo en 3.1 conservando FlatList movil
- **Estado**: PASS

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

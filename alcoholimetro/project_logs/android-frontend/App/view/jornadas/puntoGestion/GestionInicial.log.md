# Registro de Modificaciones: GestionInicial.tsx

### [2026-12-08 11:22] — Fallback WS 0 e invalidación sin WS en 3.2
- **Zonas afectadas**: connect WS, ServiciosPuntoForm.onSuccess, GestionApoyoForm.onSuccess
- **Cambio realizado**: Conexión WS con fallback 0 e invalidación de listados si readyState !== 1
- **Motivo**: Mantener sincronía en 3.2 con y sin WebSocket
- **Estado**: Completado

### [2026-12-10 10:18] — Limpieza de codigo muerto y useCallback en 3.2
- **Zonas afectadas**: GestionInicial
- **Cambio realizado**: Elimina modales y handlers muertos de comision ya gestionados por AlcoholimetroServicioHeader y memoiza handleEditPersonal/handleDeleteApoyo
- **Motivo**: Optimizar rendimiento y eliminar trabajo muerto en 3.2
- **Estado**: Completado

### [2026-12-10 10:34] — Montaje condicional de form en 3.2
- **Zonas afectadas**: Render de GestionApoyoForm
- **Cambio realizado**: Monta GestionApoyoForm solo cuando personalApoyoVisible es true
- **Motivo**: Reducir uso de RAM en reposo
- **Estado**: Completado

### [2026-12-10 13:25] — Restaura montaje directo de form en 3.2
- **Zonas afectadas**: Render de GestionApoyoForm
- **Cambio realizado**: Retira envoltura condicional {personalApoyoVisible && ...} para conservar animacion de cierre de Sheet
- **Motivo**: Recuperar transicion suave de cierre
- **Estado**: Completado

### [2026-12-01 10:13] — Orquestacion de retrieve e invalidacion en GestionInicial
- **Zonas afectadas**: GestionInicial.tsx
- **Cambio realizado**: Consultas retrieve con registrosGetId para comision y personal de apoyo e invalidacion en onSuccess
- **Motivo**: Alinear modulo 3.2 con patron List/Detail y Smart Container
- **Estado**: 0 errores

### [2026-12-01 11:18] — Aislamiento de queryKey detail y refetchType none
- **Zonas afectadas**: GestionInicial.tsx
- **Cambio realizado**: Cambio a ['detail', ...] y refetchType: 'none' al invalidar
- **Motivo**: Evitar refetch duplicado de retrieve por WS y cierre de modal
- **Estado**: 0 errores

### [2026-12-02 09:10] — Refresco WS de detalle abierto en 3.2
- **Zonas afectadas**: GestionInicial.tsx
- **Cambio realizado**: Invalidacion condicional de ['detail', 'jornada-comision', comisionEditId] y ['detail', 'jornada-personal-apoyo', personalApoyoEditId] en listeners WS
- **Motivo**: Sincronizar formularios abiertos ante cambios remotos
- **Estado**: 0 errores

### [2026-12-04 10:15] — Invalidaciones detail WS con refetchType none
- **Zonas afectadas**: useEffect listeners WS
- **Cambio realizado**: Usar refetchType: 'none' en detail de jornada-personal-apoyo y jornada-comision
- **Motivo**: Evitar GET extra al cerrar y proteger edicion en curso para 409
- **Estado**: ok

### [2026-12-14 11:54] — InfoCards móvil desde jornada-resumen
- **Zonas afectadas**: stats y useQuery
- **Cambio realizado**: Conectados InfoCards a resumen_fuerza e invalidación WS
- **Motivo**: Eliminar cálculo manual en JS en móvil 3.2
- **Estado**: OK

### [2026-12-15 09:14] — Inline de variables y funciones de un solo uso (A.2)
- **Zonas afectadas**: Componente/utilidad
- **Cambio realizado**: Se eliminaron variables, wrappers y constantes de un solo uso pasandolas inline
- **Motivo**: Simplificacion sin afectar memoizacion ni logica de negocio
- **Estado**: OK

### [2026-12-18 13:40] — Unificacion movil y web 3.2
- **Zonas afectadas**: GestionInicial
- **Cambio realizado**: Absorbida variante GestionInicial.web.tsx con CardGrid, GestionFiltros, Title y Pagination; eliminado .web.tsx.
- **Motivo**: Eliminar duplicacion de codigo en 3.2 conservando FlatList movil
- **Estado**: PASS

### [2026-12-25 07:24] — Pase quirurgico POO KISS DRY sin fallbacks
- **Zonas afectadas**: Servicios, queries, mutaciones y tipado estricto
- **Cambio realizado**: Migrado a ApiResource/ApiGateway/RealtimeClient con AbortSignal, eliminado useRefreshControl/obtenerIdO/obtenerDescripcionO/casts as/any y fallbacks ciegos
- **Motivo**: Homologacion final pre-produccion POO + KISS + Zero Fallbacks
- **Estado**: 0 errores tsc --noEmit, verificado.

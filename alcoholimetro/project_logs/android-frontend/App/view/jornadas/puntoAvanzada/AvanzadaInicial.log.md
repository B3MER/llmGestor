# Registro de Modificaciones: AvanzadaInicial.tsx

### [2026-12-08 11:32] — Respaldo de caché sin WebSocket en 3.4
- **Zonas afectadas**: AvanzadaForm.onSuccess, AvanzadaTransporteForm.onSuccess
- **Cambio realizado**: Invalidación condicionada a wsService.socket?.readyState !== 1
- **Motivo**: Mantener UI sincronizada cuando falla WebSocket
- **Estado**: Completado

### [2026-12-10 10:27] — Eliminacion de modal duplicado y useCallback en 3.4
- **Zonas afectadas**: AvanzadaInicial
- **Cambio realizado**: Retira comisionInfoVisible y AlcoholimetroServicioGestion duplicado y envuelve handleEditTransporte/handleEditIncidencia con useCallback
- **Motivo**: Optimizar rendimiento y eliminar trabajo muerto en 3.4
- **Estado**: Completado

### [2026-12-10 10:34] — Montaje condicional de forms en 3.4
- **Zonas afectadas**: Render de modales
- **Cambio realizado**: Monta AvanzadaForm y AvanzadaTransporteForm solo cuando estan visibles
- **Motivo**: Reducir uso de RAM en reposo
- **Estado**: Completado

### [2026-12-10 13:25] — Restaura montaje directo de forms en 3.4
- **Zonas afectadas**: Render de modales
- **Cambio realizado**: Retira envoltura condicional {visible && ...} para conservar animacion de cierre de Sheet
- **Motivo**: Recuperar transicion suave de cierre
- **Estado**: Completado

### [2026-12-01 10:18] — Orquestacion de retrieve e invalidacion en AvanzadaInicial
- **Zonas afectadas**: AvanzadaInicial.tsx
- **Cambio realizado**: Consultas retrieve con registrosGetId para incidencia y transporte e invalidacion en onSuccess
- **Motivo**: Alinear modulo 3.3 con patron List/Detail y Smart Container
- **Estado**: 0 errores

### [2026-12-01 11:18] — Aislamiento de queryKey detail y refetchType none
- **Zonas afectadas**: AvanzadaInicial.tsx
- **Cambio realizado**: Cambio a ['detail', ...] y refetchType: 'none' al invalidar
- **Motivo**: Evitar refetch duplicado de retrieve por WS y cierre de modal
- **Estado**: 0 errores

### [2026-12-02 09:10] — Refresco WS de detalle abierto en 3.3
- **Zonas afectadas**: AvanzadaInicial.tsx
- **Cambio realizado**: Invalidacion condicional de ['detail', 'jornada-incidencia', incidenciaId] y ['detail', 'jornada-incidencia-transporte', transporteEditId] en listeners WS
- **Motivo**: Sincronizar formularios abiertos ante cambios remotos
- **Estado**: 0 errores

### [2026-12-04 10:15] — Invalidaciones detail WS con refetchType none
- **Zonas afectadas**: useEffect listeners WS
- **Cambio realizado**: Usar refetchType: 'none' en detail de jornada-incidencia y jornada-incidencia-transporte
- **Motivo**: Evitar GET extra al cerrar y proteger edicion en curso para 409
- **Estado**: ok

### [2026-12-14 09:24] — Consumir resumen_pruebas del backend y quitar botón Registrar Avanzada
- **Zonas afectadas**: AvanzadaInicial.tsx
- **Cambio realizado**: Quitada consulta a jornada-prueba, cálculo JS de edades/grados y botón Registrar Avanzada; conectado resumen_pruebas a jornada-incidencia/resumen
- **Motivo**: Eliminar lógica duplicada y botón obsoleto en móvil
- **Estado**: OK

### [2026-12-14 09:43] — Apuntar a jornada-resumen
- **Zonas afectadas**: useQuery resumen
- **Cambio realizado**: Cambiado endpoint a jornada-resumen
- **Motivo**: Consumir endpoint dedicado de resumen
- **Estado**: OK

### [2026-12-15 09:04] — Limpiar sumaEntrevistasTransportes
- **Zonas afectadas**: useMemo, AvanzadaForm
- **Cambio realizado**: Se elimino sumaEntrevistasTransportes sin uso
- **Motivo**: Sincronizar con simplificacion de AvanzadaForm
- **Estado**: OK

### [2026-12-15 09:14] — Inline de variables y funciones de un solo uso (A.2)
- **Zonas afectadas**: Componente/utilidad
- **Cambio realizado**: Se eliminaron variables, wrappers y constantes de un solo uso pasandolas inline
- **Motivo**: Simplificacion sin afectar memoizacion ni logica de negocio
- **Estado**: OK

### [2026-12-15 14:13] — Invalidacion selectiva WS y canalId en AvanzadaTransporteForm
- **Zonas afectadas**: useEffect WS y renderizado AvanzadaTransporteForm
- **Cambio realizado**: Usar invalidarResumen para prueba/remision/ontario/designado/vehiculo y pasar comisionId={targetComisionId}
- **Motivo**: Eliminar fanout 2x en movil y habilitar presencia en edicion de transporte
- **Estado**: PASS

### [2026-12-16 07:26] — Invalidar jornada-incidencia-transporte dentro de unsubIncidencia
- **Zonas afectadas**: useEffect WS unsubIncidencia
- **Cambio realizado**: Agregada invalidacion de ['jornada-incidencia-transporte'] al recibir evento jornada-incidencia
- **Motivo**: Mantener actualizada en vivo la tabla de transportes en movil sin duplicar eventos WS en backend
- **Estado**: PASS

### [2026-12-25 07:24] — Pase quirurgico POO KISS DRY sin fallbacks
- **Zonas afectadas**: Servicios, queries, mutaciones y tipado estricto
- **Cambio realizado**: Migrado a ApiResource/ApiGateway/RealtimeClient con AbortSignal, eliminado useRefreshControl/obtenerIdO/obtenerDescripcionO/casts as/any y fallbacks ciegos
- **Motivo**: Homologacion final pre-produccion POO + KISS + Zero Fallbacks
- **Estado**: 0 errores tsc --noEmit, verificado.

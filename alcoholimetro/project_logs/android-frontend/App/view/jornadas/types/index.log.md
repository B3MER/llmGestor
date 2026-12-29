# Registro de Modificaciones: index.ts

### [2026-11-30 13:07] — Enriquecimiento de modelos Read con CatalogoOption
- **Zonas afectadas**: AlcConductorRead, AlcVehiculoCiudadanoRead, AlcDesignadoRead, AlcRemisionRead, AlcOntarioRead, AlcPruebaRead, JornadaPersonalApoyoRead
- **Cambio realizado**: Tipado estricto con CatalogoOption para llaves foraneas SerializerO
- **Motivo**: Zero Type Errors y soporte de obtenerIdO
- **Estado**: COMPLETADO

### [2026-12-09 12:53] — Campo update_at en JornadaRead
- **Zonas afectadas**: JornadaRead
- **Cambio realizado**: Agrega update_at?: string al contrato de JornadaRead
- **Motivo**: Tipado estricto para control optimista en cierre de jornada
- **Estado**: Completado

### [2026-12-10 13:15] — Campo app_mantenimiento_url en SystemSettingsRead
- **Zonas afectadas**: SystemSettingsRead
- **Cambio realizado**: Agrega app_mantenimiento_url?: string | null
- **Motivo**: Tipado estricto de configuracion de actualizacion
- **Estado**: Completado

### [2026-12-01 09:56] — Separacion de tipos List/Detail y eliminacion de extraerCamposDirty
- **Zonas afectadas**: types/index.ts
- **Cambio realizado**: Eliminacion de extraerCamposDirty y creacion de ComisionList, ComisionDetail, JornadaPersonalList y JornadaPersonalDetail
- **Motivo**: Alinear contratos TS con serializers L y R y eliminar patron dirtyFields
- **Estado**: 0 errores

### [2026-12-01 10:47] — Limpieza de funciones en types/index.ts
- **Zonas afectadas**: types/index.ts
- **Cambio realizado**: Remocion de esValorVacio, limpiarPayload, obtenerIdO y obtenerDescripcionO hacia @/App/helpers
- **Motivo**: Dejar types/index.ts exclusivamente con contratos de tipo y schemas
- **Estado**: 0 errores

### [2026-12-01 10:53] — Eliminacion de esTurnoDiurno y esTurnoNocturno
- **Zonas afectadas**: types/index.ts
- **Cambio realizado**: Remocion de funciones de turno hacia @/App/helpers
- **Motivo**: Mantener types/index.ts 100% puro de tipos y schemas
- **Estado**: 0 errores

### [2026-12-01 12:54] — Campo personal_id en JornadaPersonalList
- **Zonas afectadas**: JornadaPersonalList
- **Cambio realizado**: Agregado personal_id?: number en JornadaPersonalList
- **Motivo**: Alinear contrato TS con AlcJornadaPersonalSerializerL
- **Estado**: 0 errores

### [2026-12-04 07:58] — Contratos estrictos update_at
- **Zonas afectadas**: Interfaces Read y Detail de jornadas
- **Cambio realizado**: Agregar update_at: string obligatorio
- **Motivo**: Alinear contratos con respuesta real de serializers
- **Estado**: ok

### [2026-12-04 13:33] — Alinear nulabilidad de servicio_descripcion y cuadrante en ComisionRead
- **Zonas afectadas**: ComisionRead
- **Cambio realizado**: Permitir null en servicio_descripcion y cuadrante para compatibilidad con ComisionList
- **Motivo**: Permitir uso directo de ComisionList en 3.1 sin romper otros modulos
- **Estado**: ok

### [2026-12-14 10:03] — Tipos AvanzadaResumenResponse y TransporteResumenItem
- **Zonas afectadas**: types/index.ts
- **Cambio realizado**: Agregados ResumenPruebasResumen, TransporteResumenItem y AvanzadaResumenResponse en ubicación canónica
- **Motivo**: Evitar interfaces ad-hoc en AvanzadaInicial.web.tsx
- **Estado**: OK

### [2026-12-14 10:21] — Actualizar AvanzadaResumenResponse
- **Zonas afectadas**: AvanzadaResumenResponse
- **Cambio realizado**: Actualizadas claves resumen_consolidado, resumen_transporte, resumen_fuerza y resumen_servicios
- **Motivo**: Sincronizar contrato con jornada-resumen
- **Estado**: OK

### [2026-12-14 10:28] — Reemplazar pruebas/positivos/negativas por no_infractores
- **Zonas afectadas**: AvanzadaResumenResponse
- **Cambio realizado**: Actualizado resumen_consolidado con no_infractores
- **Motivo**: Alinear contrato con backend
- **Estado**: OK

### [2026-11-30 09:16] — Sanitizacion universal en mayusculas en limpiarPayload y extraerCamposDirty
- **Zonas afectadas**: limpiarPayload, extraerCamposDirty
- **Cambio realizado**: Se asegura toUpperCase() para strings salientes al backend
- **Motivo**: Garantizar que todo texto enviado en POST y PATCH viaje en mayusculas
- **Estado**: PASS

### [2026-11-30 11:35] — Integración de CatalogoOption y helpers canónicos
- **Zonas afectadas**: types/index.ts
- **Cambio realizado**: Definición de CatalogoOption y utilidades puras obtenerIdO y obtenerDescripcionO
- **Motivo**: Soporte de contratos estandarizados SerializerO en frontend
- **Estado**: ESTABLE

### [2026-11-30 11:54] — Erradicación de dirtyFields en useRegistroMutation
- **Zonas afectadas**: types/index.ts
- **Cambio realizado**: Simplificación canónica de useRegistroMutation despachando directamente datos validados sin dirtyFields ni extraerCamposDirty
- **Motivo**: Eliminación de lógica obsoleta tras la adopción de SerializerO
- **Estado**: ESTABLE

### [2026-11-30 12:03] — Retiro de useRegistroMutation
- **Zonas afectadas**: types/index.ts
- **Cambio realizado**: Eliminación de UseRegistroMutationOptions y useRegistroMutation manteniendo types puro y libre de lógica de mutaciones
- **Motivo**: Desacoplamiento canónico
- **Estado**: ESTABLE

<<<<<<< Updated upstream
### [2026-12-25 07:24] — Pase quirurgico POO KISS DRY sin fallbacks
- **Zonas afectadas**: Servicios, queries, mutaciones y tipado estricto
- **Cambio realizado**: Migrado a ApiResource/ApiGateway/RealtimeClient con AbortSignal, eliminado useRefreshControl/obtenerIdO/obtenerDescripcionO/casts as/any y fallbacks ciegos
- **Motivo**: Homologacion final pre-produccion POO + KISS + Zero Fallbacks
- **Estado**: 0 errores tsc --noEmit, verificado.
=======
### [2026-12-18 19:14] — Centralizacion de tipos de cards
- **Zonas afectadas**: PersonalCardItem, PersonalRoleKey, ComisionCardItem
- **Cambio realizado**: Movidos tipos de cards desde Comunes a types/index.ts
- **Motivo**: Cumplir regla de centralizacion de contratos
- **Estado**: 0 errores, verificado.

### [2026-12-18 21:51] — Contratos ComisionResumenItem y RegistroComisionOption
- **Zonas afectadas**: Tipos de jornadas
- **Cambio realizado**: Agregados ComisionResumenItem y RegistroComisionOption extendiendo OptionItem
- **Motivo**: Tipado estricto de conductores y vehiculos con comision y ticket_numero
- **Estado**: 0 errores, verificado.

### [2026-12-18 22:10] — Limpieza de RegistroComisionOption
- **Zonas afectadas**: RegistroComisionOption
- **Cambio realizado**: Quitado comision y ComisionResumenItem de types/index.ts
- **Motivo**: Alinear contrato con backend LO
- **Estado**: 0 errores, verificado.

### [2026-12-18 22:22] — Campo media en RegistroComisionOption
- **Zonas afectadas**: RegistroComisionOption
- **Cambio realizado**: Agregado media opcional tipado con id y ruta
- **Motivo**: Alinear contrato con MediaSerializerMixinR
- **Estado**: 0 errores, verificado.

### [2026-12-18 22:28] — Centralizado tipo MediaRead
- **Zonas afectadas**: MediaRead, AlcDesignadoRead, AlcOntarioRead, RegistroComisionOption
- **Cambio realizado**: Definido contrato MediaRead y reutilizado en tipos de lectura
- **Motivo**: Estandarizar contrato de media de lectura
- **Estado**: 0 errores, verificado.
>>>>>>> Stashed changes

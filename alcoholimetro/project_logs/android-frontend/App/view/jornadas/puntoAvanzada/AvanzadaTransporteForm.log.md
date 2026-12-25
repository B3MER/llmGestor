# Registro de Modificaciones: AvanzadaTransporteForm.tsx

### [2026-11-29 11:43] — Homologacion atomica de onSuccess eliminando refetches e imports obsoletos
- **Zonas afectadas**: onSuccess
- **Cambio realizado**: Estandarizacion de onSuccess cerrando modal y ejecutando onSuccess callback sin llamadas duplicadas a queryClient
- **Motivo**: Delegar la reactividad y sincronizacion al orquestador universal de WebSockets
- **Estado**: 0 errores, gatekeeper verificado

### [2026-11-30 13:07] — Limpieza de formulario y eliminacion de dirtyFields
- **Zonas afectadas**: useForm, useMutation
- **Cambio realizado**: Eradicacion de dirtyFields y payload determinista
- **Motivo**: Homologacion de arquitectura de formularios
- **Estado**: COMPLETADO

### [2026-12-08 11:32] — Presencia colaborativa en transporte de avanzada
- **Zonas afectadas**: AvanzadaTransporteForm
- **Cambio realizado**: Agregado useEditingPresence('jornada-incidencia-transporte', ...)
- **Motivo**: Evitar ediciones simultáneas
- **Estado**: Completado

### [2026-11-28 21:27] — Remocion de prop id y eliminacion de codigo comentado
- **Zonas afectadas**: TextInput entrevistas y bloque JSX
- **Cambio realizado**: Eliminacion de prop id en TextInput y purga de comentarios en render
- **Motivo**: Homologacion con Dumb Input y apego a Regla 7 (Zero Comments)
- **Estado**: 0 errores en gatekeeper, verificado.

### [2026-12-04 07:58] — Bloqueo optimista en PATCH
- **Zonas afectadas**: mutation.mutationFn
- **Cambio realizado**: Enviar update_at en registrosPatch de jornada-incidencia-transporte
- **Motivo**: Detectar conflictos 409 al editar
- **Estado**: ok

### [2026-11-30 09:44] — Precarga nativa en reset eliminando edit en inputs
- **Zonas afectadas**: reset, TextInput
- **Cambio realizado**: Precarga de valores reales en reset y eliminacion de prop edit
- **Motivo**: Permitir edicion directa sobre texto y suprimir logica artesanal
- **Estado**: PASS

### [2026-12-15 14:13] — Soporte de comisionId para presencia en edicion
- **Zonas afectadas**: Props y useEditingPresence
- **Cambio realizado**: Agregada prop comisionId: number | null y pasada a useEditingPresence
- **Motivo**: Habilitar bloqueo/aviso de edicion concurrente entre usuarios
- **Estado**: PASS

### [2026-12-25 10:48] — Agregar selector de tipo_transporte y migrar a ApiResource
- **Zonas afectadas**: AvanzadaTransporteForm
- **Cambio realizado**: Agregado SelectInput tipo_transporte (tipo_uso_vehiculo), disabled en edicion, migrado a apiRegistros/apiCatalogos
- **Motivo**: Permitir crear desglose de transporte cumpliendo esquema Zod
- **Estado**: tsc --noEmit 0 errores.

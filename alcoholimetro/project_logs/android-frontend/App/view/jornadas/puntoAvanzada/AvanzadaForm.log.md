# Registro de Modificaciones: AvanzadaForm.tsx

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

### [2026-12-08 11:32] — Presencia colaborativa en corte de avanzada
- **Zonas afectadas**: AvanzadaForm
- **Cambio realizado**: Agregado useEditingPresence('jornada-incidencia', ...)
- **Motivo**: Evitar ediciones simultáneas
- **Estado**: Completado

### [2026-11-28 21:26] — Remocion de prop id en TextInput
- **Zonas afectadas**: TextInput en mapeo de CAMPOS_CONFIG
- **Cambio realizado**: Eliminacion de prop id en TextInput para homologar con Dumb Input
- **Motivo**: Compatibilidad con nuevo TextInput y cero type errors
- **Estado**: 0 errores en gatekeeper, verificado.

### [2026-12-04 07:58] — Bloqueo optimista en PATCH
- **Zonas afectadas**: mutation.mutationFn
- **Cambio realizado**: Enviar update_at en registrosPatch de jornada-incidencia
- **Motivo**: Detectar conflictos 409 al editar
- **Estado**: ok

### [2026-12-15 09:04] — Eliminar validacion duplicada en AvanzadaForm
- **Zonas afectadas**: AvanzadaFormProps, onSubmit
- **Cambio realizado**: Se elimino prop sumaEntrevistasTransportes y validacion duplicada contra backend
- **Motivo**: AlcIncidenciaSerializerCU ya valida suma de generos y minimo de entrevistas
- **Estado**: OK

### [2026-11-30 09:44] — Precarga nativa en reset eliminando edit en inputs
- **Zonas afectadas**: reset, TextInput
- **Cambio realizado**: Precarga de valores reales en reset y eliminacion de prop edit
- **Motivo**: Permitir edicion directa sobre texto y suprimir logica artesanal
- **Estado**: PASS

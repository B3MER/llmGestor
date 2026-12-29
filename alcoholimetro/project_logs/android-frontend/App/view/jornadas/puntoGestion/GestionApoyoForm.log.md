# Registro de Modificaciones: GestionApoyoForm.tsx

### [2026-11-29 11:43] — Homologacion atomica de onSuccess eliminando refetches e imports obsoletos
- **Zonas afectadas**: onSuccess
- **Cambio realizado**: Estandarizacion de onSuccess cerrando modal y ejecutando onSuccess callback sin llamadas duplicadas a queryClient
- **Motivo**: Delegar la reactividad y sincronizacion al orquestador universal de WebSockets
- **Estado**: 0 errores, gatekeeper verificado

### [2026-11-30 13:07] — Homologacion a SerializerO y OptionItem
- **Zonas afectadas**: useForm, useQuery, useMutation, SelectInput
- **Cambio realizado**: Eradicacion de dirtyFields y props edit, adaptacion a descripcion en OptionItem
- **Motivo**: Homologacion con SerializerO de backend
- **Estado**: COMPLETADO

### [2026-11-30 15:27] — Erradicacion de .map y fallbacks en catalogosGet
- **Zonas afectadas**: useQuery
- **Cambio realizado**: Consumo directo as OptionItem[] sin mapeo ni fallbacks
- **Motivo**: Cumplimiento Regla 3 Zero Fallbacks
- **Estado**: COMPLETADO

### [2026-12-08 11:22] — Presencia colaborativa en edición de apoyo 3.2
- **Zonas afectadas**: GestionApoyoForm
- **Cambio realizado**: Agregado useEditingPresence('jornada-personal-apoyo', ...)
- **Motivo**: Evitar ediciones simultáneas
- **Estado**: Completado

### [2026-11-28 20:54] — Refactorizacion de Inputs y Opciones Planas
- **Zonas afectadas**: SelectInput, TextInput, useQuery, useMemo
- **Cambio realizado**: Eliminacion de id prop, eliminacion de envoltorios de objeto en options, tipado canonico con OptionItem[] y remocion de staleTime redundante
- **Motivo**: Homologacion con los nuevos Dumb Inputs y erradicacion de deuda tecnica
- **Estado**: 0 errores TypeScript, verificado por gatekeeper

### [2026-12-01 10:13] — Soporte de JornadaPersonalApoyoDetail en GestionApoyoForm
- **Zonas afectadas**: GestionApoyoForm.tsx
- **Cambio realizado**: Aceptar JornadaPersonalApoyoDetail en props de edicion
- **Motivo**: Alinear formulario 3.2 con retrieve
- **Estado**: 0 errores

### [2026-12-04 07:58] — Bloqueo optimista en PATCH
- **Zonas afectadas**: mutation.mutationFn
- **Cambio realizado**: Enviar update_at en registrosPatch de jornada-personal-apoyo
- **Motivo**: Detectar conflictos 409 al editar
- **Estado**: ok

### [2026-12-04 13:39] — Tipar personalEdit como JornadaPersonalApoyoDetail
- **Zonas afectadas**: GestionPersonalApoyoFormProps
- **Cambio realizado**: Remover JornadaPersonalApoyoRead de personalEdit
- **Motivo**: Separar contrato Detail en formulario
- **Estado**: ok

### [2026-12-11 13:46] — Soft delete activo=true en catálogos
- **Zonas afectadas**: useQuery catálogos
- **Cambio realizado**: Agregado activo: true en adscripcion y cargo
- **Motivo**: Evitar opciones inactivas en selects
- **Estado**: OK

### [2026-12-15 09:14] — Inline de variables y funciones de un solo uso (A.2)
- **Zonas afectadas**: Componente/utilidad
- **Cambio realizado**: Se eliminaron variables, wrappers y constantes de un solo uso pasandolas inline
- **Motivo**: Simplificacion sin afectar memoizacion ni logica de negocio
- **Estado**: OK

### [2026-11-30 09:44] — Erradicacion de CAMPOS_ENVIO_APOYO y prop edit
- **Zonas afectadas**: reset, CAMPOS_ENVIO, TextInput
- **Cambio realizado**: Eliminacion de CAMPOS_ENVIO_APOYO y precarga en reset con eliminacion de prop edit
- **Motivo**: Aprovechar dirtyFields nativo y permitir edicion de texto
- **Estado**: PASS

### [2026-12-18 21:06] — Estandarizado formatoComision en encabezado
- **Zonas afectadas**: Encabezado Servicio
- **Cambio realizado**: Reemplazada concatenacion manual por formatoComision(comision) y limpiado import
- **Motivo**: Estandarizar formato de comision en una sola linea
- **Estado**: 0 errores, verificado.

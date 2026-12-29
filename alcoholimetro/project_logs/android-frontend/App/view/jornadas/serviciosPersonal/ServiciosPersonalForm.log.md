# Registro de Modificaciones: ServiciosPersonalForm.tsx

### [2026-11-29 11:43] — Homologacion atomica de onSuccess eliminando refetches e imports obsoletos
- **Zonas afectadas**: onSuccess
- **Cambio realizado**: Estandarizacion de onSuccess cerrando modal y ejecutando onSuccess callback sin llamadas duplicadas a queryClient
- **Motivo**: Delegar la reactividad y sincronizacion al orquestador universal de WebSockets
- **Estado**: 0 errores, gatekeeper verificado

### [2026-11-30 12:47] — Limpieza de formulario y tipado OptionItem
- **Zonas afectadas**: useForm, useMutation, EMPTY_OPTIONS
- **Cambio realizado**: Eradicacion de dirtyFields y actualizacion a OptionItem con descripcion
- **Motivo**: Simplificacion arquitectonica y compatibilidad con SerializerO
- **Estado**: COMPLETADO

### [2026-12-08 10:57] — Presencia colaborativa en edición de personal
- **Zonas afectadas**: ServiciosPersonalForm
- **Cambio realizado**: Agregado hook useEditingPresence('jornada-personal', ...)
- **Motivo**: Evitar ediciones concurrentes en 3.1
- **Estado**: Completado

### [2026-11-28 19:01] — Refactorización a Dumb Components y Eliminación de id
- **Zonas afectadas**: Comboboxes de personal y unidad, CheckBoxes de roles, EMPTY_OPTIONS
- **Cambio realizado**: Retiro de prop id, options como arreglo plano, sustitucion de fetchData por onSearchChange
- **Motivo**: Paridad con arquitectura desacoplada y optimizacion para gama baja
- **Estado**: PASS, 0 errores en gatekeeper

### [2026-12-01 09:56] — Prop edit en Comboboxes y eliminacion de fallback personal_id
- **Zonas afectadas**: ServiciosPersonalForm.tsx
- **Cambio realizado**: Uso de obtenerDescripcionO en prop edit de Comboboxes y eliminacion de fallback personal_id en reset
- **Motivo**: Alinear edicion con JornadaPersonalDetail desde retrieve
- **Estado**: 0 errores

### [2026-12-01 10:10] — Remocion de useQueryClient del formulario
- **Zonas afectadas**: ServiciosPersonalForm.tsx
- **Cambio realizado**: Eliminacion de useQueryClient e invalidateQueries dejando notificacion via onSuccess
- **Motivo**: Desacoplar el Mutation Leaf del cache del padre
- **Estado**: 0 errores

### [2026-12-04 07:45] — Eliminacion de fallback en update_at
- **Zonas afectadas**: ServiciosPersonalForm.tsx
- **Cambio realizado**: Envio directo de update_at: personalEdit.update_at en PATCH y tipado estricto JornadaPersonalDetail
- **Motivo**: Cumplir regla Zero Fallbacks
- **Estado**: 0 errores

### [2026-12-04 13:33] — Usar ComisionList en prop comision
- **Zonas afectadas**: GestionPersonalFormProps
- **Cambio realizado**: Cambiar comision a ComisionList | null
- **Motivo**: Alinear con ServiciosInicial
- **Estado**: ok

### [2026-12-15 09:14] — Inline de variables y funciones de un solo uso (A.2)
- **Zonas afectadas**: Componente/utilidad
- **Cambio realizado**: Se eliminaron variables, wrappers y constantes de un solo uso pasandolas inline
- **Motivo**: Simplificacion sin afectar memoizacion ni logica de negocio
- **Estado**: OK

### [2026-11-30 11:35] — Precarga canónica de IDs en reset desde SerializerO
- **Zonas afectadas**: ServiciosPersonalForm
- **Cambio realizado**: Inicialización en reset con obtenerIdO para personal y vehiculo y etiquetas de respaldo con obtenerDescripcionO
- **Motivo**: Eliminación de fallbacks en edición y habilitación nativa de dirtyFields
- **Estado**: ESTABLE

### [2026-11-30 11:54] — Limpieza de mutación y erradicación de dirtyFields
- **Zonas afectadas**: ServiciosPersonalForm
- **Cambio realizado**: Eliminación de dirtyFields y props edit en selectores usando useRegistroMutation puro
- **Motivo**: Arquitectura simplificada
- **Estado**: ESTABLE

### [2026-11-30 12:03] — Mutación nativa pura con useMutation
- **Zonas afectadas**: ServiciosPersonalForm
- **Cambio realizado**: Implementación de mutación nativa y compacta con useMutation sin dirtyFields ni capas intermedias
- **Motivo**: Simplificación máxima
- **Estado**: ESTABLE

### [2026-11-30 12:41] — Adopción de descripcion en queries de búsqueda
- **Zonas afectadas**: ServiciosPersonalForm
- **Cambio realizado**: Uso directo de descripcion en resultadosPersonal y resultadosUnidad conforme a OptionItem
- **Motivo**: Homologación de contratos
- **Estado**: ESTABLE

### [2026-12-18 21:06] — Estandarizado formatoComision en encabezado
- **Zonas afectadas**: Encabezado Servicio
- **Cambio realizado**: Reemplazada concatenacion manual por formatoComision(comision)
- **Motivo**: Estandarizar formato de comision en una sola linea
- **Estado**: 0 errores, verificado.

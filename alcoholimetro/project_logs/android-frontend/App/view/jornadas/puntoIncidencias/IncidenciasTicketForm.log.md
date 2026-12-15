# Registro de Modificaciones: IncidenciasTicketForm.tsx

### [2026-11-29 11:43] — Homologacion atomica de onSuccess eliminando refetches e imports obsoletos
- **Zonas afectadas**: onSuccess
- **Cambio realizado**: Estandarizacion de onSuccess cerrando modal y ejecutando onSuccess callback sin llamadas duplicadas a queryClient
- **Motivo**: Delegar la reactividad y sincronizacion al orquestador universal de WebSockets
- **Estado**: 0 errores, gatekeeper verificado

### [2026-11-30 13:07] — Homologacion a SerializerO y OptionItem
- **Zonas afectadas**: useForm, useQuery, useMutation, SelectInput
- **Cambio realizado**: Eradicacion de dirtyFields y props edit redundantes, adaptacion a descripcion
- **Motivo**: Homologacion con SerializerO de backend
- **Estado**: COMPLETADO

### [2026-12-08 09:06] — Limpieza de formulario de ticket y tipado
- **Zonas afectadas**: SelectInput, editVehiculoLabel
- **Cambio realizado**: Quitados labels/botones extra, required nativo y uso de obtenerDescripcionO en marca de vehículo
- **Motivo**: Homologación de formularios y cero errores de tipo
- **Estado**: Completado

### [2026-11-28 21:28] — Homologacion de SelectInput, CheckBoxes y TextInput
- **Zonas afectadas**: SelectInput primer_respondiente, CheckBoxes y TextInputs de ticket
- **Cambio realizado**: Retiro de prop id en todos los controles y conversion de opciones de objeto a arreglo plano
- **Motivo**: Homologacion con Dumb Inputs y cero type errors
- **Estado**: 0 errores en gatekeeper, verificado.

### [2026-11-29 17:37] — Reemplazo de TextInput por DateInput en campo ticket_fecha_hora
- **Zonas afectadas**: ticket_fecha_hora (línea 720)
- **Cambio realizado**: Sustitución de TextInput por DateInput con type time-date para apertura consecutiva de fecha y hora
- **Motivo**: Permitir apertura de modales de fecha y hora interactivos en lugar de campo de texto plano
- **Estado**: 0 errores en gatekeeper, verificado

### [2026-12-01 10:18] — Retrieve directo al editar conductor o vehiculo
- **Zonas afectadas**: IncidenciasTicketForm.tsx
- **Cambio realizado**: Eliminacion de atajo desde listado en manejarEditarConductor y manejarEditarVehiculo para consultar retrieve
- **Motivo**: Garantizar estructura SerializerR con {id, descripcion} en subformularios
- **Estado**: 0 errores

### [2026-12-01 10:25] — Migracion de retrieve de conductor y vehiculo a useQuery
- **Zonas afectadas**: IncidenciasTicketForm.tsx
- **Cambio realizado**: Reemplazo de llamadas imperativas registrosGetId por useQuery con conductorEditId y vehiculoEditId e invalidacion en onSuccess
- **Motivo**: Erradicar consultas imperativas fuera de React Query
- **Estado**: 0 errores

### [2026-12-01 11:18] — Aislamiento de queryKey detail y refetchType none
- **Zonas afectadas**: IncidenciasTicketForm.tsx
- **Cambio realizado**: Cambio a ['detail', ...] y refetchType: 'none' al invalidar
- **Motivo**: Evitar refetch duplicado de retrieve por WS y cierre de modal
- **Estado**: 0 errores

### [2026-12-01 12:45] — Refresco de conductor y vehiculo en ticket en edicion y WS
- **Zonas afectadas**: IncidenciasTicketForm.tsx
- **Cambio realizado**: Invalidacion de ['detail', 'jornada-prueba', ticketEdit.id] en onSuccess de subformularios y en listeners WS de conductor/vehiculo
- **Motivo**: Actualizar en vivo los datos del conductor y vehiculo dentro del ticket abierto en edicion
- **Estado**: 0 errores

### [2026-12-01 13:18] — Conversion de IncidenciasTicketForm en Form puro
- **Zonas afectadas**: IncidenciasTicketForm.tsx
- **Cambio realizado**: Eliminacion de useQuery, useQueryClient, WS, delete y submodales delegando al padre por props
- **Motivo**: Alinear formulario de ticket con el patron canonico de *Form
- **Estado**: 0 errores

### [2026-12-02 14:28] — Homologacion de reset estandar sin lastResetKeyRef
- **Zonas afectadas**: IncidenciasTicketForm.tsx
- **Cambio realizado**: Eliminacion de useRef y lastResetKeyRef dejando reset estandar reactivo a ticketEdit
- **Motivo**: Permitir actualizacion en vivo de los campos del ticket ante cambios remotos por WS
- **Estado**: 0 errores

### [2026-12-02 15:13] — Extraccion de descripcion en tarjeta de vehiculo
- **Zonas afectadas**: IncidenciasTicketForm.tsx
- **Cambio realizado**: Uso de obtenerDescripcionO en formatLabelVehiculo y Badge de marca
- **Motivo**: Evitar [object Object] al editar ticket con vehiculo desde retrieve
- **Estado**: 0 errores

### [2026-12-04 07:58] — Bloqueo optimista en PATCH
- **Zonas afectadas**: mutation.mutationFn
- **Cambio realizado**: Enviar update_at en registrosPatch de jornada-prueba
- **Motivo**: Detectar conflictos 409 al editar
- **Estado**: ok

### [2026-12-04 10:32] — Piloto presencia WS en ticket
- **Zonas afectadas**: RegistroTicketForm
- **Cambio realizado**: Integrar useEditingPresence para jornada-prueba
- **Motivo**: Notificar a otros operadores cuando se edita un ticket
- **Estado**: ok

### [2026-12-04 13:39] — Eliminar limpiarPayload usando AlcPruebaPayload
- **Zonas afectadas**: mutation, onSubmit
- **Cambio realizado**: Consumir payload ya transformado desde Zod
- **Motivo**: Simplificar formulario
- **Estado**: ok

### [2026-12-07 10:32] — Refrescar listas pendientes ante conflicto de conductor/vehiculo
- **Zonas afectadas**: mutation.onError
- **Cambio realizado**: Invalidar listas de conductor y vehiculo cuando el backend responde error en conductor o vehiculo
- **Motivo**: Actualizar selector inmediatamente si otro usuario ocupo el registro
- **Estado**: ok

### [2026-12-07 11:23] — Reemplazar cards automaticas por SelectInput en Conductor y Vehiculo
- **Zonas afectadas**: RegistroTicketForm
- **Cambio realizado**: Usar SelectInput con + Nuevo libre y botones de editar/eliminar para el seleccionado
- **Motivo**: Permitir emparejar libremente multiples conductores y vehiculos pendientes
- **Estado**: ok

### [2026-12-07 12:07] — Usar nombres descriptivos en editConductorLabel/editVehiculoLabel
- **Zonas afectadas**: editConductorLabel, editVehiculoLabel
- **Cambio realizado**: Reemplazar variables cortas c y v por conductor y vehiculo
- **Motivo**: Mejorar legibilidad del codigo
- **Estado**: ok

### [2026-12-15 09:04] — Eliminar calculo redundante de es_infractor
- **Zonas afectadas**: mutationFn
- **Cambio realizado**: Se elimino calculo y envio de es_infractor en payload
- **Motivo**: Backend recalcula es_infractor en AlcPruebaSerializerCU.validate
- **Estado**: OK

### [2026-12-15 09:14] — Inline de variables y funciones de un solo uso (A.2)
- **Zonas afectadas**: Componente/utilidad
- **Cambio realizado**: Se eliminaron variables, wrappers y constantes de un solo uso pasandolas inline
- **Motivo**: Simplificacion sin afectar memoizacion ni logica de negocio
- **Estado**: OK

### [2026-11-30 09:44] — Erradicacion de VALORES_EDICION y prop edit
- **Zonas afectadas**: reset, VALORES_EDICION, TextInput
- **Cambio realizado**: Eliminacion de VALORES_EDICION y precarga en reset con eliminacion de prop edit
- **Motivo**: Permitir edicion directa y simplificar componente
- **Estado**: PASS

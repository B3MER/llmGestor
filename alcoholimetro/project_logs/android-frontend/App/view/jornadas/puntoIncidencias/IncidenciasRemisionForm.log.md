# Registro de Modificaciones: IncidenciasRemisionForm.tsx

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

### [2026-11-30 15:27] — Erradicacion de .map y fallbacks en catalogosGet
- **Zonas afectadas**: useQuery
- **Cambio realizado**: Consumo directo as OptionItem[] sin mapeo ni fallbacks
- **Motivo**: Cumplimiento Regla 3 Zero Fallbacks
- **Estado**: COMPLETADO

### [2026-11-28 21:32] — Homologacion de SelectInput y TextInput de Remision
- **Zonas afectadas**: SelectInput, TextInput, useQuery y useMemo
- **Cambio realizado**: Retiro de id prop, eliminacion de opciones envueltas en objeto, paso a arreglos planos y remocion de staleTime redundante
- **Motivo**: Homologacion con Dumb Inputs, apego al Golden Path y cero type errors
- **Estado**: 0 errores en gatekeeper, verificado.

### [2026-11-29 17:37] — Reemplazo de TextInput por DateInput en campos traslado_llegada y traslado_salida
- **Zonas afectadas**: traslado_llegada, traslado_salida (líneas 245-280)
- **Cambio realizado**: Sustitución de TextInput por DateInput con type time-date
- **Motivo**: Permitir apertura de modales de fecha y hora interactivos
- **Estado**: 0 errores en gatekeeper, verificado

### [2026-12-04 07:58] — Bloqueo optimista en PATCH
- **Zonas afectadas**: mutation.mutationFn
- **Cambio realizado**: Enviar update_at en registrosPatch de jornada-remision
- **Motivo**: Detectar conflictos 409 al editar
- **Estado**: ok

### [2026-12-04 13:39] — Eliminar limpiarPayload usando AlcRemisionPayload
- **Zonas afectadas**: mutation, onSubmit
- **Cambio realizado**: Consumir payload ya transformado desde Zod
- **Motivo**: Simplificar formulario
- **Estado**: ok

### [2026-12-15 09:04] — Eliminar import sin uso
- **Zonas afectadas**: imports
- **Cambio realizado**: Se elimino import useMemo sin uso
- **Motivo**: Limpieza de codigo muerto
- **Estado**: OK

### [2026-12-15 09:14] — Inline de variables y funciones de un solo uso (A.2)
- **Zonas afectadas**: Componente/utilidad
- **Cambio realizado**: Se eliminaron variables, wrappers y constantes de un solo uso pasandolas inline
- **Motivo**: Simplificacion sin afectar memoizacion ni logica de negocio
- **Estado**: OK

### [2026-11-30 09:44] — Erradicacion de VALORES_EDICION y prop edit
- **Zonas afectadas**: reset, VALORES_EDICION, TextInput, DateInput
- **Cambio realizado**: Eliminacion de VALORES_EDICION y precarga en reset con eliminacion de prop edit
- **Motivo**: Permitir edicion directa y simplificar formulario
- **Estado**: PASS

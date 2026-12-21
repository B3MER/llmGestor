# Registro de Modificaciones: ServiciosHeader.tsx

### [2026-12-09 08:14] — Selector de jornada en header para admin
- **Zonas afectadas**: ServiciosHeader
- **Cambio realizado**: Agregado Sheet selector de jornada usando setJornadaManual
- **Motivo**: Permitir a administradores inspeccionar jornadas anteriores o activas
- **Estado**: Completado

### [2026-12-09 08:26] — Uso de setJornadaActiva en selector de jornada
- **Zonas afectadas**: ServiciosHeader
- **Cambio realizado**: Reemplazado setJornadaManual por setJornadaActiva
- **Motivo**: Homologar invocación con setComisionSeleccionada
- **Estado**: Completado

### [2026-12-09 09:10] — Punto de estado en selector de jornada
- **Zonas afectadas**: selectorSheet
- **Cambio realizado**: Reemplaza Badge ACTIVA/FINALIZADA por punto bg-agree/bg-decline y elimina import Badge
- **Motivo**: Homologar indicador visual de estado activo/inactivo
- **Estado**: Completado

### [2026-12-09 09:47] — Uso de Card.active en selector de jornada
- **Zonas afectadas**: selectorSheet
- **Cambio realizado**: Reemplaza TouchableOpacity y punto manual por Card con interact y active={Boolean(item.jornada_activa)}
- **Motivo**: Homologar tarjeta de seleccion de jornada con Card.active
- **Estado**: Completado

### [2026-12-09 11:06] — Unificacion de accion Iniciar/Finalizar jornada
- **Zonas afectadas**: manejarAccionJornada y render principal
- **Cambio realizado**: Agrega hayJornadaActiva, condiciona Finalizar a jornadaSeleccionada?.jornada_activa y muestra Iniciar cuando !hayJornadaActiva aun seleccionando jornada apagada; unifica JSX del header
- **Motivo**: Permitir iniciar nueva jornada desde una jornada apagada cuando no hay otra activa
- **Estado**: Completado

### [2026-12-09 11:59] — Consumo de endpoint jornada/alternar
- **Zonas afectadas**: mutationAccionJornada y manejarAccionJornada
- **Cambio realizado**: Simplifica mutacion a POST jornada/alternar, elimina siguienteJornadaNum y validacion duplicada de puntosIncompletos, e invalida ['jornada'] incondicionalmente en onSuccess
- **Motivo**: Reducir logica en frontend y corregir refresco tras iniciar/finalizar jornada
- **Estado**: Completado

### [2026-12-09 12:53] — Payload con intencion y update_at en alternar
- **Zonas afectadas**: mutationAccionJornada
- **Cambio realizado**: Envia jornada_activa y update_at al finalizar, o jornada_activa=true al iniciar
- **Motivo**: Evitar accion inversa ante clics simultaneos
- **Estado**: Completado

### [2026-12-09 13:07] — Envio de update_at en jornada/alternar
- **Zonas afectadas**: mutationAccionJornada y manejarAccionJornada
- **Cambio realizado**: Envia solo { update_at } al alternar desde jornada activa y {} al iniciar sin activa
- **Motivo**: Simplificar flujo a un unico alternar seguro contra concurrencia
- **Estado**: Completado

### [2026-12-10 08:33] — Seleccion directa de nueva jornada en onSuccess
- **Zonas afectadas**: mutationAccionJornada.onSuccess
- **Cambio realizado**: Asigna inmediatamente setJornadaSeleccionada(nuevaJornada) con la respuesta de jornada/alternar antes de invalidar ['jornada']
- **Motivo**: Evitar parpadeo a Sin jornada o bloqueo en jornada anterior por carrera con WS
- **Estado**: Completado

### [2026-12-15 09:48] — Estabilizar props de FlatList para baja RAM
- **Zonas afectadas**: FlatList
- **Cambio realizado**: SeparadorLista y Empty a nivel de modulo; renderItem y keyExtractor con useCallback
- **Motivo**: Evitar desmontaje/remontaje de separadores, Empty y filas en celulares de bajos recursos
- **Estado**: OK

### [2026-12-17 13:02] — Quitar cierre/inicio de jornada en movil
- **Zonas afectadas**: ServiciosHeader
- **Cambio realizado**: Eliminada mutacion jornada/alternar y botones Finalizar/Iniciar en movil manteniendo selector h-12
- **Motivo**: Restringir cierre/apertura de jornada a la vista web
- **Estado**: PASS

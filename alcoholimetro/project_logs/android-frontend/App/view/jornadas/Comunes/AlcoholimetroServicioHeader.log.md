# Registro de Modificaciones: AlcoholimetroServicioHeader.tsx

### [2026-12-08 10:18] — Indicador de turno Sol/Luna unido al header
- **Zonas afectadas**: AlcoholimetroServicioHeader
- **Cambio realizado**: Agregado bloque izquierdo unido con overflow-hidden, bg-day/bg-night e icono Sun/Moon según esDiurno
- **Motivo**: Diferenciar visualmente el turno del punto seleccionado en el header
- **Estado**: Completado

### [2026-12-08 10:22] — Pastilla única de turno en header
- **Zonas afectadas**: AlcoholimetroServicioHeader
- **Cambio realizado**: Fondo bg-day/bg-night aplicado a toda la píldora manteniendo icono Sun/Moon a la izquierda
- **Motivo**: Unificar estilo visual de la pastilla del header
- **Estado**: Completado

### [2026-12-08 10:23] — Indicador de estado movido al extremo derecho del header
- **Zonas afectadas**: AlcoholimetroServicioHeader
- **Cambio realizado**: Movido el punto verde/rojo al final de la pastilla con ml-1.5 y pr-2.5 simétrico al icono Sun/Moon
- **Motivo**: Simetría visual en la píldora del header
- **Estado**: Completado

### [2026-12-09 08:54] — ChevronDown en selector de servicio
- **Zonas afectadas**: AlcoholimetroServicioHeader
- **Cambio realizado**: Agregado icono ChevronDown junto al texto del punto seleccionado
- **Motivo**: Indicar visualmente que el selector de servicio es desplegable
- **Estado**: Completado

### [2026-12-09 09:10] — Reordenamiento en pill del header de servicio
- **Zonas afectadas**: Service pill
- **Cambio realizado**: Mueve punto de estado bg-agree/bg-decline a la izquierda e icono Sun/Moon a la derecha
- **Motivo**: Alineacion visual solicitada
- **Estado**: Completado

### [2026-12-10 08:56] — Jornada del punto seleccionado en header de servicio
- **Zonas afectadas**: etiquetaJornada
- **Cambio realizado**: Reemplaza jornadaSeleccionada.jornada por comisionSeleccionada.jornada en etiquetaJornada y retira lectura no usada de jornadaSeleccionada
- **Motivo**: Mostrar la jornada real a la que pertenece el punto seleccionado
- **Estado**: Completado

### [2026-12-10 10:27] — Memoizacion de AlcoholimetroServicioHeader
- **Zonas afectadas**: export default
- **Cambio realizado**: Envuelve AlcoholimetroServicioHeader con memo()
- **Motivo**: Optimizar rendimiento de Comunes
- **Estado**: Completado

### [2026-12-01 11:23] — Orquestacion de retrieve al editar desde header
- **Zonas afectadas**: AlcoholimetroServicioHeader.tsx
- **Cambio realizado**: Consulta useQuery con registrosGetId bajo ['detail', 'jornada-comision', id] e invalidacion refetchType none en onSuccess
- **Motivo**: Cargar correctamente servicio, sector y CP al abrir edicion desde el lapiz del header
- **Estado**: 0 errores

### [2026-12-02 09:10] — Refresco WS de detalle abierto en Header
- **Zonas afectadas**: AlcoholimetroServicioHeader.tsx
- **Cambio realizado**: Listener onResource jornada-comision cuando formPuntoVisible esta abierto
- **Motivo**: Sincronizar formulario del lapiz en header ante cambios remotos
- **Estado**: 0 errores

<<<<<<< Updated upstream
### [2026-12-15 14:13] — Guard useIsFocused en listener WS
- **Zonas afectadas**: useEffect listener jornada-comision
- **Cambio realizado**: Agregado guard !isFocused con useIsFocused
- **Motivo**: Evitar refetches innecesarios cuando la pantalla no tiene foco
- **Estado**: PASS

### [2026-12-21 11:12] — UX P0: zona tactil en header operativo
- **Zonas afectadas**: AlcoholimetroServicioHeader
- **Cambio realizado**: Ampliados botones Replace/Pencil de h-7 w-7 a h-9 w-9 (icon 15px).
- **Motivo**: Mejorar ergonomia tactil en campo
- **Estado**: PASS
=======
### [2026-12-18 21:06] — Estandarizado formatoComision en alerta de cierre
- **Zonas afectadas**: alertaBasica
- **Cambio realizado**: Reemplazada concatenacion manual por formatoComision(comisionSeleccionada)
- **Motivo**: Estandarizar formato de comision en una sola linea
- **Estado**: 0 errores, verificado.
>>>>>>> Stashed changes

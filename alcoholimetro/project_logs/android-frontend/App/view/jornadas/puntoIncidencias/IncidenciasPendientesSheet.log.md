# Registro de Modificaciones: IncidenciasPendientesSheet.tsx

### [2026-12-08 10:06] — Sheet de conductores y vehículos sin ticket
- **Zonas afectadas**: IncidenciasPendientesSheet
- **Cambio realizado**: Creado Sheet con Pills (Todos, Conductores, Vehículos) y Card interactivo para editar o eliminar pendientes
- **Motivo**: Permitir gestionar conductores y vehículos creados antes de asociarlos a una prueba
- **Estado**: Completado

### [2026-12-08 10:30] — Iconos en Pills
- **Zonas afectadas**: OPCIONES_PILLS
- **Cambio realizado**: Agregados iconos GalleryVerticalEnd, User y Car
- **Motivo**: Homologación visual de Pills con iconos
- **Estado**: Completado

### [2026-12-10 10:23] — Memoizacion de IncidenciasPendientesSheet
- **Zonas afectadas**: export default
- **Cambio realizado**: Envuelve IncidenciasPendientesSheet con memo()
- **Motivo**: Evitar re-renders innecesarios al listar pendientes
- **Estado**: Completado

### [2026-12-15 09:48] — Estabilizar props de FlatList para baja RAM
- **Zonas afectadas**: FlatList
- **Cambio realizado**: SeparadorLista y Empty a nivel de modulo; renderItem y keyExtractor con useCallback
- **Motivo**: Evitar desmontaje/remontaje de separadores, Empty y filas en celulares de bajos recursos
- **Estado**: OK

### [2026-12-18 13:52] — Homologacion orden acciones editar/eliminar
- **Zonas afectadas**: IncidenciasPendientesSheet
- **Cambio realizado**: Invertidos iLeft/onLeft (Pencil/size 15/foreground/neutral) e iRight/onRight (Trash2/size 15/danger-foreground/danger).
- **Motivo**: Estandarizacion UX de acciones en tarjetas 3.1-3.4
- **Estado**: PASS

### [2026-12-21 11:19] — UX P0: wrap completo en pendientes
- **Zonas afectadas**: IncidenciasPendientesSheet
- **Cambio realizado**: Eliminado numberOfLines=2 en descripcion de pendientes.
- **Motivo**: Evitar cortes en nombres/vehiculos sin Sheet secundario
- **Estado**: PASS

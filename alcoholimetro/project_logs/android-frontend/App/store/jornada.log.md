# Registro de Modificaciones: jornada.ts

### [2026-12-09 08:26] — Homologación de setJornadas con setComisiones
- **Zonas afectadas**: jornadas, setJornadas, setJornadaActiva
- **Cambio realizado**: Reemplazado jornadaManualId/setJornadaManual por setJornadas(updater) con selección automática idéntica a setComisiones
- **Motivo**: Mantener una sola convención KISS en useJornadaStore
- **Estado**: Completado

### [2026-12-09 08:28] — Nomenclatura homologada jornadaSeleccionada
- **Zonas afectadas**: jornadas, jornadaSeleccionada, setJornadas, setJornadaSeleccionada
- **Cambio realizado**: Renombrado jornadaActiva/setJornadaActiva a jornadaSeleccionada/setJornadaSeleccionada simétrico a comisionSeleccionada
- **Motivo**: Homologación de variables y KISS en store
- **Estado**: Completado

### [2026-12-10 08:52] — Transicion automatica a nueva jornada activa en setJornadas
- **Zonas afectadas**: setJornadas
- **Cambio realizado**: Homologa setJornadas con setComisiones para cambiar automaticamente a la nueva jornada activa cuando la jornada seleccionada pasa de activa a inactiva
- **Motivo**: Evitar que admin quede en jornada cerrada al alternar o recibir evento WS
- **Estado**: Completado

# Registro de Modificaciones: useComisionesWorkspace.js

### [2026-12-27 14:08] — Workspace Scoped Provide/Inject del modulo Comisiones
- **Zonas afectadas**: provideComisionesWorkspace, useComisionesWorkspace
- **Cambio realizado**: Composicion de contexto de jornada, Criteria, FSM, CQRS y escucha explicita de eventos WS deleted
- **Motivo**: Eliminar Prop Drilling de +50 bindings en vista y +20 props en modal
- **Estado**: 0 errores, prettier y vite build PASS.

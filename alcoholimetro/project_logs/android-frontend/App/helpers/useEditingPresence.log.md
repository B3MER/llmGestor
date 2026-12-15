# Registro de Modificaciones: useEditingPresence.ts

### [2026-12-04 10:32] — Hook de presencia en edicion
- **Zonas afectadas**: useEditingPresence
- **Cambio realizado**: Emitir editing:start al abrir y editing:stop al cerrar/desmontar
- **Motivo**: Reutilizar logica de presencia WS en formularios
- **Estado**: ok

### [2026-12-04 12:20] — Homologar envio WS a {resource, event, data}
- **Zonas afectadas**: useEditingPresence
- **Cambio realizado**: Usar recursoId y enviar editing_start/editing_stop con {recurso_id, canal_id, user}
- **Motivo**: Alinear hook con contrato homologado
- **Estado**: ok

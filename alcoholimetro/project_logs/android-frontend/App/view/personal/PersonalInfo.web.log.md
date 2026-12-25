# Registro de Modificaciones: PersonalInfo.web.tsx

### [2026-12-18 07:51] — Implementar modal de detalle de Personal
- **Zonas afectadas**: PersonalInfoWeb
- **Cambio realizado**: Sheet de detalle con consulta ['detail', 'personal', infoId] y boton nativo para editar
- **Motivo**: Visualizar detalle completo del elemento de personal
- **Estado**: PASS

### [2026-12-18 12:41] — Retirar iconSend en boton Editar de PersonalInfoWeb
- **Zonas afectadas**: PersonalInfoWeb
- **Cambio realizado**: Eliminado iconSend={Pencil} en Sheet
- **Motivo**: Homologar botones de detalle web sin icono
- **Estado**: PASS

### [2026-12-25 07:24] — Pase quirurgico POO KISS DRY sin fallbacks
- **Zonas afectadas**: Servicios, queries, mutaciones y tipado estricto
- **Cambio realizado**: Migrado a ApiResource/ApiGateway/RealtimeClient con AbortSignal, eliminado useRefreshControl/obtenerIdO/obtenerDescripcionO/casts as/any y fallbacks ciegos
- **Motivo**: Homologacion final pre-produccion POO + KISS + Zero Fallbacks
- **Estado**: 0 errores tsc --noEmit, verificado.

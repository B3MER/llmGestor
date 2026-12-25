# Registro de Modificaciones: PersonalForm.web.tsx

### [2026-12-18 07:51] — Implementar formulario canonico RHF de Personal
- **Zonas afectadas**: PersonalFormWeb
- **Cambio realizado**: Implementado useForm + zodResolver + Controller + dirtyFields PATCH + useServerErrors, Comboboxes cargo/adscripcion y alineacion items-start
- **Motivo**: Crear y editar personal siguiendo metodologia canonica
- **Estado**: PASS

### [2026-12-25 07:24] — Pase quirurgico POO KISS DRY sin fallbacks
- **Zonas afectadas**: Servicios, queries, mutaciones y tipado estricto
- **Cambio realizado**: Migrado a ApiResource/ApiGateway/RealtimeClient con AbortSignal, eliminado useRefreshControl/obtenerIdO/obtenerDescripcionO/casts as/any y fallbacks ciegos
- **Motivo**: Homologacion final pre-produccion POO + KISS + Zero Fallbacks
- **Estado**: 0 errores tsc --noEmit, verificado.

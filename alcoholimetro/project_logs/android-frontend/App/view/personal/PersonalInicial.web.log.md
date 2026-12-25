# Registro de Modificaciones: PersonalInicial.web.tsx

### [2026-12-18 07:51] — Implementar vista orquestadora de Personal
- **Zonas afectadas**: PersonalInicialWeb
- **Cambio realizado**: Filtros con debounce 350ms, resumen de servidor, activar/desactivar e invalidacion directa en onSuccess siguiendo inicial_web.skill.md
- **Motivo**: Orquestar modulo web de Personal
- **Estado**: PASS

### [2026-12-18 08:18] — Leer actives e inactives de la respuesta paginada unica
- **Zonas afectadas**: PersonalInicialWeb
- **Cambio realizado**: Eliminado segundo useQuery de resumen y leidos count/actives/inactives directo de GET personal
- **Motivo**: Reducir a 1 sola peticion HTTP por consulta de filtros
- **Estado**: PASS

### [2026-12-18 08:35] — Ajustar ancho de filtro Cargo y Adscripcion
- **Zonas afectadas**: filtros
- **Cambio realizado**: Ajustado filtro Cargo a sm:w-44 y Adscripcion a sm:w-56
- **Motivo**: Optimizar distribucion de filtros
- **Estado**: PASS

### [2026-12-18 10:36] — Reemplazar PersonalTablaWeb por PersonalCardsWeb
- **Zonas afectadas**: PersonalInicialWeb
- **Cambio realizado**: Sustituido import y render de PersonalTablaWeb por PersonalCardsWeb tras eliminar PersonalTabla.web.tsx
- **Motivo**: Mostrar personal en tarjetas
- **Estado**: PASS

### [2026-12-25 07:24] — Pase quirurgico POO KISS DRY sin fallbacks
- **Zonas afectadas**: Servicios, queries, mutaciones y tipado estricto
- **Cambio realizado**: Migrado a ApiResource/ApiGateway/RealtimeClient con AbortSignal, eliminado useRefreshControl/obtenerIdO/obtenerDescripcionO/casts as/any y fallbacks ciegos
- **Motivo**: Homologacion final pre-produccion POO + KISS + Zero Fallbacks
- **Estado**: 0 errores tsc --noEmit, verificado.

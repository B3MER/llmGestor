# Registro de Modificaciones: PersonalFilterCriteria.js

### [2026-12-29 15:25] — Objeto de criterios y paginacion de Personal
- **Zonas afectadas**: PersonalFilterCriteria, scheduleDebounce, toQueryParams, reset, dispose
- **Cambio realizado**: Encapsulamiento de filtros opcionales con null, debounce determinista y filtro activo condicionado a superusuario
- **Motivo**: Evitar fugas de timers, race conditions y valores sinteticos prohibidos
- **Estado**: 0 errores, organizador_de_codigo y vite build PASS.

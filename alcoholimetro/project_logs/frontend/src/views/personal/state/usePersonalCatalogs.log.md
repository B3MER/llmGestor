# Registro de Modificaciones: usePersonalCatalogs.js

### [2026-12-29 15:25] — Catalogos remotos de Cargo y Area de Adscripcion
- **Zonas afectadas**: usePersonalCatalogs, filterCargoCatalogo, filterAdscripcionCatalogo, formCargoCatalogo, formAdscripcionCatalogo
- **Cambio realizado**: Configuracion de busquedas remotas paginadas con include_id y carga bajo demanda
- **Motivo**: Corregir truncamiento silencioso de page_size=200 sobre PaginacionMediana (max 100)
- **Estado**: 0 errores, organizador_de_codigo y vite build PASS.

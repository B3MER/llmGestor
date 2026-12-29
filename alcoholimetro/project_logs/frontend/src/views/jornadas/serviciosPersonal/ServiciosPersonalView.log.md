# Registro de Modificaciones: ServiciosPersonalView.vue

### [2026-12-27 01:51] — Vista Servicios y Personal
- **Zonas afectadas**: ServiciosPersonalView, ServicioCard, ServicioModal, FormBodies
- **Cambio realizado**: CardSkeleton directo, ResponsiveGrid props, cards fieles a TSX y modal unico.
- **Motivo**: Cumplir jornadas.blueprint.md y PROJECT_RULES.md.
- **Estado**: npm run build 0 errores.

### [2026-12-27 01:59] — Panel de filtros colapsable
- **Zonas afectadas**: Header, section colapsable, filtersOpen, activeFiltersCount, resetFilters
- **Cambio realizado**: Barra superior con boton Filtros+Badge y Limpiar; panel colapsable 3x2 con Buscar, Jornada, Turno, Estado, Sector y CP.
- **Motivo**: Mantener cards above-the-fold y alinear filtros con ServiciosInicial.web.tsx.
- **Estado**: npm run build 0 errores.

### [2026-12-27 11:28] — Badge jornada activa, border-l-chart-9 y Pagination
- **Zonas afectadas**: ServiciosPersonalView, jornadaController, constants, ServicioModal
- **Cambio realizado**: Badge Activa/Cerrada junto a Jornada, restauracion border-l-chart-9 en personal y paginacion de servidor con Pagination.vue.
- **Motivo**: Alineacion visual con TSX y paginacion funcional para produccion.
- **Estado**: npm run build 0 errores.

# Registro de Modificaciones: useRemoteComboboxOptions.js

### [2026-12-27 13:56] — Composable transversal de catalogos remotos paginados
- **Zonas afectadas**: useRemoteComboboxOptions
- **Cambio realizado**: Busqueda server-side con debounce limpio en onScopeDispose, AbortSignal e include_id sobre ResourceController
- **Motivo**: Erradicar truncamiento a 100 registros, .map() de strings y mergeCurrentOption en formularios
- **Estado**: 0 errores, prettier y vite build PASS.

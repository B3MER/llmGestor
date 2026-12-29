# Registro de Modificaciones: PersonalView.vue

### [2026-12-29 15:25] — Vista orquestadora macro del modulo Personal
- **Zonas afectadas**: providePersonalWorkspace, header, InfoCard/Badge adaptativos, PersonalFilterBar, PersonalCollectionSection, PersonalModalShell, ConfirmDialog, Toast
- **Cambio realizado**: Reemplazo de placeholder por vista macro declarativa pro-movil y escritorio sin Prop Drilling
- **Motivo**: Migrar modulo Personal a Vue 3 + Tailwind v4 + Tauri v2 respetando SoC y SRP
- **Estado**: 0 errores, organizador_de_codigo y vite build PASS.

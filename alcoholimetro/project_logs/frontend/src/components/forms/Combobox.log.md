# Registro de Modificaciones: Combobox.vue

### [2026-12-27 13:56] — Soporte busqueda remota y aislamiento Escape en Combobox
- **Zonas afectadas**: defineProps, defineEmits, onKeydown, overlayRef, filteredOptions
- **Cambio realizado**: Adicion de remoteSearch, loading, loadingText, evento update:search y stopPropagation en tecla Escape
- **Motivo**: Permitir catalogos paginados server-side y evitar cierre accidental de OverlayModal padre
- **Estado**: 0 errores, prettier y vite build PASS.

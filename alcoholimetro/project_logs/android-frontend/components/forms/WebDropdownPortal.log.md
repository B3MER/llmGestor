# Registro de Modificaciones: WebDropdownPortal.tsx

### [2026-12-17 15:47] — Crear portal web no bloqueante y filas compartidas para selects
- **Zonas afectadas**: WebDropdownPortal, DropdownOptionRow, DropdownEmpty, optionKeyExtractor
- **Cambio realizado**: Extraido portal con createPortal + mousedown/Escape/resize sin backdrop Modal bloqueante y componentes compartidos KISS
- **Motivo**: Permitir cambiar entre selects/dropdowns en 1 solo click como en web nativo y eliminar duplicacion
- **Estado**: PASS

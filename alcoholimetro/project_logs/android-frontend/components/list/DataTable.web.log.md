# Registro de Modificaciones: DataTable.web.tsx

### [2026-12-15 09:33] — Limpieza A.2 en components
- **Zonas afectadas**: Componente
- **Cambio realizado**: Se eliminaron imports/props sin uso y se pasaron inline variables y wrappers de un solo uso
- **Motivo**: Simplificacion sin afectar memoizacion ni API publica
- **Estado**: OK

### [2026-12-17 14:54] — Alineacion determinista alignItems por columna en DataTableWeb
- **Zonas afectadas**: Cabeceras y celdas de DataTableWeb
- **Cambio realizado**: Reemplazado ALIGN_CLASS por style.alignItems (flex-start/center/flex-end)
- **Motivo**: Corregir centrado de badges y celdas con align center/right
- **Estado**: PASS

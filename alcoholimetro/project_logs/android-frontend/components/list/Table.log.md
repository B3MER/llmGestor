# Registro de Modificaciones: Table.tsx

### [2026-12-08 11:34] — Prop editingBy en Table
- **Zonas afectadas**: TableProps, Table
- **Cambio realizado**: Agregada prop editingBy que reemplaza el botón de edición por texto 'Editando: <usuario>' y aplica border-l-static
- **Motivo**: Centralizar estado de edición colaborativa en Table siguiendo KISS
- **Estado**: Completado

### [2026-12-08 11:37] — Badge de edición en Table
- **Zonas afectadas**: Table
- **Cambio realizado**: Reemplazado Text plano por Badge variant='static' size='xs' cuando editingBy está activo
- **Motivo**: Consistencia visual con badges de estado
- **Estado**: Completado

### [2026-12-15 09:33] — Limpieza A.2 en components
- **Zonas afectadas**: Componente
- **Cambio realizado**: Se eliminaron imports/props sin uso y se pasaron inline variables y wrappers de un solo uso
- **Motivo**: Simplificacion sin afectar memoizacion ni API publica
- **Estado**: OK

### [2026-12-21 11:19] — UX P1: titulo de tabla a 2 lineas
- **Zonas afectadas**: Table
- **Cambio realizado**: Ampliado title de 1 a 2 lineas.
- **Motivo**: Evitar cortes en titulos largos de TransporteTable en 360px
- **Estado**: PASS

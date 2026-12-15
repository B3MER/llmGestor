# Registro de Modificaciones: AvanzadaCards.tsx

### [2026-12-08 11:32] — Guard de edición colaborativa en tablas de 3.4
- **Zonas afectadas**: TransporteTable, AvanzadaCards
- **Cambio realizado**: Agregado useEditingGuard en botones de edición de avanzada y transporte
- **Motivo**: Bloquear edición cuando otro usuario edita
- **Estado**: Completado

### [2026-12-08 11:34] — Uso de editingBy en Table
- **Zonas afectadas**: TransporteTable, Consolidado General
- **Cambio realizado**: Pasado editingBy al componente Table
- **Motivo**: Delegar UI de edición colaborativa a Table
- **Estado**: Completado

### [2026-12-10 10:27] — Memoizacion y limpieza de prop muerta en 3.4
- **Zonas afectadas**: AvanzadaCards
- **Cambio realizado**: Retira onPressComision no usada y memoiza statsGrupos/pillsHeader/headerComponent
- **Motivo**: Evitar re-renders innecesarios en 3.4
- **Estado**: Completado

### [2026-12-11 15:36] — Exportar TransporteTable con onEdit opcional
- **Zonas afectadas**: TransporteTable
- **Cambio realizado**: Exportado TransporteTable haciendo onEdit opcional para modo solo lectura
- **Motivo**: Reutilizar TransporteTable en AvanzadaInicial.web.tsx
- **Estado**: OK

### [2026-12-15 09:14] — Inline de variables y funciones de un solo uso (A.2)
- **Zonas afectadas**: Componente/utilidad
- **Cambio realizado**: Se eliminaron variables, wrappers y constantes de un solo uso pasandolas inline
- **Motivo**: Simplificacion sin afectar memoizacion ni logica de negocio
- **Estado**: OK

# Registro de Modificaciones: Sheet.web.tsx

### [2026-12-11 10:31] — Modal centrado de escritorio Sheet.web
- **Zonas afectadas**: SheetWeb
- **Cambio realizado**: Implementa variante web de Sheet como modal card centrado sobre la pantalla manteniendo SheetProps y AlertaPill
- **Motivo**: Adaptar modales y formularios a interfaz PC
- **Estado**: Completado

### [2026-12-11 11:59] — Cursor en backdrop y cierre
- **Zonas afectadas**: SheetWeb
- **Cambio realizado**: Agregado cursor default en backdrop y cursor-pointer en botón cerrar
- **Motivo**: Pulido de interacción en web
- **Estado**: OK

### [2026-12-15 09:33] — Limpieza A.2 en components
- **Zonas afectadas**: Componente
- **Cambio realizado**: Se eliminaron imports/props sin uso y se pasaron inline variables y wrappers de un solo uso
- **Motivo**: Simplificacion sin afectar memoizacion ni API publica
- **Estado**: OK

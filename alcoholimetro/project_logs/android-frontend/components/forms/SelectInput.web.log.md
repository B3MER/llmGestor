# Registro de Modificaciones: SelectInput.web.tsx

### [2026-12-11 11:21] — Dropdown de escritorio para SelectInput.web
- **Zonas afectadas**: SelectInputWeb
- **Cambio realizado**: Reemplaza Sheet por dropdown flotante anclado con measureInWindow y FlatList manteniendo SelectInputProps
- **Motivo**: Usar selector normal de escritorio en PC
- **Estado**: Completado

### [2026-12-11 11:25] — Hover, cursores y memoizacion en SelectInput.web
- **Zonas afectadas**: SelectOptionRow y SelectInputWeb
- **Cambio realizado**: Agrega hover:bg-muted/70, cursor-pointer en opciones, cursor default en backdrop, memo en filas y useMemo en estilo
- **Motivo**: Aplicar skill de optimizacion y UX de mouse en PC
- **Estado**: Completado

### [2026-12-11 11:50] — Altura 38px en SelectInput web
- **Zonas afectadas**: Trigger Pressable
- **Cambio realizado**: Cambiado py-3 por h-[38px] para homologar altura PC
- **Motivo**: Alineación uniforme de controles en formularios y filtros web
- **Estado**: OK

### [2026-12-11 11:59] — Hover y seleccionado visibles
- **Zonas afectadas**: SelectOptionRow
- **Cambio realizado**: Hover bg-sidebar-accent/15 y seleccionado bg-sidebar-accent con text-white
- **Motivo**: Evitar blanco sobre blanco o negro sobre negro en light/dark
- **Estado**: OK

### [2026-12-11 12:12] — Fix especificidad mb-5 vs containerClass
- **Zonas afectadas**: Contenedor raíz
- **Cambio realizado**: Default containerClass='mb-5' sin mb-5 fijo
- **Motivo**: Permitir que mb-0 alinee controles en fila web
- **Estado**: OK

### [2026-12-11 12:48] — Auto-flip arriba/abajo en dropdown
- **Zonas afectadas**: dropdownStyle
- **Cambio realizado**: Conectado computeDropdownPosition
- **Motivo**: Mostrar todas las opciones cuando está al final de la pantalla
- **Estado**: OK

### [2026-12-14 08:44] — Empty compacto solo con título
- **Zonas afectadas**: renderEmpty
- **Cambio realizado**: Pasado placeholder={null} e icon={null} a Empty
- **Motivo**: Evitar tarjeta grande con icono/descripción dentro de select
- **Estado**: OK

### [2026-12-15 09:33] — Limpieza A.2 en components
- **Zonas afectadas**: Componente
- **Cambio realizado**: Se eliminaron imports/props sin uso y se pasaron inline variables y wrappers de un solo uso
- **Motivo**: Simplificacion sin afectar memoizacion ni API publica
- **Estado**: OK

### [2026-12-17 15:47] — Migrar SelectInputWeb a WebDropdownPortal KISS
- **Zonas afectadas**: SelectInputWeb
- **Cambio realizado**: Reemplazado Modal bloqueante y OptionRow duplicado por WebDropdownPortal y DropdownOptionRow con toggle en click
- **Motivo**: Cambiar entre dropdowns en 1 click y reducir codigo duplicado
- **Estado**: PASS

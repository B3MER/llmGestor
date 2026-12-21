# Registro de Modificaciones: Comboboxes.web.tsx

### [2026-12-11 11:21] — Dropdown buscable de escritorio para Comboboxes.web
- **Zonas afectadas**: ComboboxesWeb
- **Cambio realizado**: Reemplaza Sheet por dropdown flotante con buscador autoFocus, FlatList y measureInWindow manteniendo ComboboxesProps
- **Motivo**: Usar combobox normal de escritorio en PC
- **Estado**: Completado

### [2026-12-11 11:25] — Hover, cursores y memoizacion en Comboboxes.web
- **Zonas afectadas**: ComboboxOptionRow y ComboboxesWeb
- **Cambio realizado**: Agrega hover:bg-muted/70, cursor-pointer en opciones, cursor default en backdrop, memo en filas y useMemo en estilo
- **Motivo**: Aplicar skill de optimizacion y UX de mouse en PC
- **Estado**: Completado

### [2026-12-11 11:59] — Altura 38px y colores hover/seleccionado
- **Zonas afectadas**: ComboboxOptionRow y trigger
- **Cambio realizado**: Trigger h-[38px], hover bg-sidebar-accent/15 y seleccionado bg-sidebar-accent text-white
- **Motivo**: Homologar altura y contraste en light/dark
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
- **Motivo**: Evitar tarjeta grande con icono/descripción dentro de combobox
- **Estado**: OK

### [2026-12-15 09:33] — Limpieza A.2 en components
- **Zonas afectadas**: Componente
- **Cambio realizado**: Se eliminaron imports/props sin uso y se pasaron inline variables y wrappers de un solo uso
- **Motivo**: Simplificacion sin afectar memoizacion ni API publica
- **Estado**: OK

### [2026-12-17 15:26] — Evitar desbordamiento horizontal al buscar y tabular en ComboboxesWeb
- **Zonas afectadas**: ComboboxesWeb, ComboboxOptionRow
- **Cambio realizado**: Aplicado min-w-0/minWidth:0 en RNTextInput y fila de busqueda, shrink-0 en iconos/boton limpiar, numberOfLines=1 en opciones y minDropdownWidth=220
- **Motivo**: Prevenir desplazamiento horizontal del dropdown en campos estrechos al escribir o usar Tab
- **Estado**: PASS

### [2026-12-17 15:47] — Migrar ComboboxesWeb a WebDropdownPortal KISS
- **Zonas afectadas**: ComboboxesWeb
- **Cambio realizado**: Reemplazado Modal bloqueante y OptionRow duplicado por WebDropdownPortal y DropdownOptionRow con toggle en click
- **Motivo**: Cambiar entre dropdowns en 1 click y reducir codigo duplicado
- **Estado**: PASS

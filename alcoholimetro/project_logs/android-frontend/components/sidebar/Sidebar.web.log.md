# Registro de Modificaciones: Sidebar.web.tsx

### [2026-12-11 08:47] — Sidebar lateral izquierdo para PC
- **Zonas afectadas**: SidebarWeb
- **Cambio realizado**: Implementa sidebar colapsable con secciones General, Administracion, Jornadas y Perfil
- **Motivo**: Fase 1 cascaron web
- **Estado**: Completado

### [2026-12-11 09:20] — Reemplaza Perfil por Settings en Sidebar web
- **Zonas afectadas**: ICONOS_RUTA y footer
- **Cambio realizado**: Sustituye acceso inferior perfil por settings con icono Settings
- **Motivo**: Mover perfil al menu de usuario del Header y dejar Settings en Sidebar
- **Estado**: Completado

### [2026-12-11 09:37] — Alineacion de borde inferior del Sidebar con Header
- **Zonas afectadas**: Header del SidebarWeb
- **Cambio realizado**: Cambia h-14 a h-[3.9rem] en el contenedor superior de Sidebar.web.tsx
- **Motivo**: Alinear border-b con la altura del Header en PC
- **Estado**: Completado

### [2026-12-11 09:59] — Logo escudo-dorado y titulo SSC en Sidebar
- **Zonas afectadas**: Cabecera SidebarWeb
- **Cambio realizado**: Reemplaza CSA PANEL por escudo-dorado.png a la izquierda y texto SSC
- **Motivo**: Identidad visual SSC en escritorio
- **Estado**: Completado

### [2026-12-17 14:36] — Aplicar color secondary-foreground a icono y texto en hover
- **Zonas afectadas**: renderItem
- **Cambio realizado**: Agregado estado hoveredRoute con onHoverIn/onHoverOut para cambiar colorClass del Icon y text-secondary-foreground en hover
- **Motivo**: Mantener contraste de icono y texto cuando el item del sidebar esta en hover
- **Estado**: PASS

### [2026-12-17 14:43] — Refactor KISS y eliminacion de duplicacion de iconos y altura magica
- **Zonas afectadas**: SidebarWeb completo
- **Cambio realizado**: Eliminado ICONOS_RUTA y 8 imports duplicados usando descriptors.options.tabBarIcon, removido useMemo rutasPorNombre y reemplazada altura magica h-[4.19rem] por h-12 + py-2.5
- **Motivo**: Aplicar KISS y alinear header del sidebar con Header.tsx
- **Estado**: PASS

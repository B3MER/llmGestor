# Registro de Modificaciones: PersonalTabla.web.tsx

### [2026-12-18 07:51] — Implementar tabla paginada de Personal
- **Zonas afectadas**: PersonalTablaWeb
- **Cambio realizado**: Tabla DataTable con TableSkeleton, Pagination, Badges centrados y acciones Editar/Activar/Desactivar
- **Motivo**: Gestion tabular del padron de personal
- **Estado**: PASS

### [2026-12-18 08:35] — Ajustar ancho minimo de Cargo y repartir espacio en Nombre y Adscripcion
- **Zonas afectadas**: columns
- **Cambio realizado**: Fijado cargo a flex:0 minWidth:135 y ampliados nombre_completo (flex:1.6, minWidth:220) y area_adscripcion (flex:1.4, minWidth:200)
- **Motivo**: Dar a cargo solo el espacio minimo necesario
- **Estado**: PASS

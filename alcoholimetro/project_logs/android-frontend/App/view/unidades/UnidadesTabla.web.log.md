# Registro de Modificaciones: UnidadesTabla.web.tsx

### [2026-12-17 13:51] — Tabla paginada de Unidades con DataTable y acciones
- **Zonas afectadas**: UnidadesTablaWeb
- **Cambio realizado**: Implementada tabla con DataTable, Pagination, badges de estatus/estado y acciones editar/desactivar
- **Motivo**: Listado web de parque vehicular
- **Estado**: PASS

### [2026-12-17 14:46] — Reemplazar ListSkeleton por skeleton de DataTable real
- **Zonas afectadas**: Estado isLoading
- **Cambio realizado**: Implementado skeleton tabular con cabecera, columnas y 6 filas usando Skeleton
- **Motivo**: Evitar layout movil en carga de tabla web
- **Estado**: PASS

### [2026-12-17 14:54] — Conectar onRowPress a onInfo y centrar badges de estatus/estado
- **Zonas afectadas**: columns y DataTable
- **Cambio realizado**: Agregada prop onInfo para clic en fila y envueltos badges en View items-center justify-center
- **Motivo**: Abrir card de info en clic de fila y centrar estatus/estado
- **Estado**: PASS

### [2026-12-17 14:57] — Aislar self-start de Badge para centrado real en columnas
- **Zonas afectadas**: columns estatus_unidad y activo
- **Cambio realizado**: Envuelto Badge en View interno dentro de View w-full items-center justify-center
- **Motivo**: Evitar que self-start de Badge.tsx anule el centrado de DataTableWeb
- **Estado**: PASS

### [2026-12-17 14:59] — Ajustar anchos fijos y reparto proporcional en columnas de tabla
- **Zonas afectadas**: columns de UnidadesTablaWeb
- **Cambio realizado**: Fijado flex: 0 en Placa (120px), Estatus (120px), Estado (95px) y Acciones (96px); repartido sobrante entre Marca (flex 1), Submarca (flex 1.2) y Tipo de Uso (flex 1.5)
- **Motivo**: Optimizar distribucion horizontal de columnas en DataTableWeb
- **Estado**: PASS

### [2026-12-17 15:11] — Mostrar boton de activar en acciones cuando la unidad esta inactiva
- **Zonas afectadas**: UnidadesTablaWebProps, columns[acciones]
- **Cambio realizado**: Agregado prop onActivate y boton CheckCircle2 cuando !item.activo en la columna Acciones
- **Motivo**: Permitir activar unidades inactivas desde las acciones de fila
- **Estado**: PASS

### [2026-12-17 15:25] — Usar TableSkeleton centralizado en UnidadesTablaWeb
- **Zonas afectadas**: UnidadesTablaWeb
- **Cambio realizado**: Reemplazado skeleton inline por <TableSkeleton rows={6} columns={6} />
- **Motivo**: Cumplir separacion de componentes y KISS
- **Estado**: PASS

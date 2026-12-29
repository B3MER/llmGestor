# Registro de Modificaciones: GestionCards.tsx

### [2026-12-08 10:36] — Icono homologado en pill Todos
- **Zonas afectadas**: OPCIONES_FILTRO
- **Cambio realizado**: Cambiado icono de Todos a GalleryVerticalEnd igual que en 3.1
- **Motivo**: Consistencia visual en todas las pills Todos
- **Estado**: Completado

### [2026-12-08 11:22] — Guard y badge de edición en tarjeta de apoyo 3.2
- **Zonas afectadas**: ApoyoCard
- **Cambio realizado**: Agregado useEditingGuard y editingBy en Card
- **Motivo**: Mostrar pestaña Editando y bloquear swipe durante edición ajena
- **Estado**: Completado

### [2026-12-10 10:18] — Memoizacion y limpieza de props muertas en 3.2
- **Zonas afectadas**: RegistrosCards
- **Cambio realizado**: Retira props no usadas onEditComision/onChangeComision/onPressComision, memoiza statsGrupos/pillsHeader/headerComponent y envuelve con memo()
- **Motivo**: Evitar re-renders innecesarios en 3.2
- **Estado**: Completado

### [2026-12-01 10:13] — Tipado List en GestionCards
- **Zonas afectadas**: GestionCards.tsx
- **Cambio realizado**: Uso de JornadaPersonalApoyoList en tarjetas de listado
- **Motivo**: Alinear tarjetas 3.2 con AlcJornadaPersonalApoyoSerializerL
- **Estado**: 0 errores

### [2026-12-11 13:35] — Exportar ApoyoCard con acciones opcionales
- **Zonas afectadas**: ApoyoCard
- **Cambio realizado**: Exportado ApoyoCard haciendo opcionales onEdit y onDelete
- **Motivo**: Permitir reutilizar ApoyoCard en modo solo lectura en PC
- **Estado**: OK

### [2026-12-14 11:35] — Homologar ApoyoCard y agregar Badge puntoLabel
- **Zonas afectadas**: ApoyoCard
- **Cambio realizado**: Homologado estilo (p-3.5, font-bold, shrink-0) y agregado Badge puntoLabel con MapPin
- **Motivo**: Igualar visualmente tarjetas de apoyo y alcoholímetro
- **Estado**: OK

### [2026-12-14 11:42] — Reordenar badges y quitar secondary en adscripción
- **Zonas afectadas**: ApoyoCard
- **Cambio realizado**: Ordenado Punto -> Vehículo -> Rol -> Adscripción y cambiado variant de adscripción a info
- **Motivo**: Homologar orden y colores de badges con AlcoholimetroPersonal
- **Estado**: OK

### [2026-12-15 09:04] — Eliminar fallback manual de estadoFuerza
- **Zonas afectadas**: RegistrosCardsProps, statsGrupos
- **Cambio realizado**: Se hizo obligatorio stats.estadoFuerza y se elimino fallback manual
- **Motivo**: Fuente unica de verdad desde jornada-resumen
- **Estado**: OK

### [2026-12-15 09:14] — Inline de variables y funciones de un solo uso (A.2)
- **Zonas afectadas**: Componente/utilidad
- **Cambio realizado**: Se eliminaron variables, wrappers y constantes de un solo uso pasandolas inline
- **Motivo**: Simplificacion sin afectar memoizacion ni logica de negocio
- **Estado**: OK

<<<<<<< Updated upstream
### [2026-12-18 13:03] — Adaptar estilos web h-full y hover:border-static en ApoyoCard
- **Zonas afectadas**: ApoyoCard
- **Cambio realizado**: Condicionado cardStyle y padding para web manteniendo mb-3 en movil
- **Motivo**: Homologar tarjetas de apoyo en grilla web sin duplicar componente
- **Estado**: PASS

### [2026-12-18 13:16] — Estandarizar botones size=15 y colores en ApoyoCard
- **Zonas afectadas**: ApoyoCard
- **Cambio realizado**: Aplicado size=15, foreground/danger-foreground y leftVariant/rightVariant
- **Motivo**: Homologar botones con Personal/Unidades
- **Estado**: PASS

### [2026-12-18 13:52] — Homologacion orden acciones editar/eliminar
- **Zonas afectadas**: ApoyoCard
- **Cambio realizado**: Invertidos iLeft/onLeft (Pencil/neutral) e iRight/onRight (Trash2/danger) para homologar con Personal y Unidades.
- **Motivo**: Estandarizacion UX de acciones en tarjetas 3.1-3.4
- **Estado**: PASS

### [2026-12-21 11:19] — UX P0: wrap completo en ApoyoCard
- **Zonas afectadas**: ApoyoCard
- **Cambio realizado**: Eliminado truncado en metaRows y ampliado tituloPersonal a 3 lineas al no existir Sheet.
- **Motivo**: Evitar perdida de adscripcion y vehiculo en campo
- **Estado**: PASS
=======
### [2026-12-18 18:54] — Homologacion responsive de ApoyoCard
- **Zonas afectadas**: ApoyoCard, renderItem
- **Cambio realizado**: Separado header (icono + titulo) del bloque de badges a ancho completo; corregido contraste de icono y eliminado wrapper memo redundante
- **Motivo**: Homologar ApoyoCard con AlcoholimetroPersonal para Android y Desktop
- **Estado**: 0 errores, verificado.

### [2026-12-18 18:59] — Jerarquia visual sobria en ApoyoCard
- **Zonas afectadas**: ApoyoCard
- **Cambio realizado**: Pasado Punto, Vehiculo y Adscripcion a filas de metadata limpia; rol con badge secondary sobrio y header min-h-[44px]
- **Motivo**: Homologar ApoyoCard con AlcoholimetroPersonal y eliminar ruido visual
- **Estado**: 0 errores, verificado.

### [2026-12-18 19:01] — Cambio de Badge secondary a muted
- **Zonas afectadas**: ApoyoCard
- **Cambio realizado**: Reemplazado variant secondary por muted en badge de Rol
- **Motivo**: Evitar badges secondary/primary en todo el proyecto
- **Estado**: 0 errores, verificado.

### [2026-12-18 19:02] — Retiro de bordes divisores internos en Card
- **Zonas afectadas**: Secciones internas
- **Cambio realizado**: Eliminados border-b y border-t internos conservando espaciado
- **Motivo**: Evitar redundancia con el divisor y footer nativos de Card.tsx
- **Estado**: 0 errores, verificado.

### [2026-12-18 19:14] — Orden de InfoCards y badge de rol en ApoyoCard
- **Zonas afectadas**: ApoyoCard, statsGrupos, areaAccent
- **Cambio realizado**: Orden Estado de fuerza -> Unidades -> Alcoholimetro -> resto; ApoyoCard muestra solo rol con icono ShieldCheck; limpiado areaAccent
- **Motivo**: Homologar orden movil/web y estilo de rol en ApoyoCard
- **Estado**: 0 errores, verificado.
>>>>>>> Stashed changes

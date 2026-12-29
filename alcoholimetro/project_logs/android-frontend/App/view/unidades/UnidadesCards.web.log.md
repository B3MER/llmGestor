# Registro de Modificaciones: UnidadesCards.web.tsx

### [2026-12-18 10:16] — Crear vista en tarjetas responsive para Unidades
- **Zonas afectadas**: UnidadesCardsWeb, UnidadCard
- **Cambio realizado**: Implementada grilla responsive de tarjetas con CardSkeleton, Badge, Pagination y acciones Editar/Activar/Desactivar
- **Motivo**: Reemplazar tabla web por tarjetas en Unidades
- **Estado**: PASS

### [2026-12-18 10:23] — Renderizar fotografia de unidad en tarjetas
- **Zonas afectadas**: UnidadCard
- **Cambio realizado**: Agregado Image con fallbackIcon Car en cabecera de cada tarjeta
- **Motivo**: Visualizar fotografia de la unidad directamente en la tarjeta
- **Estado**: PASS

### [2026-12-18 10:26] — Agregar borde izquierdo de estado activo/inactivo en UnidadCard
- **Zonas afectadas**: UnidadCard
- **Cambio realizado**: Aplicado border-l-4 border-l-agree (activa) y border-l-decline (inactiva)
- **Motivo**: Homologar indicador visual lateral con tarjetas del proyecto
- **Estado**: PASS

### [2026-12-18 10:47] — Compactar padding vertical y aplicar hover static con resaltado de Ver detalle
- **Zonas afectadas**: UnidadCard
- **Cambio realizado**: Reducido padding vertical (px-4 py-3, pb-2, py-2, pt-2) y agregado estado hover con bg-static/10 y resaltado en Ver detalle
- **Motivo**: Homologar densidad visual y feedback de interaccion con PersonalCards
- **Estado**: PASS

### [2026-12-18 12:41] — Delegar acciones y Ver detalle a Card mediante iLeft/iRight/onPress
- **Zonas afectadas**: UnidadCard
- **Cambio realizado**: Eliminado estado hover y footer manual; conectadas props interact, onPress, iLeft/onLeft, iRight/onRight y rightVariant en Card
- **Motivo**: Usar comportamiento nativo de Card y mantener espaciado compacto
- **Estado**: PASS

### [2026-12-18 12:46] — Agregar mb-5 inferior para evitar solapamiento con botones de Card
- **Zonas afectadas**: UnidadCard
- **Cambio realizado**: Agregado mb-5 en el bloque inferior de datos
- **Motivo**: Evitar que botones flotantes de Card tapen estatus
- **Estado**: PASS

### [2026-12-18 12:53] — Retirar mb-5 temporal del cuerpo de UnidadCard
- **Zonas afectadas**: UnidadCard
- **Cambio realizado**: Eliminado mb-5 innecesario tras usar footer en flujo de Card
- **Motivo**: Limpiar espaciado inferior
- **Estado**: PASS

### [2026-12-18 12:55] — Agregar hover:border-static en UnidadCard
- **Zonas afectadas**: UnidadCard
- **Cambio realizado**: Agregada clase hover:border-static en cardStyle
- **Motivo**: Feedback visual de borde en hover
- **Estado**: PASS

### [2026-12-18 18:35] — Homologación de Card de Unidades
- **Zonas afectadas**: UnidadCard
- **Cambio realizado**: Eliminado Badge Activa/Inactiva y activado dot nativo de Card (active={item.activo})
- **Motivo**: Homologar tarjetas de personal y unidades usando el indicador nativo de Card
- **Estado**: 0 errores, verificado.

### [2026-12-18 19:02] — Retiro de bordes divisores internos en Card
- **Zonas afectadas**: Secciones internas
- **Cambio realizado**: Eliminados border-b y border-t internos conservando espaciado
- **Motivo**: Evitar redundancia con el divisor y footer nativos de Card.tsx
- **Estado**: 0 errores, verificado.

### [2026-12-25 07:24] — Pase quirurgico POO KISS DRY sin fallbacks
- **Zonas afectadas**: Servicios, queries, mutaciones y tipado estricto
- **Cambio realizado**: Migrado a ApiResource/ApiGateway/RealtimeClient con AbortSignal, eliminado useRefreshControl/obtenerIdO/obtenerDescripcionO/casts as/any y fallbacks ciegos
- **Motivo**: Homologacion final pre-produccion POO + KISS + Zero Fallbacks
- **Estado**: 0 errores tsc --noEmit, verificado.

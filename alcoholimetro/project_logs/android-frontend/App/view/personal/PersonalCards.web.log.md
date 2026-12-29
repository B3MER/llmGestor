# Registro de Modificaciones: PersonalCards.web.tsx

### [2026-12-18 10:36] — Crear vista en tarjetas responsive para Personal
- **Zonas afectadas**: PersonalCardsWeb, PersonalCard
- **Cambio realizado**: Implementada grilla responsive de tarjetas con borde lateral agree/decline, CardSkeleton, Badge, Pagination y acciones Editar/Activar/Desactivar
- **Motivo**: Reemplazar tabla web por tarjetas en Personal
- **Estado**: PASS

### [2026-12-18 10:47] — Compactar padding vertical y aplicar hover static con resaltado de Ver detalle
- **Zonas afectadas**: PersonalCard
- **Cambio realizado**: Reducido padding vertical (px-4 py-3, pb-2, py-2, pt-2) y agregado estado hover con bg-static/10 y resaltado en Ver detalle
- **Motivo**: Mejorar densidad visual y feedback de interaccion en tarjetas
- **Estado**: PASS

### [2026-12-18 12:41] — Delegar acciones y Ver detalle a Card mediante iLeft/iRight/onPress
- **Zonas afectadas**: PersonalCard
- **Cambio realizado**: Eliminado estado hover y footer manual; conectadas props interact, onPress, iLeft/onLeft, iRight/onRight y rightVariant en Card
- **Motivo**: Usar comportamiento nativo de Card y mantener espaciado compacto
- **Estado**: PASS

### [2026-12-18 12:46] — Agregar mb-5 inferior para evitar solapamiento con botones de Card
- **Zonas afectadas**: PersonalCard
- **Cambio realizado**: Agregado mb-5 en el bloque inferior de datos
- **Motivo**: Evitar que botones flotantes de Card tapen adscripcion o RFC
- **Estado**: PASS

### [2026-12-18 12:53] — Retirar mb-5 temporal del cuerpo de PersonalCard
- **Zonas afectadas**: PersonalCard
- **Cambio realizado**: Eliminado mb-5 innecesario tras usar footer en flujo de Card
- **Motivo**: Limpiar espaciado inferior
- **Estado**: PASS

### [2026-12-18 12:55] — Agregar hover:border-static en PersonalCard
- **Zonas afectadas**: PersonalCard
- **Cambio realizado**: Agregada clase hover:border-static en cardStyle
- **Motivo**: Feedback visual de borde en hover
- **Estado**: PASS

### [2026-12-18 18:35] — Homologación de Card de Personal
- **Zonas afectadas**: PersonalCard
- **Cambio realizado**: Eliminado Badge Activo/Inactivo y activado dot nativo de Card (active={item.activo})
- **Motivo**: Homologar tarjetas de personal y unidades usando el indicador nativo de Card
- **Estado**: 0 errores, verificado.

### [2026-12-18 19:02] — Retiro de bordes divisores internos en Card
- **Zonas afectadas**: Secciones internas
- **Cambio realizado**: Eliminados border-b y border-t internos conservando espaciado
- **Motivo**: Evitar redundancia con el divisor y footer nativos de Card.tsx
- **Estado**: 0 errores, verificado.

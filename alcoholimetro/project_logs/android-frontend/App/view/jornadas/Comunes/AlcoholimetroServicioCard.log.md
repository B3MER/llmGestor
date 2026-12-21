# Registro de Modificaciones: AlcoholimetroServicioCard.tsx

### [2026-12-08 10:57] — Guard de edición colaborativa en tarjeta de servicio
- **Zonas afectadas**: AlcoholimetroServicioCard
- **Cambio realizado**: Agregado useEditingGuard('jornada-comision', ...)
- **Motivo**: Bloquear swipe de edición/eliminación mientras otro usuario edita
- **Estado**: Completado

### [2026-12-08 11:01] — Uso de prop editingBy en Card
- **Zonas afectadas**: AlcoholimetroServicioCard
- **Cambio realizado**: Pasado editingBy={editingByOther?.username ?? null} al Card
- **Motivo**: Delegar estilo de edición al componente Card
- **Estado**: Completado

### [2026-12-08 11:12] — Limpieza KISS y eliminación de onChangePunto
- **Zonas afectadas**: AlcoholimetroServicioCard
- **Cambio realizado**: Eliminada prop muerta onChangePunto, variables intermedias iLeft/onLeft y ternarios anidados
- **Motivo**: Simplificar componente siguiendo KISS
- **Estado**: Completado

### [2026-12-09 09:12] — Uso de Card.active
- **Zonas afectadas**: Encabezado de tarjeta
- **Cambio realizado**: Reemplaza punto manual bg-agree/bg-decline por prop active={Boolean(comision.servicio_activo)} en Card
- **Motivo**: Eliminar duplicacion de punto de estado
- **Estado**: Completado

### [2026-12-10 10:14] — onPress recibe comision para memoizacion
- **Zonas afectadas**: onPress
- **Cambio realizado**: Permite pasar onPress directo desde FlatList pasando comision al presionar
- **Motivo**: Evitar arrow functions inline en ServiciosCards
- **Estado**: Completado

### [2026-12-10 10:27] — Memoizacion de AlcoholimetroServicioCard
- **Zonas afectadas**: export default
- **Cambio realizado**: Envuelve AlcoholimetroServicioCard con memo()
- **Motivo**: Optimizar rendimiento de Comunes
- **Estado**: Completado

### [2026-12-01 09:56] — Extraccion segura de clave en Card
- **Zonas afectadas**: AlcoholimetroServicioCard.tsx
- **Cambio realizado**: Uso de obtenerDescripcionO(comision.clave) en prop index de Card
- **Motivo**: Prevenir Render Error por objetos {id, descripcion} en Card
- **Estado**: 0 errores

### [2026-12-11 13:24] — Eliminado texto Ver detalle
- **Zonas afectadas**: Footer de AlcoholimetroServicioCard
- **Cambio realizado**: Quitado el texto Ver detalle → del pie de la tarjeta
- **Motivo**: Liberar esquina inferior derecha para botones de Card.web
- **Estado**: OK

### [2026-12-18 13:03] — Adaptar estilos web h-full y hover:border-static en AlcoholimetroServicioCard
- **Zonas afectadas**: AlcoholimetroServicioCard
- **Cambio realizado**: Condicionado cardStyle y padding para web manteniendo mb-3 en movil
- **Motivo**: Homologar tarjetas de servicios en grilla web sin duplicar componente
- **Estado**: PASS

### [2026-12-18 13:16] — Estandarizar botones size=15/colores y quitar borde superior de personal asignado
- **Zonas afectadas**: AlcoholimetroServicioCard
- **Cambio realizado**: Aplicado size=15, foreground/danger-foreground, leftVariant/rightVariant y retirada linea border-t en totalPersonal
- **Motivo**: Homologar botones con Personal/Unidades y limpiar separador duplicado
- **Estado**: PASS

### [2026-12-18 13:52] — Homologacion orden acciones editar/eliminar
- **Zonas afectadas**: AlcoholimetroServicioCard
- **Cambio realizado**: Invertidos iLeft/onLeft (Pencil/neutral) e iRight/onRight (Trash2/danger) para homologar con Personal y Unidades.
- **Motivo**: Estandarizacion UX de acciones en tarjetas 3.1-3.4
- **Estado**: PASS

### [2026-12-21 11:19] — UX P1: colonia a 2 lineas
- **Zonas afectadas**: AlcoholimetroServicioCard
- **Cambio realizado**: Ampliado textoUbicacion de 1 a 2 lineas.
- **Motivo**: Distinguir colonias largas desde lista
- **Estado**: PASS

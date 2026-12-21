# Registro de Modificaciones: AlcoholimetroPersonal.tsx

### [2026-12-08 10:57] — Guard de edición colaborativa en tarjeta de personal
- **Zonas afectadas**: AlcoholimetroPersonal
- **Cambio realizado**: Agregado useEditingGuard('jornada-personal', ...)
- **Motivo**: Bloquear swipe de edición/eliminación mientras otro usuario edita
- **Estado**: Completado

### [2026-12-08 11:01] — Uso de prop editingBy en Card
- **Zonas afectadas**: AlcoholimetroPersonal
- **Cambio realizado**: Pasado editingBy={editingByOther?.username ?? null} al Card
- **Motivo**: Delegar estilo de edición al componente Card
- **Estado**: Completado

### [2026-12-10 10:27] — Memoizacion de AlcoholimetroPersonal
- **Zonas afectadas**: export default
- **Cambio realizado**: Envuelve AlcoholimetroPersonal con memo()
- **Motivo**: Optimizar rendimiento de Comunes
- **Estado**: Completado

### [2026-12-14 11:35] — Agregar Badge de punto con prop puntoLabel
- **Zonas afectadas**: AlcoholimetroPersonal
- **Cambio realizado**: Agregada prop opcional puntoLabel y Badge con icono MapPin
- **Motivo**: Identificar punto, clave y turno en Estado de Fuerza PC
- **Estado**: OK

### [2026-12-14 11:42] — Cambiar variant Otro de secondary a chart-5
- **Zonas afectadas**: ROLES_PERSONAL_CONFIG
- **Cambio realizado**: Actualizado variant de Otro a chart-5
- **Motivo**: Reservar variant secondary solo para Badge de punto
- **Estado**: OK

### [2026-12-18 13:03] — Adaptar estilos web h-full y hover:border-static en AlcoholimetroPersonal
- **Zonas afectadas**: AlcoholimetroPersonal
- **Cambio realizado**: Condicionado cardStyle y padding para web manteniendo mb-3 en movil
- **Motivo**: Homologar tarjetas de personal en grilla web sin duplicar componente
- **Estado**: PASS

### [2026-12-18 13:16] — Estandarizar botones size=15 y colores en AlcoholimetroPersonal
- **Zonas afectadas**: AlcoholimetroPersonal
- **Cambio realizado**: Aplicado size=15, foreground/danger-foreground y leftVariant/rightVariant
- **Motivo**: Homologar botones con Personal/Unidades
- **Estado**: PASS

### [2026-12-18 13:52] — Homologacion orden acciones editar/eliminar
- **Zonas afectadas**: AlcoholimetroPersonal
- **Cambio realizado**: Invertidos iLeft/onLeft (Pencil/neutral) e iRight/onRight (Trash2/danger) para homologar con Personal y Unidades.
- **Motivo**: Estandarizacion UX de acciones en tarjetas 3.1-3.4
- **Estado**: PASS

### [2026-12-21 11:19] — UX P0: wrap completo en AlcoholimetroPersonal
- **Zonas afectadas**: AlcoholimetroPersonal
- **Cambio realizado**: Eliminado truncado en metaRows y ampliado nombre a 3 lineas al no existir Sheet.
- **Motivo**: Lectura completa de punto y vehiculo en tarjeta
- **Estado**: PASS

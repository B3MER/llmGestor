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

<<<<<<< Updated upstream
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
=======
### [2026-12-18 18:54] — Refactor responsive y tipado estricto
- **Zonas afectadas**: Header, Badges, Props genericas
- **Cambio realizado**: Separado header (icono + titulo full width) del bloque de badges flex-wrap; eliminado any con PersonalCardItem y obtenerDescripcionO; dot nativo active cuando existe
- **Motivo**: Corregir layout apretado en Android y Desktop sin overfitting
- **Estado**: 0 errores, verificado.

### [2026-12-18 18:59] — Jerarquia visual sobria y metadata estructurada
- **Zonas afectadas**: ROLES_PERSONAL_CONFIG, Header, metaRows, Badges
- **Cambio realizado**: Pasado Punto y Vehiculo a filas de metadata limpia; paleta sobria de roles (info para Responsable, secondary para resto); header min-h-[44px] y dot active solo con interaccion
- **Motivo**: Eliminar ruido visual tipo arcoiris y alinear tarjetas en Estado de Fuerza
- **Estado**: 0 errores, verificado.

### [2026-12-18 19:01] — Cambio de Badge secondary a muted
- **Zonas afectadas**: ROLES_PERSONAL_CONFIG
- **Cambio realizado**: Reemplazado variant secondary por muted en roles neutros
- **Motivo**: Evitar badges amarillos/primary en todo el proyecto
- **Estado**: 0 errores, verificado.

### [2026-12-18 19:02] — Retiro de bordes divisores internos en Card
- **Zonas afectadas**: Secciones internas
- **Cambio realizado**: Eliminados border-b y border-t internos conservando espaciado
- **Motivo**: Evitar redundancia con el divisor y footer nativos de Card.tsx
- **Estado**: 0 errores, verificado.

### [2026-12-18 19:14] — Highlight de tecnico y encargado y border-l web
- **Zonas afectadas**: ROLES_PERSONAL_CONFIG, bgLine
- **Cambio realizado**: Responsable y Tecnico aplicador con variant uncheck; border-l-indigo-500 en web de solo lectura; tipos importados desde types
- **Motivo**: Homologar highlight de alerta y color de Alcoholimetro en web 3.2
- **Estado**: 0 errores, verificado.

### [2026-12-18 19:15] — Cambio de color de highlight a amarillo day
- **Zonas afectadas**: ROLES_PERSONAL_CONFIG
- **Cambio realizado**: Cambiado variant de Responsable y Tecnico aplicador de uncheck a day
- **Motivo**: Usar color amarillo de alerta en los roles destacados
- **Estado**: 0 errores, verificado.
>>>>>>> Stashed changes

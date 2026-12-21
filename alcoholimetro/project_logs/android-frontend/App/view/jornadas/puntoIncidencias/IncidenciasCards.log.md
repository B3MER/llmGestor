# Registro de Modificaciones: IncidenciasCards.tsx

### [2026-12-08 10:36] — Icono homologado en pill Todos
- **Zonas afectadas**: PILL_OPTIONS
- **Cambio realizado**: Cambiado icono de Todos a GalleryVerticalEnd igual que en 3.1
- **Motivo**: Consistencia visual en todas las pills Todos
- **Estado**: Completado

### [2026-12-08 11:01] — Uso de prop editingBy en Card
- **Zonas afectadas**: IncidenciaCard
- **Cambio realizado**: Pasado editingBy={editingByOther?.username ?? null} al Card
- **Motivo**: Delegar estilo de edición al componente Card
- **Estado**: Completado

### [2026-12-08 11:05] — Eliminado Badge duplicado de edición
- **Zonas afectadas**: IncidenciaCard
- **Cambio realizado**: Removido Badge 'Editando por' interno al delegar esa UI a Card.editingBy
- **Motivo**: Evitar duplicación con la pestaña inferior de Card
- **Estado**: Completado

### [2026-12-10 10:23] — Memoizacion y limpieza de props muertas en 3.3
- **Zonas afectadas**: RegistrosCards
- **Cambio realizado**: Retira props no usadas comision/onPressComision, memoiza statsGrupos/pillsHeader/headerComponent y envuelve con memo()
- **Motivo**: Evitar re-renders innecesarios en 3.3
- **Estado**: Completado

### [2026-12-04 10:32] — Indicador visual de edicion en card
- **Zonas afectadas**: IncidenciaCard
- **Cambio realizado**: Aplicar border-l-static y badge Editando por username
- **Motivo**: Mostrar aviso en tiempo real cuando otro operador edita
- **Estado**: ok

### [2026-12-04 10:36] — Limpiar condicion de contenedor de boleta
- **Zonas afectadas**: IncidenciaCard
- **Cambio realizado**: Remover esEspecial de la condicion del View superior de boleta
- **Motivo**: Evitar View vacio tras mover Badge Cero Tolerancia al footer
- **Estado**: ok

### [2026-12-04 10:55] — Alerta al intentar editar/eliminar card en edicion
- **Zonas afectadas**: IncidenciaCard
- **Cambio realizado**: Bloquear onLeft/onRight con alertaBasica si editingByOther esta activo
- **Motivo**: Informar al usuario por que no puede editar o eliminar mientras otro operador edita
- **Estado**: ok

### [2026-12-04 11:09] — Reordenar badges boleta, ticket, unidad y estado de edicion
- **Zonas afectadas**: IncidenciaCard
- **Cambio realizado**: Mover Ticket junto a Boleta arriba de Unidad y colocar badge Editando por en el footer solo cuando editingByOther este activo
- **Motivo**: Mejorar jerarquia visual y estetica de la tarjeta
- **Estado**: ok

### [2026-12-04 12:49] — Acceso directo a editingMap por recurso y id
- **Zonas afectadas**: IncidenciaCard
- **Cambio realizado**: Leer editingMap['jornada-prueba']?.[item.id] sin :
- **Motivo**: Alinear con estructura anidada de useEditingStore
- **Estado**: ok

### [2026-12-04 12:57] — Simplificar IncidenciaCard con useEditingGuard
- **Zonas afectadas**: IncidenciaCard
- **Cambio realizado**: Reemplazar logica local de editingStore y alertaBasica por useEditingGuard
- **Motivo**: Reducir codigo repetitivo manteniendo la misma funcionalidad
- **Estado**: ok

### [2026-12-04 13:31] — Reutilizar esInfractor de useUserStore
- **Zonas afectadas**: IncidenciaCard
- **Cambio realizado**: Reemplazar calculo duplicado de umbral y esSobrepasado por useUserStore.getState().esInfractor
- **Motivo**: Evitar duplicar regla de negocio de infractor
- **Estado**: ok

### [2026-12-04 13:39] — Usar item.es_infractor del backend
- **Zonas afectadas**: IncidenciaCard
- **Cambio realizado**: Leer item.es_infractor directo sin recalcular en card
- **Motivo**: Fuente unica de verdad en backend
- **Estado**: ok

### [2026-12-11 13:54] — Acciones opcionales en IncidenciaCard
- **Zonas afectadas**: IncidenciaCard
- **Cambio realizado**: Hechos opcionales interact, onPress, iLeft/onLeft e iRight/onRight cuando no se pasan onEdit/onDelete
- **Motivo**: Permitir reutilizar IncidenciaCard en modo solo lectura en PC
- **Estado**: OK

### [2026-12-15 09:14] — Inline de variables y funciones de un solo uso (A.2)
- **Zonas afectadas**: Componente/utilidad
- **Cambio realizado**: Se eliminaron variables, wrappers y constantes de un solo uso pasandolas inline
- **Motivo**: Simplificacion sin afectar memoizacion ni logica de negocio
- **Estado**: OK

### [2026-12-18 13:03] — Adaptar estilos web h-full y hover:border-static en IncidenciaCard
- **Zonas afectadas**: IncidenciaCard
- **Cambio realizado**: Condicionado cardStyle y padding para web manteniendo mb-3 en movil
- **Motivo**: Homologar tarjetas de incidencias en grilla web sin duplicar componente
- **Estado**: PASS

### [2026-12-18 13:16] — Estandarizar botones size=15 y colores en IncidenciaCard
- **Zonas afectadas**: IncidenciaCard
- **Cambio realizado**: Aplicado size=15, foreground/danger-foreground y leftVariant/rightVariant
- **Motivo**: Homologar botones con Personal/Unidades
- **Estado**: PASS

### [2026-12-18 13:52] — Homologacion orden acciones editar/eliminar
- **Zonas afectadas**: IncidenciaCard
- **Cambio realizado**: Invertidos iLeft/onLeft (Pencil/neutral) e iRight/onRight (Trash2/danger) para homologar con Personal y Unidades.
- **Motivo**: Estandarizacion UX de acciones en tarjetas 3.1-3.4
- **Estado**: PASS

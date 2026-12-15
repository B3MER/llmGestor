# Registro de Modificaciones: ServiciosPuntoForm.tsx

### [2026-11-29 10:26] — Simplificacion de onSuccess desacoplando suscripcion y refetch manual
- **Zonas afectadas**: GestionServicioForm onSuccess
- **Cambio realizado**: Eliminacion de parseo manual de nuevoId, suscripcion imperativa e invalidacion redundante en onSuccess
- **Motivo**: Delegar suscripcion al useEffect de ServiciosInicial y reactividad a TanStack Query
- **Estado**: 0 errores, gatekeeper verificado

### [2026-11-30 12:47] — Limpieza de formulario punto comision
- **Zonas afectadas**: useForm, useMutation, catalogosGet
- **Cambio realizado**: Eradicacion de dirtyFields, formateos edit y mapeos innecesarios
- **Motivo**: Simplificacion arquitectonica y uso directo de SerializerO
- **Estado**: COMPLETADO

### [2026-12-08 10:57] — Presencia colaborativa en edición de punto
- **Zonas afectadas**: ServiciosPuntoForm
- **Cambio realizado**: Agregado hook useEditingPresence('jornada-comision', ...)
- **Motivo**: Evitar ediciones concurrentes en 3.1
- **Estado**: Completado

### [2026-12-08 15:07] — Cambio de Comboboxes a SelectInput en Sector
- **Zonas afectadas**: sector, listaSectores
- **Cambio realizado**: Reemplazado Comboboxes de adscripcion por SelectInput con carga directa
- **Motivo**: Homologación de catálogos pequeños en SelectInput
- **Estado**: Completado

### [2026-11-28 17:35] — Refactorización Base y Homologación de Contratos
- **Zonas afectadas**: Imports, hook `useForm`, mutation `jornada-comision`, inputs JSX (`SelectInput`, `Comboboxes`, `TextInput`, `TextArea`).
- **Cambio realizado**: 
  1. Retiro de prop obsoleta `id` en todos los inputs.
  2. Sustitución de `fetchData` por `onSearchChange` hacia React Query.
  3. Eliminación de llamada imperativa a `registrosGet('jornada')`, usando lectura síncrona de `jornadaActiva` en Zustand.
  4. Adherencia a la Regla 8 (Dirty PATCH): `reset(VALORES_EDICION)` inicia en vacío y usa `edit` para placeholders.
  5. Reflejo estricto de longitudes de BD en Zod (`cuadrante` máx 10, `region` máx 50).
- **Motivo**: Optimización para gama baja, eliminación de deuda técnica Vue/DOM y prevención de fallos de red.
- **Estado**: 0 errores en `tsc --noEmit`.

### [2026-11-28 21:19] — Eliminación de Sobre-Ingeniería y Homologación Golden Path
- **Zonas afectadas**: useQuery fallbacks, constantes de módulo, enlaces de error y tipoEdit
- **Cambio realizado**: 1. Eliminación de parser local de errores getError y serverErrors, usando directamente errors[campo]?.message. 2. Adopción de constantes de módulo EMPTY_OPTIONS y OPCIONES_TURNO. 3. Simplificación de tipoEdit evitando doble ternaria. 4. Retiro de llamadas redundantes a mutation.reset().
- **Motivo**: Apego estricto a los skills mutation_form y error_binding, optimización de render en gama baja y eliminación de deuda técnica.
- **Estado**: 0 errores, verificado.

### [2026-11-28 22:04] — Sincronización Realtime y Suscripción Inmediata de Comisiones
- **Zonas afectadas**: onSuccess en useMutation, suscripción en WebSocket y emisión global en backend
- **Cambio realizado**: 1. En ServiciosPuntoForm.tsx, suscripción inmediata con registrosService.subscribe(nuevoId) e invalidación incondicional de query. 2. En ServiciosInicial.tsx, conexión resiliente al canal comision con fallback 0 para escuchar global_broadcast sin comisiones previas. 3. En AlcUbicacionComisionViewSet (backend), perform_create con doble emisión a comisiones de la jornada y global_broadcast, además de perform_destroy global. 4. Creación del skill canónico realtime_sync.skill.md.
- **Motivo**: Resolver fallo de sincronización en creación de servicios donde no se suscribía ni actualizaba en tiempo real.
- **Estado**: 0 errores, verificado con gatekeeper.

### [2026-12-01 09:56] — Prop edit en Comboboxes e invalidacion de detalle
- **Zonas afectadas**: ServiciosPuntoForm.tsx
- **Cambio realizado**: Uso de obtenerDescripcionO en prop edit de Comboboxes e invalidacion de query detail al editar
- **Motivo**: Mostrar valor visual actual al editar desde retrieve
- **Estado**: 0 errores

### [2026-12-01 10:10] — Remocion de useQueryClient del formulario
- **Zonas afectadas**: ServiciosPuntoForm.tsx
- **Cambio realizado**: Eliminacion de useQueryClient e invalidateQueries dejando notificacion via onSuccess
- **Motivo**: Desacoplar el Mutation Leaf del cache del padre
- **Estado**: 0 errores

### [2026-12-04 07:41] — Envio de update_at en PATCH de ServiciosPuntoForm
- **Zonas afectadas**: ServiciosPuntoForm.tsx
- **Cambio realizado**: Inclusion de update_at en payload al editar
- **Motivo**: Habilitar bloqueo optimista en piloto 3.1
- **Estado**: 0 errores

### [2026-12-04 07:45] — Eliminacion de fallback en update_at
- **Zonas afectadas**: ServiciosPuntoForm.tsx
- **Cambio realizado**: Envio directo de update_at: comisionEdit.update_at en PATCH
- **Motivo**: Cumplir regla Zero Fallbacks
- **Estado**: 0 errores

### [2026-12-11 13:46] — Soft delete activo=true en catálogos
- **Zonas afectadas**: useQuery catálogos
- **Cambio realizado**: Agregado activo: true en servicio, adscripcion y codigo_postal
- **Motivo**: Evitar opciones inactivas en selects
- **Estado**: OK

### [2026-12-15 09:14] — Inline de variables y funciones de un solo uso (A.2)
- **Zonas afectadas**: Componente/utilidad
- **Cambio realizado**: Se eliminaron variables, wrappers y constantes de un solo uso pasandolas inline
- **Motivo**: Simplificacion sin afectar memoizacion ni logica de negocio
- **Estado**: OK

### [2026-11-30 09:44] — Erradicacion de VALORES_EDICION y prop edit
- **Zonas afectadas**: reset, VALORES_EDICION, TextInput
- **Cambio realizado**: Eliminacion de VALORES_EDICION y precarga en reset con eliminacion de prop edit
- **Motivo**: Permitir edicion directa y simplificar componente
- **Estado**: PASS

### [2026-11-30 11:35] — Precarga canónica de IDs en reset desde SerializerO
- **Zonas afectadas**: ServiciosPuntoForm
- **Cambio realizado**: Inicialización en reset con obtenerIdO para servicio, sector y ubicacion_catalogo y etiquetas de respaldo con obtenerDescripcionO
- **Motivo**: Eliminación de fallbacks en edición y habilitación nativa de dirtyFields
- **Estado**: ESTABLE

### [2026-11-30 11:54] — Limpieza de mutación y erradicación de dirtyFields
- **Zonas afectadas**: ServiciosPuntoForm
- **Cambio realizado**: Eliminación de dirtyFields y props edit en selectores usando useRegistroMutation puro
- **Motivo**: Arquitectura simplificada
- **Estado**: ESTABLE

### [2026-11-30 12:03] — Mutación nativa pura con useMutation
- **Zonas afectadas**: ServiciosPuntoForm
- **Cambio realizado**: Implementación de mutación nativa y compacta con useMutation sin dirtyFields ni capas intermedias
- **Motivo**: Simplificación máxima
- **Estado**: ESTABLE

### [2026-11-30 12:23] — Limpieza de onSuccess
- **Zonas afectadas**: ServiciosPuntoForm
- **Cambio realizado**: Ajuste de callback onSuccess estándar sin dependencias de suscripción residual
- **Motivo**: Paridad con backend
- **Estado**: ESTABLE

### [2026-11-30 12:41] — Eliminación de mapeos en useQuery
- **Zonas afectadas**: ServiciosPuntoForm
- **Cambio realizado**: Consumo directo de resp.data en listaServicios y resultadosSector sin .map(), y adopción de descripcion en resultadosCodigoPostal
- **Motivo**: Optimización y limpieza de código
- **Estado**: ESTABLE

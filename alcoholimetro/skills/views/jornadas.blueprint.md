# Blueprint de Dominio y Estándar Escalable — `frontend/src/views/jornadas/`

Este blueprint aplica al subsistema **Desktop/Web (`csa/frontend`, Vue 3 + Tauri 2)** y complementa los planos globales de `~/llmGestor/skills/services/` y `~/llmGestor/skills/standards/agentic_pragmatism_standards.skill.md`.

---

## 1. Contratos Backend SSOT, Red, WS y Caché
- **Sobre canónico intacto (`RealtimeCacheBridge`)**:
  - Toda lectura `ResourceController.list(params, { signal })` conserva el sobre crudo `{ message, code, count, next, previous, data }` en `CacheKeys.list(...)` para que `RealtimeCacheBridge.mutateEnvelopeList` reconcilie eventos `created`, `updated` y `deleted` sin adaptadores `unwrap*` prohibidos.
- **Canales WS multicanal (`acquire` / `release` con `onScopeDispose`)**:
  - `useJornadaContext()` adquiere `('registros', 'system', 1)` y lo libera en `onScopeDispose`.
  - La capa `use*Queries` del módulo adquiere `('registros', 'comision', 0)`, sincroniza el diff (`subscribe` / `unsubscribe`) de IDs visibles + ID activo en modal, y libera en `onScopeDispose`.
- **Asimetría `jornada` (`GET` vs `POST`)**:
  - Los filtros `GET` (`jornada-comision`, `jornada-personal`, etc.) filtran por `jornada__jornada` (`jornadaSeleccionada.jornada`).
  - La creación `POST` (`jornada-comision`) envía la PK (`jornadaActiva.id`).
- **Separación estricta `SerializerL` vs `SerializerR` (Zero `obtenerIdO` / `obtenerDescripcionO`)**:
  - Los listados y paneles de detalle consumen campos SSOT de `*SerializerL` (`descripcion`, `servicio_tipo_id`, `ubicacion_completa`, `personal_count`, `*_id` y relaciones planas).
  - La edición hidrata desde `retrieve(id)` (`*SerializerR`, con relaciones `{ id, descripcion }`) en una `queryKey` aislada `['hydration', resourceName, id]` (`staleTime: 0`, `refetchOnMount: 'always'`) para no colisionar con proyecciones `SerializerL` en `RealtimeCacheBridge`.
- **Catálogos remotos sin truncamiento ni `mergeCurrentOption`**:
  - Usar `useRemoteComboboxOptions` + `<Combobox remote-search @update:search="..." />` sincronizando `pinSelectedId(fieldValue)` para que el backend SSOT garantice la opción activa mediante `include_id` + `search`.
- **Mutaciones Single-Flight en 1 viaje HTTP**:
  - Bloquear re-entradas mientras `isPending.value === true`.
  - Usar directamente `ResourceController.patch(id, values, { baseline, version })` capturando `ERROR_CODES.EMPTY_PATCH` y `ERROR_CODES.CONFLICT` (`409` con recarga explícita autorizada por el usuario, sin watchers circulares de `refetch`).
  - Con `verbose = True` en los ViewSets, reconciliar inmediatamente con `services.bridge.reconcileMutation(...)` sin cadenas `create -> retrieve`.

---

## 2. Anatomía Quirúrgica Estándar por Módulo (`<= 180 LOC` por archivo, `0` Comentarios)

```text
views/<dominio>/<modulo>/
├── <EntidadPlural>View.vue               # Vista Orquestadora (solo layout macro + ConfirmDialog + Toast)
├── <entidad>Schemas.js                   # Zod schemas (.transform deterministas) + build*InitialValues desde SerializerR
├── domain/
│   ├── <Entidad>FilterCriteria.js        # Clase POO Criteria + paginación + debounce con onScopeDispose
│   ├── <Entidad>ConfirmMachine.js        # Clase POO de confirmaciones (baja + descarte de formulario sucio)
│   └── <Entidad>ModalMachine.js          # Clase POO FSM (solo IDs canónicos, modos finitos, guarda isDirty, 409)
├── state/
│   ├── use<Entidad>Catalogs.js           # Catálogos lazy estáticos y remotos independientes por contexto (filtro vs form)
│   ├── use<Entidad>Queries.js            # CQRS Lecturas con { signal }, diff WS, sub-recursos bajo demanda e hidratación
│   ├── use<Entidad>Mutations.js          # CQRS Comandos atómicos Single-Flight por entidad de dominio
│   └── use<EntidadPlural>Workspace.js    # Fachada Provide/Inject con Symbol + listener exclusivo WS event === 'deleted'
└── components/
    ├── <Entidad>FilterBar.vue            # Grids con items-start, null + clearable, 0 'TODOS'
    ├── <Entidad>CollectionSection.vue    # Skeleton + Empty bifurcado (con filtros vs sin registros) + Grid/Table + Pagination
    ├── <Entidad>Card.vue                 # Presentacional puro sobre campos SSOT
    ├── <Entidad>ModalShell.vue           # Único OverlayModal gobernado por <Entidad>ModalMachine
    ├── <Entidad>DetailPanel.vue          # Panel de detalle extraído fuera del Shell del Modal
    ├── ModalFormFeedback.vue             # Banner compartido de conflicto 409 y errores globales (text-decline)
    ├── ModalFormActions.vue              # Pie compartido de acciones Cancelar / Guardar
    └── <Entidad>Form.vue                 # VeeValidate + Zod + defineField + baseline + useFormServerErrors
```

---

## 3. Reglas Inmutables de UI y Tokens
- **Modal único sin apilamiento**: Un único `OverlayModal` alternando modos finitos de `<Entidad>ModalMachine`.
- **Tokens válidos**:
  - `Toast`: `'default' | 'agree' | 'decline' | 'info'`.
  - Errores en texto: `text-decline`.
  - `Card`: `clickable` cuando responde a `@click`.
  - `CardSkeleton` / `ListSkeleton`: directos sin envolver en `ResponsiveGrid`.
  - Grids de filtros y formularios: siempre `items-start` (prohibido `items-end`).

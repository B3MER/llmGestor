# Diccionario Técnico de Concurrencia, Flujo de Datos y Sincronización (`llmGestor`)

Referencia personal de estudio y catálogo base de invariantes para agentes y verificadores (`systems_verifier`).

---

## 1. Ciclo de Vida, Foco y Estado Reactivo (Frontend)

### 1.1. `Double-Fetch on Focus`
- **Clasificación:** Antipatrón (Malo)
- **Detectabilidad en `llmGestor`:** Estática determinista (`AST` de ciclo de vida + `IR`: `declarative_queries ∩ imperative_refetches ≠ ∅`).
- **Explicación:** Ocurre cuando una misma vista combina un mecanismo declarativo de consulta activado por foco (ej. `useQuery` con `enabled: isFocused` o `refetchOnMount`) y un efecto imperativo de foco/montaje (ej. `useFocusEffect` o `useEffect` llamando `refetchQueries` / `invalidateQueries` / `refetch()`) sobre la misma clave de caché.
- **Cuándo sucede:** Al navegar entre pestañas o pantallas de regreso (ej. ir de `3.2` a `3.1`) cuando el `staleTime` venció o el foco cambia.
- **Señal de alerta en logs/código:** Dos `GET` idénticos al mismo endpoint en el mismo segundo tras cambiar de vista.
- **Cómo evitarlo:** Elegir **una sola fuente de verdad** para el refresco por foco: o bien dejar que la query declarativa (`enabled: isFocused` + `staleTime`) maneje el ciclo, o usar `refetchQueries` imperativo únicamente si la query no se re-habilita por foco.
- **Ejemplo (Malo vs. Solución):**
  - *Malo:* `useQuery({ queryKey: ['comision'], enabled: isFocused })` + `useFocusEffect(() => { queryClient.refetchQueries({ queryKey: ['comision'], stale: true }); })`.
  - *Solución:* Conservar solo `useQuery({ queryKey: ['comision'], enabled: isFocused, staleTime: 30_000 })` y eliminar el `refetchQueries` redundante en `useFocusEffect`.

---

### 1.2. `Transient Parameter Cascade` (`Stale-Param Waterfall`)
- **Clasificación:** Antipatrón (Malo)
- **Detectabilidad en `llmGestor`:** Estática estructural (`AST` + `IR`: `param_sync_effects` modificando un parámetro leído por `declarative_queries`).
- **Explicación:** Una vista monta leyendo un parámetro inicial o de respaldo (ej. `jornada = 10001`), dispara un `GET` con ese parámetro, y milisegundos después un `useEffect` sincroniza el store global cambiando el parámetro al real (ej. `jornada = 10000`), disparando un segundo `GET`.
- **Cuándo sucede:** Al regresar a una vista cuya selección activa vive en un store externo (`Zustand`/`Redux`) que se hidrata o reconcilia después del primer render.
- **Señal de alerta en logs/código:** Peticiones consecutivas al mismo recurso con distinto query param (`?jornada=10001` seguido de `?jornada=10000` en < 100 ms).
- **Cómo evitarlo:** Derivar el parámetro directamente del store de forma síncrona antes de habilitar la query (`enabled: isFocused && listo && param !== null`) en lugar de inicializar con un fallback y corregirlo en un `useEffect`.
- **Ejemplo (Malo vs. Solución):**
  - *Malo:* `const id = seleccion ?? lista[0]?.id;` + `useEffect(() => setSeleccion(otra), [lista]);`
  - *Solución:* Resolver la selección inicial en la acción de carga o bloquear `enabled` hasta que el estado inicial esté reconciliado.

---

### 1.3. `Request Race / Stale Response Override` (`AbortSignal` + Keying)
- **Clasificación:** Antipatrón (Malo) / Solución: **Patrón `AbortSignal` + QueryKey parametrizada** (Bueno)
- **Detectabilidad en `llmGestor`:** Parcial en estático (`AST` verifica si `queryKey` incluye todos los parámetros variables y si `fetch`/`axios` recibe `signal`); la carrera temporal real depende de latencia.
- **Explicación:** El usuario cambia rápido de filtro o punto (`A` → `B`). Si la respuesta de `A` tarda más que `B` y no se cancela ni se aísla por clave, al llegar pisa la UI con datos viejos de `A`.
- **Cuándo sucede:** Cambios rápidos de selector, búsqueda en vivo (*typeahead*) o redes móviles lentas.
- **Cómo evitarlo:** Incluir todos los parámetros en la `queryKey` (`['recurso', comisionId, filtro]`) y propagar `({ signal })` al cliente HTTP (`axios`/`fetch`) para abortar peticiones obsoletas.
- **Ejemplo de uso (Bueno):** `queryFn: ({ signal }) => api.get('/items', { params: { comisionId }, signal })`.

---

### 1.4. `Zombie Listener / Unmounted Tab Leak` (`Focus Guard`)
- **Clasificación:** Antipatrón (Malo) / Solución: **Patrón `Focus Guard`** (Bueno)
- **Detectabilidad en `llmGestor`:** Estática determinista (`AST` + `Alloy`: `NoUnprotectedMountedScreen`).
- **Explicación:** En plataformas o navegadores donde las pestañas permanecen montadas en segundo plano (`keepMounted` en Web o `freezeOnBlur: false`), los listeners (`onResource`, `AppState`, timers) siguen activos aunque el usuario esté en otra pantalla, disparando `invalidateQueries` fantasma.
- **Cuándo sucede:** Al cambiar de pestaña y recibir eventos de WebSocket en pestañas ocultas.
- **Cómo evitarlo:** Condicionar todo `useEffect` de suscripción a `if (!isFocused) return;` y retornar siempre su función `unsubscribe()` en el cleanup.
- **Ejemplo de uso (Bueno):**
  ```ts
  useEffect(() => {
      if (!isFocused) return;
      const unsub = service.onResource('recurso', handler);
      return () => unsub();
  }, [isFocused]);
  ```

---

### 1.5. `Thundering Herd on Token Refresh / Reconnect` (`Single-Flight Lock`)
- **Clasificación:** Antipatrón (Malo) / Solución: **Patrón `Single-Flight Refresh Queue`** (Bueno)
- **Detectabilidad en `llmGestor`:** Parcial en estático (`AST` verifica promesa compartida en interceptor `401` y deduplicación en `onopen`); el pico real se valida bajo carga/runtime.
- **Explicación:** Cuando el JWT expira o cae el WebSocket, N peticiones concurrentes reciben `401` (o N vistas reaccionan a `onopen`) y disparan N renovaciones de token o N ráfagas de `GET` al mismo tiempo.
- **Cuándo sucede:** Al volver de segundo plano en móvil o tras expirar el `access_token`.
- **Cómo evitarlo:** Compartir una única promesa en vuelo (`refreshPromise`) en el interceptor HTTP para encolar las peticiones mientras se renueva el token, y deduplicar suscripciones/invalidaciones al reconectar WS.

---

## 2. Sincronización en Tiempo Real (WebSocket + Caché)

### 2.1. `Broadcast Amplification (N + 1 Fanout)`
- **Clasificación:** Antipatrón (Malo)
- **Detectabilidad en `llmGestor`:** Estática determinista (`AST` + `Alloy`: `NoDuplicateBroadcast`).
- **Explicación:** El servidor emite un mismo evento tanto a un canal global (`global_broadcast`) como a `N` canales específicos (`comision_<id>`). Todo cliente conectado al canal global y suscrito a `N` comisiones recibe el mismo mensaje múltiples veces (`1 + N`).
- **Cuándo sucede:** En vistas de supervisor con múltiples puntos suscritos cuando se crean/eliminan entidades raíz (`jornada`, `jornada-comision`).
- **Cómo evitarlo:** Separar estrictamente canales globales vs. canales por entidad: si un evento se emite por `emitir_ws_global`, no emitirlo también por `emitir_ws("comision", ids, ...)`.

---

### 2.2. `Dual-Trigger Event Echo`
- **Clasificación:** Antipatrón (Malo)
- **Detectabilidad en `llmGestor`:** Estática determinista (`AST` + `TLA+`: `max_fanout <= 1`).
- **Explicación:** Una sola mutación de dominio dispara 2 eventos WS distintos (ej. evento del recurso hijo + evento del corte/resumen padre) y el cliente escucha ambos para invalidar la misma query (`jornada-resumen`), duplicando cada `GET`.
- **Cuándo sucede:** Cuando señales en backend emiten eventos redundantes o el frontend suscribe listeners superpuestos sobre el mismo resumen.
- **Cómo evitarlo:** Emitir 1 evento canónico por cambio de estado en backend y mantener 1 solo camino de invalidación por recurso en cada vista.

---

### 2.3. `Silent Offline Drop` (`Offline Fallback`)
- **Clasificación:** Antipatrón (Malo) / Solución: **Patrón `Offline Fallback Guard`** (Bueno)
- **Detectabilidad en `llmGestor`:** Estática determinista (`AST` + `TLA+`: `OfflineNeverDropped`).
- **Explicación:** Una mutación (`POST`/`PATCH`/`DELETE`) confía exclusivamente en que el WebSocket le avisará para refrescar la lista/resumen. Si el socket está caído (`readyState !== 1`), la BD cambia pero la pantalla queda desactualizada.
- **Cuándo sucede:** Zonas de baja cobertura móvil o durante reconexión WS.
- **Cómo evitarlo:** En `onSuccess` de cada mutación, comprobar `if (wsService.socket?.readyState !== 1)` e invalidar localmente las queries afectadas.

---

### 2.4. `Optimistic Drift / Dirty-State Overwrite`
- **Clasificación:** Antipatrón (Malo) / Solución: **Patrón `Dirty Fields PATCH + Rollback`** (Bueno)
- **Detectabilidad en `llmGestor`:** Parcial en estático (`AST` de formularios verifica uso de `dirtyFields` y `onError` rollback en mutaciones optimistas).
- **Explicación:** Enviar el objeto completo del formulario en `PATCH` sobrescribe campos que otro usuario modificó concurrentemente; o actualizar la caché optimista sin revertirla cuando el backend responde `400`/`409`.
- **Cómo evitarlo:** Enviar solo campos modificados (`dirtyFields`) en ediciones parciales y revertir cualquier actualización optimista en `onError`.

---

## 3. Concurrencia, Transacciones y Base de Datos (Backend)

### 3.1. `Pre-Commit WS Race (Dirty Read)` (`transaction.on_commit`)
- **Clasificación:** Antipatrón (Malo) / Solución: **Patrón `Post-Commit Broadcast`** (Bueno)
- **Detectabilidad en `llmGestor`:** Estática determinista (`AST` backend verifica que `emitir_ws` en `post_save`/`post_delete`/`perform_*` esté dentro de `transaction.on_commit`).
- **Explicación:** Emitir un evento WebSocket dentro de una transacción SQL abierta *antes* de que se ejecute `COMMIT`. El cliente recibe el aviso en milisegundos, dispara un `GET` en otro worker y lee el estado anterior de la BD (o falla si la transacción luego hace `ROLLBACK`).
- **Cuándo sucede:** Bajo carga o dentro de bloques `with transaction.atomic():` en `signals.py` o `viewsets.py`.
- **Ejemplo de uso (Bueno):** `transaction.on_commit(lambda: emitir_ws("comision", cid, "recurso", "updated"))`.

---

### 3.2. `Lost Update (Missing Optimistic Lock)` (`409 Conflict`)
- **Clasificación:** Antipatrón (Malo) / Solución: **Patrón `Optimistic Locking (update_at + select_for_update)`** (Bueno)
- **Detectabilidad en `llmGestor`:** Estática estructural (`AST` backend verifica `select_for_update()` + validación de versión/`409`; `AST` frontend verifica envío del token de versión en formularios y `useEditingPresence`).
- **Explicación:** Dos usuarios abren el mismo registro; el primero guarda y el segundo guarda minutos después sin verificar si el registro cambió, pisando silenciosamente los cambios del primero.
- **Cómo evitarlo:** Exigir `update_at` (o `ETag`/versión) en `PATCH`/`PUT`/`DELETE`, bloquear la fila con `select_for_update()` dentro de `transaction.atomic()` y devolver `409 Conflict` si no coincide, complementado en UI con presencia en vivo (`useEditingPresence`).

---

### 3.3. `N+1 Lazy Serialization`
- **Clasificación:** Antipatrón (Malo)
- **Detectabilidad en `llmGestor`:** Estática determinista (`db_analyzer` + `extract_db_flow`).
- **Explicación:** Un queryset lista `N` registros sin `select_related` / `prefetch_related`, y el serializer o un bucle en Python accede a una relación `ForeignKey` o `ManyToMany` por cada fila, ejecutando `1 + N` consultas SQL.
- **Cuándo sucede:** Listados paginados, serializers con campos anidados o propiedades `@property` que navegan relaciones.
- **Cómo evitarlo:** Declarar `select_related(...)` para relaciones `FK`/`OneToOne` y `prefetch_related(...)` para `M2M`/reversas en `get_queryset()`.

---

### 3.4. `Unbounded Query / Full-Table Aggregation`
- **Clasificación:** Antipatrón (Malo)
- **Detectabilidad en `llmGestor`:** Parcial en estático (`db_analyzer` detecta falta de paginación o filtros en listados) + medición empírica (`bench.py` / `EXPLAIN`).
- **Explicación:** Endpoints que devuelven colecciones completas sin paginación (`page_size`), traen columnas innecesarias sin `.only()`/`.values()`, o ejecutan múltiples `Count`/`Sum` sobre tablas grandes sin índices compuestos.
- **Cuándo sucede:** Al crecer el histórico de jornadas/registros en producción.
- **Cómo evitarlo:** Forzar paginación en listados, proyectar solo columnas necesarias en resúmenes y añadir índices compuestos en los campos de filtro frecuente (`activo`, `comision`, `jornada`).

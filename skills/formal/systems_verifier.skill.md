---
name: systems_verifier
description: Arquitectura agnóstica de verificación de flujo, ciclo de vida, concurrencia, eventos WS y consultas BD (Adapter -> IR -> Rules -> Engines -> Orchestrator).
---

# Systems Verifier (`tools/systems_verifier/`)

## 1. Propósito
Suite agnóstica para detectar antipatrones de red, ciclo de vida reactivo, concurrencia, eventos en tiempo real y consultas a base de datos (catálogo completo de 13 conceptos en `~/llmGestor/dictionary.md`) en **cualquier** proyecto, sin acoplarse a nombres concretos de vistas, hooks o modelos.

## 2. Arquitectura Obligatoria (3 Capas + Motores Formales + Orquestador)
```text
tools/systems_verifier/
├── ir_schema.json          # Contrato IR único (versionado)
├── schema_validator.py     # Validador estricto contra ir_schema.json
├── orchestrator.py         # Detecta capacidades del repo, ejecuta adapters -> rules -> engines
├── adapters/               # ÚNICA capa que lee código fuente (.py/.ts/.tsx) mediante AST
├── rules/                  # 1 archivo por invariante; SOLO leen el IR en memoria (PROHIBIDO leer código fuente)
└── engines/                # Integración opcional/automática con TLA+, Alloy y db_analyzer cuando apliquen
```

## 3. Cobertura Esperada de Invariantes (desde `~/llmGestor/dictionary.md`)
Cuando se construya o actualice `tools/systems_verifier/`, debe cubrir las invariantes aplicables a las capacidades detectadas en el proyecto:
- **Frontend Lifecycle (`has_frontend_lifecycle`):**
  1. `no_double_fetch_on_focus`: `declarative_queries` con `enabled_on_focus` + `imperative_refetches` sobre la misma `resource_key`.
  2. `no_transient_param_cascade`: `param_sync_effects` sobreescribiendo variables en `param_deps` de `declarative_queries`.
  3. `no_request_race`: `declarative_queries` con `param_deps` variables sin `uses_abort_signal` ni `key_covers_params`.
  4. `no_unprotected_listener`: `focus_guarded_listeners == false` en vistas con contexto de foco/queries.
  5. `no_thundering_herd`: `has_http_refresh_interceptor` sin `single_flight_refresh` o WS sin `ws_dedup_subscribe`.
  6. `no_optimistic_drift`: `form_mutations` de actualización parcial (`PATCH`) sin `uses_dirty_fields` o mutaciones optimistas sin `has_error_rollback`.
- **Realtime WS (`has_realtime_ws`):**
  7. `no_broadcast_amplification`: mismo evento emitido en `global` y `scoped` (también verificable en `engines/` vía Alloy).
  8. `no_dual_trigger_echo`: **solo** cuando una misma mutación/origen backend emite 2+ eventos WS distintos que en la misma vista invalidan la misma `queryKey` (nunca marcar como error cuando múltiples recursos independientes invalidan un resumen consolidado).
  9. `no_silent_offline_drop`: mutaciones sin fallback offline (`readyState !== 1` / invalidación local), considerando que formularios hijos pueden delegar el refresco mediante su prop `onSuccess` al componente padre que sí posee el guard offline.
  10. `pre_commit_ws_race`: `realtime_channels` emitidos desde persistencia/ORM con `in_on_commit == false`.
- **Backend Concurrency & DB (`has_backend_orm`):**
  11. `no_lost_update`: evaluar sobre los métodos de entrada HTTP mutantes (`update`, `partial_update`, `destroy`, `put`, `patch`, `delete`, `@action` mutantes) que **realmente ejecuten operaciones de escritura/persistencia** (`save`, `update`, `create`, `delete`, `super().*`); excluir únicamente handlers cuyo cuerpo solo lanza excepción o retorna sin tocar BD. No excluir `@action` `POST` con patrón *check-then-create* (`if exists: create`) sin lock/atomicidad. No marcar `perform_update`, `perform_destroy` o `Serializer.update` aislados si el ViewSet o su clase base/mixin ya aplican `select_for_update` + validación de versión (`409`).
  12. `no_n_plus_one` y `no_unbounded_query`: `no_n_plus_one` solo aplica a endpoints concretos con `queryset`/modelo propio (excluir clases `Mixin` base sin modelo propio, evaluando siempre a los ViewSets hijos concretos) cuando el endpoint/serializer realmente accede a relaciones (`FK`/`M2M`/anidados), nunca en catálogos planos sin relaciones ni en endpoints de agregación SQL pura (`.aggregate`/`.values`) **solo si** tampoco serializan instancias ORM ni iteran relaciones en bucles Python; `no_unbounded_query` solo aplica a listados de colecciones, nunca a endpoints de agregación/resumen que devuelven un único objeto agregado.

## 4. Principio de Seguridad (Teorema de Rice — Cero Falsos Negativos)
Por el Teorema de Rice, ningún analizador estático puede garantizar 100% de precisión y 100% de cobertura simultáneamente sobre programas arbitrarios. Por ello, toda afinación para eliminar un falso positivo debe aprobar esta validación antes de aplicarse:
- **Regla anti-sesgo:** Prohibido suprimir un hallazgo mediante exclusiones amplias si existe una ruta de ejecución donde ese mismo patrón oculte un bug real (p. ej., no excluir métodos por tener `.aggregate()` si en otra línea del mismo método iteran un queryset; no excluir `@action(methods=["post"])` si realizan *check-then-create* sin atomicidad; no excluir handlers por tener `raise` si otra rama sí muta BD). Toda exclusión debe demostrar invariante seguro por doble condición estructural.

## 5. Reglas Duras de Construcción (Cero *Overfitting*, Cero Falsos `PASS`)
1. **Separación estricta Adapter vs Rule:**
   - Ningún archivo en `rules/` puede abrir, leer o buscar strings dentro de archivos `.ts`, `.tsx`, `.js`, `.jsx` o `.py` del proyecto analizado. Toda regla recibe el diccionario IR validado contra `ir_schema.json`.
   - Ningún adaptador ni regla puede contener nombres propios de proyectos (`csa`, `alcoholimetro`, `ServiciosInicial`, `AlcJornada`, etc.).
2. **Descubrimiento dinámico por AST:**
   - `adapters/` analiza estructura sintáctica real y rellena el IR en una sola pasada.
   - En Python (`ast`), detectar llamadas de emisión WS y comprobar si están dentro de `transaction.on_commit` (propagando funciones de módulo, callbacks locales y `self.<metodo>` pasados a `on_commit` / `partial`), excluyendo clases `*Consumer` de WebSocket puro sin persistencia en BD. Resolver herencia de clases base/mixins en ViewSets y distinguir si un endpoint es catálogo plano vs. relacional o resumen agregado vs. listado de colección.
   - En TypeScript/TSX, usar parsing estructural / AST (`typescript` compiler API vía Node) para extraer `declarative_queries`, `imperative_refetches`, `param_sync_effects`, `ws_listeners`, `offline_mutations`, `form_mutations` y `client_resilience`. Al analizar hooks de foco/ciclo de vida (`useFocusEffect`, `useEffect`, etc.), desenvolver callbacks envueltos en memoización (p. ej. `useCallback(() => ...)` o referencias a funciones locales) conservando el contexto del hook contenedor. Clasificar como listener únicamente llamadas con callback real (no registros de sala como `subscribe(ids)`) y exigir `focus_guarded_listeners` solo en vistas con contexto de foco/queries, excluyendo timers o listeners globales de arranque.
3. **Integración completa en `engines/`:**
   - Cuando `has_backend_orm` o `has_realtime_ws` estén activos, `engines/` debe generar en directorio temporal el IR/modelo requerido por `db_analyzer`, `TLA+` y `Alloy` antes de ejecutarlos, evitando estados `SKIPPED_NO_MODEL` cuando la capacidad sí existe.
4. **Cero Falsos `PASS`:**
   - Si falta un runtime/dependencia (ej. parser AST), el estado debe ser `FLOOR_MISSING`, nunca `PASS`.
   - Si un archivo no es analizable por error de sintaxis, reportar `ERROR`, nunca omitirlo silenciosamente.
   - El orquestador devuelve JSON determinista con `schema_version`, `project_root`, `capabilities`, `summary` (`PASS` / `FAIL` / `FLOOR_MISSING`) y `findings[]`.
5. **Protocolo de Auditoría y Actualización Incremental (si ya existe `tools/systems_verifier/`):**
   - Antes de crear desde cero, inspeccionar la implementación existente en `tools/systems_verifier/`, verificar si cumple con todas las directrices de este plano e `ir_schema.json`, probarla empíricamente sobre el proyecto objetivo y actualizar únicamente las brechas detectadas sin reescribir lo que ya cumple.
6. **Convivencia temporal segura:**
   - No eliminar `tools/formal/` hasta que `systems_verifier` haya sido verificado empíricamente contra proyectos reales.

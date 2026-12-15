# Skill: Protocolo Universal de Análisis Formal (Alloy y TLA+)

## 1. Triggers de Carga
- **Archivos**: `*.als, *.tla, *.cfg, scenarios.json, flow_model.json, viewsets.py, signals.py, mixinWS.py, websocket.ts, *Inicial.tsx, *Inicial.web.tsx`
- **Intención**: `concurrencia, websocket, ws, broadcast, ráfaga, race, lock, 409, topologia, permiso, alloy, tla, flujo, servicios`

## 2. Protocolo Universal por Proyecto (Discover -> Adapt -> Verify -> Close)
1. **DESCUBRIR (Solo Lectura, Cero *Overfitting*)**:
   - Identifica mediante AST y búsqueda estructural los 4 mecanismos del proyecto actual:
     - (a) Emisores de eventos/mensajes y su alcance (`global` vs `scoped`).
     - (b) Runtimes de cliente y retención de vistas ocultas (`keeps_tabs_mounted`).
     - (c) Suscriptores en UI y sus guardas de foco/estado (`has_focus_guard`).
     - (d) Mutaciones en UI, respaldos offline (`has_offline_fallback`) y control optimista.
   - Prohibido basar el descubrimiento en nombres concretos de funciones o listas cerradas de clases.
2. **ADAPTAR**:
   - Si no existe `<proyecto>/scripts/extract_flow.py`, créalo cubriendo el 100% del proyecto para emitir `<proyecto>/specs/flow_model.json` conforme a `~/llmGestor/tools/formal/ir_schema.json`.
3. **VERIFICAR ANTES DE CODIFICAR**:
   - Ejecuta `python3 ~/llmGestor/tools/formal/selector.py "<intencion>"`.
   - Ejecuta `python3 ~/llmGestor/tools/formal/scenarios.py <proyecto> --run --diagram`.
   - **Alloy (`.als`)**: valida invariantes estructurales/topológicas (`NoDuplicateBroadcast`, `NoUnprotectedMountedScreen`).
   - **TLA+ (`.tla`)**: valida invariantes temporales/concurrencia (`AtMostOneGetPerMutation`, `OfflineNeverDropped`).
   - Si falta Java o `.jar`, detente y reporta el límite exacto (**Prove the floor**).
4. **CERRAR CON EVIDENCIA**:
   - Prohibido editar, omitir o eliminar tests.
   - Valida con `python3 ~/llmGestor/core/universal_gatekeeper.py <archivo> --fix` y mide antes/después con `~/llmGestor/bench/bench.py`.

## 3. Anti-Patrones Prohibidos
- ❌ **PROHIBIDO** inventar resultados de Alloy o TLA+ si Java o los `.jar` no están presentes (`prove the floor`).
- ❌ **PROHIBIDO** modificar o debilitar invariantes para ocultar un contraejemplo.
- ❌ **PROHIBIDO** el *overfitting* en extractores o specs (prohibido buscar nombres concretos de funciones/clases para detectar un fallo conocido; usar descubrimiento dinámico universal).

# Skill: Verificación Formal Previa (Alloy y TLA+)

## 1. Triggers de Carga
- **Archivos**: `*.als, *.tla, *.cfg, scenarios.json, viewsets.py, signals.py, mixinWS.py, websocket.ts, *Inicial.tsx, *Inicial.web.tsx`
- **Intención**: `concurrencia, websocket, ws, broadcast, ráfaga, race, lock, 409, topologia, permiso, alloy, tla`

## 2. El Patrón Dorado (Golden Path)
1. **Seleccionar herramienta antes de diseñar o editar**:
   - Ejecutar `python3 ~/llmGestor/tools/formal/selector.py "<intencion>"`.
   - **Alloy (`.als`)**: relaciones, permisos, topología Emisor–Cliente–Vista, prevención de duplicados `N+1`.
   - **TLA+ (`.tla`)**: concurrencia en el tiempo, ráfagas WS, `isFocused`, refresh de tokens, locks `409` y fallback offline.
2. **Prove the floor**:
   - Si `selector.py` o `scenarios.py --run` reportan `FLOOR_MISSING` (por falta de `java >= 17` o `.jar`), reportar el límite exacto sin simular resultados.
3. **Playbook (`ply`)**:
   - Validar escenarios en `<proyecto>/specs/scenarios.json` con:
     `python3 ~/llmGestor/tools/formal/scenarios.py <proyecto> --run --diagram`
   - Pasar a código `.py` / `.tsx` únicamente cuando las invariantes den `PASS`.

## 3. Anti-Patrones Prohibidos
- ❌ **PROHIBIDO** inventar resultados de Alloy o TLA+ si Java o los `.jar` no están presentes (`prove the floor`).
- ❌ **PROHIBIDO** modificar o debilitar invariantes para ocultar un contraejemplo.
- ❌ **PROHIBIDO** el *overfitting* en extractores o specs (prohibido buscar nombres concretos de funciones/clases para detectar un fallo conocido; usar descubrimiento dinámico universal).

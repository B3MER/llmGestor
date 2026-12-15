# Diagrama de Escenarios Formales: alcoholimetro

```mermaid
flowchart LR
    Backend["Backend (ViewSets / Signals / WS)"]
    escenario_mismo_punto["2 tecnicos + 1 supervisor movil (Punto 1) + supervisor Web (alloy+tla_plus)"]
    Backend --> escenario_mismo_punto
    escenario_mismo_punto_NoDuplicateBroadcast["Invariante: NoDuplicateBroadcast"]
    escenario_mismo_punto --> escenario_mismo_punto_NoDuplicateBroadcast
    escenario_mismo_punto_NoUnprotectedMountedScreen["Invariante: NoUnprotectedMountedScreen"]
    escenario_mismo_punto --> escenario_mismo_punto_NoUnprotectedMountedScreen
    escenario_mismo_punto_AtMostOneGetPerMutation["Invariante: AtMostOneGetPerMutation"]
    escenario_mismo_punto --> escenario_mismo_punto_AtMostOneGetPerMutation
    escenario_otro_punto["Tecnicos en Punto 1 + supervisor movil en Punto 2 + supervisor Web (alloy)"]
    Backend --> escenario_otro_punto
    escenario_otro_punto_NoDuplicateBroadcast["Invariante: NoDuplicateBroadcast"]
    escenario_otro_punto --> escenario_otro_punto_NoDuplicateBroadcast
    escenario_ws_caido["Tecnico sin WS crea/edita ticket en campo (tla_plus)"]
    Backend --> escenario_ws_caido
    escenario_ws_caido_OfflineNeverDropped["Invariante: OfflineNeverDropped"]
    escenario_ws_caido --> escenario_ws_caido_OfflineNeverDropped
```

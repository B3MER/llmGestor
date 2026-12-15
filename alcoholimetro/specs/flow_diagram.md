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
    escenario_token_expirado_rafaga["Expiracion de JWT bajo rafaga concurrente (tla_plus)"]
    Backend --> escenario_token_expirado_rafaga
    escenario_token_expirado_rafaga_AtMostOneGetPerMutation["Invariante: AtMostOneGetPerMutation"]
    escenario_token_expirado_rafaga --> escenario_token_expirado_rafaga_AtMostOneGetPerMutation
    escenario_edicion_concurrente_409["Edicion y borrado concurrente entre 2 tecnicos y supervisor (tla_plus)"]
    Backend --> escenario_edicion_concurrente_409
    escenario_edicion_concurrente_409_OfflineNeverDropped["Invariante: OfflineNeverDropped"]
    escenario_edicion_concurrente_409 --> escenario_edicion_concurrente_409_OfflineNeverDropped
    escenario_reconexion_ws["Reconexion WS y cambio de punto sin suscripciones residuales (alloy+tla_plus)"]
    Backend --> escenario_reconexion_ws
    escenario_reconexion_ws_NoUnprotectedMountedScreen["Invariante: NoUnprotectedMountedScreen"]
    escenario_reconexion_ws --> escenario_reconexion_ws_NoUnprotectedMountedScreen
    escenario_reconexion_ws_AtMostOneGetPerMutation["Invariante: AtMostOneGetPerMutation"]
    escenario_reconexion_ws --> escenario_reconexion_ws_AtMostOneGetPerMutation
    escenario_cierre_jornada["Cierre masivo de jornada con 18 puntos (alloy+tla_plus)"]
    Backend --> escenario_cierre_jornada
    escenario_cierre_jornada_NoDuplicateBroadcast["Invariante: NoDuplicateBroadcast"]
    escenario_cierre_jornada --> escenario_cierre_jornada_NoDuplicateBroadcast
    escenario_cierre_jornada_AtMostOneGetPerMutation["Invariante: AtMostOneGetPerMutation"]
    escenario_cierre_jornada --> escenario_cierre_jornada_AtMostOneGetPerMutation
    escenario_aislamiento_permisos["Aislamiento de permisos Tecnico vs Admin (alloy)"]
    Backend --> escenario_aislamiento_permisos
    escenario_aislamiento_permisos_NoDuplicateBroadcast["Invariante: NoDuplicateBroadcast"]
    escenario_aislamiento_permisos --> escenario_aislamiento_permisos_NoDuplicateBroadcast
    escenario_soft_delete_integridad["Integridad referencial de soft-delete (alloy)"]
    Backend --> escenario_soft_delete_integridad
    escenario_soft_delete_integridad_NoDuplicateBroadcast["Invariante: NoDuplicateBroadcast"]
    escenario_soft_delete_integridad --> escenario_soft_delete_integridad_NoDuplicateBroadcast
```

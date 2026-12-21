# Registro de Modificaciones: signals.py

### [2026-11-29 00:43] — Senal de sincronizacion de corte de avanzada para AlcUbicacionComision
- **Zonas afectadas**: signal_actualizar_avanzada_comision
- **Cambio realizado**: Registro de receptor post_save y post_delete para AlcUbicacionComision despachando _sincronizar_avanzada_en_commit
- **Motivo**: Garantizar consistencia de incidencias al crear, modificar o desactivar comisiones mediante signals
- **Estado**: 0 errores, gatekeeper verificado

### [2026-11-29 10:26] — Senal reactiva de sincronizacion para AlcUbicacionComision
- **Zonas afectadas**: signal_actualizar_avanzada_comision
- **Cambio realizado**: Receptor post_save y post_delete para AlcUbicacionComision despachando _sincronizar_avanzada_en_commit
- **Motivo**: Asegurar consistencia de incidencias ante creacion, cambio de punto o desactivacion
- **Estado**: 0 errores, gatekeeper verificado

### [2026-12-08 11:41] — Simplificación KISS en signals
- **Zonas afectadas**: _resolver_comision_id, signal_actualizar_avanzada, sincronizar_corte_comision
- **Cambio realizado**: Unificados los 3 receivers repetidos en signal_actualizar_avanzada y eliminada consulta extra a User
- **Motivo**: Reducir duplicación y queries innecesarias
- **Estado**: Completado

### [2026-12-04 12:23] — Actualizar emitir_ws sin :
- **Zonas afectadas**: signals WS
- **Cambio realizado**: Pasar resource y event como argumentos separados
- **Motivo**: Alinear signals con emitir_ws
- **Estado**: ok

### [2026-12-15 14:25] — Eliminar doble emision WS en signal_actualizar_avanzada
- **Zonas afectadas**: _sincronizar_avanzada_en_commit
- **Cambio realizado**: Eliminada emision redundante de jornada-incidencia-transporte junto a jornada-incidencia
- **Motivo**: Reducir max_fanout de 2 a 1 en AvanzadaInicial.web.tsx
- **Estado**: PASS

### [2026-12-16 07:43] — Ordenamiento de imports I001
- **Zonas afectadas**: imports
- **Cambio realizado**: Imports ordenados con ruff desde raiz del proyecto
- **Motivo**: Consistencia con ruff check
- **Estado**: PASS

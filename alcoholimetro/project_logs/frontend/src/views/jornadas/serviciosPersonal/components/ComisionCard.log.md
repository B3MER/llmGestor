# Registro de Modificaciones: ComisionCard.vue

### [2026-12-27 14:15] — Tarjeta presentacional pura de Comision sobre campos SSOT
- **Zonas afectadas**: ComisionCard
- **Cambio realizado**: Consumo directo de descripcion, servicio_tipo_id, ubicacion_completa y personal_count desde SerializerL sin comentarios ni helpers fallback
- **Motivo**: Erradicar Client-Side Domain Leakage (estaIncompleto) y obtenerDescripcionO
- **Estado**: 0 errores, prettier y vite build PASS.

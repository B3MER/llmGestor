# Registro de Modificaciones: jornada_comision.py

### [2026-12-27 12:55] — Campos SSOT canonicos en Jornada, Comision y JornadaPersonal
- **Zonas afectadas**: AlcJornadaSerializer, AlcUbicacionComisionSerializerR, AlcUbicacionComisionSerializerL, AlcJornadaPersonalSerializerL
- **Cambio realizado**: Exposicion de descripcion, servicio_tipo_id, ubicacion_completa, personal_count e IDs relacionales explicitos
- **Motivo**: Eliminar fallbacks obtenerIdO, obtenerDescripcionO, resolverTurnoId y calculo de completitud en cliente
- **Estado**: 0 errores, gatekeeper PASS.

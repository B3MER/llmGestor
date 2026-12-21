# Registro de Modificaciones: services.py

### [2026-12-21 13:20] — Extraccion de logica de dominio desde viewsets/serializers/signals
- **Zonas afectadas**: recalcular_totales_incidencia, cambiar_punto_comision, rotar_jornada, crear_cuenta_acceso, calcular_resumen_jornada
- **Cambio realizado**: Cortar ciclo signals-serializers-viewsets y eliminar God ViewSet
- **Motivo**: Eliminar codigo espagueti
- **Estado**: ok

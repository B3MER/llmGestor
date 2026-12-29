# Contrato Anatómico de Responsabilidad: `ComisionCard.vue`

## 1. Identidad y Clasificación
- **Ruta Canónica**: `frontend/src/views/jornadas/serviciosPersonal/components/ComisionCard.vue`
- **Clasificación**: `Pure Presentational Card Component`
- **Proyecto**: `alcoholimetro` (`CSA`)

## 2. Qué TIENE PERMITIDO HACER
- Proyectar declarativamente los campos SSOT de `ComisionListItem` (`descripcion`, `servicio_tipo_id`, `ubicacion_completa`, `personal_count`) y emitir intenciones de usuario.

## 3. Qué TIENE ESTRICTAMENTE PROHIBIDO HACER
- ❌ PROHIBIDO: Recalcular completitud de ubicación en cliente, parsear strings de turno o acceder a stores/servicios.

## 4. Conformidad Declarativa
- Debe cumplir con `layout.blueprint.md`, `jornadas.blueprint.md`.

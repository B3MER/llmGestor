# Contrato Anatómico de Responsabilidad: `ComisionDetailPanel.vue`

## 1. Identidad y Clasificación
- **Ruta Canónica**: `frontend/src/views/jornadas/serviciosPersonal/components/ComisionDetailPanel.vue`
- **Clasificación**: `Extracted Entity Detail Panel`
- **Proyecto**: `alcoholimetro` (`CSA`)

## 2. Qué TIENE PERMITIDO HACER
- Mostrar la ficha `KeyValueList` de ubicación de `Comision` y la lista bajo demanda de `JornadaPersonalCard`.

## 3. Qué TIENE ESTRICTAMENTE PROHIBIDO HACER
- ❌ PROHIBIDO: Consultar `jornada-personal` fuera del modo detalle o repetir metadatos prohibidos (`ID/Versión`, `Turno` duplicado).

## 4. Conformidad Declarativa
- Debe cumplir con `list.blueprint.md`, `jornadas.blueprint.md`.

# Contrato Anatómico de Responsabilidad: `ComisionModalShell.vue`

## 1. Identidad y Clasificación
- **Ruta Canónica**: `frontend/src/views/jornadas/serviciosPersonal/components/ComisionModalShell.vue`
- **Clasificación**: `Modal Navigation Shell Component`
- **Proyecto**: `alcoholimetro` (`CSA`)

## 2. Qué TIENE PERMITIDO HACER
- Renderizar el único `OverlayModal` del módulo enrutando estados de `ComisionModalMachine` y protegiendo cambios sin guardar (`isDirty`).

## 3. Qué TIENE ESTRICTAMENTE PROHIBIDO HACER
- ❌ PROHIBIDO: Apilar modales, incrustar el marcado del panel de detalle o actuar como pasamanos de props hacia formularios.

## 4. Conformidad Declarativa
- Debe cumplir con `layout.blueprint.md`, `jornadas.blueprint.md`.

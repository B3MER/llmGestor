# Registro de Modificaciones: usePersonalMutations.js

### [2026-12-29 15:25] — Mutaciones CRUD, concurrencia optimista y reactivacion de Personal
- **Zonas afectadas**: usePersonalMutations, savePersonalMutation, deactivatePersonalMutation, activatePersonalMutation
- **Cambio realizado**: Implementacion de dirty PATCH con version, manejo 409 CONFLICT y endpoint canonico activar
- **Motivo**: Garantizar integridad concurrente y consistencia de cache con PersonalViewSet
- **Estado**: 0 errores, organizador_de_codigo y vite build PASS.

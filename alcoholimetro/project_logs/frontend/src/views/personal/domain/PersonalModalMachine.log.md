# Registro de Modificaciones: PersonalModalMachine.js

### [2026-12-29 15:25] — Maquina de estados de modal unico de Personal
- **Zonas afectadas**: PERSONAL_MODAL_MODES, PersonalModalMachine
- **Cambio realizado**: Control determinista de transiciones DETAIL/CREATE/EDIT con retorno y proteccion de cambios sin guardar
- **Motivo**: Eliminar el antipatron de doble modal independiente del codigo legado
- **Estado**: 0 errores, organizador_de_codigo y vite build PASS.

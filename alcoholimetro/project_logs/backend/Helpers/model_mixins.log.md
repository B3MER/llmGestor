# Registro de Modificaciones: model_mixins.py

### [2026-12-25 10:48] — Cambiar Plantilla.usuario a SET_NULL
- **Zonas afectadas**: Plantilla.usuario
- **Cambio realizado**: on_delete cambiado de CASCADE a SET_NULL con migraciones oficiales Catalogos/0006, Media/0007, Registros/0026
- **Motivo**: Evitar borrado en cascada historico al eliminar usuarios
- **Estado**: manage.py check 0 issues.

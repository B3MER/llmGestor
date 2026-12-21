# Registro de Modificaciones: permissions.py

### [2026-12-21 13:20] — Centralizacion de reglas de acceso y validacion de comision
- **Zonas afectadas**: filtrar_comisiones_usuario, validar_acceso_comision, validar_comision_abierta, validar_sin_huerfanos
- **Cambio realizado**: Mover reglas de dominio fuera de Helpers/validators.py
- **Motivo**: Desacoplar Helpers de Registros
- **Estado**: ok

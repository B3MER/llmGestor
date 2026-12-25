# Registro de Modificaciones: views.py

### [2026-12-25 11:33] — Traducir error no_active_account al español
- **Zonas afectadas**: LoginView
- **Cambio realizado**: Reemplazado TokenObtainPairSerializer por CustomTokenObtainPairSerializer con mensaje en español
- **Motivo**: Mostrar credenciales invalidas en español manteniendo HTTP 401 y logica JWT
- **Estado**: py_compile OK.

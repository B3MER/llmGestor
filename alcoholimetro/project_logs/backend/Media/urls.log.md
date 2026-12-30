# Registro de Modificaciones: urls.py

### [2026-12-30 08:19] — Ruta archivo/auth/ para forward_auth de Caddy
- **Zonas afectadas**: urlpatterns
- **Cambio realizado**: Registro de path archivo/auth/ antes de archivo/<int:pk>/
- **Motivo**: Exponer endpoint de autorizacion para Caddy forward_auth
- **Estado**: 0 errores, universal_gatekeeper.py PASS.

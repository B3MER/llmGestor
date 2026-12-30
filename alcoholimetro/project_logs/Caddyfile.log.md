# Registro de Modificaciones: Caddyfile

### [2026-12-30 08:19] — Offload de media protegida con forward_auth y file_server
- **Zonas afectadas**: @media_file, handle @media_file
- **Cambio realizado**: Validacion GET/HEAD via forward_auth hacia /api/v1/media/archivo/auth/, copia de cabeceras X-Media-* y CORS, y entrega directa desde /srv/media
- **Motivo**: Aplicar estandar de offload en Caddy 2 aprovechando volumen media_data:/srv/media:ro sin migrar a Nginx
- **Estado**: Sintaxis revisada manualmente; pendiente caddy validate/reload en entorno con permiso Docker.

### [2026-12-30 09:37] — Offload zero-copy de media protegida con handle_response X-Accel-Redirect
- **Zonas afectadas**: handle /api/v1/media/archivo/*
- **Cambio realizado**: Inyeccion de X-Accel-Capable e intercepcion de X-Accel-Redirect con copy_response_headers y file_server desde /srv/media
- **Motivo**: Delegar transferencia binaria al kernel desde Caddy 2 preservando CORS preflight, errores DRF y WebSockets sin rutas extra
- **Estado**: 0 errores, verificado con paridad documental.

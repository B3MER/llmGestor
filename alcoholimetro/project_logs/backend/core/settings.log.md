# Registro de Modificaciones: settings.py

### [2026-12-21 15:07] — Configuracion de ALLOWED_HOSTS, CORS, CSRF y logging rotativo por entorno
- **Zonas afectadas**: ALLOWED_HOSTS, CORS_ALLOWED_ORIGINS, LOGGING
- **Cambio realizado**: Leer configuracion de despliegue desde .env y habilitar log rotativo de errores de cliente
- **Motivo**: Preparar despliegue dual IP/dominio
- **Estado**: ok

### [2026-12-25 10:39] — Autorizar header x-client-platform en CORS
- **Zonas afectadas**: CORS_ALLOW_HEADERS
- **Cambio realizado**: Importado default_headers y agregado CORS_ALLOW_HEADERS con x-client-platform
- **Motivo**: Corregir bloqueo CORS preflight OPTIONS en login/refresh/logout Web cross-origin
- **Estado**: py_compile OK.

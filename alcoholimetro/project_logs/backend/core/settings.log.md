# Registro de Modificaciones: settings.py

### [2026-12-21 15:07] — Configuracion de ALLOWED_HOSTS, CORS, CSRF y logging rotativo por entorno
- **Zonas afectadas**: ALLOWED_HOSTS, CORS_ALLOWED_ORIGINS, LOGGING
- **Cambio realizado**: Leer configuracion de despliegue desde .env y habilitar log rotativo de errores de cliente
- **Motivo**: Preparar despliegue dual IP/dominio
- **Estado**: ok

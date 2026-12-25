# Registro de Modificaciones: media.ts

### [2026-12-25 10:39] — Resolver rutas relativas de media contra origin
- **Zonas afectadas**: resolverUrlMedia
- **Cambio realizado**: Cambiado API_BASE_URL por new URL(API_BASE_URL).origin
- **Motivo**: Evitar duplicar /api/v1 cuando MediaArchivo.to_payload devuelve ruta relativa
- **Estado**: tsc --noEmit 0 errores.

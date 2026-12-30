# Registro de Modificaciones: useProtectedMediaSrc.js

### [2026-12-30 07:44] — Negociacion Accept compatible con respuestas binarias y JSON
- **Zonas afectadas**: fetchAuthenticatedMediaBlob
- **Cambio realizado**: Actualizacion de cabecera Accept a image/*, application/json;q=0.9, */*;q=0.8
- **Motivo**: Priorizar binarios de imagen aceptando errores JSON 401/403/404 del backend
- **Estado**: 0 errores, organizador_de_codigo y vite build PASS.

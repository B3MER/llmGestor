# Registro de Modificaciones: media.py

### [2026-12-22 15:28] — Sufijo UUID unico y limpieza en disco si falla transaccion
- **Zonas afectadas**: _guardar_archivo, perform_create, perform_update
- **Cambio realizado**: Evitar sobreescritura de imagenes con mismo nombre y archivos huerfanos
- **Motivo**: Corregir P0 de media
- **Estado**: ok

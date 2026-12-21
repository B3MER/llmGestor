# Registro de Modificaciones: models.py

### [2026-12-10 13:15] — Campo app_mantenimiento_url en SystemSettings
- **Zonas afectadas**: SystemSettings
- **Cambio realizado**: Agrega app_mantenimiento_url CharField con default /media/app/alcoholimetro.apk y migracion 0023
- **Motivo**: Permitir ruta relativa de descarga del APK desde el mismo servidor
- **Estado**: Completado

### [2026-12-04 12:23] — Actualizar emitir_ws sin :
- **Zonas afectadas**: SystemSettings.save
- **Cambio realizado**: Pasar resource y event como argumentos separados
- **Motivo**: Alinear models con emitir_ws
- **Estado**: ok

### [2026-12-16 09:15] — Eliminar broadcast amplification y envolver on_commit en SystemSettings
- **Zonas afectadas**: SystemSettings.save
- **Cambio realizado**: Eliminada emision duplicada a comision_<id> y envuelto emitir_ws_global en transaction.on_commit
- **Motivo**: Evitar N+1 broadcast y dirty read pre-commit
- **Estado**: PASS

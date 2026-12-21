# Registro de Modificaciones: appUpdate.ts

### [2026-12-17 13:16] — Extraer verificarActualizacionApp a helpers sin ejecucion en web
- **Zonas afectadas**: verificarActualizacionApp
- **Cambio realizado**: Creado helper appUpdate.ts con guard Platform.OS === web
- **Motivo**: Evitar alerta de actualizacion APK en web y desacoplar router
- **Estado**: PASS

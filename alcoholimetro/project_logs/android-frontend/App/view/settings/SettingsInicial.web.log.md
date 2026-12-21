# Registro de Modificaciones: SettingsInicial.web.tsx

### [2026-12-17 13:09] — Implementar seccion profesional de Settings del sistema
- **Zonas afectadas**: SettingsInicialWeb completo
- **Cambio realizado**: Agregada vista estandarizada por secciones para SystemSettings con dirty-state PATCH, bloqueo optimista update_at, listener WS y fallback offline
- **Motivo**: Permitir administracion de umbrales, turnos y mantenimiento desde Web
- **Estado**: PASS

### [2026-12-17 13:16] — Separar SettingsInicialWeb como contenedor de consulta y WS
- **Zonas afectadas**: SettingsInicialWeb
- **Cambio realizado**: Delegado formulario a SettingsForm manteniendo useQuery y listener WS system-settings
- **Motivo**: Homologar modulo settings al patron Inicial + Form
- **Estado**: PASS

### [2026-12-17 13:36] — Expandir ancho completo, badges md y conexion WS en Settings
- **Zonas afectadas**: SettingsInicialWeb
- **Cambio realizado**: Quitado max-w-4xl, badges a size=md y agregado registrosService.connect('comision', 0)
- **Motivo**: Igualar ancho con vistas web y asegurar recepcion WS de mantenimiento
- **Estado**: PASS

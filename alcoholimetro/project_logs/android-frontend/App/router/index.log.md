# Registro de Modificaciones: index.tsx

### [2026-12-10 10:00] — Congelado de pestañas inactivas
- **Zonas afectadas**: MiMenuInferior screenOptions
- **Cambio realizado**: Agrega freezeOnBlur: true en Tab.Navigator
- **Motivo**: Evitar re-renders en segundo plano de pestañas inactivas durante transiciones
- **Estado**: Completado

### [2026-12-10 13:15] — Verificacion remota de actualizacion APK
- **Zonas afectadas**: Router
- **Cambio realizado**: Compara app_version contra app.json y si cambia resuelve app_mantenimiento_url con resolverUrlMedia para ofrecer descarga con Linking.openURL
- **Motivo**: Permitir actualizaciones remotas desde servidor propio sin Play Store ni EAS
- **Estado**: Completado

### [2026-12-11 09:01] — Unificacion DRY del Router con tabConfig
- **Zonas afectadas**: Router y MiMenuInferior
- **Cambio realizado**: Elimina index.web.tsx y AppHeader.tsx, inyecta Header y delega rutas/posicion/centro a tabConfig por plataforma
- **Motivo**: Cumplir DRY y KISS en navegacion movil/web
- **Estado**: Completado

<<<<<<< Updated upstream
### [2026-12-17 13:16] — Usar verificarActualizacionApp desde helpers y Login desde system
- **Zonas afectadas**: imports y SystemSettings listener
- **Cambio realizado**: Eliminada logica inline de actualizacion y actualizado import a App/view/system/Login
- **Motivo**: Limpiar router y reorganizar vistas de sistema
- **Estado**: PASS

### [2026-12-21 11:12] — UX P0: spinner con token primary
- **Zonas afectadas**: SystemSettingsGuard
- **Cambio realizado**: Reemplazado #3b82f6 por rawColors.light.primary.
- **Motivo**: Eliminar colores hardcoded fuera de tokens
- **Estado**: PASS
=======
### [2026-12-18 22:54] — Integracion de ServerConfigSheet en movil
- **Zonas afectadas**: MiMenuInferior
- **Cambio realizado**: Conectado onUserLongPress y montaje condicional de ServerConfigSheet solo movil y admin
- **Motivo**: Habilitar cambio de servidor desde Header
- **Estado**: 0 errores, verificado.
>>>>>>> Stashed changes

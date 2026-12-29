# Registro de Modificaciones: useServerConfig.ts

### [2026-12-18 22:54] — Store persistente para URL de servidor de pruebas
- **Zonas afectadas**: useServerConfigStore, normalizarApiUrl
- **Cambio realizado**: Creado store con persist AsyncStorage para override de EXPO_PUBLIC_API_URL
- **Motivo**: Permitir cambiar IP de pruebas sin recompilar APK
- **Estado**: 0 errores, verificado.

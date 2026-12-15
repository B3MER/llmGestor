# Registro de Modificaciones: api.ts

### [2026-12-04 13:22] — Limpiar skipSuccessToast y unificar isAuthRoute
- **Zonas afectadas**: AxiosRequestConfig, isAuthRoute
- **Cambio realizado**: Eliminar flag no usada y reutilizar isAuthRoute en interceptor
- **Motivo**: Reducir duplicacion
- **Estado**: ok

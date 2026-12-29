# Registro de Modificaciones: api.ts

### [2026-12-04 13:22] — Limpiar skipSuccessToast y unificar isAuthRoute
- **Zonas afectadas**: AxiosRequestConfig, isAuthRoute
- **Cambio realizado**: Eliminar flag no usada y reutilizar isAuthRoute en interceptor
- **Motivo**: Reducir duplicacion
- **Estado**: ok

<<<<<<< Updated upstream
### [2026-12-17 12:50] — Disparar errorHandler cuando token/refresh falla por 500 o red
- **Zonas afectadas**: interceptor response catch refreshErr
- **Cambio realizado**: Llamar errorHandler(refreshErr) cuando refreshErr no es CanceledError y !cfg.skipErrorToast
- **Motivo**: Evitar que fallos 500 de BD o red en token/refresh queden silenciosos sin AlertaPill en Web/Movil
- **Estado**: PASS
=======
### [2026-12-18 22:54] — BaseURL dinamica desde useServerConfigStore
- **Zonas afectadas**: getActiveBaseURL, interceptor, renewAccessToken
- **Cambio realizado**: Leida URL activa desde useServerConfigStore en cada request y refresh
- **Motivo**: Soportar cambio de servidor en runtime
- **Estado**: 0 errores, verificado.
>>>>>>> Stashed changes

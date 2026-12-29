# Registro de Modificaciones: useFormServerErrors.js

### [2026-12-27 13:56] — Puente determinista ServiceError a VeeValidate
- **Zonas afectadas**: useFormServerErrors
- **Cambio realizado**: Mapeo reactivo de ServiceError.fieldErrors hacia setErrors y proyeccion de bannerError sin estados duplicados
- **Motivo**: Centralizar manejo de errores 400/422 en formularios eliminando watchers duplicados
- **Estado**: 0 errores, prettier y vite build PASS.

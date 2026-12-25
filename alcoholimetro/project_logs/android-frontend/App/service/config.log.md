# Registro de Modificaciones: config.ts

### [2026-12-25 11:33] — Extraer modulo hoja sin ciclos
- **Zonas afectadas**: API_BASE_URL, WS_BASE_URL, AUTH_CHANNEL_NAME, ApiError
- **Cambio realizado**: Movidas constantes y clase ApiError fuera de api.ts para eliminar 5 Require cycle en Metro
- **Motivo**: Eliminar dependencias circulares detectadas en consola Web/Hermes
- **Estado**: tsc --noEmit 0 errores, 0 ciclos.

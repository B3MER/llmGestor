# Registro de Modificaciones: comisionSchemas.js

### [2026-12-27 14:08] — Contratos Zod y constructores deterministas de valores iniciales
- **Zonas afectadas**: comisionSchema, jornadaPersonalSchema, buildComisionInitialValues, buildJornadaPersonalInitialValues
- **Cambio realizado**: Esquemas Zod homologados a DDD con normalizacion determinista de coordenadas e hidratacion directa desde SerializerR
- **Motivo**: Eliminar fallbacks obtenerIdO, obtenerDescripcionO y resolverTurnoId en formularios
- **Estado**: 0 errores, prettier y vite build PASS.

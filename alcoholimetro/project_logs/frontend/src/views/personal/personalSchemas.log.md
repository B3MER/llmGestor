# Registro de Modificaciones: personalSchemas.js

### [2026-12-29 15:25] — Esquema Zod, permisos y mappers de contrato Personal
- **Zonas afectadas**: ESTADOS_PERSONAL, PERSONAL_PERMISSIONS, personalSchema, buildPersonalInitialValues, toPersonalWritePayload
- **Cambio realizado**: Creacion de validaciones y transformadores deterministas entre PersonalSerializerR y PersonalSerializerCU
- **Motivo**: Garantizar paridad de contratos backend, limites max_length=100 y Zero Fallbacks
- **Estado**: 0 errores, organizador_de_codigo y vite build PASS.

# Registro de Modificaciones: types.ts

### [2026-12-17 13:51] — Contratos TypeScript para modulo Unidades
- **Zonas afectadas**: UnidadList, UnidadDetail, UnidadesPage
- **Cambio realizado**: Definidas interfaces alineadas a VehiculoSerializerL/R
- **Motivo**: Tipado estricto del modulo Unidades
- **Estado**: PASS

### [2026-12-17 15:05] — Esquema Zod y contrato de formulario
- **Zonas afectadas**: unidadSchema, requiredSelectId, UnidadFormValues
- **Cambio realizado**: Agregado unidadSchema con validacion de campos requeridos y selects nullable
- **Motivo**: Validar formulario de unidades con zodResolver
- **Estado**: PASS

### [2026-12-18 07:00] — Dejar unicamente tipos e interfaces en types.ts de Unidades
- **Zonas afectadas**: types.ts
- **Cambio realizado**: Retirado unidadSchema y zod hacia schema.ts
- **Motivo**: Mantener types.ts puro sin logica de validacion
- **Estado**: PASS

### [2026-12-18 10:23] — Agregar media opcional a UnidadList
- **Zonas afectadas**: UnidadList
- **Cambio realizado**: Agregada propiedad media?: UnidadMedia[]
- **Motivo**: Tipado estricto de fotografia en tarjetas de listado
- **Estado**: PASS

### [2026-12-25 07:24] — Pase quirurgico POO KISS DRY sin fallbacks
- **Zonas afectadas**: Servicios, queries, mutaciones y tipado estricto
- **Cambio realizado**: Migrado a ApiResource/ApiGateway/RealtimeClient con AbortSignal, eliminado useRefreshControl/obtenerIdO/obtenerDescripcionO/casts as/any y fallbacks ciegos
- **Motivo**: Homologacion final pre-produccion POO + KISS + Zero Fallbacks
- **Estado**: 0 errores tsc --noEmit, verificado.

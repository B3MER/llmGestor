# Registro de Modificaciones: validators.ts

### [2026-12-21 12:10] — Creacion de validadores Zod compartidos homologados con backend
- **Zonas afectadas**: App/helpers/validators.ts
- **Cambio realizado**: Centralizar regex y validadores para eliminar envios de valores invalidos
- **Motivo**: Evitar divergencia de validaciones entre frontend y backend
- **Estado**: ok

### [2026-12-21 12:23] — Consolidacion de builders Zod en validators.ts
- **Zonas afectadas**: App/helpers/validators.ts
- **Cambio realizado**: Centralizar builders completos (placa, telefono, CURP, RFC, rangos, texto) para evitar .refine repetidos
- **Motivo**: Eliminar verbosidad en schemas
- **Estado**: ok

### [2026-12-21 12:27] — Refactorizacion KISS y DRY en validators.ts
- **Zonas afectadas**: textoOpcionalPorRegex, textoRequeridoPorRegex
- **Cambio realizado**: Unificar validaciones por regex en dos helpers base y reducir superficie exportada en index.ts
- **Motivo**: Aplicar KISS y DRY
- **Estado**: ok

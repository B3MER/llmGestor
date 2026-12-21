# Registro de Modificaciones: types.ts

### [2026-12-17 15:58] — Crear esquema Zod para configuracion del sistema
- **Zonas afectadas**: settingsSchema, SettingsFormValues
- **Cambio realizado**: Agregada validacion de umbrales, horarios HH:MM:SS y campos de app movil
- **Motivo**: Validar configuracion del sistema con zodResolver
- **Estado**: PASS

### [2026-12-18 07:00] — Dejar unicamente tipos e interfaces en types.ts de Settings
- **Zonas afectadas**: SettingsFormValues
- **Cambio realizado**: Convertido SettingsFormValues en interface pura sin dependencias de zod
- **Motivo**: Mantener types.ts puro sin logica de validacion
- **Estado**: PASS

# Registro de Modificaciones: Title.tsx

### [2026-12-11 11:43] — Componente Title en layout
- **Zonas afectadas**: Title
- **Cambio realizado**: Crea componente Title memoizado con props title, subtitle y className
- **Motivo**: Estandarizar encabezados de vistas PC
- **Estado**: Completado

### [2026-12-11 11:50] — Componente Title
- **Zonas afectadas**: Title.tsx, components/index.ts
- **Cambio realizado**: Creado componente Title con title, subtitle y className
- **Motivo**: Encabezado estándar para vistas PC
- **Estado**: OK

### [2026-12-18 13:40] — Guard web-only en Title
- **Zonas afectadas**: Title
- **Cambio realizado**: Retorna null cuando Platform.OS !== 'web'.
- **Motivo**: Evitar condicionales repetidos en vistas unificadas
- **Estado**: PASS

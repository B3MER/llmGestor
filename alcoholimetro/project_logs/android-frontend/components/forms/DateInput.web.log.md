# Registro de Modificaciones: DateInput.web.tsx

### [2026-12-11 11:59] — DateInput web h-[38px]
- **Zonas afectadas**: DateInput.web.tsx
- **Cambio realizado**: Creada variante web con input nativo HTML dentro de caja h-[38px]
- **Motivo**: Homologar inputs de fecha/hora en Sheet PC
- **Estado**: OK

### [2026-12-11 12:12] — Fix especificidad mb-5 vs containerClass
- **Zonas afectadas**: Contenedor raíz
- **Cambio realizado**: Default containerClass='mb-5' sin mb-5 fijo
- **Motivo**: Permitir que mb-0 alinee controles en fila web
- **Estado**: OK

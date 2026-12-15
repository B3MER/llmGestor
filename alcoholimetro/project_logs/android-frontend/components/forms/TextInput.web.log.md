# Registro de Modificaciones: TextInput.web.tsx

### [2026-12-11 11:59] — TextInput web h-[38px]
- **Zonas afectadas**: TextInput.web.tsx
- **Cambio realizado**: Creada variante web con caja h-[38px] border-input bg-background
- **Motivo**: Homologar inputs de texto en formularios y Sheet PC
- **Estado**: OK

### [2026-12-11 12:12] — Fix especificidad mb-5 vs containerClass
- **Zonas afectadas**: Contenedor raíz
- **Cambio realizado**: Default containerClass='mb-5' sin mb-5 fijo
- **Motivo**: Permitir que mb-0 alinee controles en fila web
- **Estado**: OK

### [2026-12-15 09:33] — Limpieza A.2 en components
- **Zonas afectadas**: Componente
- **Cambio realizado**: Se eliminaron imports/props sin uso y se pasaron inline variables y wrappers de un solo uso
- **Motivo**: Simplificacion sin afectar memoizacion ni API publica
- **Estado**: OK

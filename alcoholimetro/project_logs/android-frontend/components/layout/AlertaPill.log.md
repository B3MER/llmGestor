# Registro de Modificaciones: AlertaPill.tsx

### [2026-12-09 08:14] — Ajuste dinámico de tamaño al texto
- **Zonas afectadas**: AlertaPill
- **Cambio realizado**: Reemplazado flex-1 por shrink y quitado numberOfLines restrictivo
- **Motivo**: Adaptar la píldora al tamaño real del texto
- **Estado**: Completado

### [2026-12-01 11:01] — Remocion de Modal bloqueante en AlertaPill
- **Zonas afectadas**: AlertaPill.tsx
- **Cambio realizado**: Reemplazo de Modal por View con pointerEvents='box-none' y verificacion de hostId activo
- **Motivo**: Evitar bloqueo de toques en pantalla y duplicados sobre Sheet
- **Estado**: 0 errores

### [2026-12-15 09:33] — Limpieza A.2 en components
- **Zonas afectadas**: Componente
- **Cambio realizado**: Se eliminaron imports/props sin uso y se pasaron inline variables y wrappers de un solo uso
- **Motivo**: Simplificacion sin afectar memoizacion ni API publica
- **Estado**: OK

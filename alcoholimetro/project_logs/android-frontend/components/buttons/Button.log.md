# Registro de Modificaciones: Button.tsx

### [2026-12-09 08:14] — Fix táctil en opciones de Button menu
- **Zonas afectadas**: renderMenuOptions, Button
- **Cambio realizado**: Opciones en flujo flex-col-reverse dentro de contenedor real en lugar de translateY absoluto
- **Motivo**: Evitar que toques en opciones caigan al backdrop
- **Estado**: Completado

### [2026-12-15 09:33] — Limpieza A.2 en components
- **Zonas afectadas**: Componente
- **Cambio realizado**: Se eliminaron imports/props sin uso y se pasaron inline variables y wrappers de un solo uso
- **Motivo**: Simplificacion sin afectar memoizacion ni API publica
- **Estado**: OK

### [2026-12-21 11:12] — UX P0: primario institucional en Button
- **Zonas afectadas**: Button
- **Cambio realizado**: Cambiado fallback de bg-secondary a bg-primary para acciones primarias del sistema.
- **Motivo**: Separacion de tokens sistema vs operacion
- **Estado**: PASS

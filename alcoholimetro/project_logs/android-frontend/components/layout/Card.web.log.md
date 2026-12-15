# Registro de Modificaciones: Card.web.tsx

### [2026-12-11 13:24] — Card web con acciones iRight/iLeft en esquina inferior derecha
- **Zonas afectadas**: CardWeb
- **Cambio realizado**: Creado Card.web.tsx sin swipe, con iRight/iLeft superpuestos abajo a la derecha que desaparecen cuando editingBy está activo
- **Motivo**: Adaptar acciones swipe de Card móvil a botones clicables en PC
- **Estado**: OK

### [2026-12-15 09:33] — Limpieza A.2 en components
- **Zonas afectadas**: Componente
- **Cambio realizado**: Se eliminaron imports/props sin uso y se pasaron inline variables y wrappers de un solo uso
- **Motivo**: Simplificacion sin afectar memoizacion ni API publica
- **Estado**: OK

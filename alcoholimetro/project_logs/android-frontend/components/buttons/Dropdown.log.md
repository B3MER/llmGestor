# Registro de Modificaciones: Dropdown.tsx

### [2026-12-10 10:05] — Virtualizacion y memo en Dropdown
- **Zonas afectadas**: Lista de opciones
- **Cambio realizado**: Reemplaza ScrollView+map por FlatList y envuelve con memo()
- **Motivo**: Optimizar rendimiento de listas en Dropdown
- **Estado**: Completado

### [2026-12-15 09:33] — Limpieza A.2 en components
- **Zonas afectadas**: Componente
- **Cambio realizado**: Se eliminaron imports/props sin uso y se pasaron inline variables y wrappers de un solo uso
- **Motivo**: Simplificacion sin afectar memoizacion ni API publica
- **Estado**: OK

### [2026-12-15 09:48] — Estabilizar props de FlatList para baja RAM
- **Zonas afectadas**: FlatList
- **Cambio realizado**: SeparadorLista y Empty a nivel de modulo; renderItem y keyExtractor con useCallback
- **Motivo**: Evitar desmontaje/remontaje de separadores, Empty y filas en celulares de bajos recursos
- **Estado**: OK

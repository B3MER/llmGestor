# Registro de Modificaciones: useEditingStore.ts

### [2026-12-04 10:32] — Store de presencia en edicion
- **Zonas afectadas**: useEditingStore
- **Cambio realizado**: Crear mapa granular recurso:id de usuarios editando
- **Motivo**: Centralizar estado efimero de edicion WS
- **Estado**: ok

### [2026-12-04 12:20] — Homologar parametro recursoId
- **Zonas afectadas**: setEditing, clearEditing
- **Cambio realizado**: Renombrar id a recursoId
- **Motivo**: Consistencia de nombres entre front y back
- **Estado**: ok

### [2026-12-04 12:49] — Anidar editingMap por recurso y recursoId
- **Zonas afectadas**: useEditingStore
- **Cambio realizado**: Cambiar editingMap a Record<string, Record<number, EditingUser>> y eliminar buildKey con :
- **Motivo**: Eliminar concatenacion de llaves con :
- **Estado**: ok

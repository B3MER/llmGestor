# Registro de Modificaciones: Sheet.tsx

### [2026-12-10 10:00] — Animacion nativa translateY en Sheet
- **Zonas afectadas**: sheetTranslateY, panResponder y Animated.View
- **Cambio realizado**: Reemplaza animacion de height con useNativeDriver: false por transform translateY con useNativeDriver: true manteniendo altura fija segun size
- **Motivo**: Eliminar recalculo de layout en hilo JS al abrir, arrastrar y cerrar hojas
- **Estado**: Completado

### [2026-12-01 11:01] — Registro en pila de AlertaPill dentro de Sheet
- **Zonas afectadas**: Sheet.tsx
- **Cambio realizado**: Registro de sheetId en usePillStore y render de AlertaPill con hostId
- **Motivo**: Mostrar AlertaPill encima de Sheet abiertos sin bloquear ni duplicar
- **Estado**: 0 errores

### [2026-12-15 09:33] — Limpieza A.2 en components
- **Zonas afectadas**: Componente
- **Cambio realizado**: Se eliminaron imports/props sin uso y se pasaron inline variables y wrappers de un solo uso
- **Motivo**: Simplificacion sin afectar memoizacion ni API publica
- **Estado**: OK

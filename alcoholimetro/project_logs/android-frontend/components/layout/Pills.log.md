# Registro de Modificaciones: Pills.tsx

### [2026-12-18 22:31] — Optimizacion de respuesta tactil y proteccion de modal en Pills
- **Zonas afectadas**: Pills, ScrollView
- **Cambio realizado**: Reemplazado TouchableOpacity por Pressable con e.stopPropagation(), hitSlop=4, android_ripple, active:opacity-75 y keyboardShouldPersistTaps=handled en ScrollView
- **Motivo**: Eliminar lentitud por delay de TouchableOpacity dentro de ScrollView sin cerrar modales al presionar rapido
- **Estado**: 0 errores, verificado.

### [2026-12-21 11:12] — UX P0: scroll automatico con >=4 opciones
- **Zonas afectadas**: Pills
- **Cambio realizado**: Activado scroll horizontal automatico cuando options.length >= 4.
- **Motivo**: Evitar compresion de tabs en pantallas de 360px
- **Estado**: PASS

### [2026-12-21 11:24] — Revertir scroll automatico en Pills
- **Zonas afectadas**: Pills
- **Cambio realizado**: Restaurado comportamiento original controlado unicamente por la prop scroll.
- **Motivo**: Solicitud explicita del usuario
- **Estado**: PASS

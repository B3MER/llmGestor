# Registro de Modificaciones: package.json

### [2026-12-10 10:40] — Eliminacion de dependencias sin uso
- **Zonas afectadas**: dependencies
- **Cambio realizado**: Retira @react-navigation/drawer, react-native-element-dropdown y react-native-keyboard-aware-scroll-view manteniendo react-native-reanimated y worklets
- **Motivo**: Reducir peso de bundle y memoria en arranque
- **Estado**: Completado

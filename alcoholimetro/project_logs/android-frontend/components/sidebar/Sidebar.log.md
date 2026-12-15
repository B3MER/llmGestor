# Registro de Modificaciones: Sidebar.tsx

### [2026-12-10 10:05] — Animacion ligera en Sidebar
- **Zonas afectadas**: menuSlideAnim, menuFadeAnim y sombras
- **Cambio realizado**: Reemplaza 20 Animated.Value y Animated.stagger por 2 valores animados en contenedor y retira sombras pesadas
- **Motivo**: Reducir carga de animacion y render en dispositivos de bajos recursos
- **Estado**: Completado

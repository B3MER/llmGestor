# Registro de Modificaciones: MediaInput.tsx

### [2026-12-17 15:33] — Ocultar camara en web y mostrar selector de imagen
- **Zonas afectadas**: MediaInput
- **Cambio realizado**: Condicionados botones Tomar Foto y Retomar con Platform.OS !== 'web', mostrando Seleccionar imagen / Cambiar imagen en web
- **Motivo**: Evitar boton de camara inoperante en PC/Web
- **Estado**: PASS

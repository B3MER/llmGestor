# Registro de Modificaciones: Pills.tsx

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

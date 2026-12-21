# Registro de Modificaciones: app.json

### [2026-12-11 09:59] — Actualizacion de iconos y favicon a escudo-dorado
- **Zonas afectadas**: icon, adaptiveIcon, favicon y splash
- **Cambio realizado**: Apunta icon, adaptiveIcon.foregroundImage, favicon y splash.image a escudo-dorado.png tras eliminar placeholders
- **Motivo**: Unificar branding con escudo-dorado
- **Estado**: Completado

### [2026-12-11 10:07] — Iconos apuntando a iconbase.png
- **Zonas afectadas**: icon, adaptiveIcon, favicon y splash
- **Cambio realizado**: Apunta icon, adaptiveIcon.foregroundImage, favicon y splash.image a iconbase.png
- **Motivo**: Usar logo oficial Conduce sin Alcohol sin fondo como iconbase
- **Estado**: Completado

### [2026-12-21 09:57] — Configuracion splash institucional CDMX
- **Zonas afectadas**: splash
- **Cambio realizado**: Configurado splash con logo-cdmx-blanco.png y fondo Guinda #9F2241 conservando iconbase.png como icono.
- **Motivo**: Homologar icono y splash con identidad oficial
- **Estado**: PASS

### [2026-12-21 10:05] — Nombre e icono nativo Alcoholimetro
- **Zonas afectadas**: app.json, strings.xml, mipmap-*
- **Cambio realizado**: Actualizado nombre de app a Alcoholimetro y regenerados mipmaps nativos desde iconbase.png.
- **Motivo**: Corregir icono placeholder y nombre de aplicacion en Android
- **Estado**: PASS

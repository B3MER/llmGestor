# Registro de Modificaciones: Home.web.tsx

### [2026-12-11 09:41] — Vista de Inicio para PC
- **Zonas afectadas**: WelcomeScreenWeb
- **Cambio realizado**: Crea pantalla Home en dos columnas con titulo y subtitulo a la izquierda e imagen a la derecha
- **Motivo**: Adaptar Inicio a escritorio con patron .web.tsx
- **Estado**: Completado

### [2026-12-11 09:45] — Ajuste de tamaño de imagen en Home.web
- **Zonas afectadas**: Image
- **Cambio realizado**: Asigna style={{ width: 280, height: 280 }} y max-w-4xl para evitar tamaño intrinseco gigante de 652x759 en React Native Web
- **Motivo**: Proporcion visual limpia en pantalla de Inicio PC
- **Estado**: Completado

### [2026-12-11 09:51] — Diseno final de Home.web con Card y tipografia de referencia
- **Zonas afectadas**: WelcomeScreenWeb
- **Cambio realizado**: Envuelve en Card clean, usa text-neutro/50, text-primary, text-secondary y layout responsivo de 2 columnas con imagen centrada
- **Motivo**: Igualar diseno de Inicio de referencia en PC
- **Estado**: Completado

### [2026-12-11 09:52] — Centrado vertical y horizontal en Home.web
- **Zonas afectadas**: WelcomeScreenWeb
- **Cambio realizado**: Usa contenedor flex-1 items-center justify-center con max-w-5xl y gap-12 para centrar texto e imagen dentro de la tarjeta
- **Motivo**: Corregir alineacion vertical y espaciado solo en Inicio PC
- **Estado**: Completado

### [2026-12-11 09:59] — Actualiza ruta a homeIcon.png
- **Zonas afectadas**: Image source
- **Cambio realizado**: Cambia require(@/assets/icon.png) por require(@/assets/homeIcon.png)
- **Motivo**: Evitar colision con icon de app
- **Estado**: Completado

### [2026-12-11 10:07] — Actualiza Home.web a iconbase.png
- **Zonas afectadas**: Image source
- **Cambio realizado**: Cambia require(@/assets/homeIcon.png) por require(@/assets/iconbase.png)
- **Motivo**: Usar logo oficial Conduce sin Alcohol en Inicio PC
- **Estado**: Completado

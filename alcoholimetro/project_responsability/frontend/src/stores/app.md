# Responsabilidad Anatómica: `frontend/src/stores/app.js`

- **QUÉ hace:** Gestiona el ciclo de vida global de arranque (`ready`, `bootstrapError`, `bootstrap()` incluyendo validación *fail-fast* del entorno de servicios vía `validateServiceEnvironment()`) y el estado del tema (`theme`, `setTheme`, `toggleTheme`) sincronizado con `.dark` en `document.documentElement`.
- **QUÉ tiene PROHIBIDO:** Almacenar estado efímero de formularios o datos de catálogos de dominio.
- **Conformidad:** Debe cumplir `frontend/initialization_standard.md`.

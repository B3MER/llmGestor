# Responsabilidad Anatómica: `frontend/src/main.js`

- **QUÉ hace:** Ensambla la instancia Vue 3, registra Pinia y `VueQueryPlugin` (`queryClient`), conecta `app.config.errorHandler` y `unhandledrejection` hacia `useAppStore`, espera `bootstrap()` + `router.isReady()` y monta `#app`.
- **QUÉ tiene PROHIBIDO:** Contener lógica de negocio, llamadas HTTP directas o manipular DOM de vistas.
- **Conformidad:** Debe cumplir `frontend/initialization_standard.md`.

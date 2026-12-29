# Responsabilidad Anatómica: `frontend/src/router/index.js`

- **QUÉ hace:** Define rutas con carga perezosa (`() => import(...)`) y ejecuta la guarda global `beforeEach` asegurando que `useAppStore().bootstrap()` haya finalizado.
- **QUÉ tiene PROHIBIDO:** Cargar síncronamente vistas secundarias o consultar APIs de negocio fuera de los guardas de sesión/arranque.
- **Conformidad:** Debe cumplir `frontend/initialization_standard.md`.

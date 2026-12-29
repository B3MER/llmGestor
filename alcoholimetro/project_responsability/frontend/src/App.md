# Responsabilidad Anatómica: `frontend/src/App.vue`

- **QUÉ hace:** Orquesta el cascarón raíz según el estado de `useAppStore`: pantalla de error *fail-fast* (`bootstrapError`), esqueleto de carga (`!ready`) o `<RouterView />`.
- **QUÉ tiene PROHIBIDO:** Alojar lógica de formularios, peticiones de red o estado de dominio específico.
- **Conformidad:** Debe cumplir `frontend/initialization_standard.md` y `~/llmGestor/skills/components/skeletons.blueprint.md`.

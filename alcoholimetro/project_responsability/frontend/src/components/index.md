# Responsabilidad Anatómica: `frontend/src/components/index.js`

- **QUÉ hace:** Punto de exportación único para la librería de componentes puros de `frontend/` (`core`, `buttons`, `header`, `forms`, `layout`, `list`, `menubar`, `skeletons`).
- **QUÉ tiene PROHIBIDO:** Acoplar componentes visuales a stores globales de Pinia o incluir colores/textos hardcoded.
- **Conformidad:** Debe cumplir todos los planos en `~/llmGestor/skills/components/*.blueprint.md` (incluyendo `builder.blueprint.md` y Prettier estándar).

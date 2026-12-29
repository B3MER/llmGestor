# Responsabilidad Anatómica: `frontend/src/services/resourceCrud.js`

- **QUÉ hace:** Provee el controlador genérico compacto `ResourceController` (`list`, `retrieve`, `create`, `patch` exclusivo sobre `extractDirtyFields` con soporte de `version`, `remove`) preservando identificadores y valores falsy válidos (`0`, `false`, `""`).
- **QUÉ tiene PROHIBIDO:** Duplicar wrappers procedurales por entidad o añadir jerarquías/métodos especulativos sin consumidor real.
- **Conformidad:** Debe cumplir `~/llmGestor/skills/services/resource_crud.blueprint.md`.

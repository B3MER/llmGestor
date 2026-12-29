# Responsabilidad Anatómica: `frontend/src/services/index.js`

- **QUÉ hace:** Orquesta `ServiceContainer`, exporta el `queryClient` compartido para `VueQueryPlugin` (`useQuery`, `useMutation`, `useQueryClient`) y expone `validateServiceEnvironment`, `getServices` y `resetServices`.
- **QUÉ tiene PROHIBIDO:** Re-exportar wrappers procedurales acoplados a entidades o introducir contenedores intermedios redundantes.
- **Conformidad:** Debe cumplir `~/llmGestor/skills/services/service_builder.blueprint.md`.

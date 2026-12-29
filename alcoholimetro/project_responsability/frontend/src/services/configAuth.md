# Responsabilidad Anatómica: `frontend/src/services/configAuth.js`

- **QUÉ hace:** Define los códigos semánticos `ERROR_CODES`, la clase inmutable `ServiceError`, la validación *fail-fast* de entorno `resolveServiceConfig` y la clase cohesiva `AuthSession` (inyección de token y renovación *single-flight* sin condiciones de carrera).
- **QUÉ tiene PROHIBIDO:** Asumir URLs de respaldo, introducir puertos abstractos ceremoniales sin polimorfismo real o invocar alertas/toasts de UI.
- **Conformidad:** Debe cumplir `~/llmGestor/skills/services/config_auth.blueprint.md`.

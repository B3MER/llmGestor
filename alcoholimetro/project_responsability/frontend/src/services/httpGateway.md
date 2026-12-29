# Responsabilidad Anatómica: `frontend/src/services/httpGateway.js`

- **QUÉ hace:** Implementa `HttpGateway` directamente sobre `fetch`, `URLSearchParams` y composición nativa `AbortSignal.timeout`/`AbortSignal.any`, normalizando todo `status >= 400` y error físico a `ServiceError` con delegación de `401` a `AuthSession`.
- **QUÉ tiene PROHIBIDO:** Reimplementar gestores manuales de temporizadores de aborto, acoplarse a librerías HTTP pesadas o silenciar errores.
- **Conformidad:** Debe cumplir `~/llmGestor/skills/services/http_gateway.blueprint.md`.

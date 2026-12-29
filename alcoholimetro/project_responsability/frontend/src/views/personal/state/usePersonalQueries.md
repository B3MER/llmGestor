# Contrato Anatómico de Responsabilidad: `usePersonalQueries.js`

## 1. Identidad y Clasificación
- **Ruta Canónica**: `frontend/src/views/personal/state/usePersonalQueries.js`
- **Clasificación**: `Query State Composable`
- **Proyecto**: `alcoholimetro` (`CSA`)

## 2. Qué TIENE PERMITIDO HACER
- Declarar consultas TanStack Query con `{ signal }` para listado paginado (validando `data`, `count`, `actives`, `inactives`) e hidratacion `retrieve(id)` con `staleTime: 0` para detalle y edicion.

## 3. Qué TIENE ESTRICTAMENTE PROHIBIDO HACER
- ❌ PROHIBIDO: Suscribir canales WebSocket inexistentes en `PersonalViewSet` o aplicar fallbacks silenciosos ante contratos incompletos.

## 4. Conformidad Declarativa
- Debe cumplir con `agentic_pragmatism_standards.skill.md, resource_crud.blueprint.md`.

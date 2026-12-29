# Contrato Anatómico de Responsabilidad: `PersonalConfirmMachine.js`

## 1. Identidad y Clasificación
- **Ruta Canónica**: `frontend/src/views/personal/domain/PersonalConfirmMachine.js`
- **Clasificación**: `Confirmation State Machine`
- **Proyecto**: `alcoholimetro` (`CSA`)

## 2. Qué TIENE PERMITIDO HACER
- Modelar intenciones inmutables de confirmacion (`DEACTIVATE`, `ACTIVATE`, `DISCARD`) con su variante semantica (`decline` / `agree`) y metadatos de version.

## 3. Qué TIENE ESTRICTAMENTE PROHIBIDO HACER
- ❌ PROHIBIDO: Ejecutar mutaciones HTTP directamente o acoplarse a `window.alert`.

## 4. Conformidad Declarativa
- Debe cumplir con `agentic_pragmatism_standards.skill.md`.

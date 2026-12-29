# Contrato Anatómico de Responsabilidad: `ComisionConfirmMachine.js`

## 1. Identidad y Clasificación
- **Ruta Canónica**: `frontend/src/views/jornadas/serviciosPersonal/domain/ComisionConfirmMachine.js`
- **Clasificación**: `OOP Confirmation State Machine`
- **Proyecto**: `alcoholimetro` (`CSA`)

## 2. Qué TIENE PERMITIDO HACER
- Encapsular intenciones inmutables de confirmación (`jornada-comision`, `jornada-personal`, `discard-form`) y cancelación reactiva ante eventos externos.

## 3. Qué TIENE ESTRICTAMENTE PROHIBIDO HACER
- ❌ PROHIBIDO: Ejecutar mutaciones de red directamente o almacenar referencias mutables a entidades de vista.

## 4. Conformidad Declarativa
- Debe cumplir con `agentic_pragmatism_standards.skill.md`.

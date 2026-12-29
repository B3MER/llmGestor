# Contrato Anatómico de Responsabilidad: `flota_personal.py`

## 1. Identidad y Clasificación
- **Ruta Canónica**: `backend/Registros/serializers/flota_personal.py`
- **Clasificación**: `Domain Serializers Layer`
- **Proyecto**: `alcoholimetro` (`CSA`)

## 2. Qué TIENE PERMITIDO HACER
- Serializar `Personal`, `Vehiculo`, `Inventario` y `SystemSettings` exponiendo `descripcion` canónica en contratos de listado.

## 3. Qué TIENE ESTRICTAMENTE PROHIBIDO HACER
- ❌ PROHIBIDO: Acoplar lógica de transporte HTTP/WS o duplicar propiedades del modelo.

## 4. Conformidad Declarativa
- Debe cumplir con `agentic_pragmatism_standards.skill.md`.

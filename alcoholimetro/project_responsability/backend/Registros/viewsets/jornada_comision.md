# Contrato Anatómico de Responsabilidad: `jornada_comision.py`

## 1. Identidad y Clasificación
- **Ruta Canónica**: `backend/Registros/viewsets/jornada_comision.py`
- **Clasificación**: `REST API ViewSets Layer`
- **Proyecto**: `alcoholimetro` (`CSA`)

## 2. Qué TIENE PERMITIDO HACER
- Exponer endpoints de `Jornada`, `Comision` y `JornadaPersonal` anotando `personal_count` en SQL, retornando representación canónica (`verbose = True`) y difundiendo eventos WS completos.

## 3. Qué TIENE ESTRICTAMENTE PROHIBIDO HACER
- ❌ PROHIBIDO: Introducir consultas N+1, omitir bloqueos optimistas `version` o emitir payloads WS que desincronicen `RealtimeCacheBridge`.

## 4. Conformidad Declarativa
- Debe cumplir con `realtime_sync.skill.md`, `agentic_pragmatism_standards.skill.md`.

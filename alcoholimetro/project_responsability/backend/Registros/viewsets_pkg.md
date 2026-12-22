# Contrato Anatómico de Responsabilidad: viewsets/

## 1. Identidad y Clasificación
- **Ruta Canónica**: `backend/Registros/viewsets/` (`flota_personal.py`, `jornada_comision.py`, `incidencias.py`, `pruebas_remisiones.py`, `__init__.py`)
- **Subsistema**: `backend` (`Registros`)
- **Tipo Arquitectónico**: `REST API ViewSets Package`
- **Descripción**: ViewSets divididos por subdominio heredando de `BaseViewSet`
- **Proyecto**: `alcoholimetro` (`CSA`)

---

## 2. Qué TIENE PERMITIDO HACER
- Exponer endpoints REST por subdominio usando `BaseViewSet`, `@with_ws` y `@with_media`.
- Delegar lógica multi-modelo y agregaciones pesadas a `Registros.services`.

---

## 3. Qué TIENE ESTRICTAMENTE PROHIBIDO HACER
- ❌ PROHIBIDO duplicar emisiones WS que ya dispara `signals.py` (`signal_recalcular_incidencia`).
- ❌ PROHIBIDO usar `@with_ws(..., verbose=True)` sin definir `verbose = True` en el ViewSet.

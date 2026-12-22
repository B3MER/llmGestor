# Contrato Anatómico de Responsabilidad: serializers/

## 1. Identidad y Clasificación
- **Ruta Canónica**: `backend/Registros/serializers/` (`base.py`, `flota_personal.py`, `jornada_comision.py`, `incidencias.py`, `pruebas_remisiones.py`, `__init__.py`)
- **Subsistema**: `backend` (`Registros`)
- **Tipo Arquitectónico**: `Domain Serializers Package`
- **Descripción**: Serializers `O`/`R`/`L`/`LO`/`CU` divididos por subdominio heredando de `BaseModelSerializer`
- **Proyecto**: `alcoholimetro` (`CSA`)

---

## 2. Qué TIENE PERMITIDO HACER
- Validar contratos de entrada/salida por subdominio usando `Helpers.validators`, `Registros.permissions` y `Registros.services`.
- Re-exportar todos los serializers en `__init__.py` con `__all__`.

---

## 3. Qué TIENE ESTRICTAMENTE PROHIBIDO HACER
- ❌ PROHIBIDO importar `Registros.signals` directamente (delegar a `services.py`).
- ❌ PROHIBIDO duplicar cálculos que pertenecen al modelo (ej. `es_infractor` vive en `AlcPrueba.save()`).

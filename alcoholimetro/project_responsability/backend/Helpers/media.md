# Contrato Anatómico de Responsabilidad: media.py

## 1. Identidad y Clasificación
- **Ruta Canónica**: `backend/Helpers/media.py`
- **Subsistema**: `backend` (Django / Almacenamiento)
- **Tipo Arquitectónico**: `Media Storage Decorator`
- **Descripción**: Decorador `with_media` para guardado de archivos con sufijo UUID y limpieza ante fallo
- **Proyecto**: `alcoholimetro` (`CSA`)

---

## 2. Qué TIENE PERMITIDO HACER
- Persistir archivos en `MEDIA_ROOT/<folder>/<DD-MM-YYYY>/<nombre>_<uuid8>.<ext>`.
- Limpiar el archivo físico en disco si falla el guardado en BD dentro de la transacción.
- Prefetch de `media` en `get_queryset`.

---

## 3. Qué TIENE ESTRICTAMENTE PROHIBIDO HACER
- ❌ PROHIBIDO sobreescribir archivos existentes por colisión de nombre (siempre usar sufijo UUID).
- ❌ PROHIBIDO mezclar reglas de negocio de `Registros` o `Catalogos`.

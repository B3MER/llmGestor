# Función Canónica: `validar_comision_abierta`

## 1. Identificación
- **Nombre**: `validar_comision_abierta`
- **Archivo fuente**: [`backend/Helpers/validators.py`](file:///home/sheimo/Desktop/csa/backend/Helpers/validators.py)
- **Firma**: `validar_comision_abierta(comision, mensaje: str, campo_error: str = "comision") -> None`

---

## 2. Descripción Funcional
Bloquea la comisión con `select_for_update()` (si está dentro de `transaction.atomic()`) y valida que la comisión y su jornada estén activas y abiertas.

---

## 3. Cuándo Usarla
En validaciones de creación, edición o eliminación de recursos asociados a una comisión (`AlcUbicacionComision`).

---

## 4. Ejemplo Canónico de Uso
```python
validar_comision_abierta(comision, "No se pueden registrar datos en un punto cerrado.")
```

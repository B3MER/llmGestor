# Función Canónica: `validar_sin_huerfanos`

## 1. Identificación
- **Nombre**: `validar_sin_huerfanos`
- **Archivo fuente**: [`backend/Helpers/validators.py`](file:///home/sheimo/Desktop/csa/backend/Helpers/validators.py)
- **Firma**: `validar_sin_huerfanos(comision, mensaje: str) -> None`

---

## 2. Descripción Funcional
Verifica que la comisión no tenga conductores ni vehículos registrados activos sin una prueba activa asociada.

---

## 3. Cuándo Usarla
Antes de cerrar/cambiar un punto o generar/actualizar el corte de avanzada (`AlcIncidencia` / `AlcIncidenciaTransporte`).

---

## 4. Ejemplo Canónico de Uso
```python
validar_sin_huerfanos(comision, "Existen conductores o vehículos sin prueba finalizada.")
```

# Función Canónica: `validar_rango`

## 1. Identificación
- **Nombre**: `validar_rango`
- **Archivo fuente**: [`backend/Helpers/validators.py`](file:///home/sheimo/Desktop/csa/backend/Helpers/validators.py)
- **Firma**: `validar_rango(value, min: float | None = None, max: float | None = None, alert: str = "") -> Any`

---

## 2. Descripción Funcional
Valida que un valor numérico esté dentro de los límites `min` y/o `max`, unificando los antiguos `valor_minimo` y `valor_maximo`.

---

## 3. Cuándo Usarla
En validaciones de límites numéricos enteros o decimales (`num_empleado`, `ticket_numero`, `vehiculo_modelo`).

---

## 4. Ejemplo Canónico de Uso
```python
validar_rango(value, max=2147483647, alert="El número de empleado no puede exceder 2,147,483,647.")
```

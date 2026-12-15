# Función Canónica: `asegurar_unico_activo`

## 1. Identificación
- **Nombre**: `asegurar_unico_activo`
- **Archivo fuente**: [`backend/Helpers/validators.py`](file:///home/sheimo/Desktop/csa/backend/Helpers/validators.py)
- **Firma**: `asegurar_unico_activo(modelo_destino, campo: str, valor, instancia_actual, mensaje: str) -> None`

---

## 2. Descripción Funcional
Bloquea el registro relacionado (`valor`) con `select_for_update()` y valida que no exista otro registro activo en `modelo_destino` referenciándolo (excluyendo `instancia_actual` si es edición).

---

## 3. Cuándo Usarla
En validaciones de unicidad lógica sobre registros con borrado lógico (`activo=True`), como conductor/vehículo por prueba o remisión/arrastre/designado por prueba.

---

## 4. Ejemplo Canónico de Uso
```python
asegurar_unico_activo(AlcRemision, 'prueba', prueba, self.instance, "Esta prueba ya cuenta con una remisión registrada.")
```

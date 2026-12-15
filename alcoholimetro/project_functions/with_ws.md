# Función Canónica: `with_ws`

## 1. Identificación
- **Nombre**: `with_ws`
- **Archivo fuente**: [`backend/Helpers/mixinWS.py`](file:///home/sheimo/Desktop/CSA/backend/Helpers/mixinWS.py)
- **Firma**: `with_ws(canal: str, lookup: str = 'id', actions: tuple = ('create', 'update', 'destroy'), verbose: bool = False)`

---

## 2. Descripción Funcional
Decorador de ViewSets que inyecta automáticamente filtrado temporal 'sync_since' en get_queryset y emisión de eventos en perform_create, perform_update y destroy.

---

## 3. Cuándo Usarla
En ViewSets de recursos estándar. NOTA: Si el ViewSet implementa su propia lógica especializada de emisión dual (como AlcUbicacionComisionViewSet), se deben deshabilitar las acciones automáticas con actions=() para evitar colisiones.

---

## 4. Ejemplo Canónico de Uso
```python
@with_ws(canal='comision', lookup='comision_id')
```

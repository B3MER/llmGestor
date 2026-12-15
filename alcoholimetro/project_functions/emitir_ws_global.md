# Función Canónica: `emitir_ws_global`

## 1. Identificación
- **Nombre**: `emitir_ws_global`
- **Archivo fuente**: [`backend/Helpers/mixinWS.py`](file:///home/sheimo/Desktop/CSA/backend/Helpers/mixinWS.py)
- **Firma**: `emitir_ws_global(message: str, data: Any = None, code: int = 200) -> None`

---

## 2. Descripción Funcional
Despacha un evento WebSocket transversal al grupo 'global_broadcast', recibido por todas las pantallas conectadas activas.

---

## 3. Cuándo Usarla
Obligatorio en la creación o eliminación de entidades raíz (como jornada-comision o jornada) para refrescar vistas iniciales sin suscripción previa.

---

## 4. Ejemplo Canónico de Uso
```python
emitir_ws_global('jornada-comision:created', data=data_comision, code=201)
```

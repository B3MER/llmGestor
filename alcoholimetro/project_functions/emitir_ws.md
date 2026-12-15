# Función Canónica: `emitir_ws`

## 1. Identificación
- **Nombre**: `emitir_ws`
- **Archivo fuente**: [`backend/Helpers/mixinWS.py`](file:///home/sheimo/Desktop/CSA/backend/Helpers/mixinWS.py)
- **Firma**: `emitir_ws(canal: str, target_id: int | list[int], message: str, data: Any = None, code: int = 200) -> None`

---

## 2. Descripción Funcional
Despacha un evento WebSocket unificado a uno o múltiples identificadores dentro de un canal determinado (ej. 'comision', id).

---

## 3. Cuándo Usarla
Para notificar cambios a clientes suscritos a un recurso hoja o contenedor específico.

---

## 4. Ejemplo Canónico de Uso
```python
emitir_ws('comision', comision_id, 'jornada-personal:created', payload, code=201)
```

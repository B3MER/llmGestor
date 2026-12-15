# Función Canónica: `ok_response`

## 1. Identificación
- **Nombre**: `ok_response`
- **Archivo fuente**: [`backend/Helpers/response.py`](file:///home/sheimo/Desktop/CSA/backend/Helpers/response.py)
- **Firma**: `ok_response(data: Any = None, message: str = 'Acción realizada correctamente', code: int = 200, **kwargs) -> Response`

---

## 2. Descripción Funcional
Construye una respuesta HTTP 200 estandarizada con formato uniforme { message, code, data }.

---

## 3. Cuándo Usarla
En retornos exitosos de consultas (GET) o mutaciones de actualización (PATCH, PUT, DELETE).

---

## 4. Ejemplo Canónico de Uso
```python
return ok_response(data=serializer.data, message='Consulta exitosa')
```

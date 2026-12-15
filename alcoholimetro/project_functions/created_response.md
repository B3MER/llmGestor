# Función Canónica: `created_response`

## 1. Identificación
- **Nombre**: `created_response`
- **Archivo fuente**: [`backend/Helpers/response.py`](file:///home/sheimo/Desktop/CSA/backend/Helpers/response.py)
- **Firma**: `created_response(data: Any = None, message: str = 'Registro guardado correctamente', code: int = 201, **kwargs) -> Response`

---

## 2. Descripción Funcional
Construye una respuesta HTTP 201 Created estandarizada con formato uniforme { message, code, data }.

---

## 3. Cuándo Usarla
En retornos exitosos de creación (POST) para confirmar el alta y retornar el nuevo ID/datos generados.

---

## 4. Ejemplo Canónico de Uso
```python
return created_response(data=serializer.data, message='Punto creado')
```

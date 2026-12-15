# Función Canónica: `bad_request_response`

## 1. Identificación
- **Nombre**: `bad_request_response`
- **Archivo fuente**: [`backend/Helpers/response.py`](file:///home/sheimo/Desktop/CSA/backend/Helpers/response.py)
- **Firma**: `bad_request_response(message: str = 'Solicitud incorrecta', errors: Any = None, code: int = 400, **kwargs) -> Response`

---

## 2. Descripción Funcional
Construye una respuesta HTTP 400 Bad Request formateada para consumo directo por los interceptores del frontend.

---

## 3. Cuándo Usarla
Cuando una regla de validación de negocio falla en la vista antes de procesar.

---

## 4. Ejemplo Canónico de Uso
```python
return bad_request_response('No se puede eliminar la jornada activa')
```

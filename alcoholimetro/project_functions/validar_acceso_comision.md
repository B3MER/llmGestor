# Función Canónica: `validar_acceso_comision`

## 1. Identificación
- **Nombre**: `validar_acceso_comision`
- **Archivo fuente**: [`backend/Helpers/validators.py`](file:///home/sheimo/Desktop/csa/backend/Helpers/validators.py)
- **Firma**: `validar_acceso_comision(request, comision, mensaje: str = "No tienes permiso para operar en esta comisión.") -> None`

---

## 2. Descripción Funcional
Verifica en operaciones de escritura (`POST`/`PATCH`) que el usuario sea `superuser`, tenga `Registros.ver_todas_comisiones` o esté asignado como `personal_tecnico_aplicador=True` en la comisión activa.

---

## 3. Cuándo Usarla
En `*SerializerCU.validate` de recursos dependientes de una comisión para proteger mutaciones contra acceso cruzado entre comisiones.

---

## 4. Ejemplo Canónico de Uso
```python
validar_acceso_comision(self.context.get('request'), comision)
```

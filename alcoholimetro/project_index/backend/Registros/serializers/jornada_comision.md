# Índice Semántico y de Dependencias: `jornada_comision.py`

- **Archivo fuente**: [`backend/Registros/serializers/jornada_comision.py`](file:///home/sheimo/Desktop/csa/backend/Registros/serializers/jornada_comision.py)
- **Clasificación**: `Domain Serializers Layer`

## Mapa de Importaciones

| Origen | Declaración |
| :--- | :--- |
| `typing` | `from typing import Any, ClassVar` |
| `django.db` | `from django.db import transaction` |
| `rest_framework` | `from rest_framework import serializers` |
| `rest_framework.exceptions` | `from rest_framework.exceptions import ValidationError` |
| `Catalogos.models` | `from Catalogos.models import AreaAdscripcion, CargoEstructura, CodigoPostal, RolPersonal` |
| `Helpers.validators` | `from Helpers.validators import letras_y_numeros, solo_placa, validar_rango` |
| `..models` | `from ..models import AlcJornada, AlcJornadaPersonal, AlcJornadaPersonalApoyo, AlcUbicacionComision, Personal, Vehiculo` |
| `.base` | `from .base import BaseModelSerializer, BaseReadSerializer, ComisionScopedWriteSerializer, validar_numero_empleado` |

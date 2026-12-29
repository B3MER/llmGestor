# Índice Semántico y de Dependencias: `flota_personal.py`

- **Archivo fuente**: [`backend/Registros/serializers/flota_personal.py`](file:///home/sheimo/Desktop/csa/backend/Registros/serializers/flota_personal.py)
- **Clasificación**: `Domain Serializers Layer`

## Mapa de Importaciones

| Origen | Declaración |
| :--- | :--- |
| `datetime` | `from datetime import timedelta` |
| `typing` | `from typing import Any, ClassVar` |
| `django.utils` | `from django.utils import timezone` |
| `rest_framework` | `from rest_framework import serializers` |
| `Catalogos.models` | `from Catalogos.models import AreaAdscripcion, CargoEstructura, Color, EstatusVehiculo, Marca, RegimenPropiedad, Submarca, TipoUsoVehiculo` |
| `Helpers.serializer_mixins` | `from Helpers.serializer_mixins import MediaSerializerMixinCU, MediaSerializerMixinR` |
| `Helpers.validators` | `from Helpers.validators import letras_y_numeros, solo_letras, solo_placa` |
| `..models` | `from ..models import Inventario, Personal, SystemSettings, Vehiculo` |
| `.base` | `from .base import BaseModelSerializer, BaseReadSerializer, EntidadOpcionSerializer, validar_numero_empleado` |

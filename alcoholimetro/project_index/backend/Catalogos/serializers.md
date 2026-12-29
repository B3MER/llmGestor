# Índice Semántico y de Dependencias: `serializers.py`

- **Archivo fuente**: [`backend/Catalogos/serializers.py`](file:///home/sheimo/Desktop/csa/backend/Catalogos/serializers.py)
- **Clasificación**: `Domain Serializers Layer`

## Mapa de Importaciones

| Origen | Declaración |
| :--- | :--- |
| `typing` | `from typing import Any, ClassVar` |
| `rest_framework` | `from rest_framework import serializers` |
| `Helpers.serializer_mixins` | `from Helpers.serializer_mixins import BaseModelSerializer, BaseReadSerializer` |
| `Helpers.validators` | `from Helpers.validators import letras_y_numeros, solo_letras, solo_numeros` |
| `.models` | `from .models import AreaAdscripcion, CargoEstructura, CodigoPostal, Colonia, Color, Complexion, DepositoVehicular, Estado, EstatusVehiculo, JuzgadoCivico, Marca, MinisterioPublico, Municipio, Nacion, RegimenPropiedad, RolPersonal, Servicio, ServicioClave, Sexo, Submarca, Tez, TipoIdentificacion, TipoLicencia, TipoParentesco, TipoUsoVehiculo, Zona` |

# Índice Semántico y de Dependencias: `jornada_comision.py`

- **Archivo fuente**: [`backend/Registros/viewsets/jornada_comision.py`](file:///home/sheimo/Desktop/csa/backend/Registros/viewsets/jornada_comision.py)
- **Clasificación**: `REST API ViewSets Layer`

## Mapa de Importaciones

| Origen | Declaración |
| :--- | :--- |
| `typing` | `from typing import Any, ClassVar` |
| `django.db.models` | `from django.db.models import Count, Q, QuerySet` |
| `rest_framework.decorators` | `from rest_framework.decorators import action` |
| `rest_framework.exceptions` | `from rest_framework.exceptions import ValidationError` |
| `rest_framework.request` | `from rest_framework.request import Request` |
| `rest_framework.response` | `from rest_framework.response import Response` |
| `rest_framework.serializers` | `from rest_framework.serializers import BaseSerializer` |
| `Helpers.response` | `from Helpers.response import bad_request_response, conflict_response, ok_response` |
| `Helpers.viewsets` | `from Helpers.viewsets import EntidadAuditadaViewSet, PaginacionGrande, extraer_version` |
| `Helpers.ws` | `from Helpers.ws import emitir_ws` |
| `..filters` | `from ..filters import AlcJornadaFilter, AlcJornadaPersonalApoyoFilter, AlcJornadaPersonalFilter, AlcUbicacionComisionFilter` |
| `..models` | `from ..models import AlcIncidencia, AlcJornada, AlcJornadaPersonal, AlcJornadaPersonalApoyo, AlcUbicacionComision` |
| `..permissions` | `from ..permissions import validar_acceso_comision` |
| `..serializers` | `from ..serializers import AlcJornadaPersonalApoyoSerializerCU, AlcJornadaPersonalApoyoSerializerL, AlcJornadaPersonalApoyoSerializerR, AlcJornadaPersonalSerializerCU, AlcJornadaPersonalSerializerL, AlcJornadaPersonalSerializerR, AlcJornadaSerializer, AlcUbicacionComisionSerializerCU, AlcUbicacionComisionSerializerL, AlcUbicacionComisionSerializerR` |
| `..services` | `from ..services import adquirir_lock_jornada, rotar_jornada, rotar_punto_comision` |
| `.base` | `from .base import ComisionScopedViewSet` |

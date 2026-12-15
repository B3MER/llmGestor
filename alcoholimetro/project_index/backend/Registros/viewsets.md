# Índice Semántico y de Dependencias: viewsets.py

## 1. Identificación
- **Archivo fuente**: [`backend/Registros/viewsets.py`](file:///home/sheimo/Desktop/CSA/backend/Registros/viewsets.py)
- **Propósito**: Orquestador de Endpoints REST y Emisión WebSocket de Registros de Alcoholimetría
- **Clasificación**: `REST API ViewSet Orchestrator`
- **Subsistema**: `backend`

---

## 2. Mapa de Importaciones y Dependencias

| Origen | Declaración | Problemática Técnica que Resuelve |
|---|---|---|
| `Helpers.mixinsDJRF` | `from Helpers.mixinsDJRF import TemplateViewset, with_media` | Framework canónico de mixins, respuestas y sincronización del proyecto |
| `Helpers.mixinWS` | `from Helpers.mixinWS import with_ws, emitir_ws, emitir_ws_global` | Framework canónico de mixins, respuestas y sincronización del proyecto |
| `Helpers.response` | `from Helpers.response import bad_request_response, ok_response` | Framework canónico de mixins, respuestas y sincronización del proyecto |
| `rest_framework.permissions` | `from rest_framework.permissions import AllowAny, IsAdminUser` | Primitivas de DRF (vistas, permisos, serializadores) |
| `.models` | `from .models import (` | ORM, persistencia y transacciones atómicas |
| `.serializers` | `from .serializers import (` | Librería del framework o utilidad estándar |
| `.filters` | `from .filters import (` | Librería del framework o utilidad estándar |
| `Media.models` | `from Media.models import MediaVehiculo, MediaConductor, MediaDesignado, MediaOntario, MediaRemision` | ORM, persistencia y transacciones atómicas |
| `rest_framework.exceptions` | `from rest_framework.exceptions import ValidationError` | Primitivas de DRF (vistas, permisos, serializadores) |
| `rest_framework.decorators` | `from rest_framework.decorators import action` | Primitivas de DRF (vistas, permisos, serializadores) |
| `django.contrib.auth.models` | `from django.contrib.auth.models import User` | ORM, persistencia y transacciones atómicas |

---

## 3. Problemáticas Específicas Resueltas en este Archivo
1. **Aislamiento de Responsabilidad**: Garantiza que las operaciones de `REST API ViewSet Orchestrator` no colisionen con otras capas del sistema.
2. **Determinismo y Tipado**: Cumple con los contratos de DRF y tipos esperados por los clientes móviles.
3. **Sincronización en Tiempo Real**: Despacha o procesa eventos conforme a `realtime_sync.skill.md`.

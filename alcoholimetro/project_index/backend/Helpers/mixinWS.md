# Índice Semántico y de Dependencias: mixinWS.py

## 1. Identificación
- **Archivo fuente**: [`backend/Helpers/mixinWS.py`](file:///home/sheimo/Desktop/CSA/backend/Helpers/mixinWS.py)
- **Propósito**: Manejador Centralizado de WebSockets, Channels Consumer y Decorador with_ws
- **Clasificación**: `WebSocket Infrastructure & Event Broker`
- **Subsistema**: `backend`

---

## 2. Mapa de Importaciones y Dependencias

| Origen | Declaración | Problemática Técnica que Resuelve |
|---|---|---|
| `json` | `import json` | Librería del framework o utilidad estándar |
| `functools` | `from functools import wraps` | Librería del framework o utilidad estándar |
| `django.core.serializers.json` | `from django.core.serializers.json import DjangoJSONEncoder` | Librería del framework o utilidad estándar |
| `django.utils` | `from django.utils import timezone` | Librería del framework o utilidad estándar |
| `django.utils.dateparse` | `from django.utils.dateparse import parse_datetime` | Librería del framework o utilidad estándar |
| `channels.generic.websocket` | `from channels.generic.websocket import AsyncWebsocketConsumer` | Capa de WebSockets y comunicación asíncrona |
| `channels.layers` | `from channels.layers import get_channel_layer` | Capa de WebSockets y comunicación asíncrona |
| `asgiref.sync` | `from asgiref.sync import async_to_sync` | Capa de WebSockets y comunicación asíncrona |
| `.response` | `from .response import ok_response, created_response` | Librería del framework o utilidad estándar |

---

## 3. Problemáticas Específicas Resueltas en este Archivo
1. **Aislamiento de Responsabilidad**: Garantiza que las operaciones de `WebSocket Infrastructure & Event Broker` no colisionen con otras capas del sistema.
2. **Determinismo y Tipado**: Cumple con los contratos de DRF y tipos esperados por los clientes móviles.
3. **Sincronización en Tiempo Real**: Despacha o procesa eventos conforme a `realtime_sync.skill.md`.

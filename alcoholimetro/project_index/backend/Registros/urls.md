# Índice Semántico y de Dependencias: urls.py

## 1. Identificación
- **Archivo fuente**: [`backend/Registros/urls.py`](file:///home/sheimo/Desktop/CSA/backend/Registros/urls.py)
- **Propósito**: Enrutador REST y Endpoints WebSocket de Registros
- **Clasificación**: `URL & WebSocket Routing`
- **Subsistema**: `backend`

---

## 2. Mapa de Importaciones y Dependencias

| Origen | Declaración | Problemática Técnica que Resuelve |
|---|---|---|
| `django.urls` | `from django.urls import path, include` | Librería del framework o utilidad estándar |
| `rest_framework.routers` | `from rest_framework.routers import DefaultRouter` | Primitivas de DRF (vistas, permisos, serializadores) |
| `Helpers.mixinWS` | `from Helpers.mixinWS import WSConsumer` | Framework canónico de mixins, respuestas y sincronización del proyecto |
| `.viewsets` | `from .viewsets import (` | Librería del framework o utilidad estándar |

---

## 3. Problemáticas Específicas Resueltas en este Archivo
1. **Aislamiento de Responsabilidad**: Garantiza que las operaciones de `URL & WebSocket Routing` no colisionen con otras capas del sistema.
2. **Determinismo y Tipado**: Cumple con los contratos de DRF y tipos esperados por los clientes móviles.
3. **Sincronización en Tiempo Real**: Despacha o procesa eventos conforme a `realtime_sync.skill.md`.

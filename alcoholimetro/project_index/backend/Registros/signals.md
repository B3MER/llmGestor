# Índice Semántico y de Dependencias: signals.py

## 1. Identificación
- **Archivo fuente**: [`backend/Registros/signals.py`](file:///home/sheimo/Desktop/CSA/backend/Registros/signals.py)
- **Propósito**: Señales Django para Efectos Transaccionales Asíncronos
- **Clasificación**: `Django Signals Broker`
- **Subsistema**: `backend`

---

## 2. Mapa de Importaciones y Dependencias

| Origen | Declaración | Problemática Técnica que Resuelve |
|---|---|---|
| `django.db` | `from django.db import transaction` | ORM, persistencia y transacciones atómicas |
| `django.db.models` | `from django.db.models import Count, Q` | ORM, persistencia y transacciones atómicas |
| `django.db.models.signals` | `from django.db.models.signals import post_save, post_delete` | ORM, persistencia y transacciones atómicas |
| `django.dispatch` | `from django.dispatch import receiver` | Librería del framework o utilidad estándar |
| `django.contrib.auth.models` | `from django.contrib.auth.models import User` | ORM, persistencia y transacciones atómicas |
| `Helpers.mixinWS` | `from Helpers.mixinWS import emitir_ws` | Framework canónico de mixins, respuestas y sincronización del proyecto |
| `.models` | `from .models import (` | ORM, persistencia y transacciones atómicas |
| `.serializers` | `from .serializers import AlcUbicacionComisionSerializerR` | Librería del framework o utilidad estándar |

---

## 3. Problemáticas Específicas Resueltas en este Archivo
1. **Aislamiento de Responsabilidad**: Garantiza que las operaciones de `Django Signals Broker` no colisionen con otras capas del sistema.
2. **Determinismo y Tipado**: Cumple con los contratos de DRF y tipos esperados por los clientes móviles.
3. **Sincronización en Tiempo Real**: Despacha o procesa eventos conforme a `realtime_sync.skill.md`.

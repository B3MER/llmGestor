# Índice Semántico y de Dependencias: models.py

## 1. Identificación
- **Archivo fuente**: [`backend/Registros/models.py`](file:///home/sheimo/Desktop/CSA/backend/Registros/models.py)
- **Propósito**: Modelos del Dominio de Alcoholimetría (Jornadas, Comisiones, Personal, Pruebas, Incidencias)
- **Clasificación**: `Django ORM Domain Models`
- **Subsistema**: `backend`

---

## 2. Mapa de Importaciones y Dependencias

| Origen | Declaración | Problemática Técnica que Resuelve |
|---|---|---|
| `django.db` | `from django.db import models` | ORM, persistencia y transacciones atómicas |
| `django.db.models` | `from django.db.models import Q, CheckConstraint, UniqueConstraint` | ORM, persistencia y transacciones atómicas |
| `django.utils` | `from django.utils import timezone` | Librería del framework o utilidad estándar |
| `django.utils.translation` | `from django.utils.translation import gettext_lazy as _` | Librería del framework o utilidad estándar |
| `Helpers.mixinModelos` | `from Helpers.mixinModelos import Plantilla, UbicacionMixin` | Framework canónico de mixins, respuestas y sincronización del proyecto |
| `Catalogos.models` | `from Catalogos.models import (` | ORM, persistencia y transacciones atómicas |
| `Helpers.mixinWS` | `from Helpers.mixinWS import emitir_ws_global, emitir_ws` | Framework canónico de mixins, respuestas y sincronización del proyecto |
| `Registros.serializers` | `from Registros.serializers import SystemSettingsSerializer` | Dependencias del dominio entre módulos del backend |

---

## 3. Problemáticas Específicas Resueltas en este Archivo
1. **Aislamiento de Responsabilidad**: Garantiza que las operaciones de `Django ORM Domain Models` no colisionen con otras capas del sistema.
2. **Determinismo y Tipado**: Cumple con los contratos de DRF y tipos esperados por los clientes móviles.
3. **Sincronización en Tiempo Real**: Despacha o procesa eventos conforme a `realtime_sync.skill.md`.

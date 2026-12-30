# Índice Semántico y de Dependencias: views.py

## 1. Identificación
- **Archivo fuente**: [`backend/Media/views.py`](file:///home/sheimo/Desktop/csa/backend/Media/views.py)
- **Propósito**: Autorización y entrega eficiente de archivos multimedia protegidos (Offload Caddy `X-Accel-Redirect` + Streaming Asíncrono ASGI)
- **Clasificación**: `Authenticated Media Delivery Endpoint`
- **Subsistema**: `backend`

---

## 2. Mapa de Importaciones y Dependencias

| Origen | Declaración | Problemática Técnica que Resuelve |
|---|---|---|
| `asyncio` | `import asyncio` | Lectura y cierre no bloqueante de descriptores de archivo en `asyncio.to_thread` bajo ASGI |
| `os` | `import os` | Inspección `os.fstat` sobre el descriptor abierto sin ventana TOCTOU |
| `stat` | `import stat` | Verificación `stat.S_ISREG` de archivo regular sobre el descriptor abierto |
| `pathlib` | `from pathlib import Path` | Resolución canónica y confinamiento `is_relative_to(MEDIA_ROOT)` |
| `urllib.parse` | `from urllib.parse import quote` | Codificación URI segura de la ruta interna en `X-Accel-Redirect` |
| `django.conf` | `from django.conf import settings` | Lectura de `settings.MEDIA_ROOT` |
| `django.core.handlers.asgi` | `from django.core.handlers.asgi import ASGIRequest` | Detección determinista de protocolo ASGI frente a WSGI |
| `django.http` | `from django.http import FileResponse, Http404, HttpResponse, StreamingHttpResponse` | Respuesta de offload sin cuerpo (`HttpResponse`) y adaptador `AsyncFileResponse` |
| `django.shortcuts` | `from django.shortcuts import get_object_or_404` | Resolución de `MediaArchivo` activo o `404` |
| `django.utils.http` | `from django.utils.http import content_disposition_header` | Construcción RFC 6266/5987 de `Content-Disposition` |
| `rest_framework.exceptions` | `from rest_framework.exceptions import PermissionDenied` | Respuesta `403` cuando `puede_ser_leido_por` rechaza el acceso |
| `rest_framework.permissions` | `from rest_framework.permissions import IsAuthenticated` | Exigencia de sesión autenticada |
| `rest_framework.renderers` | `from rest_framework.renderers import BaseRenderer, JSONRenderer` | Negociación `Accept` binaria sin error `406 Not Acceptable` |
| `rest_framework.views` | `from rest_framework.views import APIView` | Controlador HTTP DRF |
| `rest_framework_simplejwt.authentication` | `from rest_framework_simplejwt.authentication import JWTAuthentication` | Autenticación Bearer JWT |
| `Media.models` | `from Media.models import MediaArchivo` | Entidad de dominio y verificación `puede_ser_leido_por` |

---

## 3. Problemáticas Específicas Resueltas en este Archivo
1. **Eliminación de Warning ASGI y Materialización en RAM**: Evita que `ASGIHandler` consuma iteradores síncronos mediante `sync_to_async(list)`.
2. **Offload Zero-Copy con Caddy 2**: Delega la transferencia de bytes a `file_server` (`sendfile`) mediante `X-Accel-Redirect` preservando CORS y cabeceras de seguridad.
3. **Compatibilidad Dual ASGI/WSGI**: Mantiene funcionamiento íntegro en `Uvicorn`, `AsyncClient` y `DRF APIClient` conforme a `agentic_pragmatism_standards.skill.md`.

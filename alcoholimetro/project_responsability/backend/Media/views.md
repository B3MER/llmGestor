# Contrato Anatómico de Responsabilidad: views.py

## 1. Identidad y Clasificación
- **Ruta Canónica**: `backend/Media/views.py`
- **Subsistema**: `backend` (Django / DRF / ASGI)
- **Tipo Arquitectónico**: `Authenticated Media Delivery Endpoint`
- **Descripción**: Controlador de autorización y entrega segura de archivos multimedia mediante offload `X-Accel-Redirect` o streaming dual ASGI/WSGI
- **Proyecto**: `alcoholimetro` (`CSA`)

---

## 2. Qué TIENE PERMITIDO HACER
- Autenticar peticiones vía JWT y verificar autorización de lectura delegando en `MediaArchivo.puede_ser_leido_por`.
- Validar confinamiento estricto de rutas dentro de `MEDIA_ROOT`, existencia de archivo regular y tipos MIME permitidos.
- Negociar entrega zero-copy mediante cabecera `X-Accel-Redirect` cuando el proxy inverso declara capacidad de offload (`X-Accel-Capable`), o servir el flujo binario adaptado al protocolo activo (`ASGIRequest` asíncrono por bloques vs `WSGIRequest` síncrono).
- Declarar renderers binarios passthrough para negociación `Accept` en DRF y aplicar cabeceras de seguridad (`CSP`, `nosniff`, `Cache-Control`).

---

## 3. Qué TIENE ESTRICTAMENTE PROHIBIDO HACER
- ❌ PROHIBIDO servir iteradores síncronos bajo peticiones `ASGIRequest` o cargar archivos completos en memoria RAM.
- ❌ PROHIBIDO permitir acceso a rutas fuera de `MEDIA_ROOT` o entregar extensiones no listadas en el catálogo permitido.
- ❌ PROHIBIDO incrustar reglas de permisos de dominio directamente en la vista en lugar de delegar en `MediaArchivo`.

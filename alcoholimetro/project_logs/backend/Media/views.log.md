# Registro de Modificaciones: views.py

### [2026-12-30 07:44] — Correccion 406 Not Acceptable en MediaArchivoView
- **Zonas afectadas**: BinaryPassthroughRenderer, PdfMediaRenderer, PngMediaRenderer, JpegMediaRenderer, WebpMediaRenderer, MediaArchivoView.renderer_classes
- **Cambio realizado**: Declaracion de renderers binarios junto a JSONRenderer para tipos MIME permitidos
- **Motivo**: Evitar rechazo DRF 406 cuando el cliente envia Accept: image/* o application/pdf
- **Estado**: 0 errores, universal_gatekeeper.py PASS.

### [2026-12-30 07:50] — Streaming asincrono en MediaArchivoView para ASGI
- **Zonas afectadas**: _iterar_archivo_async, MediaArchivoView.get
- **Cambio realizado**: Reemplazo de FileResponse por StreamingHttpResponse con generador asincrono en bloques de 64 KiB y cabeceras Content-Disposition y Content-Length explicitas
- **Motivo**: Eliminar Warning de Django ASGI por consumo sincrono de StreamingHttpResponse sin cargar archivos en RAM
- **Estado**: 0 errores, universal_gatekeeper.py PASS.

### [2026-12-30 08:19] — Endpoint forward_auth para offload de media en Caddy 2
- **Zonas afectadas**: _resolver_archivo_media, MediaArchivoAuthView, MediaArchivoView
- **Cambio realizado**: Extraccion de validacion compartida y creacion de MediaArchivoAuthView que valida JWT, permisos y ruta segura desde X-Forwarded-Uri devolviendo cabeceras X-Media-*
- **Motivo**: Permitir offload nativo de archivos protegidos en Caddy 2 sin pasar bytes por Python ni warning ASGI
- **Estado**: 0 errores, universal_gatekeeper.py PASS.

### [2026-12-30 09:37] — Estrategia dual X-Accel-Redirect y AsyncFileResponse para ASGI
- **Zonas afectadas**: _aplicar_cabeceras_seguridad, AsyncFileResponse, MediaArchivoView
- **Cambio realizado**: Implementacion de offload X-Accel-Redirect ante X-Accel-Capable y adaptador AsyncFileResponse con chunks asincronos de 64 KiB en ASGIRequest y FileResponse sincrono en WSGIRequest
- **Motivo**: Erradicar Warning de StreamingHttpResponse en django/core/handlers/asgi.py:326 y carga completa en RAM manteniendo compatibilidad total con tests y desarrollo directo
- **Estado**: 0 errores, universal_gatekeeper.py PASS, Media.tests 2/2 OK, 0 warnings ASGI/WSGI.

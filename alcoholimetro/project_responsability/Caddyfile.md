# Contrato Anatómico de Responsabilidad: Caddyfile

## 1. Identidad y Clasificación
- **Ruta Canónica**: `Caddyfile`
- **Subsistema**: `infraestructura` (Caddy 2 Reverse Proxy & Static Gateway)
- **Tipo Arquitectónico**: `Edge Reverse Proxy & Media Offload Gateway`
- **Descripción**: Puerta de enlace HTTP/WS, servidor de estáticos/releases y offload zero-copy de media autenticada mediante `X-Accel-Redirect`
- **Proyecto**: `alcoholimetro` (`CSA`)

---

## 2. Qué TIENE PERMITIDO HACER
- Enrutar tráfico HTTP y WebSocket hacia `backend:8008` preservando el túnel `101 Switching Protocols`.
- Servir archivos estáticos públicos (`/static/*`) y artefactos de distribución (`/releases/*`) en modo solo lectura.
- Interceptar respuestas autorizadas con `X-Accel-Redirect` en `/api/v1/media/archivo/*` para entregar archivos desde `/srv/media` mediante `file_server` ocultando cabeceras internas de redirección.
- Aplicar límites de tamaño de cuerpo (`request_body`) y cabeceras de endurecimiento global.

---

## 3. Qué TIENE ESTRICTAMENTE PROHIBIDO HACER
- ❌ PROHIBIDO exponer `/srv/media` como ruta estática pública sin autorización previa del backend.
- ❌ PROHIBIDO filtrar la cabecera interna `X-Accel-Redirect` hacia el cliente externo.
- ❌ PROHIBIDO duplicar reglas de negocio, validación JWT o matrices de permisos por comisión que pertenecen exclusivamente al backend.

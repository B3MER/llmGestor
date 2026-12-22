# Contrato Anatómico de Responsabilidad: permissions.py

## 1. Identidad y Clasificación
- **Ruta Canónica**: `backend/Registros/permissions.py`
- **Subsistema**: `backend` (`Registros`)
- **Tipo Arquitectónico**: `Domain Access & Guard Module`
- **Descripción**: Aislamiento por comisión, autorización de canal WS y guardias de integridad de comisiones
- **Proyecto**: `alcoholimetro` (`CSA`)

---

## 2. Qué TIENE PERMITIDO HACER
- Resolver `filtrar_comisiones_usuario` con caché por objeto `request`.
- Validar acceso en `validar_acceso_comision` (lanzando `PermissionDenied` 403) y en `autorizar_canal_comision`.
- Validar `validar_comision_abierta` (con `select_for_update`) y `validar_sin_huerfanos`.

---

## 3. Qué TIENE ESTRICTAMENTE PROHIBIDO HACER
- ❌ PROHIBIDO lanzar `ValidationError` (400) cuando el fallo sea de autorización/permiso (usar `PermissionDenied` 403).

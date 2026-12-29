# Registro de Modificaciones: filters.py

### [2026-12-27 12:55] — Busqueda server-side, activo e include_id en catalogos
- **Zonas afectadas**: CatalogoFilter, AreaAdscripcionFilter, CodigoPostalFilter
- **Cambio realizado**: Herencia desde IncludeIdFilterSet y soporte de search y activo
- **Motivo**: Habilitar busqueda remota de catalogos e hidratacion SSOT sin parches en cliente
- **Estado**: 0 errores, gatekeeper PASS.

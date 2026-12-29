# Registro de Modificaciones: filters.py

### [2026-12-11 13:02] — Filtros codigo_postal y sector en AlcUbicacionComisionFilter
- **Zonas afectadas**: AlcUbicacionComisionFilter
- **Cambio realizado**: Agregados codigo_postal (ubicacion_catalogo__codigo_postal__icontains) y sector (NumberFilter)
- **Motivo**: Soportar filtros de Servicios y Personal en PC
- **Estado**: OK

### [2026-12-27 12:55] — Busqueda server-side en comisiones y catalogos de registros
- **Zonas afectadas**: VehiculoFilter, PersonalFilter, AlcUbicacionComisionFilter
- **Cambio realizado**: Reuso de Helpers.filters, adicion de search en AlcUbicacionComisionFilter/PersonalFilter/VehiculoFilter y filtro operativo_alcoholimetro
- **Motivo**: Erradicar filtrado en memoria y magic numbers del cliente
- **Estado**: 0 errores, gatekeeper PASS.

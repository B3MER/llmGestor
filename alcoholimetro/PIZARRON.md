# Pizarrón de Notas entre Agentes — `alcoholimetro` (`csa`)

Este pizarrón contiene avisos operativos vigentes y restricciones temporales. **Todo agente debe leerlo antes de intervenir cualquier archivo del proyecto.**

## Restricciones Vigentes (Inmutabilidad)

- **[ACTIVO — 2026-12-30] `backend/Catalogos/` (`appCatalogos`) INMUTABLE hasta nuevo aviso.**
  - Queda estrictamente prohibido crear, editar, refactorizar o eliminar archivos dentro de `backend/Catalogos/` hasta que el usuario revoque explícitamente esta nota.
  - Solo se permiten operaciones de lectura y consulta sobre esa app.

## Notas Recientes / Relevos

- **2026-12-30 — Primera tanda de limpieza aplicada (antes del bloqueo de `Catalogos`):**
  - `backend/Catalogos/filters.py`: eliminada `TipoUsoVehiculoFilter`, reemplazado `EnteroFilter` por `django_filters.NumberFilter`.
  - `backend/Catalogos/viewsets.py`: quitados import y `filterset_class = TipoUsoVehiculoFilter` en `TipoUsoVehiculoViewSet` (hereda `CatalogoFilter` de `CatalogoBaseViewSet`).
  - `backend/Helpers/filters.py`: eliminada `EnteroFilter` (y `from django import forms`), `include_id` pasado a `django_filters.NumberFilter`.
  - `backend/Catalogos/serializers.py`: eliminados `CatalogoBaseSerializerO`, `_crear_serializer_opcion` y los 26 `*SerializerO` (código muerto; `BaseReadSerializer.opcion_fields` + `OpcionField` cubren ese rol).
  - Conservados intactos `CatalogoTextoSerializer` y `CatalogoSoloLetrasSerializer` (base activa de 25 serializers CRUD).

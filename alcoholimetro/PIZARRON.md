# Pizarrón de Notas entre Agentes — `alcoholimetro` (`csa`)

Este pizarrón contiene avisos operativos vigentes y restricciones temporales. **Todo agente debe leerlo antes de intervenir cualquier archivo del proyecto.**

## Restricciones Vigentes (Inmutabilidad)

- **[ACTIVO — 2026-12-30] `backend/Catalogos/` (`appCatalogos`) INMUTABLE hasta nuevo aviso.**
  - Queda estrictamente prohibido crear, editar, refactorizar o eliminar archivos dentro de `backend/Catalogos/` hasta que el usuario revoque explícitamente esta nota.
  - Solo se permiten operaciones de lectura y consulta sobre esa app.
- **[ACTIVO — 2026-12-31] `android-frontend/` (archivos `.tsx`) DEPRECADO.**
  - El backend actúa como única fuente de verdad (`SSOT`); no mantener compatibilidad ni diseñar contratos alrededor de vistas `.tsx` deprecadas.

## Estándar Canónico de Serializers (Backend como SSOT)

- **Canonical DTO (`CURL`)**: un solo serializer para CRUD cuando no cambian los campos entre lectura, listado y escritura (ej. catálogos simples).
- **Shared Read Model (`RL`) + Write (`CU`)**: un único serializer para lectura y listado cuando ambos comparten la misma estructura (sin crear subclases `L` vacías ni que solo activen `flat_relations = True`).
- **Summary / Detail Read Model (`L` y `R`) + Write (`CU`)**: separar `L` y `R` (*Action-based Serializer Selection*) **únicamente** cuando el listado y el detalle requieran campos distintos (ej. `Personal`, `Vehiculo`, `Inventario`, `AlcPrueba`).
- **Entity Reference DTO (`OpcionField`)**: toda relación `ForeignKey` en lectura se expone como `{ "id", "descripcion" }` usando `descripcion_opcion`, sin duplicar campos `*_id` ni crear clases `*SerializerO`.

## Notas Recientes / Relevos

- **2026-12-30 — Primera tanda de limpieza aplicada (antes del bloqueo de `Catalogos`):**
  - `backend/Catalogos/filters.py`: eliminada `TipoUsoVehiculoFilter`, reemplazado `EnteroFilter` por `django_filters.NumberFilter`.
  - `backend/Catalogos/viewsets.py`: quitados import y `filterset_class = TipoUsoVehiculoFilter` en `TipoUsoVehiculoViewSet` (hereda `CatalogoFilter` de `CatalogoBaseViewSet`).
  - `backend/Helpers/filters.py`: eliminada `EnteroFilter` (y `from django import forms`), `include_id` pasado a `django_filters.NumberFilter`.
  - `backend/Catalogos/serializers.py`: eliminados `CatalogoBaseSerializerO`, `_crear_serializer_opcion` y los 26 `*SerializerO` (código muerto; `BaseReadSerializer.opcion_fields` + `OpcionField` cubren ese rol).
  - Conservados intactos `CatalogoTextoSerializer` y `CatalogoSoloLetrasSerializer` (base activa de 25 serializers CRUD).

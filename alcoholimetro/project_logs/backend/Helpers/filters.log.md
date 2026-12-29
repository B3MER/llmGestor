# Registro de Modificaciones: filters.py

### [2026-12-27 12:55] — Base transversal de filtrado search e include_id
- **Zonas afectadas**: EnteroFilter, filtrar_busqueda_palabras, aplicar_include_id, IncludeIdFilterSet
- **Cambio realizado**: Creacion de utilidades compartidas para busqueda por palabras e inclusion determinista de opcion seleccionada (include_id)
- **Motivo**: Centralizar DRY entre Catalogos y Registros y erradicar mergeCurrentOption del frontend
- **Estado**: 0 errores, gatekeeper PASS.

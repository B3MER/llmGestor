# Plano Genérico: `list/`

## 1. Triggers de Carga
- **Archivos**: `components/list/*`
- **Intención**: `list, datatable, table, row, pagination, tabla, paginacion`

## 2. El Patrón Dorado (Golden Path)

### 2.1. `DataCollection` (Reemplazo unificado de `DataTable` / `DataTable.web`)
- **Responsabilidad Única:** Presentar colecciones tabulares de forma adaptativa y eficiente en memoria.
- **Comportamiento Responsive Adaptativo:**
  - En `compact`: Renderiza una lista vertical de tarjetas/filas clave-valor (`Row`) para evitar scroll horizontal forzado.
  - En `medium` / `expanded`: Renderiza tabla con encabezados fijos y scroll horizontal controlado si excede el ancho.
  - **Prohibido:** Retornar `null` silenciosamente en alguna plataforma.
- **Presupuesto de Recursos:**
  - Uso obligatorio de **virtualización** (o ventana paginada acotada) para colecciones grandes; prohibido `.map()` directo sin límite.
  - Memoización de filas y extractores de clave estables.

### 2.2. `KeyValueList` y `Row` (`Table` / `Row`)
- **`Row`:** Fila pura `etiqueta -> valor` (o slot `Badge`/contenido personalizado) con divisor opcional. El formateo de valores por defecto entra por función inyectada, sin acoplarse a helpers de un dominio específico.
- **`KeyValueList` (`Table`):** Contenedor agrupador de filas con cabecera opcional. Cualquier indicador de estado colaborativo (ej. *"Editando"*) o acción entra mediante un slot genérico (`headerBadge` / `headerAction`), nunca hardcoded.

### 2.3. `Pagination`
- **Responsabilidad Única:** Navegar entre páginas de resultados y emitir cambios de página o tamaño de página.
- **Desacoplamiento:** No depende de `Card` ni de componentes pesados de formulario (`SelectInput`); usa contenedores ligeros y selector nativo de tamaño de página.
- **Determinismo:** Se oculta automáticamente cuando `totalPages <= 1`, y recibe todas sus etiquetas por diccionario i18n.

## 3. Anti-Patrones Prohibidos
- ❌ **PROHIBIDO** dejar implementaciones stub (`return null`) en una plataforma mientras otra sí renderiza.
- ❌ **PROHIBIDO** incrustar lógica de edición colaborativa o textos de dominio dentro de `Table`.
- ❌ **PROHIBIDO** renderizar listas extensas sin virtualización o memoización de filas.

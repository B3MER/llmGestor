# Plano Genérico: `layout/`

## 1. Triggers de Carga
- **Archivos**: `components/layout/*`
- **Intención**: `layout, card, cardgrid, icon, sheet, modal, image, infocard, pills, badge, alert, empty, title`

## 2. El Patrón Dorado (Golden Path)

### 2.1. Refactorización SRP de Contenedores y Grillas
- **`Card` (Superficie Pura):**
  - **Responsabilidad Única:** Envolver contenido con superficie, borde, radio y relleno semántico.
  - **Composición:** Solo acepta slots pasivos (`header`, `body`, `footer`) y activación opcional (`onPress`).
  - **Qué se extrae de `Card`:**
    - Gestos de deslizamiento (`SwipeableCardWrapper`) → plano opcional **`SwipeableContainer`** (decorador que envuelve cualquier tarjeta).
    - Distribución interna en columnas (`cols`) → delegado a **`ResponsiveGrid`**.
    - Botones hardcoded de pie web (`"Ver detalle"`) → eliminados; el consumidor inyecta acciones en `footer` si las necesita.
- **`ResponsiveGrid` (Reemplazo de `CardGrid`):**
  - **Responsabilidad Única:** Distribuir elementos hijos en columnas adaptativas según el ancho del viewport (`compact`: 1 col, `medium`: 2 cols, `expanded`: 3+ cols).
  - **Regla Universal:** Nunca desactivar el grid por sistema operativo (`if (OS !== 'web')`); siempre calcular columnas por *breakpoint* de ancho disponible.
- **`InfoCard` (Tarjeta KPI):**
  - Compone sobre `Card` base con jerarquía tipográfica (`title`, `value`, `icon` opcional). No fuerza expansión `flex-1` en su raíz ni deduce colores inspeccionando strings (`includes('bg-')`).

### 2.2. `Icon` (Plano Opcional Condicionado al Entorno)
- **Evaluación de Consenso:**
  - En toolkits con herencia automática de color (`currentColor` / CSS estándar), **este plano se omite** y se usa el icono nativo directamente.
  - Solo se instancia cuando la librería de iconos exige pasar un color resuelto explícitamente. En ese caso, recibe el token de color ya resuelto por el adaptador de tema, **sin** conectarse a stores globales ni mantener cachés `Map` globales sin límite.

### 2.3. Overlays, Medios y Primitivas Menores
- **`OverlayModal` (Reemplazo de `Sheet` / `Sheet.web`):**
  - Un único contrato adaptativo por viewport: hoja inferior deslizable en `compact`, diálogo centrado en `medium`/`expanded`.
  - Desacoplado de stores globales de alertas/pills y de skeletons específicos (recibe estado `loading` genérico o slot `loadingFallback`).
- **`Image` y `ImagePreviewModal` (Opcional):**
  - `Image`: Renderiza imagen con estado de carga y *fallback* determinista ante error.
  - `ImagePreviewModal`: Plano separado y opcional para vista ampliada (*lightbox*), nunca mezclado dentro de la primitiva `Image`.
- **`Pills` (Selector Segmentado Puro):**
  - Comparación estricta por identificador (`id`), aceptando `0` y `""` como valores válidos. Sin lógica de formularios (`edit` fallback).
- **`Toast` / `ConfirmDialog` (`AlertaPill` / `Alert`):**
  - Vistas puras desacopladas de los gestores de cola globales (`usePillStore` / `useAlertStore`); reciben mensaje, severidad y acciones por contrato.
- **`Badge`, `Empty`, `Title`:**
  - Primitivas puras de presentación. `Badge` tipa estrictamente su icono sin casts `any`; `Empty` y `Title` reciben textos inyectables sin literales fijos.

## 3. Anti-Patrones Prohibidos
- ❌ **PROHIBIDO** concentrar superficie, grid, scroll, gestos *PanResponder* y footers de dominio en un solo `Card`.
- ❌ **PROHIBIDO** anular layouts responsivos según el sistema operativo (`Platform.OS`).
- ❌ **PROHIBIDO** acoplar `Icon` a stores globales o parsers manuales de strings CSS.
- ❌ **PROHIBIDO** tratar `0` como valor vacío en selectores (`Pills`).

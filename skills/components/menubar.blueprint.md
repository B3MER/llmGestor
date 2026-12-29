# Plano Genérico: `menubar/` (Estandarización de `sidebar/`)

## 1. Triggers de Carga
- **Archivos**: `components/menubar/*`, `components/sidebar/*`
- **Intención**: `menubar, sidebar, bottombar, navegacion, menu`

## 2. El Patrón Dorado (Golden Path)

### 2.1. Estructura Canónica de 3 Archivos
La carpeta de navegación principal se estandariza como **`menubar/`** con una arquitectura de orquestador + 2 vistas adaptativas:
1. **`bar.<ext>` (Orquestador Responsive):**
   - Evalúa exclusivamente el *breakpoint* del viewport actual (nunca el sistema operativo):
     - Viewport `compact` → delega en **`bottombar.<ext>`**.
     - Viewport `medium` / `expanded` → delega en **`sidebar.<ext>`**.
2. **`bottombar.<ext>` (Barra Inferior Adaptativa):**
   - Muestra un subconjunto acotado de destinos prioritarios (ej. máximo 4–5 accesos directos) y un botón genérico de desbordamiento (*"Más"*) que abre un panel/grid con el resto de ítems.
3. **`sidebar.<ext>` (Barra Lateral Colapsable):**
   - Soporta estado expandido/colapsado, cabecera superior alineada a la misma altura que `Header` (`h-14` / `56px`), agrupación por secciones declaradas externamente e ítem anclado al pie (ej. configuración).

### 2.2. Contrato Único Compartido
Tanto `bottombar` como `sidebar` implementan exactamente la misma interfaz de entrada:
- `items`: Lista tipada de destinos (`id`, `label`, `icon`, `section?`, `priority?`).
- `activeId`: Identificador de la ruta activa.
- `onNavigate(id)`: Callback único de navegación.
- `brandSlot?` / `footerSlot?`: Slots opcionales inyectados por la aplicación.

### 2.3. Eficiencia de Renderizado
- El estado de *hover* o *focus* vive encapsulado en cada ítem individual (`MenuItem`), evitando re-renderizar toda la barra lateral en cada movimiento del puntero.

## 3. Anti-Patrones Prohibidos
- ❌ **PROHIBIDO** hardcodear secciones, nombres de rutas o logos de una aplicación específica dentro de `menubar/`.
- ❌ **PROHIBIDO** tener contratos divergentes entre la barra móvil y la barra de escritorio (ninguna ruta válida debe ser ignorada silenciosamente).
- ❌ **PROHIBIDO** almacenar `hoveredId` en el contenedor raíz de la barra provocando re-renders globales.

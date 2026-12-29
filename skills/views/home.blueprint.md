# Plano Genérico de Vista: `Home`

## 1. Triggers de Carga
- **Archivos**: `views/Home*`, `pages/Home*`
- **Intención**: `home, inicio, bienvenida, dashboard inicial`

## 2. El Patrón Dorado (Golden Path)
- **Responsabilidad Única:** Presentar identidad del sistema y resumen/accesos rápidos sin lógica de negocio pesada.
- **Composición Exclusiva con `@/components` (según `ui_ux_layout_agent.blueprint.md`):**
  - Raíz compacta (`w-full p-3 sm:p-4`, `gap-4`, sin `min-h-dvh` ni padding duplicado dentro de `Card`).
  - Contenedor principal con `Card`:
    - En `compact`: columna vertical (`Title` + `Image` con *fallback*).
    - En `medium` / `expanded`: dos columnas equilibradas dentro de `Card` (izquierda: jerarquía tipográfica + acciones; derecha: `Image`).
  - Bloque inferior opcional con `ResponsiveGrid` (`1` col en `compact`, `3` cols en `expanded`) de `InfoCard`s no redundantes y accionables (ej. estado operativo, manual de uso, acceso rápido a estación/configuración).
- **Controlador / Presenter:**
  - Lee datos de identidad/resumen desde adaptador o configuración.
  - Si fallan métricas opcionales, notifica con `Toast`/`Empty` sin bloquear la vista ni la navegación.

## 3. Anti-Patrones Prohibidos
- ❌ **PROHIBIDO** consultar APIs pesadas de catálogos o incrustar formularios complejos en `Home`.
- ❌ **PROHIBIDO** usar colores hardcoded o rutas relativas profundas en lugar de `@/components`.

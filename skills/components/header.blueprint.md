# Plano Genérico: `header/`

## 1. Triggers de Carga
- **Archivos**: `components/header/*`
- **Intención**: `header, barra superior, topbar, encabezado`

## 2. El Patrón Dorado (Golden Path)
- **Responsabilidad Única:** Contenedor estructural superior que organiza identidad, contexto y acciones rápidas sin conocer reglas de negocio ni stores globales.
- **Composición por Slots (3 zonas):**
  - `start`: Acción principal izquierda (ej. navegación atrás, botón de menú en `compact` o alternador de tema inyectado).
  - `center`: Título o contenido contextual flexible.
  - `end`: Acciones de usuario/estado (ej. avatar con indicador de estado, notificaciones) recibidas por contrato.
- **Responsive Adaptativo:**
  - Respeta márgenes seguros del dispositivo (*safe-area*) de forma transparente.
  - Mantiene una altura superior fija y homologada (`h-14` / `56px`) con la cabecera del `Sidebar` (`menubar/`) para alinear exactamente la línea divisoria inferior, ajustando únicamente el padding horizontal según *breakpoint* (`compact` vs `medium`/`expanded`).

## 3. Anti-Patrones Prohibidos
- ❌ **PROHIBIDO** importar stores globales de sesión, usuario o tema directamente dentro de `Header`.
- ❌ **PROHIBIDO** hardcodear rutas de navegación o textos de negocio dentro del encabezado.

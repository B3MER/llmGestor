# Plano del Agente UI/UX: Criterio Espacial, Ritmo y Composición

## 1. Triggers de Carga
- **Archivos**: `views/**/*`, `components/**/*`, `skills/views/*.blueprint.md`
- **Intención**: `ui, ux, layout, padding, espaciado, card, renglon, distribucion, vista`

## 2. Reglas Espaciales (Cero Padding Inflado)
1. **Regla de Vista Hija (Dentro del Cascarón `App.vue`):**
   - Prohibido usar `min-h-dvh` o `min-h-screen` en vistas renderizadas dentro de `<RouterView />` (el cascarón ya controla el alto completo).
   - Padding máximo del contenedor raíz de vista: `p-3` en `compact`, `p-4` en `medium`/`expanded`. Prohibido `p-6`, `p-8` o `p-12` en la raíz de vistas.
   - Ancho fluido completo (`w-full`) en el área de trabajo; prohibido limitar vistas operativas con `max-w-5xl`/`max-w-6xl` + `mx-auto` que dejen márgenes laterales muertos en pantallas de escritorio.
   - Prohibido apilar padding de vista + padding interno duplicado dentro del contenido de un `Card` que ya tiene `padded`.
2. **Escala de Ritmo Vertical y Grillas:**
   - Entre bloques principales de una vista (`Title`, `ResponsiveGrid`, `Card`): `gap-4` (`16px`).
   - Entre columnas de `ResponsiveGrid`: `gap-3` (`12px`) en `compact`, `gap-4` (`16px`) en `medium`/`expanded`.
   - Dentro de formularios o secciones internas de `Card`: `gap-3` (`12px`).

## 3. Matriz de Decisión de Primitivas (Qué Usar y Dónde)
- **`Title`:** Siempre alineado a la izquierda en la parte superior de la vista, con acciones primarias (`Button`) a la derecha. Nunca flotando aislado ni con márgenes excesivos.
- **`Card`:** Únicamente para agrupar un bloque lógico con identidad propia (formulario, hero de bienvenida, panel de resumen). Máximo 1 nivel de profundidad (prohibido `Card` dentro de `Card`).
- **`InfoCard`:** Exclusivamente para **KPIs breves o accesos directos accionables** (máximo 3 por fila en `expanded`, 1 por fila en `compact`). Prohibido usarlos para mostrar información redundante con el encabezado o párrafos largos.
- **`KeyValueList` + `Row`:** Obligatorio para datos de solo lectura en pares etiqueta-valor (perfil de usuario, detalles técnicos, bitácora). Nunca sustituir por `InfoCard`s amontonados.
- **`FieldShell` (Formularios):** Máximo 2 columnas en `medium`/`expanded`, 1 columna en `compact`, con orden lógico de captura (preferencias simples arriba/izquierda, campos validados agrupados por afinidad).
- **`Toast` (Notificación Flotante):** Debe montarse en capa superior flotante (`fixed z-50` + portal/teleport al nodo raíz), anclado arriba a la derecha (`top-4 right-4`) en `medium`/`expanded` y arriba centrado en `compact`, con auto-cierre y limpieza determinista del temporizador; prohibido renderizarlo en el flujo normal causando *layout-shift*.
- **Jerarquía Cromática (`primary` / `secondary`):** Reservar `primary` y `secondary` estrictamente para elementos accionables, navegación activa o elementos consultables; no usarlos en badges o indicadores puramente pasivos.

## 4. Anti-Patrones Prohibidos
- ❌ **PROHIBIDO** dejar espacios muertos enormes entre `Header` y contenido por combinar `min-h-dvh`, `justify-center` y `p-6`/`p-12`.
- ❌ **PROHIBIDO** amontonar `InfoCard`s con texto redundante que repite el título de la vista.
- ❌ **PROHIBIDO** crear filas o tarjetas manuales cuando ya existen `Row`, `KeyValueList` o `Card`.

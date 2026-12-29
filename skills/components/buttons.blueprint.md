# Plano Genérico: `buttons/`

## 1. Triggers de Carga
- **Archivos**: `components/buttons/*`
- **Intención**: `button, switch, toggle, boton, interruptor, action menu`

## 2. El Patrón Dorado (Golden Path)

### 2.1. `Button` (Primitiva Interactiva Simple)
- **Responsabilidad Única:** Ejecutar una acción al ser activado y comunicar su estado visual (`idle`, `hover`, `focused`, `loading`, `disabled`).
- **Composición Visual:**
  - Contenedor interactivo nativo (`button` / `Pressable` / widget nativo) con rol `button` y etiqueta accesible.
  - Slot opcional izquierdo/derecho para icono (usando el plano `Icon` solo si el proyecto lo requiere) + texto con peso tipográfico legible.
  - Indicador de carga que bloquea re-envíos mientras está activo.
- **Variantes Semánticas:** Definidas por tabla de tokens (`primary`, `secondary`, `ghost`, `destructive`), nunca por parseo de strings de clases CSS.
- **Separación de Menú Flotante:** Si se requiere un botón que despliega opciones flotantes, se extrae al plano **`ActionMenu`** (compuesto por `Button` + `Overlay`), nunca incrustado dentro de `Button`.

### 2.2. `Switch` (Interruptor Booleano)
- **Responsabilidad Única:** Alternar un estado binario controlado (`true` / `false`).
- **Lógica (POO KISS):**
  - Estado **estrictamente controlado** por el consumidor (prohibido duplicar `value` en estado local).
  - Un único evento de cambio `onChange(nuevoValor)` (sin doble callback `onClick` + `onChange`).
  - Si existe modo invertido visual, solo invierte la representación, nunca congela el cálculo del siguiente estado.
- **Composición Visual:**
  - Pista + indicador deslizante con rol nativo `switch` y estado `checked`/`disabled`.
  - Colores vinculados exclusivamente a tokens semánticos (`active`, `inactive`, `thumb`).

## 3. Anti-Patrones Prohibidos
- ❌ **PROHIBIDO** convertir `Button` en un monolito con overlays a pantalla completa y animaciones sin limpieza al desmontar.
- ❌ **PROHIBIDO** parsear strings de estilos en cada render (`className.split(' ')`) para deducir bordes o márgenes.
- ❌ **PROHIBIDO** usar colores literales (`green-500`, `gray-300`) en lugar de tokens del tema.

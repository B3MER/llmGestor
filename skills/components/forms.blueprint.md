# Plano Genérico: `forms/`

## 1. Triggers de Carga
- **Archivos**: `components/forms/*`
- **Intención**: `input, textinput, textarea, select, combobox, dateinput, checkbox, mediainput, formulario`

## 2. El Patrón Dorado (Golden Path)

### 2.1. `FieldShell` (Contenedor Estructural Único — DRY)
Todos los campos de formulario comparten una única anatomía en 3 bloques verticales:
1. **Bloque Superior (`Label` opcional):**
   - Texto en tamaño pequeño (`sm`) y peso destacado (`medium`/`semibold`/`bold` según jerarquía tipográfica del sistema) encima del campo.
   - Indicador de obligatoriedad (`*`) en línea con token de error si `required` es verdadero.
2. **Bloque Central (`Control Box`):**
   - Fila horizontal alineada al centro con el borde único estandarizado del Plano Builder (reposo, *hover*, *focus*, *error*, *disabled*).
   - **Slot Izquierdo (`icon` opcional):** Propiedad estandarizada siempre como **`icon`** (prohibido `leftIcon`), sincronizada con el token de color del estado actual.
   - **Primitiva Nativa del Lenguaje:** Ocupa el espacio flexible restante, sin bordes propios que compitan con el contenedor.
   - **Slot Derecho (Acción contextual condicional):** Ej. alternar visibilidad en contraseñas o indicador de despliegue en selectores.
3. **Bloque Inferior (`Footer` condicional):**
   - Solo se renderiza si existe un mensaje de error o un límite de longitud definido.
   - Distribución **`space-between`** en una sola fila:
     - **Izquierda (Error):** Texto extra pequeño (`xs`) con token semántico de error.
     - **Derecha (Contador opcional):** Texto extra pequeño (`xs`) atenuado (`actual / límite`), visible **únicamente** cuando existe restricción de longitud.

### 2.2. Tubería Lógica POO (DRY + KISS)
La lógica de todo campo se desacopla de la vista en una cadena determinista de 3 etapas:
1. **Etapa A — Normalización y Saneo:** Recibe el valor crudo del control nativo, aplica restricciones declaradas (longitud máxima, transformación de caso, formato numérico/fecha) y emite un valor canónico tipado.
2. **Etapa B — Guardián de Transición (Gate):** Impide propagar eventos si el campo está deshabilitado o si el valor infringe una regla de entrada declarada.
3. **Etapa C — Vigilante de Estado y Ciclo de Vida:** Observa foco, *hover*, visibilidad de secreto y errores; calcula atributos derivados (`hasFooter`, `charCount`, `effectivePlaceholder`) y entrega un único estado visual resuelto.

### 2.3. Especializaciones sobre `FieldShell`
- **`TextInput` / `TextArea`:** Primitiva nativa de texto simple o multilínea conectada a la tubería lógica. Contrato de error único (`string` o lista normalizada a un único mensaje antes de entrar a la vista).
- **`Select` / `Combobox`:** Comparten un mismo `OptionSelectorController` (resolución por ID estricto aceptando `0` y `""`, filtrado opcional en `Combobox`). El despliegue usa **Overlay Adaptativo**: hoja inferior en `compact`, popover anclado con seguimiento de scroll/resize en `medium`/`expanded`.
- **`DateInput`:** Primitiva nativa de fecha/hora que siempre normaliza su salida a un único formato estándar (ISO-8601), eliminando divergencias entre móvil y escritorio y sin timers huérfanos.
- **`CheckBox`:** Primitiva booleana nativa con soporte uniforme de `label`, `required` y `error` en todas sus variantes (incluyendo *pills*).
- **`MediaInput`:** Separa `MediaService` (solicitud de permisos con retorno explícito de error si se deniega + optimización de archivo) de `MediaPickerView` (disparo y previsualización).

## 3. Anti-Patrones Prohibidos
- ❌ **PROHIBIDO** duplicar el marcado de `Label`, `Control Box` y `Footer` en cada componente de formulario.
- ❌ **PROHIBIDO** silenciar rechazos de permisos (`if (!granted) return;`) sin notificar estado de error.
- ❌ **PROHIBIDO** usar `setTimeout` sin limpieza o `require` dinámicos de DOM en portales.
- ❌ **PROHIBIDO** emitir formatos de fecha distintos según la plataforma.

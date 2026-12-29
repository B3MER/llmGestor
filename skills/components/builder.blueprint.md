# Plano Builder Universal de Componentes

## 1. Triggers de Carga
- **Archivos**: `skills/components/*.blueprint.md`, `components/**/*`
- **Intención**: `builder, orquestar componente, crear componente, refactorizar componente`

## 2. El Patrón Dorado (Golden Path)
El Builder orquesta la construcción de cualquier componente en cualquier lenguaje (Rust, C++, TypeScript, etc.) mediante 4 capas obligatorias:

### Capa 1 — Adaptador de Tema y Estados (Sin Overfitting)
- El proyecto destino debe proveer un diccionario único de tokens semánticos; el plano **exige elegir un único estándar** por estado a partir de la paleta disponible:
  - `idleBorder` / `hoverBorder` / `focusBorder` / `errorBorder` / `disabledOpacity`
  - `surface` / `foreground` / `mutedForeground` / `accent`
- **Regla de Estabilidad:** Un mismo estado (ej. *focus* o *hover*) debe usar exactamente el mismo token en todos los controles interactivos del proyecto.
- **Uso Estricto de `primary` y `secondary`:** Quedan reservados exclusivamente para acciones principales, navegación activa o elementos consultables/interactivos; para etiquetas pasivas o estados informativos se usan tokens neutros o semánticos (`muted`, `info`, `agree`, `decline`).

### Capa 2 — Adaptador Responsive (Por Viewport, nunca por OS)
- Prohibido ramificar por sistema operativo o plataforma (`if Android` / `if Web`).
- Toda adaptación visual responde exclusivamente a rangos de ancho disponible (*breakpoints*):
  - `compact`: ancho reducido (ej. teléfonos / paneles estrechos).
  - `medium`: ancho intermedio (ej. tabletas / ventanas divididas).
  - `expanded`: ancho amplio (ej. escritorio).

### Capa 3 — Separación Vista vs. Controlador Lógico (POO DRY + KISS)
- **Controlador Lógico (Puro):** Encapsula validación, transformación, saneo de entrada, cálculo de propiedades derivadas y máquina de estados. No dibuja ni conoce primitivas gráficas.
- **Vista Pura:** Consume únicamente el **Estado Resuelto** del controlador y delega en **primitivas nativas del lenguaje/toolkit** (nunca reimplementar `<input>`, `<select>`, `<button>`, etc. desde cero).

### Capa 4 — Presupuesto de Recursos Mínimos
- Memoización en ítems de lista y componentes puros.
- Cero creación de objetos de estilo o closures anónimos dentro de ciclos de renderizado.
- Un único driver compartido para animaciones repetitivas (skeletons/pulsos) y respeto obligatorio a la preferencia de movimiento reducido.
- Cero textos de interfaz hardcoded (toda etiqueta/mensaje por defecto debe ser inyectable para i18n).

### Capa 5 — Estandarización de Contrato y Formato (Prettier + Nomenclatura)
- **Propiedad de Icono Único:** El icono principal (ubicado a la izquierda por defecto) se estandariza siempre como **`icon`** (prohibido usar `leftIcon`).
- **Cero Comentarios y Cero Fallbacks Ciegos:** Código autodocumentado por nomenclatura semántica y contratos explícitos; valores falsy válidos (`0`, `""`, `false`) se comparan estrictamente.
- **Desacoplamiento de Catálogos:** Datos de navegación e i18n se inyectan desde módulos `config/` externos, nunca hardcoded en vistas o componentes base.
- **Formateo Obligatorio (Prettier Estándar):** Todo archivo generado en JS/TS/Vue/React debe pasar por la configuración estándar del proyecto (`printWidth: 100`, `tabWidth: 4`, `singleQuote: true`, `bracketSameLine: true`, `trailingComma: 'es5'` y ordenamiento de clases Tailwind) antes de darse por terminado.

## 3. Anti-Patrones Prohibidos
- ❌ **PROHIBIDO** mezclar lógica de negocio, llamadas a stores globales o peticiones de red dentro de componentes visuales base.
- ❌ **PROHIBIDO** hardcodear colores hexadecimales o clases literales fuera del adaptador de tema.
- ❌ **PROHIBIDO** duplicar código entre variantes de pantalla; las diferencias deben resolverse por tokens o *breakpoints*.

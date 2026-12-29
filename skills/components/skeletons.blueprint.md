# Plano Genérico: `skeletons/`

## 1. Triggers de Carga
- **Archivos**: `components/skeletons/*`
- **Intención**: `skeleton, cardskeleton, listskeleton, cargando, placeholder`

## 2. El Patrón Dorado (Golden Path)

### 2.1. Presupuesto de Recursos Mínimos (Prioridad Crítica)
- **Driver Único por Contexto:** Todos los nodos `Skeleton` visibles comparten un único reloj/animación de pulso por árbol de renderizado (mediante contexto o suscriptor con limpieza determinista al desmontar, evitando estado global mutable sin aislamiento en SSR/multi-ventana).
- **Respeto a `reduced-motion`:** Si el sistema tiene activada la preferencia de movimiento reducido o modo de ahorro, el skeleton se renderiza estático (**0% uso de CPU/GPU en animaciones**).
- **Acotamiento por Viewport:** El número de repeticiones (`count`) debe acotarse al máximo de elementos visibles en el viewport actual; nunca renderizar decenas de placeholders fuera de pantalla.

### 2.2. Composición Modular
- **`Skeleton` (Primitiva Base):** Bloque rectangular/circular con dimensiones, radio tipado estrictamente y suscripción al driver único.
- **`CardSkeleton` / `ListSkeleton` (Compuestos Ligeros):** Estructuras predefinidas que componen primitivas `Skeleton` con árbol mínimo de nodos y memoización estricta.

## 3. Anti-Patrones Prohibidos
- ❌ **PROHIBIDO** instanciar un loop de animación o `setInterval` independiente por cada bloque `Skeleton`.
- ❌ **PROHIBIDO** animar esqueletos cuando el usuario o sistema solicita movimiento reducido.
- ❌ **PROHIBIDO** renderizar más placeholders de los que caben en el área visible inicial.

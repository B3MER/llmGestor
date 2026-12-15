# Skill: Optimización de Rendimiento y Memoria en React Native / Expo (`react_native_optimization`)

## 1. Triggers de Carga
- Intención: `optimización`, `rendimiento`, `RAM`, `bajos recursos`, `animaciones`, `NativeWind`, `FlatList`, `lento`, `tirones`.
- Alcance: `android-frontend/` (`tailwind.config.js`, `components/*`, `App/router/*`, `App/service/*`, `App/view/*`).

---

## 2. Protocolo de Optimización

### A. Estilos y Tailwind / NativeWind
1. **Evitar `safelist` con regex combinatorias masivas** en `tailwind.config.js`: fuerzan miles de clases CSS innecesarias en el runtime de NativeWind.
2. **Eliminar rutas inexistentes en `content`** (ej. `./src/**` si no existe) y compactar tokens repetidos con helpers puros (`hslVar`, `colorPair`).
3. **Cero generación dinámica de clases** (`.replace('border-l-', 'bg-')`, ``bg-${...}``): usar clases estáticas literales en componentes.
4. **Reducir `shadow-*` en tarjetas dentro de `FlatList`**: preferir `border border-border` en Android de gama baja para evitar pases de elevación/sombra por cada celda reciclada.

### B. Animaciones y Navegación
1. **Animaciones 100% en hilo nativo (`useNativeDriver: true`):**
   - En hojas/modales (`Sheet`), animar `transform: [{ translateY }]` con altura fija por `size` en lugar de animar `height` (`useNativeDriver: false`), evitando recálculos de layout en cada frame.
   - En menús (`Sidebar`), animar el contenedor con `translateY` + `opacity` en un único `Animated.parallel` en lugar de decenas de `Animated.Value` + `Animated.stagger`.
2. **Congelar pestañas inactivas:** usar `freezeOnBlur: true` en `Tab.Navigator` (React Navigation v7) para evitar re-renders en segundo plano sin destruir el estado montado (no desmontar tabs al salir si eso introduce micro-cortes al volver).

### C. Renderizado, Listas y Formularios
1. **Virtualización obligatoria:** usar `FlatList` (`removeClippedSubviews={Platform.OS === 'android'}`, `windowSize={5}`, `maxToRenderPerBatch`, `initialNumToRender`) en listados y selectores/dropdowns; evitar `ScrollView` + `.map()` para listas de datos.
2. **Estabilidad referencial (`memo`, `useMemo`, `useCallback`):**
   - Envolver componentes reutilizables, tarjetas, hojas y headers en `memo()`.
   - Memoizar `ListHeaderComponent`, `stats` y configuraciones de filtros con `useMemo`, y handlers pasados a ítems con `useCallback` (evitando arrow functions inline en `renderItem`).
3. **Montaje condicional de modales pesados:** renderizar formularios/sheets solo cuando están abiertos (`visible && <Form ... />`) para no retener instancias de `react-hook-form`, `zod` y observadores de `useQuery` en RAM mientras están cerrados.
4. **Eliminar código muerto y modales duplicados** heredados en pantallas iniciales.

### D. Memoria (RAM) y Medición Real
1. **Imágenes (`expo-image`):** usar `cachePolicy="disk"` y `recyclingKey={resolvedUri ?? undefined}` en listas para no retener bitmaps decodificados en RAM ni sufrir parpadeos al reciclar celdas.
2. **Caché de red (`QueryClient`):** configurar `gcTime` acotado (ej. `2 min` para listas/detalles, `24 h` para catálogos estáticos) y `queryClient.clear()` al cerrar sesión.
3. **Dependencias limpias:** retirar librerías sin uso en `package.json`.
4. **Medición real:** medir RAM **exclusivamente en Release APK** (`adb shell dumpsys meminfo <package>` → `TOTAL PSS`), nunca en Debug / `Performance monitor` (Metro + Fast Refresh inflan el proceso a 600 MB–1 GB).

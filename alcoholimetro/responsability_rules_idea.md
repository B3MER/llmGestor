# Estándar Canónico de Responsabilidades — Alcoholímetro (`android-frontend`)

Este documento constituye la **norma de arquitectura ideal e inmutable** para todo componente en `android-frontend`. Cualquier agente o desarrollador debe regirse estrictamente por esta taxonomía.

---

## 1. Taxonomía y Límites Anatómicos de Componentes

Todo archivo en el proyecto debe encajar obligatoriamente en una de las siguientes 6 categorías según su sufijo:

```mermaid
flowchart TD
    A["*Inicial.tsx (Smart Container)"] -->|"Pasa datos y callbacks"| B["*Header.tsx (Barra de Control)"]
    A -->|"Pasa listas"| C["*Cards.tsx (Virtualizador de Lista)"]
    C -->|"Renderiza items"| D["*Card.tsx (Dumb Component)"]
    A -->|"Abre modal con estado"| E["*Form.tsx (Mutation Leaf)"]
    A -->|"Abre modal de lectura"| F["*Info.tsx (Vista de Detalle)"]
```

### 1. `*Inicial.tsx` (Smart Container)
* **Propósito**: Es el orquestador principal de la pantalla o pestaña de navegación.
* **Qué HACE**:
  - Suscribe consultas principales con `useQuery` (`enabled: isFocused`).
  - Escucha eventos WebSocket (`registrosService.onResource`).
  - Gestiona modales visibles (`comisionVisible`, `personalVisible`, etc.).
  - Mantiene IDs seleccionados para edición (`editId`).
* **Qué TIENE PROHIBIDO HACER**:
  - ❌ PROHIBIDO renderizar campos de formulario (`<TextInput>`, `<SelectInput>`) directamente en su cuerpo.
  - ❌ PROHIBIDO escribir lógica de mutaciones complejas (las mutaciones residen en los `*Form`).

### 2. `*Cards.tsx` (List Virtualizer / Layout)
* **Propósito**: Encapsula el contenedor de lista (`FlatList`) y la barra de filtros rápidos.
* **Qué HACE**:
  - Recibe el arreglo plano de datos ya procesado desde `*Inicial`.
  - Configura `FlatList` con optimizaciones para gama baja (`removeClippedSubviews`, `initialNumToRender: 10`, `maxToRenderPerBatch: 10`, `windowSize: 5`).
  - Renderiza `ListEmptyComponent` usando `<Empty />`.
* **Qué TIENE PROHIBIDO HACER**:
  - ❌ PROHIBIDO hacer peticiones de red (`useQuery`, `useMutation`, `axios`).
  - ❌ PROHIBIDO mutar el store de Zustand.
  - ❌ PROHIBIDO renderizar el contenido interno detallado de la tarjeta (debe delegarlo a `*Card.tsx`).

### 3. `*Card.tsx` (Dumb Component / Presentational)
* **Propósito**: Representación gráfica pura de una tarjeta individual.
* **Qué HACE**:
  - Es un componente puro envuelto en `React.memo`.
  - Recibe únicamente `item`, `onPress`, `onEdit`, `onDelete`.
  - Emite eventos al usuario mediante los callbacks recibidos.
* **Qué TIENE PROHIBIDO HACER**:
  - ❌ PROHIBIDO realizar llamadas a la API o WebSocket.
  - ❌ PROHIBIDO alterar estado global o abrir modales por su cuenta.
  - ❌ PROHIBIDO desaparecer botones en registros inactivos (debe disparar la alerta informativa contextual según rol).

### 4. `*Header.tsx` (Action & Status Bar)
* **Propósito**: Barra superior de control del módulo.
* **Qué HACE**:
  - Muestra badges de estado de jornada y turno activo.
  - Contiene botones de acción global (Iniciar jornada, Finalizar jornada, Cambiar punto).
  - Ejecuta validaciones de alto nivel como `esServicioIncompleto`.
* **Qué TIENE PROHIBIDO HACER**:
  - ❌ PROHIBIDO renderizar listas o tarjetas de elementos.

### 5. `*Form.tsx` (Mutation Leaf)
* **Propósito**: Formulario modal autónomo para creación (`POST`) o edición (`PATCH`).
* **Qué HACE**:
  - Configura `useForm` con `zodResolver(esEdicion ? editSchema : schema)`.
  - Gestiona `useMutation` para persistencia en backend.
  - Sigue la Regla 8: En edición, `reset(VALORES_EDICION)` inicia textos en `''` e IDs en `null`, usando `edit` para placeholders visuales.
  - En `onSuccess`, invalida la consulta canónica en caché y cierra el modal con `reset()`.
* **Qué TIENE PROHIBIDO HACER**:
  - ❌ PROHIBIDO hacer llamadas imperativas de red en `mutationFn` para buscar datos que ya están en Zustand (ej. `jornadaActiva`).
  - ❌ PROHIBIDO parsear errores de servidor localmente con `setError` cuando Zod es la fuente de verdad y `api.ts` maneja `alertaPill`.
  - ❌ PROHIBIDO pasar opciones como objetos `{ campo: lista }`; siempre arreglos planos `OptionItem[]`.
  - ❌ PROHIBIDO redeclarar `staleTime: Infinity` en catálogos (`queryClient.ts` ya lo provee).

### 6. `*Info.tsx` (Read-only Detail View)
* **Propósito**: Modal de solo lectura para inspeccionar el detalle exhaustivo de un registro.
* **Qué HACE**:
  - Renderiza badges, datos geográficos y tablas resumen.
  - Provee accesos directos a edición o eliminación delegando en callbacks (`onEdit`, `onDelete`).
* **Qué TIENE PROHIBIDO HACER**:
  - ❌ PROHIBIDO contener formularios o campos editables.
  - ❌ PROHIBIDO ejecutar mutaciones directas.

---

## 2. Reglas de Oro para Gama Baja (Android Low-End Performance)

1. **Constantes de Módulo Estables**:
   Prohibido usar `options = []` o fallbacks `[]` dentro del cuerpo de la función render. Usar una constante en el módulo:
   ```ts
   const EMPTY_OPTIONS: OptionItem[] = [];
   ```
2. **Cero Cálculos en el Render**:
   Toda transformación de datos debe estar protegida con `useMemo` o encapsulada en selectores de Zustand.
3. **Cero Re-fetching de Catálogos**:
   Toda consulta `['catalogos', ...]` aprovecha el `staleTime: Infinity` global configurado en `queryClient.ts`.
4. **Desacoplamiento al Perder Foco**:
   Toda consulta principal de pantalla (`useQuery`) debe incluir `enabled: isFocused`.

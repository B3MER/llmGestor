# Skill: Estándar Canónico de Vistas Web (`Inicial.web`)

## 1. Triggers de Carga
- Archivos: `*Inicial.web.tsx` (clasificación `Smart Container` web).
- Intención: `filtros`, `limpiar filtros`, `botones`, `listado web`, `inicial web`.

---

## 2. Contrato de Filtros

- **Valores iniciales neutros:**
  - `'TODOS'` para filtros opcionales de catálogo o estado (`estadoFiltro`, `marcaFiltro`, `comisionFiltro`, etc.).
  - `''` para búsqueda textual.
  - `paginaActual = 1` y `pageSize = 25` cuando exista paginación.
- **Debounce de búsqueda:** `350ms` aplicando `.trim()` y reiniciando `paginaActual` a `1`.
- **Manejo de `onChange` en `SelectInput` y `Comboboxes`:**
  - Ambos componentes entregan `OptionItem` (`{ id, descripcion }`).
  - Extraer siempre `opt.id` directamente (`String(opt.id)` o `Number(opt.id)`).
  - **Prohibido:** `String(val)` directo sobre el objeto y fallbacks defensivos (`typeof val === 'object' ? val.id : val`).
- **Contenedor estándar de filtros (múltiples columnas/filas responsive):**
  - `w-full flex-row flex-wrap items-start gap-3` (siempre `items-start`, nunca `items-end`, para que contadores `maxLength` como `0/5` o mensajes de error no desalineen los inputs en filas responsive).

---

## 3. Lógica de Limpieza (`hayFiltrosActivos` + `limpiarFiltros`)

- Declarar siempre `const hayFiltrosActivos = ...` antes del `return` (evitar expresiones booleanas largas inline en JSX).
- Declarar `limpiarFiltros` con `useCallback`, restableciendo todos los filtros a su valor neutro (`'TODOS'` / `''`) y `paginaActual` a `1`.

```tsx
const hayFiltrosActivos =
    busqueda.trim() !== '' ||
    estadoFiltro !== 'TODOS';

const limpiarFiltros = useCallback(() => {
    setBusqueda('');
    setBusquedaDebounced('');
    setEstadoFiltro('TODOS');
    setPaginaActual(1);
}, []);
```

---

## 4. Estilos y Clases de Botones Homologados

- **Botón Limpiar filtros (sin `variant`):**
```tsx
{hayFiltrosActivos && (
    <Button
        label="Limpiar filtros"
        onPress={limpiarFiltros}
        containerClass="rounded-md px-3 h-[38px]"
        size="sm"
    />
)}
```

- **Botón Primario de Creación (sin `icon`):**
```tsx
<Button
    label="Nuevo ..."
    onPress={...}
    containerClass="bg-primary rounded-md px-4 h-[38px]"
    size="sm"
/>
```

---

## 5. KISS y Reglas del Sistema

- Exportar siempre el componente con `memo(...)`.
- Cero comentarios en el código fuente y cero fallbacks ciegos.
- Mantener la vista enfocada en orquestación de filtros, consultas y modales; extraer lógica repetida de permisos o confirmaciones a helpers/hooks compartidos.

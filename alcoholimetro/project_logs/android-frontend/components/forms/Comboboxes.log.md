# Registro de Modificaciones: Comboboxes.tsx

### [2026-11-30 12:46] — Eliminacion de label y fallbacks en OptionItem
- **Zonas afectadas**: OptionItem, Comboboxes
- **Cambio realizado**: Sustitucion de label por descripcion canonica y eliminacion de fallbacks
- **Motivo**: Regla Zero Fallbacks y homogeinizacion con SerializerO
- **Estado**: COMPLETADO

### [2026-11-28 16:20] — Desacoplamiento a Dumb Component (Opción 2)
- **Zonas afectadas**: Hook `useCallback`, eliminación de `useRef` y temporizadores `debounce`, prop `onSearchChange`.
- **Cambio realizado**: 
  1. Erradicación de `debounce` utilitario artesanal, `fetchDataRef`, `isSearching` y llamadas asíncronas dentro del componente.
  2. Implementación de prop declarativa `onSearchChange` para delegar búsqueda remota a React Query.
  3. Soporte para filtrado local en memoria cuando no se pasa `onSearchChange`.
  4. Retiro de la prop `id` y paso de `options` como arreglo plano `OptionItem[]`.
- **Motivo**: Eliminar fugas de memoria por timers colgados, reducir sobrecarga de CPU en gama baja y centralizar red en TanStack Query.
- **Estado**: 0 errores en `tsc --noEmit`.

### [2026-12-15 09:33] — Limpieza A.2 en components
- **Zonas afectadas**: Componente
- **Cambio realizado**: Se eliminaron imports/props sin uso y se pasaron inline variables y wrappers de un solo uso
- **Motivo**: Simplificacion sin afectar memoizacion ni API publica
- **Estado**: OK

### [2026-11-30 12:22] — Adopción de descripcion en OptionItem
- **Zonas afectadas**: Comboboxes
- **Cambio realizado**: Soporte nativo de campo descripcion en OptionItem, displayText y filtrado
- **Motivo**: Estandarización de contratos de catálogos sin mapeos
- **Estado**: ESTABLE

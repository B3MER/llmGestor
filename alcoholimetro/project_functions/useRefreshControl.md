# Función Canónica: `useRefreshControl`

## 1. Identificación
- **Archivo origen**: `App/helpers/globals.ts`
- **Firma**: `useRefreshControl(refetchingFlags: readonly boolean[], onTriggerRefresh: () => Promise<unknown>): { refreshing: boolean; onRefresh: () => void }`

## 2. Propósito y Problemática que Resuelve
Centraliza el estado de RefreshControl combinando el pull-to-refresh manual (esperando Promise.all) con las banderas isRefetching de TanStack Query (WS).

## 3. Cuándo DEBE usarse
En las pantallas *Inicial.tsx para controlar el RefreshControl del listado de forma uniforme.

## 4. Ejemplo Canónico de Uso
```ts
const { refreshing: refreshingGeneral, onRefresh } = useRefreshControl([refetchingA, refetchingB], () => Promise.all([refetchA(), refetchB()]));
```

## 5. Prohibición de Reinvención
❌ PROHIBIDO re-implementar esta lógica mediante funciones locales o utilidades duplicadas en archivos de vistas o componentes.

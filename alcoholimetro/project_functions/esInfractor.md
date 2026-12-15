# Función Canónica: `esInfractor`

## 1. Identificación
- **Archivo origen**: `App/store/auth.ts`
- **Firma**: `useUserStore.getState().esInfractor(grado, esEspecial, esRenuente, boleta): boolean`

## 2. Propósito y Problemática que Resuelve
Evalúa el estado legal del conductor frente a la prueba de alcoholimetría usando los umbrales dinámicos de SystemSettings (prohibido hardcodear 0.40 o 0.00).

## 3. Cuándo DEBE usarse
En el módulo 3.3 para determinar si una prueba requiere desahogo (remisión / corralón / conductor designado).

## 4. Ejemplo Canónico de Uso
```ts
const esInf = useUserStore.getState().esInfractor(gradoNum, esEspecial, renuente, boleta);
```

## 5. Prohibición de Reinvención
❌ PROHIBIDO re-implementar esta lógica mediante funciones locales o utilidades duplicadas en archivos de vistas o componentes.

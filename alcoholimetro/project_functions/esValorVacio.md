# Función Canónica: `esValorVacio`

## 1. Identificación
- **Archivo origen**: `App/helpers/globals.ts`
- **Firma**: `esValorVacio(val: unknown): boolean`

## 2. Propósito y Problemática que Resuelve
Determina si un valor es null, undefined o string vacío/en blanco.

## 3. Cuándo DEBE usarse
Para validar ausencia de datos antes de construir payloads o limpiar objetos.

## 4. Ejemplo Canónico de Uso
```ts
if (!esValorVacio(valor)) { ... }
```

## 5. Prohibición de Reinvención
❌ PROHIBIDO re-implementar esta lógica mediante funciones locales o utilidades duplicadas en archivos de vistas o componentes.

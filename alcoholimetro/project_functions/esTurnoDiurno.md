# Función Canónica: `esTurnoDiurno`

## 1. Identificación
- **Archivo origen**: `App/helpers/globals.ts`
- **Firma**: `esTurnoDiurno(tipo?: string | number | null): boolean`

## 2. Propósito y Problemática que Resuelve
Evalúa de forma determinista si un identificador o texto corresponde al turno Diurno (compara contra '1' o 'DIURNO').

## 3. Cuándo DEBE usarse
Para renderizar iconos solares, badges y lógica condicional horaria.

## 4. Ejemplo Canónico de Uso
```ts
const esDiurno = esTurnoDiurno(comision.servicio_tipo);
```

## 5. Prohibición de Reinvención
❌ PROHIBIDO re-implementar esta lógica mediante funciones locales o utilidades duplicadas en archivos de vistas o componentes.

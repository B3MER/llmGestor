# Función Canónica: `extraerErroresServidor`

## 1. Identificación
- **Archivo origen**: `App/helpers/globals.ts`
- **Firma**: `extraerErroresServidor(err: unknown): Record<string, unknown> | null`

## 2. Propósito y Problemática que Resuelve
Extrae el diccionario plano de errores por campo devuelto por Django Rest Framework (DRF), inspeccionando si viene envuelto en `data` o en la raíz del payload.

## 3. Cuándo DEBE usarse
Cuando una mutación o petición HTTP falla con 400 y se requiere inspeccionar los mensajes específicos de validación por campo.

## 4. Ejemplo Canónico de Uso
```ts
const serverErrors = extraerErroresServidor(mutation.error);
```

## 5. Prohibición de Reinvención
❌ PROHIBIDO re-implementar esta lógica mediante funciones locales o utilidades duplicadas en archivos de vistas o componentes.

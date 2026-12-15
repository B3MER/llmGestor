# Función Canónica: `limpiarPayload`

## 1. Identificación
- **Archivo origen**: `App/helpers/globals.ts`
- **Firma**: `limpiarPayload(obj: Record<string, unknown>): Record<string, unknown>`

## 2. Propósito y Problemática que Resuelve
Elimina claves cuyo valor sea null, undefined o string en blanco (''). Preserva estrictamente booleanos (false) y números (0).

## 3. Cuándo DEBE usarse
Obligatorio antes de enviar cualquier petición POST de creación para no enviar campos vacíos que violen constraints del backend.

## 4. Ejemplo Canónico de Uso
```ts
const payload = limpiarPayload({ ...valores, jornada: jornadaId });
```

## 5. Prohibición de Reinvención
❌ PROHIBIDO re-implementar esta lógica mediante funciones locales o utilidades duplicadas en archivos de vistas o componentes.

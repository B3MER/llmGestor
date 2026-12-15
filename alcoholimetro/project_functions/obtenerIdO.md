# Función Canónica: `obtenerIdO`

## 1. Identificación
- **Archivo origen**: `App/helpers/globals.ts`
- **Firma**: `obtenerIdO(val: unknown): number | null`

## 2. Propósito y Problemática que Resuelve
Extrae el id numérico de un objeto { id, descripcion } (*SerializerO) o devuelve el número directamente.

## 3. Cuándo DEBE usarse
Al inicializar valores de SelectInput o Comboboxes en modo edición desde un payload *SerializerR.

## 4. Ejemplo Canónico de Uso
```ts
sector: obtenerIdO(comisionEdit.sector),
```

## 5. Prohibición de Reinvención
❌ PROHIBIDO re-implementar esta lógica mediante funciones locales o utilidades duplicadas en archivos de vistas o componentes.

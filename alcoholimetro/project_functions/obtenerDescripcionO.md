# Función Canónica: `obtenerDescripcionO`

## 1. Identificación
- **Archivo origen**: `App/helpers/globals.ts`
- **Firma**: `obtenerDescripcionO(val: unknown): string`

## 2. Propósito y Problemática que Resuelve
Extrae de forma segura la propiedad descripcion de un objeto *SerializerO o convierte un escalar a string.

## 3. Cuándo DEBE usarse
Para pasar la prop edit a Comboboxes o renderizar textos provenientes de SerializerO/SerializerL.

## 4. Ejemplo Canónico de Uso
```ts
edit={obtenerDescripcionO(comisionEdit?.sector)}
```

## 5. Prohibición de Reinvención
❌ PROHIBIDO re-implementar esta lógica mediante funciones locales o utilidades duplicadas en archivos de vistas o componentes.

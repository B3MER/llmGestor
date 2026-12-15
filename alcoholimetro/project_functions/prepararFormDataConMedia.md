# Función Canónica: `prepararFormDataConMedia`

## 1. Identificación
- **Archivo origen**: `App/helpers/globals.ts`
- **Firma**: `prepararFormDataConMedia(campos: Record<string, unknown>, media: MediaArchivoItem | null, campoMedia?: string): FormData`

## 2. Propósito y Problemática que Resuelve
Empaqueta un diccionario de campos y un archivo fotográfico comprimido en una instancia de FormData compatible con React Native y multipart/form-data.

## 3. Cuándo DEBE usarse
En mutaciones de conductores, vehículos u Ontario que incluyen captura fotográfica de evidencias.

## 4. Ejemplo Canónico de Uso
```ts
const formData = prepararFormDataConMedia(payload, archivo, 'media');
```

## 5. Prohibición de Reinvención
❌ PROHIBIDO re-implementar esta lógica mediante funciones locales o utilidades duplicadas en archivos de vistas o componentes.

# Función Canónica: `errorHandler`

## 1. Identificación
- **Archivo origen**: `App/helpers/globals.ts`
- **Firma**: `errorHandler(error: unknown, onSuccess?: () => void, oncancel?: () => void): void`

## 2. Propósito y Problemática que Resuelve
Manejador centralizado de errores de Axios. Identifica timeouts, desconexión de red, errores 500 y 413, y dispara la notificación flotante alertaPill correspondiente.

## 3. Cuándo DEBE usarse
Invocado automáticamente por el interceptor de Axios en `api.ts`. Los componentes NO deben invocarlo a mano salvo excepciones fuera del flujo HTTP.

## 4. Ejemplo Canónico de Uso
```ts
errorHandler(err);
```

## 5. Prohibición de Reinvención
❌ PROHIBIDO re-implementar esta lógica mediante funciones locales o utilidades duplicadas en archivos de vistas o componentes.

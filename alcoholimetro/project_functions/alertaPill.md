# Función Canónica: `alertaPill`

## 1. Identificación
- **Archivo origen**: `App/helpers/alertPill.ts`
- **Firma**: `alertaPill(opciones: AlertaPillOptions): void`

## 2. Propósito y Problemática que Resuelve
Despliega una notificación flotante estilo 'Pill' (éxito, error, advertencia) montada en la raíz sobre un modal transparente con pointerEvents='box-none'.

## 3. Cuándo DEBE usarse
Para retroalimentación no bloqueante tras mutaciones o advertencias del sistema.

## 4. Ejemplo Canónico de Uso
```ts
alertaPill({ title: 'Operación Exitosa', descripcion: 'Punto actualizado', variant: 'success' });
```

## 5. Prohibición de Reinvención
❌ PROHIBIDO re-implementar esta lógica mediante funciones locales o utilidades duplicadas en archivos de vistas o componentes.

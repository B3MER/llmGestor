# Función Canónica: `alertaBasica`

## 1. Identificación
- **Archivo origen**: `App/helpers/alert.ts`
- **Firma**: `alertaBasica(titulo: string, mensaje: string, textoConfirmar?: string, textoCancelar?: string, onConfirm?: () => void): void`

## 2. Propósito y Problemática que Resuelve
Muestra un diálogo de alerta modal con botones de acción (Aceptar / Cancelar) y callback de confirmación.

## 3. Cuándo DEBE usarse
Para acciones críticas que requieren confirmación explícita del usuario (iniciar jornada, finalizar jornada, eliminar registro).

## 4. Ejemplo Canónico de Uso
```ts
alertaBasica('Finalizar Jornada', '¿Deseas cerrar la jornada?', 'Aceptar', 'Cancelar', () => mutation.mutate());
```

## 5. Prohibición de Reinvención
❌ PROHIBIDO re-implementar esta lógica mediante funciones locales o utilidades duplicadas en archivos de vistas o componentes.

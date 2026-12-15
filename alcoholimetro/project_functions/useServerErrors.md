# Función Canónica: `useServerErrors`

## 1. Identificación
- **Archivo origen**: `App/helpers/globals.ts`
- **Firma**: `useServerErrors<T extends FieldValues>(error: unknown, setError: UseFormSetError<T>): void`

## 2. Propósito y Problemática que Resuelve
Observa el error de useMutation y mapea automáticamente los errores por campo devueltos por DRF hacia react-hook-form (setError).

## 3. Cuándo DEBE usarse
En todo formulario *Form.tsx que utilice useForm + useMutation para pintar en rojo debajo de cada input los errores HTTP 400 del backend.

## 4. Ejemplo Canónico de Uso
```ts
useServerErrors(mutation.error, setError);
```

## 5. Prohibición de Reinvención
❌ PROHIBIDO re-implementar esta lógica mediante funciones locales o utilidades duplicadas en archivos de vistas o componentes.

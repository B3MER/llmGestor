# Skill: Enlace Canónico de Errores en Formularios (`error_binding`)

## 1. Triggers de Carga
- Archivos: `*Form.tsx` (clasificación `Mutation Leaf`).
- Intención: `validación`, `errores`, `form`, `inputs`.

---

## 2. El Patrón Dorado (Golden Path)
En componentes de formulario tipados y estáticos, el error de validación proviene del resolver de Zod y de los errores 400 del backend enlazados con `useServerErrors(mutation.error, setError)` desde `@/App/helpers`, consumiendo `errors.campo?.message` en **1 sola línea**:

```tsx
const {
    control,
    handleSubmit,
    reset,
    setError,
    formState: { errors },
} = useForm<FormValues>({ ... });

const mutation = useMutation({ ... });

useServerErrors(mutation.error, setError);

<Controller
    control={control}
    name="nombre_campo"
    render={({ field }) => (
        <SelectInput
            label="Campo"
            options={listaOpciones}
            value={field.value}
            error={errors.nombre_campo?.message}
            onChange={(item) => field.onChange(Number(item.id))}
        />
    )}
/>
```

---

## 3. Anti-Patrones Prohibidos (Causas de Regresión)
- ❌ **PROHIBIDO inventar funciones locales** `getError(name)` o parsers de `mutation.error` dentro del componente.
- ❌ **PROHIBIDO implementar bloques `onError` o llamadas manuales a `setError` para errores de servidor** dentro del `*Form.tsx`. Los toasts globales viven en `api.ts` -> `errorHandler` -> `AlertaPill`, y el mapeo por campo se centraliza exclusivamente en `useServerErrors(mutation.error, setError)` de `@/App/helpers`.
- ❌ **PROHIBIDO duplicar estados de error** con `useState`.

---

## 4. Evolución y Reglas de Curación
- **Caso A (Validación compuesta)**: Si un campo depende de otro (ej. AlcohoStop total vs desglose), la validación se define en el esquema de Zod con `.refine()`, NUNCA en el cuerpo del JSX.
- **Caso B (Campo booleano / Pill)**: Los errores en arrays o grupos de booleanos se consultan directamente en la clave padre asignada en el schema de Zod.

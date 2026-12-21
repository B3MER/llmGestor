# Skill: Estructura Canónica de Formulario de Mutación (`mutation_form`)

## 1. Triggers de Carga
- Archivos: `*Form.tsx` (clasificación `Mutation Leaf`) y `*Inicial.tsx` (`Smart Container`).
- Intención: `creación`, `edición`, `mutación`, `formulario`, `retrieve`.

---

## 2. Arquitectura Padre (`*Inicial`) → Hijo (`*Form`)

### A. En el Padre Orquestador (`*Inicial.tsx`)
- El listado usa `*List` (`*SerializerL`, strings planos).
- Al editar, el padre consulta el `retrieve` (`*Detail` de `*SerializerR` con FK en `{ id, descripcion }`) usando una `queryKey` aislada del prefijo WebSocket:

```tsx
const { data: elementoEdit = null } = useQuery({
    queryKey: ['detail', 'recurso', elementoEditId],
    queryFn: async () => {
        if (elementoEditId === null) return null;
        const resp = await registrosGetId('recurso', elementoEditId);
        return resp.data as RecursoDetail;
    },
    enabled: formVisible && elementoEditId !== null,
});
```

- Al guardar, invalida el detalle con `refetchType: 'none'` dentro de `onSuccess` del formulario (para marcarlo obsoleto sin disparar un `GET` al cerrar el `Sheet`):

```tsx
<ElementoForm
    visible={formVisible}
    elementoEdit={elementoEdit}
    onClose={() => {
        setFormVisible(false);
        setElementoEditId(null);
    }}
    onSuccess={() => {
        queryClient.invalidateQueries({ queryKey: ['detail', 'recurso'], refetchType: 'none' });
        if (wsService.socket?.readyState !== 1) {
            queryClient.invalidateQueries({ queryKey: ['recurso'] });
        }
    }}
/>
```

### B. En el Formulario Hijo (`*Form.tsx`)
- Hidrata con `obtenerIdO` para `value` y `obtenerDescripcionO` para `edit` en `SelectInput`/`Comboboxes` (importados de `@/App/helpers`).
- Envía el payload completo validado (sin `dirtyFields` ni `extraerCamposDirty`).
- Conecta `useServerErrors(mutation.error, setError)` de `@/App/helpers` para errores 400 por campo.
- No toca `useQueryClient` ni `invalidateQueries`.

```tsx
const EMPTY_OPTIONS: OptionItem[] = [];

export default function ElementoForm({ visible, elementoEdit, onClose, onSuccess }: FormProps) {
    const esEdicion = Boolean(elementoEdit);

    const {
        control,
        handleSubmit,
        reset,
        setError,
        formState: { errors },
    } = useForm<FormValues>({
        resolver: zodResolver(esEdicion ? editSchema : baseSchema),
        defaultValues: VALORES_DEFECTO,
    });

    useEffect(() => {
        if (visible) {
            if (esEdicion && elementoEdit) {
                reset({
                    ...VALORES_DEFECTO,
                    catalogo_fk: obtenerIdO(elementoEdit.catalogo_fk),
                });
            } else {
                reset(VALORES_DEFECTO);
            }
        }
    }, [visible, esEdicion, elementoEdit, reset]);

    const cerrarModal = () => {
        reset(VALORES_DEFECTO);
        onClose();
    };

    const mutation = useMutation({
        mutationFn: async (valores: FormValues) => {
            const payload = limpiarPayload({ ...valores });
            return esEdicion && elementoEdit
                ? await registrosPatch('recurso', payload, elementoEdit.id)
                : await registrosPost('recurso', payload);
        },
        onSuccess: (respuesta) => {
            if (respuesta !== null) {
                onSuccess?.();
            }
            cerrarModal();
        },
    });

    useServerErrors(mutation.error, setError);

    return (
        <Sheet
            visible={visible}
            onClose={cerrarModal}
            title={esEdicion ? 'Editar' : 'Crear'}
            onSend={handleSubmit((data) => mutation.mutate(data))}
            onCancel={cerrarModal}
            loading={mutation.isPending}
        >
            <Controller
                control={control}
                name="catalogo_fk"
                render={({ field }) => (
                    <Comboboxes
                        label="Catálogo"
                        options={opciones}
                        value={field.value}
                        edit={obtenerDescripcionO(elementoEdit?.catalogo_fk)}
                        error={errors.catalogo_fk?.message}
                        onSearchChange={setQuery}
                        onChange={(item) => field.onChange(Number(item.id))}
                    />
                )}
            />
        </Sheet>
    );
}
```

---

## 3. Anti-Patrones Prohibidos
- ❌ **PROHIBIDO usar `dirtyFields` o `extraerCamposDirty`**.
- ❌ **PROHIBIDO usar `useQueryClient` o `invalidateQueries` dentro de `*Form.tsx`**.
- ❌ **PROHIBIDO implementar `onError` o `setError` manual para errores de servidor** dentro de `*Form.tsx` (usar `useServerErrors`).
- ❌ **PROHIBIDO usar `['recurso', 'detail', id]` como `queryKey` de detalle** (colisiona con invalidaciones WS del listado; usar `['detail', 'recurso', id]`).
- ❌ **PROHIBIDO definir utilidades (`obtenerIdO`, `limpiarPayload`, `esTurnoDiurno`, etc.) dentro de `types/index.ts`**; deben importarse desde `@/App/helpers`.
- ❌ **PROHIBIDO pasar la prop `edit` a `TextInput` o `TextArea`**.
- ❌ **PROHIBIDO pasar opciones como objeto** `{ campo: lista }` o usar `[]` inline en lugar de `EMPTY_OPTIONS`.


---

## 4. Alineación de Formularios Web (`*.web.tsx`)
- En grillas de 2 columnas dentro de `Sheet`, cada fila debe usar `flex-row flex-wrap items-start gap-4` para mantener alineados los labels e inputs incluso cuando un campo muestre contador (`maxLength`) o mensaje de error.
- Cada columna usa `w-full sm:w-[48%] sm:flex-1` con `containerClass="mb-0"` en los inputs.
- Si la última fila tiene un solo campo impar, incluir un espaciador `<View className="hidden sm:block sm:w-[48%] sm:flex-1" />` para conservar exactamente el mismo ancho de columna.

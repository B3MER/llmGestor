# Contrato Anatómico de Responsabilidad: ServiciosPuntoForm.tsx

## 1. Identidad y Clasificación
- **Ruta**: `App/view/jornadas/serviciosPersonal/ServiciosPuntoForm.tsx`
- **Descripción**: Formulario Modal de Punto de Comisión (3.1)
- **Tipo Arquitectónico**: `Mutation Leaf`

---

## 2. Qué TIENE PERMITIDO HACER (Alcance Máximo)
- Administrar el ciclo de vida del formulario modal mediante useForm y zodResolver.
- Implementar mutaciones de persistencia (POST/PATCH) con useMutation, notificando al padre vía onSuccess y cerrando el modal.
- Hidratar en edición desde el objeto retrieve (*Detail) usando obtenerIdO para value y obtenerDescripcionO para la prop edit en SelectInput/Comboboxes.

---

## 3. Qué TIENE ESTRICTAMENTE PROHIBIDO HACER
- ❌ PROHIBIDO usar useQueryClient o invocar queryClient.invalidateQueries dentro del formulario (la invalidación pertenece al padre orquestador en onSuccess).
- ❌ PROHIBIDO hacer llamadas imperativas de red en mutationFn para datos ya existentes en Zustand.
- ❌ PROHIBIDO implementar bloques onError o llamadas manuales a setError para errores de servidor (centralizados en api.ts).
- ❌ PROHIBIDO pasar opciones como objetos anidados { campo: lista }; usar arreglos planos OptionItem[].
- ❌ PROHIBIDO redeclarar staleTime: Infinity en consultas de catalogos.

---

## 4. Protocolo de Ejecución para el Agente
1. **Revisión de Contrato**: Comprueba que la intervención solicitada encaje estrictamente en los puntos de la sección 2.
2. **Revisión de Prohibiciones**: Verifica que el código propuesto no incurra en ninguna de las prohibiciones de la sección 3.
3. **Consulta de Archivos Hermanos**: Si este archivo tiene el sufijo `{arch_type.replace(' ', '')}`, consulta los archivos homólogos en `responsability/` y `project_index/` para replicar el mismo patrón arquitectónico.
4. **Cero Errores y Cero Deuda**: Al finalizar, verifica que no se introduzcan dependencias no canónicas ni comentarios en el código.

# Registro de Modificaciones: UnidadesForm.web.tsx

### [2026-12-17 13:51] — Formulario modal CRUD de Unidades con dirty-state PATCH
- **Zonas afectadas**: UnidadesFormWeb
- **Cambio realizado**: Implementado formulario Sheet con catalogos en cascada marca->submarca, dirty-state PATCH, update_at y fallback offline
- **Motivo**: Crear y editar unidades desde web
- **Estado**: PASS

### [2026-12-17 14:46] — Reordenar formulario a 2 columnas coherentes
- **Zonas afectadas**: Campos de UnidadesFormWeb
- **Cambio realizado**: Agrupados campos en pares logicos de 2 columnas (Placa/Inventario, Marca/Submarca, Modelo/Color, NIV/Motor, Uso/Regimen, Estatus)
- **Motivo**: Mejorar legibilidad y consistencia visual del modal
- **Estado**: PASS

### [2026-12-17 14:55] — Usar footer nativo onCancel/onSend, loading y loadingSkeleton de Sheet
- **Zonas afectadas**: Sheet en UnidadesFormWeb
- **Cambio realizado**: Reemplazados botones y skeleton manuales por props nativas de Sheet
- **Motivo**: Homologar acciones de guardado/cancelado con el componente Sheet del proyecto
- **Estado**: PASS

### [2026-12-17 15:05] — Migrar formulario de Unidades a RHF
- **Zonas afectadas**: UnidadesFormWeb, useForm, mutation, onSubmit
- **Cambio realizado**: Implementado useForm + zodResolver + Controller + dirtyFields PATCH + useServerErrors e invalidacion de ['unidad'] y ['detail', 'unidad']
- **Motivo**: Homologar formulario web de unidades con errores del servidor y refresco inmediato
- **Estado**: PASS

### [2026-12-17 15:08] — Corregir onChange de SelectInput/Comboboxes y homologar con modulo 3.3
- **Zonas afectadas**: onChange, useWatch, obtenerIdO, obtenerDescripcionO, onSuccess
- **Cambio realizado**: Extraido item.id en onChange de SelectInput y Comboboxes, agregado useWatch, obtenerIdO/obtenerDescripcionO y validacion respuesta !== null en onSuccess
- **Motivo**: Evitar NaN/null al seleccionar opciones de catalogo y alinear con IncidenciasVehiculoForm
- **Estado**: PASS

### [2026-12-17 15:30] — Agregar campo de fotografia MediaInput en UnidadesFormWeb
- **Zonas afectadas**: mediaArchivo, mutationFn, Sheet
- **Cambio realizado**: Agregado MediaInput y envio con prepararFormDataConMedia en POST y PATCH habilitando envio cuando cambia la imagen
- **Motivo**: Permitir cargar o actualizar fotografia de la unidad desde el formulario web
- **Estado**: PASS

### [2026-12-17 15:36] — Alinear filas de 2 columnas con items-start y espaciador final
- **Zonas afectadas**: UnidadesFormWeb
- **Cambio realizado**: Aplicado items-start en filas de 2 columnas y espaciador en fila impar de Estatus de unidad
- **Motivo**: Mantener alineacion vertical uniforme ante contadores o errores
- **Estado**: PASS

### [2026-12-18 07:00] — Actualizar import de unidadSchema desde ./schema
- **Zonas afectadas**: UnidadesFormWeb
- **Cambio realizado**: Importado unidadSchema desde ./schema manteniendo tipos desde ./types
- **Motivo**: Alinear con separacion de schema.ts y types.ts
- **Estado**: PASS

### [2026-12-25 07:24] — Pase quirurgico POO KISS DRY sin fallbacks
- **Zonas afectadas**: Servicios, queries, mutaciones y tipado estricto
- **Cambio realizado**: Migrado a ApiResource/ApiGateway/RealtimeClient con AbortSignal, eliminado useRefreshControl/obtenerIdO/obtenerDescripcionO/casts as/any y fallbacks ciegos
- **Motivo**: Homologacion final pre-produccion POO + KISS + Zero Fallbacks
- **Estado**: 0 errores tsc --noEmit, verificado.

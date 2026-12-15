# Skill: Auditoría de Módulos Alcoholímetro (`alcoholimetro_audit`)

## 1. Triggers de Carga
- Archivos: `backend/Registros/*`, `backend/Helpers/*`, `android-frontend/App/view/jornadas/*`, `android-frontend/components/*`.
- Intención: `auditoría`, `3.1`, `3.2`, `3.3`, `3.4`, `serviciosPersonal`, `puntoGestion`, `puntoIncidencias`, `puntoAvanzada`.

---

## 2. Checklist Específico del Proyecto (`CSA`)

### A. Backend (`Registros` y `Helpers`)
1. **Aislamiento por comisión**:
   - ViewSets con `filtrar_por_comision` en `get_queryset()`.
   - `*SerializerCU.validate` con `validar_acceso_comision` (permite `is_superuser` y `Registros.ver_todas_comisiones`; de lo contrario exige `personal_tecnico_aplicador=True` activo).
2. **Estado abierto y concurrencia**:
   - `validar_comision_abierta` (bloquea `AlcUbicacionComision` con `select_for_update()` dentro de `transaction.atomic()`).
   - `asegurar_unico_activo` para unicidad lógica con `activo=True`.
   - `perform_destroy` en ViewSets validando dependencias activas y punto abierto después del `select_for_update()` de `MixinViewset.destroy`.
   - `MixinViewset.update` con `select_for_update()` incondicional y validación optimista opcional de `update_at`.
3. **Convención de Serializers (`O`, `L`, `R`, `CU`)**:
   - `*SerializerO`: `('id', 'descripcion')`.
   - `*SerializerL`: `StringRelatedField` o serializer `L` para listados.
   - `*SerializerR`: FKs en `*SerializerO` o ID referencial (nunca otro `R` anidado).
   - `*SerializerCU`: validaciones de negocio + `Helpers/validators.py` (`validar_rango`, `solo_numeros`, `solo_placa`, `solo_letras`, `letras_y_numeros`, `solo_flotantes`).
   - Orden por modelo: `O`, `R`, `L`, `CU` agrupados juntos.
4. **Signals (`Registros/signals.py`)**:
   - Sincronización de `AlcIncidencia` / `AlcIncidenciaTransporte` agendada en `transaction.on_commit(...)`.

### B. Frontend (`android-frontend`)
1. **Patrón de Edición (`L` → `R` + `O`)**:
   - El listado consume `*SerializerL`; al editar se consulta `registrosGetId(recurso, id)` (`*SerializerR` con FKs en `O`) usando `queryKey: ['detail', recurso, id]`.
   - Los formularios hidratan con `obtenerIdO` y `obtenerDescripcionO`, envían `update_at` en `PATCH` y enlazan errores 400 con `useServerErrors(mutation.error, setError)`.
2. **Presencia Colaborativa**:
   - Formularios `*Form.tsx` emiten `useEditingPresence(recurso, id, visible, comisionId)`.
   - Tarjetas `<Card>` y tablas `<Table>` usan `useEditingGuard(recurso, id)` y pasan `editingBy={editingByOther?.username ?? null}` para mostrar el badge/pestaña de edición y bloquear acciones simultáneas.
3. **Respaldo WebSocket**:
   - `onSuccess` de formularios y mutaciones `delete` en `*Inicial.tsx` / `*Info.tsx` invalidan las listas activas condicionadas a `if (wsService.socket?.readyState !== 1)`.
   - Detalles usan `{ queryKey: ['detail', recurso], refetchType: 'none' }`.
4. **Norma UI / KISS**:
   - `<Pills>` siempre con `icon` (y `Todos` con `GalleryVerticalEnd`).
   - `<SelectInput>` con `required` nativo (sin `*` ni labels duplicados).
   - Sin props muertas, sin márgenes `space-y-4` duplicados sobre `mb-5` propio de inputs.

---

## 3. Validación Final Obligatoria
- Backend: `python3 -m py_compile ... && pipenv run python manage.py check` + `universal_gatekeeper.py`.
- Frontend: `npx tsc --noEmit` filtrado al módulo auditado.
- Cierre: registrar cambios en `log_recorder.py` (solo cuando hubo ediciones autorizadas con `chile`).

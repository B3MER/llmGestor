# Skill: Sincronización en Tiempo Real Full-Stack (`realtime_sync`)

## 1. Triggers de Carga
- Archivos: `*Inicial.tsx`, `*Form.tsx`, `viewsets.py`, `mixinWS.py`.
- Intención: `websocket`, `realtime`, `suscripción`, `sincronización`, `tiempo real`.

---

## 2. El Patrón Dorado (Golden Path)

El ciclo de sincronización en tiempo real entre Django Channels (`mixinWS.py`) y React Native (`websocket.ts`) distingue dos tipos de entidades:

### A. Tipología de Entidades
1. **Entidades Hoja (Leaf Resources)**: Pertenecen a un contenedor conocido (ej. `jornada-personal`, `jornada-incidencia`, `jornada-prueba` pertenecen a un `comision_id`).
   - El cliente ya está suscrito a `comision_<id>`.
   - Se emite únicamente a `comision_<id>` mediante `@with_ws(canal="comision", lookup="comision_id")`.
2. **Entidades Raíz / Contenedoras (Root Resources)**: Representan puntos o agrupadores que nacen dinámicamente (ej. `jornada-comision`, `jornada`).
   - Su ID no existe antes de la creación, por lo que **ningún cliente puede estar previamente suscrito a su ID**.
   - **Exigen Doble Emisión**: al crearse o eliminarse deben emitirse tanto a los hermanos de la jornada (`ids_comisiones_jornada`) como al canal general `global_broadcast`.

---

### B. Patrón Backend en ViewSets (`AlcUbicacionComisionViewSet`)

```python
@with_ws(canal="comision", lookup="id")
class AlcUbicacionComisionViewSet(TemplateViewset):
    # ...
    def perform_create(self, serializer):
        data = super().perform_create(serializer)
        instancia = serializer.instance
        if instancia:
            ids_comisiones_jornada = list(
                AlcUbicacionComision.objects.filter(jornada=instancia.jornada).values_list('id', flat=True)
            )
            data_nueva = AlcUbicacionComisionSerializerR(instancia).data
            if ids_comisiones_jornada:
                emitir_ws("comision", ids_comisiones_jornada, "jornada-comision:created", data_nueva, code=201)
            emitir_ws_global("jornada-comision:created", data=data_nueva, code=201)
        return data

    def perform_destroy(self, instance):
        # ... validaciones de negocio ...
        comision_id = instance.id
        jornada_id = instance.jornada_id
        res = super().perform_destroy(instance)
        ids_restantes = list(
            AlcUbicacionComision.objects.filter(jornada_id=jornada_id).values_list('id', flat=True)
        )
        if ids_restantes:
            emitir_ws("comision", ids_restantes, "jornada-comision:deleted", {"id": comision_id}, code=200)
        emitir_ws_global("jornada-comision:deleted", data={"id": comision_id}, code=200)
        return res
```

---

### C. Patrón Frontend en Formularios (`*Form.tsx`) y Orquestadores (`*Inicial.tsx`)

- Los `*Form.tsx` **no** invocan `queryClient.invalidateQueries`; únicamente ejecutan `POST`/`PATCH`, llaman `onSuccess?.()` y cierran el modal.
- En el `*Inicial.tsx`, toda invalidación activa tras una mutación (`onSuccess` de formularios o `delete` mutations) debe condicionarse a `if (wsService.socket?.readyState !== 1)` para evitar dobles `GET` cuando el WebSocket ya está abierto (`readyState === 1`).
- Las invalidaciones de detalle al cerrar un modal usan siempre `{ queryKey: ['detail', recurso], refetchType: 'none' }`.

```tsx
onSuccess: () => {
    queryClient.invalidateQueries({ queryKey: ['detail', 'recurso'], refetchType: 'none' });
    if (wsService.socket?.readyState !== 1) {
        queryClient.invalidateQueries({ queryKey: ['recurso'] });
    }
}
```

---

### D. Patrón Frontend en Vistas Maestras (`*Inicial.tsx`)

1. **Conexión Resiliente con Fallback (`id = 0`)**:
   Si la lista de entidades está vacía (`targetComisionId === null`), la vista debe conectar a canal `0` para que el socket abra la conexión y se una a `global_broadcast`.
2. **Sincronización de Suscripciones y Detalles Abiertos**:
   Tan pronto como existan IDs en la lista, suscribir todos los identificadores activos. En los listeners `onResource`, además de invalidar el listado, si el modal de edición del recurso está abierto (`formVisible && editId !== null`), invalidar también `['detail', recurso, editId]` para actualizar el formulario en vivo.

```tsx
const targetComisionId = comisionSeleccionada?.id ?? (comisiones.length > 0 ? comisiones[0].id : null);

useEffect(() => {
    if (!isFocused) return;
    const idAConectar = targetComisionId ?? 0;
    registrosService.connect('comision', idAConectar);
    if (comisiones.length > 0) {
        registrosService.subscribe(comisiones.map((c) => c.id));
    }
}, [isFocused, targetComisionId, comisiones]);

useEffect(() => {
    if (!isFocused) return;
    const unsubComision = registrosService.onResource('jornada-comision', () => {
        queryClient.invalidateQueries({ queryKey: ['jornada-comision'] });
    });
    return () => {
        unsubComision();
    };
}, [isFocused, queryClient]);
```

---

## 3. Anti-Patrones Prohibidos

- ❌ **PROHIBIDO emitir la creación de entidades raíz únicamente al ID recién creado** (`emitir_ws(canal, nuevo_id)`). Nadie está suscrito a ese ID antes de crearse.
- ❌ **PROHIBIDO invalidar queries activas incondicionalmente en `onSuccess` cuando el WS está abierto**: usar siempre `if (wsService.socket?.readyState !== 1)` en `*Inicial.tsx` para evitar peticiones `GET` duplicadas.
- ❌ **PROHIBIDO condicionar la llamada `ws.connect()` a que existan registros previos** (`if (targetId !== null) connect()`). Si no hay registros, conectar a `0` para recibir `global_broadcast`.
- ❌ **PROHIBIDO ubicar lógica de creación en `perform_update`** o asumir que un `update` altera el `id` primario en Django REST Framework.

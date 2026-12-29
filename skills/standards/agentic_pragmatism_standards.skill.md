# Skill Transversal: Estandarización y Practicidad Agéntica (`agentic_pragmatism_standards`)

## 1. Triggers de Carga Universal (Siempre Activa)
- Archivos: `*`
- Intención: `estandarizacion`, `arquitectura`, `ddd`, `lenguaje ubicuo`, `antipatrones`, `soc`, `ssot`, `fsd`, `srp`, `kiss`, `dry`, `formularios`, `vistas`, `componentes`, `servicios`, `concurrencia`, `auditoria`.

> **Regla de Presencia Permanente**: Esta skill es transversal a **todos** los proyectos, capas y planos. Todo agente debe evaluarla antes de diseñar, escribir o auditar código.

---

## 2. Concepto Integrador: Ingeniería Pragmática Guiada por el Dominio

El conjunto de principios que evita la degradación arquitectónica combina:
1. **Lenguaje Ubicuo (DDD — *Ubiquitous Language*)**:
   - El vocabulario del negocio (ej. *Jornada*, *Comisión*, *Cuadrante*, *Personal asignado*) debe usarse de forma idéntica en modelos, endpoints, controladores, esquemas, UI y planos.
   - **Prohibido** inventar términos genéricos o traducciones ambiguas (`item`, `data2`, `info`, `'TODOS'`). Si el plano usa términos técnicos desconectados del dominio, actualizar el plano al Lenguaje Ubicuo real.
2. **Separation of Concerns (SoC) + SRP + Feature-Sliced Design (FSD)**:
   - Separar transporte/red (`services/`), contratos/esquemas (`*Schemas`), orquestación/estado (`*Controller`) y presentación pura (`*.vue` / `*.tsx`).
   - Agrupar por funcionalidad (*slice*), manteniendo dependencias unidireccionales y sin acoplamiento lateral entre features hermanas.
3. **SSOT (*Single Source of Truth*)**:
   - Cada regla, catálogo de opciones, mapa de roles o estado autoritativo vive en un único punto canónico.
   - El servidor es la fuente de verdad de datos persistidos y seguridad; la UI no duplica lógica autoritativa como verdad final (*No Client-Side Domain Leakage*).

---

## 3. Matriz de Antipatrones, Evaluación y Mitigación por Capa

### A. Formularios y Validación (`*FormBody`, `*Schema`)
| Antipatrón | Cómo detectarlo (Evaluación) | Cómo evitarlo (Estándar) |
| :--- | :--- | :--- |
| **Cadenas vacías en campos numéricos/decimales** | Enviar `""` en campos `DecimalField`/`IntegerField` opcionales (provoca HTTP `400`). | Normalizar valores vacíos a `null` antes de construir `baseline` y `onSubmit`. |
| **Relajamiento ciego en edición** | Schemas de edición con `.nullable()` en FKs obligatorias (`NOT NULL` en BD) para ocultar fallos de carga. | Mantener validaciones requeridas e hidratar previamente con `retrieve(id)`. |
| **Ignorar `fieldErrors` del servidor** | `onError` solo muestra `Toast` genérico y no marca inputs con errores `400`/`422`. | Mapear `ServiceError.fieldErrors` vía `setErrors(...)` + banner inline para `non_field_errors`. |
| **Desalineación vertical por `FieldShell`** | Grids de formulario/filtros usando `items-end` cuando hay `max-length` o errores. | Usar siempre `items-start` en grids con inputs y `text-decline` para errores legibles en dark/light. |
| **Payload completo en `PATCH`** | Enviar todo el formulario en edición sobreescribiendo campos concurrentes. | Enviar `extractDirtyFields(baseline, values)` + `version` (`409 CONFLICT`). |

### B. Vistas y Controladores (`*View`, `*Controller`, `*Comunes`)
| Antipatrón | Cómo detectarlo (Evaluación) | Cómo evitarlo (Estándar) |
| :--- | :--- | :--- |
| **God Composable / God Controller** | Archivo > 350–400 líneas mezclando filtros, catálogos, mutaciones, modales y WS. | Dividir en composables enfocados (`Filters`, `Catalogs`, `Mutations`, `ModalState`). |
| **Prop Drilling excesivo** | Pasar > 6–8 props o emits por componentes intermedios (`View` -> `Modal` -> `FormBody`). | Usar `<slot>`, `provide/inject` o composables con estado acotado. |
| **Opción sintética `'TODOS'`** | Inyectar `{ id: 'TODOS', ... }` en filtros opcionales (viola *Zero Fallbacks*). | Usar `null` + `placeholder` + `clearable`; excepción solo en filtros contextuales obligatorios (ej. `Jornada` activa). |
| **Modales apilados** | Abrir un `OverlayModal` encima de otro `OverlayModal`. | Un único `OverlayModal` cambiando modos internos (`detail`, `create`, `edit`). |
| **Falsos positivos de eliminación** | Inferir que un registro fue borrado porque desapareció de una lista filtrada o en recarga. | Reaccionar únicamente a eventos WS explícitos `event === 'deleted'`. |
| **Estado vacío ambiguo** | Mostrar `"Sin registros"` + botón crear cuando el vacío es por filtros aplicados. | Bifurcar estado vacío: `"Sin coincidencias"` + `Limpiar filtros` cuando `hasActiveFilters === true`. |

### C. Componentes Base (`src/components/`)
| Antipatrón | Cómo detectarlo (Evaluación) | Cómo evitarlo (Estándar) |
| :--- | :--- | :--- |
| **Asumir props/variantes sin leer** | Pasar `leftIcon`, `Toast` `'error'`/`'success'`/`'warning'`, `Card` sin `clickable`, `Row` como card. | Inspeccionar `defineProps` y mapas de variantes (`Toast`: `default|agree|decline|info`). |
| **`<select>` nativo sin `appearance-none`** | Selectores blancos ilegibles en Linux/WebKitGTK (Tauri) en modo oscuro. | Usar `SelectInput` o `appearance-none` + `ChevronDown` + clases en `<option>`. |
| **Tokens fuera de rol** | `hover:border-static` en cards interactivas, `text-destructive` en texto dark, `primary`/`secondary` en badges de dominio. | `primary`/`secondary` solo en controles de sistema/consulta; `check`/`uncheck`/`decline`/`info`/`muted` en badges de estado. |
| **Colisión de `Escape` en portales** | `Combobox` abierto dentro de `OverlayModal` cierra ambos al pulsar `Escape`. | Interceptar `Escape` con `stopPropagation()` en el overlay hijo. |

### D. Red, Caché y Tiempo Real (`src/services/`, WebSockets)
| Antipatrón | Cómo detectarlo (Evaluación) | Cómo evitarlo (Estándar) |
| :--- | :--- | :--- |
| **Async Waterfall** | `await` secuenciales sobre consultas independientes. | Lanzar `useQuery` independientes en paralelo o `Promise.all(...)`. |
| **Race Condition sin cancelación** | Búsquedas o cambios rápidos sin `{ signal }` ni limpieza de timers. | Pasar `AbortSignal` (`{ signal }`), limpiar `setTimeout` en `onUnmounted` y usar contador monotónico `seq` en WS. |
| **Mezcla de contratos `CU` vs `L`** | Inyectar respuesta `POST`/`PATCH` (FKs numéricas) directo en listas `flat_relations = True`. | Invalidar `CacheKeys.lists(...)` tras mutación e hidratar con `retrieve(id)` si pasa a vista detalle. |
| **Fuga de suscripciones WS** | Suscribir IDs nuevos sin `unsubscribe` de los que salieron del filtro/página. | Calcular diff (`toSubscribe` / `toUnsubscribe`) al cambiar la lista y liberar `acquire` en `onUnmounted`. |
| **Client-Side Domain Leakage** | Reglas críticas de permisos/cierre validadas solo en el cliente. | Toda regla crítica vive en backend (`permissions.py`, `exigir_*()`); el frontend solo refleja UX preventiva. |

---

## 4. Protocolo de Evaluación Rápida (Antes de Cerrar Cualquier Tarea)
1. **Lenguaje Ubicuo**: ¿Los nombres en código y planos reflejan el vocabulario exacto del negocio?
2. **SoC / SRP / SSOT**: ¿Cada archivo tiene una responsabilidad clara y consume la fuente única de verdad?
3. **Zero Fallbacks**: ¿Se evitaron `'TODOS'`, `.nullable()` defensivos y valores por defecto ciegos?
4. **Concurrencia y Red**: ¿Hay `{ signal }`, limpieza de timers/WS en `onUnmounted`, `extractDirtyFields` + `version` e invalidación de listas `L`?
5. **UX y Tokens**: ¿Funciona en dark/light, móvil (`< 640px`) y escritorio sin truncamientos destructivos ni colores fuera de norma?

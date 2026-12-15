# Skill: Auditoría Técnica General (`code_audit`)

## 1. Triggers de Carga
- Intención: `auditoría`, `audit`, `revisar flujo`, `concurrencia`, `peticiones`, `lógica`, `seguridad`.
- Alcance: Backend (APIs, ViewSets, Serializers, Modelos) y Frontend (Estado, Caché, Formularios, UI).

---

## 2. Protocolo de Auditoría (Solo Lectura por Defecto)

### A. Concurrencia y Transacciones (Backend)
1. Toda mutación crítica (`create`, `update`, `destroy`) debe ejecutarse dentro de `transaction.atomic()`.
2. Antes de validar unicidad lógica, cupos, contadores o dependencias activas, bloquear el registro padre/relacionado con `select_for_update()`.
3. Las validaciones previas al borrado deben vivir en `perform_destroy` (dentro de la transacción y después de `select_for_update()`), nunca en `destroy` antes del bloqueo.
4. Verificar bloqueo optimista (`update_at` o equivalente) en ediciones concurrentes y asegurar que `PATCH` parciales no sobrescriban campos omitidos con `None`.

### B. Seguridad y Aislamiento de Datos
1. Validar que el filtro de pertenencia en lectura (`GET`) aplique también para `PATCH` y `DELETE`.
2. Verificar explícitamente el acceso en `POST` (`create`), asegurando que ningún usuario pueda inyectar IDs de contenedores ajenos (salvo roles/permisos explícitos de supervisión).

### C. Flujo de Peticiones, Caché y Tiempo Real (Frontend)
1. Verificar que los listados usen contratos ligeros y las ediciones consulten el `retrieve` por ID (`GET /{recurso}/{id}`) antes de hidratar el formulario.
2. Confirmar que el formulario en edición no muestre un estado inicial de creación mientras carga el `retrieve`.
3. Toda mutación o borrado en vistas con WebSocket debe tener respaldo de invalidación de caché cuando `socket.readyState !== 1`, evitando dobles `GET` cuando el socket sí está conectado.

### D. KISS, DRY y Limpieza de Código
1. Detectar props, imports, alias, funciones y ramas inalcanzables (código muerto).
2. Detectar ternarios anidados y lógica repetida entre componentes o serializers que pueda centralizarse en helpers o props reutilizables.
3. Verificar cero errores de compilación/tipado (`py_compile`, `manage.py check`, `tsc --noEmit`).

---

## 3. Formato Obligatorio de Reporte
La respuesta de auditoría debe ser **explícita y sin ambigüedades**:
1. **Lo que ESTÁ BIEN**: puntos verificados que cumplen con el estándar.
2. **Lo que ESTÁ MAL (fallos pendientes)**: ordenados por severidad (`CRÍTICO`, `ALTO`, `MEDIO`, `BAJO`) con:
   - Archivo y línea exacta.
   - **Caso real de uso** (ej. 2 usuarios en paralelo o falla de red).
   - **Problema dado**.
   - **Solución propuesta** y **Resultado esperado**.
3. No modificar archivos sin autorización explícita.

---

## 4. Anti-Patrones Prohibidos
- ❌ **PROHIBIDO mezclar en el reporte hallazgos ya resueltos como si fueran fallos pendientes.**
- ❌ **PROHIBIDO reportar errores de memoria sin inspeccionar el código actual.**
- ❌ **PROHIBIDO aplicar cambios durante una auditoría de solo lectura.**

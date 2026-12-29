# Plano Genérico: Recursos y CRUD Parametrizado (`resource_crud`)

## 1. Triggers de Carga
- **Archivos**: `services/crud*`, `services/resource*`, `services/repositories/*`, `services/entities/*`
- **Intención**: `crud genérico, controlador de recurso, repositorio de entidad, actualización parcial patch, contrato de recurso rest`

## 2. El Patrón Dorado (Golden Path)
El acceso a entidades remotas se resuelve mediante un **Controlador de Recurso Genérico y Compacto (POO DRY + KISS)** inyectado con el transporte HTTP, erradicando envoltorios procedurales repetitivos sin caer en jerarquías pesadas de repositorios.

### 2.1. Clase Única, Directa y Parametrizada
- Una sola clase ligera recibe la instancia de transporte HTTP y la ruta base del recurso, exponiendo exclusivamente las cinco operaciones canónicas de dominio sin métodos especulativos (*YAGNI*):
  1. **Listado (`list`):** Consulta filtrada/paginada con propagación obligatoria de señal de cancelación.
  2. **Detalle (`retrieve`):** Valida estrictamente el identificador antes de tocar la red (aceptando `0` numérico válido y rechazando nulo, indefinido o texto vacío) y propaga señal de cancelación.
  3. **Creación (`create`):** Envía carga estructurada o multiparte validando presencia de datos.
  4. **Actualización Parcial (`patch`):** Calcula o recibe únicamente los **campos efectivamente modificados** respecto a la línea base (preservando valores falsy legítimos como `0`, falso y cadena vacía), adjunta marca opcional de versión para concurrencia optimista y rechaza parches vacíos antes de emitir tráfico de red.
  5. **Eliminación (`remove`):** Borrado por identificador validado con soporte opcional de versión de concurrencia.
- Si un recurso puntual requiere un endpoint adicional de negocio, se extiende o compone puntualmente en su módulo de dominio cuando exista la necesidad real, nunca añadiendo abstracciones genéricas anticipadas en la clase base.

## 3. Anti-Patrones Prohibidos
- ❌ **PROHIBIDO** exportar decenas de funciones procedurales duplicadas con sufijos de verbo por cada entidad o mezclar métodos REST y WebSocket en una misma fachada plana.
- ❌ **PROHIBIDO** sobre-diseñar jerarquías multinivel de repositorios abstractos o métodos genéricos especulativos sin consumidores reales (*violación de KISS/YAGNI*).
- ❌ **PROHIBIDO** enviar formularios completos sin filtrar diferencias en `patch` o descartar identificadores/valores legítimos iguales a `0`.

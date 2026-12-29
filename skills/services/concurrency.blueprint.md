# Plano Genérico: Concurrencia, Conteo de Referencias y Resolución de Conflictos (`concurrency`)

## 1. Triggers de Carga
- **Archivos**: `services/ws*`, `services/auth*`, `services/concurrency*`, `hooks/use*`, `composables/use*`, `forms/**/*`
- **Intención**: `concurrencia, multicanal, conteo de referencias, ref-counting, concurrencia optimista, conflicto 409, isDirty, version, AbortSignal, cancelación cooperativa, single-flight, renovación de token, sincronización entre ventanas`

## 2. El Patrón Dorado (Golden Path)
La gestión concurrente de conexiones, mutaciones, cancelaciones y sesiones entre múltiples vistas y ventanas se rige por **determinismo estricto (Zero Fallbacks)**, **POO (KISS + DRY)** y **presupuesto mínimo de recursos**, delegando en primitivas nativas de la plataforma cuando existan.

### 2.1. Concurrencia Multicanal WebSocket por Conteo de Referencias (*Ref-Counting*)
- **Registro Centralizado por Clave de Canal:** Un gestor de canales mantiene un mapa único indexado por identificador de canal, donde cada entrada encapsula la instancia de conexión, su contador de consumidores activos y su estado de ciclo de vida.
- **Aislamiento entre Ámbito Global y Ámbito de Vista:** Abrir o adquirir un canal con alcance de vista jamás reemplaza, reinicia ni cierra un canal global de aplicación ni canales hermanos; cada canal opera de forma independiente bajo su propia clave y máquina de estados.
- **Adquisición y Liberación Idempotente (`acquire` / `release`):** Cada montaje de consumidor incrementa el contador de referencias y recibe una función de liberación dedicada protegida por bandera de un solo uso: invocar `release` múltiples veces desde el mismo consumidor es idempotente y jamás decrementa el contador más de una vez. La conexión subyacente se cierra y se elimina del registro únicamente cuando el contador alcanza cero tras desmontarse el último consumidor, sin temporizadores especulativos ni cierres prematuros.
- **Puente Unificado al Caché y Destrucción Global (`destroy`):** El registro reenvía los sobres de todos los canales activos hacia un único bus agregado consumido por el puente de caché en tiempo real, garantizando reconciliación idéntica sin duplicar puentes por canal. Ante la reconexión de un canal puntual, solo se reconcilian las consultas activas asociadas al alcance de ese canal (nunca canales ajenos). Al invocar el método global de destrucción (`destroy`), se cierran forzadamente todos los canales activos y se reinicia el registro por completo.

### 2.2. Concurrencia Optimista en Formularios (`version` + `isDirty` + `409 CONFLICT`)
- **Rastreo de Versión Monotónica:** Todo formulario de edición conserva la `version` base de la entidad cargada y la compara contra las actualizaciones entrantes del bus en tiempo real o respuestas HTTP.
- **Hidratación Silenciosa cuando `!isDirty`:** Si el formulario no tiene modificaciones locales pendientes y llega una actualización en tiempo real con una `version` estrictamente superior, el formulario rehidrata sus valores desde el estado actualizado y avanza su `version` base sin interrumpir al usuario.
- **Protección Absoluta de Ediciones cuando `isDirty`:** Si el usuario ha modificado campos locales (`isDirty`) y arriba una `version` más reciente por tiempo real, o si el envío de mutación parcial (`PATCH`) recibe una respuesta `409 CONFLICT`, queda prohibido sobrescribir o descartar los cambios locales. El formulario transita a un estado explícito de conflicto que conserva los datos editados, bloquea el reenvío ciego y expone acciones deterministas de resolución (recargar descartando cambios locales, inspeccionar la versión remota o reintentar tras reconciliar la `version`).
- **Eliminación Remota en Tiempo Real (`deleted`):** Si arriba un evento `deleted` para la entidad abierta en el formulario (tanto con `!isDirty` como con `isDirty`), el formulario transita de inmediato a un estado explícito de recurso eliminado/no disponible y deshabilita cualquier envío `PATCH` ciego; cuando `isDirty` sea verdadero, conserva los valores editados en memoria para que el usuario pueda inspeccionarlos o descartarlos conscientemente sin pérdida silenciosa.

### 2.3. Cancelación Cooperativa, Renovación *Single-Flight* y Sincronización Entre Ventanas
- **Cancelación Cooperativa por Ciclo de Vida (`AbortSignal`):** Toda consulta o lectura vinculada a una vista recibe una señal `AbortSignal` ligada al ciclo de vida del componente o consulta activa; al desmontar o cambiar de parámetros clave, se aborta de inmediato la petición en vuelo y se descarta su procesamiento sin reportar fallos operativos.
- **Renovación de Credenciales *Single-Flight* con Cerrojo Entre Pestañas:** Ante expiración de credencial, múltiples peticiones concurrentes comparten una única promesa en vuelo (*single-flight*) dentro de la ventana, coordinada mediante un cerrojo nativo entre pestañas (como *Web Locks API* o equivalente de la plataforma) para evitar ráfagas paralelas de renovación y colisiones de rotación de tokens. Si la renovación falla, todas las peticiones en espera rechazan con el mismo error tipado de sesión sin reintentos ciegos.
- **Sincronización de Sesión Entre Ventanas:** Los eventos críticos de autenticación (inicio de sesión, rotación de credencial y cierre de sesión) se difunden mediante un canal nativo entre contextos del mismo origen (`BroadcastChannel` o equivalente). Al recibir notificación de cierre o cambio de sesión, cada ventana cancela peticiones en vuelo, libera sus canales de tiempo real y purga su caché local de forma inmediata y determinista.

### 2.4. Contrato de Verificación de Concurrencia
- Toda implementación derivada de este plano debe cubrir con pruebas deterministas tres invariantes críticos:
  1. Idempotencia de doble invocación de `release` sin subdesbordamiento del contador ni cierre prematuro de canales compartidos.
  2. Respuestas desordenadas ante `AbortSignal` (una petición abortada que resuelve tarde jamás sobrescribe el estado de una consulta posterior).
  3. Preservación íntegra de datos locales cuando `isDirty` está activo ante `409 CONFLICT` o evento `deleted` en tiempo real.

## 3. Anti-Patrones Prohibidos
- ❌ **PROHIBIDO** usar un único socket singleton global que sobrescriba o cierre el canal de aplicación al abrir un canal específico de vista, o cerrar canales sin decrementar un contador de referencias verificado.
- ❌ **PROHIBIDO** sobrescribir silenciosamente formularios con `isDirty` ante eventos en tiempo real o reintentar automáticamente mutaciones `409 CONFLICT` forzando la última escritura.
- ❌ **PROHIBIDO** ignorar señales de cancelación (`AbortSignal`), lanzar renovaciones de token paralelas sin patrón *single-flight* ni cerrojo entre pestañas, o mantener sesiones o cachés vivos en ventanas secundarias tras un cierre de sesión.

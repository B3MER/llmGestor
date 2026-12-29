# Plano Genérico: Cliente HTTP y Transporte REST (`http_gateway`)

## 1. Triggers de Carga
- **Archivos**: `services/http*`, `services/api*`, `services/gateway*`, `services/transport*`
- **Intención**: `cliente http, transporte rest, primitiva de red, serialización http, timeout de red, cancelación http, normalización de errores http`

## 2. El Patrón Dorado (Golden Path)
El transporte REST se construye bajo el patrón **Gateway Delgado POO**, aprovechando al máximo las primitivas modernas nativas de red, codificación de URL y composición de señales de la plataforma para mantener un módulo compacto, auditable y libre de código artesanal redundante.

### 2.1. Evaluación de Primitiva Nativa vs. Cliente Ligero
- **Primitiva Moderna Primero:** Cuando la plataforma destino provee nativamente peticiones HTTP asíncronas, constructor estándar de parámetros de consulta y composición nativa de señales de tiempo límite y cancelación, se envuelven directamente en una única clase ligera (~100 líneas) sin agregar dependencias pesadas. Solo en entornos carentes de dichas primitivas modernas se adopta un cliente estándar minimalista de la industria.

### 2.2. Serialización, Tiempos Límite y Cancelación sin Boilerplate
- **Construcción Determinista de Consultas:** Usa el codificador estándar de parámetros de URL del entorno, omitiendo únicamente valores nulos o no definidos y preservando valores falsy válidos (`0`, booleano falso y cadena vacía).
- **Serialización Directa:** Serializa objetos de dominio a JSON asignando cabecera estándar, y delega contenedores binarios o multiparte directamente a la primitiva nativa sin alterar sus fronteras de contenido.
- **Composición Nativa de Cancelación y Timeout:** Combina la señal externa de cancelación del consumidor con la señal nativa de vencimiento por tiempo límite de la plataforma, evitando programar y limpiar temporizadores manuales artesanales cuando el motor nativo lo resuelve de forma segura.

### 2.3. Decodificación Segura y Normalización Única de Errores (`estado >= 400`)
- Maneja explícitamente respuestas sin contenido (`204`/`205` o cuerpo vacío) antes de parsear JSON.
- Convierte todo código HTTP `>= 400` y todo fallo de red, aborto o vencimiento de tiempo en la clase única e inmutable de error de servicio con estado numérico, código semántico estable (`TIMEOUT`, `NETWORK_ERROR`, `CANCELLED`, `UNAUTHORIZED`, `CONFLICT`, `VALIDATION_ERROR`, `SERVER_ERROR`), mapa opcional de errores por campo y cero textos de interfaz traducidos hardcoded.

## 3. Anti-Patrones Prohibidos
- ❌ **PROHIBIDO** reimplementar manualmente gestores complejos de temporizadores y escuchas de aborto cuando la plataforma ofrece composición y timeout nativos en sus señales de cancelación.
- ❌ **PROHIBIDO** incorporar librerías HTTP pesadas heredadas o mutar prototipos globales para operaciones estándar REST.
- ❌ **PROHIBIDO** resolver respuestas con `estado >= 400` como exitosas, silenciar fallos devolviendo objetos/listas vacías o incrustar textos traducidos de UI en la clase de error.

# Plano Genérico: Estándar WebSocket Granular (`ws_realtime`)

## 1. Triggers de Carga
- **Archivos**: `services/ws*`, `services/websocket*`, `services/realtime*`
- **Intención**: `websocket, tiempo real, máquina de estados ws, reconexión backoff, heartbeat, cola de suscripciones, bus de eventos tipados`

## 2. El Patrón Dorado (Golden Path)
El cliente de tiempo real implementa una **Máquina de Estados Finitos Compacta** y un **Bus Ligero de Eventos Tipados**, manteniendo alta cohesión, tamaño acotado y cero características especulativas (*KISS + YAGNI*).

### 2.1. Criterio de Herramienta Estándar vs. Envoltorio Nativo Delgado
- Si el servidor utiliza un protocolo estándar cubierto íntegramente por una librería consolidada y ligera del ecosistema, se adopta dicha librería.
- Si el servidor utiliza el protocolo WebSocket nativo con negociación previa de credencial efímera de un solo uso y códigos de cierre propios del dominio, se implementa un envoltorio directo y conciso sobre la primitiva WebSocket nativa del entorno, prohibiendo que supere la responsabilidad estricta de transporte y suscripción de canales.

### 2.2. Máquina de Estados Finitos y Reconexión Resiliente
1. **Cinco Estados Explícitos:** `disconnected > connecting > connected > reconnecting > closed`, protegidos por un único contador monotónico de secuencia que descarta eventos tardíos de conexiones reemplazadas.
2. **Reconexión con *Exponential Backoff + Jitter*:** Ante caídas involuntarias, programa un único temporizador con crecimiento exponencial acotado más variación aleatoria; reinicia el contador al conectar. Si recibe código de rechazo por autorización expirada, delega la renovación de sesión antes de reintentar (o pasa a `closed` si la sesión caducó), y detiene reintentos ante códigos terminales de permiso o ruta inexistente.
3. **Latido Acotado (*Heartbeat*):** Envía pulso periódico y vigila ventana de respuesta únicamente durante `connected`, limpiando ambos temporizadores inmediatamente al cambiar de estado.

### 2.3. Suscripciones Idempotentes y Desacoplamiento Total
- **Conjunto Único de Suscripciones:** Conserva un único conjunto deduplicado y acotado de identificadores activos (permitiendo conectar al canal base `0` cuando aún no existen entidades en pantalla para recibir creaciones raíz). Aprovecha la idempotencia del protocolo reenviando el conjunto activo al abrir la conexión, sin duplicar conjuntos paralelos ni construir colas salientes especulativas en desconexión.
- **Bus Desacoplado y Poda de Memoria:** Emite sobres inmutables validados hacia suscriptores internos (como el puente de caché), sin importar stores visuales ni motor de caché. Cada suscripción devuelve una clausura de limpieza que elimina entradas vacías al instante; el método destructor pasa a `closed` y vacía todos los observadores.

## 3. Anti-Patrones Prohibidos
- ❌ **PROHIBIDO** inflar el cliente WebSocket en un *god module* con colas salientes especulativas, mapas duplicados de estado o métodos redundantes de cierre.
- ❌ **PROHIBIDO** importar el cliente de caché, stores globales de interfaz o componentes visuales dentro del módulo WebSocket.
- ❌ **PROHIBIDO** reconectar en bucle infinito ante códigos terminales (`4403`/`4404` o sesión expirada), omitir *jitter* en la reconexión o dejar temporizadores activos fuera de `connected`/`reconnecting`.

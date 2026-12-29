# Plano Genérico: Caché Reactivo y Sincronización con WebSocket (`cache_sync`)

## 1. Triggers de Carga
- **Archivos**: `services/cache*`, `services/query*`, `services/sync*`
- **Intención**: `caché reactivo, claves canónicas de consulta, invalidación websocket, sincronización tiempo real, frescura de caché, evitar refetch en cascada`

## 2. El Patrón Dorado (Golden Path)
La gestión de caché asíncrono y su sincronización en tiempo real se rigen por la regla de **Delegación en Herramienta Estándar de la Industria + Puente Reactivo Delgado (KISS + DRY)**.

### 2.1. Prohibición de Reinventar el Motor de Caché
- **Adopción Obligatoria de Estándar Consolidado:** El almacenamiento reactivo de estado remoto, conteo de observadores, deduplicación de peticiones en vuelo, ventanas de frescura, recolección de basura y reintentos **deben delegarse en la librería estándar consolidada de la industria para el framework o lenguaje destino**.
- El código propio del proyecto en esta capa debe mantenerse mínimo y limitarse estrictamente a tres piezas ligeras:
  1. **Fábrica de Claves Canónicas:** Generador puro y determinista de claves jerárquicas (`[recurso]`, `[recurso, 'list', filtros_ordenados]`, `[recurso, 'detail', id]`) que evita cadenas literales dispersas en vistas.
  2. **Configuración de Políticas sobre el Motor Estándar:** Ventana de frescura moderada para recursos operativos sincronizados por WebSocket, frescura extendida/infinita para catálogos o datos estáticos de referencia, desactivación de recargas agresivas por foco y máximo un reintento exclusivo para fallos transitorios (`estado 0`, `502`, `503`, `504`; cero reintentos en cancelaciones o errores `4xx`).
  3. **Puente Ligero WebSocket ↔ Caché Estándar:** Mediador compacto que escucha el bus de eventos de `ws_realtime` y el evento de cierre de sesión de `config_auth` invocando directamente las primitivas de mutación e invalidación del motor estándar:
     - *Reconciliación Inmediata del Mutador:* Tras respuesta HTTP exitosa propia, actualiza el caché y suscribe nuevos identificadores raíz sin esperar al eco del socket.
     - *Eventos `created` / `updated` / `deleted`:* Actualiza quirúrgicamente listas y detalles en memoria (respetando monotonía de `version` y deduplicación por `id`), o invalida solo la rama afectada cuando la carga sea parcial; en `deleted`, remueve el detalle y desuscribe el identificador del socket.
     - *Reconexión sin Cascadas:* Coalesce en una ventana breve la invalidación exclusiva de consultas **activas** no estáticas tras reconectar el socket.
     - *Fin de Sesión:* Cancela consultas en vuelo, cierra el socket y vacía íntegramente el cliente de caché estándar.

## 3. Anti-Patrones Prohibidos
- ❌ **PROHIBIDO** programar desde cero motores artesanales de caché reactiva, conteo manual de referencias o recolectores de basura con temporizadores propios cuando existe una herramienta estándar de la industria en el ecosistema.
- ❌ **PROHIBIDO** dispersar claves literales en componentes visuales o suscribir vistas directamente al WebSocket para invalidar consultas manualmente.
- ❌ **PROHIBIDO** disparar invalidaciones globales indiscriminadas al reconectar el socket o conservar caché en memoria tras cerrar sesión.

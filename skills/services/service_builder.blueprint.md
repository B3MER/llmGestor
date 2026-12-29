# Plano Orquestador Universal de Servicios (`service_builder`)

## 1. Triggers de Carga
- **Archivos**: `skills/services/*.blueprint.md`, `services/**/*`, `service/**/*`
- **Intención**: `servicio, builder de servicios, orquestar servicios, capa de red, arquitectura de servicios, refactorizar servicios`

## 2. El Patrón Dorado (Golden Path)
El Orquestador de Servicios gobierna la capa de comunicación y estado remoto bajo arquitectura **POO (KISS + DRY)**, **Zero Fallbacks** y **presupuesto mínimo de recursos y complejidad**.

### Capa 0 — Evaluación de Estándares de la Industria y Primitivas Modernas (Anti-Reinvención)
Antes de escribir cualquier módulo de servicios en un proyecto destino, aplicar obligatoriamente esta matriz de decisión:
1. **Delegar Infraestructura Compleja en Estándares Consolidados:** Para motores con alta complejidad algorítmica y de concurrencia (como caché reactiva de estado remoto, deduplicación de consultas, políticas de frescura y recolección de basura en memoria), investigar e integrar la librería estándar líder de la industria en dicho ecosistema en lugar de construir un motor artesanal propio.
2. **Usar Primitivas Modernas de la Plataforma para Transporte Delgado:** Cuando la plataforma moderna ya provee primitivas nativas completas (peticiones HTTP estándar, composición nativa de señales de cancelación y vencimiento de tiempo, sockets bidireccionales y cerrojos de concurrencia), envolverlas directamente con clases cohesivas y ligeras sin añadir librerías redundantes ni reimplementar temporizadores manuales.
3. **Proporcionalidad y KISS (Cero Ceremonia):** Prohibido crear interfaces o clases base abstractas sin polimorfismo real (cuando solo existe una implementación concreta), archivos auxiliares sobredimensionados o características especulativas (*YAGNI*). Cada módulo debe ser breve, legible de principio a fin y acotado a una única responsabilidad real.

### Capa 1 — Separación Limpia en 3 Responsabilidades Cohesivas
1. **Transporte (HTTP y Tiempo Real):** Comunicación de red pura, serialización, tiempos límite, latidos y códigos de protocolo. Desconoce vistas, componentes y políticas de caché.
2. **Controlador de Recurso:** Operaciones CRUD parametrizadas por entidad sobre el transporte inyectado.
3. **Adaptador de Caché y Puente Reactivo:** Configuración del gestor estándar de caché del ecosistema y puente ligero de reconciliación con eventos WebSocket y sesión.

### Capa 2 — Contratos Deterministas, Cancelación y Cero Acoplamiento a UI
- **Determinismo (*Zero Fallbacks*):** Todo fallo de red, protocolo o configuración se propaga mediante una única clase inmutable de error de servicio con código semántico estable; jamás se silencian errores ni se devuelven colecciones u objetos vacíos falsos para ocultar fallos. Los valores falsy legítimos (`0`, booleano falso, texto vacío) se preservan por comparación estricta.
- **Cancelación Cooperativa Obligatoria:** Toda lectura y petición de transporte acepta señal de cancelación cooperativa vinculada al ciclo de vida del consumidor, distinguiendo abortos intencionales de errores operativos.
- **Cero Acoplamiento a Interfaz Gráfica:** Ningún módulo de servicio importa ni dispara notificaciones emergentes, diálogos modales ni textos traducidos hardcoded, y el contenedor raíz expone un único método de destrucción limpia para liberar canales y suscripciones.

## 3. Anti-Patrones Prohibidos
- ❌ **PROHIBIDO** reinventar desde cero motores de caché reactiva, recolectores de basura o gestores de señales compuestos cuando existen estándares probados de la industria o primitivas modernas nativas.
- ❌ **PROHIBIDO** generar *god modules* o capas ceremoniales de indirección (clases abstractas vacías, contenedores intermedios redundantes) que inflen el código y violen KISS.
- ❌ **PROHIBIDO** disparar alertas visuales, diálogos modales o mutar directamente componentes de interfaz desde la capa de servicios.
- ❌ **PROHIBIDO** silenciar excepciones con bloques de captura vacíos o devolver estructuras vacías ciegas ante fallos de red o servidor.

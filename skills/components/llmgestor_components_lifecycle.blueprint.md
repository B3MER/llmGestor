# Plano de Ciclo de Vida en llmGestor: Generación de Planos, Estructura de Proyecto y Prueba de Errores

## 1. Triggers de Carga
- **Archivos**: `~/llmGestor/skills/components/*.blueprint.md`, `components/**/*`, `project_responsability/**/*`
- **Intención**: `plano, blueprint, componente, implementar componente, actualizar plano, estructura de proyecto, probar errores`

## 2. Puntos Clave para Generar Planos de Cualquier Sistema (Meta-Reglas)
1. **Auditoría Previa de Anti-Patrones:** Antes de redactar cualquier plano, inspeccionar implementaciones reales para detectar violaciones de SRP (monolitos con exceso de props), código espagueti, acoplamiento a stores globales y duplicación entre plataformas.
2. **Evaluación Prioritaria de Estándares de la Industria (Prohibido Reinventar la Rueda):** Antes de diseñar o codificar subsistemas transversales complejos (caché reactiva y sincronización de estado remoto, validación estructural, virtualización, internacionalización o seguridad), investigar y adoptar la herramienta estándar consolidada de la industria en el ecosistema destino —o la primitiva moderna nativa de la plataforma cuando resuelva el problema directamente—, limitando el código propio al adaptador mínimo de integración.
3. **Gobernanza KISS, YAGNI y Límite contra God Modules:** Toda capa o clase debe justificar su existencia eliminando duplicación real (DRY). Quedan prohibidas las jerarquías ceremoniales sin polimorfismo activo, las colas o capacidades especulativas y los módulos sobredimensionados (*god modules*).
4. **Evaluación de Consenso y Opcionalidad:** Si un módulo solo resuelve una carencia de un toolkit puntual (ej. `Icon` cuando el entorno no hereda `currentColor`), declararlo como **plano opcional**, nunca obligatorio para todos los lenguajes.
5. **Agnosticismo Total (Sin Overfitting):** Los planos describen arquitectura, estados, slots y contratos sin incrustar código fuente, sin acoplarse a marcas de librerías específicas, sin colores literales y sin ramificar por sistema operativo (solo por *breakpoints* de viewport: `compact`, `medium`, `expanded`).
6. **Presupuesto de Recursos desde el Plano:** Todo plano que maneje colecciones o animaciones debe especificar desde el diseño virtualización/acotamiento de nodos, driver único de animación y respeto a `prefers-reduced-motion`.
7. **Desacoplamiento de Configuración:** Datos de navegación, diccionarios i18n y catálogos estáticos viven fuera de la vista raíz (en módulos `config/`), nunca hardcoded dentro de componentes de layout.

## 3. Reglas de Estructura de Proyecto y Responsabilidad (`llmGestor`)
1. **Registro de Subproyectos (`project_config.json`):** En monorepos, registrar cada subsistema de forma independiente (ej. `frontend`, `desktop-frontend`, `backend`) para evitar colisiones de rutas y contratos.
2. **Estándar de Inicialización (`initialization_standard.md`):** Todo subsistema ejecutable rumbo a producción debe definir su pipeline determinista en 5 fases:
   - **Fase 0 (Pre-montaje y Alias):** Configurar el alias canónico `@/* -> src/*` en el bundler (`vite.config.*`) y en `jsconfig.json`/`tsconfig.json` para que vistas y raíz importen vía `@/components` (usando el barrel `index`), manteniendo rutas relativas dentro de `src/components/` para evitar ciclos. Resolver tema antes del primer *paint* (anti-FOUC) y validar *fail-fast* de entorno.
   - **Fase 1 (Núcleo):** Manejadores globales de error síncrono/asíncrono (`errorHandler` + `unhandledrejection`) e hidratación previa al montaje.
   - **Fase 2 (Enrutador):** Carga perezosa (*lazy-loading*) de vistas secundarias y guardas globales (`beforeEach`) que aseguren inicialización completa.
   - **Fase 3 (Cascarón Raíz):** Manejo explícito de estado de error con reintento, estado de carga (`Skeleton`) y montaje del layout principal (`MenuBar` + `Header` + `<RouterView />`).
   - **Fase 4 (Seguridad Nativa):** Política CSP explícita en producción (prohibido `csp: null`) y mínimo privilegio en permisos/capacidades.
3. **Espejos Anatómicos 1:1:** Cada archivo clave (`main`, `App`, `router`, `stores`, `components`) debe tener su contrato en `project_responsability/<subsistema>/` declarando **QUÉ hace**, **QUÉ tiene PROHIBIDO** y su **Conformidad** con los planos.
4. **Documentación Aditiva:** Al documentar nuevos subsistemas en `README.md`, anexar al final sin alterar las secciones existentes de Docker o Backend.

## 4. Flujo de Implementación, Actualización y Cierre
1. **Resolución JIT:** Consultar `dispatcher.py` del proyecto destino para leer límites anatómicos y tokens semánticos.
2. **Línea Base:** Ejecutar `bench.py snapshot --label before` al refactorizar código existente.
3. **Orquestación por Builder y Agente UI/UX:** Aplicar `builder.blueprint.md`, `ui_ux_layout_agent.blueprint.md` (criterio espacial sin padding inflado y matriz de primitivas) y el plano de categoría correspondiente (nomenclatura `icon`, primitivas nativas, separación POO Vista/Lógica).
4. **Cierre y Paridad:**
   - Formatear con Prettier estándar (`printWidth: 100`, `tabWidth: 4`, `singleQuote: true`, `bracketSameLine: true`, `trailingComma: 'es5'` + plugin Tailwind).
   - Verificar **cero comentarios** en código fuente y **cero colores hardcoded**.
   - Validar con `universal_gatekeeper.py <archivo> --fix` y el build del proyecto (`vite build` / compilador destino). Si falta un toolchain nativo (ej. `cargo`/Rust), reportar el bloqueo exacto sin ocultarlo.
   - Comparar con `bench.py compare` y registrar en `log_recorder.py`.

## 5. Plano de Prueba de Errores (Contract & Resource Testing)
1. **Máquina de Estados Finitos:** Verificar prioridad estricta `Disabled > Error > Focused > Hover > Idle`; `Disabled` bloquea mutaciones y `Error` prevalece visualmente.
2. **Casos Borde de Datos:** Probar valores falsy válidos (`0`, `""`, `false`), límites `maxLength`, listas vacías `[]` y errores explícitos ante permisos o archivos inválidos.
3. **Auditoría de Recursos:** Confirmar limpieza de listeners/timers al desmontar, virtualización en listas y ausencia de re-renders en cascada.

## 6. Anti-Patrones Prohibidos
- ❌ **PROHIBIDO** incrustar código de un framework específico dentro de los planos de `skills/components/`.
- ❌ **PROHIBIDO** usar `leftIcon` (el estándar único es `icon`).
- ❌ **PROHIBIDO** aceptar fallos silenciosos en permisos, red o contratos de entrada.
- ❌ **PROHIBIDO** saltar o modificar tests existentes para forzar un `PASS`.
- ❌ **PROHIBIDO** reinventar motores de infraestructura (caché reactiva, recolección de basura, planificadores asíncronos, parsers) cuando exista una herramienta estándar madura en la industria o una primitiva nativa moderna en la plataforma destino.
- ❌ **PROHIBIDO** introducir sobre-ingeniería preventiva, capas de indirección ceremonial sin polimorfismo real o archivos monolíticos (*god modules*) que violen KISS.

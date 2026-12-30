# Orquestador Maestro y Harness Agéntico Multi-Proyecto — `llmGestor/init.md`

Este documento es el **Harness Central y Despachador Universal** para gestionar cualquier proyecto de software asistido por agentes.

---

## 1. Reglas Generales de Operación Multi-Proyecto

1. **Variables y No Hardcoding**:
   - Todo proyecto vive en su propio namespace aislado: `~/llmGestor/<nombre_proyecto>/`.
   - Prohibido acoplar reglas específicas de un proyecto al prompt global de `GEMINI.md`.
2. **Determinismo por Escenarios**:
   - Cada tarea debe encajar estrictamente en uno de los 3 escenarios descritos a continuación.
3. **Espejo Anatómico Monorepo (Canonical Repository Mirroring)**:
   - En repositorios multi-subsistema (ej. monorepos con `backend/` y `frontend/`, microservicios), la raíz canónica en `project_config.json` debe ser el directorio base del repositorio.
   - Las carpetas `project_responsability/`, `project_index/` y `project_logs/` deben reflejar la anatomía 1:1 desde dicha raíz (ej. `project_responsability/<subsistema>/<ruta_modulo>.md`), eliminando colisiones de nombres entre subsistemas.
   - Si se invoca un archivo sin el prefijo del subsistema (ej. `Registros/viewsets.py`), el despachador resuelve automáticamente el subsistema correspondiente mediante `subprojects`, pero mapea el contrato siempre al mirror canónico (`backend/Registros/viewsets.md`).
4. **Separación Estricta de Capas: Contrato Anatómico vs Patrón Dorado (Skills)**:
   - **`project_responsability/<ruta>.md` (LÍMITES ANATÓMICOS)**:
     * Responde exclusivamente al **QUÉ**: identidad, arquitectura, qué tiene permitido hacer y qué tiene estrictamente prohibido hacer (fronteras de dominio y delegación).
     * **PROHIBIDO** incrustar código de implementación, recetas técnicas de sincronización o duplicar contenido de skills dentro del contrato.
   - **`skills/<categoria>/<skill>.skill.md` (PATRÓN DORADO)**:
     * Responde exclusivamente al **CÓMO**: código de referencia (Golden Path), flujos técnicos, recetas de emisión/suscripción y anti-patrones.
   - **Vinculación Declarativa**: El contrato de responsabilidad simplemente declara su conformidad con las skills requeridas (ej. *"Debe cumplir con el protocolo de emisión de `realtime_sync.skill.md`"*), manteniendo un único punto canónico de verdad sin riesgo de desfasarse.
   - **Skill Transversal Permanente (`skills/standards/agentic_pragmatism_standards.skill.md`)**:
     * Aplica en **todo momento** (`Archivos: *`) sobre cualquier proyecto, plano o capa (Formularios, Vistas, Componentes, Red/Caché) para garantizar Lenguaje Ubicuo (DDD), SoC, SRP, SSOT, FSD y prevención de antipatrones.

---

## 2. Escenarios Operativos

### ESCENARIO 1: Intervención en Proyecto Existente (Día a Día)
* **Cuándo aplica**: Cuando el usuario solicita modificar, refactorizar o depurar un archivo de un proyecto registrado (ej. `alcoholimetro`).
* **Protocolo de Acción**:
  0. **Revisar Pizarrón de Notas del Proyecto (`PIZARRON.md`)**:
     Antes de continuar o planear cambios, leer `~/llmGestor/<nombre_proyecto>/PIZARRON.md` si existe para respetar avisos, relevos e inmutabilidades temporales entre agentes.
  1. **Despacho JIT y Resolución Retrospectiva**:
     El agente puede invocar el despachador de forma explícita o automática:
     ```bash
     # Modo 1: Resolución Retrospectiva Automática (Backward Path Traversal)
     python3 ~/llmGestor/scripts/dispatcher.py auto <ruta_archivo> "<intencion>"
     # O directamente:
     python3 ~/llmGestor/scripts/dispatcher.py <ruta_archivo> "<intencion>"

     # Modo 2: Sintaxis Clásica Explícita
     python3 ~/llmGestor/scripts/dispatcher.py <nombre_proyecto> <ruta_archivo> "<intencion>"
     ```
     **Algoritmo de Travesía Retrospectiva (`project_resolver.py`)**:
     - *Paso A*: Busca si el archivo ya está indexado directamente en algún proyecto registrado.
     - *Paso B*: Si no está indexado, escala por el árbol de directorios hacia atrás (`parents`) cotejando contra las raíces de `project_config.json`.
     - *Paso C (Ampliación Automática)*: Si un ancestro coincide con un proyecto registrado (ej. el backend de un monorepo como `Desktop/csa/backend`), **no crea un proyecto duplicado**: auto-amplía el proyecto existente creando su contrato en `project_responsability/` e indexándolo en `project_index/`.
     - *Paso D (Bootstrap Nuevo)*: Si llega a la raíz sin coincidencias, busca anclas de repositorio (`.git`, `package.json`, `manage.py`) y solicita o ejecuta `bootstrap_project.py`.
  2. El despachador entrega en ~400 tokens:
     - Límites anatómicos (`project_responsability/<ruta>.md`).
     - Historial de cambios recientes (`project_logs/<ruta>.log.md`).
     - Funciones canónicas aplicables (`project_functions/`).
     - Skills y patrones dorados (`skills/`).
  3. Ejecutar la modificación respetando los límites duros y sin tocar Git.
  4. **Verificación Estricta con Gatekeeper y Normas de Eficiencia**:
     - ❌ **ESTRICTAMENTE PROHIBIDO** ejecutar `tsc --noEmit` de forma global para validar un archivo.
     - ✅ **OBLIGATORIO** usar el gatekeeper universal, que ejecuta `tools/<lenguaje>/organizador_de_codigo`, verifica integridad de tests y filtra errores exclusivamente del archivo intervenido:
       ```bash
       python3 ~/llmGestor/core/universal_gatekeeper.py <ruta_archivo> --fix
       ```
     - **Las 3 Normas Inmutables**:
       1. **Prove the floor**: Si una petición es imposible, explicar el límite exacto con evidencia; toda optimización exige línea base previa (`bench.py snapshot --label before`).
       2. **Don't edit, skip, or delete any test**: Prohibido alterar, omitir (`.skip`) o eliminar archivos de test; `universal_gatekeeper.py` y `bench.py` bloquean cualquier tampering.
       3. **Time it with `bench.py`**: Toda mejora de rendimiento o reducción de lógica se mide antes y después con `python3 ~/llmGestor/bench/bench.py` (`snapshot` + `compare`).
       4. **Cero *Overfitting* (Regla Madre)**: Prohibido hardcodear nombres de funciones, listas cerradas o condiciones a medida en specs (Alloy/TLA+), extractores, tests o auditorías; todo debe descubrirse dinámicamente por propiedades universales.
       5. **Estándar de Nuevas Herramientas**: Toda herramienta nueva debe seguir el patrón **IR Universal + Adaptador**, rechazar falsos `PASS` (`status_code >= 400`, `INSUFFICIENT_SAMPLE`, `FLOOR_MISSING`), emitir JSON versionado y validarse contra código real sin contexto previo.
     - Sincronización multi-máquina del propio repo `llmgestor`: `python3 ~/llmGestor/scripts/sync_gestor.py -m "mensaje"`.
  5. **Manejo Determinista de Cola y Refinamientos**:
     - Para archivos en cola: `python3 ~/llmGestor/core/session_tracker.py <proyecto> lock/complete <ruta_archivo>`
     - Si se detecta una mejora o sobre-ingeniería en un archivo **ya completado**, se prohíbe reabrirlo en la cola principal. Se debe aplicar un lock transitorio de refinamiento para no romper la cadencia:
       ```bash
       python3 ~/llmGestor/core/session_tracker.py <proyecto> refine <ruta_archivo> [agent]
       # Aplicar cambio y verificar con gatekeeper
       python3 ~/llmGestor/core/session_tracker.py <proyecto> end_refine <ruta_archivo>
       ```
  6. Curar o enriquecer skills canónicos si se detecta un patrón o anti-patrón recurrente:
     ```bash
     python3 ~/llmGestor/scripts/refine_skill.py <nombre_proyecto> <categoria> <skill_name> --add-anti-patron "..."
     ```
  7. Al finalizar con 0 errores de compilación, registrar la caja negra:
     ```bash
     python3 ~/llmGestor/<nombre_proyecto>/scripts/log_recorder.py \
       "<ruta_archivo>" "<Titulo>" "<Zonas>" "<Cambio>" "<Motivo>" "0 errores, verificado."
     ```
  8. Si se crearon o modificaron archivos dentro de `~/llmGestor` (logs, skills, contratos o herramientas), sincronizar `~/llmGestor` al cierre de la tarea:
     ```bash
     python3 ~/llmGestor/scripts/sync_gestor.py -m "<resumen_conciso>"
     ```

---

### ESCENARIO 2: Inicialización de un Nuevo Proyecto (Bootstrap)
* **Cuándo aplica**: Cuando el usuario introduce un nuevo proyecto o repositorio en su entorno.
* **Protocolo de Acción**:
  1. Instanciar el esqueleto agéntico:
     ```bash
     python3 ~/llmGestor/scripts/bootstrap_project.py <nuevo_proyecto> [ruta_codigo_fuente]
     ```
  2. Generar el manifiesto de lógica de negocio en `~/llmGestor/<nuevo_proyecto>/PROJECT_RULES.md`:
     - Narrativa paso a paso del flujo del negocio desde el inicio hasta el fin.
     - Problemáticas operativas y legales del dominio.
     - Roadmap histórico y futuro.
  3. Establecer la taxonomía y límites de componentes en `responsability_rules_idea.md`.
  4. Poblar las carpetas `project_responsability/`, `project_index/` y `project_functions/`.

---

### ESCENARIO 3: Auditoría y Verificación de Paridad
* **Cuándo aplica**: Antes de entregas mayores o cuando se sospecha desfase documental (*drift*).
* **Protocolo de Acción**:
  1. Comprobar que cada archivo de código tenga su espejo `.md` en `project_responsability/`.
  2. Verificar que los imports del archivo coincidan con su tabla en `project_index/`.
  3. Corregir cualquier omisión para mantener la base de conocimiento 100% fiel al código.

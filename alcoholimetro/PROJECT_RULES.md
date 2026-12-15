# Manifiesto de Lógica de Negocio y Ciclo Operativo del Programa Conduce Sin Alcohol (CSA)

Este documento es la **fuente de verdad del dominio de negocio** para el proyecto `android-frontend`. Narra de principio a fin el funcionamiento operativo del programa, sus reglas legales, las problemáticas reales de campo y el roadmap del sistema.

---

## 1. Propósito Fundamental del Negocio

El programa **Conduce Sin Alcohol (CSA)** tiene como misión salvaguardar la vida de la ciudadanía mediante la disuasión, detección y remisión oportuna de conductores que operan vehículos bajo el influjo del alcohol en la vía pública.

La aplicación móvil `android-frontend` es una **herramienta táctica y forense de campo** operada directamente por oficiales de policía en puntos de revisión itinerantes durante la noche y el día. 

### Condiciones Reales de Operación en Calle:
* **Dispositivos móviles de gama económica**: Teléfonos asignados por corporaciones con procesadores y memoria RAM limitados. La app debe ejecutarse sin tirones, congelamientos de interfaz ni consumos excesivos de batería.
* **Conectividad móvil intermitente**: Los puntos de revisión pueden instalarse en túneles, periferias o zonas con baja cobertura celular.
* **Operación bajo estrés y rapidez**: Un oficial no puede perder tiempo lidiando con bloqueos de formularios o interfaces congeladas; la captura de un infractor debe ser fluida, segura y determinista.

---

## 2. El Ciclo de Vida Operativo Completo (Paso a Paso)

```mermaid
flowchart TD
    A["Fase 0: Parámetros Globales (SystemSettings)"] --> B["Fase 1: Apertura de Jornada"]
    B --> C["Fase 2: Módulo 3.1 - Puntos de Comisión y Personal de Alcoholímetro"]
    C --> D["Fase 3: Módulo 3.2 - Personal de Apoyo Policial"]
    D --> E["Fase 4: Módulo 3.3 - Pruebas, Infractores y Desahogo"]
    E --> F["Fase 5: Módulo 3.4 - Corte de Avanzada y Estadísticas"]
    F --> G["Fase 6: Cierre y Finalización de Jornada"]
```

---

### Fase 0: Gobernanza Global (`SystemSettings`)
Antes de cualquier actividad operativa, el sistema valida la configuración legal almacenada en la tabla singleton `SystemSettings`:
* **Umbrales legales de alcoholimetría**:
  * *Umbral General*: Grado de alcohol en aire espirado a partir del cual un ciudadano común es considerado infractor.
  * *Umbral Especial*: Cero tolerancia aplicable a conductores de transporte público, escolar, de carga o menores de edad.
* **Horarios operativos**: Ventanas horarias que delimitan la operación de los turnos Diurno y Nocturno.
* **Control de versión y mantenimiento**: Bloqueo preventivo de la aplicación cuando el servidor está en mantenimiento o la app requiere actualización obligatoria.

---

### Fase 1: Apertura de la Jornada
1. La jornada es la unidad temporal mayor del programa (generalmente una noche o un día festivo).
2. Un mando policial inicia la jornada asignándole un número consecutivo y fecha.
3. **Regla de negocio**: En todo momento solo puede existir **una única jornada activa** en el sistema.

---

### Fase 2: Módulo 3.1 — Despliegue de Puntos y Asignación de Personal
Una vez abierta la jornada, se distribuyen los puntos de revisión en la ciudad:
1. **Alta del Punto de Comisión (`ServiciosPuntoForm`)**:
   - Se especifica el tipo de servicio y turno (Diurno o Nocturno).
   - Se asienta la ubicación física: Sector policial (UPC), Cuadrante, Región, Código Postal (catálogo oficial) y Referencia física de la vialidad.
2. **Asignación de Personal de Alcoholímetro (`ServiciosPersonalForm`)**:
   - Cada punto requiere oficiales con roles asignados:
     * *Personal Responsable*: Mando a cargo del punto.
     * *Técnico Aplicador*: Oficial certificado para el uso del alcoholímetro evidencial.
     * *Operador*: Conductor de la unidad policial oficial asignada al punto.
     * *Entrevistador*: Oficial que atiende el primer contacto con el ciudadano.
   - Se vincula la patrulla o unidad vehicular oficial asignada al punto.
3. **Dinámica de Cambio de Punto (`cambio_punto`)**:
   - Durante la madrugada, por razones de seguridad o estrategia vial, un punto puede reubicarse.
   - Al ejecutar un cambio de punto, el registro anterior se marca con `servicio_activo = false`, se hereda la clave de servicio y se abre una nueva comisión activa en la nueva coordenada. Todo el historial previo de pruebas y conductores queda protegido.

---

### Fase 3: Módulo 3.2 — Personal de Apoyo Policial (`puntoGestion`)
Para garantizar la seguridad perimetral de los oficiales y regular el tránsito, se incorporan agrupamientos de apoyo:
1. **Asignación de Apoyo (`GestionApoyoForm`)**:
   - Se registran elementos de sectores territoriales (UPC), Policía Metropolitana (UPM) y agrupamiento femenil (Ateneas).
   - Se capturan número de empleado, cargo y placas del vehículo policial de apoyo.

---

### Fase 4: Módulo 3.3 — Incidencias, Pruebas y Desahogo Legal (`puntoIncidencias`)
Es el núcleo legal y de derechos humanos del programa:
1. **Primer Filtro (AlcohoStop)**:
   - El entrevistador aproxima el bastón sensor pasivo al conductor para detectar vapores de alcohol.
2. **Segundo Filtro: Prueba Evidencial (`IncidenciasTicketForm`)**:
   - Si se detecta alcohol o el conductor muestra signos evidentes, pasa a la cabina móvil.
   - El técnico aplicador realiza la prueba con pipeta desechable en el alcoholímetro de precisión, el cual emite un ticket impreso con número de serie, fecha, hora y grado de alcohol en mg/L.
3. **Evaluación de Infractor (`esInfractor`)**:
   - Se evalúa determinísticamente:
     * ¿Supera el umbral de `SystemSettings`? -> Infractor.
     * ¿El conductor es renuente a realizar la prueba? -> Infractor por ley.
     * ¿Cuenta con boleta de remisión ministerial? -> Infractor.
4. **Registro Forense del Infractor (`IncidenciasConductorForm`)**:
   - Captura de identidad (CURP, RFC, fecha de nacimiento, estado emisor).
   - Ficha antropométrica obligatoria: estatura, complexión, sexo, tez, vestimenta y rasgos distintivos.
   - Fotografía del infractor comprimida en cliente.
5. **Registro del Vehículo Ciudadano (`IncidenciasVehiculoForm`)**:
   - Placas, estado emisor, marca, submarca, modelo, color y fotografías de inventario del vehículo.
6. **Mecanismo de Desahogo del Infractor y Vehículo**:
   * **Conductor Designado (`IncidenciasOntarioForm` - Designado)**: Si el infractor presenta a un acompañante o familiar sobrio con licencia vigente, se le entrega el vehículo bajo acta de entrega.
   * **Remisión al Juzgado Cívico / MP (`IncidenciasRemisionForm`)**: Si no hay conductor designado o el infractor cometió delitos concurrentes, es trasladado al Juzgado Cívico o Ministerio Público correspondiente con custodia policial.
   * **Arribo a Corralón Ontario (`IncidenciasOntarioForm` - Ontario)**: El vehículo es remolcado por una grúa autorizada hacia el depósito vehicular (corralón) correspondiente, registrando inventario y hora de salida/arribo.

---

### Fase 5: Módulo 3.4 — Corte y Avanzada de Jornada (`puntoAvanzada`)
1. **Consolidación de Estadísticas (`AvanzadaForm`)**:
   - Registro del total de entrevistas AlcohoStop realizadas desglosadas por género (hombres y mujeres).
2. **Desglose por Tipo de Transporte (`AvanzadaTransporteForm`)**:
   - Conteo clasificado de vehículos entrevistados: particulares, taxis, transporte público, transporte de carga y motocicletas.
   - **Regla de integridad**: La suma de vehículos por tipo de transporte no puede exceder el total de AlcohoStop registrado.

---

### Fase 6: Cierre y Finalización de Jornada
1. Al concluir el turno operativo, el mando procede al cierre de la jornada.
2. **Candado de Cierre (`esServicioIncompleto`)**:
   - El sistema audita todos los puntos activos. Si algún punto tiene campos obligatorios vacíos (sector, cuadrante, región, etc.), el cierre se bloquea y se emite una alerta detallando los puntos con omisiones.
3. Una vez validados todos los puntos, la jornada se marca como inactiva (`jornada_activa = false`).

---

## 3. Problemáticas Críticas Resueltas en la Arquitectura

1. **Protección contra Pérdida de Datos en Campo**:
   - Los datos deben persistir de inmediato. Las consultas se sincronizan mediante WebSockets (`wsService`), permitiendo que el centro de mando y los oficiales en calle vean las actualizaciones en tiempo real.
2. **Prohibición de Eliminación con Registros Huérfanos**:
   - Ningún punto de comisión puede ser borrado de la base de datos si ya tiene conductores, vehículos o pruebas registradas, protegiendo la cadena de custodia legal.
3. **Privilegios de Modificación Extraordinaria**:
   - Los usuarios operativos estándar tienen estrictamente prohibido alterar puntos cerrados o finalizados.
   - Los administradores (`is_superuser`) cuentan con facultad de modificación extraordinaria, pero la interfaz exige confirmación explícita mediante alerta para evitar accidentes.

---

## 4. Roadmap del Proyecto

* **Fase 1 (Completada)**: Migración de infraestructura desde Vue hacia React Native 0.88 con Expo 58.
* **Fase 2 (En Curso)**:
  - Eliminación de sobreingeniería y contratos obsoletos (`id`, `fetchData` manual).
  - Adopción de componentes *Dumb* puros y optimización de render para dispositivos de bajos recursos.
  - Implementación del Harness Agéntico (`llmGestor`) con índices y contratos de responsabilidad.
* **Fase 3 (Futura)**:
  - Modo Offline-First con base de datos local SQLite / WatermelonDB para garantizar captura continua en zonas sin cobertura celular, con sincronización por lotes en segundo plano.

# Orquestador y Despachador de Contexto Agéntico — `init.md`

Este archivo es el **punto de entrada operativo (*Entry Point*)** para cualquier agente de IA que intervenga el proyecto `alcoholimetro`. Su objetivo es gobernar el ciclo de vida de cada tarea con **precisión determinista y cero contaminación de contexto**.

---

## 1. Protocolo de Inicio de Tarea (JIT Context Retrieval)

Antes de continuar o planear cualquier cambio, el agente debe revisar **`~/llmGestor/alcoholimetro/PIZARRON.md`** (notas y restricciones vigentes entre agentes, incluidas inmutabilidades temporales).

Cuando el usuario solicite crear, modificar o refactorizar un archivo en el proyecto, el agente debe ejecutar inmediatamente:

```bash
python3 ~/llmGestor/scripts/dispatcher.py alcoholimetro <ruta_relativa_archivo> "<intencion_o_area>"
```

*Ejemplo*:
```bash
python3 ~/llmGestor/scripts/dispatcher.py alcoholimetro android-frontend/App/view/jornadas/serviciosPersonal/ServiciosPersonalForm.tsx "combos y opciones"
```

El script retornará en un solo bloque estructurado (~400 tokens):
1. **Límites Anatómicos (`project_responsability`)**: Qué tiene permitido hacer y qué tiene estrictamente prohibido.
2. **Caja Negra Reciente (`project_logs`)**: Las últimas modificaciones realizadas sobre el archivo para evitar regresiones.
3. **Funciones Canónicas en Scope (`project_functions`)**: Las utilidades exactas que debe consumir, evitando reinventar código.

---

## 2. Reglas de Ejecución durante el Desarrollo

1. **Aislamiento de Scope (Profundidad = 1)**:
   - El agente tiene estrictamente prohibido abrir archivos fuera del scope delimitado por el despachador.
2. **Uso Exclusivo de Funciones Canónicas**:
   - Toda necesidad técnica cubierta por `project_functions/` debe importarse directamente de su archivo canónico.
3. **Cero Comentarios y Cero Fallbacks**:
   - Reglas inmutables de `GEMINI.md`: cero comentarios en el código, cero fallbacks ciegos y cero errores de TypeScript.
4. **Skill Transversal de Estandarización y DDD**:
   - Cumplir en todo momento con `~/llmGestor/skills/standards/agentic_pragmatism_standards.skill.md` (Lenguaje Ubicuo de DDD, SoC, SRP, SSOT, FSD y evaluación de antipatrones por capa).
5. **Git de Solo Lectura**:
   - Prohibido alterar el estado de Git (`git add`, `git commit`, `git checkout`).

---

## 3. Protocolo de Cierre de Tarea (Definition of Done)

Una vez completada la modificación y verificado con `python3 ~/llmGestor/core/universal_gatekeeper.py <ruta_archivo> --fix` (**0 errores** y sin alterar tests):

1. **Registrar la modificación en la Caja Negra**:
   ```bash
   python3 ~/llmGestor/alcoholimetro/scripts/log_recorder.py \
     "<ruta_relativa_archivo>" \
     "<Titulo_de_la_accion>" \
     "<Zonas_afectadas_en_codigo>" \
     "<Descripcion_del_cambio>" \
     "<Motivo_tecnico_o_de_negocio>" \
     "0 errores en tsc, verificado."
   ```

2. **Actualizar el Índice si hubo nuevos imports**:
   - Si se agregaron dependencias o imports externos, actualizar la tabla en `project_index/<ruta>.md`.

3. **Reportar al Usuario**:
   - Indicar las zonas intervenidas, los contratos respetados y el resultado del type-check.

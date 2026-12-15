# Orquestador y Despachador de Contexto Agéntico — `init.md`

Este archivo es el **punto de entrada operativo (*Entry Point*)** para cualquier agente de IA que intervenga el proyecto `alcoholimetro`. Su objetivo es gobernar el ciclo de vida de cada tarea con **precisión determinista y cero contaminación de contexto**.

---

## 1. Protocolo de Inicio de Tarea (JIT Context Retrieval)

Cuando el usuario solicite crear, modificar o refactorizar un archivo en el proyecto, el agente debe ejecutar inmediatamente:

```bash
python3 ~/llmGestor/alcoholimetro/scripts/scope_resolver.py <ruta_relativa_archivo> "<intencion_o_area>"
```

*Ejemplo*:
```bash
python3 ~/llmGestor/alcoholimetro/scripts/scope_resolver.py App/view/jornadas/serviciosPersonal/ServiciosPersonalForm.tsx "combos y opciones"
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
4. **Git de Solo Lectura**:
   - Prohibido alterar el estado de Git (`git add`, `git commit`, `git checkout`).

---

## 3. Protocolo de Verificación y Cierre de Tarea (Definition of Done)

1. **Verificación Estricta con Gatekeeper**:
   - ❌ Prohibido ejecutar `tsc --noEmit` de forma global para un solo archivo.
   - ✅ Ejecutar `python3 ~/llmGestor/core/universal_gatekeeper.py <ruta_archivo>`. Debe retornar `"status": "PASS", "error_count": 0`.

2. **Gestión de Cola y Refinamientos**:
   - En flujo regular: `python3 ~/llmGestor/core/session_tracker.py alcoholimetro complete "<ruta_archivo>"`.
   - Si se trata de un refinamiento o corrección de sobre-ingeniería sobre un archivo ya entregado, usar el lock transitorio para no alterar la cola:
     `python3 ~/llmGestor/core/session_tracker.py alcoholimetro end_refine "<ruta_archivo>"`.

3. **Registrar la modificación en la Caja Negra**:
   ```bash
   python3 ~/llmGestor/alcoholimetro/scripts/log_recorder.py \
     "<ruta_relativa_archivo>" \
     "<Titulo_de_la_accion>" \
     "<Zonas_afectadas_en_codigo>" \
     "<Descripcion_del_cambio>" \
     "<Motivo_tecnico_o_de_negocio>" \
     "0 errores en gatekeeper, verificado."
   ```

4. **Actualizar el Índice si hubo nuevos imports**:
   - Si se agregaron dependencias o imports externos, actualizar la tabla en `project_index/<ruta>.md`.

5. **Reportar al Usuario**:
   - Indicar las zonas intervenidas, los contratos respetados y el resultado del type-check.

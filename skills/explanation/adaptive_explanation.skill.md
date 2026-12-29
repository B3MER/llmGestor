# Skill: Explicación Adaptativa (`adaptive_explanation`)

## 1. Triggers de Carga
- Intención: explicar un concepto, flujo, error, decisión técnica o propuesta de cambio; responder dudas de comprensión o profundidad.
- Alcance: cualquier proyecto, lenguaje o capa técnica.

## 2. Invariantes Universales
1. **Evidencia primero (cero ejemplos inventados)**: inspeccionar el código, contrato o configuración real antes de explicar.
2. **Separar alcance de comprensión**: si hay desalineación sobre *qué* se pidió, corregir el alcance primero; si hay duda sobre *cómo funciona*, adaptar la explicación.
3. **Progresión de concreto a abstracto**: partir de la idea simple, anclarla al comportamiento observable del sistema y solo después introducir el término técnico estándar.
4. **Explicar el *por qué*, no solo el *qué***: todo mecanismo o propuesta debe indicar qué problema resuelve, qué pasa si falta y qué trade-off implica.
5. **Vocabulario canónico**: las analogías son únicamente puente cognitivo; nunca reemplazan los nombres técnicos reales en código ni en conclusiones.
6. **Claridad visual**: estructurar con jerarquía breve y escaneable acorde al tipo de solicitud (pasos para flujos, contraste para decisiones, prosa clara para conceptos).

## 3. Ejes Adaptativos
Seleccionar el grado de profundidad según la necesidad de la pregunta:
- **Conceptual** — idea central en lenguaje llano, concepto estándar equivalente y analogía breve cuando el mecanismo no sea intuitivo.
- **Funcional** — entradas, salidas, responsabilidad exacta y contraste entre caso válido y caso que falla.
- **Trazable** — recorrido extremo a extremo sobre archivos reales, mostrando cada transformación hasta el punto exacto donde ocurre el efecto o fallo.
- **Decisional** — problema actual, cambio propuesto, beneficios, costos/riesgos y límites explícitos antes de mutar estado.

## 4. Anti-Patrones Prohibidos
- Encadenar jerga técnica sin definir la función de cada pieza en el contexto actual.
- Proponer o justificar cambios sin evidencia verificada ni análisis de impacto.
- Saltar directamente a un parche ocultando la causa raíz o la secuencia que lo produjo.
- Mezclar metáforas con nomenclatura técnica real.
- Presentar muros de texto plano sin estructura o forzar tablas cuando no aportan claridad.

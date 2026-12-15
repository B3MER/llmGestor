# Contrato Anatómico de Responsabilidad: AlcoholimetroServicioHeader.tsx

## 1. Identidad y Clasificación
- **Ruta**: `App/view/jornadas/Comunes/AlcoholimetroServicioHeader.tsx`
- **Descripción**: Cabecera y Acciones Globales de Punto de Servicio
- **Tipo Arquitectónico**: `Action Header`

---

## 2. Qué TIENE PERMITIDO HACER (Alcance Máximo)
- Mostrar indicadores de estado de jornada y turno.
- Ofrecer botones de acción de nivel de módulo (Iniciar, Finalizar, Cambiar Punto).
- Ejecutar validaciones de alto nivel como esServicioIncompleto.

---

## 3. Qué TIENE ESTRICTAMENTE PROHIBIDO HACER
- ❌ PROHIBIDO renderizar listados de registros o formularios.

---

## 4. Protocolo de Ejecución para el Agente
1. **Revisión de Contrato**: Comprueba que la intervención solicitada encaje estrictamente en los puntos de la sección 2.
2. **Revisión de Prohibiciones**: Verifica que el código propuesto no incurra en ninguna de las prohibiciones de la sección 3.
3. **Consulta de Archivos Hermanos**: Si este archivo tiene el sufijo `{arch_type.replace(' ', '')}`, consulta los archivos homólogos en `responsability/` y `project_index/` para replicar el mismo patrón arquitectónico.
4. **Cero Errores y Cero Deuda**: Al finalizar, verifica que no se introduzcan dependencias no canónicas ni comentarios en el código.

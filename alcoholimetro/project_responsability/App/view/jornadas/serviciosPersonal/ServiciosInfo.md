# Contrato Anatómico de Responsabilidad: ServiciosInfo.tsx

## 1. Identidad y Clasificación
- **Ruta**: `App/view/jornadas/serviciosPersonal/ServiciosInfo.tsx`
- **Descripción**: Modal de Detalle de Servicio en Modo Solo Lectura (3.1)
- **Tipo Arquitectónico**: `Read-only Detail`

---

## 2. Qué TIENE PERMITIDO HACER (Alcance Máximo)
- Renderizar el resumen de datos del registro en un Sheet modal.
- Proveer botones de edición o eliminación delegando en callbacks (onEdit, onDelete).

---

## 3. Qué TIENE ESTRICTAMENTE PROHIBIDO HACER
- ❌ PROHIBIDO incluir campos de formulario o inputs editables.
- ❌ PROHIBIDO mutar directamente el estado o ejecutar mutaciones.

---

## 4. Protocolo de Ejecución para el Agente
1. **Revisión de Contrato**: Comprueba que la intervención solicitada encaje estrictamente en los puntos de la sección 2.
2. **Revisión de Prohibiciones**: Verifica que el código propuesto no incurra en ninguna de las prohibiciones de la sección 3.
3. **Consulta de Archivos Hermanos**: Si este archivo tiene el sufijo `{arch_type.replace(' ', '')}`, consulta los archivos homólogos en `responsability/` y `project_index/` para replicar el mismo patrón arquitectónico.
4. **Cero Errores y Cero Deuda**: Al finalizar, verifica que no se introduzcan dependencias no canónicas ni comentarios en el código.

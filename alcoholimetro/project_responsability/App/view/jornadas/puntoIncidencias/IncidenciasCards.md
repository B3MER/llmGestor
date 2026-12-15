# Contrato Anatómico de Responsabilidad: IncidenciasCards.tsx

## 1. Identidad y Clasificación
- **Ruta**: `App/view/jornadas/puntoIncidencias/IncidenciasCards.tsx`
- **Descripción**: Virtualizador de Lista de Pruebas e Incidencias (3.3)
- **Tipo Arquitectónico**: `List Virtualizer`

---

## 2. Qué TIENE PERMITIDO HACER (Alcance Máximo)
- Renderizar el componente FlatList optimizado para dispositivos de bajos recursos.
- Gestionar barras de búsqueda o filtros rápidos locales en memoria.
- Mostrar ListEmptyComponent mediante <Empty />.

---

## 3. Qué TIENE ESTRICTAMENTE PROHIBIDO HACER
- ❌ PROHIBIDO realizar peticiones de red o suscripciones WebSocket.
- ❌ PROHIBIDO contener mutaciones de datos.
- ❌ PROHIBIDO pintar directamente los detalles de la fila (debe usar el componente *Card correspondiente).

---

## 4. Protocolo de Ejecución para el Agente
1. **Revisión de Contrato**: Comprueba que la intervención solicitada encaje estrictamente en los puntos de la sección 2.
2. **Revisión de Prohibiciones**: Verifica que el código propuesto no incurra en ninguna de las prohibiciones de la sección 3.
3. **Consulta de Archivos Hermanos**: Si este archivo tiene el sufijo `{arch_type.replace(' ', '')}`, consulta los archivos homólogos en `responsability/` y `project_index/` para replicar el mismo patrón arquitectónico.
4. **Cero Errores y Cero Deuda**: Al finalizar, verifica que no se introduzcan dependencias no canónicas ni comentarios en el código.

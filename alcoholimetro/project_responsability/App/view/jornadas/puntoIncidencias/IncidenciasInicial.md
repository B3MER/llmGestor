# Contrato Anatómico de Responsabilidad: IncidenciasInicial.tsx

## 1. Identidad y Clasificación
- **Ruta**: `App/view/jornadas/puntoIncidencias/IncidenciasInicial.tsx`
- **Descripción**: Pantalla Orquestadora de Incidencias y Pruebas (3.3)
- **Tipo Arquitectónico**: `Smart Container`

---

## 2. Qué TIENE PERMITIDO HACER (Alcance Máximo)
- Orquestar la pantalla principal suscribiendo consultas TanStack Query condicionadas a foco (enabled: isFocused).
- Gestionar conexiones y listeners WebSocket (registrosService.onResource) limpiándolos al desenfocar.
- Administrar estados de apertura y cierre de modales de formularios y detalle.
- Mantener IDs seleccionados para edición o inspección.

---

## 3. Qué TIENE ESTRICTAMENTE PROHIBIDO HACER
- ❌ PROHIBIDO renderizar campos de formulario directamente en su JSX (debe delegarlo a *Form).
- ❌ PROHIBIDO definir queries sin enabled: isFocused en pantallas de pestañas.
- ❌ PROHIBIDO usar banderas booleanas manuales useState(false) para RefreshControl (debe derivar de isRefetching).

---

## 4. Protocolo de Ejecución para el Agente
1. **Revisión de Contrato**: Comprueba que la intervención solicitada encaje estrictamente en los puntos de la sección 2.
2. **Revisión de Prohibiciones**: Verifica que el código propuesto no incurra en ninguna de las prohibiciones de la sección 3.
3. **Consulta de Archivos Hermanos**: Si este archivo tiene el sufijo `{arch_type.replace(' ', '')}`, consulta los archivos homólogos en `responsability/` y `project_index/` para replicar el mismo patrón arquitectónico.
4. **Cero Errores y Cero Deuda**: Al finalizar, verifica que no se introduzcan dependencias no canónicas ni comentarios en el código.

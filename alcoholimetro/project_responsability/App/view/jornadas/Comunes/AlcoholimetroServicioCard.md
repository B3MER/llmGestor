# Contrato Anatómico de Responsabilidad: AlcoholimetroServicioCard.tsx

## 1. Identidad y Clasificación
- **Ruta**: `App/view/jornadas/Comunes/AlcoholimetroServicioCard.tsx`
- **Descripción**: Tarjeta Presentacional de Comisión/Punto de Servicio
- **Tipo Arquitectónico**: `Dumb Component`

---

## 2. Qué TIENE PERMITIDO HACER (Alcance Máximo)
- Renderizar su interfaz pasiva en función estricta de sus props.
- Emitir eventos al padre mediante callbacks tipados (onChange, onPress).
- Manejar estados puramente visuales internos no críticos (ej. visibilidad de contraseña, apertura interna si no es controlado).

---

## 3. Qué TIENE ESTRICTAMENTE PROHIBIDO HACER
- ❌ PROHIBIDO realizar llamadas de red (useQuery, useMutation, axios, fetch).
- ❌ PROHIBIDO gestionar stores globales (Zustand, Redux).
- ❌ PROHIBIDO manejar temporizadores o debounce asíncronos hacia APIs externas.
- ❌ PROHIBIDO recibir o exigir la prop obsoleta 'id'.

---

## 4. Protocolo de Ejecución para el Agente
1. **Revisión de Contrato**: Comprueba que la intervención solicitada encaje estrictamente en los puntos de la sección 2.
2. **Revisión de Prohibiciones**: Verifica que el código propuesto no incurra en ninguna de las prohibiciones de la sección 3.
3. **Consulta de Archivos Hermanos**: Si este archivo tiene el sufijo `{arch_type.replace(' ', '')}`, consulta los archivos homólogos en `responsability/` y `project_index/` para replicar el mismo patrón arquitectónico.
4. **Cero Errores y Cero Deuda**: Al finalizar, verifica que no se introduzcan dependencias no canónicas ni comentarios en el código.

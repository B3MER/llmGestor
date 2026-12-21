# Registro de Modificaciones: IncidenciasInfo.tsx

### [2026-12-08 09:06] — Retrieve de edición y respaldo sin WebSocket
- **Zonas afectadas**: remisionEdit, ontarioEdit, designadoEdit, handleRemisionSuccess, handleOntarioSuccess
- **Cambio realizado**: Consultas retrieve por ID al abrir edición e invalidación de jornada-prueba cuando WS no está conectado
- **Motivo**: Alinear edición con formato O y mantener UI sincronizada sin WS
- **Estado**: Completado

### [2026-12-08 10:30] — Iconos en Pills
- **Zonas afectadas**: Pills de tabs
- **Cambio realizado**: Agregados iconos FileText, User y Car a General, Conductor y Vehículo
- **Motivo**: Homologación visual de Pills con iconos
- **Estado**: Completado

### [2026-12-10 10:23] — Memoizacion de IncidenciasInfo
- **Zonas afectadas**: export default
- **Cambio realizado**: Envuelve IncidenciasInfo con memo()
- **Motivo**: Evitar re-renders innecesarios al editar registros
- **Estado**: Completado

### [2026-12-01 10:18] — Uso de obtenerDescripcionO en filas de detalle
- **Zonas afectadas**: IncidenciasInfo.tsx
- **Cambio realizado**: Normalizacion de campos de catalogo en Row con obtenerDescripcionO
- **Motivo**: Eliminar errores TS y proteger render en 3.4
- **Estado**: 0 errores

### [2026-12-04 13:39] — Usar item.es_infractor del backend
- **Zonas afectadas**: RegistroInformacion
- **Cambio realizado**: Eliminar esRegistroInfractor duplicada y leer item.es_infractor
- **Motivo**: Fuente unica de verdad en backend
- **Estado**: ok

### [2026-12-11 14:06] — Deshabilitar remisión persona/vehículo en web
- **Zonas afectadas**: puedeEnviar, handleSend y formularios
- **Cambio realizado**: Deshabilitado botón y montaje de IncidenciasRemisionForm e IncidenciasOntarioForm cuando Platform.OS === 'web'
- **Motivo**: Mantener módulo 3.3 en PC como solo lectura
- **Estado**: OK

### [2026-12-15 09:14] — Inline de variables y funciones de un solo uso (A.2)
- **Zonas afectadas**: Componente/utilidad
- **Cambio realizado**: Se eliminaron variables, wrappers y constantes de un solo uso pasandolas inline
- **Motivo**: Simplificacion sin afectar memoizacion ni logica de negocio
- **Estado**: OK

### [2026-12-21 11:19] — UX P2: min-w-0 en nombreConductor
- **Zonas afectadas**: IncidenciasInfo
- **Cambio realizado**: Agregado min-w-0 al contenedor flex-1 del nombre.
- **Motivo**: Garantizar wrap en web
- **Estado**: PASS

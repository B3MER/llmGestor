# Registro de Modificaciones: ServiciosInfo.tsx

### [2026-12-10 10:14] — Memoizacion de ServiciosInfo
- **Zonas afectadas**: personalAsignado y export default
- **Cambio realizado**: Memoiza personalAsignado con useMemo y envuelve componente con memo()
- **Motivo**: Evitar re-render al abrir formulario de personal
- **Estado**: Completado

### [2026-12-04 13:33] — Usar ComisionList y JornadaPersonalList
- **Zonas afectadas**: GestionInfoProps
- **Cambio realizado**: Reemplazar *Read por *List y leer comisionActiva.servicio directo
- **Motivo**: Eliminar obtenerDescripcionO innecesario en listado
- **Estado**: ok

### [2026-12-18 13:03] — Renderizar personal asignado en WebCardGrid cols=2 en web
- **Zonas afectadas**: ServiciosInfo
- **Cambio realizado**: Envuelto AlcoholimetroPersonal en WebCardGrid cols=2 cuando Platform.OS === 'web'
- **Motivo**: Evitar tarjetas gigantes de 1 columna en detalle web de 3.1
- **Estado**: PASS

### [2026-12-21 11:19] — UX P2: preservar borde dia/noche
- **Zonas afectadas**: ServiciosInfo
- **Cambio realizado**: Retirado border-l-static que sobreescribia el borde semantico de AlcoholimetroServicio.
- **Motivo**: Consistencia de turno en detalle
- **Estado**: PASS

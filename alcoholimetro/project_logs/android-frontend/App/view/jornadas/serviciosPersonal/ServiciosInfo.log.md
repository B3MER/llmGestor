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

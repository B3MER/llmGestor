# Registro de Modificaciones: InfoCard.tsx

### [2026-12-15 09:33] — Limpieza A.2 en components
- **Zonas afectadas**: Componente
- **Cambio realizado**: Se eliminaron imports/props sin uso y se pasaron inline variables y wrappers de un solo uso
- **Motivo**: Simplificacion sin afectar memoizacion ni API publica
- **Estado**: OK

### [2026-12-21 11:12] — UX P0: badge static y wrap en sm
- **Zonas afectadas**: InfoCard
- **Cambio realizado**: Cambiado badge index a bg-static y habilitado numberOfLines=2 en size='sm'.
- **Motivo**: Evitar truncado de KPIs en movil estrecho
- **Estado**: PASS

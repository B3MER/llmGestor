# Registro de Modificaciones: UnidadesInfo.web.tsx

### [2026-12-17 14:54] — Modal de detalle de unidad con imagen y ficha tecnica
- **Zonas afectadas**: UnidadesInfoWeb
- **Cambio realizado**: Creado Sheet de informacion de unidad mostrando imagen principal/galeria de media, badges y datos completos
- **Motivo**: Permitir consultar detalle e imagen al dar clic en una fila de la tabla
- **Estado**: PASS

### [2026-12-17 14:55] — Usar footer nativo onCancel/onSend y loadingSkeleton de Sheet
- **Zonas afectadas**: Sheet en UnidadesInfoWeb
- **Cambio realizado**: Reemplazados botones y skeleton manuales por props nativas de Sheet (onCancel, textCancel, onSend, textSend, iconSend, loadingSkeleton)
- **Motivo**: Homologar acciones de modal con el componente Sheet del proyecto
- **Estado**: PASS

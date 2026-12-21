# Registro de Modificaciones: viewsets.py

### [2026-12-16 09:15] — Row lock select_for_update en GrupoViewSet y RegistroViewSet
- **Zonas afectadas**: GrupoViewSet.update y RegistroViewSet.update
- **Cambio realizado**: Movida lectura de instancia dentro de transaction.atomic con select_for_update()
- **Motivo**: Prevenir lost update en actualizaciones concurrentes
- **Estado**: PASS

# Registro de Modificaciones: Image.tsx

### [2026-12-10 10:05] — recyclingKey en ExpoImage
- **Zonas afectadas**: renderContent
- **Cambio realizado**: Agrega recyclingKey={resolvedUri ?? undefined} en ExpoImage
- **Motivo**: Evitar parpadeo de imagenes al reciclar celdas en FlatList
- **Estado**: Completado

### [2026-12-10 10:34] — Cache en disco en ExpoImage
- **Zonas afectadas**: renderContent
- **Cambio realizado**: Cambia cachePolicy de memory-disk a disk
- **Motivo**: Evitar retencion de bitmaps decodificados en RAM
- **Estado**: Completado

### [2026-12-11 15:36] — Fix previsualización de imagen en web
- **Zonas afectadas**: Modal de preview
- **Cambio realizado**: Montado Modal solo cuando previewVisible es true y renderizado img nativo con maxWidth 90vw / maxHeight 82vh en web
- **Motivo**: Solucionar imagen invisible en preview dentro de Sheet en navegador
- **Estado**: OK

### [2026-12-15 09:33] — Limpieza A.2 en components
- **Zonas afectadas**: Componente
- **Cambio realizado**: Se eliminaron imports/props sin uso y se pasaron inline variables y wrappers de un solo uso
- **Motivo**: Simplificacion sin afectar memoizacion ni API publica
- **Estado**: OK

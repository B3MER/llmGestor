# Registro de Modificaciones: Card.tsx

### [2026-12-08 11:01] — Prop editingBy con badge inferior en Card
- **Zonas afectadas**: CardProps, effectiveBgLine, renderEditingBadge
- **Cambio realizado**: Agregada prop editingBy que aplica border-l-static automático y muestra pestaña inferior 'Editando: <usuario>'
- **Motivo**: Centralizar UI de edición colaborativa en Card siguiendo KISS
- **Estado**: Completado

### [2026-12-09 09:12] — Prop active en Card
- **Zonas afectadas**: Props y renderActiveDot
- **Cambio realizado**: Agrega prop opcional active?: boolean para renderizar punto de estado bg-agree/bg-decline en esquina superior derecha
- **Motivo**: Homologar indicador de estado con Table.tsx
- **Estado**: Completado

### [2026-12-10 09:18] — Eliminacion de color dinamico en indexBgClass
- **Zonas afectadas**: indexBgClass y renderIndexBadge
- **Cambio realizado**: Elimina useMemo indexBgClass con replace('border-l-', 'bg-') y usa clases estaticas bg-static / bg-primary
- **Motivo**: Eliminar generacion dinamica de clases Tailwind
- **Estado**: Completado

### [2026-12-10 10:05] — Elimina shadow-sm de Card
- **Zonas afectadas**: cardBaseClass
- **Cambio realizado**: Retira shadow-sm en tarjetas para reducir costo GPU en Android gama baja
- **Motivo**: Optimizacion de rendimiento en listas
- **Estado**: Completado

### [2026-12-15 09:33] — Limpieza A.2 en components
- **Zonas afectadas**: Componente
- **Cambio realizado**: Se eliminaron imports/props sin uso y se pasaron inline variables y wrappers de un solo uso
- **Motivo**: Simplificacion sin afectar memoizacion ni API publica
- **Estado**: OK

### [2026-12-18 12:41] — Renderizar footer web con Ver detalle condicional y botones iLeft/iRight
- **Zonas afectadas**: Card
- **Cambio realizado**: En Platform.OS === 'web' muestra Ver detalle solo cuando existe onPress y renderiza botones iLeft/onLeft y iRight/onRight sin swipe
- **Motivo**: Centralizar acciones de tarjeta en web y movil sin duplicar codigo
- **Estado**: PASS

### [2026-12-18 12:53] — Fijar footer web de Card al fondo con flex-1 justify-between
- **Zonas afectadas**: Card.innerContent
- **Cambio realizado**: Aplicado flex-1 justify-between en innerContent agrupando el cuerpo superior
- **Motivo**: Mantener Ver detalle y botones alineados abajo en tarjetas de distinta altura
- **Estado**: PASS

### [2026-12-18 13:16] — Corregir colapso flex-1 en Android y agregar leftVariant y guarda !editingBy
- **Zonas afectadas**: Card
- **Cambio realizado**: Aplicado flex-1 justify-between solo cuando hasWebFooter es true, agregado leftVariant y ocultados botones web cuando editingBy esta activo
- **Motivo**: Evitar colapso vertical en Android y estandarizar variantes de botones
- **Estado**: PASS

### [2026-12-21 11:12] — UX P0: tokens operativos en Card
- **Zonas afectadas**: Card
- **Cambio realizado**: Reemplazados rose/emerald/white/bg-primary por decline/agree/static/static-foreground.
- **Motivo**: Separacion de tokens sistema vs operacion
- **Estado**: PASS

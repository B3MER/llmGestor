# Registro de Modificaciones: formLayout.ts

### [2026-12-11 12:26] — Helper resolveFormContainerClass
- **Zonas afectadas**: components/forms/*
- **Cambio realizado**: Creado helper compartido que reemplaza mb-5 por mb-0 cuando hay error o límite
- **Motivo**: Evitar expansión vertical en formularios web y móvil
- **Estado**: OK

### [2026-12-11 12:48] — Helper computeDropdownPosition
- **Zonas afectadas**: formLayout.ts
- **Cambio realizado**: Calcula apertura arriba o abajo según espacio en viewport
- **Motivo**: Evitar que SelectInput y Comboboxes se corten al pie de pantalla
- **Estado**: OK

### [2026-12-17 15:26] — Soportar minDropdownWidth en computeDropdownPosition
- **Zonas afectadas**: computeDropdownPosition
- **Cambio realizado**: Agregado parametro minDropdownWidth respetando el ancho maximo de viewport
- **Motivo**: Evitar dropdowns demasiado estrechos en filtros pequeños
- **Estado**: PASS

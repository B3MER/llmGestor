# Registro de Modificaciones: SettingsForm.tsx

### [2026-12-17 13:16] — Extraer formulario homologado de Settings
- **Zonas afectadas**: SettingsForm
- **Cambio realizado**: Creado SettingsForm con dirty-state PATCH, bloqueo optimista update_at y fallback offline
- **Motivo**: Homologar modulo settings al patron Form + Inicial del proyecto
- **Estado**: PASS

### [2026-12-17 13:28] — Alinear barra de acciones con texto a la izquierda y botones a la derecha
- **Zonas afectadas**: Barra inferior de acciones
- **Cambio realizado**: Envuelto contenido en View w-full flex-row flex-wrap items-center justify-between gap-3 dentro de Card
- **Motivo**: Evitar apilamiento vertical por items-start de Card.web
- **Estado**: PASS

### [2026-12-17 13:36] — Mostrar aviso de mantenimiento local si WS no esta conectado
- **Zonas afectadas**: mutationGuardar.onSuccess
- **Cambio realizado**: Agregado fallback alertaPill cuando cambia app_mantenimiento y WS esta desconectado
- **Motivo**: Garantizar feedback inmediato de mantenimiento al administrador que guarda
- **Estado**: PASS

### [2026-12-17 13:45] — Unidades mg/L aire espirado CDMX e iconos en campos de app
- **Zonas afectadas**: Secciones de umbrales y aplicacion movil
- **Cambio realizado**: Actualizadas etiquetas a mg/L aire espirado segun Reglamento de Transito CDMX y agregados iconos Tag, Link y MessageSquareText en version, url y mensaje
- **Motivo**: Alinear terminologia legal CDMX y consistencia visual con iconos
- **Estado**: PASS

### [2026-12-17 13:46] — Agregar iconos a horarios de apertura y cierre de turno
- **Zonas afectadas**: Seccion Horarios de Turnos Operativos
- **Cambio realizado**: Agregados iconos Sun, Sunset, Moon y Sunrise a los 4 campos de horario
- **Motivo**: Completar consistencia visual con iconos en SettingsForm
- **Estado**: PASS

### [2026-12-17 13:47] — Alinear fila de parametros y horarios con labels cortos e items-end
- **Zonas afectadas**: Secciones de Parametros y Horarios
- **Cambio realizado**: Acortados labels a 1 linea (mg/L) y agregado items-end en filas flex-wrap
- **Motivo**: Corregir desalineacion vertical de inputs en vista responsiva
- **Estado**: PASS

### [2026-12-17 15:58] — Migrar SettingsForm a metodologia canonica RHF + useServerErrors
- **Zonas afectadas**: SettingsForm
- **Cambio realizado**: Implementado useForm + zodResolver + Controller + dirtyFields PATCH + useServerErrors y alineacion items-start
- **Motivo**: Homologar formulario de configuracion con el estandar de formularios y alineacion web
- **Estado**: PASS

### [2026-12-18 07:00] — Actualizar import de settingsSchema desde ./schema
- **Zonas afectadas**: SettingsForm
- **Cambio realizado**: Importado settingsSchema desde ./schema manteniendo tipos desde ./types
- **Motivo**: Alinear con separacion de schema.ts y types.ts
- **Estado**: PASS

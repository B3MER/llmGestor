# Registro de Modificaciones: Header.tsx

### [2026-12-11 09:01] — Componente Header reutilizable
- **Zonas afectadas**: Header
- **Cambio realizado**: Crea Header desacoplado con boton de tema a la izquierda, slot center inyectable y usuario a la derecha
- **Motivo**: Reutilizar un solo Header entre Android y PC sin acoplar rutas
- **Estado**: Completado

### [2026-12-11 09:20] — Menu desplegable opcional de usuario en Header
- **Zonas afectadas**: Header y userOptions
- **Cambio realizado**: Agrega soporte de userOptions con Modal desplegable manteniendo onUserPress directo cuando no hay opciones
- **Motivo**: Mostrar Perfil y Cerrar sesion en PC y navegacion directa en Android
- **Estado**: Completado

### [2026-12-11 09:23] — Restaura Header simple inicial
- **Zonas afectadas**: Header
- **Cambio realizado**: Retira userOptions y Modal dejando center y onUserPress directo
- **Motivo**: Simplificar Header a peticion del usuario
- **Estado**: Completado

### [2026-12-11 09:27] — Botones directos de usuario y cerrar sesion en Header
- **Zonas afectadas**: Header
- **Cambio realizado**: Agrega boton directo de cerrar sesion junto al avatar de usuario en el lado derecho del Header
- **Motivo**: Acceso directo a perfil y cierre de sesion
- **Estado**: Completado

### [2026-12-11 09:29] — Header simple para Android
- **Zonas afectadas**: Header
- **Cambio realizado**: Mantiene tema izquierda, center inyectable y avatar directo a perfil en movil
- **Motivo**: Separar comportamiento de usuario movil vs PC con .web.tsx
- **Estado**: Completado

### [2026-12-15 09:33] — Limpieza A.2 en components
- **Zonas afectadas**: Componente
- **Cambio realizado**: Se eliminaron imports/props sin uso y se pasaron inline variables y wrappers de un solo uso
- **Motivo**: Simplificacion sin afectar memoizacion ni API publica
- **Estado**: OK

<<<<<<< Updated upstream
### [2026-12-17 13:02] — Homologar altura de Header a h-12
- **Zonas afectadas**: Contenedor interno Header
- **Cambio realizado**: Cambiada altura de h-11 a h-12
- **Motivo**: Alinear altura con ServiciosHeader y AlcoholimetroServicioHeader
- **Estado**: PASS
=======
### [2026-12-18 22:54] — LongPress en icono de usuario solo movil y admin
- **Zonas afectadas**: HeaderProps, Pressable usuario
- **Cambio realizado**: Agregado onUserLongPress activo solo en movil y para isSuperUser
- **Motivo**: Abrir Sheet de servidor de pruebas
- **Estado**: 0 errores, verificado.
>>>>>>> Stashed changes

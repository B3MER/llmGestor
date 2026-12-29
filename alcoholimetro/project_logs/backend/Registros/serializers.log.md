# Registro de Modificaciones: serializers.py

### [2026-12-01 09:12] — Creacion de AlcUbicacionComisionSerializerList
- **Zonas afectadas**: AlcUbicacionComisionSerializerList
- **Cambio realizado**: Nuevo serializer de listado con StringRelatedField para servicio, sector, jornada, ubicacion_catalogo y clave
- **Motivo**: Separar contrato de listado plano vs retrieve con SerializerO en modulo 3.1
- **Estado**: 0 errores, gatekeeper verificado

### [2026-12-01 09:27] — Homologacion y ordenamiento O, R, L, CU en Registros
- **Zonas afectadas**: Registros/serializers.py
- **Cambio realizado**: Renombrado de *SerializerList a *SerializerL, creacion de *SerializerL faltantes con StringRelatedField y reordenamiento O, R, L, CU
- **Motivo**: Homologar contrato de listados planos y detalle con SerializerO en todo Registros
- **Estado**: 0 errores, gatekeeper verificado

### [2026-12-01 09:44] — Reduccion de comision en AlcIncidenciaSerializerR
- **Zonas afectadas**: AlcIncidenciaSerializerR
- **Cambio realizado**: Cambio de comision=AlcUbicacionComisionSerializerR(read_only=True) a serializers.StringRelatedField()
- **Motivo**: Evitar anidamiento innecesario de AlcUbicacionComisionSerializerR en retrieve de incidencias
- **Estado**: 0 errores, gatekeeper verificado

### [2026-12-01 12:54] — Exposicion de personal_id en AlcJornadaPersonalSerializerL
- **Zonas afectadas**: AlcJornadaPersonalSerializerL
- **Cambio realizado**: Agregado personal_id = serializers.ReadOnlyField()
- **Motivo**: Permitir al selector de primer respondiente en ticket obtener el ID real de Personal
- **Estado**: 0 errores, gatekeeper verificado

### [2026-12-04 07:41] — Exposicion read_only de update_at en TemplateSerializer
- **Zonas afectadas**: TemplateSerializer
- **Cambio realizado**: Eliminacion de pop('update_at') y agregado a read_only_fields
- **Motivo**: Exponer update_at para bloqueo optimista
- **Estado**: 0 errores, gatekeeper verificado

### [2026-12-08 09:06] — Refactorización KISS y validadores 3.3
- **Zonas afectadas**: AlcPruebaSerializerR/L, AlcRemision/Ontario/DesignadoSerializerO, Alc*SerializerCU
- **Cambio realizado**: Uso de SerializerO/L estándar, validación de acceso a comisión en POST, pertenencia a comisión y migración de helpers a Helpers/validators.py
- **Motivo**: Auditoría de flujo, concurrencia y organización de serializers
- **Estado**: Completado

### [2026-12-08 09:11] — Simplificación de imports y llamadas de validadores
- **Zonas afectadas**: imports de Helpers.validators, validate_ticket_numero, validate_ticket_grado_alcohol, validate_vehiculo_modelo, num_empleado
- **Cambio realizado**: Reemplazados valor_minimo/valor_maximo por validar_rango y unificado grado de alcohol en solo_flotantes
- **Motivo**: Reducir imports y llamadas redundantes
- **Estado**: Completado

### [2026-12-08 09:50] — Validación obligatoria e inmutabilidad de comisión con prueba activa
- **Zonas afectadas**: AlcConductorSerializerCU.validate, AlcVehiculoCiudadanoSerializerCU.validate
- **Cambio realizado**: Exigir comision no nula e impedir reasignar comision si ya existe prueba activa
- **Motivo**: Evitar registros huérfanos o desalineados en 3.3
- **Estado**: Completado

### [2026-12-08 10:46] — Concurrencia y filtro activo en 3.1
- **Zonas afectadas**: AlcUbicacionComisionSerializerCU.update, AlcJornadaPersonalSerializerCU.validate
- **Cambio realizado**: Filtro activo=True al clonar personal/apoyo en cambio_punto y bloqueo select_for_update sobre comision, personal y vehiculo
- **Motivo**: Evitar clonación de inactivos y doble asignación concurrente
- **Estado**: Completado

### [2026-12-08 11:22] — Acceso a comisión en personal de apoyo 3.2
- **Zonas afectadas**: AlcJornadaPersonalApoyoSerializerCU.validate
- **Cambio realizado**: Agregado validar_acceso_comision
- **Motivo**: Proteger POST contra acceso cruzado entre comisiones
- **Estado**: Completado

### [2026-12-08 11:32] — Seguridad y concurrencia en 3.4
- **Zonas afectadas**: AlcIncidenciaSerializerCU, AlcIncidenciaTransporteSerializerCU
- **Cambio realizado**: Agregado validar_acceso_comision, validar_comision_abierta y select_for_update sobre incidencia
- **Motivo**: Evitar mutaciones en comisiones cerradas/ajenas y race conditions en entrevistas
- **Estado**: Completado

### [2026-12-10 13:15] — Exposicion de app_mantenimiento_url
- **Zonas afectadas**: SystemSettingsSerializer
- **Cambio realizado**: Incluye app_mantenimiento_url en Meta.fields
- **Motivo**: Enviar ruta relativa de actualizacion al frontend
- **Estado**: Completado

### [2026-12-14 08:40] — Eliminada duplicidad validate_jornada en AlcUbicacionComisionSerializerW
- **Zonas afectadas**: AlcUbicacionComisionSerializerW
- **Cambio realizado**: Eliminado validate_jornada con dict anidado duplicado, dejando la validación única en validate()
- **Motivo**: Permitir que _format_validation_error extraiga message al primer nivel y alertaPill lo muestre
- **Estado**: OK

### [2026-12-04 07:58] — Bloqueo optimista en AlcPruebaSerializerR
- **Zonas afectadas**: get_remision, get_ontario, get_designado
- **Cambio realizado**: Incluir update_at.isoformat() en dicts anidados
- **Motivo**: Soportar bloqueo optimista en formularios de remision, ontario y designado
- **Estado**: ok

### [2026-12-07 10:09] — Validar unicidad de conductor y vehiculo en AlcPruebaSerializerCU
- **Zonas afectadas**: AlcPruebaSerializerCU.validate
- **Cambio realizado**: Bloquear fila de conductor y vehiculo con select_for_update y validar que no tengan otra prueba activa
- **Motivo**: Evitar tickets duplicados en creacion concurrente
- **Estado**: ok

### [2026-12-07 11:23] — Validar unicidad de prueba en Remision/Ontario/Designado y agregar SerializerO
- **Zonas afectadas**: AlcConductorSerializerO, AlcVehiculoCiudadanoSerializerO, AlcPruebaSerializerCU, AlcRemisionSerializerCU, AlcOntarioSerializerCU, AlcDesignadoSerializerCU
- **Cambio realizado**: Agregar SerializerO ligero, filtrar activo=True en PrimaryKeyRelatedField y validar duplicados + exclusion mutua Ontario/Designado con select_for_update
- **Motivo**: Evitar 500 IntegrityError y dobles registros en pruebas concurrentes
- **Estado**: ok

### [2026-12-07 12:07] — Renombrar validar_prueba_unica y variables descriptivas
- **Zonas afectadas**: validar_prueba_unica, AlcPruebaSerializerCU
- **Cambio realizado**: Renombrar _validar_prueba_relacion_unica a validar_prueba_unica y reemplazar nombres cortos por variables descriptivas
- **Motivo**: Mejorar legibilidad y estandar profesional
- **Estado**: ok

### [2026-12-07 12:33] — Unificar validacion de relaciones unicas en validar_relacion_unica
- **Zonas afectadas**: validar_relacion_unica, AlcPruebaSerializerCU, AlcRemisionSerializerCU, AlcOntarioSerializerCU, AlcDesignadoSerializerCU
- **Cambio realizado**: Reemplazar logica duplicada y validar_prueba_unica por validar_relacion_unica
- **Motivo**: Eliminar duplicacion de select_for_update y consulta de unicidad
- **Estado**: ok

### [2026-12-07 12:36] — Aplicar KISS con validar_comision_abierta y asegurar_unico_activo
- **Zonas afectadas**: validar_comision_abierta, asegurar_unico_activo
- **Cambio realizado**: Reemplazar validaciones repetidas de comision abierta y simplificar validar_relacion_unica a asegurar_unico_activo
- **Motivo**: Reducir codigo y mejorar legibilidad manteniendo reglas de negocio
- **Estado**: ok

### [2026-11-30 11:15] — Adopción de SerializerO en SerializerR
- **Zonas afectadas**: Registros.serializers
- **Cambio realizado**: Sustitución de StringRelatedField por SerializerO correspondientes en todas las relaciones de lectura y definición de PersonalSerializerO y VehiculoSerializerO
- **Motivo**: Eliminación de fallbacks y recuperación de IDs canónicos para el frontend
- **Estado**: ESTABLE

<<<<<<< Updated upstream
### [2026-12-18 10:23] — Serializar media en VehiculoSerializerL
- **Zonas afectadas**: VehiculoSerializerL
- **Cambio realizado**: Agregado MediaSerializerMixinR y campo media en list de unidades
- **Motivo**: Mostrar fotografia de la unidad desde el listado sin peticiones extra
- **Estado**: PASS
=======
### [2026-12-18 21:51] — Comision y ticket_numero en list de conductor y vehiculo
- **Zonas afectadas**: AlcConductorSerializerO, AlcVehiculoCiudadanoSerializerO
- **Cambio realizado**: Agregados helpers serializar_comision_resumen y obtener_ticket_activo para exponer comision y ticket_numero
- **Motivo**: Permitir mostrar punto y estado de ticket en Conductores y Vehiculos sin romper OptionItem
- **Estado**: 0 errores, verificado.

### [2026-12-18 21:57] — Renombrado de serializers O a LO
- **Zonas afectadas**: AlcConductorSerializerLO, AlcVehiculoCiudadanoSerializerLO
- **Cambio realizado**: Renombrados serializers de listado+opcion de O a LO
- **Motivo**: Alinear nomenclatura al incluir comision y ticket_numero
- **Estado**: 0 errores, verificado.

### [2026-12-18 22:10] — Eliminado comision de serializers LO
- **Zonas afectadas**: AlcConductorSerializerLO, AlcVehiculoCiudadanoSerializerLO
- **Cambio realizado**: Quitado comision y helper extraer_comision_resumen dejando id, descripcion y ticket_numero
- **Motivo**: Evitar payload redundante en Android donde comision ya esta seleccionada
- **Estado**: 0 errores, verificado.

### [2026-12-18 22:22] — Agregado media estandar en serializers LO
- **Zonas afectadas**: AlcConductorSerializerLO, AlcVehiculoCiudadanoSerializerLO
- **Cambio realizado**: Heredado MediaSerializerMixinR y agregado media a fields
- **Motivo**: Seguir estandar media del proyecto usando prefetch_related existente
- **Estado**: 0 errores, verificado.
>>>>>>> Stashed changes

# Registro de Modificaciones: viewsets.py

### [2026-11-28 22:51] — Verificacion de compatibilidad
- **Zonas afectadas**: ViewSets
- **Cambio realizado**: Ajuste de contrato JIT
- **Motivo**: Soporte backend
- **Estado**: PASS

### [2026-11-29 00:30] — Correccion de eventos WS y filtro de eliminacion en AlcUbicacionComisionViewSet
- **Zonas afectadas**: AlcUbicacionComisionViewSet
- **Cambio realizado**: Desactivacion de acciones automaticas en with_ws(actions=()) y filtro activo=True en ids_restantes de perform_destroy
- **Motivo**: Evitar doble emision con payload truncado y remover id desactivado en ids_restantes
- **Estado**: 0 errores, gatekeeper verificado

### [2026-11-29 00:43] — Sincronizacion integral de creacion y cambio de punto en AlcUbicacionComisionViewSet
- **Zonas afectadas**: AlcUbicacionComisionViewSet
- **Cambio realizado**: Implementacion de perform_create con emision dual, soporte cambio_punto y actualizacion normal en perform_update, y emision global en destroy con with_ws(actions=())
- **Motivo**: Garantizar que el nuevo servicio aparezca inmediatamente en el frontend sin refrescar
- **Estado**: 0 errores, gatekeeper verificado

### [2026-11-29 10:26] — Segmentacion estricta de canales y erradicacion de N+1 en serializacion de comision
- **Zonas afectadas**: AlcUbicacionComisionViewSet
- **Cambio realizado**: select_related en perform_create y perform_update previo a serializar WS, eliminacion de global_broadcast en update normal y with_ws(actions=())
- **Motivo**: Prevenir tormenta de refetches en retenes ajenos y optimizar consultas de WebSocket
- **Estado**: 0 errores, gatekeeper verificado

### [2026-12-01 09:12] — Uso dinamico de get_serializer_class y SerializerList en AlcUbicacionComisionViewSet
- **Zonas afectadas**: AlcUbicacionComisionViewSet
- **Cambio realizado**: Reemplazo de llamadas estaticas a AlcUbicacionComisionSerializerR por _serializar_para_ws usando get_serializer_class y asignacion de AlcUbicacionComisionSerializerList en accion list
- **Motivo**: Alinear listado y eventos WebSocket con serializer plano manteniendo SerializerR para retrieve
- **Estado**: 0 errores, gatekeeper verificado

### [2026-12-01 09:27] — Homologacion de get_serializer_class a *SerializerL y limpieza WS
- **Zonas afectadas**: Registros/viewsets.py
- **Cambio realizado**: Eliminacion de _serializar_para_ws usando _get_read_serialized_data en AlcUbicacionComisionViewSet y actualizacion de los 14 get_serializer_class a *SerializerL en list
- **Motivo**: Alinear todos los viewsets de Registros con el patron L/R/CU
- **Estado**: 0 errores, gatekeeper verificado

### [2026-12-08 09:06] — Seguridad en destroy y prefetch en 3.3
- **Zonas afectadas**: AlcPruebaViewSet, AlcRemisionViewSet, AlcOntarioViewSet, AlcDesignadoViewSet
- **Cambio realizado**: Validación en perform_destroy bajo select_for_update(), prefetch_related('media') en Designado e import desde Helpers/validators.py
- **Motivo**: Prevenir race conditions al eliminar y evitar N+1 queries
- **Estado**: Completado

### [2026-12-08 09:38] — Validación de punto abierto al eliminar conductor y vehículo
- **Zonas afectadas**: AlcConductorViewSet.perform_destroy, AlcVehiculoCiudadanoViewSet.perform_destroy
- **Cambio realizado**: Agregado validar_comision_abierta antes de permitir soft delete
- **Motivo**: Evitar eliminación de registros en comisiones cerradas
- **Estado**: Completado

### [2026-12-08 10:46] — Concurrencia en borrado de personal 3.1
- **Zonas afectadas**: AlcJornadaPersonalViewSet.perform_destroy
- **Cambio realizado**: Movida validación de roles a perform_destroy con select_for_update sobre comisión
- **Motivo**: Evitar race conditions al eliminar personal obligatorio
- **Estado**: Completado

### [2026-12-08 11:22] — Validación de punto abierto en borrado de apoyo 3.2
- **Zonas afectadas**: AlcJornadaPersonalApoyoViewSet.perform_destroy
- **Cambio realizado**: Reemplazada validación parcial por validar_comision_abierta con select_for_update
- **Motivo**: Evitar eliminación de apoyo en puntos cerrados
- **Estado**: Completado

### [2026-12-08 11:25] — Excepción de superuser en borrado de apoyo 3.2
- **Zonas afectadas**: AlcJornadaPersonalApoyoViewSet.perform_destroy
- **Cambio realizado**: Condicionado validar_comision_abierta a not self.request.user.is_superuser
- **Motivo**: Alinear backend con permiso extraordinario de administrador en GestionInicial
- **Estado**: Completado

### [2026-12-08 11:32] — Aislamiento y perform_destroy en 3.4
- **Zonas afectadas**: AlcIncidenciaViewSet, AlcIncidenciaTransporteViewSet
- **Cambio realizado**: Agregado filtrar_por_comision y perform_destroy con validar_comision_abierta y sincronizar_corte_comision
- **Motivo**: Proteger cortes de avanzada contra acceso cruzado y mantener totales al borrar
- **Estado**: Completado

### [2026-12-09 08:14] — Visibilidad de puntos activos tras cierre de jornada
- **Zonas afectadas**: filtrar_por_comision, AlcUbicacionComisionViewSet.get_queryset
- **Cambio realizado**: Filtrado por servicio_activo=True, activo=True y jornada__activo=True
- **Motivo**: Permitir a técnicos ver sus puntos abiertos en bahía tras cerrar jornada
- **Estado**: Completado

### [2026-12-09 11:59] — Action alternar y WS global en AlcJornadaViewSet
- **Zonas afectadas**: AlcJornadaViewSet
- **Cambio realizado**: Agrega @action alternar transaccional con select_for_update y Max('jornada'), y emite evento WS jornada a sala comision y global_broadcast
- **Motivo**: Centralizar inicio/cierre de jornada en backend y garantizar notificacion WS aun sin comisiones
- **Estado**: Completado

### [2026-12-09 12:53] — Control de concurrencia 409 en alternar
- **Zonas afectadas**: AlcJornadaViewSet.alternar
- **Cambio realizado**: Valida estado esperado jornada_activa y validar_conflicto_update_at dentro de select_for_update retornando conflict_response 409
- **Motivo**: Prevenir doble toggle concurrente al iniciar o finalizar jornada
- **Estado**: Completado

### [2026-12-09 13:07] — Alternar cierra activa y crea nueva con update_at
- **Zonas afectadas**: AlcJornadaViewSet.alternar
- **Cambio realizado**: Valida update_at contra jornada_activa con conflict_response 409, cierra la activa y crea la siguiente en la misma transaccion
- **Motivo**: Evitar cierre accidental de jornada recien creada por dos supervisores simultaneos
- **Estado**: Completado

### [2026-12-14 09:24] — Auto-creación/cascada de AlcIncidencia y endpoint resumen SQL
- **Zonas afectadas**: AlcUbicacionComisionViewSet y AlcIncidenciaViewSet
- **Cambio realizado**: Auto-creada AlcIncidencia en perform_create, soft-delete en cascada en perform_destroy y agregado @action resumen con agregaciones SQL de consolidado, pruebas y transportes
- **Motivo**: Cálculo completo en backend desde el primer ticket sin huérfanos
- **Estado**: OK

### [2026-12-14 09:33] — Quitar tipo_transporte_id de resumen
- **Zonas afectadas**: AlcIncidenciaViewSet.resumen
- **Cambio realizado**: Eliminado tipo_transporte_id de values y payload
- **Motivo**: Evitar campo redundante en respuesta agrupada
- **Estado**: OK

### [2026-12-14 09:43] — Separado AlcJornadaResumenViewSet (SRP)
- **Zonas afectadas**: AlcIncidenciaViewSet y AlcJornadaResumenViewSet
- **Cambio realizado**: Movido resumen SQL de AlcIncidenciaViewSet a AlcJornadaResumenViewSet independiente
- **Motivo**: Cumplir principio de responsabilidad única
- **Estado**: OK

### [2026-12-14 09:48] — Fix import Coalesce
- **Zonas afectadas**: Imports
- **Cambio realizado**: Movido Coalesce a django.db.models.functions
- **Motivo**: Corregir ImportError al arrancar Daphne
- **Estado**: OK

### [2026-12-14 10:21] — KPIs unificados en jornada-resumen
- **Zonas afectadas**: AlcJornadaResumenViewSet
- **Cambio realizado**: Renombradas claves a resumen_consolidado (con pruebas/positivos/negativas) y resumen_transporte; agregados resumen_fuerza y resumen_servicios
- **Motivo**: Unificar cálculo SQL de InfoCards para 3.1, 3.2, 3.3 y 3.4
- **Estado**: OK

### [2026-12-14 10:28] — Quitar redundancia pruebas/positivos/negativas en resumen
- **Zonas afectadas**: AlcJornadaResumenViewSet
- **Cambio realizado**: Usados aplicaciones e infractores de AlcIncidencia más campo calculado no_infractores
- **Motivo**: Evitar conteo redundante sobre AlcPrueba
- **Estado**: OK

### [2026-12-14 10:59] — Asignar PaginacionGrande a AlcJornadaPersonal y AlcJornadaPersonalApoyo
- **Zonas afectadas**: AlcJornadaPersonalViewSet y AlcJornadaPersonalApoyoViewSet
- **Cambio realizado**: Asignado pagination_class = PaginacionGrande (max 500)
- **Motivo**: Permitir consultas completas de Estado de Fuerza (hasta 200+ por tipo)
- **Estado**: OK

### [2026-12-14 11:24] — Deduplicación con ?unicos=true en Estado de Fuerza
- **Zonas afectadas**: AlcJornadaPersonalViewSet, AlcJornadaPersonalApoyoViewSet, AlcJornadaResumenViewSet
- **Cambio realizado**: Filtrado por Max(id) por personal_id/apoyo_num_empleado cuando unicos=true o sin comision en resumen_fuerza
- **Motivo**: Evitar duplicados por cambio de punto en históricos y alinear InfoCards con lista
- **Estado**: OK

### [2026-12-14 12:20] — Contar aplicaciones/infractores/no_infractores directo de AlcPrueba en resumen
- **Zonas afectadas**: AlcJornadaResumenViewSet
- **Cambio realizado**: Calculados aplicaciones, infractores y no_infractores en SQL sobre pruebas_qs
- **Motivo**: Garantizar conteo en vivo incluso en puntos previos sin fila en AlcIncidencia
- **Estado**: OK

### [2026-12-14 14:58] — Filtrar servicio_activo=True para técnicos sin param jornada en resumen
- **Zonas afectadas**: AlcJornadaResumenViewSet
- **Cambio realizado**: Agregado elif not superuser/ver_todas_comisiones filtrando servicio_activo=True
- **Motivo**: Evitar mezclar servicios finalizados en resumen de técnicos
- **Estado**: OK

### [2026-12-15 07:42] — DRY en AlcUbicacionComisionViewSet.get_queryset
- **Zonas afectadas**: AlcUbicacionComisionViewSet.get_queryset
- **Cambio realizado**: Reemplazada lógica duplicada por filtrar_por_comision
- **Motivo**: Aplicar DRY y única fuente de verdad de permisos por comisión
- **Estado**: OK

### [2026-12-15 07:51] — Cachear comisiones_permitidas una sola vez en AlcJornadaResumenViewSet
- **Zonas afectadas**: AlcJornadaResumenViewSet.list
- **Cambio realizado**: Reemplazadas 5 llamadas a filtrar_por_comision por 1 consulta directa de comisiones_permitidas
- **Motivo**: Eliminar 5 queries repetidas a Personal y subconsultas repetidas (-25% queries, ~30% menos tiempo)
- **Estado**: OK

### [2026-12-15 08:11] — Unificar helper filtrar_comisiones_usuario
- **Zonas afectadas**: filtrar_comisiones_usuario, filtrar_por_comision, AlcJornadaResumenViewSet.list
- **Cambio realizado**: Se extrajo filtrar_comisiones_usuario(usuario) en 1 consulta por num_empleado y se reutilizo en filtrar_por_comision y AlcJornadaResumenViewSet.list
- **Motivo**: DRY en permisos de comision y eliminacion de consulta redundante a Personal
- **Estado**: OK

### [2026-12-15 08:21] — Validar parametros requeridos en jornada-resumen
- **Zonas afectadas**: AlcJornadaResumenViewSet.list
- **Cambio realizado**: Se agrego ValidationError cuando comisiones_permitidas is None y no se envia jornada ni comision
- **Motivo**: Evitar escaneo completo de tablas historicas y cumplir politica zero fallbacks
- **Estado**: OK

### [2026-12-15 08:30] — Eliminar N+1 en AlcUbicacionComisionViewSet
- **Zonas afectadas**: AlcUbicacionComisionViewSet.get_queryset
- **Cambio realizado**: Se agrego ubicacion_catalogo__colonia, ubicacion_catalogo__municipio y ubicacion_catalogo__estado al select_related
- **Motivo**: Evitar 3 consultas por fila en CodigoPostal.__str__ (de 32 a 2 SQL en 10 filas)
- **Estado**: OK

### [2026-12-04 12:23] — Actualizar emitir_ws sin :
- **Zonas afectadas**: AlcUbicacionComisionViewSet
- **Cambio realizado**: Pasar resource y event como argumentos separados
- **Motivo**: Alinear viewsets con emitir_ws
- **Estado**: ok

### [2026-12-04 15:33] — Simplificar ViewSets con _serializers_crud y _filtrar_por_comision_usuario
- **Zonas afectadas**: ViewSets de Registros
- **Cambio realizado**: Reemplazar 14 get_serializer_class repetidos por serializer_classes y unificar filtro de comisiones en _filtrar_por_comision_usuario
- **Motivo**: Reducir codigo repetido manteniendo mismas reglas de permisos y serializacion
- **Estado**: ok

### [2026-12-07 11:23] — Aislamiento por comision y lock en destroy para 3.3
- **Zonas afectadas**: AlcConductorViewSet, AlcVehiculoCiudadanoViewSet, AlcPruebaViewSet, AlcRemisionViewSet, AlcOntarioViewSet, AlcDesignadoViewSet
- **Cambio realizado**: Usar SerializerO en list de Conductor/Vehiculo, select_for_update en destroy y _filtrar_por_comision_usuario en los 6 ViewSets
- **Motivo**: Proteger concurrencia en borrado y aislar puntos por tecnico
- **Estado**: ok

### [2026-12-07 12:07] — Renombrar filtrar_por_comision y unificar Personal/Apoyo
- **Zonas afectadas**: filtrar_por_comision, AlcJornadaPersonalViewSet, AlcJornadaPersonalApoyoViewSet
- **Cambio realizado**: Renombrar _filtrar_por_comision_usuario a filtrar_por_comision y reutilizarlo en JornadaPersonal y Apoyo
- **Motivo**: Aplicar KISS eliminando duplicacion de get_queryset
- **Estado**: ok

### [2026-12-07 12:26] — Mover validacion de borrado de Conductor y Vehiculo a perform_destroy
- **Zonas afectadas**: AlcConductorViewSet, AlcVehiculoCiudadanoViewSet
- **Cambio realizado**: Usar perform_destroy para heredar lock y transaccion de MixinViewset.destroy
- **Motivo**: Eliminar transaction.atomic y select_for_update duplicados
- **Estado**: ok

<<<<<<< Updated upstream
### [2026-12-15 14:25] — Eliminar emision WS duplicada comision y global_broadcast
- **Zonas afectadas**: AlcJornadaViewSet y AlcUbicacionComisionViewSet
- **Cambio realizado**: Eliminada emision a comision_<id> cuando ya se emite emitir_ws_global y removida doble emision jornada-incidencia-transporte en reubicacion
- **Motivo**: Evitar rafagas N+1 en supervisores web y fanout 2x
- **Estado**: PASS

### [2026-12-16 07:43] — Limpieza ruff F841 C401 I001
- **Zonas afectadas**: perform_destroy y AlcJornadaResumenViewSet
- **Cambio realizado**: Eliminada variable sin uso jornada_id, convertidos generadores set() a set comprehensions y ordenados imports con ruff
- **Motivo**: Pasar validacion estricta de ruff en gatekeeper
- **Estado**: PASS

### [2026-12-16 09:15] — Post-commit WS en AlcUbicacionComisionViewSet y row lock en activar_tecnico
- **Zonas afectadas**: PersonalViewSet.activar_tecnico y AlcUbicacionComisionViewSet
- **Cambio realizado**: Envueltas emisiones WS en transaction.on_commit y agregado transaction.atomic + select_for_update en activar_tecnico
- **Motivo**: Eliminar pre_commit_ws_race y race condition en creacion de tecnico
- **Estado**: PASS

### [2026-12-17 15:51] — Agregar endpoint resumen en VehiculoViewSet
- **Zonas afectadas**: VehiculoViewSet.resumen
- **Cambio realizado**: Agregado @action GET /unidad/resumen/ con aggregate(total, activas, inactivas) sobre queryset filtrado
- **Motivo**: Proveer totales reales del filtro en 1 consulta SQL agregada
- **Estado**: PASS

### [2026-12-18 07:51] — Agregar endpoint resumen en PersonalViewSet
- **Zonas afectadas**: PersonalViewSet.resumen
- **Cambio realizado**: Agregado @action GET /personal/resumen/ con aggregate(total, activos, inactivos) sobre queryset filtrado
- **Motivo**: Proveer totales reales del filtro en 1 consulta SQL agregada
- **Estado**: PASS

### [2026-12-18 08:18] — Inyectar actives e inactives en list() de PersonalViewSet y VehiculoViewSet
- **Zonas afectadas**: _adjuntar_conteos_estado, PersonalViewSet.list, VehiculoViewSet.list
- **Cambio realizado**: Reemplazados @action resumen por override de list() reutilizando super().list() y agregando actives/inactives en response.data
- **Motivo**: Evitar peticion HTTP multiple manteniendo 1 sola consulta agregada O(1)
- **Estado**: PASS

### [2026-12-18 08:27] — Consumir con_conteo_activo desde Helpers.mixinsDJRF
- **Zonas afectadas**: PersonalViewSet.list, VehiculoViewSet.list
- **Cambio realizado**: Reemplazado _adjuntar_conteos_estado local por import de con_conteo_activo
- **Motivo**: Centralizar helper reutilizable en Helpers.mixinsDJRF
- **Estado**: PASS

### [2026-12-18 10:23] — Prefetch media en VehiculoViewSet
- **Zonas afectadas**: VehiculoViewSet.get_queryset
- **Cambio realizado**: Agregado .prefetch_related('media') para evitar N+1 al serializar listado
- **Motivo**: Evitar consultas N+1 al incluir media en VehiculoSerializerL
- **Estado**: PASS
=======
### [2026-12-18 21:51] — Prefetch de pruebas activas en conductor y vehiculo
- **Zonas afectadas**: AlcConductorViewSet, AlcVehiculoCiudadanoViewSet
- **Cambio realizado**: Agregado Prefetch de pruebas activas en get_queryset para evitar N+1 al serializar ticket_numero
- **Motivo**: Exponer estado de ticket en listado sin consultas extra
- **Estado**: 0 errores, verificado.

### [2026-12-18 21:57] — Uso de serializers LO en list
- **Zonas afectadas**: AlcConductorViewSet, AlcVehiculoCiudadanoViewSet
- **Cambio realizado**: Actualizados imports y serial list a AlcConductorSerializerLO y AlcVehiculoCiudadanoSerializerLO
- **Motivo**: Alinear nomenclatura con serializers.py
- **Estado**: 0 errores, verificado.
>>>>>>> Stashed changes

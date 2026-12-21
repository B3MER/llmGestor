# Registro de Modificaciones: mixinsDJRF.py

### [2026-11-29 00:30] — Retorno de datos en create y update de MixinViewset
- **Zonas afectadas**: MixinViewset (create, update)
- **Cambio realizado**: Retornar data devuelta por perform_create y perform_update en created_response y ok_response
- **Motivo**: Cumplir contrato HTTP con el frontend para suscripcion inmediata de nuevos IDs
- **Estado**: 0 errores, gatekeeper verificado

### [2026-11-29 00:43] — Retorno de datos serializados en create y update de MixinViewset
- **Zonas afectadas**: MixinViewset
- **Cambio realizado**: Retornar data devuelta por perform_create y perform_update en created_response y ok_response
- **Motivo**: Permitir al formulario capturar nuevoId y suscribirse de inmediato al canal
- **Estado**: 0 errores, gatekeeper verificado

### [2026-11-29 10:26] — Optimizacion declarativa con verbose=False para erradicar N+1 en mutaciones
- **Zonas afectadas**: MixinViewset
- **Cambio realizado**: Incorporacion de verbose=False condicionando _get_read_serialized_data en create y update para devolver data=None por defecto
- **Motivo**: Acelerar mutaciones y delegar la reactividad de lectura a useQuery y WebSockets
- **Estado**: 0 errores, gatekeeper verificado

### [2026-12-01 09:27] — Consenso de accion list en _get_read_serialized_data
- **Zonas afectadas**: TemplateViewset._get_read_serialized_data
- **Cambio realizado**: Parametro action_name='list' por defecto y eliminacion de fallback except ciego
- **Motivo**: Estandarizar serializacion de lectura para WS y verbose con serializer L
- **Estado**: 0 errores, gatekeeper verificado

### [2026-12-04 07:41] — Bloqueo optimista con update_at en TemplateViewset.update
- **Zonas afectadas**: TemplateViewset.update
- **Cambio realizado**: Validacion atomica de update_at con select_for_update devolviendo 409 si difiere
- **Motivo**: Prevenir sobrescrituras concurrentes
- **Estado**: 0 errores, gatekeeper verificado

### [2026-12-08 09:06] — Bloqueo select_for_update incondicional en update
- **Zonas afectadas**: MixinViewset.update
- **Cambio realizado**: select_for_update() sobre instance antes de evaluar update_at
- **Motivo**: Evitar condiciones de carrera en PATCH sin update_at
- **Estado**: Completado

### [2026-12-09 12:53] — Helper validar_conflicto_update_at
- **Zonas afectadas**: MixinViewset.update
- **Cambio realizado**: Extrae validacion de conflicto optimista por update_at a validar_conflicto_update_at para reutilizacion
- **Motivo**: Evitar duplicacion con AlcJornadaViewSet.alternar
- **Estado**: Completado

### [2026-12-09 13:07] — Reversion de mixinsDJRF.py
- **Zonas afectadas**: MixinViewset.update
- **Cambio realizado**: Revierte extraccion de helper para mantener MixinViewset.update intacto
- **Motivo**: Solicitud del usuario de no modificar mixinsDJRF.py
- **Estado**: Completado

### [2026-12-04 08:26] — Fix select_for_update con outer joins
- **Zonas afectadas**: MixinViewset.update
- **Cambio realizado**: Usar instance.__class__.objects.select_for_update() en lugar de self.get_queryset()
- **Motivo**: Evitar NotSupportedError de PostgreSQL al bloquear registros con select_related nullable
- **Estado**: ok

### [2026-12-04 15:33] — Centralizar serializer_classes y helper de media
- **Zonas afectadas**: with_media, MixinViewset
- **Cambio realizado**: Agregar MixinViewset.get_serializer_class por serializer_classes y extraer _serializar_media/_adjuntar_media_respuesta en with_media
- **Motivo**: Eliminar duplicacion de codigo en ViewSets y media
- **Estado**: ok

### [2026-12-07 12:26] — Bloquear fila en MixinViewset.destroy
- **Zonas afectadas**: MixinViewset.destroy
- **Cambio realizado**: Aplicar select_for_update sobre instance.__class__ dentro de transaction.atomic
- **Motivo**: Centralizar lock pesimista en soft delete para todos los ViewSets
- **Estado**: ok

### [2026-12-18 08:27] — Agregar helper reutilizable con_conteo_activo
- **Zonas afectadas**: con_conteo_activo
- **Cambio realizado**: Agregada funcion independiente con_conteo_activo(viewset, response) sin acoplarla a MixinViewset ni TemplateViewset
- **Motivo**: Permitir reutilizar conteo de activos/inactivos por demanda en cualquier modulo
- **Estado**: PASS

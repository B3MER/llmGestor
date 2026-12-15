# Registro de Modificaciones: validators.py

### [2026-12-08 09:06] — Centralización de validadores de dominio y concurrencia
- **Zonas afectadas**: validar_comision_abierta, validar_acceso_comision, asegurar_unico_activo, validar_sin_huerfanos
- **Cambio realizado**: Movidos desde Registros/serializers.py hacia Helpers/validators.py usando comision.__class__ para evitar dependencias circulares
- **Motivo**: Organización modular y reutilización en el proyecto
- **Estado**: Completado

### [2026-12-08 09:11] — Homologación KISS de validadores
- **Zonas afectadas**: rango_letras, _validar_texto, _a_float, validar_rango, solo_placa, solo_numeros, solo_flotantes, solo_media
- **Cambio realizado**: Eliminados alias y funciones sin uso, unificados validadores de texto y rango numérico
- **Motivo**: Reducir código duplicado y simplificar importaciones
- **Estado**: Completado

### [2026-12-09 08:14] — Operación de puntos activos tras cierre de jornada
- **Zonas afectadas**: validar_comision_abierta, validar_acceso_comision
- **Cambio realizado**: Permitida operación en puntos con servicio_activo=True aunque jornada_activa=False
- **Motivo**: Permitir concluir remisiones/vehículos en bahía tras cierre de jornada
- **Estado**: Completado

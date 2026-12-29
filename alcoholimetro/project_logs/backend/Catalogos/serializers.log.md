# Registro de Modificaciones: serializers.py

### [2026-12-01 09:27] — Ordenamiento canonico de serializers en Catalogos
- **Zonas afectadas**: Catalogos/serializers.py
- **Cambio realizado**: Reordenamiento estricto por modelo en orden O, R, L, CU
- **Motivo**: Cumplir convencion de ordenamiento de serializers
- **Estado**: 0 errores, gatekeeper verificado

### [2026-11-30 11:15] — Creación de SerializerO
- **Zonas afectadas**: Catalogos.serializers
- **Cambio realizado**: Implementación de SerializerO con campos id y descripcion para todos los modelos de catálogos y CodigoPostal
- **Motivo**: Estandarización de contratos para selectores y FKs
- **Estado**: ESTABLE

### [2026-12-27 12:55] — Campo descripcion canonico en CodigoPostalSerializerR
- **Zonas afectadas**: CodigoPostalSerializerR
- **Cambio realizado**: Exposicion de descripcion basada en CodigoPostal.descripcion_opcion
- **Motivo**: Eliminar concatenacion manual de codigo postal, municipio y colonia en cliente
- **Estado**: 0 errores, gatekeeper PASS.

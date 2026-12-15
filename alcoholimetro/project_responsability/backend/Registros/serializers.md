# Contrato Anatómico de Responsabilidad: serializers.py

## 1. Identidad y Clasificación
- **Ruta Canónica**: `backend/Registros/serializers.py`
- **Subsistema**: `backend` (Django REST Framework / Python)
- **Tipo Arquitectónico**: `DRF Serializer Contract Layer`
- **Descripción**: Serializadores de Entrada (CU), Detalle (R), Listado (L) y Opciones (O) del Módulo Registros
- **Proyecto**: `alcoholimetro` (`CSA`)

---

## 2. Qué TIENE PERMITIDO HACER
- Validar payloads entrantes mediante validate_<campo> y validate().
- Separar estrictamente contratos de opciones (*SerializerO con id y descripcion), detalle (*SerializerR con FK en *SerializerO), listado plano (*SerializerL con StringRelatedField) y escritura (*SerializerCU), ordenados en secuencia O -> R -> L -> CU.
- Exponer llaves foráneas e identificadores relacionales canónicos (*_id).
- Serializar estructuras anidadas requeridas por las vistas móviles.

---

## 3. Qué TIENE ESTRICTAMENTE PROHIBIDO HACER
- ❌ PROHIBIDO aplicar fallbacks ciegos en la serialización que oculten inconsistencias de datos.
- ❌ PROHIBIDO alterar la estructura de datos consumida por los contratos Zod de android-frontend.
- ❌ PROHIBIDO ejecutar llamadas de persistencia fuera de create() o update() del serializer.

---

## 4. Protocolo de Ejecución para el Agente
1. Verificar conformidad con los límites duros antes de cualquier edición.
2. Comprobar que no se violen las prohibiciones de la sección 3.
3. Validar con gatekeeper (python3 ~/llmGestor/core/universal_gatekeeper.py backend/Registros/serializers.py).
4. Registrar micro-resumen mediante log_recorder.py al concluir.

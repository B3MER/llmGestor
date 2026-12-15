import os
import ast
import re

BACKEND_ROOT = "/home/sheimo/Desktop/CSA/backend"
GESTOR_ROOT = "/home/sheimo/llmGestor/alcoholimetro"

RESP_DIR = os.path.join(GESTOR_ROOT, "project_responsability", "backend")
INDEX_DIR = os.path.join(GESTOR_ROOT, "project_index", "backend")
FUNCS_DIR = os.path.join(GESTOR_ROOT, "project_functions")

os.makedirs(RESP_DIR, exist_ok=True)
os.makedirs(INDEX_DIR, exist_ok=True)
os.makedirs(FUNCS_DIR, exist_ok=True)

BACKEND_MODULES = [
    {
        "rel_path": "Registros/viewsets.py",
        "desc": "Orquestador de Endpoints REST y Emisión WebSocket de Registros de Alcoholimetría",
        "arch_type": "REST API ViewSet Orchestrator",
        "can_do": [
            "Orquestar operaciones CRUD y endpoints DRF mediante TemplateViewset.",
            "Despachar eventos WebSocket cumpliendo con realtime_sync.skill.md (doble emisión para recursos raíz; emisión de hoja para recursos hijos).",
            "Delegar la serialización a los serializers canónicos del módulo.",
            "Filtrar consultas mediante clases FilterSet declarativas.",
            "Formatear respuestas mediante ok_response, created_response, bad_request_response."
        ],
        "cannot_do": [
            "❌ PROHIBIDO emitir eventos WebSocket a IDs inexistentes o a su propio ID recién nacido antes de estar suscrito.",
            "❌ PROHIBIDO duplicar eventos de WebSocket (evitar colisiones entre @with_ws automático y llamadas manuales en perform_*).",
            "❌ PROHIBIDO poner lógica de creación en perform_update.",
            "❌ PROHIBIDO alterar la firma de serializers de lectura (*SerializerR) rompiendo compatibilidad con el frontend."
        ]
    },
    {
        "rel_path": "Registros/models.py",
        "desc": "Modelos del Dominio de Alcoholimetría (Jornadas, Comisiones, Personal, Pruebas, Incidencias)",
        "arch_type": "Django ORM Domain Models",
        "can_do": [
            "Definir entidades del negocio, relaciones ForeignKey, OneToOne y ManyToMany.",
            "Configurar restricciones de integridad con constraints y unique_together.",
            "Heredar de Plantilla y mixins de Helpers para auditoría y soft-delete.",
            "Declarar métodos de dominio atómicos y representación __str__."
        ],
        "cannot_do": [
            "❌ PROHIBIDO ejecutar efectos colaterales de red o emisión de WebSockets en save() o delete().",
            "❌ PROHIBIDO acoplar lógica de presentación o request de DRF en el modelo.",
            "❌ PROHIBIDO romper integridad referencial desactivando on_delete seguro."
        ]
    },
    {
        "rel_path": "Registros/serializers.py",
        "desc": "Serializadores de Entrada (CU) y Salida (R) del Módulo Registros",
        "arch_type": "DRF Serializer Contract Layer",
        "can_do": [
            "Validar payloads entrantes mediante validate_<campo> y validate().",
            "Separar estrictamente contratos de lectura (*SerializerR) y contratos de escritura (*SerializerCU).",
            "Exponer llaves foráneas e identificadores relacionales canónicos (*_id).",
            "Serializar estructuras anidadas requeridas por las vistas móviles."
        ],
        "cannot_do": [
            "❌ PROHIBIDO aplicar fallbacks ciegos en la serialización que oculten inconsistencias de datos.",
            "❌ PROHIBIDO alterar la estructura de datos consumida por los contratos Zod de android-frontend.",
            "❌ PROHIBIDO ejecutar llamadas de persistencia fuera de create() o update() del serializer."
        ]
    },
    {
        "rel_path": "Registros/filters.py",
        "desc": "Filtros Declarativos Django-Filter para Registros",
        "arch_type": "Django FilterSet Layer",
        "can_do": [
            "Definir filtros declarativos por fecha, jornada, comision, turno y campos booleanos.",
            "Optimizar consultas evitando filtros n+1."
        ],
        "cannot_do": [
            "❌ PROHIBIDO mutar registros dentro de los métodos de filtrado.",
            "❌ PROHIBIDO omitir el filtrado por campo activo cuando aplique soft delete."
        ]
    },
    {
        "rel_path": "Registros/signals.py",
        "desc": "Señales Django para Efectos Transaccionales Asíncronos",
        "arch_type": "Django Signals Broker",
        "can_do": [
            "Escuchar eventos post_save y post_delete atómicos.",
            "Usar transaction.on_commit para coordinar tareas secundarias."
        ],
        "cannot_do": [
            "❌ PROHIBIDO introducir ciclos infinitos de guardado con save() recursivos.",
            "❌ PROHIBIDO realizar operaciones bloqueantes de red síncronas en el handler de la señal."
        ]
    },
    {
        "rel_path": "Registros/urls.py",
        "desc": "Enrutador REST y Endpoints WebSocket de Registros",
        "arch_type": "URL & WebSocket Routing",
        "can_do": [
            "Registrar ViewSets en el DefaultRouter con basenames canónicos.",
            "Exponer rutas para WSConsumer con parámetros de canal e identificador."
        ],
        "cannot_do": [
            "❌ PROHIBIDO registrar endpoints duplicados o basenames conflictivos con otros módulos."
        ]
    },
    {
        "rel_path": "Helpers/mixinWS.py",
        "desc": "Manejador Centralizado de WebSockets, Channels Consumer y Decorador with_ws",
        "arch_type": "WebSocket Infrastructure & Event Broker",
        "can_do": [
            "Administrar canales y suscripciones dinámicas en WSConsumer (subscribe/unsubscribe de IDs).",
            "Emitir eventos a grupos de canales con emitir_ws y a global_broadcast con emitir_ws_global.",
            "Decorar viewsets con with_ws para filtrado sync_since y emisión estándar."
        ],
        "cannot_do": [
            "❌ PROHIBIDO enviar payloads que no sean serializables por DjangoJSONEncoder.",
            "❌ PROHIBIDO emitir eventos a nombres de canales no registrados en CANALES_PERMITIDOS.",
            "❌ PROHIBIDO mutar parámetros del consumer fuera del protocolo WebSocket establecido."
        ]
    },
    {
        "rel_path": "Helpers/mixinsDJRF.py",
        "desc": "Plantilla Base de ViewSets, Manejo de Autenticación, Paginación y Respuestas Estandarizadas",
        "arch_type": "DRF Base ViewSet & Architecture Framework",
        "can_do": [
            "Proveer TemplateViewset con autenticación JWT, ordenamiento y soft-delete.",
            "Soportar creación masiva y unitaria con transacciones atómicas.",
            "Integrar paginación personalizada y respuestas homogeneizadas."
        ],
        "cannot_do": [
            "❌ PROHIBIDO descartar el payload devuelto por perform_create o perform_update si los clientes esperan data en respuesta 200/201.",
            "❌ PROHIBIDO realizar borrado físico cuando el modelo cuenta con soft_delete_field activo."
        ]
    },
    {
        "rel_path": "Helpers/response.py",
        "desc": "Fábrica de Respuestas HTTP Estandarizadas de la API",
        "arch_type": "HTTP Response Standardizer",
        "can_do": [
            "Generar respuestas consistentes (ok_response, created_response, bad_request_response, etc.).",
            "Garantizar que toda respuesta incluya llaves message, code y data."
        ],
        "cannot_do": [
            "❌ PROHIBIDO devolver respuestas HTTP con códigos discordantes al estándar REST."
        ]
    },
    {
        "rel_path": "Helpers/validators.py",
        "desc": "Validadores Reutilizables de Modelo y Serializador",
        "arch_type": "Validation Rules Engine",
        "can_do": [
            "Validar formatos específicos (RFC, CURP, placas, números de empleado).",
            "Lanzar ValidationError con mensajes claros y descriptivos."
        ],
        "cannot_do": [
            "❌ PROHIBIDO capturar errores de validación silenciándolos sin notificación al cliente."
        ]
    }
]

def parse_python_imports(filepath):
    if not os.path.exists(filepath):
        return []
    with open(filepath, "r", encoding="utf-8") as f:
        content = f.read()
    
    results = []
    lines = content.splitlines()
    for line in lines:
        stripped = line.strip()
        if stripped.startswith("import ") or stripped.startswith("from "):
            source = "core"
            m = re.match(r'^(?:from\s+([^\s]+)\s+import|import\s+([^\s]+))', stripped)
            if m:
                source = m.group(1) or m.group(2)
            results.append((stripped, source))
    return results

def write_responsability(mod):
    rel_path = f"backend/{mod['rel_path']}"
    target = os.path.join(RESP_DIR, mod['rel_path'].replace('.py', '.md'))
    os.makedirs(os.path.dirname(target), exist_ok=True)
    
    can_do_str = "\n".join(f"- {c}" for c in mod['can_do'])
    cannot_do_str = "\n".join(f"- {c}" for c in mod['cannot_do'])
    
    content = f"""# Contrato Anatómico de Responsabilidad: {os.path.basename(mod['rel_path'])}

## 1. Identidad y Clasificación
- **Ruta Canónica**: `{rel_path}`
- **Subsistema**: `backend` (Django REST Framework / Python)
- **Tipo Arquitectónico**: `{mod['arch_type']}`
- **Descripción**: {mod['desc']}
- **Proyecto**: `alcoholimetro` (`CSA`)

---

## 2. Qué TIENE PERMITIDO HACER
{can_do_str}

---

## 3. Qué TIENE ESTRICTAMENTE PROHIBIDO HACER
{cannot_do_str}

---

## 4. Protocolo de Ejecución para el Agente
1. Verificar conformidad con los límites duros antes de cualquier edición.
2. Comprobar que no se violen las prohibiciones de la sección 3.
3. Validar con gatekeeper (python3 ~/llmGestor/core/universal_gatekeeper.py {rel_path}).
4. Registrar micro-resumen mediante log_recorder.py al concluir.
"""
    with open(target, "w", encoding="utf-8") as f:
        f.write(content)

def write_index(mod):
    rel_path = f"backend/{mod['rel_path']}"
    full_path = os.path.join(BACKEND_ROOT, mod['rel_path'])
    target = os.path.join(INDEX_DIR, mod['rel_path'].replace('.py', '.md'))
    os.makedirs(os.path.dirname(target), exist_ok=True)
    
    imports = parse_python_imports(full_path)
    imports_section = []
    for line, source in imports:
        purpose = "Librería del framework o utilidad estándar"
        if "django.db" in source or "models" in source:
            purpose = "ORM, persistencia y transacciones atómicas"
        elif "rest_framework" in source:
            purpose = "Primitivas de DRF (vistas, permisos, serializadores)"
        elif "channels" in source or "asgiref" in source:
            purpose = "Capa de WebSockets y comunicación asíncrona"
        elif "Helpers" in source:
            purpose = "Framework canónico de mixins, respuestas y sincronización del proyecto"
        elif "Registros" in source or "Catalogos" in source or "Usuarios" in source:
            purpose = "Dependencias del dominio entre módulos del backend"
            
        imports_section.append(f"| `{source}` | `{line}` | {purpose} |")
        
    table_str = "\n".join(imports_section) if imports_section else "| Ninguno | - | - |"
    
    content = f"""# Índice Semántico y de Dependencias: {os.path.basename(mod['rel_path'])}

## 1. Identificación
- **Archivo fuente**: [`{rel_path}`](file://{full_path})
- **Propósito**: {mod['desc']}
- **Clasificación**: `{mod['arch_type']}`
- **Subsistema**: `backend`

---

## 2. Mapa de Importaciones y Dependencias

| Origen | Declaración | Problemática Técnica que Resuelve |
|---|---|---|
{table_str}

---

## 3. Problemáticas Específicas Resueltas en este Archivo
1. **Aislamiento de Responsabilidad**: Garantiza que las operaciones de `{mod['arch_type']}` no colisionen con otras capas del sistema.
2. **Determinismo y Tipado**: Cumple con los contratos de DRF y tipos esperados por los clientes móviles.
3. **Sincronización en Tiempo Real**: Despacha o procesa eventos conforme a `realtime_sync.skill.md`.
"""
    with open(target, "w", encoding="utf-8") as f:
        f.write(content)

for m in BACKEND_MODULES:
    write_responsability(m)
    write_index(m)

# Backend canonical functions
BACKEND_FUNCTIONS = [
    {
        "name": "emitir_ws",
        "file": "backend/Helpers/mixinWS.py",
        "signature": "emitir_ws(canal: str, target_id: int | list[int], message: str, data: Any = None, code: int = 200) -> None",
        "description": "Despacha un evento WebSocket unificado a uno o múltiples identificadores dentro de un canal determinado (ej. 'comision', id).",
        "when_to_use": "Para notificar cambios a clientes suscritos a un recurso hoja o contenedor específico.",
        "example": "emitir_ws('comision', comision_id, 'jornada-personal:created', payload, code=201)"
    },
    {
        "name": "emitir_ws_global",
        "file": "backend/Helpers/mixinWS.py",
        "signature": "emitir_ws_global(message: str, data: Any = None, code: int = 200) -> None",
        "description": "Despacha un evento WebSocket transversal al grupo 'global_broadcast', recibido por todas las pantallas conectadas activas.",
        "when_to_use": "Obligatorio en la creación o eliminación de entidades raíz (como jornada-comision o jornada) para refrescar vistas iniciales sin suscripción previa.",
        "example": "emitir_ws_global('jornada-comision:created', data=data_comision, code=201)"
    },
    {
        "name": "with_ws",
        "file": "backend/Helpers/mixinWS.py",
        "signature": "with_ws(canal: str, lookup: str = 'id', actions: tuple = ('create', 'update', 'destroy'), verbose: bool = False)",
        "description": "Decorador de ViewSets que inyecta automáticamente filtrado temporal 'sync_since' en get_queryset y emisión de eventos en perform_create, perform_update y destroy.",
        "when_to_use": "En ViewSets de recursos estándar. NOTA: Si el ViewSet implementa su propia lógica especializada de emisión dual (como AlcUbicacionComisionViewSet), se deben deshabilitar las acciones automáticas con actions=() para evitar colisiones.",
        "example": "@with_ws(canal='comision', lookup='comision_id')"
    },
    {
        "name": "ok_response",
        "file": "backend/Helpers/response.py",
        "signature": "ok_response(data: Any = None, message: str = 'Acción realizada correctamente', code: int = 200, **kwargs) -> Response",
        "description": "Construye una respuesta HTTP 200 estandarizada con formato uniforme { message, code, data }.",
        "when_to_use": "En retornos exitosos de consultas (GET) o mutaciones de actualización (PATCH, PUT, DELETE).",
        "example": "return ok_response(data=serializer.data, message='Consulta exitosa')"
    },
    {
        "name": "created_response",
        "file": "backend/Helpers/response.py",
        "signature": "created_response(data: Any = None, message: str = 'Registro guardado correctamente', code: int = 201, **kwargs) -> Response",
        "description": "Construye una respuesta HTTP 201 Created estandarizada con formato uniforme { message, code, data }.",
        "when_to_use": "En retornos exitosos de creación (POST) para confirmar el alta y retornar el nuevo ID/datos generados.",
        "example": "return created_response(data=serializer.data, message='Punto creado')"
    },
    {
        "name": "bad_request_response",
        "file": "backend/Helpers/response.py",
        "signature": "bad_request_response(message: str = 'Solicitud incorrecta', errors: Any = None, code: int = 400, **kwargs) -> Response",
        "description": "Construye una respuesta HTTP 400 Bad Request formateada para consumo directo por los interceptores del frontend.",
        "when_to_use": "Cuando una regla de validación de negocio falla en la vista antes de procesar.",
        "example": "return bad_request_response('No se puede eliminar la jornada activa')"
    }
]

for fn in BACKEND_FUNCTIONS:
    md_content = f"""# Función Canónica: `{fn['name']}`

## 1. Identificación
- **Nombre**: `{fn['name']}`
- **Archivo fuente**: [`{fn['file']}`](file:///home/sheimo/Desktop/CSA/{fn['file']})
- **Firma**: `{fn['signature']}`

---

## 2. Descripción Funcional
{fn['description']}

---

## 3. Cuándo Usarla
{fn['when_to_use']}

---

## 4. Ejemplo Canónico de Uso
```python
{fn['example']}
```
"""
    fn_target = os.path.join(FUNCS_DIR, f"{fn['name']}.md")
    with open(fn_target, "w", encoding="utf-8") as f:
        f.write(md_content)

print(f"Backend mirror inicializado exitosamente: {len(BACKEND_MODULES)} módulos indexados y {len(BACKEND_FUNCTIONS)} funciones canónicas creadas.")

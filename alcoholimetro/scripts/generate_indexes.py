import os
import re

FRONTEND_ROOT = "/home/sheimo/Desktop/csa/android-frontend"
GESTOR_ROOT = "/home/sheimo/llmGestor/alcoholimetro"

RESP_DIR = os.path.join(GESTOR_ROOT, "responsability")
INDEX_DIR = os.path.join(GESTOR_ROOT, "project_index")

FILES = [
    # Helpers
    ("App/helpers/globals.ts", "Utilidades Globales y Hooks de Formulario", "Utility Layer"),
    ("App/helpers/index.ts", "Barril Canónico de Utilidades (@/App/helpers)", "Utility Barrel"),
    # Forms base
    ("components/forms/TextInput.tsx", "Componente Base de Formulario (Input de Texto)", "Dumb Component"),
    ("components/forms/TextArea.tsx", "Componente Base de Formulario (Área de Texto Multilínea)", "Dumb Component"),
    ("components/forms/DateInput.tsx", "Componente Base de Formulario (Selector de Fecha/Hora Nativo)", "Dumb Component"),
    ("components/forms/SelectInput.tsx", "Componente Base de Formulario (Selector Modal Pasivo)", "Dumb Component"),
    ("components/forms/Comboboxes.tsx", "Componente Base de Formulario (Buscador/Selector Pasivo)", "Dumb Component"),
    ("components/forms/CheckBoxes.tsx", "Componente Base de Formulario (Casilla / Pill Booleano)", "Dumb Component"),
    ("components/forms/RangeInput.tsx", "Componente Base de Formulario (Rango de Fechas/Horas)", "Dumb Component"),
    ("components/forms/MediaInput.tsx", "Componente Base de Formulario (Captura y Compresión de Imágenes)", "Dumb Component"),
    # Comunes
    ("App/view/jornadas/Comunes/AlcoholimetroServicioCard.tsx", "Tarjeta Presentacional de Comisión/Punto de Servicio", "Dumb Component"),
    ("App/view/jornadas/Comunes/AlcoholimetroPersonal.tsx", "Tarjeta Presentacional de Personal Asignado", "Dumb Component"),
    ("App/view/jornadas/Comunes/AlcoholimetroServicioHeader.tsx", "Cabecera y Acciones Globales de Punto de Servicio", "Action Header"),
    # Módulo 3.1
    ("App/view/jornadas/serviciosPersonal/ServiciosInicial.tsx", "Pantalla Orquestadora de Servicios y Personal (3.1)", "Smart Container"),
    ("App/view/jornadas/serviciosPersonal/ServiciosCards.tsx", "Virtualizador de Lista de Puntos de Servicio (3.1)", "List Virtualizer"),
    ("App/view/jornadas/serviciosPersonal/ServiciosHeader.tsx", "Cabecera de Control de Jornada (3.1)", "Action Header"),
    ("App/view/jornadas/serviciosPersonal/ServiciosInfo.tsx", "Modal de Detalle de Servicio en Modo Solo Lectura (3.1)", "Read-only Detail"),
    ("App/view/jornadas/serviciosPersonal/ServiciosPuntoForm.tsx", "Formulario Modal de Punto de Comisión (3.1)", "Mutation Leaf"),
    ("App/view/jornadas/serviciosPersonal/ServiciosPersonalForm.tsx", "Formulario Modal de Asignación de Personal (3.1)", "Mutation Leaf"),
    # Módulo 3.2
    ("App/view/jornadas/puntoGestion/GestionInicial.tsx", "Pantalla Orquestadora de Gestión de Punto y Apoyo (3.2)", "Smart Container"),
    ("App/view/jornadas/puntoGestion/GestionCards.tsx", "Virtualizador de Lista de Personal de Apoyo (3.2)", "List Virtualizer"),
    ("App/view/jornadas/puntoGestion/GestionApoyoForm.tsx", "Formulario Modal de Registro de Personal de Apoyo (3.2)", "Mutation Leaf"),
    # Módulo 3.3
    ("App/view/jornadas/puntoIncidencias/IncidenciasInicial.tsx", "Pantalla Orquestadora de Incidencias y Pruebas (3.3)", "Smart Container"),
    ("App/view/jornadas/puntoIncidencias/IncidenciasCards.tsx", "Virtualizador de Lista de Pruebas e Incidencias (3.3)", "List Virtualizer"),
    ("App/view/jornadas/puntoIncidencias/IncidenciasInfo.tsx", "Modal de Detalle de Prueba e Infractor (3.3)", "Read-only Detail"),
    ("App/view/jornadas/puntoIncidencias/IncidenciasTicketForm.tsx", "Formulario Modal de Ticket y Prueba de Alcoholimetría (3.3)", "Mutation Leaf"),
    ("App/view/jornadas/puntoIncidencias/IncidenciasConductorForm.tsx", "Formulario Modal de Conductor Ciudadano (3.3)", "Mutation Leaf"),
    ("App/view/jornadas/puntoIncidencias/IncidenciasVehiculoForm.tsx", "Formulario Modal de Vehículo Ciudadano (3.3)", "Mutation Leaf"),
    ("App/view/jornadas/puntoIncidencias/IncidenciasRemisionForm.tsx", "Formulario Modal de Remisión a Juzgado/MP (3.3)", "Mutation Leaf"),
    ("App/view/jornadas/puntoIncidencias/IncidenciasOntarioForm.tsx", "Formulario Modal de Arribo a Corralón Ontario (3.3)", "Mutation Leaf"),
    # Módulo 3.4
    ("App/view/jornadas/puntoAvanzada/AvanzadaInicial.tsx", "Pantalla Orquestadora de Corte de Avanzada (3.4)", "Smart Container"),
    ("App/view/jornadas/puntoAvanzada/AvanzadaCards.tsx", "Virtualizador de Resumen de Avanzada (3.4)", "List Virtualizer"),
    ("App/view/jornadas/puntoAvanzada/AvanzadaForm.tsx", "Formulario Modal de Conteo General de Avanzada (3.4)", "Mutation Leaf"),
    ("App/view/jornadas/puntoAvanzada/AvanzadaTransporteForm.tsx", "Formulario Modal de Desglose por Tipo de Transporte (3.4)", "Mutation Leaf"),
]

def parse_imports(filepath):
    if not os.path.exists(filepath):
        return []
    with open(filepath, 'r', encoding='utf-8') as f:
        content = f.read()
    
    import_lines = re.findall(r'import\s+(?:{[^}]+}|\w+|\*\s+as\s+\w+)?\s*(?:from\s+)?[\'"][^\'"]+[\'"];?', content)
    results = []
    for line in import_lines:
        line_clean = line.replace('\n', ' ').strip()
        m = re.search(r'[\'"]([^\'"]+)[\'"]', line_clean)
        source = m.group(1) if m else "desconocido"
        results.append((line_clean, source))
    return results

def get_responsability_content(rel_path, desc, arch_type):
    base_name = os.path.basename(rel_path).replace('.tsx', '')
    
    can_do = []
    cannot_do = []
    
    if arch_type == "Dumb Component":
        can_do = [
            "Renderizar su interfaz pasiva en función estricta de sus props.",
            "Emitir eventos al padre mediante callbacks tipados (onChange, onPress).",
            "Manejar estados puramente visuales internos no críticos (ej. visibilidad de contraseña, apertura interna si no es controlado)."
        ]
        cannot_do = [
            "❌ PROHIBIDO realizar llamadas de red (useQuery, useMutation, axios, fetch).",
            "❌ PROHIBIDO gestionar stores globales (Zustand, Redux).",
            "❌ PROHIBIDO manejar temporizadores o debounce asíncronos hacia APIs externas.",
            "❌ PROHIBIDO recibir o exigir la prop obsoleta 'id'."
        ]
    elif arch_type == "Smart Container":
        can_do = [
            "Orquestar la pantalla principal suscribiendo consultas TanStack Query condicionadas a foco (enabled: isFocused).",
            "Gestionar conexiones y listeners WebSocket (registrosService.onResource) limpiándolos al desenfocar.",
            "Administrar estados de apertura y cierre de modales de formularios y detalle.",
            "Mantener IDs seleccionados para edición o inspección."
        ]
        cannot_do = [
            "❌ PROHIBIDO renderizar campos de formulario directamente en su JSX (debe delegarlo a *Form).",
            "❌ PROHIBIDO definir queries sin enabled: isFocused en pantallas de pestañas.",
            "❌ PROHIBIDO usar banderas booleanas manuales useState(false) para RefreshControl (debe derivar de isRefetching)."
        ]
    elif arch_type == "Mutation Leaf":
        can_do = [
            "Administrar el ciclo de vida del formulario modal mediante useForm y zodResolver.",
            "Implementar mutaciones de persistencia con useMutation.",
            "Cumplir la Regla 8: en edición reset(VALORES_EDICION) inicia en vacío y usa 'edit' para placeholders.",
            "Invalidar la clave de consulta canónica en onSuccess y cerrar el modal."
        ]
        cannot_do = [
            "❌ PROHIBIDO hacer llamadas imperativas de red en mutationFn para datos ya existentes en Zustand.",
            "❌ PROHIBIDO implementar bloques onError o llamadas manuales a setError para errores de servidor (centralizados en api.ts).",
            "❌ PROHIBIDO pasar opciones como objetos anidados { campo: lista }; usar arreglos planos OptionItem[].",
            "❌ PROHIBIDO redeclarar staleTime: Infinity en consultas de catalogos."
        ]
    elif arch_type == "List Virtualizer":
        can_do = [
            "Renderizar el componente FlatList optimizado para dispositivos de bajos recursos.",
            "Gestionar barras de búsqueda o filtros rápidos locales en memoria.",
            "Mostrar ListEmptyComponent mediante <Empty />."
        ]
        cannot_do = [
            "❌ PROHIBIDO realizar peticiones de red o suscripciones WebSocket.",
            "❌ PROHIBIDO contener mutaciones de datos.",
            "❌ PROHIBIDO pintar directamente los detalles de la fila (debe usar el componente *Card correspondiente)."
        ]
    elif arch_type == "Action Header":
        can_do = [
            "Mostrar indicadores de estado de jornada y turno.",
            "Ofrecer botones de acción de nivel de módulo (Iniciar, Finalizar, Cambiar Punto).",
            "Ejecutar validaciones de alto nivel como esServicioIncompleto."
        ]
        cannot_do = [
            "❌ PROHIBIDO renderizar listados de registros o formularios."
        ]
    elif arch_type == "Read-only Detail":
        can_do = [
            "Renderizar el resumen de datos del registro en un Sheet modal.",
            "Proveer botones de edición o eliminación delegando en callbacks (onEdit, onDelete)."
        ]
        cannot_do = [
            "❌ PROHIBIDO incluir campos de formulario o inputs editables.",
            "❌ PROHIBIDO mutar directamente el estado o ejecutar mutaciones."
        ]

    content = f"""# Contrato Anatómico de Responsabilidad: {base_name}.tsx

## 1. Identidad y Clasificación
- **Ruta**: `{rel_path}`
- **Descripción**: {desc}
- **Tipo Arquitectónico**: `{arch_type}`

---

## 2. Qué TIENE PERMITIDO HACER (Alcance Máximo)
""" + "\n".join(f"- {item}" for item in can_do) + """

---

## 3. Qué TIENE ESTRICTAMENTE PROHIBIDO HACER
""" + "\n".join(f"- {item}" for item in cannot_do) + """

---

## 4. Protocolo de Ejecución para el Agente
1. **Revisión de Contrato**: Comprueba que la intervención solicitada encaje estrictamente en los puntos de la sección 2.
2. **Revisión de Prohibiciones**: Verifica que el código propuesto no incurra en ninguna de las prohibiciones de la sección 3.
3. **Consulta de Archivos Hermanos**: Si este archivo tiene el sufijo `{arch_type.replace(' ', '')}`, consulta los archivos homólogos en `responsability/` y `project_index/` para replicar el mismo patrón arquitectónico.
4. **Cero Errores y Cero Deuda**: Al finalizar, verifica que no se introduzcan dependencias no canónicas ni comentarios en el código.
"""
    return content

def get_index_content(rel_path, desc, arch_type, imports):
    base_name = os.path.basename(rel_path).replace('.tsx', '')
    full_path = os.path.join(FRONTEND_ROOT, rel_path)
    
    imports_section = []
    for line, source in imports:
        # Determine problem/purpose
        purpose = "Utilidad interna o externa"
        if "react-hook-form" in source or "resolvers" in source:
            purpose = "Gestión de estado de formulario y resolución de validación Zod"
        elif "@tanstack/react-query" in source:
            purpose = "Manejo declarativo de consultas asíncronas, caché y mutaciones"
        elif "lucide-react-native" in source:
            purpose = "Iconografía visual unificada de la interfaz"
        elif "components" in source:
            purpose = "Componentes atómicos de diseño y formulario compartidos"
        elif "service" in source:
            purpose = "Capa de transporte de datos API REST y sincronización WebSocket"
        elif "store" in source:
            purpose = "Acceso síncrono al estado global de la aplicación (Zustand)"
        elif "helpers" in source:
            purpose = "Funciones auxiliares canónicas (alertas, formateo, utilidades)"
        elif "types" in source or "schemas" in source:
            purpose = "Contratos de tipado TypeScript y esquemas de validación Zod"
        elif "react-native" in source:
            purpose = "Primitivas nativas de renderizado para Android/iOS"
            
        imports_section.append(f"| `{source}` | `{line}` | {purpose} |")

    table_str = "\n".join(imports_section) if imports_section else "| Ninguno | - | - |"

    content = f"""# Índice Semántico y de Dependencias: {base_name}.tsx

## 1. Identificación
- **Archivo fuente**: [`{rel_path}`](file://{full_path})
- **Propósito**: {desc}
- **Clasificación**: `{arch_type}`

---

## 2. Mapa de Importaciones Externas y su Motivo

| Origen | Declaración | Problemática Técnica que Resuelve |
|---|---|---|
{table_str}

---

## 3. Problemáticas Específicas Resueltas en este Archivo
1. **Aislamiento de Responsabilidad**: Resuelve exclusivamente las necesidades de `{arch_type}` sin acoplar lógicas de otras capas.
2. **Compatibilidad con Gama Baja**: Evita sobrecargas en el render loop de Android asegurando referencias estables y delegando cálculos pesados.
3. **Consistencia de Contrato**: Respeta los tipos declarados en la carpeta canónica `types/`.

---

## 4. Archivos Hermanos para Paridad Arquitectónica
- Consulta otros componentes con clasificación `{arch_type}` en `project_index/` para verificar cómo se resuelven problemas idénticos antes de alterar este archivo.
"""
    return content

for rel_path, desc, arch_type in FILES:
    full_path = os.path.join(FRONTEND_ROOT, rel_path)
    imports = parse_imports(full_path)
    md_rel = re.sub(r'\.(tsx|ts)$', '.md', rel_path)

    # Index file
    index_target = os.path.join(INDEX_DIR, md_rel)
    os.makedirs(os.path.dirname(index_target), exist_ok=True)
    with open(index_target, 'w', encoding='utf-8') as f:
        f.write(get_index_content(rel_path, desc, arch_type, imports))

print(f"Procesados exitosamente {len(FILES)} archivos en project_index.")

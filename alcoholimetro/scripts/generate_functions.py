import os

FUNCTIONS_DIR = "/home/sheimo/llmGestor/alcoholimetro/project_functions"
os.makedirs(FUNCTIONS_DIR, exist_ok=True)

FUNCTIONS = [
    {
        "name": "extraerErroresServidor",
        "file": "App/helpers/globals.ts",
        "signature": "extraerErroresServidor(err: unknown): Record<string, unknown> | null",
        "description": "Extrae el diccionario plano de errores por campo devuelto por Django Rest Framework (DRF), inspeccionando si viene envuelto en `data` o en la raíz del payload.",
        "when_to_use": "Cuando una mutación o petición HTTP falla con 400 y se requiere inspeccionar los mensajes específicos de validación por campo.",
        "example": "const serverErrors = extraerErroresServidor(mutation.error);"
    },
    {
        "name": "errorHandler",
        "file": "App/helpers/globals.ts",
        "signature": "errorHandler(error: unknown, onSuccess?: () => void, oncancel?: () => void): void",
        "description": "Manejador centralizado de errores de Axios. Identifica timeouts, desconexión de red, errores 500 y 413, y dispara la notificación flotante alertaPill correspondiente.",
        "when_to_use": "Invocado automáticamente por el interceptor de Axios en `api.ts`. Los componentes NO deben invocarlo a mano salvo excepciones fuera del flujo HTTP.",
        "example": "errorHandler(err);"
    },
    {
        "name": "useServerErrors",
        "file": "App/helpers/globals.ts",
        "signature": "useServerErrors<T extends FieldValues>(error: unknown, setError: UseFormSetError<T>): void",
        "description": "Observa el error de useMutation y mapea automáticamente los errores por campo devueltos por DRF hacia react-hook-form (setError).",
        "when_to_use": "En todo formulario *Form.tsx que utilice useForm + useMutation para pintar en rojo debajo de cada input los errores HTTP 400 del backend.",
        "example": "useServerErrors(mutation.error, setError);"
    },
    {
        "name": "useRefreshControl",
        "file": "App/helpers/globals.ts",
        "signature": "useRefreshControl(refetchingFlags: readonly boolean[], onTriggerRefresh: () => Promise<unknown>): { refreshing: boolean; onRefresh: () => void }",
        "description": "Centraliza el estado de RefreshControl combinando el pull-to-refresh manual (esperando Promise.all) con las banderas isRefetching de TanStack Query (WS).",
        "when_to_use": "En las pantallas *Inicial.tsx para controlar el RefreshControl del listado de forma uniforme.",
        "example": "const { refreshing: refreshingGeneral, onRefresh } = useRefreshControl([refetchingA, refetchingB], () => Promise.all([refetchA(), refetchB()]));"
    },
    {
        "name": "esValorVacio",
        "file": "App/helpers/globals.ts",
        "signature": "esValorVacio(val: unknown): boolean",
        "description": "Determina si un valor es null, undefined o string vacío/en blanco.",
        "when_to_use": "Para validar ausencia de datos antes de construir payloads o limpiar objetos.",
        "example": "if (!esValorVacio(valor)) { ... }"
    },
    {
        "name": "limpiarPayload",
        "file": "App/helpers/globals.ts",
        "signature": "limpiarPayload(obj: Record<string, unknown>): Record<string, unknown>",
        "description": "Elimina claves cuyo valor sea null, undefined o string en blanco (''). Preserva estrictamente booleanos (false) y números (0).",
        "when_to_use": "Obligatorio antes de enviar cualquier petición POST de creación para no enviar campos vacíos que violen constraints del backend.",
        "example": "const payload = limpiarPayload({ ...valores, jornada: jornadaId });"
    },
    {
        "name": "obtenerIdO",
        "file": "App/helpers/globals.ts",
        "signature": "obtenerIdO(val: unknown): number | null",
        "description": "Extrae el id numérico de un objeto { id, descripcion } (*SerializerO) o devuelve el número directamente.",
        "when_to_use": "Al inicializar valores de SelectInput o Comboboxes en modo edición desde un payload *SerializerR.",
        "example": "sector: obtenerIdO(comisionEdit.sector),"
    },
    {
        "name": "obtenerDescripcionO",
        "file": "App/helpers/globals.ts",
        "signature": "obtenerDescripcionO(val: unknown): string",
        "description": "Extrae de forma segura la propiedad descripcion de un objeto *SerializerO o convierte un escalar a string.",
        "when_to_use": "Para pasar la prop edit a Comboboxes o renderizar textos provenientes de SerializerO/SerializerL.",
        "example": "edit={obtenerDescripcionO(comisionEdit?.sector)}"
    },
    {
        "name": "esTurnoDiurno",
        "file": "App/helpers/globals.ts",
        "signature": "esTurnoDiurno(tipo?: string | number | null): boolean",
        "description": "Evalúa de forma determinista si un identificador o texto corresponde al turno Diurno (compara contra '1' o 'DIURNO').",
        "when_to_use": "Para renderizar iconos solares, badges y lógica condicional horaria.",
        "example": "const esDiurno = esTurnoDiurno(comision.servicio_tipo);"
    },
    {
        "name": "esTurnoNocturno",
        "file": "App/helpers/globals.ts",
        "signature": "esTurnoNocturno(tipo?: string | number | null): boolean",
        "description": "Evalúa de forma determinista si un identificador o texto corresponde al turno Nocturno (compara contra '2' o 'NOCTURNO').",
        "when_to_use": "Para renderizar iconos lunares, badges y lógica condicional horaria.",
        "example": "const esNocturno = esTurnoNocturno(comision.servicio_tipo);"
    },
    {
        "name": "esServicioIncompleto",
        "file": "App/view/jornadas/Comunes/AlcoholimetroServicioCard.tsx",
        "signature": "esServicioIncompleto(comision?: Comision | ComisionRead | null): boolean",
        "description": "Comprueba si un punto de comisión tiene campos obligatorios vacíos (servicio, turno, sector, ubicación CP, dirección, cuadrante, región o referencia).",
        "when_to_use": "En cabeceras y tarjetas para mostrar advertencias y antes de finalizar la jornada para bloquear el cierre con puntos incompletos.",
        "example": "if (esServicioIncompleto(comision)) { alertaBasica('Puntos incompletos', '...'); }"
    },
    {
        "name": "alertaPill",
        "file": "App/helpers/alertPill.ts",
        "signature": "alertaPill(opciones: AlertaPillOptions): void",
        "description": "Despliega una notificación flotante estilo 'Pill' (éxito, error, advertencia) montada en la raíz sobre un modal transparente con pointerEvents='box-none'.",
        "when_to_use": "Para retroalimentación no bloqueante tras mutaciones o advertencias del sistema.",
        "example": "alertaPill({ title: 'Operación Exitosa', descripcion: 'Punto actualizado', variant: 'success' });"
    },
    {
        "name": "alertaBasica",
        "file": "App/helpers/alert.ts",
        "signature": "alertaBasica(titulo: string, mensaje: string, textoConfirmar?: string, textoCancelar?: string, onConfirm?: () => void): void",
        "description": "Muestra un diálogo de alerta modal con botones de acción (Aceptar / Cancelar) y callback de confirmación.",
        "when_to_use": "Para acciones críticas que requieren confirmación explícita del usuario (iniciar jornada, finalizar jornada, eliminar registro).",
        "example": "alertaBasica('Finalizar Jornada', '¿Deseas cerrar la jornada?', 'Aceptar', 'Cancelar', () => mutation.mutate());"
    },
    {
        "name": "prepararFormDataConMedia",
        "file": "App/helpers/globals.ts",
        "signature": "prepararFormDataConMedia(campos: Record<string, unknown>, media: MediaArchivoItem | null, campoMedia?: string): FormData",
        "description": "Empaqueta un diccionario de campos y un archivo fotográfico comprimido en una instancia de FormData compatible con React Native y multipart/form-data.",
        "when_to_use": "En mutaciones de conductores, vehículos u Ontario que incluyen captura fotográfica de evidencias.",
        "example": "const formData = prepararFormDataConMedia(payload, archivo, 'media');"
    },
    {
        "name": "esInfractor",
        "file": "App/store/auth.ts",
        "signature": "useUserStore.getState().esInfractor(grado, esEspecial, esRenuente, boleta): boolean",
        "description": "Evalúa el estado legal del conductor frente a la prueba de alcoholimetría usando los umbrales dinámicos de SystemSettings (prohibido hardcodear 0.40 o 0.00).",
        "when_to_use": "En el módulo 3.3 para determinar si una prueba requiere desahogo (remisión / corralón / conductor designado).",
        "example": "const esInf = useUserStore.getState().esInfractor(gradoNum, esEspecial, renuente, boleta);"
    }
]

for fn in FUNCTIONS:
    md_content = f"""# Función Canónica: `{fn['name']}`

## 1. Identificación
- **Archivo origen**: `{fn['file']}`
- **Firma**: `{fn['signature']}`

## 2. Propósito y Problemática que Resuelve
{fn['description']}

## 3. Cuándo DEBE usarse
{fn['when_to_use']}

## 4. Ejemplo Canónico de Uso
```ts
{fn['example']}
```

## 5. Prohibición de Reinvención
❌ PROHIBIDO re-implementar esta lógica mediante funciones locales o utilidades duplicadas en archivos de vistas o componentes.
"""
    target = os.path.join(FUNCTIONS_DIR, f"{fn['name']}.md")
    with open(target, 'w', encoding='utf-8') as f:
        f.write(md_content)

print(f"Generadas {len(FUNCTIONS)} fichas en project_functions.")

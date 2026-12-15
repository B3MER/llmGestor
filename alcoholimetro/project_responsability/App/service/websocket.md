# Contrato Anatómico de Responsabilidad: websocket.ts

## 1. Identidad y Clasificación
- **Ruta**: `App/service/websocket.ts`
- **Tipo Arquitectónico**: `Frontend Module`
- **Origen de Auto-Ampliación**: Registrado por `project_resolver.py`

---

## 2. Qué TIENE PERMITIDO HACER
- Respetar los contratos e interfaces del proyecto `alcoholimetro`.
- Implementar lógica de dominio dentro de los límites anatómicos del módulo.

---

## 3. Qué TIENE ESTRICTAMENTE PROHIBIDO HACER
- ❌ PROHIBIDO re-implementar funciones existentes en `project_functions/`.
- ❌ PROHIBIDO introducir fallbacks ciegos o acoplamientos no declarados.
- ❌ PROHIBIDO romper la compatibilidad con el resto del sistema.

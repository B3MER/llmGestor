# Contrato Anatómico de Responsabilidad: services.py

## 1. Identidad y Clasificación
- **Ruta Canónica**: `backend/Registros/services.py`
- **Subsistema**: `backend` (`Registros`)
- **Tipo Arquitectónico**: `Domain Services Layer`
- **Descripción**: Orquestación transaccional de jornada, cambio de punto, cuentas de acceso, recálculo de incidencias y resumen
- **Proyecto**: `alcoholimetro` (`CSA`)

---

## 2. Qué TIENE PERMITIDO HACER
- Ejecutar procesos transaccionales multi-modelo: `recalcular_totales_incidencia`, `cambiar_punto_comision`, `rotar_jornada`, `crear_cuenta_acceso`, `calcular_resumen_jornada`.
- Usar `select_for_update()` y `verificar_version_update_at`.

---

## 3. Qué TIENE ESTRICTAMENTE PROHIBIDO HACER
- ❌ PROHIBIDO importar `Registros.signals` o `Registros.viewsets` (para evitar dependencias circulares).

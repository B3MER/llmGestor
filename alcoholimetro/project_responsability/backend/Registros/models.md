# Contrato Anatómico de Responsabilidad: models.py

## 1. Identidad y Clasificación
- **Ruta Canónica**: `backend/Registros/models.py`
- **Subsistema**: `backend` (Django REST Framework / Python)
- **Tipo Arquitectónico**: `Django ORM Domain Models`
- **Descripción**: Modelos del Dominio de Alcoholimetría (Jornadas, Comisiones, Personal, Pruebas, Incidencias)
- **Proyecto**: `alcoholimetro` (`CSA`)

---

## 2. Qué TIENE PERMITIDO HACER
- Definir entidades del negocio, relaciones ForeignKey, OneToOne y ManyToMany.
- Configurar restricciones de integridad con constraints y unique_together.
- Heredar de Plantilla y mixins de Helpers para auditoría y soft-delete.
- Declarar métodos de dominio atómicos y representación __str__.

---

## 3. Qué TIENE ESTRICTAMENTE PROHIBIDO HACER
- ❌ PROHIBIDO ejecutar efectos colaterales de red o emisión de WebSockets en save() o delete().
- ❌ PROHIBIDO acoplar lógica de presentación o request de DRF en el modelo.
- ❌ PROHIBIDO romper integridad referencial desactivando on_delete seguro.

---

## 4. Protocolo de Ejecución para el Agente
1. Verificar conformidad con los límites duros antes de cualquier edición.
2. Comprobar que no se violen las prohibiciones de la sección 3.
3. Validar con gatekeeper (python3 ~/llmGestor/core/universal_gatekeeper.py backend/Registros/models.py).
4. Registrar micro-resumen mediante log_recorder.py al concluir.

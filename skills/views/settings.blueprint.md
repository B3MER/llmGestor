# Plano Genérico de Vista: `Settings`

## 1. Triggers de Carga
- **Archivos**: `views/Settings*`, `pages/Settings*`
- **Intención**: `settings, configuracion, preferencias`

## 2. El Patrón Dorado (Golden Path)
- **Responsabilidad Única:** Administrar preferencias locales (tema, entorno) y parámetros configurables del sistema por secciones modulares.
- **Composición Exclusiva con `@/components` (según `ui_ux_layout_agent.blueprint.md`):**
  - Raíz compacta (`w-full p-3 sm:p-4`, `gap-4`, sin `min-h-dvh`).
  - Cabecera con `Title` + acciones (`Button` Guardar / Restablecer).
  - Cuerpo con `ResponsiveGrid` (`1` col en `compact`, `2` cols en `medium`/`expanded`) agrupando `Card`s por categoría:
    - *Preferencias Locales:* `Switch` / `Pills` (ej. tema claro/oscuro).
    - *Parámetros de Sistema:* campos sobre `FieldShell` (`TextInput`, `SelectInput`, `DateInput`) con `icon` estandarizado.
  - Estados: `CardSkeleton` en carga, `ConfirmDialog` antes de restablecer o aplicar cambios críticos, `Toast` para resultado explícito.
- **Controlador (`SettingsController`):**
  - Mantiene estado *dirty* (solo emite campos modificados).
  - Valida antes de guardar y propaga errores por campo o globales sin fallbacks ciegos.

## 3. Anti-Patrones Prohibidos
- ❌ **PROHIBIDO** duplicar vistas por plataforma (`.web.tsx` vs móvil); usar *viewport* adaptativo.
- ❌ **PROHIBIDO** concentrar decenas de campos y validaciones acopladas en un único archivo monolítico.

# Plano Genérico de Vista: `User`

## 1. Triggers de Carga
- **Archivos**: `views/User*`, `views/Profile*`, `pages/User*`
- **Intención**: `user, profile, perfil, usuario, cuenta, sesion`

## 2. El Patrón Dorado (Golden Path)
- **Responsabilidad Única:** Mostrar identidad del usuario, rol/estado, metadatos de cuenta/sistema y acciones de sesión.
- **Composición Exclusiva con `@/components` (según `ui_ux_layout_agent.blueprint.md`):**
  - Raíz compacta (`w-full p-3 sm:p-4`, `gap-4`, sin `min-h-dvh`).
  - En `compact`: columna única (`Card` de identidad arriba → `KeyValueList` con `Row`s → bloque de acciones abajo).
  - En `medium` / `expanded`: `ResponsiveGrid` (`Card` de identidad/rol con `Badge` a la izquierda + `KeyValueList` con `Row`s a la derecha).
  - Acción crítica de cierre de sesión mediante `Button` (`destructive`) → `ConfirmDialog` antes de ejecutar logout.
- **Controlador (`UserViewController`):**
  - Recibe contrato tipado de usuario y callbacks (`onLogout`, `onRefresh`) vía adaptador/store.
  - Muestra `ListSkeleton` en carga, bloquea doble envío en logout y reporta errores explícitos con `Toast`.

## 3. Anti-Patrones Prohibidos
- ❌ **PROHIBIDO** reimplementar filas personalizadas (`InfoRow`) teniendo `KeyValueList` + `Row` en `@/components`.
- ❌ **PROHIBIDO** importar clientes HTTP o alertas imperativas directamente dentro de la vista.

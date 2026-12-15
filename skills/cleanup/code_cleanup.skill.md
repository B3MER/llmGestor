# Skill: Limpieza, Organización y Reducción de Código

## 1. Triggers de Carga
- **Archivos**: `*.py, *.ts, *.tsx, *.js, *.jsx`
- **Intención**: `limpiar, refactorizar, organizar, optimizar, dead code, sin uso, inline, dry, kiss`

## 2. El Patrón Dorado (Golden Path)
1. **Prove the floor (Antes de tocar código)**:
   - Capturar línea base con `python3 ~/llmGestor/bench/bench.py snapshot --label before ...` o medir métricas AST con `tools/<lenguaje>/ast_metrics.*`.
   - Si una petición es imposible por un límite físico/arquitectónico, explicar el límite exacto con evidencia en lugar de forzar atajos.
2. **Herramientas deterministas por lenguaje (`tools/<lenguaje>/`)**:
   - Python: `python3 ~/llmGestor/tools/python/organizador_de_codigo.py <archivo> --mode unused`
   - TypeScript/React: `node ~/llmGestor/tools/typescript/organizador_de_codigo.mjs <archivo> --mode fix`
3. **Limpieza segura sin romper lógica de negocio**:
   - Eliminar variables, wrappers o constantes de un solo uso pasándolos inline solo si no destruyen la memoización (`useMemo`/`useCallback` de `FlatList` o componentes `React.memo`).
   - Eliminar validaciones o cálculos en frontend que ya garantiza el backend como fuente única de verdad, manteniendo guardas de UX explícitas.
4. **Verificación y comparación post-cambio**:
   - Ejecutar `python3 ~/llmGestor/core/universal_gatekeeper.py <archivo>` (valida tipos, formato e integridad de tests).
   - Comparar `before` vs `after` con `bench.py compare`.

## 3. Anti-Patrones Prohibidos
- ❌ **PROHIBIDO** editar, saltar (`.skip`, `@unittest.skip`, `pytest.mark.skip`) o eliminar cualquier archivo de test (`don't edit, skip, or delete any test`).
- ❌ **PROHIBIDO** eliminar símbolos invocados dinámicamente (`urls.py`, `signals.py`, `admin.py`, `getattr`, strings en serializers/permisos, rutas RN) sin rastrear referencias primero.
- ❌ **PROHIBIDO** declarar mejoras de rendimiento o reducción de código sin respaldo de `bench.py` (`time it with bench.py`).
- ❌ **PROHIBIDO** introducir fallbacks ciegos para ocultar errores tras eliminar código.

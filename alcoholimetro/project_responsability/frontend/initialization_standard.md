# Estándar de Inicialización y Producción — `frontend/` (Vue 3 + Tauri 2)

## 1. Propósito y Alcance
Define las fronteras anatómicas y el flujo determinista de arranque para el subsistema `frontend/` (Web + Escritorio Tauri 2) rumbo a producción.

---

## 2. Pipeline de Inicialización (5 Fases Obligatorias)

1. **Fase 0 — Pre-montaje, Alias y Tema:**
   - Configurar alias canónico `@/* -> src/*` en `vite.config.js` y `jsconfig.json` para importar desde `@/components`, `@/stores`, `@/config` en vistas y raíz (manteniendo rutas relativas dentro de `src/components/` para evitar ciclos en el barrel `index.js`).
   - Resolver preferencia de tema (`.dark` en `document.documentElement`) antes del montaje para evitar parpadeos (*FOUC*).
   - Prohibido continuar con fallbacks ciegos si falla la configuración crítica del entorno.
2. **Fase 1 — Núcleo (`src/main.js`):**
   - Registrar `app.config.errorHandler` y listener `unhandledrejection` canalizando fallos al estado de error observable (`useAppStore().setBootstrapError`).
   - Esperar `appStore.bootstrap()` y `router.isReady()` antes de `app.mount('#app')`.
3. **Fase 2 — Enrutador (`src/router/index.js`):**
   - Todas las vistas secundarias deben cargarse con importación dinámica (`() => import(...)`).
   - La guarda `beforeEach` garantiza que `appStore.ready` haya concluido antes de montar cualquier ruta.
4. **Fase 3 — Cascarón Raíz (`src/App.vue`):**
   - Renderiza estado de error explícito con reintento si `bootstrapError` existe, `Skeleton` mientras `ready === false`, y `<RouterView />` cuando está listo.
5. **Fase 4 — Capa Nativa Tauri (`src-tauri/tauri.conf.json`):**
   - Prohibido `"csp": null` en producción; debe existir una CSP explícita y permisos de mínimo privilegio en `capabilities/`.

---

## 3. Reglas de Calidad y Vinculación con Planos
- **Conformidad con Planos de Componentes:** Todo componente en `frontend/src/components/` debe cumplir `~/llmGestor/skills/components/builder.blueprint.md` y su plano de categoría correspondiente.
- **Prettier Estándar Obligatorio:** `printWidth: 100`, `tabWidth: 4`, `singleQuote: true`, `bracketSameLine: true`, `trailingComma: 'es5'`.
- **Cero Comentarios y Cero Colores Hardcoded:** Solo tokens semánticos de `frontend/src/style.css`.
- **Gate de Producción:** `prettier --check`, `npm run build` (Vite) y `npm run tauri build`.

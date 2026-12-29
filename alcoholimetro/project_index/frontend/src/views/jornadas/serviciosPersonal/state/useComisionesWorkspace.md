# Índice Semántico y de Dependencias: `useComisionesWorkspace.js`

- **Archivo fuente**: [`frontend/src/views/jornadas/serviciosPersonal/state/useComisionesWorkspace.js`](file:///home/sheimo/Desktop/csa/frontend/src/views/jornadas/serviciosPersonal/state/useComisionesWorkspace.js)
- **Clasificación**: `Scoped Workspace Facade (Provide/Inject)`

## Mapa de Importaciones

| Origen | Declaración |
| :--- | :--- |
| `vue` | `import { computed, getCurrentScope, inject, onScopeDispose, provide, ref, watch } from 'vue'` |
| `@/services` | `import { ERROR_CODES, ServiceError, isValidId } from '@/services'` |
| `../../Comunes/useJornadaContext.js` | `import { useJornadaContext } from '../../Comunes/useJornadaContext.js'` |
| `../domain/ComisionFilterCriteria.js` | `import { ComisionFilterCriteria } from '../domain/ComisionFilterCriteria.js'` |
| `../domain/ComisionModalMachine.js` | `import { CONFIRM_TARGET_KINDS, ComisionModalMachine } from '../domain/ComisionModalMachine.js'` |
| `./useComisionCatalogs.js` | `import { useComisionCatalogs } from './useComisionCatalogs.js'` |
| `./useComisionMutations.js` | `import { useComisionMutations } from './useComisionMutations.js'` |
| `./useComisionQueries.js` | `import { useComisionQueries } from './useComisionQueries.js'` |
| `./useJornadaPersonalMutations.js` | `import { useJornadaPersonalMutations } from './useJornadaPersonalMutations.js'` |

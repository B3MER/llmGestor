# Índice Semántico y de Dependencias: `usePersonalWorkspace.js`

- **Archivo fuente**: [`frontend/src/views/personal/state/usePersonalWorkspace.js`](file:///home/sheimo/Desktop/csa/frontend/src/views/personal/state/usePersonalWorkspace.js)
- **Clasificación**: `Scoped Workspace Provider`

## Mapa de Importaciones

| Origen | Declaración |
| :--- | :--- |
| `vue` | `import { computed, inject, provide, ref, watch } from 'vue';` |
| `@/services` | `import { ERROR_CODES, ServiceError, getServices } from '@/services';` |
| `@/stores/app` | `import { useAppStore } from '@/stores/app';` |
| `../domain/PersonalFilterCriteria.js` | `import { PersonalFilterCriteria } from '../domain/PersonalFilterCriteria.js';` |
| `../domain/PersonalModalMachine.js` | `import { PERSONAL_CONFIRM_KINDS, PersonalModalMachine } from '../domain/PersonalModalMachine.js';` |
| `../personalSchemas.js` | `import { PERSONAL_PERMISSIONS, hasPersonalPermission } from '../personalSchemas.js';` |
| `./usePersonalCatalogs.js` | `import { usePersonalCatalogs } from './usePersonalCatalogs.js';` |
| `./usePersonalMutations.js` | `import { usePersonalMutations } from './usePersonalMutations.js';` |
| `./usePersonalQueries.js` | `import { usePersonalQueries } from './usePersonalQueries.js';` |

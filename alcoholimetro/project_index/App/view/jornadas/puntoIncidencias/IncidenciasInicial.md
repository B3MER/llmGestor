# Índice Semántico y de Dependencias: IncidenciasInicial.tsx

## 1. Identificación
- **Archivo fuente**: [`App/view/jornadas/puntoIncidencias/IncidenciasInicial.tsx`](file:///home/sheimo/Desktop/csa/android-frontend/App/view/jornadas/puntoIncidencias/IncidenciasInicial.tsx)
- **Propósito**: Pantalla Orquestadora de Incidencias y Pruebas (3.3)
- **Clasificación**: `Smart Container`

---

## 2. Mapa de Importaciones Externas y su Motivo

| Origen | Declaración | Problemática Técnica que Resuelve |
|---|---|---|
| `react-native` | `import { View, RefreshControl } from 'react-native';` | Primitivas nativas de renderizado para Android/iOS |
| `@/components/` | `import { Button } from '@/components/';` | Componentes atómicos de diseño y formulario compartidos |
| `@react-navigation/native` | `import { useIsFocused } from '@react-navigation/native';` | Utilidad interna o externa |
| `@tanstack/react-query` | `import { useQuery, useMutation, useQueryClient } from '@tanstack/react-query';` | Manejo declarativo de consultas asíncronas, caché y mutaciones |
| `@/App/service` | `import { registrosService, wsService, registrosGet, registrosGetId, registrosDelete } from '@/App/service';` | Capa de transporte de datos API REST y sincronización WebSocket |
| `@/App/helpers` | `import { alertaBasica, errorHandler, useRefreshControl } from '@/App/helpers';` | Funciones auxiliares canónicas (alertas, formateo, utilidades) |
| `@/App/store` | `import { useJornadaStore, useUserStore } from '@/App/store';` | Acceso síncrono al estado global de la aplicación (Zustand) |
| `./IncidenciasTicketForm` | `import IncidenciasTicketForm from './IncidenciasTicketForm';` | Utilidad interna o externa |
| `./IncidenciasInfo` | `import IncidenciasInfo from './IncidenciasInfo';` | Utilidad interna o externa |
| `../Comunes` | `import { AlcoholimetroServicioGestion } from '../Comunes';` | Utilidad interna o externa |

---

## 3. Problemáticas Específicas Resueltas en este Archivo
1. **Aislamiento de Responsabilidad**: Resuelve exclusivamente las necesidades de `Smart Container` sin acoplar lógicas de otras capas.
2. **Compatibilidad con Gama Baja**: Evita sobrecargas en el render loop de Android asegurando referencias estables y delegando cálculos pesados.
3. **Consistencia de Contrato**: Respeta los tipos declarados en la carpeta canónica `types/`.

---

## 4. Archivos Hermanos para Paridad Arquitectónica
- Consulta otros componentes con clasificación `Smart Container` en `project_index/` para verificar cómo se resuelven problemas idénticos antes de alterar este archivo.

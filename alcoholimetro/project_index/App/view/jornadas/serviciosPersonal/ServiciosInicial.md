# Índice Semántico y de Dependencias: ServiciosInicial.tsx

## 1. Identificación
- **Archivo fuente**: [`App/view/jornadas/serviciosPersonal/ServiciosInicial.tsx`](file:///home/sheimo/Desktop/csa/android-frontend/App/view/jornadas/serviciosPersonal/ServiciosInicial.tsx)
- **Propósito**: Pantalla Orquestadora de Servicios y Personal (3.1)
- **Clasificación**: `Smart Container`

---

## 2. Mapa de Importaciones Externas y su Motivo

| Origen | Declaración | Problemática Técnica que Resuelve |
|---|---|---|
| `react-native` | `import { View, RefreshControl } from 'react-native';` | Primitivas nativas de renderizado para Android/iOS |
| `lucide-react-native` | `import { Sun, Moon, MapPin, Users, GalleryVerticalEnd } from 'lucide-react-native';` | Iconografía visual unificada de la interfaz |
| `@react-navigation/native` | `import { useFocusEffect, useIsFocused } from '@react-navigation/native';` | Utilidad interna o externa |
| `@tanstack/react-query` | `import { useQuery, useMutation, useQueryClient } from '@tanstack/react-query';` | Manejo declarativo de consultas asíncronas, caché y mutaciones |
| `@/components/` | `import { Button } from '@/components/';` | Componentes atómicos de diseño y formulario compartidos |
| `@/App/service` | `import { registrosService, wsService, registrosGet, registrosGetId, registrosDelete } from '@/App/service';` | Capa de transporte de datos API REST y sincronización WebSocket |
| `@/App/helpers` | `import { alertaBasica, errorHandler, esTurnoDiurno, esTurnoNocturno, useRefreshControl } from '@/App/helpers';` | Funciones auxiliares canónicas (alertas, formateo, utilidades) |
| `@/App/store` | `import { useJornadaStore, useUserStore } from '@/App/store';` | Acceso síncrono al estado global de la aplicación (Zustand) |
| `./ServiciosPuntoForm` | `import ServiciosPuntoForm from './ServiciosPuntoForm';` | Utilidad interna o externa |
| `./ServiciosCards` | `import ServiciosCards from './ServiciosCards';` | Utilidad interna o externa |
| `./ServiciosPersonalForm` | `import ServiciosPersonalForm from './ServiciosPersonalForm';` | Utilidad interna o externa |
| `./ServiciosInfo` | `import ServiciosInfo from './ServiciosInfo';` | Utilidad interna o externa |
| `../Comunes` | `import { JornadaInfoHeader, type InfoCardData } from '../Comunes';` | Utilidad interna o externa |

---

## 3. Problemáticas Específicas Resueltas en este Archivo
1. **Aislamiento de Responsabilidad**: Resuelve exclusivamente las necesidades de `Smart Container` sin acoplar lógicas de otras capas.
2. **Compatibilidad con Gama Baja**: Evita sobrecargas en el render loop de Android asegurando referencias estables y delegando cálculos pesados.
3. **Consistencia de Contrato**: Respeta los tipos declarados en la carpeta canónica `types/`.

---

## 4. Archivos Hermanos para Paridad Arquitectónica
- Consulta otros componentes con clasificación `Smart Container` en `project_index/` para verificar cómo se resuelven problemas idénticos antes de alterar este archivo.

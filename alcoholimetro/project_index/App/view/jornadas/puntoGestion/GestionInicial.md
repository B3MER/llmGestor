# Índice Semántico y de Dependencias: GestionInicial.tsx

## 1. Identificación
- **Archivo fuente**: [`App/view/jornadas/puntoGestion/GestionInicial.tsx`](file:///home/sheimo/Desktop/csa/android-frontend/App/view/jornadas/puntoGestion/GestionInicial.tsx)
- **Propósito**: Pantalla Orquestadora de Gestión de Punto y Apoyo (3.2)
- **Clasificación**: `Smart Container`

---

## 2. Mapa de Importaciones Externas y su Motivo

| Origen | Declaración | Problemática Técnica que Resuelve |
|---|---|---|
| `react-native` | `import { View, RefreshControl } from 'react-native';` | Primitivas nativas de renderizado para Android/iOS |
| `lucide-react-native` | `import { User, Share2 } from 'lucide-react-native';` | Iconografía visual unificada de la interfaz |
| `@react-navigation/native` | `import { useIsFocused } from '@react-navigation/native';` | Utilidad interna o externa |
| `@tanstack/react-query` | `import { useQuery, useMutation, useQueryClient } from '@tanstack/react-query';` | Manejo declarativo de consultas asíncronas, caché y mutaciones |
| `@/components/` | `import { Button } from '@/components/';` | Componentes atómicos de diseño y formulario compartidos |
| `@/App/service` | `import { registrosService, wsService, registrosGet, registrosGetId, registrosPatch, registrosDelete } from '@/App/service';` | Capa de transporte de datos API REST y sincronización WebSocket |
| `./GestionApoyoForm` | `import GestionApoyoForm from './GestionApoyoForm';` | Utilidad interna o externa |
| `../serviciosPersonal/ServiciosPuntoForm` | `import ServiciosPuntoForm from '../serviciosPersonal/ServiciosPuntoForm';` | Utilidad interna o externa |
| `../Comunes` | `import { AlcoholimetroServicioGestion, esServicioIncompleto } from '../Comunes';` | Utilidad interna o externa |
| `@/App/helpers` | `import { alertaBasica, errorHandler, useRefreshControl } from '@/App/helpers';` | Funciones auxiliares canónicas (alertas, formateo, utilidades) |
| `@/App/store` | `import { useJornadaStore, useUserStore } from '@/App/store';` | Acceso síncrono al estado global de la aplicación (Zustand) |
| `../helpers` | `import { construirTarjetaGestion, compartirTexto } from '../helpers';` | Funciones auxiliares canónicas (alertas, formateo, utilidades) |

---

## 3. Problemáticas Específicas Resueltas en este Archivo
1. **Aislamiento de Responsabilidad**: Resuelve exclusivamente las necesidades de `Smart Container` sin acoplar lógicas de otras capas.
2. **Compatibilidad con Gama Baja**: Evita sobrecargas en el render loop de Android asegurando referencias estables y delegando cálculos pesados.
3. **Consistencia de Contrato**: Respeta los tipos declarados en la carpeta canónica `types/`.

---

## 4. Archivos Hermanos para Paridad Arquitectónica
- Consulta otros componentes con clasificación `Smart Container` en `project_index/` para verificar cómo se resuelven problemas idénticos antes de alterar este archivo.

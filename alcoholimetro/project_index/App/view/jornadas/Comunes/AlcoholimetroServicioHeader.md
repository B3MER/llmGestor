# Índice Semántico y de Dependencias: AlcoholimetroServicioHeader.tsx

## 1. Identificación
- **Archivo fuente**: [`App/view/jornadas/Comunes/AlcoholimetroServicioHeader.tsx`](file:///home/sheimo/Desktop/csa/android-frontend/App/view/jornadas/Comunes/AlcoholimetroServicioHeader.tsx)
- **Propósito**: Cabecera y Acciones Globales de Punto de Servicio
- **Clasificación**: `Action Header`

---

## 2. Mapa de Importaciones Externas y su Motivo

| Origen | Declaración | Problemática Técnica que Resuelve |
|---|---|---|
| `react-native` | `import { View, Text, Pressable } from 'react-native';` | Primitivas nativas de renderizado para Android/iOS |
| `@tanstack/react-query` | `import { useQuery, useMutation, useQueryClient } from '@tanstack/react-query';` | Manejo declarativo de consultas asíncronas, caché y mutaciones |
| `lucide-react-native` | `import { Pencil, Replace, MapPin } from 'lucide-react-native';` | Iconografía visual unificada de la interfaz |
| `@/components` | `import { Icon, Badge } from '@/components';` | Componentes atómicos de diseño y formulario compartidos |
| `@/App/store` | `import { useJornadaStore, useUserStore } from '@/App/store';` | Acceso síncrono al estado global de la aplicación (Zustand) |
| `@/App/service` | `import { registrosGetId, registrosPatch, wsService } from '@/App/service';` | Capa de transporte de datos API REST y sincronización WebSocket |
| `@/App/helpers` | `import { alertaBasica, errorHandler, formatField, esTurnoDiurno, obtenerDescripcionO } from '@/App/helpers';` | Funciones auxiliares canónicas (alertas, formateo, utilidades) |
| `./AlcoholimetroServicioGestion` | `import AlcoholimetroServicioGestion from './AlcoholimetroServicioGestion';` | Utilidad interna o externa |
| `./AlcoholimetroServicioCard` | `import { esServicioIncompleto } from './AlcoholimetroServicioCard';` | Utilidad interna o externa |
| `../serviciosPersonal/ServiciosPuntoForm` | `import ServiciosPuntoForm from '../serviciosPersonal/ServiciosPuntoForm';` | Utilidad interna o externa |

---

## 3. Problemáticas Específicas Resueltas en este Archivo
1. **Aislamiento de Responsabilidad**: Resuelve exclusivamente las necesidades de `Action Header` sin acoplar lógicas de otras capas.
2. **Compatibilidad con Gama Baja**: Evita sobrecargas en el render loop de Android asegurando referencias estables y delegando cálculos pesados.
3. **Consistencia de Contrato**: Respeta los tipos declarados en la carpeta canónica `types/`.

---

## 4. Archivos Hermanos para Paridad Arquitectónica
- Consulta otros componentes con clasificación `Action Header` en `project_index/` para verificar cómo se resuelven problemas idénticos antes de alterar este archivo.

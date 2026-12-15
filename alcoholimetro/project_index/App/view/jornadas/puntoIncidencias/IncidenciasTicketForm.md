# Índice Semántico y de Dependencias: IncidenciasTicketForm.tsx

## 1. Identificación
- **Archivo fuente**: [`App/view/jornadas/puntoIncidencias/IncidenciasTicketForm.tsx`](file:///home/sheimo/Desktop/csa/android-frontend/App/view/jornadas/puntoIncidencias/IncidenciasTicketForm.tsx)
- **Propósito**: Formulario Modal de Ticket y Prueba de Alcoholimetría (3.3)
- **Clasificación**: `Mutation Leaf`

---

## 2. Mapa de Importaciones Externas y su Motivo

| Origen | Declaración | Problemática Técnica que Resuelve |
|---|---|---|
| `react-native` | `import { View, Text } from 'react-native';` | Primitivas nativas de renderizado para Android/iOS |
| `react-hook-form` | `import { useForm, Controller, useWatch } from 'react-hook-form';` | Gestión de estado de formulario y resolución de validación Zod |
| `@hookform/resolvers/zod` | `import { zodResolver } from '@hookform/resolvers/zod';` | Gestión de estado de formulario y resolución de validación Zod |
| `@tanstack/react-query` | `import { useQuery, useMutation, useQueryClient } from '@tanstack/react-query';` | Manejo declarativo de consultas asíncronas, caché y mutaciones |
| `lucide-react-native` | `import {     User,     Ticket,     Plus,     ChartNoAxesColumn,     StickyNotePlusIcon,     Car,     Pencil,     Trash2,     FileText,     CheckCircle2, } from 'lucide-react-native';` | Iconografía visual unificada de la interfaz |
| `@/components/` | `import {     Sheet,     SelectInput,     DateInput,     TextInput,     Card,     Button,     Icon,     Badge,     CardSkeleton,     Image,     CheckBoxes, } from '@/components/';` | Componentes atómicos de diseño y formulario compartidos |
| `@/App/service` | `import {     registrosService,     wsService,     registrosGet,     registrosGetId,     registrosPost,     registrosPatch,     registrosDelete, } from '@/App/service';` | Capa de transporte de datos API REST y sincronización WebSocket |
| `@/App/helpers` | `import { limpiarPayload, obtenerIdO, useServerErrors } from '@/App/helpers';` | Funciones auxiliares canónicas (alertas, formateo, utilidades) |
| `@/App/view/jornadas/types` | `import {     alcPruebaSchema,     alcPruebaEditSchema,     type ComisionRead,     type JornadaPersonalRead,     type AlcConductorRead,     type AlcVehiculoCiudadanoRead,     type AlcPruebaRead,     type IAlcPrueba,     type AlcPruebaFormValues, } from '@/App/view/jornadas/types';` | Contratos de tipado TypeScript y esquemas de validación Zod |
| `@/App/helpers` | `import { alertaBasica } from '@/App/helpers';` | Funciones auxiliares canónicas (alertas, formateo, utilidades) |
| `@/App/store` | `import { useJornadaStore, useUserStore } from '@/App/store';` | Acceso síncrono al estado global de la aplicación (Zustand) |
| `./IncidenciasConductorForm` | `import IncidenciasConductorForm from './IncidenciasConductorForm';` | Utilidad interna o externa |
| `./IncidenciasVehiculoForm` | `import IncidenciasVehiculoForm from './IncidenciasVehiculoForm';` | Utilidad interna o externa |
| `../Comunes` | `import { AlcoholimetroServicioCard } from '../Comunes';` | Utilidad interna o externa |

---

## 3. Problemáticas Específicas Resueltas en este Archivo
1. **Aislamiento de Responsabilidad**: Resuelve exclusivamente las necesidades de `Mutation Leaf` sin acoplar lógicas de otras capas.
2. **Compatibilidad con Gama Baja**: Evita sobrecargas en el render loop de Android asegurando referencias estables y delegando cálculos pesados.
3. **Consistencia de Contrato**: Respeta los tipos declarados en la carpeta canónica `types/`.

---

## 4. Archivos Hermanos para Paridad Arquitectónica
- Consulta otros componentes con clasificación `Mutation Leaf` en `project_index/` para verificar cómo se resuelven problemas idénticos antes de alterar este archivo.

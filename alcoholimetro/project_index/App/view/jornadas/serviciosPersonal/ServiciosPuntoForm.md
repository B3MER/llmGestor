# Índice Semántico y de Dependencias: ServiciosPuntoForm.tsx

## 1. Identificación
- **Archivo fuente**: [`App/view/jornadas/serviciosPersonal/ServiciosPuntoForm.tsx`](file:///home/sheimo/Desktop/csa/android-frontend/App/view/jornadas/serviciosPersonal/ServiciosPuntoForm.tsx)
- **Propósito**: Formulario Modal de Punto de Comisión (3.1)
- **Clasificación**: `Mutation Leaf`

---

## 2. Mapa de Importaciones Externas y su Motivo

| Origen | Declaración | Problemática Técnica que Resuelve |
|---|---|---|
| `react-native` | `import { View, Text } from 'react-native';` | Primitivas nativas de renderizado para Android/iOS |
| `react-hook-form` | `import { useForm, Controller, useWatch } from 'react-hook-form';` | Gestión de estado de formulario y resolución de validación Zod |
| `@hookform/resolvers/zod` | `import { zodResolver } from '@hookform/resolvers/zod';` | Gestión de estado de formulario y resolución de validación Zod |
| `@tanstack/react-query` | `import { useQuery, useMutation } from '@tanstack/react-query';` | Manejo declarativo de consultas asíncronas, caché y mutaciones |
| `lucide-react-native` | `import {     Sun,     Moon,     BriefcaseConveyorBelt,     Map,     MapPin,     Compass,     FileText,     Grid3x3,     Building2, } from 'lucide-react-native';` | Iconografía visual unificada de la interfaz |
| `@/components/` | `import { Sheet, Pills, SelectInput, Comboboxes, TextInput, TextArea, type OptionItem } from '@/components/';` | Componentes atómicos de diseño y formulario compartidos |
| `@/App/service` | `import { catalogosGet, registrosPost, registrosPatch } from '@/App/service';` | Capa de transporte de datos API REST y sincronización WebSocket |
| `@/App/helpers` | `import { obtenerIdO, obtenerDescripcionO, useServerErrors, esTurnoDiurno, esTurnoNocturno } from '@/App/helpers';` | Funciones auxiliares canónicas (alertas, formateo, utilidades) |
| `@/App/store` | `import { useJornadaStore } from '@/App/store';` | Acceso síncrono al estado global de la aplicación (Zustand) |
| `../types` | `import {     type GestionServicioFormProps,     type GestionServicioFormValues,     type UbicacionRead,     gestionServicioSchema,     gestionServicioEditSchema, } from '../types';` | Contratos de tipado TypeScript y esquemas de validación Zod |

---

## 3. Problemáticas Específicas Resueltas en este Archivo
1. **Aislamiento de Responsabilidad**: Resuelve exclusivamente las necesidades de `Mutation Leaf` sin acoplar lógicas de otras capas.
2. **Compatibilidad con Gama Baja**: Evita sobrecargas en el render loop de Android asegurando referencias estables y delegando cálculos pesados.
3. **Consistencia de Contrato**: Respeta los tipos declarados en la carpeta canónica `types/`.

---

## 4. Archivos Hermanos para Paridad Arquitectónica
- Consulta otros componentes con clasificación `Mutation Leaf` en `project_index/` para verificar cómo se resuelven problemas idénticos antes de alterar este archivo.

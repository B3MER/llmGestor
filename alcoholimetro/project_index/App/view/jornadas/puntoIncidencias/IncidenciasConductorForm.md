# Índice Semántico y de Dependencias: IncidenciasConductorForm.tsx

## 1. Identificación
- **Archivo fuente**: [`App/view/jornadas/puntoIncidencias/IncidenciasConductorForm.tsx`](file:///home/sheimo/Desktop/csa/android-frontend/App/view/jornadas/puntoIncidencias/IncidenciasConductorForm.tsx)
- **Propósito**: Formulario Modal de Conductor Ciudadano (3.3)
- **Clasificación**: `Mutation Leaf`

---

## 2. Mapa de Importaciones Externas y su Motivo

| Origen | Declaración | Problemática Técnica que Resuelve |
|---|---|---|
| `react-native` | `import { View } from 'react-native';` | Primitivas nativas de renderizado para Android/iOS |
| `react-hook-form` | `import { useForm, Controller, useWatch } from 'react-hook-form';` | Gestión de estado de formulario y resolución de validación Zod |
| `@hookform/resolvers/zod` | `import { zodResolver } from '@hookform/resolvers/zod';` | Gestión de estado de formulario y resolución de validación Zod |
| `@tanstack/react-query` | `import { useQuery, useMutation } from '@tanstack/react-query';` | Manejo declarativo de consultas asíncronas, caché y mutaciones |
| `lucide-react-native` | `import {     User,     Calendar,     MapPin,     Flag,     Ruler,     Activity,     Users,     Eye,     Shirt,     FileText,     CreditCard,     Hash, } from 'lucide-react-native';` | Iconografía visual unificada de la interfaz |
| `@/components/` | `import {     Sheet,     SelectInput,     Comboboxes,     DateInput,     TextInput,     MediaInput,     Pills,     type MediaFile,     type OptionItem, } from '@/components/';` | Componentes atómicos de diseño y formulario compartidos |
| `@/App/service` | `import { catalogosGet, registrosPost, registrosPatch } from '@/App/service';` | Capa de transporte de datos API REST y sincronización WebSocket |
| `@/App/helpers` | `import { prepararFormDataConMedia, limpiarPayload, obtenerIdO, obtenerDescripcionO, useServerErrors } from '@/App/helpers';` | Funciones auxiliares canónicas (alertas, formateo, utilidades) |
| `@/App/view/jornadas/types` | `import {     alcConductorSchema,     alcConductorEditSchema,     type ComisionRead,     type AlcConductorRead,     type AlcConductorFormValues, } from '@/App/view/jornadas/types';` | Contratos de tipado TypeScript y esquemas de validación Zod |

---

## 3. Problemáticas Específicas Resueltas en este Archivo
1. **Aislamiento de Responsabilidad**: Resuelve exclusivamente las necesidades de `Mutation Leaf` sin acoplar lógicas de otras capas.
2. **Compatibilidad con Gama Baja**: Evita sobrecargas en el render loop de Android asegurando referencias estables y delegando cálculos pesados.
3. **Consistencia de Contrato**: Respeta los tipos declarados en la carpeta canónica `types/`.

---

## 4. Archivos Hermanos para Paridad Arquitectónica
- Consulta otros componentes con clasificación `Mutation Leaf` en `project_index/` para verificar cómo se resuelven problemas idénticos antes de alterar este archivo.

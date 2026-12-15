# Índice Semántico y de Dependencias: ServiciosPersonalForm.tsx

## 1. Identificación
- **Archivo fuente**: [`App/view/jornadas/serviciosPersonal/ServiciosPersonalForm.tsx`](file:///home/sheimo/Desktop/csa/android-frontend/App/view/jornadas/serviciosPersonal/ServiciosPersonalForm.tsx)
- **Propósito**: Formulario Modal de Asignación de Personal (3.1)
- **Clasificación**: `Mutation Leaf`

---

## 2. Mapa de Importaciones Externas y su Motivo

| Origen | Declaración | Problemática Técnica que Resuelve |
|---|---|---|
| `react-native` | `import { View, Text } from 'react-native';` | Primitivas nativas de renderizado para Android/iOS |
| `react-hook-form` | `import { useForm, Controller, useWatch } from 'react-hook-form';` | Gestión de estado de formulario y resolución de validación Zod |
| `@hookform/resolvers/zod` | `import { zodResolver } from '@hookform/resolvers/zod';` | Gestión de estado de formulario y resolución de validación Zod |
| `@tanstack/react-query` | `import { useQuery, useMutation } from '@tanstack/react-query';` | Manejo declarativo de consultas asíncronas, caché y mutaciones |
| `lucide-react-native` | `import { Car, User, CarTaxiFront, Shield, ScrollText, Users, Mic } from 'lucide-react-native';` | Iconografía visual unificada de la interfaz |
| `@/components/` | `import { Sheet, Comboboxes, CheckBoxes, type OptionItem } from '@/components/';` | Componentes atómicos de diseño y formulario compartidos |
| `@/App/service` | `import { registrosGet, registrosPost, registrosPatch } from '@/App/service';` | Capa de transporte de datos API REST y sincronización WebSocket |
| `@/App/helpers` | `import { obtenerIdO, obtenerDescripcionO, useServerErrors } from '@/App/helpers';` | Funciones auxiliares canónicas (alertas, formateo, utilidades) |
| `../types` | `import {     jornadaPersonalSchema,     jornadaPersonalEditSchema,     type ComisionRead,     type JornadaPersonalRead,     type JornadaPersonalDetail,     type JornadaPersonalFormValues, } from '../types';` | Contratos de tipado TypeScript y esquemas de validación Zod |

---

## 3. Problemáticas Específicas Resueltas en este Archivo
1. **Aislamiento de Responsabilidad**: Resuelve exclusivamente las necesidades de `Mutation Leaf` sin acoplar lógicas de otras capas.
2. **Compatibilidad con Gama Baja**: Evita sobrecargas en el render loop de Android asegurando referencias estables y delegando cálculos pesados.
3. **Consistencia de Contrato**: Respeta los tipos declarados en la carpeta canónica `types/`.

---

## 4. Archivos Hermanos para Paridad Arquitectónica
- Consulta otros componentes con clasificación `Mutation Leaf` en `project_index/` para verificar cómo se resuelven problemas idénticos antes de alterar este archivo.

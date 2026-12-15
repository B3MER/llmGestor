# Índice Semántico y de Dependencias: ServiciosInfo.tsx

## 1. Identificación
- **Archivo fuente**: [`App/view/jornadas/serviciosPersonal/ServiciosInfo.tsx`](file:///home/sheimo/Desktop/csa/android-frontend/App/view/jornadas/serviciosPersonal/ServiciosInfo.tsx)
- **Propósito**: Modal de Detalle de Servicio en Modo Solo Lectura (3.1)
- **Clasificación**: `Read-only Detail`

---

## 2. Mapa de Importaciones Externas y su Motivo

| Origen | Declaración | Problemática Técnica que Resuelve |
|---|---|---|
| `react` | `import React from 'react';` | Utilidad interna o externa |
| `react-native` | `import { View, Text } from 'react-native';` | Primitivas nativas de renderizado para Android/iOS |
| `lucide-react-native` | `import { Sun, Moon, Users, UserCheck } from 'lucide-react-native';` | Iconografía visual unificada de la interfaz |
| `@/components` | `import { Sheet, Icon, Badge, Empty } from '@/components';` | Componentes atómicos de diseño y formulario compartidos |
| `@/App/helpers` | `import { obtenerDescripcionO, esTurnoDiurno } from '@/App/helpers';` | Funciones auxiliares canónicas (alertas, formateo, utilidades) |
| `../types` | `import { type ComisionRead, type JornadaPersonalRead } from '../types';` | Contratos de tipado TypeScript y esquemas de validación Zod |
| `../Comunes` | `import { AlcoholimetroPersonal, AlcoholimetroServicio } from '../Comunes';` | Utilidad interna o externa |

---

## 3. Problemáticas Específicas Resueltas en este Archivo
1. **Aislamiento de Responsabilidad**: Resuelve exclusivamente las necesidades de `Read-only Detail` sin acoplar lógicas de otras capas.
2. **Compatibilidad con Gama Baja**: Evita sobrecargas en el render loop de Android asegurando referencias estables y delegando cálculos pesados.
3. **Consistencia de Contrato**: Respeta los tipos declarados en la carpeta canónica `types/`.

---

## 4. Archivos Hermanos para Paridad Arquitectónica
- Consulta otros componentes con clasificación `Read-only Detail` en `project_index/` para verificar cómo se resuelven problemas idénticos antes de alterar este archivo.

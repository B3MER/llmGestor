# Índice Semántico y de Dependencias: AlcoholimetroServicioCard.tsx

## 1. Identificación
- **Archivo fuente**: [`App/view/jornadas/Comunes/AlcoholimetroServicioCard.tsx`](file:///home/sheimo/Desktop/csa/android-frontend/App/view/jornadas/Comunes/AlcoholimetroServicioCard.tsx)
- **Propósito**: Tarjeta Presentacional de Comisión/Punto de Servicio
- **Clasificación**: `Dumb Component`

---

## 2. Mapa de Importaciones Externas y su Motivo

| Origen | Declaración | Problemática Técnica que Resuelve |
|---|---|---|
| `react` | `import React from 'react';` | Utilidad interna o externa |
| `react-native` | `import { View, Text } from 'react-native';` | Primitivas nativas de renderizado para Android/iOS |
| `lucide-react-native` | `import { MapPin, Sun, Moon, Compass, Hash, Replace, Pencil, Trash2, Users, AlertCircle } from 'lucide-react-native';` | Iconografía visual unificada de la interfaz |
| `@/components` | `import { Card, Icon, Badge } from '@/components';` | Componentes atómicos de diseño y formulario compartidos |
| `@/App/helpers` | `import { formatField, obtenerDescripcionO, esTurnoDiurno } from '@/App/helpers';` | Funciones auxiliares canónicas (alertas, formateo, utilidades) |
| `../types` | `import { type Comision, type ComisionRead, type JornadaPersonalRead } from '../types';` | Contratos de tipado TypeScript y esquemas de validación Zod |

---

## 3. Problemáticas Específicas Resueltas en este Archivo
1. **Aislamiento de Responsabilidad**: Resuelve exclusivamente las necesidades de `Dumb Component` sin acoplar lógicas de otras capas.
2. **Compatibilidad con Gama Baja**: Evita sobrecargas en el render loop de Android asegurando referencias estables y delegando cálculos pesados.
3. **Consistencia de Contrato**: Respeta los tipos declarados en la carpeta canónica `types/`.

---

## 4. Archivos Hermanos para Paridad Arquitectónica
- Consulta otros componentes con clasificación `Dumb Component` en `project_index/` para verificar cómo se resuelven problemas idénticos antes de alterar este archivo.

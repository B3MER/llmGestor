# Índice Semántico y de Dependencias: GestionCards.tsx

## 1. Identificación
- **Archivo fuente**: [`App/view/jornadas/puntoGestion/GestionCards.tsx`](file:///home/sheimo/Desktop/csa/android-frontend/App/view/jornadas/puntoGestion/GestionCards.tsx)
- **Propósito**: Virtualizador de Lista de Personal de Apoyo (3.2)
- **Clasificación**: `List Virtualizer`

---

## 2. Mapa de Importaciones Externas y su Motivo

| Origen | Declaración | Problemática Técnica que Resuelve |
|---|---|---|
| `react-native` | `import { View, Text, FlatList, Platform, RefreshControlProps } from 'react-native';` | Primitivas nativas de renderizado para Android/iOS |
| `lucide-react-native` | `import { Car, ShieldCheck, ShieldUser, Pencil, Trash2, Users, Building2 } from 'lucide-react-native';` | Iconografía visual unificada de la interfaz |
| `@/components/` | `import { Card, Icon, Badge, Empty, CardSkeleton } from '@/components/';` | Componentes atómicos de diseño y formulario compartidos |
| `../Comunes` | `import { AlcoholimetroPersonal, JornadaInfoHeader, type InfoCardData } from '../Comunes';` | Utilidad interna o externa |
| `@/App/helpers` | `import { formatField } from '@/App/helpers';` | Funciones auxiliares canónicas (alertas, formateo, utilidades) |

---

## 3. Problemáticas Específicas Resueltas en este Archivo
1. **Aislamiento de Responsabilidad**: Resuelve exclusivamente las necesidades de `List Virtualizer` sin acoplar lógicas de otras capas.
2. **Compatibilidad con Gama Baja**: Evita sobrecargas en el render loop de Android asegurando referencias estables y delegando cálculos pesados.
3. **Consistencia de Contrato**: Respeta los tipos declarados en la carpeta canónica `types/`.

---

## 4. Archivos Hermanos para Paridad Arquitectónica
- Consulta otros componentes con clasificación `List Virtualizer` en `project_index/` para verificar cómo se resuelven problemas idénticos antes de alterar este archivo.

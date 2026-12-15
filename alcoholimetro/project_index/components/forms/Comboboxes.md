# Índice Semántico y de Dependencias: Comboboxes.tsx

## 1. Identificación
- **Archivo fuente**: [`components/forms/Comboboxes.tsx`](file:///home/sheimo/Desktop/csa/android-frontend/components/forms/Comboboxes.tsx)
- **Propósito**: Componente Base de Formulario (Buscador/Selector Pasivo)
- **Clasificación**: `Dumb Component`

---

## 2. Mapa de Importaciones Externas y su Motivo

| Origen | Declaración | Problemática Técnica que Resuelve |
|---|---|---|
| `react-native` | `import { View, Text, Pressable, FlatList, TouchableOpacity, TextInput as RNTextInput, type ListRenderItem } from 'react-native';` | Primitivas nativas de renderizado para Android/iOS |
| `lucide-react-native` | `import { ChevronDown, X, Search } from 'lucide-react-native';` | Iconografía visual unificada de la interfaz |
| `../layout/Sheet` | `import Sheet from '../layout/Sheet';` | Utilidad interna o externa |
| `../layout/Empty` | `import Empty from '../layout/Empty';` | Utilidad interna o externa |
| `../skeletons/ListSkeleton` | `import ListSkeleton from '../skeletons/ListSkeleton';` | Utilidad interna o externa |

---

## 3. Problemáticas Específicas Resueltas en este Archivo
1. **Aislamiento de Responsabilidad**: Resuelve exclusivamente las necesidades de `Dumb Component` sin acoplar lógicas de otras capas.
2. **Compatibilidad con Gama Baja**: Evita sobrecargas en el render loop de Android asegurando referencias estables y delegando cálculos pesados.
3. **Consistencia de Contrato**: Respeta los tipos declarados en la carpeta canónica `types/`.

---

## 4. Archivos Hermanos para Paridad Arquitectónica
- Consulta otros componentes con clasificación `Dumb Component` en `project_index/` para verificar cómo se resuelven problemas idénticos antes de alterar este archivo.

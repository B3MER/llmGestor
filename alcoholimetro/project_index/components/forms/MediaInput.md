# Índice Semántico y de Dependencias: MediaInput.tsx

## 1. Identificación
- **Archivo fuente**: [`components/forms/MediaInput.tsx`](file:///home/sheimo/Desktop/csa/android-frontend/components/forms/MediaInput.tsx)
- **Propósito**: Componente Base de Formulario (Captura y Compresión de Imágenes)
- **Clasificación**: `Dumb Component`

---

## 2. Mapa de Importaciones Externas y su Motivo

| Origen | Declaración | Problemática Técnica que Resuelve |
|---|---|---|
| `react-native` | `import { View, Text, TouchableOpacity } from 'react-native';` | Primitivas nativas de renderizado para Android/iOS |
| `expo-image` | `import { Image as ExpoImage } from 'expo-image';` | Utilidad interna o externa |
| `expo-image-picker` | `import * as ImagePicker from 'expo-image-picker';` | Utilidad interna o externa |
| `expo-image-manipulator` | `import * as ImageManipulator from 'expo-image-manipulator';` | Utilidad interna o externa |
| `lucide-react-native` | `import { Camera, Image as ImageIcon, Trash2 } from 'lucide-react-native';` | Iconografía visual unificada de la interfaz |
| `@/components/layout/Icon` | `import Icon from '@/components/layout/Icon';` | Componentes atómicos de diseño y formulario compartidos |
| `@/App/helpers` | `import { errorHandler } from '@/App/helpers';` | Funciones auxiliares canónicas (alertas, formateo, utilidades) |

---

## 3. Problemáticas Específicas Resueltas en este Archivo
1. **Aislamiento de Responsabilidad**: Resuelve exclusivamente las necesidades de `Dumb Component` sin acoplar lógicas de otras capas.
2. **Compatibilidad con Gama Baja**: Evita sobrecargas en el render loop de Android asegurando referencias estables y delegando cálculos pesados.
3. **Consistencia de Contrato**: Respeta los tipos declarados en la carpeta canónica `types/`.

---

## 4. Archivos Hermanos para Paridad Arquitectónica
- Consulta otros componentes con clasificación `Dumb Component` en `project_index/` para verificar cómo se resuelven problemas idénticos antes de alterar este archivo.

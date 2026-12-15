# Índice Semántico y de Dependencias: ServiciosCards.tsx

## 1. Identificación
- **Archivo fuente**: [`App/view/jornadas/serviciosPersonal/ServiciosCards.tsx`](file:///home/sheimo/Desktop/csa/android-frontend/App/view/jornadas/serviciosPersonal/ServiciosCards.tsx)
- **Propósito**: Virtualizador de Lista de Puntos de Servicio (3.1)
- **Clasificación**: `List Virtualizer`

---

## 2. Mapa de Importaciones Externas y su Motivo

| Origen | Declaración | Problemática Técnica que Resuelve |
|---|---|---|
| `react-native` | `import { View, FlatList, Platform, RefreshControlProps } from 'react-native';` | Primitivas nativas de renderizado para Android/iOS |
| `lucide-react-native` | `import { MapPinOff } from 'lucide-react-native';` | Iconografía visual unificada de la interfaz |
| `@/components/` | `import { Empty, CardSkeleton } from '@/components/';` | Componentes atómicos de diseño y formulario compartidos |
| `../Comunes` | `import { AlcoholimetroServicioCard } from '../Comunes';` | Utilidad interna o externa |

---

## 3. Problemáticas Específicas Resueltas en este Archivo
1. **Aislamiento de Responsabilidad**: Resuelve exclusivamente las necesidades de `List Virtualizer` sin acoplar lógicas de otras capas.
2. **Compatibilidad con Gama Baja**: Evita sobrecargas en el render loop de Android asegurando referencias estables y delegando cálculos pesados.
3. **Consistencia de Contrato**: Respeta los tipos declarados en la carpeta canónica `types/`.

---

## 4. Archivos Hermanos para Paridad Arquitectónica
- Consulta otros componentes con clasificación `List Virtualizer` en `project_index/` para verificar cómo se resuelven problemas idénticos antes de alterar este archivo.

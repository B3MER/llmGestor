# Índice Semántico y de Dependencias: ServiciosHeader.tsx

## 1. Identificación
- **Archivo fuente**: [`App/view/jornadas/serviciosPersonal/ServiciosHeader.tsx`](file:///home/sheimo/Desktop/csa/android-frontend/App/view/jornadas/serviciosPersonal/ServiciosHeader.tsx)
- **Propósito**: Cabecera de Control de Jornada (3.1)
- **Clasificación**: `Action Header`

---

## 2. Mapa de Importaciones Externas y su Motivo

| Origen | Declaración | Problemática Técnica que Resuelve |
|---|---|---|
| `react-native` | `import { View, Text, Pressable } from 'react-native';` | Primitivas nativas de renderizado para Android/iOS |
| `@tanstack/react-query` | `import { useQuery, useMutation, useQueryClient } from '@tanstack/react-query';` | Manejo declarativo de consultas asíncronas, caché y mutaciones |
| `lucide-react-native` | `import { Power, Play } from 'lucide-react-native';` | Iconografía visual unificada de la interfaz |
| `@/components` | `import { Icon } from '@/components';` | Componentes atómicos de diseño y formulario compartidos |
| `@/App/store` | `import { useJornadaStore } from '@/App/store';` | Acceso síncrono al estado global de la aplicación (Zustand) |
| `@/App/service` | `import { registrosGet, registrosPatch, registrosPost, wsService } from '@/App/service';` | Capa de transporte de datos API REST y sincronización WebSocket |
| `@/App/helpers` | `import { alertaBasica, errorHandler } from '@/App/helpers';` | Funciones auxiliares canónicas (alertas, formateo, utilidades) |
| `../Comunes` | `import { esServicioIncompleto } from '../Comunes';` | Utilidad interna o externa |

---

## 3. Problemáticas Específicas Resueltas en este Archivo
1. **Aislamiento de Responsabilidad**: Resuelve exclusivamente las necesidades de `Action Header` sin acoplar lógicas de otras capas.
2. **Compatibilidad con Gama Baja**: Evita sobrecargas en el render loop de Android asegurando referencias estables y delegando cálculos pesados.
3. **Consistencia de Contrato**: Respeta los tipos declarados en la carpeta canónica `types/`.

---

## 4. Archivos Hermanos para Paridad Arquitectónica
- Consulta otros componentes con clasificación `Action Header` en `project_index/` para verificar cómo se resuelven problemas idénticos antes de alterar este archivo.

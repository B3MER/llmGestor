# Índice Semántico y de Dependencias: IncidenciasInfo.tsx

## 1. Identificación
- **Archivo fuente**: [`App/view/jornadas/puntoIncidencias/IncidenciasInfo.tsx`](file:///home/sheimo/Desktop/csa/android-frontend/App/view/jornadas/puntoIncidencias/IncidenciasInfo.tsx)
- **Propósito**: Modal de Detalle de Prueba e Infractor (3.3)
- **Clasificación**: `Read-only Detail`

---

## 2. Mapa de Importaciones Externas y su Motivo

| Origen | Declaración | Problemática Técnica que Resuelve |
|---|---|---|
| `react-native` | `import { View, Text, ScrollView } from 'react-native';` | Primitivas nativas de renderizado para Android/iOS |
| `@tanstack/react-query` | `import { useQuery } from '@tanstack/react-query';` | Manejo declarativo de consultas asíncronas, caché y mutaciones |
| `@/components/` | `import { Sheet, Pills, Image, Badge, Table, Row } from '@/components/';` | Componentes atómicos de diseño y formulario compartidos |
| `lucide-react-native` | `import {     AlertTriangle,     ShieldCheck,     Car,     User,     FileText,     IdCard,     ScanFace,     ClipboardList,     Scale,     Warehouse,     Users, } from 'lucide-react-native';` | Iconografía visual unificada de la interfaz |
| `@/App/helpers` | `import { formatearFecha, obtenerDescripcionO } from '@/App/helpers';` | Funciones auxiliares canónicas (alertas, formateo, utilidades) |
| `@/App/service` | `import { registrosGet } from '@/App/service';` | Capa de transporte de datos API REST y sincronización WebSocket |
| `@/App/store` | `import { useJornadaStore, useUserStore } from '@/App/store';` | Acceso síncrono al estado global de la aplicación (Zustand) |
| `../helpers` | `import { construirTarjetaRND, compartirTexto } from '../helpers';` | Funciones auxiliares canónicas (alertas, formateo, utilidades) |
| `./IncidenciasRemisionForm` | `import IncidenciasRemisionForm from './IncidenciasRemisionForm';` | Utilidad interna o externa |
| `./IncidenciasOntarioForm` | `import IncidenciasOntarioForm from './IncidenciasOntarioForm';` | Utilidad interna o externa |

---

## 3. Problemáticas Específicas Resueltas en este Archivo
1. **Aislamiento de Responsabilidad**: Resuelve exclusivamente las necesidades de `Read-only Detail` sin acoplar lógicas de otras capas.
2. **Compatibilidad con Gama Baja**: Evita sobrecargas en el render loop de Android asegurando referencias estables y delegando cálculos pesados.
3. **Consistencia de Contrato**: Respeta los tipos declarados en la carpeta canónica `types/`.

---

## 4. Archivos Hermanos para Paridad Arquitectónica
- Consulta otros componentes con clasificación `Read-only Detail` en `project_index/` para verificar cómo se resuelven problemas idénticos antes de alterar este archivo.

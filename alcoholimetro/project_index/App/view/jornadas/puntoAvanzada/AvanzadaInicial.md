# Índice Semántico y de Dependencias: AvanzadaInicial.tsx

## 1. Identificación
- **Archivo fuente**: [`App/view/jornadas/puntoAvanzada/AvanzadaInicial.tsx`](file:///home/sheimo/Desktop/csa/android-frontend/App/view/jornadas/puntoAvanzada/AvanzadaInicial.tsx)
- **Propósito**: Pantalla Orquestadora de Corte de Avanzada (3.4)
- **Clasificación**: `Smart Container`

---

## 2. Mapa de Importaciones Externas y su Motivo

| Origen | Declaración | Problemática Técnica que Resuelve |
|---|---|---|
| `react-native` | `import { RefreshControl, View } from 'react-native';` | Primitivas nativas de renderizado para Android/iOS |
| `@react-navigation/native` | `import { useIsFocused } from '@react-navigation/native';` | Utilidad interna o externa |
| `@tanstack/react-query` | `import { useQuery, useQueryClient } from '@tanstack/react-query';` | Manejo declarativo de consultas asíncronas, caché y mutaciones |
| `@/components/` | `import { Button } from '@/components/';` | Componentes atómicos de diseño y formulario compartidos |
| `@/App/service` | `import {     registrosGet,     registrosGetId,     registrosService, } from '@/App/service';` | Capa de transporte de datos API REST y sincronización WebSocket |
| `@/App/store` | `import { useJornadaStore } from '@/App/store';` | Acceso síncrono al estado global de la aplicación (Zustand) |
| `@/App/helpers` | `import { useRefreshControl } from '@/App/helpers';` | Funciones auxiliares canónicas (alertas, formateo, utilidades) |
| `../Comunes` | `import { AlcoholimetroServicioGestion } from '../Comunes';` | Utilidad interna o externa |
| `./AvanzadaForm` | `import AvanzadaForm from './AvanzadaForm';` | Utilidad interna o externa |
| `./AvanzadaTransporteForm` | `import AvanzadaTransporteForm from './AvanzadaTransporteForm';` | Utilidad interna o externa |
| `../helpers` | `import { construirTarjetaAvanzada, compartirTexto } from '../helpers';` | Funciones auxiliares canónicas (alertas, formateo, utilidades) |

---

## 3. Problemáticas Específicas Resueltas en este Archivo
1. **Aislamiento de Responsabilidad**: Resuelve exclusivamente las necesidades de `Smart Container` sin acoplar lógicas de otras capas.
2. **Compatibilidad con Gama Baja**: Evita sobrecargas en el render loop de Android asegurando referencias estables y delegando cálculos pesados.
3. **Consistencia de Contrato**: Respeta los tipos declarados en la carpeta canónica `types/`.

---

## 4. Archivos Hermanos para Paridad Arquitectónica
- Consulta otros componentes con clasificación `Smart Container` en `project_index/` para verificar cómo se resuelven problemas idénticos antes de alterar este archivo.

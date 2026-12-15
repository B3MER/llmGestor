# Índice Semántico y de Dependencias: globals.ts.tsx

## 1. Identificación
- **Archivo fuente**: [`App/helpers/globals.ts`](file:///home/sheimo/Desktop/csa/android-frontend/App/helpers/globals.ts)
- **Propósito**: Utilidades Globales y Hooks de Formulario
- **Clasificación**: `Utility Layer`

---

## 2. Mapa de Importaciones Externas y su Motivo

| Origen | Declaración | Problemática Técnica que Resuelve |
|---|---|---|
| `react` | `import { useEffect, useState, useCallback } from 'react';` | Utilidad interna o externa |
| `react-native` | `import { Platform } from 'react-native';` | Primitivas nativas de renderizado para Android/iOS |
| `axios` | `import { isAxiosError, isCancel } from 'axios';` | Utilidad interna o externa |
| `./alertPill` | `import { alertaPill } from './alertPill';` | Utilidad interna o externa |

---

## 3. Problemáticas Específicas Resueltas en este Archivo
1. **Aislamiento de Responsabilidad**: Resuelve exclusivamente las necesidades de `Utility Layer` sin acoplar lógicas de otras capas.
2. **Compatibilidad con Gama Baja**: Evita sobrecargas en el render loop de Android asegurando referencias estables y delegando cálculos pesados.
3. **Consistencia de Contrato**: Respeta los tipos declarados en la carpeta canónica `types/`.

---

## 4. Archivos Hermanos para Paridad Arquitectónica
- Consulta otros componentes con clasificación `Utility Layer` en `project_index/` para verificar cómo se resuelven problemas idénticos antes de alterar este archivo.

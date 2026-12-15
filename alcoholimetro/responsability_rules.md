# Radiografía de Responsabilidades Actuales — Alcoholímetro (`android-frontend`)

Este documento expone la **realidad técnica actual** del código en `App/view/jornadas/` y `components/forms/`, señalando los excesos de responsabilidad detectados, las lógicas duplicadas y las inconsistencias de paridad entre módulos.

---

## 1. Excesos de Responsabilidad Detectados

### 1.1 Componentes de Formulario (`components/forms/`)
* **Estado previo**:
  - `Comboboxes.tsx` gestionaba temporizadores `debounce` manuales con `useRef`, llamadas de red directas (`fetchData`) y estado local `isSearching`, rompiendo la arquitectura de TanStack Query y saturando dispositivos de gama baja.
  - `TextInput.tsx` agrupaba lógica de selección de documentos de Expo (`expo-document-picker`) y selectores de fecha (`DateTimePicker`), volviéndolo un componente monolítico.
  - Contratos con prop obsoleta `id` requerida por herencia de Vue/DOM.
* **Estado actual tras refactor base**:
  - Limpiado y desacoplado a componentes pasivos (`Dumb`).
  - `DateInput.tsx` extraído como componente atómico independiente.
  - Falta propagar esta paridad a las 10 vistas consumidoras.

### 1.2 Módulo 3.1: Servicios y Personal (`serviciosPersonal/`)
* **`ServiciosPuntoForm.tsx`**:
  - Realizaba llamadas imperativas a la API (`registrosGet('jornada', ...)`) para obtener la jornada activa, a pesar de que el estado ya residía en el store síncrono de Zustand (`useJornadaStore`).
  - Redefinía `staleTime` o realizaba peticiones de catálogos cuando `queryClient.ts` ya los tiene cubiertos globalmente con `staleTime: Infinity`.
  - Pasaba opciones indexadas (`options={{ servicio: lista }}`) en lugar de arreglos planos.
* **`ServiciosPersonalForm.tsx`**:
  - Aún pasa `options={{ personal: lista }}` y `options={{ vehiculo: lista }}`.
  - Sigue utilizando `fetchData` y `id` heredados.

### 1.3 Módulo 3.2: Gestión de Punto (`puntoGestion/`)
* **`GestionCards.tsx` vs `GestionApoyoForm.tsx`**:
  - `GestionCards` agrupa la virtualización con `FlatList` y el renderizado de filtros, pero algunas tarjetas como `AlcoholimetroServicioGestion` asumen lógica de cálculo de estado incompleto (`esServicioIncompleto`).
  - `GestionApoyoForm.tsx` contiene mapeo condicional por roles que podría ser reutilizado por `ServiciosPersonalForm.tsx`.

### 1.4 Módulo 3.3: Incidencias de Punto (`puntoIncidencias/`)
* **Sobrepeso en formularios**:
  - `IncidenciasTicketForm.tsx` supera las 840 líneas, orquestando formularios de prueba, modales de edición de conductor y vehículo dentro del mismo archivo.
  - `IncidenciasConductorForm.tsx` supera las 870 líneas, manejando validación de CURP, RFC, nacionalidad, fotografía en base64/FormData y selectores de catálogos.
  - Duplicación de lógica de preparación de `FormData` para imágenes cuando ya existe `prepararFormDataConMedia` en `@/App/helpers`.

### 1.5 Módulo 3.4: Avanzada de Punto (`puntoAvanzada/`)
* **`AvanzadaForm.tsx` y `AvanzadaTransporteForm.tsx`**:
  - Ambos manejan cálculo de discrepancias contra el total de AlcohoStop de forma local, en vez de un selector centralizado.

---

## 2. Inconsistencias de Paridad Detectadas entre Módulos

| Concepto | Módulo 3.1 | Módulo 3.2 | Módulo 3.3 | Módulo 3.4 |
|---|---|---|---|---|
| **Paso de opciones** | Arreglo plano (refactorizado) | Objeto indexado `{ apoyo_adscripcion: [] }` | Objeto indexado `{ identificacion: [] }` | Objeto indexado `{ tipo_transporte: [] }` |
| **Búsqueda en combos** | `onSearchChange` | `fetchData` con debounce | `fetchData` con debounce | `fetchData` con debounce |
| **Campos de Fecha** | `<DateInput />` | No aplica | `<TextInput type="date" />` | No aplica |
| **Manejo de Errores** | Directo `errors.campo?.message` | Directo `errors.campo?.message` | Directo `errors.campo?.message` | `setError` manuales en submit |
| **Catálogos estáticos** | Consulta `catalogosGet` | Consulta `catalogosGet` con `staleTime: Infinity` | Consulta `catalogosGet` | Consulta `catalogosGet` |

---

## 3. Plan de Acción Inmediato
1. Homologar las 10 vistas consumidoras al estándar plano y desacoplado.
2. Usar `responsability_rules_idea.md` como la meta inmutable de diseño.
3. Asegurar que ningún agente modifique un componente sin consultar su ficha en `project_index/` y `responsability/`.

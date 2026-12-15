# Función Canónica: `esServicioIncompleto`

## 1. Identificación
- **Archivo origen**: `App/view/jornadas/Comunes/AlcoholimetroServicioCard.tsx`
- **Firma**: `esServicioIncompleto(comision?: Comision | ComisionRead | null): boolean`

## 2. Propósito y Problemática que Resuelve
Comprueba si un punto de comisión tiene campos obligatorios vacíos (servicio, turno, sector, ubicación CP, dirección, cuadrante, región o referencia).

## 3. Cuándo DEBE usarse
En cabeceras y tarjetas para mostrar advertencias y antes de finalizar la jornada para bloquear el cierre con puntos incompletos.

## 4. Ejemplo Canónico de Uso
```ts
if (esServicioIncompleto(comision)) { alertaBasica('Puntos incompletos', '...'); }
```

## 5. Prohibición de Reinvención
❌ PROHIBIDO re-implementar esta lógica mediante funciones locales o utilidades duplicadas en archivos de vistas o componentes.

# Registro de Modificaciones: index.ts

### [2026-12-09 08:36] — Separación de helpers globales vs dominio de jornadas
- **Zonas afectadas**: compartirTexto, globals.ts
- **Cambio realizado**: Movido compartirTexto a App/helpers y retirados esTurnoDiurno/esTurnoNocturno hacia jornadas/utils
- **Motivo**: Mantener App/helpers agnóstico y reutilizable entre proyectos
- **Estado**: Completado

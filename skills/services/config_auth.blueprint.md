# Plano Genérico: Configuración de Entorno y Sesión (`config_auth`)

## 1. Triggers de Carga
- **Archivos**: `services/config*`, `services/auth*`, `config/env*`, `services/session*`
- **Intención**: `configuración de entorno, url base, sesión, autenticación, credenciales, interceptor de autorización, renovación de token`

## 2. El Patrón Dorado (Golden Path)
La configuración de entorno y el ciclo de credenciales se implementan mediante **Validación Inmutable con Fallo Temprano (Fail-Fast)** y un **Gestor Cohesivo de Sesión con Cerrojo de Vuelo Único (Single-Flight Refresh)** bajo estricto criterio **KISS**.

### 2.1. Resolución Explícita de Entorno (Fail-Fast)
- **Validación Síncrona en Arranque:** Una función pura valida al iniciar la aplicación que la dirección base HTTP exista y posea esquema válido, derivando de forma determinista la dirección base de tiempo real (o validándola si se declara por separado) y normalizando barras finales una sola vez.
- **Cero Respaldos Ocultos:** Si falta la dirección base o su formato es inválido, lanza de inmediato el error canónico de configuración sin asumir servidores ni puertos locales por defecto.

### 2.2. Gestor Cohesivo de Sesión (Sin Abstracciones Ceremoniales)
- **Simplicidad Orientada a Objetos:** Una única clase cohesiva encapsula la lectura, persistencia y revocación de credenciales apoyándose directamente en las primitivas nativas del entorno (almacenamiento inyectable para pruebas y canal nativo de difusión entre contextos paralelos cuando esté disponible), con método destructor explícito.
- **Política contra Sobre-Ingeniería:** Solo se extrae una interfaz polimórfica de almacenamiento si el subsistema realmente coexiste con múltiples motores físicos distintos en tiempo de ejecución; se prohíben clases base abstractas vacías o modos especulativos no utilizados.
- **Inyección Limpia de Cabeceras:** Clasifica rutas públicas y protegidas mediante un conjunto declarativo explícito (sin expresiones regulares frágiles), adjuntando la credencial activa y devolviendo la referencia exacta del token enviado para detectar rotaciones concurrentes.

### 2.3. Renovación Determinista de Vuelo Único (Single-Flight Refresh)
Ante rechazo por autorización expirada en ruta protegida:
1. Si la credencial activa en sesión ya es distinta a la enviada en la solicitud fallida, reutiliza de inmediato la nueva credencial sin emitir otra petición de refresco.
2. Si sigue siendo la misma, ejecuta una única operación compartida en vuelo (apoyándose en cerrojo nativo del entorno cuando exista y una referencia única en memoria) a la que se suscriben todas las peticiones concurrentes rechazadas, eliminando condiciones de carrera.
3. Cada solicitud original admite como máximo un único reintento; si la renovación falla por invalidez o expiración definitiva, revoca la sesión una sola vez, notifica a los observadores registrados (caché y socket) y propaga el error semántico de sesión expirada sin mostrar diálogos desde la capa de red.

## 3. Anti-Patrones Prohibidos
- ❌ **PROHIBIDO** definir direcciones base locales por defecto cuando falta la configuración de entorno.
- ❌ **PROHIBIDO** crear jerarquías ceremoniales de puertos abstractos sin polimorfismo real que multipliquen líneas de código sin valor funcional.
- ❌ **PROHIBIDO** permitir peticiones paralelas duplicadas de renovación de sesión o más de un reintento automático por solicitud.
- ❌ **PROHIBIDO** acoplar la expiración de sesión a alertas visuales o diálogos dentro del módulo de autenticación.

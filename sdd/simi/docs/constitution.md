# Constitución de Maki Simi

> **Versión:** 1.2.0 · **Ratificada:** 2026-10-18 · **Última enmienda:** 2026-10-22
> **Estado:** Aprobado (las enmiendas 1.1.1 y 1.1.2, hechas por delegación de David Bernardo el 2026-10-22 y aprobadas por él el 2026-10-24; la 1.2.0, por David Bernardo)

Este documento es la ley del proyecto. Toda especificación, plan y línea de código, la escriba una persona o un agente, debe cumplirlo. Si una petición lo contradice, se señala el conflicto y se detiene el trabajo hasta resolverlo.

## 1. Misión

Maki Simi («lengua de manos» en quechua) es una app Android que traduce texto en español a Lengua de Señas Peruana (LSP) con un avatar 3D y ofrece un catálogo de señas por categorías para consultarlas y aprenderlas. Está pensada para personas oyentes que necesitan comunicarse con personas sordas (familia, docentes, personal de atención) y para quien aprende LSP. Su valor: traducción inmediata y sin conexión, con el avatar señando palabra a palabra sobre el texto escrito, dictado o fotografiado, y un vocabulario organizado y buscable. El motor del avatar vive en el proyecto Unity Rimaq (repositorio Rimaq) y entra en la app como módulo generado (`unityLibrary`, API v2).

## 2. Alcance

**Dentro del alcance**

- Traducir texto escrito, dictado (reconocimiento de voz del sistema) o leído de una imagen (OCR) a LSP con el avatar: reproducir, pausar, reanudar, detener, repetir, cambiar la velocidad, repetir una palabra al tocarla y ver el análisis previo (qué palabras tienen seña, cuáles se deletrean y cuáles se ignoran).
- Catálogo de señas por categorías con búsqueda; reproducir una seña o una lista de señas con el avatar; mantener el catálogo sincronizado con la versión que trae el módulo Unity.
- Elegir avatar, encuadre, fondo, vida en reposo de la cara, brillo y modo de ahorro de batería, con persistencia entre sesiones.
- Historial y favoritos (frases y señas) guardados en el dispositivo.
- Práctica: ejercicios de reconocimiento de señas con puntuación local.
- Ajustes: tema claro, oscuro o del sistema; consentimiento de analítica; «Acerca de» con el aviso de que las señas están pendientes de validar con hablantes de LSP, la versión del catálogo y la de la app.
- Entornos dev, qa y prod; analítica de uso, informes de fallos y configuración remota con banderas de funcionalidad.
- Compilar y ejecutar la interfaz sin el módulo Unity (motor simulado) para desarrollo y pruebas.

**Fuera del alcance**

- Backend propio, cuentas de usuario y sincronización entre dispositivos (decisión del 2026-10-18; entrar aquí exige enmienda).
- Anuncios, compras dentro de la app o suscripciones (decisión del 2026-10-18).
- Traducción inversa: reconocer señas con la cámara y convertirlas en texto.
- Crear o editar señas, avatares o catálogos desde la app: eso es del proyecto Unity.
- Modificar el módulo `unityLibrary` desde este repositorio: es código generado y se reemplaza entero en cada exportación.
- Otras lenguas de señas y otros idiomas de interfaz en la primera versión: la interfaz va en español (`es`), con las cadenas en recursos para poder localizar después.
- Uso en apaisado: la app funciona solo en vertical en teléfonos; la Activity va bloqueada en esa orientación y no se diseñan ni se prueban disposiciones apaisadas (enmienda 1.1.0).

## 3. Stack autorizado

Las versiones de AGP, Kotlin, Gradle, Compose y niveles de SDK son las del proyecto de referencia `AppTestVersiones` (2026-10-18). Las demás son la última versión estable en el momento de crear el proyecto; el número exacto que manda es el de `gradle/libs.versions.toml`.

| Capa | Tecnología y versión | Notas |
|------|----------------------|-------|
| Lenguaje | Kotlin 2.2.10, bytecode JVM 17 | `explicitApi()` en los módulos de librería; Gradle se ejecuta con un JDK 17 o superior (el de Android Studio), sin descarga de toolchains |
| Build | Android Gradle Plugin 9.4.1 (Kotlin integrado, sin `kotlin-android`), Gradle 9.6.0, Kotlin DSL | Plugins de convención en `build-logic` (build compuesto); catálogo `gradle/libs.versions.toml`; verificación de dependencias (`gradle/verification-metadata.xml`) |
| SDK | compileSdk 37, targetSdk 37, minSdk 26 | minSdk 26 es el mínimo que exige Unity |
| Interfaz | Jetpack Compose (BOM 2026.02.01), Material 3, Navigation Compose 2.10 con rutas tipadas, Activity Compose 1.13, Lifecycle 2.11, Core SplashScreen 1.2 | Sin XML de vistas; sin color dinámico (Material You) |
| Inyección | Koin 4.2 (`koin-android`, `koin-androidx-compose`) | Módulos Koin por adaptador; el grafo se arma en `:app` |
| Asincronía | Corrutinas y Flow 1.11, kotlinx-collections-immutable | Dispatchers inyectados |
| Serialización | kotlinx.serialization 1.11 | Rutas tipadas, DTO del catálogo empaquetado, JSON del puente Unity |
| Persistencia | Room 2.8 (KSP 2.3.x, la serie que funciona con el Kotlin integrado de AGP 9) para catálogo, historial, favoritos y progreso; Preferences DataStore 1.2 para preferencias | Sin SharedPreferences |
| Avatar | Módulo `unityLibrary` exportado desde Unity 6000.6.2f1 (Rimaq, API v2) detrás del puerto `SignAvatarGateway`; adaptador simulado para el flavor `mock` | Único módulo que lo conoce: `:core:signavatar` |
| Entrada | `SpeechRecognizer` del sistema (es-PE); ML Kit Text Recognition 16 (OCR en el dispositivo) | Permisos pedidos en contexto |
| Servicios | Firebase BoM 34 (Analytics, Crashlytics, Remote Config), plugins `google-services` 4.5 y `firebase-crashlytics` | Detrás de puertos; un solo proyecto Firebase con una app por entorno (`com.makisimi.app`, `com.makisimi.app.dev`, `com.makisimi.app.qa`) |
| Pruebas | JUnit 4, kotlinx-coroutines-test, Turbine, Compose UI Test, koin-test (verificación del grafo), Gradle TestKit (plugins de convención), fakes propios en `:core:testing` | Sin librerías de mocks para los puertos propios |
| Lint y formato | Android Lint, detekt 1.23 con reglas de formato | En CI |
| Publicación | Android App Bundle, Play App Signing, R8 en release | Clave de subida fuera del repositorio |

No autorizado sin enmienda: clientes HTTP propios (Retrofit, OkHttp, Ktor), Hilt o Dagger, SharedPreferences, Navigation 3, librerías de anuncios o pagos, SDK de terceros de analítica distintos de Firebase.

## 4. Principios innegociables

### P1 — El dominio es Kotlin puro y los puertos viven en `:core:model`

- **Regla:** `:core:model`, `:core:common` y todo `:feature:<x>:domain` son módulos JVM sin el plugin de Android y sin importar `android.*` ni `androidx.*`. Todas las interfaces de repositorio y de servicio (puertos) se declaran en `:core:model`; los casos de uso solo hablan con puertos.
- **Motivo:** Las reglas de negocio se prueban en la JVM en segundos y sobreviven a un cambio de tecnología (Unity, Room, Firebase).
- **Verificación:** El plugin de convención `makisimi.jvm.library` no pone el SDK de Android en el classpath, así que un import de Android no compila; `python .claude/skills/android-architecture/scripts/audit_modules.py .` sin errores en CI.

### P2 — Una feature no conoce a otra ni a ningún adaptador

- **Regla:** `:feature:<x>:presentation` depende solo de su `domain`, `:core:model`, `:core:common`, `:core:designsystem` y `:core:ui`. La navegación entre features y el ensamblado de adaptadores los hace `:app`. No existe lista blanca de excepciones.
- **Motivo:** Cada feature se compila, prueba y revisa sola; cambiar un adaptador no toca pantallas.
- **Verificación:** `audit_modules.py` comprueba las aristas de dependencia de todos los `build.gradle.kts`; falla la CI ante una arista prohibida.

### P3 — Unity está detrás de un puerto y la app compila sin él

- **Regla:** Solo `:core:signavatar` importa `com.unity3d.*` y depende de `:core:unity`. Las pantallas reciben la superficie del avatar por `LocalAvatarSurface` (en `:core:ui`), que `:app` provee. El flavor `mock` sustituye el adaptador por uno simulado y debe compilar, arrancar y pasar las pruebas sin la carpeta `core/unity/unityLibrary`.
- **Motivo:** El módulo Unity pesa cientos de MB, se genera fuera del repositorio y no debe condicionar el trabajo diario ni la CI de la interfaz.
- **Verificación:** CI ejecuta `./gradlew :app:assembleMockDevDebug test` en una máquina sin el módulo Unity; `python tools/check_forbidden_imports.py` falla ante un `import com.unity3d` fuera de `core/signavatar/`.

### P4 — Toda pantalla sigue el contrato MVI

- **Regla:** Cada pantalla tiene un único `UiState` inmutable (estados excluyentes como tipos sellados, colecciones inmutables), un `UiIntent` sellado y un `UiEffect` solo para lo que ocurre una vez. El ViewModel expone `onIntent` como única entrada, depende de casos de uso (nunca de puertos, Koin ni `Context`) y los mensajes viajan como tipos, no como `String`. `Route` recolecta con ciclo de vida; `Screen` es sin estado y previsualizable.
- **Motivo:** Estado predecible, sin combinaciones imposibles, probable en JVM sin Android.
- **Verificación:** Cada intent con lógica tiene una prueba de ViewModel con fakes (`./gradlew test`); la revisión del cambio recorre la lista de comprobación de `.claude/skills/android-mvi-compose/SKILL.md`.

### P5 — Ningún valor visual escrito a mano fuera del sistema de diseño

- **Regla:** Colores, tipografías, espaciados y formas salen de `MakiTheme` (`:core:designsystem`), con valor en claro y en oscuro y contraste AA. Las pantallas usan los componentes `Maki*`; los textos visibles están en `strings.xml`; los íconos con significado llevan `contentDescription` y las zonas táctiles miden al menos 48 dp.
- **Motivo:** Un cambio de marca o de tema se hace en un módulo, y la app es accesible desde el primer día.
- **Verificación:** `python tools/check_design_tokens.py` (busca `Color(0x`, `.dp` y `.sp` literales fuera de `core/designsystem` y de las vistas previas) sin hallazgos en CI; Android Lint sin `HardcodedText`.

### P6 — Los fallos esperables son valores, no excepciones

- **Regla:** Las operaciones devuelven `AppResult<T, E>` con un tipo de fallo sellado por operación, o emiten eventos tipados; ninguna excepción cruza un adaptador y `CancellationException` se relanza siempre. Los errores inesperados se envían a Crashlytics como no fatales a través de `AppLogger`, nunca con `printStackTrace` ni `Log` directo.
- **Motivo:** El `when` exhaustivo obliga a tratar cada fallo en la pantalla y los informes de fallos muestran lo que de verdad es un error.
- **Verificación:** detekt con `TooGenericExceptionCaught`, `SwallowedException` y `PrintStackTrace` activas en CI (reglas que corren sin resolución de tipos); `python tools/check_forbidden_imports.py` falla ante un `import android.util.Log` fuera del adaptador de registro de `:core:analytics`.

### P7 — Una sola fuente de versiones y de configuración de compilación

- **Regla:** Toda versión vive en `gradle/libs.versions.toml` (sin versiones dinámicas); los módulos aplican plugins de convención de `build-logic` y solo declaran `namespace` y dependencias; no existe `buildSrc`; la verificación de dependencias de Gradle está activa.
- **Motivo:** Compilaciones reproducibles, actualizaciones en un solo sitio y defensa frente a artefactos alterados.
- **Verificación:** `python tools/check_versions.py` falla ante una versión escrita fuera de `gradle/libs.versions.toml` (incluido `settings.gradle.kts`); `audit_modules.py` falla ante un `buildSrc` o una dependencia prohibida; `gradle/verification-metadata.xml` está en el repositorio y la compilación falla si una suma no coincide.

### P8 — Privacidad por defecto y mínimo privilegio

- **Regla:** El texto que el usuario traduce, dicta o fotografía nunca sale del dispositivo ni se registra: la analítica recibe solo longitudes, identificadores de seña, categorías y ajustes. Excepción única: el audio del dictado lo reconoce el servicio de voz del sistema (§3), que según su configuración puede procesarlo en los servidores de su proveedor con sus propias condiciones; la app no graba, guarda ni envía audio, no se lo pide al servicio y solo recibe el texto. Permisos mínimos (`INTERNET`, `RECORD_AUDIO`, `CAMERA`) pedidos en contexto y nunca al arrancar; solo HTTPS; componentes no exportados salvo la actividad de entrada; release con R8 completo y no depurable. Reglas de conservación admitidas: la del receptor de Unity, los atributos de archivo y número de línea para leer las trazas de fallos, las que aporta el propio módulo Unity y la de los recursos del módulo Unity que el reproductor busca por su nombre, conservados con `tools:keep` en `:core:signavatar` (`signavatar_keep.xml`, solo esos recursos; enmienda 1.1.1); ninguna otra sin enmienda.
- **Motivo:** La app maneja lo que la gente quiere decir; la confianza se pierde una sola vez.
- **Verificación:** `python .claude/skills/android-security/scripts/audit_security.py .` sin errores en CI; `python tools/check_forbidden_imports.py` falla, en el código de producción de `app/`, `core/` y `feature/`, ante `android.media.AudioRecord` o `android.media.MediaRecorder` y ante `android.speech` fuera de `core/speech/`; revisión del manifiesto fusionado de release antes de cada publicación.

### P9 — La configuración viene del entorno y de la configuración remota, nunca del código

- **Regla:** Lo que cambia por entorno (identificadores de Firebase, intervalo de Remote Config, registro de depuración) se define por flavor en `BuildConfig` o en los recursos del flavor. Lo que puede cambiar sin publicar (banderas de funcionalidad, límites, versión mínima) se lee de Remote Config con un valor por defecto local, y la app arranca y funciona sin red con esos valores.
- **Motivo:** Dev, qa y prod se distinguen sin tocar código y una funcionalidad se puede apagar sin publicar.
- **Verificación:** `python tools/check_remote_config.py` comprueba que cada clave leída en el código tiene valor en `remote_config_defaults.xml`; la certificación de cada funcionalidad incluye arrancar en modo avión.

### P10 — Primero la especificación, después el código; historial con Conventional Commits

- **Regla:** Todo cambio de comportamiento, contrato, datos o regla de negocio parte de una especificación aprobada en `specs/NNN-nombre/`, y el cambio de `spec.md` viaja en el mismo commit que el código. Los commits siguen Conventional Commits en inglés con el módulo como scope. Se trabaja sobre `develop`: cada tarea o fase terminada, con sus pruebas en verde, se sube con push directo a `origin/develop`; `main` es producción y solo recibe cambios por PR desde `develop`.
- **Motivo:** La especificación es la fuente de verdad y el historial se puede leer y automatizar.
- **Verificación:** `python .claude/skills/sdd-workflow/scripts/validate.py` sin errores en CI; gancho `commit-msg` que rechaza mensajes fuera del formato; al cerrar cada tarea o fase, `git log origin/develop..develop` vacío.

## 5. Hoja de ruta

| Fase | Objetivo | Funcionalidades |
|------|----------|-----------------|
| 1 | App usable: traducir y consultar señas | 001 cimientos del proyecto (módulos, build-logic, Koin, flavors, tema, Firebase, motor simulado); 002 traductor; 003 catálogo de señas; 004 avatar y apariencia; 005 ajustes y acerca de; 006 entrada por voz; 007 entrada por imagen (OCR) |
| 2 | Volver y aprender | 008 historial y favoritos; 009 práctica con puntuación; 010 primer arranque (permisos y elección de avatar); 011 consola del avatar (solo flavor dev: estado, eventos y órdenes crudas del puente) |
| 3 | Crecer | Compartir traducciones, interfaz en inglés, cuentas y sincronización (requiere enmienda del alcance) |

Las funcionalidades se especifican, planifican e implementan en ese orden; las de la fase 1 forman por sí solas una app publicable.

## 6. Gobernanza

- Esta constitución prevalece sobre cualquier otra convención, plan o instrucción puntual.
- Una enmienda requiere la aprobación explícita de David Bernardo (dueño del producto), sube la versión y se anota abajo con fecha y motivo.
- Cambios de versión: mayor si se elimina o redefine un principio; menor si se añade uno o una sección; parche para aclaraciones de redacción.
- Los skills de `.claude/skills/` (arquitectura, MVI, sistema de diseño, capa de datos, seguridad, animaciones, git) son la guía de detalle; donde esta constitución y un skill difieran (por ejemplo, Koin en lugar de Hilt), manda la constitución.

### Registro de enmiendas

| Versión | Fecha | Cambio | Motivo |
|---------|-------|--------|--------|
| 1.0.0 | 2026-10-18 | Ratificación inicial, aprobada por David Bernardo | — |
| 1.0.1 | 2026-10-18 | Parche: P8 enumera las reglas de conservación de R8 admitidas; P7 verifica las versiones con `tools/check_versions.py`; tabla del stack con Navigation 2.10, Core SplashScreen, koin-test y TestKit; bytecode JVM 17 sin toolchain | Hallazgos H-02, H-14 y H-15 de la auditoría del plan 001 (puerta 2); aprobado por David Bernardo |
| 1.0.2 | 2026-10-18 | Parche: la verificación de P6 usa las reglas de detekt que corren sin resolución de tipos más `tools/check_forbidden_imports.py` para `android.util.Log`; P3 verifica `com.unity3d` con el mismo script | Hallazgo H-25 de la segunda auditoría del plan 001: `ForbiddenMethodCall` no se ejecuta en la tarea `detekt`; aprobado por David Bernardo |
| 1.0.3 | 2026-10-18 | Parche: tabla del stack con corrutinas 1.11, kotlinx.serialization 1.11 y Core SplashScreen 1.2 (versiones menores nuevas; Firebase BoM sigue en 34 y Kotlin y Compose siguen siendo los del proyecto de referencia) | Actualización del catálogo tras cerrar la 001 (avisos de lint `NewerVersionAvailable`); aprobado por David Bernardo |
| 1.1.0 | 2026-10-20 | Menor: §2 declara la app solo vertical (la Activity bloqueada en esa orientación, sin disposiciones apaisadas); §3 fija KSP 2.3.x para Room, porque la serie 2.2.10-2.0.x no registra las fuentes con el Kotlin integrado de AGP 9 | Decisiones de David Bernardo durante la 003 (A-17 y T01); aprobado por David Bernardo |
| 1.1.1 | 2026-10-22 | Parche: P8 admite, entre las reglas de conservación, la de los recursos del módulo Unity que el reproductor busca por su nombre (`Resources.getIdentifier`), conservados con `tools:keep` en `core/signavatar/src/main/res/raw/signavatar_keep.xml` | Sin ella, el análisis de recursos de la versión de tienda los quita y la app se cierra al crear el reproductor (`Resources$NotFoundException`, corregido en `407934f`); la regla ya estaba en el repositorio sin constar en P8, como pide su «ninguna otra sin enmienda». Hallazgo de la revisión del cierre de la 012; enmendada por delegación de David Bernardo el 2026-10-22, con su aprobación del 2026-10-24 |
| 1.1.2 | 2026-10-22 | Parche: P8 añade una excepción única, acotada al audio del dictado: lo reconoce el servicio de voz del sistema autorizado en §3, que puede procesarlo en los servidores de su proveedor; la app no graba, guarda ni envía audio, no se lo pide al servicio y solo recibe el texto. La regla del texto no cambia. Su verificación gana dos reglas de `tools/check_forbidden_imports.py` en el código de producción | La letra de P8 («nunca sale del dispositivo») prohibía lo que hace el `SpeechRecognizer` del sistema que la propia §3 autoriza, salvo con un paquete sin conexión. Hallazgo bloqueante H-04 de la auditoría de la spec 006, con la redacción acotada del hallazgo H-41 de su puerta 2; enmendada por delegación de David Bernardo el 2026-10-22, con su aprobación del 2026-10-24 |
| 1.2.0 | 2026-10-22 | Menor: P10 deja de exigir PR para `develop`. Se trabaja sobre `develop` y cada tarea o fase terminada, con sus pruebas en verde, se sube con push directo a `origin/develop`; `main` sigue recibiendo cambios solo por PR desde `develop`. Su verificación pide `origin/develop` al día al cerrar cada tarea o fase | El proyecto lo lleva una sola persona y se integraba ya por push directo (las certificaciones de la 003 y la 012 lo señalaron como incumplimiento de P10). Pedido y aprobado por David Bernardo el 2026-10-22, junto con la retirada de la etapa de certificación del flujo SDD |

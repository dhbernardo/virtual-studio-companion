# Especificación: 002-cloud-telemetry-remote-config

## 1. Resumen Ejecutivo y Contexto
La funcionalidad **002-cloud-telemetry-remote-config** establece el subsistema de observabilidad, monitoreo de salud, diagnóstico de fallos y configuración dinámica remota de **GeoNote Cam**. Se implementa en el módulo de infraestructura periférica `:core:telemetry`, proveyendo las implementaciones concretas de los puertos abstractos definidos en `:core:model` (`AnalyticsTracker`, `CrashReporter`, y `RemoteConfigRepository`).

Para garantizar **Paridad de Ecosistemas Móviles (Principio 10)**, GeoNote Cam ofrece soporte dual para los dos principales ecosistemas del mercado móvil:
1. **Google Mobile Services (GMS):** A través de **Firebase BoM** (`firebase-analytics`, `firebase-crashlytics` y `firebase-config`).
2. **Huawei Mobile Services (HMS):** A través de **Huawei AppGallery Connect y HMS Core** (`hianalytics`, `agconnect-crash` y `agconnect-remoteconfig`).

Ambos ecosistemas proporcionan idénticas capacidades funcionales bajo los mismos contratos de dominio:
1. Telemetría de eventos de usuario clave (captura fotográfica, cambios en ajustes de marca de agua, errores de sensores o almacenamiento).
2. Reporte en tiempo real de excepciones no fatales y cierres inesperados (*crashes*) con enriquecimiento contextual (claves de estado, logs y metadatos del dispositivo).
3. Modificación en caliente de parámetros y feature flags de negocio (defaults de altitud, longitud máxima de notas, versión mínima soportada) sin necesidad de recompilar ni republicar binarios.
4. Segregación rigurosa de datos entre entornos (`dev`, `qa`, `prod`) y servicios (`gms`, `hms`) mediante la resolución contextual de `google-services.json` y `agconnect-services.json` por sabor de compilación.

### Usuarios y Actores
- **Equipo de Producto / Operaciones:** Monitorea tasas de adopción, eventos de captura y ajusta parámetros de la marca de agua remotamente desde Firebase Console o AppGallery Connect Console.
- **Equipo de Ingeniería y QA:** Recibe reportes detallados de stack traces de crashes y logs no fatales en Crashlytics / AGC Crash segmentados por flavor (`dev`, `qa`, `prod`) y servicio (`gms`, `hms`).
- **Casos de Uso y ViewModels (Consumidores de Dominio):** Emiten eventos y consultan feature flags consumiendo exclusivamente los contratos de `:core:model` sin acoplamiento a SDKs de terceros.

### Historias de Usuario
- **HU-01:** Como **ingeniero de software**, quiero que los crashes y excepciones no fatales se capturen automáticamente en Firebase Crashlytics (para GMS) o AGC Crash (para HMS), para resolver incidencias en producción de forma proactiva en cualquier dispositivo.
- **HU-02:** Como **analista de producto**, quiero registrar eventos de dominio en Firebase Analytics o Huawei HiAnalytics con el mismo esquema de nombres y parámetros, para unificar el análisis de uso.
- **HU-03:** Como **administrador del sistema**, quiero modificar dinámicamente la configuración remota vía Remote Config (Firebase o AGC) sin emitir una nueva versión a las tiendas.
- **HU-04:** Como **desarrollador**, quiero que el entorno de desarrollo (`dev`) no contamine las métricas de producción en ninguna de las consolas de nube.

---

## 2. Requisitos Funcionales (EARS + Criterios de Aceptación)

### RF-001: Módulo Adaptador de Telemetría Multi-Ecosistema (`:core:telemetry`)
- **Tipo EARS:** Ubiquitous
- **Definición:** El sistema DEBE implementar en el módulo `:core:telemetry` los adaptadores de infraestructura para GMS (Firebase) y HMS (Huawei AGC/HiAnalytics), dependiendo de `:core:model` y exponiendo exclusivamente implementaciones de los puertos `AnalyticsTracker`, `CrashReporter` y `RemoteConfigRepository`.
- **Criterios de Aceptación (Gherkin):**
  - **DADO QUE** se compila el módulo `:core:telemetry` en cualquier variante (GMS o HMS)
  - **CUANDO** se inspecciona su API pública
  - **ENTONCES** debe implementar los puertos de `:core:model`
  - **Y** ningún módulo de dominio ni de UI debe importar paquetes de Firebase ni de Huawei directamente.

### RF-002: Seguimiento de Eventos de Analítica en GMS (`FirebaseAnalyticsTracker`)
- **Tipo EARS:** Event-driven
- **Definición:** CUANDO se compile la variante GMS y cualquier componente invoque `AnalyticsTracker.trackEvent(name, params)`, el sistema DEBE mapear y despachar el evento hacia `FirebaseAnalytics.logEvent` convirtiendo los parámetros del mapa a un `Bundle` de Android.
- **Criterios de Aceptación (Gherkin):**
  - **DADO QUE** un caso de uso o ViewModel envía un evento "photo_captured" con parámetros `{"watermark_position": "BOTTOM_RIGHT", "has_note": true}` en una compilación GMS
  - **CUANDO** `FirebaseAnalyticsTracker` procesa la llamada
  - **ENTONCES** debe delegar a `FirebaseAnalytics.logEvent` con el nombre y bundle correspondientes
  - **Y** no debe bloquear el hilo principal.

### RF-003: Captura y Reporte de Excepciones y Crashes en GMS (`FirebaseCrashReporter`)
- **Tipo EARS:** Event-driven
- **Definición:** CUANDO se compile la variante GMS y ocurra una excepción controlada no fatal o se invoque `CrashReporter.recordException(throwable, message)`, el sistema DEBE registrar la excepción en `FirebaseCrashlytics.recordException`, adjuntando las claves personalizadas (`customKeys`) y mensajes de log acumulados. Asimismo, el plugin Gradle de Crashlytics DEBE inyectar el Build ID requerido en tiempo de compilación.
- **Criterios de Aceptación (Gherkin):**
  - **DADO QUE** se captura un error recuperable en la variante GMS
  - **CUANDO** se invoca `CrashReporter.recordException`
  - **ENTONCES** la excepción debe reportarse a Firebase Crashlytics con el stack trace completo
  - **Y** si se fijaron claves personalizadas (`setCustomKey`), deben incluirse en la sesión del reporte.

### RF-004: Lectura y Activación de Configuración Remota en GMS (`FirebaseRemoteConfigRepository`)
- **Tipo EARS:** Event-driven
- **Definición:** CUANDO se compile la variante GMS y se invoque `RemoteConfigRepository.fetchAndActivate()`, el sistema DEBE sincronizar la configuración con Firebase Remote Config asíncronamente y actualizar el modelo inmutable `RemoteAppConfig`.
- **Criterios de Aceptación (Gherkin):**
  - **DADO QUE** el dispositivo tiene conectividad a internet en variante GMS
  - **CUANDO** se ejecuta `fetchAndActivate()`
  - **ENTONCES** debe retornar `AppResult.Success(true)` si se activaron nuevos parámetros
  - **Y** emitir el nuevo `RemoteAppConfig` a través de `observeRemoteConfig()`.

### RF-005: Parámetros Dinámicos y Feature Flags de GeoNote Cam
- **Tipo EARS:** Ubiquitous
- **Definición:** El sistema DEBE mapear tipadamente en `RemoteAppConfig` las siguientes claves remotas con sus valores de respaldo por defecto en ambos ecosistemas:
  - `is_altitude_enabled_default` (Boolean, default: `true`)
  - `max_custom_note_length` (Long/Int, default: `100`)
  - `default_custom_note` (String, default: `""`)
  - `min_supported_version_code` (Long/Int, default: `1`)
  - `is_high_accuracy_location_enabled` (Boolean, default: `true`).
- **Criterios de Aceptación (Gherkin):**
  - **DADO QUE** se consulta la configuración sin conexión a internet previa en GMS o HMS
  - **CUANDO** se invoca `RemoteConfigRepository.getRemoteConfig()`
  - **ENTONCES** debe retornar una instancia válida de `RemoteAppConfig` poblada con los valores por defecto locales.

### RF-006: Segregación Multi-Ambiente y Multi-Servicio de Secretos
- **Tipo EARS:** State-driven
- **Definición:** MIENTRAS se compile una variante específica (`{env}{Service}{BuildType}`), el sistema DEBE resolver el archivo de configuración respectivo (`google-services.json` para GMS o `agconnect-services.json` para HMS) desde `app/src/<flavor>/` o permitir compilación con stubs locales sin romper la compilación cuando los archivos reales no estén presentes.
- **Criterios de Aceptación (Gherkin):**
  - **DADO QUE** se compila una variante GMS (`devGmsDebug`, `prodGmsRelease`)
  - **CUANDO** el plugin de Google Services procesa la build
  - **ENTONCES** debe asociar las credenciales GMS correctas
  - **DADO QUE** se compila una variante HMS (`devHmsDebug`, `prodHmsRelease`)
  - **CUANDO** el plugin de AppGallery Connect procesa la build
  - **ENTONCES** debe asociar las credenciales HMS correspondientes
  - **Y** ninguno de los dos archivos de secretos debe versionarse en Git.

### RF-007: Resiliencia Offline y Cero Bloqueo de UI
- **Tipo EARS:** Unwanted event
- **Definición:** SI el dispositivo no cuenta con conexión a internet o el servidor remoto (Firebase o AGC) responde con error de timeout o límite de cuota, ENTONCES el sistema DEBE retornar los valores locales predeterminados inmediatamente sin lanzar excepciones hacia la interfaz de usuario.
- **Criterios de Aceptación (Gherkin):**
  - **DADO QUE** el dispositivo está en modo avión
  - **CUANDO** la app arranca y consulta `RemoteConfigRepository.fetchAndActivate()`
  - **ENTONCES** la llamada debe degradar graciosamente retornando un `AppResult` controlado sin estrellar la aplicación
  - **Y** la interfaz debe cargar los defaults locales en menos de 50 ms.

### RF-008: Cableado Declarativo en Koin DSL (`telemetryModule`)
- **Tipo EARS:** Ubiquitous
- **Definición:** El sistema DEBE exponer un módulo Koin `telemetryModule` en `:core:telemetry` que resuelva transparentemente los puertos `AnalyticsTracker`, `CrashReporter` y `RemoteConfigRepository` según el ecosistema compilado (GMS o HMS).
- **Criterios de Aceptación (Gherkin):**
  - **DADO QUE** la aplicación se inicializa en `GeoNoteCamApplication`
  - **CUANDO** se cargan los módulos de Koin
  - **ENTONCES** cualquier caso de uso que solicite `AnalyticsTracker`, `CrashReporter` o `RemoteConfigRepository` debe recibir la implementación singleton correspondiente sin reflexión.

### RF-009: Extensión Universal de Registro de Pantallas (`trackScreenView`)
- **Tipo EARS:** Event-driven
- **Definición:** CUANDO cualquier componente de presentación requiera registrar una vista de pantalla invocando `AnalyticsTracker.trackScreenView(screenName)`, el sistema DEBE delegar a `AnalyticsTracker.trackEvent("screen_view", mapOf("screen_name" to screenName))` mediante la función de extensión agnóstica en `:core:model`.
- **Criterios de Aceptación (Gherkin):**
  - **DADO QUE** un ViewModel o Composable invoca `analyticsTracker.trackScreenView("camera")`
  - **CUANDO** se ejecuta la función de extensión
  - **ENTONCES** `AnalyticsTracker` debe recibir el evento con nombre `"screen_view"` y parámetro `"screen_name"` asociado al nombre de la pantalla en ambos ecosistemas.

### RF-010: Seguimiento de Eventos de Analítica en HMS (`HmsAnalyticsTracker`)
- **Tipo EARS:** Event-driven
- **Definición:** CUANDO se compile la variante HMS y cualquier componente invoque `AnalyticsTracker.trackEvent(name, params)`, el sistema DEBE mapear y despachar el evento hacia `HiAnalyticsInstance.onEvent` convirtiendo los parámetros del mapa a un `Bundle` de Android.
- **Criterios de Aceptación (Gherkin):**
  - **DADO QUE** se ejecuta en un dispositivo Huawei HMS
  - **CUANDO** `HmsAnalyticsTracker` recibe `trackEvent("photo_captured", params)`
  - **ENTONCES** debe transformar los parámetros a un `Bundle` y enviarlo a `HiAnalyticsInstance.onEvent`
  - **Y** no debe bloquear el hilo principal.

### RF-011: Captura y Reporte de Excepciones y Crashes en HMS (`HmsCrashReporter`)
- **Tipo EARS:** Event-driven
- **Definición:** CUANDO se compile la variante HMS y se invoque `CrashReporter.recordException(throwable, message)`, el sistema DEBE registrar la excepción en `AGConnectCrash.recordException`, adjuntando las claves personalizadas (`setCustomKey`) y mensajes de log (`log`).
- **Criterios de Aceptación (Gherkin):**
  - **DADO QUE** ocurre un fallo controlado en la variante HMS
  - **CUANDO** se invoca `CrashReporter.recordException`
  - **ENTONCES** la excepción debe reportarse a `AGConnectCrash.recordException`
  - **Y** los logs previos y claves personalizadas deben adjuntarse a la sesión.

### RF-012: Lectura y Activación de Configuración Remota en HMS (`HmsRemoteConfigRepository`)
- **Tipo EARS:** Event-driven
- **Definición:** CUANDO se compile la variante HMS y se invoque `RemoteConfigRepository.fetchAndActivate()`, el sistema DEBE sincronizar la configuración con `AGConnectConfig` asíncronamente y actualizar el modelo `RemoteAppConfig`.
- **Criterios de Aceptación (Gherkin):**
  - **DADO QUE** el dispositivo tiene conectividad a internet en variante HMS
  - **CUANDO** se ejecuta `fetchAndActivate()`
  - **ENTONCES** debe invocar `AGConnectConfig.fetch(0)` y `AGConnectConfig.apply(snapshot)`
  - **Y** emitir el nuevo `RemoteAppConfig` actualizado en `observeRemoteConfig()`.

### RF-013: Centralización de Claves, Defaults y Utilidades en 'src/main' y Segregación de Clientes por Archivo
- **Tipo EARS:** Ubiquitous
- **Definición:** El módulo `:core:telemetry` DEBE centralizar en `src/main` las claves y valores por defecto de configuración remota (`RemoteConfigDefaults.kt`) y la extensión de conversión de mapas a `Bundle` (`TelemetryExtensions.kt`), garantizando el principio DRY entre los sabores `gms` y `hms`. Asimismo, todas las interfaces y envoltorios de clientes nativos de Huawei (`HiAnalyticsClient`, `AgcCrashClient`, `AgcRemoteConfigClient` y sus implementaciones por defecto) DEBEN residir en sus propios archivos fuente dedicados dentro del paquete `client/`, asegurando una sola clase/interfaz pública por archivo y alta cohesión.
- **Criterios de Aceptación (Gherkin):**
  - **DADO QUE** se compila `:core:telemetry` en variante GMS o HMS
  - **CUANDO** se acceden a las claves de Remote Config o se mapean parámetros a `Bundle`
  - **ENTONCES** deben reutilizar las definiciones comunes de `src/main` sin código duplicado
  - **Y DADO QUE** se inspecciona la estructura de archivos en `src/hms`
  - **CUANDO** se revisan las clases `HmsAnalyticsTracker`, `HmsCrashReporter` y `HmsRemoteConfigRepository`
  - **ENTONCES** ninguna de ellas debe declarar interfaces ni implementaciones cliente adicionales en el mismo archivo
  - **Y** cada tipo auxiliar debe residir en su respectivo archivo `.kt` dentro del subpaquete `client/`.

### RF-014: Simetría Estructural y Segregación de Wrappers de Clientes en GMS ('client/')
- **Tipo EARS:** Ubiquitous
- **Definición:** El sourceSet `src/gms` de `:core:telemetry` DEBE abstraer los SDKs externos de Firebase mediante contratos desacoplados (`FirebaseAnalyticsClient`, `FirebaseCrashClient`, `FirebaseRemoteConfigClient`) y sus implementaciones por defecto (`Default*`) alojados en archivos dedicados dentro del subpaquete `client/`, asegurando paridad estructural idéntica a `src/hms` y testeabilidad pura en JVM.
- **Criterios de Aceptación (Gherkin):**
  - **DADO QUE** se examina `src/gms` en `:core:telemetry`
  - **CUANDO** se inspeccionan `FirebaseAnalyticsTracker`, `FirebaseCrashReporter` y la fuente de datos de Remote Config
  - **ENTONCES** ninguno debe acoplarse directamente a clases finales de Firebase sin un wrapper intermedio
  - **Y** cada tipo auxiliar (`FirebaseAnalyticsClient`, `DefaultFirebaseAnalyticsClient`, `FirebaseCrashClient`, `DefaultFirebaseCrashClient`, `FirebaseRemoteConfigClient`, `DefaultFirebaseRemoteConfigClient`) debe residir en su respectivo archivo `.kt` dentro de `client/`.

### RF-015: Centralización de 'RemoteConfigRepositoryImpl' en 'src/main' y Abstracción 'RemoteConfigDataSource'
- **Tipo EARS:** Ubiquitous
- **Definición:** El módulo `:core:telemetry` DEBE centralizar la gestión de estado (`MutableStateFlow`), mapeo inmutable a `RemoteAppConfig`, coerción de límites (`coerceAtLeast(10)`) y observación reactiva en una única clase `RemoteConfigRepositoryImpl` en `src/main`, delegando la consulta a un puerto abstracto `RemoteConfigDataSource` implementado por `FirebaseRemoteConfigDataSource` (GMS) y `HmsRemoteConfigDataSource` (HMS).
- **Criterios de Aceptación (Gherkin):**
  - **DADO QUE** se consulta o sincroniza Remote Config en compilaciones GMS o HMS
  - **CUANDO** se invoca `fetchAndActivate()`, `getRemoteConfig()` u `observeRemoteConfig()`
  - **ENTONCES** la lógica de repositorio debe ejecutarse desde el código común en `src/main`
  - **Y** no debe existir duplicación de `StateFlow` ni de parsers de claves entre sabores
  - **Y** las fuentes de datos concretas solo deben proveer lectura de primitivos y sincronización.

### RF-016: Tipado Estricto de Excepciones de Dominio ('TelemetryException') y Cero Strings Quemados
- **Tipo EARS:** Ubiquitous
- **Definición:** Cuando ocurra un fallo de sincronización en Remote Config o dentro del subsistema de telemetría, el sistema DEBE envolver el error en `TelemetryException(TelemetryError.RemoteFetchFailed(message))` en `:core:model`, prohibiendo cadenas literales de error hardcodeadas en los adaptadores.
- **Criterios de Aceptación (Gherkin):**
  - **DADO QUE** la sincronización remota falla por red o timeout
  - **CUANDO** el repositorio devuelve `AppResult.Error`
  - **ENTONCES** la excepción contenida debe ser de tipo `TelemetryException`
  - **Y** ningún mensaje en español debe estar quemado en el código fuente de producción.

---

## 3. Requisitos No Funcionales (RNF)

- **RNF-001 (Aislamiento Arquitectónico Estricto):** Ningún paquete `com.google.firebase.*` ni `com.huawei.*` debe importarse en los módulos `:core:model`, `:core:common`, `:core:designsystem` ni en los módulos de dominio (`feature:*:domain`).
- **RNF-002 (Rendimiento de Inicialización):** La inicialización de la telemetría (Firebase o AGC) no debe demorar el renderizado del primer frame de la aplicación (Cold Start < 800 ms).
- **RNF-003 (Privacidad de Datos):** No se deben registrar números de serie, direcciones IP directas ni datos personales identificables (PII) en los parámetros de eventos de analítica.
- **RNF-004 (Determinismo en Pruebas):** Toda la lógica de negocio debe ser 100% testeable en JVM utilizando `FakeAnalyticsTracker`, `FakeCrashReporter` y `FakeRemoteConfigRepository` provistos por `:core:testing`.
- **RNF-005 (Optimización de Binarios y Cero Cruce de SDKs):** Los binarios de GMS no deben contener bibliotecas de Huawei, y los binarios de HMS no deben contener bibliotecas de Firebase.
- **RNF-006 (Alta Cohesión y Principio de Responsabilidad Única de Archivo):** Cada archivo fuente de Kotlin debe contener una única clase, interfaz o entidad principal para maximizar la legibilidad, mantenibilidad y facilitar la sustitución limpia de dependencias.

---

## 4. Casos Límite (Edge Cases)

- **EC-001 (Arranque sin credenciales en local):** Si un desarrollador clona el proyecto sin `google-services.json` ni `agconnect-services.json`, Gradle debe compilar permitiendo la ejecución local con mocks.
- **EC-002 (Llamadas concurrentes a `fetchAndActivate`):** Si múltiples componentes solicitan refrescar la configuración concurrentemente, el repositorio debe serializar la llamada para evitar solicitudes redundantes.
- **EC-003 (Claves remotas con tipos incompatibles):** Si desde la consola remota se introduce un tipo de dato erróneo, el parser debe capturar el error y aplicar el fallback predeterminado sin crash.

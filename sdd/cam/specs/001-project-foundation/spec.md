# Especificación: 001-project-foundation

## 1. Resumen Ejecutivo y Contexto
Esta especificación define la **fundación arquitectónica y estructural** del proyecto GeoNote Cam. Establece la infraestructura multimódulo completa basada en Gradle Version Catalogs (`libs.versions.toml`) y Convention Plugins en `build-logic`, los tres sabores de compilación (`dev`, `qa`, `prod`), el pipeline automatizado de CI/CD en GitHub Actions, y los módulos fundacionales de dominio puro (`:core:model`), utilidades asíncronas (`:core:common`) y herramientas de prueba deterministas (`:core:testing`).

Esta base garantiza el cumplimiento desde el día cero de la Constitución del Proyecto ([docs/constitution.md](../../docs/constitution.md)) y las Reglas del Agente ([AGENTS.md](../../AGENTS.md)), asegurando el aislamiento estricto del dominio, compilaciones reproducibles y soporte para desarrollo guiado por pruebas (TDD).

### Usuarios y Actores
- **Desarrollador / Agente:** Construye funcionalidades sobre módulos estandarizados sin duplicar configuración de compilación ni dependencias.
- **Pipeline CI/CD:** Valida automáticamente en cada Pull Request el formato de código, análisis estático, suite completa de pruebas y empaquetado de artefactos.
- **Usuario Final:** Recibe binarios optimizados con identidades independientes según el entorno (`dev`, `qa`, `prod`).

### Historias de Usuario
- **HU-01:** Como **desarrollador**, quiero contar con un catálogo centralizado de dependencias y plugins de convención Gradle, para agregar y configurar nuevos módulos de forma consistente y en segundos.
- **HU-02:** Como **ingeniero de QA**, quiero compilar variantes específicas (`dev`, `qa`) con identificadores de aplicación independientes (`.dev`, `.qa`), para instalar simultáneamente diferentes versiones en el mismo dispositivo de pruebas.
- **HU-03:** Como **desarrollador**, quiero disponer de modelos inmutables de dominio en un módulo puro sin dependencias de Android framework, para testear la lógica de negocio al 100% en la JVM de manera ultrarrápida.

---

## 2. Requisitos Funcionales (EARS + Criterios de Aceptación)

### RF-001: Catálogo Centralizado de Versiones (Version Catalog)
- **Tipo EARS:** Ubiquitous
- **Definición:** El sistema DEBE centralizar todas las versiones de herramientas, dependencias y plugins en `gradle/libs.versions.toml`, asegurando compatibilidad armónica entre Kotlin 2.x, Android Gradle Plugin, Jetpack Compose, Koin, CameraX, Google Play Services Location, Protocol Buffers y Firebase BoM (Analytics, Crashlytics, Remote Config).
- **Criterios de Aceptación (Gherkin):**
  - **DADO QUE** se requiere una biblioteca o plugin en cualquier módulo del proyecto
  - **CUANDO** Gradle sincroniza o compila el proyecto
  - **ENTONCES** todas las dependencias deben resolverse exclusivamente desde `libs.versions.toml` sin strings literales de versiones dispersos en archivos `build.gradle.kts`.

### RF-002: Convention Plugins Reutilizables en `build-logic`
- **Tipo EARS:** Ubiquitous
- **Definición:** El sistema DEBE proveer plugins de convención Gradle en `build-logic/convention` para estandarizar la configuración de compilación (`android-application`, `android-application-compose`, `android-library`, `android-library-compose`, `android-feature`, `android-koin`, `jvm-library`), fijando `minSdk = 26`, `compileSdk = 35`, `targetSdk = 35` y Java/JVM Target 17/21.
- **Criterios de Aceptación (Gherkin):**
  - **DADO QUE** un nuevo módulo aplica un plugin de convención (ej: `geonotecam.android.library`)
  - **CUANDO** Gradle evalúa el proyecto
  - **ENTONCES** el módulo debe heredar automáticamente las versiones de SDK, opciones de compilación Kotlin y reglas de optimización sin código repetido.

### RF-003: Configuración de Variantes de Compilación (Flavors dev, qa, prod)
- **Tipo EARS:** Ubiquitous
- **Definición:** El sistema DEBE configurar en el módulo de aplicación (`app`) tres sabores de compilación de la dimensión `environment`: `dev` (con `applicationIdSuffix = ".dev"` y `versionNameSuffix = "-dev"`), `qa` (con `applicationIdSuffix = ".qa"` y `versionNameSuffix = "-qa"`), y `prod` (sin sufijos de ID ni versión).
- **Criterios de Aceptación (Gherkin):**
  - **DADO QUE** se ejecuta el ensamblado de la variante `devDebug`
  - **CUANDO** Gradle genera el paquete de la aplicación
  - **ENTONCES** el `applicationId` resultante debe ser `com.oqaris.geonotecam.dev` y el `versionName` debe incluir el sufijo `-dev`.
  - **Y** la variante `prodRelease` debe conservar el `applicationId` `com.oqaris.geonotecam` sin sufijo.

### RF-004: Pipeline Automatizado de Integración Continua (CI/CD)
- **Tipo EARS:** Event-driven
- **Definición:** CUANDO se realice un push o un Pull Request hacia la rama `main`, el sistema DEBE disparar un flujo en GitHub Actions (`.github/workflows/ci.yml`) que ejecute validación de sintaxis/formato (`ktlintCheck`), suite completa de pruebas unitarias (`./gradlew testDebugUnitTest`) y compilación de desarrollo (`./gradlew assembleDevDebug`).
- **Criterios de Aceptación (Gherkin):**
  - **DADO QUE** un desarrollador abre un Pull Request o envía commits a `main`
  - **CUANDO** GitHub Actions procesa el evento
  - **ENTONCES** el flujo debe completar las tareas de linteo, testing unitario y compilación de desarrollo reportando estado verde.

### RF-005: Modelos Inmutables, Value Objects y Puertos de Dominio Puro (`:core:model`)
- **Tipo EARS:** Ubiquitous
- **Definición:** El sistema DEBE proveer en el módulo `:core:model` las entidades, Value Objects (`LocationCoordinates` con altitud y validación, `LocationAddress`), agregados (`WatermarkConfig` con soporte para `isAltitudeEnabled`, `WatermarkMetadata`), configuración remota (`RemoteAppConfig`), entidades de imagen (`CapturedPhoto`, `WatermarkedPhoto`, `SavedPhoto`, `PhotoDetailInfo`), errores tipados (`CameraError`, `LocationError`, `WatermarkError`, `StorageError`, `TelemetryError`) y los contratos abstractos de Puertos (`CameraRepository`, `OrientationSensorPort`, `LocationRepository`, `WatermarkEngine`, `SettingsRepository`, `PhotoStorageRepository`, `AnalyticsTracker`, `CrashReporter`, `RemoteConfigRepository`), garantizando cero dependencias con el framework de Android (`android.*`) ni Firebase.
- **Criterios de Aceptación (Gherkin):**
  - **DADO QUE** se compila y analiza el módulo `:core:model`
  - **CUANDO** se inspecciona su `build.gradle.kts` y clases Kotlin
  - **ENTONCES** debe compilar como módulo de JVM pura sin importar paquetes de Android, UI ni SDKs externos
  - **Y** debe exportar todos los contratos de puertos y modelos necesarios para los casos de uso y adaptadores de infraestructura.

### RF-006: Abstracción de Concurrencia y Resultados Comunes (`:core:common`)
- **Tipo EARS:** Ubiquitous
- **Definición:** El sistema DEBE proveer en `:core:common` una abstracción inyectable de Dispatchers (`CoroutineDispatchers`) con implementaciones de producción (`Default`, `IO`, `Main`) y utilidades de encapsulación de resultados seguros (`AppResult<T>`), permitiendo el desacoplamiento de hilos y la ejecución no bloqueante.
- **Criterios de Aceptación (Gherkin):**
  - **DADO QUE** un caso de uso o repositorio requiere ejecutar trabajo en segundo plano
  - **CUANDO** se le inyecta la interfaz `CoroutineDispatchers`
  - **ENTONCES** debe delegar el trabajo al dispatcher inyectado sin invocar constructores estáticos globales.

### RF-007: Infraestructura de Pruebas Unitarias, Coroutines y Fakes en Memoria (`:core:testing`)
- **Tipo EARS:** Ubiquitous
- **Definición:** El sistema DEBE proveer en `:core:testing` reglas de test JUnit (`MainDispatcherRule`), dispatchers de prueba (`TestCoroutineDispatchers`) y Test Doubles / Fakes en memoria de todos los puertos de dominio (`FakeCameraRepository`, `FakeOrientationSensorPort`, `FakeLocationRepository`, `FakeWatermarkEngine`, `FakeSettingsRepository`, `FakePhotoStorageRepository`, `FakeAnalyticsTracker`, `FakeCrashReporter`, `FakeRemoteConfigRepository`) para validar casos de uso y flujos asíncronos sin requerir emuladores ni hardware físico ni conexión a Firebase.
- **Criterios de Aceptación (Gherkin):**
  - **DADO QUE** se ejecuta una prueba unitaria con corrutinas en un módulo dependiente de `:core:testing`
  - **CUANDO** se aplican `MainDispatcherRule` y los repositorios fake en memoria
  - **ENTONCES** `Dispatchers.Main` debe ser reemplazado de manera determinista por el `TestDispatcher`
  - **Y** los casos de uso deben ejecutarse y validarse de forma aislada y predecible.

### RF-008: Manejo de Errores y Excepciones de Compilación
- **Tipo EARS:** Unwanted event
- **Definición:** SI ocurre una discrepancia de versión, configuración inválida de Gradle o infracción de estilo en el código, ENTONCES el sistema DEBE detener la compilación con un mensaje descriptivo y código de salida distinto de cero, impidiendo la generación de binarios inconsistentes.
- **Criterios de Aceptación (Gherkin):**
  - **DADO QUE** se detecta una violación de formato o error de compilación
  - **CUANDO** se ejecuta `./gradlew testDebugUnitTest` o `./gradlew ktlintCheck`
  - **ENTONCES** el comando debe fallar explícitamente indicando el archivo y la línea del error.

### RF-009: Design System y Soporte de Tema Claro, Oscuro y Dinámico (`:core:designsystem`)
- **Tipo EARS:** State-driven
- **Definición:** MIENTRAS la interfaz de usuario esté en uso, el sistema DEBE proveer en el módulo `:core:designsystem` los tokens visuales de Material Design 3 (paleta para Modo Claro, paleta para Modo Oscuro, tipografía, formas y espaciados), el composable transversal `GeoNoteCamTheme` con soporte para conmutación reactiva claro/oscuro y Dynamic Color (Android 12+), y una suite de componentes reutilizables de UI (`GeoNoteCamTopAppBar`, `GeoNoteCamAlertDialog`, `GeoNoteCamCircleIconButton`, `GeoNoteCamShutterButton`, `GeoNoteCamSectionCard`, `GeoNoteCamLoadingIndicator`) para garantizar consistencia visual en todas las pantallas.
- **Criterios de Aceptación (Gherkin):**
  - **DADO QUE** el sistema se encuentra en modo oscuro
  - **CUANDO** se renderiza la aplicación dentro de `GeoNoteCamTheme`
  - **ENTONCES** `MaterialTheme.colorScheme` debe inicializarse con la paleta oscura (`DarkColorScheme`), garantizando accesibilidad y alto contraste sobre superficies `#121212` y `#1E1E1E`.
  - **DADO QUE** el sistema se encuentra en modo claro
  - **CUANDO** se renderiza la aplicación dentro de `GeoNoteCamTheme`
  - **ENTONCES** `MaterialTheme.colorScheme` debe inicializarse con la paleta clara (`LightColorScheme`) con fondos limpios y acentos de color ámbar fotográfico.
  - **DADO QUE** cualquier pantalla requiere mostrar una confirmación o alerta
  - **CUANDO** se instancia el componente `GeoNoteCamAlertDialog`
  - **ENTONCES** debe mostrar una estructura consistente con soporte para acciones neutrales o destructivas (botón de confirmación con color de error).
  - **DADO QUE** se visualiza la pantalla de captura
  - **CUANDO** el usuario acciona el disparador
  - **ENTONCES** `GeoNoteCamShutterButton` debe animar el estado de captura mostrando un indicador circular de progreso concéntrico.

### RF-010: Diseño Adaptativo con WindowSizeClass y Gestión de Jerarquía de Tokens
- **Tipo EARS:** State-driven
- **Definición:** MIENTRAS la aplicación se ejecute en dispositivos con distintos tamaños y factores de forma de pantalla, el sistema DEBE calcular la clase de tamaño de ventana (`WindowWidthSizeClass`: `Compact`, `Medium`, `Expanded`) y proveer a través de `GeoNoteCamTheme` y `LocalSpacing` una jerarquía de tokens de espaciado adaptativos (`GeoNoteCamSpacingTokens`), preservando la unidad `sp` con soporte de accesibilidad en `Type.kt` y la geometría armónica en `Shape.kt`.
- **Criterios de Aceptación (Gherkin):**
  - **DADO QUE** la aplicación se ejecuta en una pantalla con ancho compacto (`< 600dp`)
  - **CUANDO** se resuelve el espaciado mediante `MaterialTheme.spacing`
  - **ENTONCES** debe retornar los valores compactos estándar (`small = 8.dp`, `medium = 16.dp`, `large = 24.dp`).
  - **DADO QUE** la aplicación se ejecuta en una pantalla mediana o expandida (`>= 600dp`, teléfonos plegables abiertos o tablets)
  - **CUANDO** se resuelve el espaciado mediante `MaterialTheme.spacing`
  - **ENTONCES** debe retornar espaciados y márgenes ampliados proporcionales al área visible (`medium = 20.dp` / `24.dp`, `large = 32.dp` / `40.dp`).
  - **DADO QUE** el usuario incrementa el tamaño de texto en los ajustes de accesibilidad del sistema
  - **CUANDO** se renderizan los textos tipográficos definidos en `GeoNoteCamTypography`
  - **ENTONCES** las escalas tipográficas deben respetar el factor de escala y el escalado no lineal del sistema operativo mediante unidades `sp`.

### RF-011: Plugin de Convención para Bibliotecas Multi-Servicio (`geonotecam.android.library.services`)
- **Tipo EARS:** Ubiquitous
- **Definición:** El sistema DEBE proveer en `build-logic` un plugin de convención `geonotecam.android.library.services` (`AndroidLibraryServicesConventionPlugin`) que configure de forma estandarizada la dimensión `services` con los sabores `gms` y `hms` en cualquier módulo de biblioteca Android mediante `configureServicesFlavor()`, eliminando bloques de configuración manual duplicados en módulos periféricos como `:core:telemetry` y `:core:location`.
- **Criterios de Aceptación (Gherkin):**
  - **DADO QUE** un módulo de biblioteca aplica `geonotecam.android.library.services`
  - **CUANDO** Gradle sincroniza o compila el proyecto
  - **ENTONCES** el módulo debe heredar la dimensión `services` con los sabores `gms` y `hms`
  - **Y** no debe requerir declaraciones manuales ni strings literales de `flavorDimensions` o `productFlavors` en su archivo `build.gradle.kts`.

---

## 3. Requisitos No Funcionales (RNF)

- **RNF-001 (Rendimiento de Build):** La configuración de compilación debe utilizar Kotlin DSL precompilado en `build-logic` y caché de Gradle activa (`org.gradle.caching=true`) para garantizar compilaciones incrementales sub-segundo en módulos sin cambios.
- **RNF-002 (Aislamiento Arquitectónico):** Los módulos `:core:model` y `:core:common` no deben incluir dependencias de SDK de Android, preservando la portabilidad y la velocidad de testeo puro en JVM.
- **RNF-003 (Soporte de Plataforma):** Configuración base universal con `minSdk = 26` y `targetSdk = 35`, asegurando compatibilidad desde Android 8.0 Oreo hasta Android 15.
- **RNF-004 (Cero Strings en Crudo):** El módulo de aplicación inicial debe configurar soporte de internacionalización con recursos en `values/strings.xml` (Español) y `values-en/strings.xml` (Inglés).

---

## 4. Casos Límite (Edge Cases)

- **Entornos Multiplataforma (Windows PowerShell vs. Linux CI):** Los scripts y comandos de Gradle deben ser compatibles con `gradlew.bat` / `./gradlew` y ejecutarse en GitHub Actions con runners `ubuntu-latest`.
- **Sufijos de Versión en Flavors:** Comprobar que los sufijos `.dev` y `.qa` no colisionen y permitan la instalación paralela en el mismo dispositivo físico.
- **Compatibilidad de Herramientas:** Evitar discrepancias entre las versiones de Kotlin (2.x), el compilador de Compose y las extensiones de compilación.

---

## 5. Fuera de Alcance (No-Go Zones)

- **NO se incluye:** Integración con la cámara ni visor en vivo (corresponde a `specs/002-camera-capture`).
- **NO se incluye:** Geocodificación ni llamadas a Google Play Services Fused Location (corresponde a `specs/003-location-geocoding`).
- **NO se incluye:** Motor de estampado Canvas/Paint sobre Bitmap (corresponde a `specs/004-watermark-engine`).
- **NO se incluye:** Persistencia de preferencias con DataStore Proto (corresponde a `specs/005-preferences-datastore`).
- **NO se incluye:** Persistencia física en MediaStore API ni almacenamiento privado (corresponde a `specs/006-photo-storage`).
- **NO se incluye:** Previsualización inmersiva y galería de fotos (corresponde a `specs/007-photo-preview-gallery`).

---

## 6. Criterios de Finalización (Definition of Done)

- [x] Todos los requisitos funcionales (`RF-001` a `RF-008`) cuentan con pruebas unitarias o scripts de validación en verde.
- [x] Requisito funcional `RF-009` (`:core:designsystem`, temas claro/oscuro y componentes reutilizables) implementado y validado con pruebas unitarias.
- [x] Requisito funcional `RF-010` (Diseño Adaptativo con `WindowSizeClass` y jerarquía de tokens) implementado y validado con pruebas unitarias.
- [x] No existen violaciones a los principios de [docs/constitution.md](../../docs/constitution.md).
- [x] `./gradlew testDebugUnitTest` ejecuta y supera las pruebas de los módulos base.
- [x] `./gradlew assembleDevDebug` genera exitosamente el APK de desarrollo.
- [x] El script de auditoría `python .agents/skills/sdd-workflow/scripts/validate_sdd.py` reporta la especificación válida en EARS y Gherkin.

---

## 7. Registro de Dudas y Aclaraciones

| ID | Pregunta / Decisión | Alternativa Seleccionada | Justificación |
|---|---|---|---|
| A-01 | ¿Qué versión de JDK se fijará para el toolchain de Kotlin y Java? | JDK 17 (con compatibilidad hasta JDK 21) | Es la versión LTS recomendada para AGP 8.x y soporte completo en runners de CI. |
| A-02 | ¿Cómo se estructurarán los convention plugins? | En módulo `build-logic` con Kotlin DSL | Estándar moderno de Gradle recomendado por NowInAndroid para compilación tipada y modular. |
| A-03 | ¿Qué nombres tendrán los flavors del proyecto? | `dev`, `qa`, `prod` en dimensión `environment` | Permite despliegues y pruebas independientes sin sobreescritura de aplicaciones en dispositivos reales. |

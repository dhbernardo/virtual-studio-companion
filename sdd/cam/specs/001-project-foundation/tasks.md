# Desglose de Tareas: 001-project-foundation

> **Instrucciones para el Agente:**
> 1. Implementa **una sola tarea a la vez** respetando el orden secuencial de dependencias.
> 2. Aplica **TDD estricto**: redacta primero la prueba que falle (Red) antes de escribir el código de producción (Green).
> 3. Marca con `[x]` el checkbox **únicamente** cuando se cumpla la condición exacta descrita en `Hecho cuando:`.
> 4. **Pausa obligatoria:** Muestra la evidencia de los tests ejecutados y detente para confirmación del usuario antes de iniciar la siguiente tarea.

---

## Fase 1: Infraestructura Gradle Base y Version Catalog

- [x] **T01: Inicialización del Gradle Wrapper, Gradle Properties y Settings Root**  
  *Requisitos cubiertos:* `RF-001`, Principio 8 (Catálogo Centralizado y Convention Plugins)  
  *Hecho cuando:* Se ejecute `./gradlew -v` y reporte la versión 8.11+ de Gradle con `settings.gradle.kts` raíz y `gradle.properties` inicializados correctamente.  
  *Archivos afectados:* `gradle/wrapper/gradle-wrapper.properties`, `gradle.properties`, `settings.gradle.kts`, `build.gradle.kts`

- [x] **T02: Creación del Catálogo Centralizado de Versiones (`libs.versions.toml`)**  
  *Requisitos cubiertos:* `RF-001`, Principio 6 (Koin DSL), Principio 8 (Version Catalog)  
  *Hecho cuando:* Se ejecute `./gradlew help` y Gradle resuelva exitosamente el catálogo `gradle/libs.versions.toml` con versiones unificadas de Kotlin 2.x, AGP 8.x, Compose M3, Koin, CameraX, Firebase BoM (Analytics, Crashlytics, Remote Config), Testing y Linters.  
  *Archivos afectados:* `gradle/libs.versions.toml`

---

## Fase 2: Convention Plugins en `build-logic`

- [x] **T03: Estructura base de `build-logic` y extensiones de compilación Kotlin y Flavors**  
  *Requisitos cubiertos:* `RF-002`, `RF-003`, Principio 8 (Convention Plugins)  
  *Hecho cuando:* El subproyecto `build-logic` compile sin errores mediante `./gradlew :build-logic:convention:assemble` o evaluación de Gradle, conteniendo `AndroidBuildConfig`, `KotlinConfiguration` y `FlavorConfiguration`.  
  *Archivos afectados:* `build-logic/settings.gradle.kts`, `build-logic/build.gradle.kts`, `build-logic/convention/build.gradle.kts`, `build-logic/convention/src/main/kotlin/extensions/...`

- [x] **T04: Implementación de Convention Plugins (`jvm.library`, `android.library`, `android.application`, `android.koin`, `compose`)**  
  *Requisitos cubiertos:* `RF-002`, `RF-003`, Principio 1 (Clean Architecture), Principio 6 (Koin)  
  *Hecho cuando:* Los plugins `geonotecam.jvm.library`, `geonotecam.android.library`, `geonotecam.android.library.compose`, `geonotecam.android.application`, `geonotecam.android.application.compose`, `geonotecam.android.koin` se registren y compilen en `build-logic`.  
  *Archivos afectados:* `build-logic/convention/src/main/kotlin/*.kt`

---

## Fase 3: Módulos Base de Dominio, Concurrencia y Testing (TDD)

- [x] **T05: Implementación TDD del módulo de Dominio Puro (`:core:model`) con Entidades, Value Objects y Puertos Centralizados**  
  *Requisitos cubiertos:* `RF-005`, Principio 1 (Aislamiento de Dominio Estricto), Principio 1 (Puertos y Adaptadores)  
  *Hecho cuando:* Se ejecute `./gradlew :core:model:test` y pase al 100% en verde validando `ModelImmutabilityTest.kt`, los Value Objects (`LocationCoordinates` con validación y altitud, `LocationAddress`), agregados (`WatermarkConfig` con `isAltitudeEnabled`, `WatermarkMetadata`), configuración remota (`RemoteAppConfig`), entidades (`CapturedPhoto`, `WatermarkedPhoto`, `SavedPhoto`, `PhotoDetailInfo`), errores tipados (`CameraError`, `LocationError`, `WatermarkError`, `StorageError`, `TelemetryError`) y los contratos de puertos (`CameraRepository`, `OrientationSensorPort`, `LocationRepository`, `WatermarkEngine`, `SettingsRepository`, `PhotoStorageRepository`, `AnalyticsTracker`, `CrashReporter`, `RemoteConfigRepository`) sin dependencias de Android framework ni Firebase.  
  *Archivos afectados:* `core/model/build.gradle.kts`, `core/model/src/main/kotlin/com/oqaris/geonotecam/core/model/...`, `core/model/src/test/kotlin/com/oqaris/geonotecam/core/model/ModelImmutabilityTest.kt`

- [x] **T06: Implementación TDD del módulo de Concurrencia y Resultados (`:core:common`)**  
  *Requisitos cubiertos:* `RF-006`, Principio 4 (No-Blocking UI y Concurrencia Segura)  
  *Hecho cuando:* Se ejecute `./gradlew :core:common:test` y pase al 100% en verde ejecutando `AppResultTest.kt` y `CoroutineDispatchersTest.kt`.  
  *Archivos afectados:* `core/common/build.gradle.kts`, `core/common/src/main/kotlin/com/oqaris/geonotecam/core/common/...`, `core/common/src/test/kotlin/com/oqaris/geonotecam/core/common/...`

- [x] **T07: Implementación de Infraestructura de Pruebas Deterministas y Test Doubles en Memoria (`:core:testing`)**  
  *Requisitos cubiertos:* `RF-007`, Principio 3 (Mentalidad de Verificación y TDD)  
  *Hecho cuando:* Se ejecute `./gradlew :core:testing:test` y pase al 100% en verde validando `MainDispatcherRuleTest.kt`, `TestCoroutineDispatchers` y las pruebas de los fakes en memoria (`FakeCameraRepository`, `FakeOrientationSensorPort`, `FakeLocationRepository`, `FakeWatermarkEngine`, `FakeSettingsRepository`, `FakePhotoStorageRepository`, `FakeAnalyticsTracker`, `FakeCrashReporter`, `FakeRemoteConfigRepository`).  
  *Archivos afectados:* `core/testing/build.gradle.kts`, `core/testing/src/main/kotlin/com/oqaris/geonotecam/core/testing/...`, `core/testing/src/test/kotlin/com/oqaris/geonotecam/core/testing/...`

---

## Fase 4: Módulo de Aplicación (`:app`), Sabores y Recursos Centralizados

- [x] **T08: Configuración del módulo `:app` con Flavors `dev`, `qa`, `prod` y Koin**  
  *Requisitos cubiertos:* `RF-003`, Principio 6 (Koin DSL)  
  *Hecho cuando:* Se ejecute `./gradlew :app:assembleDevDebug` generando exitosamente el APK con `applicationId = "com.oqaris.geonotecam.dev"` y `./gradlew :app:testDevDebugUnitTest` pase en verde con `AppConfigurationTest.kt`.  
  *Archivos afectados:* `app/build.gradle.kts`, `app/src/main/AndroidManifest.xml`, `app/src/main/kotlin/com/oqaris/geonotecam/app/...`, `app/src/test/kotlin/com/oqaris/geonotecam/app/AppConfigurationTest.kt`

- [x] **T09: Centralización de Recursos de Texto e Internacionalización (Español / Inglés)**  
  *Requisitos cubiertos:* Principio 5 (Cero Strings Quemados / i18n)  
  *Hecho cuando:* Existan `app/src/main/res/values/strings.xml` (Español) y `app/src/main/res/values-en/strings.xml` (Inglés) conteniendo todas las claves de interfaz de la app sin cadenas literales quemadas en código Kotlin.  
  *Archivos afectados:* `app/src/main/res/values/strings.xml`, `app/src/main/res/values-en/strings.xml`

---

## Fase 5: CI/CD Pipeline, Validación Constitucional y Cierre

- [x] **T10: Configuración del Pipeline de Integración Continua en GitHub Actions**  
  *Requisitos cubiertos:* `RF-004`, `RF-008` (Manejo de Errores)  
  *Hecho cuando:* El archivo `.github/workflows/ci.yml` esté configurado con los pasos de `ktlintCheck`, `testDebugUnitTest` y `assembleDevDebug`, validado sintácticamente y listo para ejecución en GitHub.  
  *Archivos afectados:* `.github/workflows/ci.yml`

- [x] **T11: Auditoría Integral de Build, Suite de Pruebas y Validación SDD**  
  *Requisitos cubiertos:* Todos los `RF-001` a `RF-008`, Principios 1 al 9 de la Constitución  
  *Hecho cuando:* Se ejecute `./gradlew testDebugUnitTest` pasando en verde en todos los módulos y `python .agents/skills/sdd-workflow/scripts/validate_sdd.py` reporte el 100% de tareas completadas.  
  *Archivos afectados:* Todo el proyecto

---

## Fase 6: Design System, Temas Claro/Oscuro y Componentes Transversales

- [x] **T12: Creación del módulo `:core:designsystem` con tokens de Tema Claro, Oscuro y Dinámico**  
  *Requisitos cubiertos:* `RF-009`, Principio 7 (Consistencia de UI)  
  *Hecho cuando:* Se registre `:core:designsystem` en `settings.gradle.kts`, se cree el módulo con `geonotecam.android.library.compose`, se implementen `Color.kt`, `Type.kt`, `Shape.kt`, `Spacing.kt`, `Theme.kt` (`GeoNoteCamTheme`) y la prueba unitaria `GeoNoteCamThemeTest.kt` pase en verde con `./gradlew :core:designsystem:testDebugUnitTest`.  
  *Archivos afectados:* `settings.gradle.kts`, `core/designsystem/build.gradle.kts`, `core/designsystem/src/main/kotlin/com/oqaris/geonotecam/core/designsystem/theme/...`, `core/designsystem/src/test/kotlin/com/oqaris/geonotecam/core/designsystem/theme/GeoNoteCamThemeTest.kt`

- [x] **T13: Implementación de componentes UI reutilizables en `:core:designsystem`**  
  *Requisitos cubiertos:* `RF-009`, Principio 7  
  *Hecho cuando:* Se implementen `GeoNoteCamTopAppBar`, `GeoNoteCamAlertDialog`, `GeoNoteCamCircleIconButton`, `GeoNoteCamShutterButton`, `GeoNoteCamSectionCard` y `GeoNoteCamLoadingIndicator` en `:core:designsystem` y el módulo compile limpiamente con `./gradlew :core:designsystem:assembleDebug`.  
  *Archivos afectados:* `core/designsystem/src/main/kotlin/com/oqaris/geonotecam/core/designsystem/component/...`

- [x] **T14: Integración de `GeoNoteCamTheme` y componentes transversales en `app/` y pantallas de presentación**  
  *Requisitos cubiertos:* `RF-009`, Principios 1 y 7  
  *Hecho cuando:* `MainActivity.kt` envuelva el árbol de navegación en `GeoNoteCamTheme`, se conecte `:core:designsystem` a las pantallas de presentación (`feature:settings`, `feature:camera`, `feature:gallery`), y `./gradlew testDevDebugUnitTest` pase en verde al 100%.  
  *Archivos afectados:* `app/build.gradle.kts`, `app/src/main/kotlin/com/oqaris/geonotecam/app/MainActivity.kt`, `feature/settings/presentation/build.gradle.kts`, `feature/gallery/presentation/build.gradle.kts`, `feature/camera/presentation/build.gradle.kts`

---

## Fase 7: Diseño Adaptativo con WindowSizeClass y Jerarquía de Tokens

- [x] **T15: Configuración de dependencia `material3-window-size-class` y definición de tokens adaptativos en `:core:designsystem`**  
  *Requisitos cubiertos:* `RF-010`, Principio 7 (Consistencia y Rendimiento de UI)  
  *Hecho cuando:* Se agregue `androidx.compose.material3:material3-window-size-class` al catálogo de versiones y a `:core:designsystem`, se implemente `GeoNoteCamSpacingTokens` (`compactSpacing`, `mediumSpacing`, `expandedSpacing`), `LocalSpacing = staticCompositionLocalOf { ... }`, la extensión `MaterialTheme.spacing`, y `GeoNoteCamTheme` acepte `windowWidthSizeClass: WindowWidthSizeClass = WindowWidthSizeClass.Compact` proveyendo `LocalSpacing`.  
  *Archivos afectados:* `gradle/libs.versions.toml`, `core/designsystem/build.gradle.kts`, `core/designsystem/src/main/kotlin/com/oqaris/geonotecam/core/designsystem/theme/Spacing.kt`, `core/designsystem/src/main/kotlin/com/oqaris/geonotecam/core/designsystem/theme/Theme.kt`

- [x] **T16: Integración de `calculateWindowSizeClass` en `MainActivity` y conexión con `GeoNoteCamTheme`**  
  *Requisitos cubiertos:* `RF-010`, Principio 7  
  *Hecho cuando:* Se configure `MainActivity.kt` para calcular `calculateWindowSizeClass(this)` y propagar `windowSizeClass.widthSizeClass` hacia `GeoNoteCamTheme`, compilando limpiamente con `./gradlew assembleDevDebug`.  
  *Archivos afectados:* `app/build.gradle.kts`, `app/src/main/kotlin/com/oqaris/geonotecam/MainActivity.kt`

- [x] **T17: Pruebas unitarias de resolución adaptativa de tokens y verificación global**  
  *Requisitos cubiertos:* `RF-010`, Principio 3 (TDD) y Principio 7  
  *Hecho cuando:* Se implemente `GeoNoteCamAdaptiveThemeTest.kt` validando que para `Compact`, `Medium` y `Expanded` se asignen las instancias correspondientes de `GeoNoteCamSpacingTokens`, y `./gradlew testDevDebugUnitTest ktlintCheck` pase exitosamente con 0 errores.  
  *Archivos afectados:* `core/designsystem/src/test/kotlin/com/oqaris/geonotecam/core/designsystem/theme/GeoNoteCamAdaptiveThemeTest.kt`

---

## Fase 8: Estandarización de Sabores en Build Logic y Bibliotecas Multi-Servicio

- [x] **T18: Implementación de `geonotecam.android.library.services` y homologación en `:core:telemetry`, `:core:location` y `app/`**  
  *Requisitos cubiertos:* `RF-002`, `RF-011`, Principio 8 (Convention Plugins y Calidad)  
  *Hecho cuando:* Se cree `AndroidLibraryServicesConventionPlugin.kt`, se registre en `build-logic/convention/build.gradle.kts`, se aplique en `:core:telemetry/build.gradle.kts` y `:core:location/build.gradle.kts` eliminando los bloques manuales de flavors, se remueva `missingDimensionStrategy` redundante de `app/build.gradle.kts`, y `./gradlew :core:telemetry:testDebugUnitTest :core:location:testDebugUnitTest` y `./gradlew ktlintCheck` pasen con 0 errores.  
  *Archivos afectados:* `build-logic/convention/src/main/kotlin/AndroidLibraryServicesConventionPlugin.kt`, `build-logic/convention/build.gradle.kts`, `core/telemetry/build.gradle.kts`, `core/location/build.gradle.kts`, `app/build.gradle.kts`



# Desglose de Tareas: 002-cloud-telemetry-remote-config

> **Instrucciones para el Agente:**
> 1. Implementa **una sola tarea a la vez** respetando el orden secuencial de dependencias.
> 2. Aplica **TDD estricto**: redacta primero la prueba que falle (Red) antes de escribir el código de producción (Green).
> 3. Marca con `[x]` el checkbox **únicamente** cuando se cumpla la condición exacta descrita en `Hecho cuando:`.
> 4. **Pausa obligatoria:** Muestra la evidencia de los tests ejecutados y detente para confirmación del usuario antes de iniciar la siguiente tarea.

---

## Fase 1: Creación del Módulo e Infraestructura de Compilación

- [x] **T01: Configuración del módulo `:core:telemetry` y dependencias Firebase**  
  *Requisitos cubiertos:* `RF-001`, Principio 1 (Puertos y Adaptadores), Principio 8 (Convention Plugins)  
  *Hecho cuando:* Se ejecute `./gradlew :core:telemetry:assembleDebug` y el módulo compile como `geonotecam.android.library` integrando Firebase BoM, Analytics, Crashlytics y Remote Config sin errores.  
  *Archivos afectados:* `settings.gradle.kts`, `core/telemetry/build.gradle.kts`, `core/telemetry/src/main/AndroidManifest.xml`

---

## Fase 2: Implementación de Adaptadores con TDD

- [x] **T02: Implementación TDD de `FirebaseAnalyticsTracker`**  
  *Requisitos cubiertos:* `RF-002`, Principio 3 (TDD con Evidencia), Principio 10 (Observabilidad Desacoplada)  
  *Hecho cuando:* Se ejecute `./gradlew :core:telemetry:testDebugUnitTest --tests "com.oqaris.geonotecam.core.telemetry.analytics.FirebaseAnalyticsTrackerTest"` y pase al 100% en verde validando el mapeo correcto de nombres de eventos y parámetros hacia el Bundle de Firebase.  
  *Archivos afectados:* `core/telemetry/src/main/kotlin/com/oqaris/geonotecam/core/telemetry/analytics/FirebaseAnalyticsTracker.kt`, `core/telemetry/src/test/kotlin/com/oqaris/geonotecam/core/telemetry/analytics/FirebaseAnalyticsTrackerTest.kt`

- [x] **T03: Implementación TDD de `FirebaseCrashReporter`**  
  *Requisitos cubiertos:* `RF-003`, Principio 3 (TDD con Evidencia), Principio 10 (Observabilidad Desacoplada)  
  *Hecho cuando:* Se ejecute `./gradlew :core:telemetry:testDebugUnitTest --tests "com.oqaris.geonotecam.core.telemetry.crashlytics.FirebaseCrashReporterTest"` y pase al 100% en verde validando el registro de excepciones, mensajes de log y custom keys.  
  *Archivos afectados:* `core/telemetry/src/main/kotlin/com/oqaris/geonotecam/core/telemetry/crashlytics/FirebaseCrashReporter.kt`, `core/telemetry/src/test/kotlin/com/oqaris/geonotecam/core/telemetry/crashlytics/FirebaseCrashReporterTest.kt`

- [x] **T04: Implementación TDD de `FirebaseRemoteConfigRepository` y mapeo a `RemoteAppConfig`**  
  *Requisitos cubiertos:* `RF-004`, `RF-005`, `RF-007`, Principio 4 (Resiliencia y Procesamiento Asíncrono)  
  *Hecho cuando:* Se ejecute `./gradlew :core:telemetry:testDebugUnitTest --tests "com.oqaris.geonotecam.core.telemetry.config.FirebaseRemoteConfigRepositoryTest"` y pase al 100% en verde validando la emisión de `RemoteAppConfig`, la gestión de valores por defecto y la degradación offline sin crashes.  
  *Archivos afectados:* `core/telemetry/src/main/kotlin/com/oqaris/geonotecam/core/telemetry/config/FirebaseRemoteConfigRepository.kt`, `core/telemetry/src/test/kotlin/com/oqaris/geonotecam/core/telemetry/config/FirebaseRemoteConfigRepositoryTest.kt`

---

## Fase 3: Inyección de Dependencias y Configuración Multi-Ambiente

- [x] **T05: Implementación del Módulo Koin `telemetryModule`**  
  *Requisitos cubiertos:* `RF-008`, Principio 6 (Koin DSL Puro)  
  *Hecho cuando:* Se ejecute `./gradlew :core:telemetry:testDebugUnitTest` verificando la resolución de `AnalyticsTracker`, `CrashReporter` y `RemoteConfigRepository` dentro del grafo de Koin.  
  *Archivos afectados:* `core/telemetry/src/main/kotlin/com/oqaris/geonotecam/core/telemetry/di/TelemetryModule.kt`, `core/telemetry/src/test/kotlin/com/oqaris/geonotecam/core/telemetry/di/TelemetryModuleTest.kt`

- [x] **T06: Configuración de estructura de carpetas de `google-services.json` por flavor**  
  *Requisitos cubiertos:* `RF-006`, Principio 10 (Seguridad de Secretos)  
  *Hecho cuando:* Existan las carpetas `app/src/dev/`, `app/src/qa/` y `app/src/prod/` preparadas con archivos plantilla o resolución condicional en Gradle que impida fallos de compilación local si el archivo real no está presente.  
  *Archivos afectados:* `app/build.gradle.kts`, `app/src/dev/google-services.json`, `app/src/qa/google-services.json`, `app/src/prod/google-services.json`

---

## Fase 4: Verificación Integral y Auditoría SDD

- [x] **T07: Verificación de Calidad, Linteo y Suite de Pruebas**  
  *Requisitos cubiertos:* Todos los `RF-001` a `RF-008`, Principios 1 al 10 de la Constitución  
  *Hecho cuando:* Se ejecute `./gradlew :core:telemetry:testDebugUnitTest` y `./gradlew ktlintCheck` con 0 errores y `python .agents/skills/sdd-workflow/scripts/validate_sdd.py` reporte el 100% de tareas completadas.  
  *Archivos afectados:* Todo el módulo `:core:telemetry`

---

## Fase 5: Integración del Plugin Gradle de Firebase Crashlytics

- [x] **T08: Configuración del Plugin Gradle de Firebase Crashlytics e Inyección de Build ID**  
  *Requisitos cubiertos:* `RF-003`, `RF-006`, Principio 8 (Convention Plugins y Catálogo Centralizado)  
  *Hecho cuando:* Se registre `alias(libs.plugins.firebase.crashlytics)` en `build.gradle.kts` raíz, se aplique en `app/build.gradle.kts` cuando `hasGoogleServices` sea `true`, y `./gradlew assembleDevDebug` compile exitosamente ejecutando la tarea de inyección de ID de Crashlytics (`injectCrashlyticsMappingFileIdDevDebug`).  
  *Archivos afectados:* `build.gradle.kts`, `app/build.gradle.kts`

---

## Fase 6: Extensión Universal de Registro de Pantallas

- [x] **T09: Implementación TDD de extensión `trackScreenView` en `:core:model`**  
  *Requisitos cubiertos:* `RF-009`, Principio 10 (Observabilidad Desacoplada y Segregación Modular)  
  *Hecho cuando:* Se cree `AnalyticsExtensions.kt` en `core/model/src/main/kotlin/com/oqaris/geonotecam/core/model/telemetry/` con `AnalyticsTracker.trackScreenView(screenName)`, y el test unitario `AnalyticsExtensionsTest.kt` pase al 100% en verde con `./gradlew :core:model:test`.  
  *Archivos afectados:* `core/model/src/main/kotlin/com/oqaris/geonotecam/core/model/telemetry/AnalyticsExtensions.kt`, `core/model/src/test/kotlin/com/oqaris/geonotecam/core/model/telemetry/AnalyticsExtensionsTest.kt`

---

## Fase 7: Soporte de Ecosistema Huawei Mobile Services (HMS)

- [x] **T10: Configuración de dependencias y plugins Huawei en el build system**  
  *Requisitos cubiertos:* `RF-001`, `RF-006`, Principio 8 (Convention Plugins), Principio 10 (Paridad de Ecosistemas Móviles)  
  *Hecho cuando:* Se agregue el repositorio Maven de Huawei en `settings.gradle.kts`, dependencias de Huawei en `libs.versions.toml`, dimensión de flavor `services` (`gms`, `hms`) en `FlavorConfiguration.kt` y `app/build.gradle.kts`, y `./gradlew tasks` sincronice sin errores.  
  *Archivos afectados:* `settings.gradle.kts`, `gradle/libs.versions.toml`, `build-logic/convention/src/main/kotlin/extensions/FlavorConfiguration.kt`, `core/telemetry/build.gradle.kts`, `app/build.gradle.kts`, `.gitignore`

- [x] **T11: Implementación con TDD de `HmsAnalyticsTracker`**  
  *Requisitos cubiertos:* `RF-010`, Principio 3 (TDD con Evidencia), Principio 10 (Paridad de Ecosistemas Móviles)  
  *Hecho cuando:* Se ejecute `./gradlew :core:telemetry:testDebugUnitTest --tests "com.oqaris.geonotecam.core.telemetry.analytics.HmsAnalyticsTrackerTest"` y pase al 100% en verde validando el mapeo de nombres de eventos y parámetros a `HiAnalyticsInstance.onEvent`.  
  *Archivos afectados:* `core/telemetry/src/hms/kotlin/com/oqaris/geonotecam/core/telemetry/analytics/HmsAnalyticsTracker.kt`, `core/telemetry/src/testHms/kotlin/com/oqaris/geonotecam/core/telemetry/analytics/HmsAnalyticsTrackerTest.kt`

- [x] **T12: Implementación con TDD de `HmsCrashReporter`**  
  *Requisitos cubiertos:* `RF-011`, Principio 3 (TDD con Evidencia), Principio 10 (Paridad de Ecosistemas Móviles)  
  *Hecho cuando:* Se ejecute `./gradlew :core:telemetry:testDebugUnitTest --tests "com.oqaris.geonotecam.core.telemetry.crashlytics.HmsCrashReporterTest"` y pase al 100% en verde validando el registro de excepciones, logs y custom keys en `AGConnectCrash`.  
  *Archivos afectados:* `core/telemetry/src/hms/kotlin/com/oqaris/geonotecam/core/telemetry/crashlytics/HmsCrashReporter.kt`, `core/telemetry/src/testHms/kotlin/com/oqaris/geonotecam/core/telemetry/crashlytics/HmsCrashReporterTest.kt`

- [x] **T13: Implementación con TDD de `HmsRemoteConfigRepository`**  
  *Requisitos cubiertos:* `RF-005`, `RF-007`, `RF-012`, Principio 4 (Resiliencia), Principio 10 (Paridad de Ecosistemas Móviles)  
  *Hecho cuando:* Se ejecute `./gradlew :core:telemetry:testDebugUnitTest --tests "com.oqaris.geonotecam.core.telemetry.config.HmsRemoteConfigRepositoryTest"` y pase al 100% en verde validando la lectura tipada de `RemoteAppConfig` desde `AGConnectConfig` y degradación segura.  
  *Archivos afectados:* `core/telemetry/src/hms/kotlin/com/oqaris/geonotecam/core/telemetry/config/HmsRemoteConfigRepository.kt`, `core/telemetry/src/testHms/kotlin/com/oqaris/geonotecam/core/telemetry/config/HmsRemoteConfigRepositoryTest.kt`

- [x] **T14: Cableado dinámico de `TelemetryModule` y verificación de calidad**  
  *Requisitos cubiertos:* `RF-008`, Principio 6 (Koin DSL Puro), Principio 9 (Pipeline CI y Calidad)  
  *Hecho cuando:* Se registre en Koin la resolución de `AnalyticsTracker`, `CrashReporter` y `RemoteConfigRepository` para el ecosistema activo, `./gradlew :core:telemetry:testDebugUnitTest` y `./gradlew ktlintCheck` pasen limpios con 0 errores.  
  *Archivos afectados:* `core/telemetry/src/hms/kotlin/com/oqaris/geonotecam/core/telemetry/di/TelemetryModule.kt`, `core/telemetry/src/testHms/kotlin/com/oqaris/geonotecam/core/telemetry/di/HmsTelemetryModuleTest.kt`

---

## Fase 8: Refactorización Arquitectónica y Principio DRY (SDD)

- [x] **T15: Centralización DRY de Defaults de Remote Config y Mapeo de Bundle en `:core:telemetry/src/main`**  
  *Requisitos cubiertos:* `RF-005`, `RF-013`, Principio 1 (Clean Architecture), Principio 2 (DRY)  
  *Hecho cuando:* Se implemente `RemoteConfigDefaults.kt` y `TelemetryExtensions.kt` en `core/telemetry/src/main`, se eliminen las constantes duplicadas y mapeos redundantes de `FirebaseRemoteConfigRepository`, `HmsRemoteConfigRepository`, `FirebaseAnalyticsTracker` y `HmsAnalyticsTracker`, y `./gradlew :core:telemetry:testDebugUnitTest` pase al 100% en verde con cobertura unitaria para las nuevas extensiones en `src/test`.  
  *Archivos afectados:* `core/telemetry/src/main/kotlin/com/oqaris/geonotecam/core/telemetry/config/RemoteConfigDefaults.kt`, `core/telemetry/src/main/kotlin/com/oqaris/geonotecam/core/telemetry/util/TelemetryExtensions.kt`, `core/telemetry/src/test/kotlin/com/oqaris/geonotecam/core/telemetry/util/TelemetryExtensionsTest.kt`, `core/telemetry/src/gms/kotlin/com/oqaris/geonotecam/core/telemetry/config/FirebaseRemoteConfigRepository.kt`, `core/telemetry/src/hms/kotlin/com/oqaris/geonotecam/core/telemetry/config/HmsRemoteConfigRepository.kt`, `core/telemetry/src/gms/kotlin/com/oqaris/geonotecam/core/telemetry/analytics/FirebaseAnalyticsTracker.kt`, `core/telemetry/src/hms/kotlin/com/oqaris/geonotecam/core/telemetry/analytics/HmsAnalyticsTracker.kt`

- [x] **T16: Segregación Estricta de Clases y Wrappers de Clientes HMS en el Subpaquete `client/`**  
  *Requisitos cubiertos:* `RF-010`, `RF-011`, `RF-012`, `RF-013`, Principio 1 (Clean Architecture), RNF-006 (Alta Cohesión)  
  *Hecho cuando:* Cada interfaz y clase de cliente en HMS (`HiAnalyticsClient`, `DefaultHiAnalyticsClient`, `AgcCrashClient`, `DefaultAgcCrashClient`, `AgcRemoteConfigClient`, `DefaultAgcRemoteConfigClient`) resida en su propio archivo fuente `.kt` dentro de sus respectivos subpaquetes `client/`, sin clases auxiliares apiñadas en los adaptadores, y `./gradlew :core:telemetry:testDebugUnitTest` y `./gradlew ktlintCheck` pasen limpios con 0 errores.  
  *Archivos afectados:* `core/telemetry/src/hms/kotlin/com/oqaris/geonotecam/core/telemetry/analytics/client/HiAnalyticsClient.kt`, `core/telemetry/src/hms/kotlin/com/oqaris/geonotecam/core/telemetry/analytics/client/DefaultHiAnalyticsClient.kt`, `core/telemetry/src/hms/kotlin/com/oqaris/geonotecam/core/telemetry/crashlytics/client/AgcCrashClient.kt`, `core/telemetry/src/hms/kotlin/com/oqaris/geonotecam/core/telemetry/crashlytics/client/DefaultAgcCrashClient.kt`, `core/telemetry/src/hms/kotlin/com/oqaris/geonotecam/core/telemetry/config/client/AgcRemoteConfigClient.kt`, `core/telemetry/src/hms/kotlin/com/oqaris/geonotecam/core/telemetry/config/client/DefaultAgcRemoteConfigClient.kt`, `core/telemetry/src/hms/kotlin/com/oqaris/geonotecam/core/telemetry/analytics/HmsAnalyticsTracker.kt`, `core/telemetry/src/hms/kotlin/com/oqaris/geonotecam/core/telemetry/crashlytics/HmsCrashReporter.kt`, `core/telemetry/src/hms/kotlin/com/oqaris/geonotecam/core/telemetry/config/HmsRemoteConfigRepository.kt`

---

## Fase 9: Paridad de Ecosistemas, Tipado de Dominio y Centralización de Repositorio (Clean Architecture)

- [x] **T17: Corrección de referencias desincronizadas en tests y creación de `TelemetryException` en `:core:model`**  
  *Requisitos cubiertos:* `RF-005`, `RF-013`, `RF-016`, Principio 1 (Clean Architecture), Principio 3 (TDD con Evidencia)  
  *Hecho cuando:* Se agregue `TelemetryException` en `core/model/src/main/kotlin/com/oqaris/geonotecam/core/model/TelemetryError.kt`, se actualicen los tests en `testGms` y `testHms` para consumir `RemoteConfigDefaults.KEY_*`, y `./gradlew :core:model:test` pase al 100% en verde.  
  *Archivos afectados:* `core/model/src/main/kotlin/com/oqaris/geonotecam/core/model/TelemetryError.kt`, `core/telemetry/src/testGms/kotlin/com/oqaris/geonotecam/core/telemetry/config/FirebaseRemoteConfigRepositoryTest.kt`, `core/telemetry/src/testHms/kotlin/com/oqaris/geonotecam/core/telemetry/config/HmsRemoteConfigRepositoryTest.kt`

- [x] **T18: Segregación simétrica de wrappers de clientes en GMS (`client/`)**  
  *Requisitos cubiertos:* `RF-002`, `RF-003`, `RF-014`, Principio 1 (Clean Architecture), RNF-006 (Alta Cohesión)  
  *Hecho cuando:* Se implementen en `src/gms/.../client/` las interfaces y clases `FirebaseAnalyticsClient`, `DefaultFirebaseAnalyticsClient`, `FirebaseCrashClient`, `DefaultFirebaseCrashClient`, `FirebaseRemoteConfigClient` y `DefaultFirebaseRemoteConfigClient`, desacoplando `FirebaseAnalyticsTracker` y `FirebaseCrashReporter` de los SDKs nativos y pasando `./gradlew :core:telemetry:testGmsDebugUnitTest` con 0 errores.  
  *Archivos afectados:* `core/telemetry/src/gms/kotlin/com/oqaris/geonotecam/core/telemetry/analytics/client/FirebaseAnalyticsClient.kt`, `core/telemetry/src/gms/kotlin/com/oqaris/geonotecam/core/telemetry/analytics/client/DefaultFirebaseAnalyticsClient.kt`, `core/telemetry/src/gms/kotlin/com/oqaris/geonotecam/core/telemetry/crashlytics/client/FirebaseCrashClient.kt`, `core/telemetry/src/gms/kotlin/com/oqaris/geonotecam/core/telemetry/crashlytics/client/DefaultFirebaseCrashClient.kt`, `core/telemetry/src/gms/kotlin/com/oqaris/geonotecam/core/telemetry/config/client/FirebaseRemoteConfigClient.kt`, `core/telemetry/src/gms/kotlin/com/oqaris/geonotecam/core/telemetry/config/client/DefaultFirebaseRemoteConfigClient.kt`, `core/telemetry/src/gms/kotlin/com/oqaris/geonotecam/core/telemetry/analytics/FirebaseAnalyticsTracker.kt`, `core/telemetry/src/gms/kotlin/com/oqaris/geonotecam/core/telemetry/crashlytics/FirebaseCrashReporter.kt`, `core/telemetry/src/testGms/kotlin/com/oqaris/geonotecam/core/telemetry/analytics/FirebaseAnalyticsTrackerTest.kt`, `core/telemetry/src/testGms/kotlin/com/oqaris/geonotecam/core/telemetry/crashlytics/FirebaseCrashReporterTest.kt`

- [x] **T19: Abstracción de `RemoteConfigDataSource` y centralización de `RemoteConfigRepositoryImpl` en `src/main`**  
  *Requisitos cubiertos:* `RF-004`, `RF-005`, `RF-007`, `RF-012`, `RF-015`, `RF-016`, Principio 1 (Clean Architecture), Principio 2 (DRY)  
  *Hecho cuando:* `RemoteConfigDataSource.kt` y `RemoteConfigRepositoryImpl.kt` residan en `src/main`, `FirebaseRemoteConfigDataSource` (en GMS) y `HmsRemoteConfigDataSource` (en HMS) implementen la fuente de datos, se eliminen los repositorios duplicados, se envuelvan los errores en `TelemetryException`, y las pruebas unitarias del repositorio común pasen al 100% en `core/telemetry/src/test/kotlin/.../RemoteConfigRepositoryImplTest.kt`.  
  *Archivos afectados:* `core/telemetry/src/main/kotlin/com/oqaris/geonotecam/core/telemetry/config/RemoteConfigDataSource.kt`, `core/telemetry/src/main/kotlin/com/oqaris/geonotecam/core/telemetry/config/RemoteConfigRepositoryImpl.kt`, `core/telemetry/src/test/kotlin/com/oqaris/geonotecam/core/telemetry/config/RemoteConfigRepositoryImplTest.kt`, `core/telemetry/src/gms/kotlin/com/oqaris/geonotecam/core/telemetry/config/FirebaseRemoteConfigDataSource.kt`, `core/telemetry/src/hms/kotlin/com/oqaris/geonotecam/core/telemetry/config/HmsRemoteConfigDataSource.kt`, `core/telemetry/src/testGms/kotlin/com/oqaris/geonotecam/core/telemetry/config/FirebaseRemoteConfigDataSourceTest.kt`, `core/telemetry/src/testHms/kotlin/com/oqaris/geonotecam/core/telemetry/config/HmsRemoteConfigDataSourceTest.kt`

- [x] **T20: Estandarización de módulos Koin (`TelemetryModule.kt`) y nomenclatura simétrica de tests (`GmsTelemetryModuleTest`)**  
  *Requisitos cubiertos:* `RF-008`, `RF-014`, `RF-015`, Principio 6 (Koin DSL Puro), Principio 9 (Pipeline CI y Calidad)  
  *Hecho cuando:* Ambos módulos Koin registren homogéneamente sus respectivos `Client` y `RemoteConfigDataSource`, inyectando `RemoteConfigRepositoryImpl`, se renombre el test a `GmsTelemetryModuleTest.kt`, y `./gradlew :core:telemetry:testDebugUnitTest` y `./gradlew ktlintCheck` pasen con 0 errores.  
  *Archivos afectados:* `core/telemetry/src/gms/kotlin/com/oqaris/geonotecam/core/telemetry/di/TelemetryModule.kt`, `core/telemetry/src/hms/kotlin/com/oqaris/geonotecam/core/telemetry/di/TelemetryModule.kt`, `core/telemetry/src/testGms/kotlin/com/oqaris/geonotecam/core/telemetry/di/GmsTelemetryModuleTest.kt`, `core/telemetry/src/testHms/kotlin/com/oqaris/geonotecam/core/telemetry/di/HmsTelemetryModuleTest.kt`


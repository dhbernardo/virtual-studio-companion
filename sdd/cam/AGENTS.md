# Reglas y Contexto del Agente: GeoNote Cam

## 1. Qué es este proyecto
**GeoNote Cam** es una aplicación Android nativa de alto rendimiento para captura fotográfica con estampado automático de marcas de agua (*watermark*) con metadatos contextuales (fecha/hora formateada, dirección resuelta por geocodificación, coordenadas GPS desglosadas y notas personalizadas).
Está construida bajo principios estrictos de **Clean Architecture** (Puertos y Adaptadores), **MVVM reactivo con Jetpack Compose**, inyección de dependencias con **Koin DSL**, motor de cámara sobre **CameraX** y persistencia tipada con **Proto DataStore**.

## 2. Pila Tecnológica
- **Lenguaje Principal:** Kotlin 2.x (JVM Target 17/21).
- **Rango de Plataforma:** `minSdk = 26` (Android 8.0 Oreo), `targetSdk = 36` (Android 16).
- **Ecosistemas Móviles:** Soporte dual desacoplado para **Google Mobile Services (GMS)** y **Huawei Mobile Services (HMS)** mediante dimensiones de sabores (`services`: `gms`, `hms`).
- **Framework de UI:** Jetpack Compose con Material Design 3 y soporte de tema Claro/Oscuro/Sistema.
- **Inyección de Dependencias:** Koin (Kotlin DSL puro sin reflexión ni procesadores de anotaciones en compilación).
- **Cámara:** CameraX (`camera-core`, `camera-camera2`, `camera-lifecycle`, `camera-view`), desacoplada mediante puertos en `:core:camera`.
- **Ubicación & Geocodificación:** Proveedor en cascada resiliente: `FusedLocationProviderClient` de Google (GMS) $\rightarrow$ `FusedLocationProviderClient` de Huawei (HMS) $\rightarrow$ `android.location.LocationManager` nativo (AOSP) + `android.location.Geocoder`.
- **Motor de Marca de Agua:** Renderizado vectorial y matricial con `android.graphics.Canvas` y `Paint` sobre `Bitmap` en `Dispatchers.Default`.
- **Almacenamiento:** MediaStore API (`DCIM/GeoNoteCam` por defecto o `Pictures/GeoNoteCam`, spec 017) con fallback a almacenamiento privado (`context.getExternalFilesDir`).
- **Persistencia de Preferencias:** Jetpack DataStore Proto con esquemas `.proto` y lecturas reactivas vía Kotlin `Flow`.
- **Observabilidad & Cloud Config:**
  - **GMS:** Firebase BoM (`firebase-analytics`, `firebase-crashlytics`, `firebase-config`).
  - **HMS:** Huawei AppGallery Connect (`hianalytics`, `agconnect-crash`, `agconnect-remoteconfig`).
- **Suite de Pruebas:** JUnit 4/5, `kotlinx-coroutines-test`, Turbine, Fakes en memoria en `:core:testing`.
- **Linter y Formato:** `ktlint` y `detekt`.
- **Build / Modularización:** Gradle Version Catalogs (`gradle/libs.versions.toml`) + Convention Plugins en `build-logic`.
- **Integración Continua (CI/CD):** GitHub Actions (`ci.yml`, `release-qa.yml`, `release-prod.yml`, `release-huawei.yml`) para despliegue automatizado a Google Play Store y Huawei AppGallery.

## 3. Flujo de Trabajo Obligatorio (SDD)
1. **No improvises código:** Queda terminantemente prohibido crear o modificar código fuente de producción sin contar con una especificación activa aprobada en `specs/NNN-<feature>/`.
2. **Ciclo de Especificación:** Todo feature debe transitar por las fases:
   - `spec.md`: Requisitos funcionales en sintaxis **EARS** y criterios de aceptación en formato **Gherkin**.
   - `plan.md`: Diseño técnico, contratos de puertos, DTOs y alternativas descartadas.
   - `tasks.md`: Tareas atómicas TDD (<30 min) con condición `"Hecho cuando:"`.
3. **Tests primero (TDD):** Implementar primero la prueba unitaria que falle (Red), programar la solución mínima para que pase (Green) y refactorizar preservando los tests pasando (Refactor).
4. **Implementación tarea por tarea:** Trabajar en **una sola tarea** a la vez. No encadenar tareas sin validación intermedia.
5. **Verificación explícita y Evidencia:** Marcar `[x]` en `tasks.md` únicamente tras ejecutar los tests y verificar el cumplimiento de `"Hecho cuando:"`. Presentar siempre la evidencia de salida al usuario.
6. **Anti-Spec Drift:** Ante cualquier cambio de alcance o nuevo requerimiento, modificar primero `spec.md` y `plan.md` antes de editar código.

## 4. Reglas Críticas del Código
- **Aislamiento de Dominio Estricto:** Los módulos de dominio (`feature:*:domain`, `:core:model`) no deben importar paquetes de Android (`android.*`, `androidx.*`), CameraX, Play Services, Huawei HMS, DataStore, Firebase ni bibliotecas de UI.
- **Cero Strings Quemados:** Prohibido el uso de strings literales de interfaz en Composables o ViewModels. Todos los textos deben provenir de `res/values/strings.xml` con soporte bilingüe (`values/` en español y `values-en/` en inglés).
- **Hilos y No-Blocking UI:** Las operaciones intensivas (dibujo en Canvas sobre Bitmap, geocodificación, I/O con MediaStore o DataStore) deben ejecutarse en `Dispatchers.Default` o `Dispatchers.IO`. Prohibido bloquear `Dispatchers.Main`.
- **Rotación sin Recreación:** La orientación de controles de cámara (0°, 90°, 180°, 270°) debe gestionarse mediante el sensor físico y transformaciones Compose, sin recrear la `Activity` y sin reiniciar el preview de CameraX.
- **Puertos y Adaptadores:** Todo hardware o servicio periférico (incluyendo Firebase, Huawei AGC/HMS, sensores y ubicación) debe consumirse a través de interfaces (Puertos) definidas en dominio/core e implementadas en módulos adaptadores.
- **Koin DSL Puro:** Prohibido el uso de Dagger/Hilt o procesadores de anotaciones para DI. Solo constructores DSL (`singleOf`, `viewModelOf`, `factoryOf`).
- **Resiliencia en Geocodificación y MediaStore:** Implementar siempre fallbacks: si `Geocoder` falla, degradar a Lat/Lon sin excepción; si MediaStore falla, escribir en almacenamiento privado.
- **Gestión Segura de Secretos:** Prohibido incluir `google-services.json` ni `agconnect-services.json` de producción, archivos de Keystore (`.jks`) o credenciales en el repositorio. Todo secreto debe inyectarse vía GitHub Actions Secrets (Base64).
- **Gestión de Permisos Just-In-Time:** Solicitar permisos de Cámara y Ubicación únicamente cuando se requiera la función; si el usuario deniega permanentemente, mostrar diálogo hacia los Ajustes de la aplicación.
- **Telemetría y Observabilidad Transversal Directa:** Inyección directa de `AnalyticsTracker` y `CrashReporter` en Casos de Uso y ViewModels. Queda prohibido crear casos de uso pasamanos anémicos (`TrackEventUseCase`, `RecordCrashUseCase`).
- **Segregación Modular de Telemetría:** `:core:model` solo provee contratos agnósticos (`trackScreenView`). Cada módulo feature (`camera`, `settings`, `gallery`) es dueño de sus propios eventos de presentación encapsulados mediante funciones de extensión tipadas (`AnalyticsTracker.track*`) en archivos dedicados `telemetry/`. Queda prohibido declarar diccionarios de strings de analítica en `companion object` de los ViewModels. Las 3 pantallas (`CameraScreen`, `SettingsHubScreen`, `PhotoPreviewScreen`) deben registrar obligatoriamente su evento de vista (`screen_view`).
- **Reporte Obligatorio de Fallos y Degradaciones:** Todo `AppResult.Error` relevante y toda degradación a fallback (almacenamiento privado, omisión de GPS) debe reportarse mediante `CrashReporter.recordException` o `CrashReporter.log`.
- **Gestión Eficiente de Memoria de Bitmaps (Android Vitals):** Queda prohibida la decodificación en memoria a resolución completa (*full-res*) para componentes gráficos de UI (`PhotoThumbnailButton`, `ZoomableImage`). Todo renderizado visual debe implementar submuestreo determinista (`inSampleSize`) calculado mediante `inJustDecodeBounds = true` acorde a las dimensiones objetivo (miniaturas $\le 128\times 128$ px, visores ajustados a la resolución máxima de pantalla), previniendo picos de memoria RAM y errores `OutOfMemoryError`.
- **R8 Full Mode Obligatorio en Release:** `gradle.properties` debe mantener `android.enableR8.fullMode=true`. Toda variante de release debe aplicar ofuscación con R8, reducción de recursos (`isShrinkResources = true`) y generar el archivo de desofuscación `mapping.txt`.
- **Licencias Permisivas (YAGNI):** Solo dependencias esenciales con licencias permisivas (Apache 2.0, MIT, BSD) registradas en `libs.versions.toml`.

## 5. Comandos Frecuentes
- **Ejecutar suite completa de tests unitarios:**
  ```powershell
  ./gradlew testDebugUnitTest
  ```
- **Ejecutar tests unitarios de un módulo específico:**
  ```powershell
  ./gradlew :core:watermark:testDebugUnitTest
  ./gradlew :core:telemetry:testDebugUnitTest
  ./gradlew :core:location:testDebugUnitTest
  ```
- **Verificación de estilo y análisis estático (Lint / ktlint):**
  ```powershell
  ./gradlew ktlintCheck
  ./gradlew lintDebug
  ```
- **Formateo automático de código con ktlint:**
  ```powershell
  ./gradlew ktlintFormat
  ```
- **Compilación de desarrollo (GMS y HMS):**
  ```powershell
  ./gradlew assembleDevGmsDebug
  ./gradlew assembleDevHmsDebug
  ```
- **Compilación de QA (GMS y HMS):**
  ```powershell
  ./gradlew assembleQaGmsDebug
  ./gradlew assembleQaHmsDebug
  ```
- **Compilación de Producción Google Play (GMS):**
  ```powershell
  ./gradlew assembleProdGmsRelease
  ./gradlew bundleProdGmsRelease
  ```
- **Compilación de Producción Huawei AppGallery (HMS):**
  ```powershell
  ./gradlew assembleProdHmsRelease
  ./gradlew bundleProdHmsRelease
  ```
- **Auditoría de estándares SDD (Scripts auxiliares):**
  ```powershell
  python .agents/skills/sdd-workflow/scripts/validate.py
  python .agents/skills/sdd-workflow/scripts/status.py
  python .agents/skills/sdd-workflow/scripts/new_spec.py "<nombre-corto>"
  ```
- **Plan vigente de la versión 2.0 (rediseño + nuevas funcionalidades, alcance decidido el 2026-10-25):** `docs/plan-2.0/README.md`, `docs/plan-2.0/features.md` y `docs/plan-2.0/decisions.json`. Las specs `010` a `018` están redactadas e implementadas (2026-10-25); las decisiones tomadas y las validaciones pendientes en dispositivo están en `docs/plan-2.0/implementation-notes.md` y las notas de lanzamiento en `docs/plan-2.0/release-notes-1.0.3.md`. Versión actual: 1.0.3 (`versionCode` 5); el rediseño se publica como 1.0.3, no como 2.x (decisión del propietario, 2026-10-26). Specs 019-022 (rediseño visual 2.1: controles propios, cámara inmersiva, centro de Ajustes y galería) implementadas el 2026-10-26.

## 6. Verificación al Finalizar Cualquier Tarea
Antes de dar cualquier tarea de `tasks.md` por concluida:
1. Ejecutar las pruebas unitarias asociadas y validar que pasen en verde (`./gradlew testDebugUnitTest`).
2. Comprobar que no se violen las reglas de `docs/constitution.md` (cero hardcoded strings, aislamiento de dominio, cero secretos).
3. Ejecutar verificación de linter (`./gradlew ktlintCheck`).
4. Actualizar el estado en `specs/NNN-<feature>/tasks.md` marcando `[x]`.
5. Mostrar al usuario la evidencia del comando ejecutado y los archivos creados/modificados.

## 7. Patrón Arquitectónico Obligatorio (Clean Architecture & Puertos y Adaptadores)
- **Presentación (`feature:*:presentation`):**
  - Composables (`CameraScreen`, `SettingsHubScreen`, `PhotoPreviewScreen`).
  - ViewModels (`CameraViewModel`, `SettingsViewModel`, `PhotoPreviewViewModel`) exponiendo `StateFlow<UiState>`.
  - Eventos/Intents unidireccionales (MVI/MVVM).
- **Dominio (`feature:*:domain`, `:core:model`):**
  - Entidades, Value Objects y Modelos inmutables en `:core:model` (`WatermarkMetadata`, `LocationCoordinates`, `LocationAddress`, `CameraOrientation`, `WatermarkConfig`, `WatermarkPosition`, `CapturedPhoto`, `WatermarkedPhoto`, `SavedPhoto`, `PhotoDetailInfo`, `RemoteAppConfig`, `CameraError`, `LocationError`, `WatermarkError`, `StorageError`, `TelemetryError`).
  - Puertos / Interfaces abstractas centralizadas en `:core:model` (Kotlin puro JVM): `CameraRepository`, `OrientationSensorPort`, `LocationRepository`, `WatermarkEngine`, `SettingsRepository`, `PhotoStorageRepository`, `AnalyticsTracker`, `CrashReporter`, `RemoteConfigRepository`.
  - Casos de uso por característica:
    - `core:telemetry` / configuración: `FetchRemoteConfigUseCase`, `ObserveRemoteConfigUseCase`.
    - `feature:settings:domain`: `GetWatermarkConfigUseCase`, `UpdateWatermarkConfigUseCase`, `ResetWatermarkConfigUseCase`.
    - `feature:camera:domain`: `CaptureAndSavePhotoUseCase` (Orquestador integral de captura, ubicación, marca de agua, guardado y analítica), `SwitchCameraUseCase`, `SetFlashModeUseCase`, `ObserveCameraSettingsUseCase`, `ObserveOrientationUseCase`.
    - `feature:gallery:domain`: `GetPhotoDetailsUseCase`, `DeletePhotoUseCase`.
- **Adaptadores de Infraestructura (`:core:*`):**
  - `:core:telemetry`:
    - **GMS:** `FirebaseAnalyticsTracker`, `FirebaseCrashReporter`, `FirebaseRemoteConfigRepository`.
    - **HMS:** `HmsAnalyticsTracker`, `HmsCrashReporter`, `HmsRemoteConfigRepository`.
  - `:core:datastore`: Adaptador Jetpack DataStore Proto implementando el puerto `SettingsRepository` de `:core:model`.
  - `:core:location`: Proveedor resiliente en cascada implementando `LocationRepository`:
    - **GMS:** `FusedLocationDataSource` (Google Play Services Location).
    - **HMS:** `HmsLocationDataSource` (Huawei Location Kit).
    - **AOSP / Fallback:** `NativeLocationDataSource` (`android.location.LocationManager`) + `GeocoderDataSource`.
  - `:core:watermark`: Motor de dibujo Canvas/Paint vectorial sobre Bitmap implementando el puerto `WatermarkEngine` de `:core:model`.
  - `:core:storage`: Adaptador MediaStore (`DCIM/GeoNoteCam`), EXIF (`TAG_GPS_ALTITUDE`) y fallback privado implementando el puerto `PhotoStorageRepository` de `:core:model`.
  - `:core:camera`: Adaptador CameraX y sensor físico implementando los puertos `CameraRepository` y `OrientationSensorPort` de `:core:model`.
  - `:core:common`: Tipos `AppResult<T>`, Dispatchers inyectables (`CoroutineDispatchers`), utilidades.
  - `:core:designsystem` / `:core:ui`: Temas, tipografía, paletas M3 y componentes visuales reutilizables.
  - `:core:testing`: Test Doubles / Fakes en memoria (`FakeCameraRepository`, `FakeOrientationSensorPort`, `FakeLocationRepository`, `FakeWatermarkEngine`, `FakeSettingsRepository`, `FakePhotoStorageRepository`, `FakeAnalyticsTracker`, `FakeCrashReporter`, `FakeRemoteConfigRepository`), test rules y dispatchers de prueba.
- **Composition Root (`app/`):**
  - Application class, MainActivity, orquestación de navegación Compose y módulos Koin unificados con resolución por flavor.

## 8. Topología del Proyecto y Convención de Directorios
```text
geonotecam/
├── .agents/skills/                 → Skills del asistente (sdd-workflow, git-conventions, android-*) · copia en .claude/skills/
├── .github/workflows/              → Pipelines CI/CD automatizados
│   ├── ci.yml                      → Integración continua (ktlint, tests unitarios, assembleDev*Debug)
│   ├── release-qa.yml              → Compilación QA firmada y distribución interna
│   ├── release-prod.yml            → Compilación Prod firmada Google Play (AAB)
│   └── release-huawei.yml          → Compilación Prod firmada Huawei AppGallery (APK/AAB)
├── build-logic/                    → Plugins de convención Gradle reutilizables
│   └── convention/
│       ├── android-application
│       ├── android-application-compose
│       ├── android-library
│       ├── android-library-compose
│       ├── android-feature
│       ├── android-koin
│       └── jvm-library
├── gradle/
│   ├── libs.versions.toml          → Catálogo centralizado de versiones y dependencias (Firebase BoM + Huawei HMS)
│   └── wrapper/
├── app/                            → Módulo orquestador y composition root (Koin modules, NavGraph)
├── core/
│   ├── common/                     → AppResult, Dispatchers, extensiones utilitarias
│   ├── designsystem/               → Tema M3, colores, tipografía, formas y tokens visuales
│   ├── ui/                         → Componentes composables transversales
│   ├── model/                      → Entidades, Value Objects y TODOS los Puertos del Dominio (100% JVM puro)
│   ├── telemetry/                  → Adaptadores Telemetría GMS (Firebase) y HMS (Huawei HiAnalytics/AGC)
│   ├── datastore/                  → Adaptador Jetpack DataStore Proto (.proto schemas) -> SettingsRepository
│   ├── location/                   → Adaptadores Ubicación GMS (Fused), HMS (Location Kit) y AOSP (Native)
│   ├── watermark/                  → Adaptador Canvas/Paint sobre Bitmap -> WatermarkEngine
│   ├── storage/                    → Adaptador MediaStore API / EXIF / Fallback -> PhotoStorageRepository
│   ├── camera/                     → Adaptador CameraX y sensores físicos -> CameraRepository, OrientationSensorPort
│   └── testing/                    → Fakes en memoria de todos los puertos, test rules y utilitarios
├── feature/
│   ├── settings/                   → Configuración de la marca de agua, preferencias y remote config defaults
│   ├── camera/                     → Captura, visor en vivo, orientación dinámica y watermark overlay
│   └── gallery/                    → Previsualización inmersiva, ficha de metadatos y eliminación
├── docs/
│   ├── constitution.md             → Principios innegociables y leyes de calidad
│   ├── plan-2.0/                   → Plan GeoNote Cam 2.0: diagnóstico, design system, catálogo F-01..F-44, decisiones, specs 010-018
│   └── PRIVACY_POLICY.md           → Política de privacidad pública y cumplimiento
├── specs/                          → Especificaciones formales SDD (Secuencia Bottom-Up 001 a 009)
├── README.md                       → Documentación completa del proyecto, CI/CD y despliegue
├── AGENTS.md                       → Este archivo de reglas y contexto operativo
├── build.gradle.kts
├── settings.gradle.kts
└── gradle.properties
```

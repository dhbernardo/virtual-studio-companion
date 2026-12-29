# Desglose de Tareas: 007-camera-capture-experience

> **Instrucciones para el Agente:**
> 1. Implementa **una sola tarea a la vez** respetando el orden secuencial de dependencias.
> 2. Aplica **TDD estricto**: redacta primero la prueba que falle (Red) antes de escribir el código de producción (Green).
> 3. Marca con `[x]` el checkbox **únicamente** cuando se cumpla la condición exacta descrita en `Hecho cuando:`.
> 4. **Pausa obligatoria:** Muestra la evidencia de los tests ejecutados y detente para confirmación del usuario antes de iniciar la siguiente tarea.

---

## Fase 1: Configuración de Módulos y Modelos Base (TDD)

- [x] **T01: Incorporación de Modelos de Dominio `CapturedPhoto` y `CameraError` en `:core:model`**  
  *Requisitos cubiertos:* `RF-004`, `RF-008`, Principio 1 (Aislamiento Estricto de Dominio)  
  *Hecho cuando:* Se ejecute `./gradlew :core:model:test` pasando en verde con la prueba `CapturedPhotoTest.kt` validando inmutabilidad, equality y cero dependencias Android.  
  *Archivos afectados:* `core/model/src/main/kotlin/com/oqaris/geonotecam/core/model/CapturedPhoto.kt`, `core/model/src/main/kotlin/com/oqaris/geonotecam/core/model/CameraError.kt`, `core/model/src/test/kotlin/com/oqaris/geonotecam/core/model/CapturedPhotoTest.kt`

- [x] **T02: Configuración del submódulo JVM puro `:feature:camera:domain`**  
  *Requisitos cubiertos:* Principio 1 (Aislamiento Estricto de Dominio), Principio 6 (Koin DSL)  
  *Hecho cuando:* Se ejecute `./gradlew :feature:camera:domain:assemble` compilando exitosamente con el plugin de convención `geonotecam.jvm.library`.  
  *Archivos afectados:* `settings.gradle.kts`, `feature/camera/domain/build.gradle.kts`

---

## Fase 2: Dominio y Casos de Uso de Cámara (TDD Puro)

- [x] **T03: Modelo local `CameraSettings` y cableado de dependencias hacia `:core:model`**  
  *Requisitos cubiertos:* `RF-001`, `RF-002`, `RF-003`, Principio 1 (Puertos y Adaptadores)  
  *Hecho cuando:* Se ejecute `./gradlew :feature:camera:domain:classes` compilando exitosamente con `CameraSettings.kt` y consumiendo los puertos `CameraRepository` y `OrientationSensorPort` desde `:core:model`.  
  *Archivos afectados:* `feature/camera/domain/src/main/kotlin/com/oqaris/geonotecam/feature/camera/domain/model/CameraSettings.kt`

- [x] **T04: Casos de uso de control de hardware de cámara con TDD**  
  *Requisitos cubiertos:* `RF-002`, `RF-003`, `RF-004`, `RF-005`, `RF-008`, Principio 3 (TDD)  
  *Hecho cuando:* Se ejecute `./gradlew :feature:camera:domain:test` pasando en verde con `CapturePhotoUseCaseTest`, `SwitchCameraUseCaseTest`, `SetFlashModeUseCaseTest` y `ObserveOrientationUseCaseTest` usando `FakeCameraRepository` y `FakeOrientationSensorPort` de `:core:testing`.  
  *Archivos afectados:* `feature/camera/domain/src/main/kotlin/com/oqaris/geonotecam/feature/camera/domain/usecase/...`, `feature/camera/domain/src/test/kotlin/...`

- [x] **T05: Implementación del Orquestador `CaptureAndSavePhotoUseCase` con TDD y Koin**  
  *Requisitos cubiertos:* `RF-004`, `RF-006`, Principio 4 (No-Blocking UI), Principio 6 (Koin DSL)  
  *Hecho cuando:* Se ejecute `./gradlew :feature:camera:domain:test` pasando al 100% en verde con `CaptureAndSavePhotoUseCaseTest` validando el flujo completo (captura -> ubicación/fallback -> watermark -> almacenamiento) utilizando los fakes de `:core:testing`.  
  *Archivos afectados:* `feature/camera/domain/src/main/kotlin/com/oqaris/geonotecam/feature/camera/domain/usecase/CaptureAndSavePhotoUseCase.kt`, `feature/camera/domain/src/main/kotlin/com/oqaris/geonotecam/feature/camera/domain/di/CameraDomainModule.kt`, `feature/camera/domain/src/test/kotlin/.../CaptureAndSavePhotoUseCaseTest.kt`

---

## Fase 3: Adaptadores de Infraestructura (`:core:camera`)

- [x] **T06: Configuración del módulo Android Library `:core:camera`**  
  *Requisitos cubiertos:* `RF-001`, Principio 1 (Puertos y Adaptadores)  
  *Hecho cuando:* Se ejecute `./gradlew :core:camera:assembleDebug` compilando exitosamente con dependencias de CameraX y Koin.  
  *Archivos afectados:* `settings.gradle.kts`, `core/camera/build.gradle.kts`, `core/camera/src/main/AndroidManifest.xml`

- [x] **T07: Implementación de `DeviceOrientationSensor`, `CameraRepositoryImpl` y `CameraXManager`**  
  *Requisitos cubiertos:* `RF-001`, `RF-002`, `RF-003`, `RF-004`, `RF-005`, `RF-008`  
  *Hecho cuando:* Se ejecute `./gradlew :core:camera:testDebugUnitTest` pasando en verde con pruebas unitarias para `DeviceOrientationSensor` y el módulo Koin `CameraModule.kt`.  
  *Archivos afectados:* `core/camera/src/main/kotlin/com/oqaris/geonotecam/core/camera/CameraXManager.kt`, `core/camera/src/main/kotlin/com/oqaris/geonotecam/core/camera/CameraRepositoryImpl.kt`, `core/camera/src/main/kotlin/com/oqaris/geonotecam/core/camera/DeviceOrientationSensor.kt`, `core/camera/src/main/kotlin/com/oqaris/geonotecam/core/camera/di/CameraModule.kt`, `core/camera/src/test/kotlin/...`

---

## Fase 4: Presentación y UI con Jetpack Compose (`:feature:camera:presentation`)

- [x] **T08: Configuración del módulo Android Feature `:feature:camera:presentation`**  
  *Requisitos cubiertos:* Principio 1 (Clean Architecture), `geonotecam.android.feature`  
  *Hecho cuando:* Se ejecute `./gradlew :feature:camera:presentation:assembleDebug` compilando con Compose y Koin.  
  *Archivos afectados:* `settings.gradle.kts`, `feature/camera/presentation/build.gradle.kts`

- [x] **T09: Implementación de `CameraViewModel` y `CameraUiState` con TDD (Turbine)**  
  *Requisitos cubiertos:* `RF-001` a `RF-008`, Principio 3 (TDD)  
  *Hecho cuando:* Se ejecute `./gradlew :feature:camera:presentation:testDebugUnitTest` pasando al 100% en verde con `CameraViewModelTest.kt` validando captura, rotación animada de controles y estados de permisos.  
  *Archivos afectados:* `feature/camera/presentation/src/main/kotlin/com/oqaris/geonotecam/feature/camera/presentation/CameraUiState.kt`, `feature/camera/presentation/src/main/kotlin/com/oqaris/geonotecam/feature/camera/presentation/CameraViewModel.kt`, `feature/camera/presentation/src/main/kotlin/com/oqaris/geonotecam/feature/camera/presentation/di/CameraPresentationModule.kt`, `feature/camera/presentation/src/test/kotlin/.../CameraViewModelTest.kt`

- [x] **T10: Implementación de Composables (`CameraScreen`, `CameraControls`, `WatermarkOverlayPreview`, `CameraPermissionDialogs`, `CameraViewfinder`)**  
  *Requisitos cubiertos:* `RF-001`, `RF-005`, `RF-006`, `RF-007`, Principio 5 (Cero Strings Quemados), Principio 7 (Rotación Dinámica sin Recreación)  
  *Hecho cuando:* Se ejecute `./gradlew :feature:camera:presentation:assembleDebug` y `./gradlew ktlintCheck` sin errores de compilación ni de estilo.  
  *Archivos afectados:* `feature/camera/presentation/src/main/kotlin/com/oqaris/geonotecam/feature/camera/presentation/components/...`, `feature/camera/presentation/src/main/kotlin/com/oqaris/geonotecam/feature/camera/presentation/CameraScreen.kt`

---

## Fase 5: Integración en `:app`, Verificación y Cierre

- [x] **T11: Integración de `CameraScreen` y Módulos Koin en `:app` (`MainActivity` y `AppModule`)**  
  *Requisitos cubiertos:* `RF-001` a `RF-008`, Principio 6 (Koin DSL)  
  *Hecho cuando:* Se ejecute `./gradlew :app:assembleDevDebug` generando el APK con la pantalla de cámara integrada y `./gradlew :app:testDevDebugUnitTest` pase en verde.  
  *Archivos afectados:* `app/build.gradle.kts`, `app/src/main/kotlin/com/oqaris/geonotecam/app/MainActivity.kt`, `app/src/main/kotlin/com/oqaris/geonotecam/app/di/AppModule.kt`

- [x] **T12: Auditoría Integral de Build, Suite de Pruebas Unitarias, `ktlintCheck` y Validación SDD**  
  *Requisitos cubiertos:* Todos los `RF-001` a `RF-008`, Principios 1 al 9 de la Constitución  
  *Hecho cuando:* Se ejecute `./gradlew testDevDebugUnitTest` pasando en verde en todos los módulos, `./gradlew ktlintCheck` pase limpio y `python .agents/skills/sdd-workflow/scripts/validate_sdd.py` reporte el 100% de tareas completadas.  
  *Archivos afectados:* Todo el proyecto

---

## Fase 6: Observabilidad Integral y Telemetría de Cámara

- [x] **T13: Inyección de `CrashReporter` en `CaptureAndSavePhotoUseCase` y cobertura TDD de reporte de fallos y logs de degradación**  
  *Requisitos cubiertos:* `RF-008`, `RF-009`, Principio 10 (Observabilidad Desacoplada y Reporte Obligatorio de Fallos)  
  *Hecho cuando:* `CaptureAndSavePhotoUseCase` inyecte `CrashReporter`, reporte con `recordException` los fallos en etapas de captura, watermark y storage, reporte con `log` las degradaciones (GPS ausente o fallback privado), y `./gradlew :feature:camera:domain:test` pase al 100% en verde con nuevas pruebas unitarias en `CaptureAndSavePhotoUseCaseTest.kt`.  
  *Archivos afectados:* `feature/camera/domain/src/main/kotlin/com/oqaris/geonotecam/feature/camera/domain/usecase/CaptureAndSavePhotoUseCase.kt`, `feature/camera/domain/src/main/kotlin/com/oqaris/geonotecam/feature/camera/domain/di/CameraDomainModule.kt`, `feature/camera/domain/src/test/kotlin/com/oqaris/geonotecam/feature/camera/domain/CaptureAndSavePhotoUseCaseTest.kt`

- [x] **T14: Inyección de `AnalyticsTracker` y `CrashReporter` en `CameraViewModel` y cobertura TDD de telemetría de UI**  
  *Requisitos cubiertos:* `RF-002`, `RF-003`, `RF-009`, Principio 10 (Observabilidad Desacoplada y Registro de Pantallas)  
  *Hecho cuando:* `CameraViewModel` inyecte `AnalyticsTracker` y `CrashReporter`, registre `trackScreenView("camera")` al inicializarse, registre eventos de presentación al cambiar de lente (`camera_switched`) y modo de flash (`flash_mode_changed`), reporte errores no fatales a `CrashReporter`, y `./gradlew :feature:camera:presentation:testDebugUnitTest ktlintCheck` pase al 100% en verde.  
  *Archivos afectados:* `feature/camera/presentation/src/main/kotlin/com/oqaris/geonotecam/feature/camera/presentation/CameraViewModel.kt`, `feature/camera/presentation/src/main/kotlin/com/oqaris/geonotecam/feature/camera/presentation/di/CameraPresentationModule.kt`, `feature/camera/presentation/src/test/kotlin/com/oqaris/geonotecam/feature/camera/presentation/CameraViewModelTest.kt`

---

## Fase 7: Refactorización Integral de Cámara (Fidelidad de Watermark Rotado, Metadatos en Vivo, Zoom, Permisos y Resiliencia)

- [x] **T15: Soporte de Zoom, rotación de sensor `targetRotation` y estabilidad de enlace en `:core:camera` (`CameraXManager`)**  
  *Requisitos cubiertos:* `RF-001`, `RF-003`, `RF-004`, `RF-005`, `RF-012`, Principio 4 (Resiliencia)  
  *Hecho cuando:* `CameraXManager` implemente `setZoomRatio`, `setLinearZoom`, actualice `imageCapture.targetRotation` dinámicamente con la orientación física, evite re-enlaces redundantes que destruyan el estado de flash/lente, y `./gradlew :core:camera:testDebugUnitTest` pase en verde.  
  *Archivos afectados:* `core/camera/src/main/kotlin/com/oqaris/geonotecam/core/camera/CameraXManager.kt`, `core/camera/src/test/kotlin/...`

- [x] **T16: Corrección del ciclo de vida en `CameraViewfinder` y gesto de zoom**  
  *Requisitos cubiertos:* `RF-001`, `RF-012`, Principio 7 (Rendimiento de UI y Gestión de Ciclo de Vida)  
  *Hecho cuando:* `CameraViewfinder` enlace `cameraXManager.bindToLifecycle` únicamente en el montaje inicial del `PreviewView` (eliminando el re-enlace del `update` de Compose) e incorpore detección de gestos de pellizco con `detectTransformGestures` despachando el cambio de zoom.  
  *Archivos afectados:* `feature/camera/presentation/src/main/kotlin/com/oqaris/geonotecam/feature/camera/presentation/components/CameraViewfinder.kt`

- [x] **T17: Metadatos de ubicación en tiempo real, zoom y screen flash en `CameraViewModel` y `CameraUiState` (TDD)**  
  *Requisitos cubiertos:* `RF-011`, `RF-012`, `RF-013`, `RF-014`, Principio 3 (TDD)  
  *Hecho cuando:* `CameraViewModel` inyecte `LocationRepository`, observe coordenadas en tiempo real y resuelva dirección con debounce/caché, gestione zoom (ratio actual y presets 1x/2x), controle `showScreenFlash` para la lente frontal, y `./gradlew :feature:camera:presentation:testDebugUnitTest` pase al 100% con pruebas en `CameraViewModelTest.kt`.  
  *Archivos afectados:* `feature/camera/presentation/src/main/kotlin/com/oqaris/geonotecam/feature/camera/presentation/CameraUiState.kt`, `feature/camera/presentation/src/main/kotlin/com/oqaris/geonotecam/feature/camera/presentation/CameraViewModel.kt`, `feature/camera/presentation/src/main/kotlin/com/oqaris/geonotecam/feature/camera/presentation/di/CameraPresentationModule.kt`, `feature/camera/presentation/src/test/kotlin/.../CameraViewModelTest.kt`

- [x] **T18: Watermark rotado dinámico (`rotateLayout`), posicionamiento matemático y metadatos en vivo en `WatermarkOverlayPreview`**  
  *Requisitos cubiertos:* `RF-010`, `RF-011`, Principio 5 (Cero Strings Quemados), Principio 7 (Rotación Dinámica sin Recreación)  
  *Hecho cuando:* `WatermarkOverlayPreview` rote el texto y la caja de acuerdo a la orientación física, posicione el watermark en la esquina visual perceptual (`resolveScreenAlignment`), aplique `rotateLayout` para evitar recorte en los bordes, renderice todos los campos activos en tiempo real (fecha/hora, dirección, coordenadas, altitud, nota) y oculte el contenedor si ningún campo está encendido.  
  *Archivos afectados:* `feature/camera/presentation/src/main/kotlin/com/oqaris/geonotecam/feature/camera/presentation/components/WatermarkOverlayPreview.kt`, `feature/camera/presentation/src/main/kotlin/com/oqaris/geonotecam/feature/camera/presentation/util/WatermarkLayoutMath.kt`

- [x] **T19: Gestión de permisos duales (Cámara + Ubicación) y ciclo de vida en `onResume` en `CameraScreen`**  
  *Requisitos cubiertos:* `RF-013`, Principio 7 (Permisos Contextuales)  
  *Hecho cuando:* `CameraScreen` solicite `CAMERA` y `ACCESS_FINE_LOCATION`/`ACCESS_COARSE_LOCATION` de forma unificada, y al regresar de la configuración del sistema en `ON_RESUME`, verifique si los permisos fueron concedidos para descartar automáticamente el diálogo permanente.  
  *Archivos afectados:* `feature/camera/presentation/src/main/kotlin/com/oqaris/geonotecam/feature/camera/presentation/CameraScreen.kt`

- [x] **T20: Controles visuales de zoom (1x, 2x), badge indicador, screen flash y recursos strings bilingües**  
  *Requisitos cubiertos:* `RF-012`, `RF-014`, Principio 5 (Cero Strings Quemados)  
  *Hecho cuando:* `CameraControls` incorpore botones de zoom rápido (1x, 2x) que roten con la orientación física, badge flotante con ratio de zoom temporal, y `ScreenFlashOverlay` se active al capturar con frontal y flash activo, con strings en `values/` y `values-en/`.  
  *Archivos afectados:* `feature/camera/presentation/src/main/kotlin/com/oqaris/geonotecam/feature/camera/presentation/components/CameraControls.kt`, `feature/camera/presentation/src/main/res/values/strings.xml`, `feature/camera/presentation/src/main/res/values-en/strings.xml`

- [x] **T21: Verificación completa de suite de pruebas unitarias (`testDebugUnitTest`) y linter (`ktlintCheck`)**  
  *Requisitos cubiertos:* Todos los `RF-001` a `RF-014`, Principios 1 al 10 de la Constitución  
  *Hecho cuando:* Se ejecute `./gradlew testDebugUnitTest` pasando en verde en todos los módulos y `./gradlew ktlintCheck` pase limpio sin advertencias de formato.  
  *Archivos afectados:* Todo el proyecto

---

## Fase 8: Sincronización Estricta de Hardware (Flash & Lentes) y Gestión de GPS Apagado

- [x] **T22: Contrato y Adaptador `isLocationServicesEnabled()` en `:core:model`, `:core:location` y `:core:testing`**  
  *Requisitos cubiertos:* `RF-015`, Principio 1 (Clean Architecture), Principio 3 (TDD)  
  *Hecho cuando:* `LocationRepository` exponga `fun isLocationServicesEnabled(): Boolean`, `LocationRepositoryImpl` consulte `LocationManagerCompat.isLocationEnabled`, `FakeLocationRepository` soporte simular el estado de GPS, y `./gradlew :core:location:testDebugUnitTest :core:testing:test` pase en verde.  
  *Archivos afectados:* `core/model/src/main/kotlin/com/oqaris/geonotecam/core/model/repository/LocationRepository.kt`, `core/location/src/main/kotlin/com/oqaris/geonotecam/core/location/repository/LocationRepositoryImpl.kt`, `core/location/src/main/kotlin/com/oqaris/geonotecam/core/location/datasource/FusedLocationDataSource.kt`, `core/testing/src/main/kotlin/com/oqaris/geonotecam/core/testing/fakes/FakeLocationRepository.kt`, `core/location/src/test/...`

- [x] **T23: Corrección del ciclo de Lente y Flash en `CameraViewModel` con pruebas bidireccionales Hardware/UI (TDD)**  
  *Requisitos cubiertos:* `RF-002`, `RF-003`, `RF-014`, `RF-016`, Principio 3 (TDD)  
  *Hecho cuando:* `CameraViewModel.onSwitchLens()` y `onToggleFlash()` envíen el estado actual al caso de uso correspondiente y actualicen la UI únicamente con `result.data`, eliminando el doble salto; en `CameraViewModelTest.kt` se verifique que `uiState.lensFacing == fakeCameraRepository.currentLens` y `uiState.flashMode == fakeCameraRepository.currentFlash` en cada transición; y `./gradlew :feature:camera:presentation:testDebugUnitTest` pase al 100% en verde.  
  *Archivos afectados:* `feature/camera/presentation/src/main/kotlin/com/oqaris/geonotecam/feature/camera/presentation/CameraViewModel.kt`, `feature/camera/presentation/src/test/kotlin/com/oqaris/geonotecam/feature/camera/presentation/CameraViewModelTest.kt`

- [x] **T24: Detección y ciclo de vida de GPS apagado en `CameraViewModel` y `CameraUiState` (TDD)**  
  *Requisitos cubiertos:* `RF-015`, Principio 3 (TDD)  
  *Hecho cuando:* `CameraUiState` incorpore `isGpsDisabledDialogVisible: Boolean`, `CameraViewModel` active el diálogo al verificar permisos si la marca de agua requiere ubicación y el GPS del dispositivo está apagado, proporcione `onDismissGpsDialog()`, `checkGpsStatus()` para `ON_RESUME`, y `CameraViewModelTest.kt` cubra el 100% de los casos de GPS habilitado/deshabilitado.  
  *Archivos afectados:* `feature/camera/presentation/src/main/kotlin/com/oqaris/geonotecam/feature/camera/presentation/CameraUiState.kt`, `feature/camera/presentation/src/main/kotlin/com/oqaris/geonotecam/feature/camera/presentation/CameraViewModel.kt`, `feature/camera/presentation/src/test/kotlin/com/oqaris/geonotecam/feature/camera/presentation/CameraViewModelTest.kt`

- [x] **T25: Composable `GpsDisabledDialog`, acción hacia `ACTION_LOCATION_SOURCE_SETTINGS` y `ON_RESUME` en `CameraScreen`**  
  *Requisitos cubiertos:* `RF-015`, Principio 5 (Cero Strings Quemados), Principio 7 (Permisos y Resiliencia)  
  *Hecho cuando:* Se cree `GpsDisabledDialog.kt` con opciones "Activar ubicación" y "Continuar sin GPS", `CameraScreen` lo renderice reactivamente ante `isGpsDisabledDialogVisible`, `ON_RESUME` detecte automáticamente si el GPS fue encendido para descartar el diálogo y comenzar a emitir coordenadas, y se definan los textos bilingües en `values/strings.xml` y `values-en/strings.xml`.  
  *Archivos afectados:* `feature/camera/presentation/src/main/kotlin/com/oqaris/geonotecam/feature/camera/presentation/CameraScreen.kt`, `feature/camera/presentation/src/main/kotlin/com/oqaris/geonotecam/feature/camera/presentation/components/GpsDisabledDialog.kt`, `feature/camera/presentation/src/main/res/values/strings.xml`, `feature/camera/presentation/src/main/res/values-en/strings.xml`

- [x] **T26: Verificación completa de suite de pruebas unitarias (`testDebugUnitTest`) y linter (`ktlintCheck`)**  
  *Requisitos cubiertos:* Todos los `RF-001` a `RF-016`, Principios 1 al 10 de la Constitución  
  *Hecho cuando:* Se ejecute `./gradlew testDebugUnitTest` pasando en verde en todos los módulos y `./gradlew ktlintCheck` pase limpio sin advertencias de formato.  
  *Archivos afectados:* Todo el proyecto

- [x] **T27: Optimización contextual en `CaptureAndSavePhotoUseCase` y `CameraViewModel` para captura instantánea (WYSIWYG)**  
  *Requisitos cubiertos:* `RF-017`, Principio 3 (TDD), Principio 4 (Rendimiento)  
  *Hecho cuando:* `CaptureAndSavePhotoUseCase` acepte `cachedCoordinates` y `cachedAddress` opcionales, los reutilice directamente sin solicitar nuevos fixes GPS ni llamadas de red bloqueantes al geocodificador, `CameraViewModel` suministre `liveCoordinates` y `liveAddress` al disparar, `CaptureAndSavePhotoUseCaseTest` y `CameraViewModelTest` validen la omisión de llamadas redundantes, y `./gradlew :feature:camera:domain:test :feature:camera:presentation:testDebugUnitTest` pase al 100% en verde.  
  *Archivos afectados:* `feature/camera/domain/src/main/kotlin/com/oqaris/geonotecam/feature/camera/domain/usecase/CaptureAndSavePhotoUseCase.kt`, `feature/camera/domain/src/test/kotlin/com/oqaris/geonotecam/feature/camera/domain/CaptureAndSavePhotoUseCaseTest.kt`, `feature/camera/presentation/src/main/kotlin/com/oqaris/geonotecam/feature/camera/presentation/CameraViewModel.kt`, `feature/camera/presentation/src/test/kotlin/com/oqaris/geonotecam/feature/camera/presentation/CameraViewModelTest.kt`

- [x] **T28: Corrección canónica de Target Rotation en `CameraRepositoryImpl` y evento efímero de Snackbar en `CameraViewModel`**  
  *Requisitos cubiertos:* `RF-018`, Principio 3 (TDD), Principio 4 (Resiliencia)  
  *Hecho cuando:* `CameraRepositoryImpl.setTargetRotation()` mapee `LANDSCAPE_90` a `Surface.ROTATION_270` y `LANDSCAPE_270` a `Surface.ROTATION_90`, `CameraRepositoryImplTest` verifique el mapeo canónico, `CameraUiState` y `CameraViewModel` gestionen `showPhotoSavedSnackbar` con consumo inmediato vía `onPhotoSavedSnackbarShown()` manteniendo `lastSavedPhoto` para la miniatura, `CameraScreen` consuma el evento efímero, y `./gradlew :core:camera:testDebugUnitTest :feature:camera:presentation:testDebugUnitTest ktlintCheck` pase al 100% en verde.  
  *Archivos afectados:* `core/camera/src/main/kotlin/com/oqaris/geonotecam/core/camera/CameraRepositoryImpl.kt`, `core/camera/src/test/kotlin/com/oqaris/geonotecam/core/camera/CameraRepositoryImplTest.kt`, `feature/camera/presentation/src/main/kotlin/com/oqaris/geonotecam/feature/camera/presentation/CameraUiState.kt`, `feature/camera/presentation/src/main/kotlin/com/oqaris/geonotecam/feature/camera/presentation/CameraViewModel.kt`, `feature/camera/presentation/src/main/kotlin/com/oqaris/geonotecam/feature/camera/presentation/CameraScreen.kt`, `feature/camera/presentation/src/test/kotlin/com/oqaris/geonotecam/feature/camera/presentation/CameraViewModelTest.kt`




# Tareas 014: Ayudas de composición y disparo

> **Estado:** Aprobado
> **Plan:** [plan.md](plan.md) · **Especificación:** [spec.md](spec.md)

## Fase 1: Dominio puro

- [x] **T01** Inclinación y nivel
  - Requisitos: RF-003
  - Archivos: `core/model/src/main/kotlin/com/oqaris/geonotecam/core/model/Tilt.kt`, `core/model/src/test/kotlin/com/oqaris/geonotecam/core/model/TiltTest.kt`
  - Hecho cuando: las pruebas cubren roll desde gravedad en vertical, horizontal y 45°, tolerancia de 1° y teléfono plano.

- [x] **T02** Guías de composición
  - Requisitos: RF-002
  - Archivos: `feature/camera/domain/src/main/kotlin/com/oqaris/geonotecam/feature/camera/domain/model/CompositionGuides.kt`, `feature/camera/domain/src/test/kotlin/com/oqaris/geonotecam/feature/camera/domain/CompositionGuidesTest.kt`
  - Hecho cuando: cada modo produce las líneas esperadas en coordenadas normalizadas.

- [x] **T03** Puertos ampliados, espejo y caso de uso de inclinación
  - Requisitos: RF-003, RF-011, RF-013
  - Archivos: `core/model/.../repository/DeviceSensorPort.kt`, `core/model/.../repository/CameraRepository.kt`, `core/model/.../CapturedPhoto.kt`, `core/model/.../RenderOptions.kt`, `core/testing/.../fakes/FakeDeviceSensorPort.kt`, `core/testing/.../fakes/FakeCameraRepository.kt`, `feature/camera/domain/.../usecase/ObserveTiltUseCase.kt`, `feature/camera/domain/.../usecase/CaptureAndSavePhotoUseCase.kt`, `feature/camera/domain/.../di/CameraDomainModule.kt`, `feature/camera/domain/src/test/kotlin/com/oqaris/geonotecam/feature/camera/domain/CaptureAndSavePhotoUseCaseTest.kt`
  - Hecho cuando: el caso de uso pide espejo solo con cámara frontal y opción activa, y las pruebas pasan.

## Fase 2: Adaptadores

- [x] **T04** Sensor de inclinación, sonido de obturador y espejo en el motor
  - Requisitos: RF-004, RF-005, RF-011, RF-012, RF-013
  - Archivos: `core/camera/.../DeviceSensorAdapter.kt`, `core/camera/.../ShutterSoundPlayer.kt`, `core/camera/.../CameraXManager.kt`, `core/camera/.../CameraRepositoryImpl.kt`, `core/camera/.../di/CameraModule.kt`, `core/camera/src/test/kotlin/com/oqaris/geonotecam/core/camera/DeviceSensorAdapterTest.kt`, `core/camera/src/test/kotlin/com/oqaris/geonotecam/core/camera/ShutterSoundPolicyTest.kt`, `core/watermark/.../engine/BitmapDecoder.kt`, `core/watermark/.../engine/DefaultWatermarkEngine.kt`, `core/watermark/src/test/kotlin/com/oqaris/geonotecam/core/watermark/DefaultWatermarkEngineTest.kt`
  - Hecho cuando: las pruebas del adaptador de sensores, de la política de sonido y del espejo en el motor pasan.

## Fase 3: Presentación y app

- [x] **T05** Despachador de volumen
  - Requisitos: RF-008, RF-009
  - Archivos: `feature/camera/presentation/.../input/VolumeShutterDispatcher.kt`, `feature/camera/presentation/src/test/kotlin/com/oqaris/geonotecam/feature/camera/presentation/VolumeShutterDispatcherTest.kt`, `feature/camera/presentation/.../di/CameraPresentationModule.kt`
  - Hecho cuando: la prueba cubre activo, inactivo y repetición de tecla.

- [x] **T06** ViewModel: cuadrícula, nivel, temporizador, volumen, háptica, sonido y analítica
  - Requisitos: RF-001, RF-004, RF-006, RF-007, RF-008, RF-010, RF-011, RF-014
  - Archivos: `feature/camera/presentation/.../CameraUiState.kt`, `feature/camera/presentation/.../CameraViewModel.kt`, `feature/camera/presentation/.../telemetry/CameraAnalytics.kt`, `feature/camera/presentation/src/test/kotlin/com/oqaris/geonotecam/feature/camera/presentation/CameraViewModelTest.kt`
  - Hecho cuando: las pruebas del ViewModel cubren cada requisito listado.

- [x] **T07** Overlays, botones, háptica y teclas de volumen en la app
  - Requisitos: RF-002, RF-003, RF-005, RF-006, RF-008, RF-010
  - Archivos: `feature/camera/presentation/.../components/CompositionGridOverlay.kt`, `feature/camera/presentation/.../components/LevelOverlay.kt`, `feature/camera/presentation/.../components/CountdownOverlay.kt`, `feature/camera/presentation/.../components/CameraControls.kt`, `feature/camera/presentation/.../CameraScreen.kt`, `feature/camera/presentation/src/main/res/values/strings.xml`, `feature/camera/presentation/src/main/res/values-en/strings.xml`, `app/src/main/kotlin/com/oqaris/geonotecam/app/MainActivity.kt`
  - Hecho cuando: el código Compose y `MainActivity` compilan, la suite JVM y `ktlintCheck` están en verde.

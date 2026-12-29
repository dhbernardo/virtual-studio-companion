# Tareas 012: Relación de aspecto fiel (WYSIWYG), resolución real y vista previa de marca fiel

> **Estado:** Aprobado
> **Plan:** [plan.md](plan.md) · **Especificación:** [spec.md](spec.md)

## Fase 1: Modelos y layout puro

- [x] **T01** Modelos `PixelRect`, `RenderOptions` y campos nuevos de fotos
  - Requisitos: RF-002, RF-008, RF-009
  - Archivos: `core/model/.../PixelRect.kt`, `core/model/.../RenderOptions.kt`, `core/model/.../CapturedPhoto.kt`, `core/model/.../WatermarkedPhoto.kt`, `core/model/.../SavedPhoto.kt`, `core/model/src/test/kotlin/com/oqaris/geonotecam/core/model/PixelRectTest.kt`
  - Hecho cuando: `PixelRectTest` cubre tamaño y acotado, y las pruebas de inmutabilidad existentes siguen pasando.

- [x] **T02** Constructor de líneas puro
  - Requisitos: RF-011
  - Archivos: `core/model/.../watermark/WatermarkTextBuilder.kt`, `core/model/src/test/kotlin/com/oqaris/geonotecam/core/model/watermark/WatermarkTextBuilderTest.kt`, `core/watermark/.../renderer/TextLayoutHelper.kt`
  - Hecho cuando: `TextLayoutHelper` delega en el builder y sus pruebas existentes siguen en verde.

- [x] **T03** Calculador de layout de la marca
  - Requisitos: RF-011, RF-012
  - Archivos: `core/model/.../watermark/WatermarkLayoutSpec.kt`, `core/model/src/test/kotlin/com/oqaris/geonotecam/core/model/watermark/WatermarkLayoutCalculatorTest.kt`
  - Hecho cuando: la prueba demuestra igual fracción de tarjeta (±2 %) en 1080×1440 y 3000×4000, las cuatro esquinas y el intercambio de dimensiones a 90°/270°.

## Fase 2: Puertos y motor

- [x] **T04** Puertos de cámara y motor ampliados con sus fakes
  - Requisitos: RF-001, RF-007, RF-008
  - Archivos: `core/model/.../repository/CameraRepository.kt`, `core/model/.../repository/WatermarkEngine.kt`, `core/testing/.../fakes/FakeCameraRepository.kt`, `core/testing/.../fakes/FakeWatermarkEngine.kt`
  - Hecho cuando: los fakes registran relación, resolución y opciones, y `:core:testing` pasa.

- [x] **T05** Presupuesto de memoria
  - Requisitos: RF-007, RF-009
  - Archivos: `core/watermark/.../engine/MemoryBudget.kt`, `core/watermark/src/test/kotlin/com/oqaris/geonotecam/core/watermark/MemoryBudgetTest.kt`
  - Hecho cuando: la prueba verifica muestra 1 con memoria amplia, 2 con la mitad necesaria y 1 con memoria desconocida.

- [x] **T06** Motor con recorte por región, memoria y calidad
  - Requisitos: RF-002, RF-007, RF-008, RF-009, RF-010
  - Archivos: `core/watermark/.../engine/BitmapDecoder.kt`, `core/watermark/.../engine/DefaultWatermarkEngine.kt`, `core/watermark/.../renderer/CanvasWatermarkRenderer.kt`, `core/watermark/.../di/WatermarkModule.kt`, `core/watermark/src/test/kotlin/com/oqaris/geonotecam/core/watermark/DefaultWatermarkEngineTest.kt`
  - Hecho cuando: las pruebas cubren región, calidad de las opciones, reducción con aviso, resolución completa sin tope y error de memoria.

## Fase 3: Cámara (adaptador y caso de uso)

- [x] **T07** Calculador de ViewPort y resolución
  - Requisitos: RF-002, RF-003, RF-007
  - Archivos: `core/camera/.../ViewPortCalculator.kt`, `core/camera/src/test/kotlin/com/oqaris/geonotecam/core/camera/ViewPortCalculatorTest.kt`
  - Hecho cuando: la prueba cubre las cuatro relaciones, Full con y sin medida y los tamaños límite por calidad.

- [x] **T08** CameraX con UseCaseGroup, ViewPort y cropRect
  - Requisitos: RF-001, RF-002, RF-003, RF-006, RF-007
  - Archivos: `core/camera/.../CameraXManager.kt`, `core/camera/.../CameraRepositoryImpl.kt`, `core/camera/src/test/kotlin/com/oqaris/geonotecam/core/camera/CameraRepositoryImplTest.kt`
  - Hecho cuando: el repositorio delega relación y resolución en el gestor y las pruebas del adaptador pasan.

- [x] **T09** Caso de uso con calidad JPEG y aviso de reducción
  - Requisitos: RF-008, RF-009
  - Archivos: `feature/camera/domain/.../usecase/CaptureAndSavePhotoUseCase.kt`, `feature/camera/domain/.../di/CameraDomainModule.kt`, `feature/camera/domain/src/test/kotlin/com/oqaris/geonotecam/feature/camera/domain/CaptureAndSavePhotoUseCaseTest.kt`
  - Hecho cuando: las pruebas verifican la calidad leída de preferencias y `wasDownscaled` con su `CrashReporter.log`.

## Fase 4: Presentación

- [x] **T10** ViewModel: relación, resolución, aviso único y analítica
  - Requisitos: RF-001, RF-004, RF-005, RF-006, RF-009, RF-013
  - Archivos: `feature/camera/presentation/.../CameraUiState.kt`, `feature/camera/presentation/.../CameraViewModel.kt`, `feature/camera/presentation/.../telemetry/CameraAnalytics.kt`, `feature/camera/presentation/src/test/kotlin/com/oqaris/geonotecam/feature/camera/presentation/CameraViewModelTest.kt`
  - Hecho cuando: las pruebas del ViewModel cubren selección, arranque con relación guardada, fallo con restauración, aviso único y evento.

- [x] **T11** Overlay fiel en el sistema de diseño
  - Requisitos: RF-011, RF-012
  - Archivos: `core/designsystem/.../component/watermark/WatermarkSpecOverlay.kt`
  - Hecho cuando: el overlay dibuja la spec del calculador con `TextMeasurer`, gira con la orientación y tiene vista previa.

- [x] **T12** Visor letterbox, selector y pantalla
  - Requisitos: RF-001, RF-003, RF-005, RF-011, RF-012
  - Archivos: `feature/camera/presentation/.../components/CameraViewfinder.kt`, `feature/camera/presentation/.../components/AspectRatioSelector.kt`, `feature/camera/presentation/.../CameraScreen.kt`, `feature/camera/presentation/.../util/WatermarkLayoutMath.kt`, `feature/camera/presentation/src/main/res/values/strings.xml`, `feature/camera/presentation/src/main/res/values-en/strings.xml`, `app/src/main/AndroidManifest.xml`
  - Hecho cuando: el visor y el overlay comparten el contenedor con la proporción del modo, el selector muestra el aviso de recorte, la suite JVM y `ktlintCheck` están en verde y el código Compose compila.

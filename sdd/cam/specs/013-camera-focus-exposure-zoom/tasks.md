# Tareas 013: Enfoque táctil, exposición y dial de zoom

> **Estado:** Aprobado
> **Plan:** [plan.md](plan.md) · **Especificación:** [spec.md](spec.md)

## Fase 1: Dominio

- [x] **T01** Modelos de estado de cámara
  - Requisitos: RF-005, RF-007, RF-009
  - Archivos: `core/model/src/main/kotlin/com/oqaris/geonotecam/core/model/CameraControlState.kt`, `core/model/src/test/kotlin/com/oqaris/geonotecam/core/model/CameraControlStateTest.kt`
  - Hecho cuando: las pruebas cubren la tabla de accesos de RF-009, el EV en pasos de 1/6 y el rango vacío.

- [x] **T02** Puerto de cámara ampliado y fake
  - Requisitos: RF-001, RF-003, RF-005, RF-008
  - Archivos: `core/model/.../repository/CameraRepository.kt`, `core/testing/.../fakes/FakeCameraRepository.kt`
  - Hecho cuando: el fake registra enfoques, bloqueo y exposición y emite estados configurables.

## Fase 2: Adaptador

- [x] **T03** Enfoque, exposición y estados en CameraX
  - Requisitos: RF-001, RF-002, RF-003, RF-004, RF-005, RF-008
  - Archivos: `core/camera/.../CameraXManager.kt`, `core/camera/.../CameraRepositoryImpl.kt`, `core/camera/src/test/kotlin/com/oqaris/geonotecam/core/camera/CameraRepositoryImplTest.kt`
  - Hecho cuando: el repositorio delega en el gestor y sus pruebas pasan.

## Fase 3: Presentación

- [x] **T04** ViewModel: enfoque, bloqueo, exposición, zoom real y analítica
  - Requisitos: RF-001, RF-002, RF-003, RF-004, RF-005, RF-006, RF-008, RF-010, RF-011
  - Archivos: `feature/camera/presentation/.../CameraUiState.kt`, `feature/camera/presentation/.../CameraViewModel.kt`, `feature/camera/presentation/.../telemetry/CameraAnalytics.kt`, `feature/camera/presentation/src/test/kotlin/com/oqaris/geonotecam/feature/camera/presentation/CameraViewModelTest.kt`
  - Hecho cuando: las pruebas del ViewModel cubren cada requisito listado.

- [x] **T05** Gestos, anillo, deslizador EV y dial de zoom
  - Requisitos: RF-001, RF-003, RF-005, RF-007, RF-009, RF-010
  - Archivos: `feature/camera/presentation/.../components/CameraViewfinder.kt`, `feature/camera/presentation/.../components/FocusExposureOverlay.kt`, `feature/camera/presentation/.../components/CameraControls.kt`, `feature/camera/presentation/.../CameraScreen.kt`, `feature/camera/presentation/src/main/res/values/strings.xml`, `feature/camera/presentation/src/main/res/values-en/strings.xml`
  - Hecho cuando: el código Compose compila, la suite JVM y `ktlintCheck` están en verde y los textos existen en ES y EN.

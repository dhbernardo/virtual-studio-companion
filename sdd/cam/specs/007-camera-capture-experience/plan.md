# Plan Técnico: 007-camera-capture-experience

## 1. Arquitectura y Árbol de Componentes

La funcionalidad sigue estrictamente la arquitectura hexagonal de **Puertos y Adaptadores (Clean Architecture)** descrita en la [Constitución](../../docs/constitution.md) y en [AGENTS.md](../../AGENTS.md). 

El dominio se aísla como un módulo JVM puro (`:feature:camera:domain`), la infraestructura de hardware se encapsula en `:core:camera` implementando los puertos, y la presentación Compose reside en `:feature:camera:presentation`:

```text
geonotecam/
├── core/
│   ├── model/src/main/kotlin/com/oqaris/geonotecam/core/model/
│   │   ├── CapturedPhoto.kt                          [DTO inmutable de imagen en memoria]
│   │   └── CameraError.kt                            [Jerarquía sellada de errores tipados]
│   ├── camera/                                       [:core:camera - Adaptador CameraX y Sensores]
│   │   ├── build.gradle.kts
│   │   └── src/
│   │       ├── main/kotlin/com/oqaris/geonotecam/core/camera/
│   │       │   ├── CameraXManager.kt                 [Manejador de ProcessCameraProvider y PreviewView]
│   │       │   ├── CameraRepositoryImpl.kt           [Implementación de CameraRepository con ImageCapture]
│   │       │   ├── DeviceOrientationSensor.kt        [Adaptador de OrientationEventListener nativo]
│   │       │   └── di/CameraModule.kt                [Módulo Koin DSL para :core:camera]
│   │       └── test/kotlin/com/oqaris/geonotecam/core/camera/
│   │           └── CameraRepositoryImplTest.kt
│   └── testing/src/main/kotlin/com/oqaris/geonotecam/core/testing/
│       └── fakes/
│           ├── FakeCameraRepository.kt               [Fake en memoria para pruebas sin hardware]
│           └── FakeOrientationSensorPort.kt          [Fake de sensor físico para pruebas de rotación]
├── feature/
│   └── camera/
│       ├── domain/                                   [:feature:camera:domain - Módulo JVM Puro]
│       │   ├── build.gradle.kts                      [Aplica geonotecam.jvm.library, depende de :core:model, :core:common]
│       │   └── src/
│       │       ├── main/kotlin/com/oqaris/geonotecam/feature/camera/domain/
│       │       │   ├── model/
│       │       │   │   └── CameraSettings.kt         [Estado de configuración de lente, flash y captura]
│       │       │   ├── usecase/
│       │       │   │   ├── CapturePhotoUseCase.kt    [Disparo de cámara y extracción de CapturedPhoto]
│       │       │   │   ├── CaptureAndSavePhotoUseCase.kt [Orquestador integral: captura -> GPS -> watermark -> storage]
│       │       │   │   ├── SwitchCameraUseCase.kt    [Alternancia de lente frontal/trasera]
│       │       │   │   ├── SetFlashModeUseCase.kt    [Ciclo de modos de flash]
│       │       │   │   ├── ObserveCameraSettingsUseCase.kt [Observador reactivo del estado de cámara]
│       │       │   │   └── ObserveOrientationUseCase.kt    [Observador reactivo de orientación del dispositivo]
│       │       │   └── di/CameraDomainModule.kt      [Módulo Koin DSL para casos de uso]
│       │       └── test/kotlin/com/oqaris/geonotecam/feature/camera/domain/
│       │           ├── CapturePhotoUseCaseTest.kt
│       │           ├── CaptureAndSavePhotoUseCaseTest.kt
│       │           ├── SwitchCameraUseCaseTest.kt
│       │           └── SetFlashModeUseCaseTest.kt
│       └── presentation/                             [:feature:camera:presentation - Android Feature Compose]
│           ├── build.gradle.kts
│           └── src/
│               ├── main/kotlin/com/oqaris/geonotecam/feature/camera/presentation/
│               │   ├── CameraViewModel.kt            [Orquestador MVI/MVVM exponiendo StateFlow<CameraUiState>]
│               │   ├── CameraUiState.kt              [Estado inmutable de UI: flash, lente, ángulo, permisos]
│               │   ├── CameraScreen.kt               [Composables contenedor y scaffold principal]
│               │   ├── components/
│               │   │   ├── CameraViewfinder.kt       [AndroidView con PreviewView de CameraX]
│               │   │   ├── CameraControls.kt         [Disparador, flash, lente y ajustes con rotación animada]
│               │   │   ├── WatermarkOverlayPreview.kt[Overlay semi-transparente con fecha/hora en vivo]
│               │   │   └── CameraPermissionDialogs.kt[Diálogos de Rationale y Ajustes del Sistema]
│               │   └── di/CameraPresentationModule.kt[Módulo Koin DSL con viewModelOf]
│               └── test/kotlin/com/oqaris/geonotecam/feature/camera/presentation/
│                   └── CameraViewModelTest.kt        [Pruebas con Turbine y MainDispatcherRule]
└── app/
    └── src/main/kotlin/com/oqaris/geonotecam/app/
        ├── MainActivity.kt                           [Host de CameraScreen]
        └── di/AppModule.kt                           [Unificación de módulos Koin]
```

---

## 2. Mapeo de Componentes y Cobertura de Requisitos

| Componente / Archivo | Capa Arquitectónica | Requisitos Cubiertos | Responsabilidad Principal |
|---|---|---|---|
| `core:model/CapturedPhoto.kt` | Dominio Transversal | `RF-004` | DTO inmutable que transporta el buffer de imagen (`ByteArray`), dimensiones y orientación física. |
| `core:model/CameraError.kt` | Dominio Transversal | `RF-008` | Jerarquía sellada para modelar errores tipados de hardware de cámara. |
| `core:model/repository/CameraRepository.kt` | Dominio / Puerto | `RF-001`, `RF-002`, `RF-003`, `RF-004` | Contrato abstracto en :core:model que desacopla la lógica de negocio de la API de CameraX. |
| `core:model/repository/OrientationSensorPort.kt` | Dominio / Puerto | `RF-005` | Contrato abstracto en :core:model que expone la orientación física detectada por el sensor. |
| `feature:camera:domain/.../CapturePhotoUseCase.kt` | Dominio / Caso de Uso | `RF-004`, `RF-008` | Orquesta la captura bloqueando ejecuciones concurrentes y entregando el `CapturedPhoto`. |
| `feature:camera:domain/.../CaptureAndSavePhotoUseCase.kt` | Dominio / Caso de Uso | `RF-004`, `RF-006` | Orquestador integral que coordina captura, metadatos GPS, estampado vectorial y guardado. |
| `feature:camera:domain/.../SwitchCameraUseCase.kt` | Dominio / Caso de Uso | `RF-002` | Alterna entre `LensFacing.BACK` y `LensFacing.FRONT`. |
| `feature:camera:domain/.../SetFlashModeUseCase.kt` | Dominio / Caso de Uso | `RF-003` | Conmuta cíclicamente el modo de flash (`OFF` -> `ON` -> `AUTO`). |
| `feature:camera:domain/.../ObserveOrientationUseCase.kt` | Dominio / Caso de Uso | `RF-005` | Emite los cambios de ángulo físico detectados para animar controles. |
| `core:camera/.../CameraXManager.kt` | Infraestructura / Adaptador | `RF-001` | Enlaza `ProcessCameraProvider` y `Preview` al `LifecycleOwner` activo. |
| `core:camera/.../CameraRepositoryImpl.kt` | Infraestructura / Adaptador | `RF-002`, `RF-003`, `RF-004`, `RF-008` | Implementa el puerto `CameraRepository` de `:core:model` consumiendo `ImageCapture`. |
| `core:camera/.../DeviceOrientationSensor.kt` | Infraestructura / Adaptador | `RF-005` | Implementa `OrientationSensorPort` de `:core:model` utilizando `OrientationEventListener`. |
| `core:testing/.../FakeCameraRepository.kt` | Testing / Fakes | `RF-002`, `RF-003`, `RF-004`, `RF-008` | Implementación en memoria sin Android para pruebas unitarias de casos de uso y ViewModel. |
| `feature:camera:presentation/.../CameraViewModel.kt` | Presentación / ViewModel | `RF-001` a `RF-008` | Gestiona el estado reactivo `CameraUiState` y despacha intents del usuario hacia casos de uso. |
| `feature:camera:presentation/.../CameraScreen.kt` | Presentación / UI | `RF-001` a `RF-008` | Orquesta el visor, overlay de marca de agua, controles flotantes y diálogos de permisos. |
| `feature:camera:presentation/.../CameraControls.kt` | Presentación / UI | `RF-002`, `RF-003`, `RF-004`, `RF-005` | Renderiza botones con `animateFloatAsState` aplicando rotación dinámica sin recrear la Activity. |
| `feature:camera:presentation/.../WatermarkOverlayPreview.kt` | Presentación / UI | `RF-006` | Renderiza la capa semi-transparente con actualización en vivo de la hora segundo a segundo. |
| `feature:camera:presentation/.../CameraPermissionDialogs.kt` | Presentación / UI | `RF-007` | Diálogos de Rationale previo y enlace a Ajustes del Sistema con textos localizados. |

---

## 3. Contratos de Comunicación e Interfaces (Puertos y DTOs)

### Contratos de Puertos de Dominio Consumidos (Definidos en `:core:model`)
```kotlin
package com.oqaris.geonotecam.core.model.repository

// CameraRepository y OrientationSensorPort se consumen desde :core:model
// permitiendo que :core:camera los implemente sin acoplarse a :feature:camera:domain.
```

### Contrato de Modelos Locales de Dominio (`:feature:camera:domain`)
```kotlin
package com.oqaris.geonotecam.feature.camera.domain.model

import com.oqaris.geonotecam.core.model.FlashMode
import com.oqaris.geonotecam.core.model.LensFacing

data class CameraSettings(
    val lensFacing: LensFacing = LensFacing.BACK,
    val flashMode: FlashMode = FlashMode.OFF,
    val isCapturing: Boolean = false
)
```

### Contrato de Estado de Presentación (`:feature:camera:presentation`)
```kotlin
package com.oqaris.geonotecam.feature.camera.presentation

import com.oqaris.geonotecam.core.model.CameraOrientation
import com.oqaris.geonotecam.core.model.CapturedPhoto
import com.oqaris.geonotecam.core.model.FlashMode
import com.oqaris.geonotecam.core.model.LensFacing
import com.oqaris.geonotecam.core.model.SavedPhoto

data class CameraUiState(
    val lensFacing: LensFacing = LensFacing.BACK,
    val flashMode: FlashMode = FlashMode.OFF,
    val isCapturing: Boolean = false,
    val orientation: CameraOrientation = CameraOrientation.PORTRAIT,
    val controlsRotationDegrees: Float = 0f,
    val lastCapturedPhoto: CapturedPhoto? = null,
    val lastSavedPhoto: SavedPhoto? = null,
    val permissionStatus: CameraPermissionStatus = CameraPermissionStatus.Unknown,
    val userMessageRes: Int? = null
)

sealed interface CameraPermissionStatus {
    data object Unknown : CameraPermissionStatus
    data object ShouldShowRationale : CameraPermissionStatus
    data object Granted : CameraPermissionStatus
    data object PermanentlyDenied : CameraPermissionStatus
}
```

---

## 4. Decisiones de Diseño y Alternativas Descartadas

### Decisión 1: Entrega de Captura en Memoria (`CapturedPhoto`) vs. Archivo en Disco
- **Opción elegida:** Retornar `AppResult.Success(CapturedPhoto)` conteniendo el buffer `ByteArray` en memoria con dimensiones y ángulo físico.
- **Alternativa descartada:** Escribir un archivo JPEG temporal en la caché del dispositivo (`context.cacheDir`) y devolver su URI.
- **Justificación técnica:** 
  1. Elimina I/O redundante a almacenamiento secundario, evitando desgaste de memoria flash y latencia de escritura previa a la marca de agua.
  2. Permite que el motor `:core:watermark` reciba directamente los bytes y procese el `Bitmap` en `Dispatchers.Default`.
  3. Desacopla por completo la capa de cámara de la persistencia final (`MediaStore`).
- **Alineación con la Constitución:** Cumple con el Principio 4 (No-Blocking UI / Operaciones Pesadas en Background) y Principio 1 (Puertos y Adaptadores).

### Decisión 2: Aislamiento Físico de `:feature:camera:domain` como Módulo JVM Puro
- **Opción elegida:** Crear `:feature:camera:domain` con el plugin de convención `geonotecam.jvm.library`.
- **Alternativa descartada:** Agrupar `domain` y `presentation` en un único módulo Android `:feature:camera`.
- **Justificación técnica:** 
  1. Impide físicamente en tiempo de compilación la importación accidental de paquetes `android.*`, `androidx.camera.*` o librerías de UI en los casos de uso.
  2. Acelera drásticamente los tiempos de ejecución de pruebas unitarias (`./gradlew test` puro sin AGP o Robolectric).
- **Alineación con la Constitución:** Cumple con el Principio 1 (Aislamiento Estricto de Dominio).

### Decisión 3: Rotación Animada de Controles por Sensor Físico sin Recrear la Activity
- **Opción elegida:** Consumir `OrientationEventListener` en `:core:camera`, emitir `CameraOrientation` a través de `OrientationSensorPort`, y aplicar `Modifier.rotate(animateFloatAsState(...))` sobre los iconos de los controles de la cámara en Jetpack Compose.
- **Alternativa descartada:** Permitir que Android recree la `Activity` en cambios de orientación (`android:configChanges` por defecto) o bloquear la orientación a vertical fija.
- **Justificación técnica:**
  1. Recrear la `Activity` destruye el `PreviewView` de CameraX, provocando un parpadeo negro y retraso de varios cientos de milisegundos.
  2. La rotación animada de controles mantiene el visor de cámara continuo y responsivo, ofreciendo una experiencia idéntica a las aplicaciones de cámara líderes de la industria.
- **Alineación con la Constitución:** Cumple con el Principio 7 (Rotación Dinámica sin Recreación).

### Decisión 4: Gestión de Permisos Proactiva Just-In-Time con Rationale Dialog
- **Opción elegida:** Mostrar un diálogo explicativo previo informando al usuario el propósito del acceso a la cámara antes de abrir el prompt del sistema, y si está denegado permanente, un diálogo informativo con intent hacia `ACTION_APPLICATION_DETAILS_SETTINGS`.
- **Alternativa descartada:** Solicitar el permiso nativo ciegamente sin explicación previa o colapsar la pantalla al ser denegado.
- **Justificación técnica:** Aumenta las tasas de aceptación de permisos y garantiza que el usuario siempre cuente con una ruta de recuperación accesible.
- **Alineación con la Constitución:** Cumple con el Principio 7 (Permisos Contextuales Just-In-Time) y Principio 5 (Cero Strings Quemados).

### Decisión 5: Inyección Directa de `AnalyticsTracker` y `CrashReporter` en Cámara
- **Opción elegida:** Inyectar directamente `CrashReporter` en `CaptureAndSavePhotoUseCase` para registrar fallos de captura/watermark/storage y logs de degradación de fallback. Inyectar `AnalyticsTracker` y `CrashReporter` en `CameraViewModel` para registrar `screen_view` ("camera"), `camera_switched`, `flash_mode_changed` y registrar excepciones no fatales de UI.
- **Alternativa descartada:** Crear casos de uso intermediarios o agrupar eventos de UI en el módulo central `:core:model`.
- **Justificación técnica:** Respeta la segregación modular de responsabilidades: los eventos de pantalla e interacciones de UI pertenecen a la capa de presentación de la cámara, mientras que los fallos y degradaciones críticas de orquestación se capturan en el caso de uso y se reportan a Crashlytics sin bloquear al usuario.
- **Alineación con la Constitución:** Cumple con el Principio 10 (Observabilidad Desacoplada e Inyección Directa) y Principio 4 (Resiliencia).

### Decisión 6: Extensiones Tipadas de Telemetría (`CameraAnalytics.kt`) y Eliminación de Companion Object
- **Opción elegida:** Encapsular las constantes de Firebase como `private const val` en `telemetry/CameraAnalytics.kt` y proveer funciones de extensión tipadas (`trackCameraScreen()`, `trackCameraSwitched(lensFacing)`, `trackFlashModeChanged(flashMode)`), eliminando el `companion object` de `CameraViewModel`.
- **Alternativa descartada:** Mantener constantes de analítica como miembros estáticos públicos en `CameraViewModel`.
- **Justificación técnica:**
  1. Evita la exposición pública accidental de detalles internos de analítica.
  2. Mantiene el ViewModel exclusivamente responsable de estado y lógica de vista (SRP).
  3. Proporciona seguridad de tipos total mediante `LensFacing` y `FlashMode` en lugar de strings libres.
- **Alineación con la Constitución:** Cumple con el Principio 10 (Encapsulamiento Tipado de Telemetría).

---

## 5. Estrategia de Pruebas (Test Strategy)

### Pruebas Unitarias (TDD Puro)
- **Objetivo:** Validar la lógica pura de negocio en `feature:camera:domain`, la inmutabilidad de los modelos en `:core:model` y el comportamiento del `CameraViewModel` en `feature:camera:presentation` usando fakes en memoria (`FakeCameraRepository`, `FakeOrientationSensorPort`).
- **Archivos de prueba:**
  - `core/model/src/test/kotlin/com/oqaris/geonotecam/core/model/CapturedPhotoTest.kt`
  - `feature/camera/domain/src/test/kotlin/com/oqaris/geonotecam/feature/camera/domain/CapturePhotoUseCaseTest.kt`
  - `feature/camera/domain/src/test/kotlin/com/oqaris/geonotecam/feature/camera/domain/SwitchCameraUseCaseTest.kt`
  - `feature/camera/domain/src/test/kotlin/com/oqaris/geonotecam/feature/camera/domain/SetFlashModeUseCaseTest.kt`
  - `feature/camera/presentation/src/test/kotlin/com/oqaris/geonotecam/feature/camera/presentation/CameraViewModelTest.kt`
- **Comando de ejecución:**
  ```powershell
  .\gradlew.bat testDevDebugUnitTest
  ```

### Pruebas de Integración y Adaptadores
- **Objetivo:** Validar la resolución de grafos de inyección de dependencias con Koin (`CameraModule`, `CameraDomainModule`, `CameraPresentationModule`) y la configuración del ciclo de vida de CameraX.
- **Archivos de prueba:**
  - `app/src/test/kotlin/com/oqaris/geonotecam/app/CameraKoinGraphTest.kt`

### Matriz de Verificación de Requisitos
- `RF-001` (Visor en Vivo) cubierto por: `CameraViewModelTest.initialState_bindsCameraReady`
- `RF-002` (Alternancia de Lente) cubierto por: `SwitchCameraUseCaseTest.switchLens_togglesBackAndFront`
- `RF-003` (Control de Flash) cubierto por: `SetFlashModeUseCaseTest.setFlashMode_cyclesCorrectly`
- `RF-004` (Captura en Memoria) cubierto por: `CapturePhotoUseCaseTest.capturePhoto_returnsSuccessWithCapturedPhoto` y `CapturePhotoUseCaseTest.capturePhoto_whenAlreadyCapturing_preventsConcurrentCapture`
- `RF-005` (Rotación sin Recreación) cubierto por: `CameraViewModelTest.onOrientationChanged_updatesRotationAngleAnimated`
- `RF-006` (Overlay Preview) cubierto por: `CameraViewModelTest.overlayPreview_updatesCurrentTime`
- `RF-007` (Permisos Just-In-Time) cubierto por: `CameraViewModelTest.permissionStatus_transitionsThroughRationaleAndSettings`
- `RF-008` (Manejo de Errores) cubierto por: `CapturePhotoUseCaseTest.capturePhoto_whenRepositoryFails_returnsError`
- `RF-010` (Watermark Rotado y Posicionado) cubierto por: `WatermarkOverlayPreviewTest` y funciones puras de layout
- `RF-011` (Metadatos en Vivo) cubierto por: `CameraViewModelTest.observeLocation_updatesLiveMetadata`
- `RF-012` (Manejo de Zoom) cubierto por: `CameraViewModelTest.zoomControl_updatesZoomRatio`
- `RF-013` (Permisos Duales en onResume) cubierto por: `CameraViewModelTest.onPermissionResult_handlesCameraAndLocation`
- `RF-014` (Screen Flash) cubierto por: `CameraViewModelTest.captureWithFrontCameraAndFlash_triggersScreenFlash`

---

## 6. Diseño Técnico de la Refactorización de Cámara (Fase 7)

### 6.1 Corrección del Enlace de Ciclo de Vida en `CameraViewfinder`
- **Problema detectado:** `cameraXManager.bindToLifecycle` se invocaba dentro de la lambda `update` de `AndroidView`. Debido a que Compose recomponía la pantalla con cada frame de animación de rotación, cambio de flash o actualización de hora, `update` ejecutaba repetidamente `provider.unbindAll()`, desestabilizando CameraX y provocando condiciones de carrera con `switchLens` y `setFlashMode`.
- **Solución:** El enlace de `bindToLifecycle` se traslada a la fase de creación (`factory` o un `LaunchedEffect` enlazado al `lifecycleOwner`). La lambda `update` queda libre de re-enlaces.

### 6.2 Posicionamiento Dinámico y Rotación Matemática del Watermark
- **Problema detectado:** Al rotar el teléfono 90° o 270°, `Modifier.rotate` gira el contenido visual pero no intercambia los límites del layout (`constraints`), ocasionando recorte (clipping) contra los bordes de la pantalla. Asimismo, una posición lógica como `BOTTOM_RIGHT` debe anclarse en la esquina inferior derecha percibida por el usuario en cualquier ángulo físico.
- **Solución:**
  1. `resolveScreenAlignment(position, orientation)`: Mapea la tupla `(WatermarkPosition, CameraOrientation)` al `Alignment` correcto del contenedor de Compose.
  2. Modificador `Modifier.rotateLayout(degrees)`: En 90° y 270°, intercambia `minWidth`/`maxWidth` con `minHeight`/`maxHeight` en la fase de medición y coloca el elemento con `placeWithLayer`, garantizando que el contenedor calcule exactamente su bounding box rotado y permanezca 100% visible con padding respetado.

### 6.3 Pipeline de Metadatos en Vivo en `CameraViewModel`
- `CameraViewModel` inyecta `LocationRepository`.
- Si los permisos de ubicación están otorgados y algún campo de ubicación (`isLocationEnabled`, `isCoordinatesEnabled`, `isAltitudeEnabled`) está activo en `WatermarkConfig`, se suscribe a `locationRepository.observeCoordinates()`.
- La dirección se resuelve asíncronamente con debounce para no saturar `Geocoder` y apoyándose en el `LocationAddressCache` ya existente en `:core:location`.
- El estado expone `liveCoordinates`, `liveAddress`, `liveAltitude`. Si ningún campo está activo en `watermarkConfig`, el overlay de preview no renderiza nada.

### 6.4 Soporte de Zoom (Pinch-to-zoom y Presets 1x, 2x)
- `CameraXManager` expone métodos `setLinearZoom(zoom: Float)` y `setZoomRatio(ratio: Float)` invocando `CameraControl`.
- `CameraViewfinder` implementa `pointerInput` con `detectTransformGestures` calculando el ratio de zoom proporcional.
- `CameraControls` despliega botones rápidos de preset (`1x`, `2x`) y un badge flotante temporal con el multiplicador que se oculta tras 1.5s.

### 6.5 Gestión de Permisos Dual y `ON_RESUME`
- Launcher múltiple con `ActivityResultContracts.RequestMultiplePermissions` solicitando `CAMERA`, `ACCESS_FINE_LOCATION` y `ACCESS_COARSE_LOCATION`.
- Observador de ciclo de vida con `LifecycleEventEffect(Lifecycle.Event.ON_RESUME)` que verifica permisos al regresar de los Ajustes del sistema, cerrando automáticamente el modal permanente.

---

## 7. Diseño Técnico de Sincronización de Hardware y Detección de GPS Apagado (Fase 8)

### 7.1 Detección de Servicios de Ubicación Apagados (GPS Off)
- **Contrato de Puerto:** Agregar `fun isLocationServicesEnabled(): Boolean` a `LocationRepository` en `:core:model` (JVM puro, sin dependencias de Android).
- **Adaptador de Infraestructura:** Implementar en `LocationRepositoryImpl` (`:core:location`) consultando `LocationManagerCompat.isLocationEnabled(locationManager)`.
- **Test Double:** Actualizar `FakeLocationRepository` (`:core:testing`) con propiedad `isLocationServicesEnabled: Boolean = true` y setter para pruebas unitarias.
- **Flujo en ViewModel:**
  - `CameraUiState` incorpora `isGpsDisabledDialogVisible: Boolean = false`.
  - Al validar permisos (`onPermissionResult` o en inicialización), si los permisos están concedidos y la marca de agua requiere ubicación (`isLocationEnabled`, `isCoordinatesEnabled` o `isAltitudeEnabled`), se evalúa `locationRepository.isLocationServicesEnabled()`.
  - Si los servicios están apagados: `_uiState.update { it.copy(isGpsDisabledDialogVisible = true) }`.
  - Si el usuario descarta el diálogo con *"Continuar sin GPS"*: `onDismissGpsDialog()` actualiza `isGpsDisabledDialogVisible = false` y la cámara opera con degradación elegante omitiendo campos GPS de la marca de agua.
- **Flujo en UI (`CameraScreen`):**
  - Diálogo `GpsDisabledDialog` con botón primario *"Activar ubicación"* (`Settings.ACTION_LOCATION_SOURCE_SETTINGS`) y secundario *"Continuar sin GPS"*.
  - En `LifecycleEventEffect(Lifecycle.Event.ON_RESUME)`, si `locationRepository.isLocationServicesEnabled()` pasa a `true`, descartar automáticamente el diálogo y arrancar la observación reactiva de coordenadas.

### 7.2 Sincronización Unidireccional Estricta de Flash y Lentes
- **Eliminación del Doble Salto:**
  - En `CameraViewModel.onSwitchLens()`, invocar `switchCameraUseCase(_uiState.value.lensFacing)` (enviando el estado actual, no el siguiente) y en el resultado `AppResult.Success(nextLens)` actualizar `_uiState.update { it.copy(lensFacing = nextLens) }`.
  - En `CameraViewModel.onToggleFlash()`, invocar `setFlashModeUseCase(_uiState.value.flashMode)` (enviando el modo actual, no el siguiente) y en el resultado `AppResult.Success(nextMode)` actualizar `_uiState.update { it.copy(flashMode = nextMode) }`.
  - En `CameraViewModelTest.kt`, validar aserciones cruzadas: `assertEquals(viewModel.uiState.value.lensFacing, fakeCameraRepository.currentLens)` y `assertEquals(viewModel.uiState.value.flashMode, fakeCameraRepository.currentFlash)`.
- **Aislamiento de Screen Flash:**
  - `isFrontScreenFlash = uiState.lensFacing == LensFacing.FRONT && uiState.flashMode == FlashMode.ON`. Con la sincronización 1 a 1 de `lensFacing`, la cámara trasera jamás activará la pantalla blanca.

---

## 8. Mapeo Físico Canónico de Target Rotation y Evento Único de Notificación de Captura

### 8.1 Corrección Canónica de Target Rotation en CameraX
- **Diagnóstico del Fallo:** En `CameraRepositoryImpl.setTargetRotation`, `LANDSCAPE_90` se asignaba a `Surface.ROTATION_90` y `LANDSCAPE_270` a `Surface.ROTATION_270`. En la arquitectura de Android CameraX y `OrientationEventListener`, un ángulo de 90° en los sensores corresponde a `Surface.ROTATION_270` (rotación contraria para compensar la matriz del sensor), mientras que 270° corresponde a `Surface.ROTATION_90`. Esta discrepancia generaba un desfase de 180°, provocando que la imagen JPEG se decodificara e imprimiera "patas arriba" en ambas orientaciones horizontales.
- **Mapeo Canónico:**
  - `CameraOrientation.PORTRAIT` -> `Surface.ROTATION_0`
  - `CameraOrientation.LANDSCAPE_90` -> `Surface.ROTATION_270`
  - `CameraOrientation.PORTRAIT_180` -> `Surface.ROTATION_180`
  - `CameraOrientation.LANDSCAPE_270` -> `Surface.ROTATION_90`
- **Verificación:** Actualizar `CameraRepositoryImplTest` para comprobar el mapeo estricto contra `Surface.ROTATION_270` y `Surface.ROTATION_90`.

### 8.2 Notificación Visual Única (One-Shot Snackbar) y Preservación de Miniatura
- **Diagnóstico del Fallo:** En `CameraScreen.kt`, `LaunchedEffect(it.uri)` disparaba `snackbarHostState.showSnackbar(photoSavedMsg)` basado en `uiState.lastSavedPhoto`. Al navegar a `SettingsScreen` o `PhotoPreviewScreen` y retornar, `CameraScreen` reingresa a la composición con el mismo objeto `lastSavedPhoto` persistido, disparando nuevamente el Snackbar en bucle perceptivo.
- **Solución Arquitectural MVI:**
  - `CameraUiState` incorpora `val showPhotoSavedSnackbar: Boolean = false`.
  - Al completar la captura en `CameraViewModel.onCaptureClicked`, se emite `showPhotoSavedSnackbar = true` manteniendo `lastSavedPhoto = result.data` (para que el botón de miniatura `PhotoThumbnailButton` no pierda su imagen).
  - `CameraViewModel` expone `fun onPhotoSavedSnackbarShown()`, el cual actualiza `showPhotoSavedSnackbar = false`.
  - En `CameraScreen.kt`:
    ```kotlin
    if (uiState.showPhotoSavedSnackbar) {
        LaunchedEffect(Unit) {
            snackbarHostState.showSnackbar(photoSavedMsg)
            viewModel.onPhotoSavedSnackbarShown()
        }
    }
    ```

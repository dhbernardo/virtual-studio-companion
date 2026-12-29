# Plan Técnico: 008-gallery-preview

## 1. Arquitectura y Árbol de Componentes

La funcionalidad sigue estrictamente la arquitectura hexagonal de **Puertos y Adaptadores (Clean Architecture)** descrita en la [Constitución](../../docs/constitution.md) y en [AGENTS.md](../../AGENTS.md). 

La lógica de negocio y casos de uso residen en `feature:gallery:domain` (JVM puro), mientras que los componentes gráficos Compose y ViewModels residen en `feature:gallery:presentation`:

```text
geonotecam/
├── feature/
│   ├── gallery/
│   │   ├── domain/                                   [:feature:gallery:domain - Módulo JVM Puro]
│   │   │   ├── build.gradle.kts                      [geonotecam.jvm.library, depende de :core:model]
│   │   │   └── src/
│   │   │       ├── main/kotlin/com/oqaris/geonotecam/feature/gallery/domain/
│   │   │       │   ├── usecase/
│   │   │       │   │   ├── GetPhotoDetailsUseCase.kt [Delega en PhotoStorageRepository.getPhotoDetails]
│   │   │       │   │   └── DeletePhotoUseCase.kt     [Delega en PhotoStorageRepository.deletePhoto]
│   │   │       │   └── di/GalleryDomainModule.kt     [Módulo Koin DSL]
│   │   │       └── test/kotlin/com/oqaris/geonotecam/feature/gallery/domain/
│   │   │           ├── GetPhotoDetailsUseCaseTest.kt
│   │   │           └── DeletePhotoUseCaseTest.kt
│   │   └── presentation/                             [:feature:gallery:presentation - Android Feature Compose]
│   │       ├── build.gradle.kts                      [geonotecam.android.feature]
│   │       └── src/
│   │           ├── main/kotlin/com/oqaris/geonotecam/feature/gallery/presentation/
│   │           │   ├── PhotoPreviewViewModel.kt      [Orquestador MVI/MVVM exponiendo StateFlow<PhotoPreviewUiState>]
│   │           │   ├── PhotoPreviewUiState.kt        [Estado inmutable: photo, zoomScale, isDetailsOpen, isDeleting]
│   │           │   ├── PhotoPreviewScreen.kt         [Scaffold inmersivo con TopBar, BottomBar y contenedor]
│   │           │   ├── components/
│   │           │   │   ├── ZoomableImage.kt          [Componente con gestos pinch-to-zoom y pan 1.0x-4.0x]
│   │           │   │   ├── PhotoDetailsBottomSheet.kt[ModalBottomSheet M3 con la ficha técnica detallada]
│   │           │   │   └── DeleteConfirmDialog.kt    [Diálogo modal de confirmación de borrado]
│   │           │   └── di/GalleryPresentationModule.kt [Módulo Koin DSL con viewModelOf]
│   │           └── test/kotlin/com/oqaris/geonotecam/feature/gallery/presentation/
│   │               └── PhotoPreviewViewModelTest.kt  [Pruebas reactivas con Turbine y MainDispatcherRule]
│   └── camera/presentation/src/main/kotlin/com/oqaris/geonotecam/feature/camera/presentation/
│       └── components/
│           └── PhotoThumbnailButton.kt               [Botón circular en la esquina del visor de cámara]
```

---

## 2. Mapeo de Componentes y Cobertura de Requisitos

| Componente / Archivo | Capa Arquitectónica | Requisitos Cubiertos | Responsabilidad Principal |
|---|---|---|---|
| `feature:camera:presentation/.../PhotoThumbnailButton.kt` | Presentación / UI | `RF-001` | Muestra la miniatura circular de la última foto en el visor de cámara sin reiniciar CameraX. |
| `feature:gallery:presentation/.../PhotoPreviewScreen.kt` | Presentación / UI | `RF-002`, `RF-004` | Renderiza el visor a pantalla completa con tema inmersivo oscuro y barras de herramientas. |
| `feature:gallery:presentation/.../ZoomableImage.kt` | Presentación / UI | `RF-003` | Implementa la interacción táctil de ampliación (*pinch-to-zoom* 1.0x a 4.0x) y paneo. |
| `feature:gallery:presentation/.../PhotoDetailsBottomSheet.kt` | Presentación / UI | `RF-005` | Despliega la hoja modal M3 con fecha, dirección, GPS y tamaño en MB. |
| `feature:gallery:presentation/.../DeleteConfirmDialog.kt` | Presentación / UI | `RF-006` | Diálogo modal que solicita confirmación antes de eliminar permanentemente la foto. |
| `feature:gallery:domain/.../GetPhotoDetailsUseCase.kt` | Dominio / Caso de Uso | `RF-005` | Lee los metadatos y calcula el tamaño del archivo para alimentar la ficha técnica. |
| `feature:gallery:domain/.../DeletePhotoUseCase.kt` | Dominio / Caso de Uso | `RF-006` | Orquesta la eliminación física del archivo delegando en el repositorio. |
| `feature:gallery:presentation/.../PhotoPreviewViewModel.kt` | Presentación / ViewModel | `RF-002` a `RF-006` | Gestiona el estado de UI, orquesta intents de compartir, detalles y eliminación. |

---

## 3. Contratos de Comunicación e Interfaces (Puertos y DTOs)

### Contrato de Modelos y DTOs (Definido en `:core:model`)
```kotlin
package com.oqaris.geonotecam.core.model

data class PhotoDetailInfo(
    val uri: String,
    val fileName: String,
    val formattedDateTime: String,
    val address: String?,
    val coordinates: String?,
    val altitudeFormatted: String?,
    val dimensions: String,
    val fileSizeFormatted: String,
    val note: String?
)
```

### Contrato del Estado de UI (`:feature:gallery:presentation`)
```kotlin
package com.oqaris.geonotecam.feature.gallery.presentation

import com.oqaris.geonotecam.core.model.PhotoDetailInfo
import com.oqaris.geonotecam.core.model.SavedPhoto

data class PhotoPreviewUiState(
    val photo: SavedPhoto? = null,
    val details: PhotoDetailInfo? = null,
    val isDetailsSheetVisible: Boolean = false,
    val isDeleteDialogOpen: Boolean = false,
    val isDeleted: Boolean = false,
    val errorMessageRes: Int? = null
)
```

---

## 4. Decisiones de Diseño y Alternativas Descartadas

### Decisión 1: Zoom y Paneo Nativo con `Modifier.pointerInput` vs. Biblioteca Externa
- **Opción elegida:** Implementar `ZoomableImage` utilizando las APIs nativas de Compose `detectTransformGestures` y `Modifier.graphicsLayer(scaleX, scaleY, translationX, translationY)`.
- **Alternativa descartada:** Añadir bibliotecas externas de zoom para Compose (ej. Telephoto o Accompanist).
- **Justificación técnica:** 
  1. No introduce dependencias externas adicionales, respetando el Principio 8 (Dependencias Mínimas y YAGNI).
  2. Ofrece control absoluto sobre las cotas mínimas (1.0x) y máximas (4.0x) y el reajuste al centro.
- **Alineación con la Constitución:** Cumple con el Principio 8 (Dependencias Mínimas y YAGNI).

### Decisión 2: Hoja Modal Inferior (`ModalBottomSheet`) para Ficha Técnica vs. Pantalla Nueva
- **Opción elegida:** Desplegar `ModalBottomSheet` de Material Design 3 sobre la foto.
- **Alternativa descartada:** Navegar a una nueva Activity o pantalla completa de detalles.
- **Justificación técnica:** Permite al usuario consultar los metadatos contextuales sin perder de vista la foto de fondo, con un gesto natural de arrastre hacia abajo para cerrar.
- **Alineación con la Constitución:** Cumple con el Principio 4 (UX Fluida y Moderna).

### Decisión 3: Compartir con Intent Nativo `ACTION_SEND` y `FileProvider`
- **Opción elegida:** Lanzar `Intent(Intent.ACTION_SEND)` con `FLAG_GRANT_READ_URI_PERMISSION`.
- **Alternativa descartada:** Implementar clientes propios de subida o integraciones con SDKs de redes sociales.
- **Justificación técnica:** El selector nativo (*ShareSheet*) de Android es el estándar universal, permitiendo al usuario enviar la foto a cualquier aplicación que tenga instalada.
- **Alineación con la Constitución:** Cumple con el Principio 8 (YAGNI y APIs de Plataforma).

### Decisión 4: Inyección Directa de Puertos de Telemetría y Observabilidad
- **Opción elegida:** Inyectar directamente `AnalyticsTracker` y `CrashReporter` en `PhotoPreviewViewModel`.
- **Alternativa descartada:** Casos de uso pasamanos anémicos (`TrackEventUseCase`, `ReportCrashUseCase`) o llamadas directas al SDK de Firebase.
- **Justificación técnica:**
  1. Los puertos `AnalyticsTracker` y `CrashReporter` residen en `:core:model` (Clean Architecture estricta).
  2. Son componentes de infraestructura transversal agnósticos, sin lógica ni estado de negocio.
  3. Cada módulo feature de presentación define sus propios nombres de pantalla y constantes de eventos (`SCREEN_PHOTO_PREVIEW`, `EVENT_PHOTO_SHARED`, `EVENT_PHOTO_DELETED`).
- **Alineación con la Constitución:** Cumple con el Principio 10 (Observabilidad Desacoplada y Registro de Pantallas).

### Decisión 5: Extensiones Tipadas de Telemetría (`PhotoPreviewAnalytics.kt`) y Eliminación de Companion Object
- **Opción elegida:** Encapsular las constantes de Firebase como `private const val` en `telemetry/PhotoPreviewAnalytics.kt` y exponer funciones de extensión tipadas (`trackPhotoPreviewScreen()`, `trackPhotoShared(uri)`, `trackPhotoDeleted(uri)`), eliminando el `companion object` de `PhotoPreviewViewModel`.
- **Alternativa descartada:** Mantener constantes públicas en `PhotoPreviewViewModel`.
- **Justificación técnica:**
  1. Elimina el anti-patrón de constantes analíticas en el ViewModel.
  2. Mantiene el ViewModel exclusivamente responsable de los flujos de vista y estado (SRP).
  3. Encapsula y protege el esquema de eventos analíticos del módulo de previsualización.
- **Alineación con la Constitución:** Cumple con el Principio 10 (Encapsulamiento Tipado de Telemetría).

---

## 5. Estrategia de Pruebas (Test Strategy)

### Pruebas Unitarias (TDD Puro)
- **Objetivo:** Validar la lógica del ViewModel, el formateo de tamaños de archivo (KB/MB) y la orquestación de eliminación sin requerir emuladores.
- **Archivos de prueba:**
  - `feature/gallery/domain/src/test/kotlin/com/oqaris/geonotecam/feature/gallery/domain/GetPhotoDetailsUseCaseTest.kt`
  - `feature/gallery/domain/src/test/kotlin/com/oqaris/geonotecam/feature/gallery/domain/DeletePhotoUseCaseTest.kt`
  - `feature/gallery/presentation/src/test/kotlin/com/oqaris/geonotecam/feature/gallery/presentation/PhotoPreviewViewModelTest.kt`
- **Comando de ejecución:**
  ```powershell
  .\gradlew.bat testDevDebugUnitTest
  ```

### Matriz de Verificación de Requisitos
- `RF-001` (Miniatura Reactiva) cubierto por: `CameraViewModelTest.onPhotoSaved_updatesThumbnailUri`
- `RF-002` (PhotoPreviewScreen) cubierto por: `PhotoPreviewViewModelTest.init_loadsPhotoSuccessfully`
- `RF-003` (Pinch to Zoom) cubierto por: `ZoomableImageTest` (cálculo de límites de escala entre 1.0f y 4.0f)
- `RF-004` (Compartir Intent) cubierto por: `PhotoPreviewViewModelTest.onShareClicked_emitsShareEventWithUri`
- `RF-005` (Ficha de Detalles) cubierto por: `GetPhotoDetailsUseCaseTest.invoke_formatsDimensionsAndFileSizeCorrectly`
- `RF-006` (Eliminación con Diálogo) cubierto por: `PhotoPreviewViewModelTest.onConfirmDelete_deletesPhotoAndSetsIsDeletedTrue`
- `RF-007` (Observabilidad y Telemetría) cubierto por: `PhotoPreviewViewModelTest.init_tracksScreenView`
- `RF-008` (Decodificación Optimizada de Bitmaps) cubierto por: `BitmapDecoderUtilsTest.decodeSampledBitmap_calculatesCorrectSampleSize`.

---

## 6. Estrategia de Decodificación y Submuestreo de Bitmaps (Android Vitals)

Para solventar las recomendaciones de memoria de Google Play Console y prevenir `OutOfMemoryError` en dispositivos con restricciones de RAM:
- **Utilidad `BitmapDecoderUtils` en `:core:ui`:**
  - Provee `decodeSampledBitmap(context: Context, uri: Uri, reqWidth: Int, reqHeight: Int): Bitmap?` y la función pura `calculateInSampleSize(options: BitmapFactory.Options, reqWidth: Int, reqHeight: Int): Int`.
  - Lee los límites de la imagen con `inJustDecodeBounds = true` sin instanciar el mapa de bits en el heap.
  - Calcula `inSampleSize` como la mayor potencia de 2 menor o igual a las razones de escala requeridas.
  - Cierra de forma segura los `InputStream` mediante `.use { }` para evitar fugas de descriptores de archivos.
- **Consumo en Componentes de Presentación:**
  - `PhotoThumbnailButton`: Solicita `reqWidth = 128`, `reqHeight = 128` (reduciendo la asignación de RAM de ~150 MB a menos de 100 KB para el botón de 48dp).
  - `ZoomableImage`: Solicita dimensiones acotadas al tamaño del contenedor de pantalla (`containerSize` o tamaño máximo de display), evitando decodificar resoluciones completas de 48 MP o 108 MP que disparan picos de memoria.


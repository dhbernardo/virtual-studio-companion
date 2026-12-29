# Desglose de Tareas: 008-gallery-preview

> **Instrucciones para el Agente:**
> 1. Implementa **una sola tarea a la vez** respetando el orden secuencial de dependencias.
> 2. Aplica **TDD estricto**: redacta primero la prueba que falle (Red) antes de escribir el código de producción (Green).
> 3. Marca con `[x]` el checkbox **únicamente** cuando se cumpla la condición exacta descrita en `Hecho cuando:`.
> 4. **Pausa obligatoria:** Muestra la evidencia de los tests ejecutados y detente para confirmación del usuario antes de iniciar la siguiente tarea.

---

## Fase 1: Dominio y Casos de Uso en `:feature:gallery:domain` (JVM Puro)

- [x] **T01: Configuración de `:feature:gallery:domain` e implementación de Casos de Uso con TDD**  
  *Requisitos cubiertos:* `RF-005`, `RF-006`, `RF-007`, Principio 1 (Aislamiento Estricto de Dominio)  
  *Hecho cuando:* Se incluya `:feature:gallery:domain` en `settings.gradle.kts` con `geonotecam.jvm.library`, consumiendo `PhotoDetailInfo` y `PhotoStorageRepository` desde `:core:model`, y `./gradlew :feature:gallery:domain:test` pase al 100% en verde con `GetPhotoDetailsUseCaseTest` y `DeletePhotoUseCaseTest`.  
  *Archivos afectados:* `settings.gradle.kts`, `feature/gallery/domain/build.gradle.kts`, `feature/gallery/domain/src/main/kotlin/com/oqaris/geonotecam/feature/gallery/domain/usecase/...`, `feature/gallery/domain/src/main/kotlin/com/oqaris/geonotecam/feature/gallery/domain/di/GalleryDomainModule.kt`, `feature/gallery/domain/src/test/kotlin/...`

---

## Fase 2: Presentación y ViewModel en `:feature:gallery:presentation`

- [x] **T02: Configuración de `:feature:gallery:presentation` e implementación con TDD de `PhotoPreviewViewModel`**  
  *Requisitos cubiertos:* `RF-002`, `RF-004`, `RF-005`, `RF-006`, Principio 2 (TDD)  
  *Hecho cuando:* Se incluya `:feature:gallery:presentation` en `settings.gradle.kts` con `geonotecam.android.feature` y `./gradlew :feature:gallery:presentation:testDebugUnitTest --tests "com.oqaris.geonotecam.feature.gallery.presentation.PhotoPreviewViewModelTest"` pase al 100% en verde con Turbine.  
  *Archivos afectados:* `settings.gradle.kts`, `feature/gallery/presentation/build.gradle.kts`, `feature/gallery/presentation/src/main/kotlin/com/oqaris/geonotecam/feature/gallery/presentation/PhotoPreviewViewModel.kt`, `feature/gallery/presentation/src/main/kotlin/com/oqaris/geonotecam/feature/gallery/presentation/PhotoPreviewUiState.kt`, `feature/gallery/presentation/src/test/kotlin/.../PhotoPreviewViewModelTest.kt`

---

## Fase 3: Componentes Visuales Compose (Zoom, Ficha de Detalles y Diálogo)

- [x] **T03: Implementación de Composables `ZoomableImage`, `PhotoDetailsBottomSheet` y `DeleteConfirmDialog`**  
  *Requisitos cubiertos:* `RF-003` (Pinch to Zoom 1.0x-4.0x y Pan), `RF-005` (ModalBottomSheet), `RF-006` (Diálogo de Confirmación), Principio 5 (Cero Strings Quemados)  
  *Hecho cuando:* Se ejecute `./gradlew :feature:gallery:presentation:assembleDebug` y `./gradlew ktlintCheck` sin errores de compilación ni de estilo.  
  *Archivos afectados:* `feature/gallery/presentation/src/main/kotlin/com/oqaris/geonotecam/feature/gallery/presentation/components/ZoomableImage.kt`, `feature/gallery/presentation/src/main/kotlin/com/oqaris/geonotecam/feature/gallery/presentation/components/PhotoDetailsBottomSheet.kt`, `feature/gallery/presentation/src/main/kotlin/com/oqaris/geonotecam/feature/gallery/presentation/components/DeleteConfirmDialog.kt`

---

## Fase 4: Pantalla `PhotoPreviewScreen` e Integración de Miniatura en `CameraScreen`

- [x] **T04: Implementación de `PhotoPreviewScreen` y `PhotoThumbnailButton` en la cámara**  
  *Requisitos cubiertos:* `RF-001` (Miniatura Reactiva en Visor), `RF-002` (PhotoPreviewScreen a Pantalla Completa), `RF-004` (Compartir con Intent)  
  *Hecho cuando:* Se ejecute `./gradlew :feature:gallery:presentation:assembleDebug` y `./gradlew :feature:camera:presentation:assembleDebug` compilando limpiamente sin advertencias de linter.  
  *Archivos afectados:* `feature/gallery/presentation/src/main/kotlin/com/oqaris/geonotecam/feature/gallery/presentation/PhotoPreviewScreen.kt`, `feature/camera/presentation/src/main/kotlin/com/oqaris/geonotecam/feature/camera/presentation/components/PhotoThumbnailButton.kt`

---

## Fase 5: Módulos Koin, Navegación en `:app` y Cierre de Especificación

- [x] **T05: Configuración de Koin, Navegación Compose en `:app` y Auditoría Integral SDD**  
  *Requisitos cubiertos:* Principio 6 (Koin DSL Puro), Principio 9 (Pipeline CI y Calidad)  
  *Hecho cuando:* Se ejecute `./gradlew testDevDebugUnitTest` y `./gradlew ktlintCheck` pasando en verde en todos los módulos y `python .agents/skills/sdd-workflow/scripts/validate_sdd.py` certifique el 100% de cumplimiento de todas las especificaciones.  
  *Archivos afectados:* `feature/gallery/presentation/src/main/kotlin/com/oqaris/geonotecam/feature/gallery/presentation/di/GalleryPresentationModule.kt`, `app/src/main/kotlin/com/oqaris/geonotecam/app/di/AppModule.kt`, `app/src/main/kotlin/com/oqaris/geonotecam/app/MainActivity.kt`

---

## Fase 6: Observabilidad Integral y Telemetría en Previsualización

- [x] **T06: Inyección de `AnalyticsTracker` y `CrashReporter` en `PhotoPreviewViewModel` y cobertura TDD de telemetría de UI**  
  *Requisitos cubiertos:* `RF-007`, Principio 10 (Observabilidad Desacoplada y Registro de Pantallas)  
  *Hecho cuando:* `PhotoPreviewViewModel` inyecte `AnalyticsTracker` y `CrashReporter`, registre `trackScreenView("photo_preview")` al crearse, registre `photo_shared` al compartir, registre `photo_deleted` al confirmar eliminación, reporte excepciones a `CrashReporter` en fallos de carga o borrado, y `./gradlew :feature:gallery:presentation:testDebugUnitTest ktlintCheck` pase al 100% en verde.  
  *Archivos afectados:* `feature/gallery/presentation/src/main/kotlin/com/oqaris/geonotecam/feature/gallery/presentation/PhotoPreviewViewModel.kt`, `feature/gallery/presentation/src/main/kotlin/com/oqaris/geonotecam/feature/gallery/presentation/di/GalleryPresentationModule.kt`, `feature/gallery/presentation/src/test/kotlin/com/oqaris/geonotecam/feature/gallery/presentation/PhotoPreviewViewModelTest.kt`

---

## Fase 7: Optimización de Memoria de Bitmaps (Android Vitals)

- [x] **T07: Implementación de decodificación y submuestreo de bitmaps para componentes de UI**  
  *Requisitos cubiertos:* `RF-008`, Principio 4 (Gestión Eficiente de Memoria de Bitmaps)  
  *Hecho cuando:* Se cree `BitmapDecoderUtils` en `:core:designsystem` con función pura `calculateInSampleSize` y método `decodeSampledBitmap`, testeado con pruebas unitarias en `BitmapDecoderUtilsTest` (`Red-Green`), se integre en `PhotoThumbnailButton` (miniatura de 128x128) y en `ZoomableImage` (acotado a pantalla), y `./gradlew :core:designsystem:testDebugUnitTest :feature:gallery:presentation:testDebugUnitTest :feature:camera:presentation:testDebugUnitTest` pase al 100% en verde.  
  *Archivos afectados:* `core/designsystem/src/main/kotlin/com/oqaris/geonotecam/core/designsystem/util/BitmapDecoderUtils.kt`, `core/designsystem/src/test/kotlin/com/oqaris/geonotecam/core/designsystem/util/BitmapDecoderUtilsTest.kt`, `feature/camera/presentation/src/main/kotlin/com/oqaris/geonotecam/feature/camera/presentation/components/PhotoThumbnailButton.kt`, `feature/gallery/presentation/src/main/kotlin/com/oqaris/geonotecam/feature/gallery/presentation/components/ZoomableImage.kt`

---

## Fase 8: Navegación de Retorno del Sistema (BackHandler)

- [x] **T08: Soporte de navegación atrás del sistema (BackHandler) en pantallas secundarias y orquestador**  
  *Requisitos cubiertos:* `RF-002`, `003-RF-004`  
  *Hecho cuando:* Se integre `BackHandler` en `SettingsScreen`, `PhotoPreviewScreen` y `MainActivity`, de modo que el botón o gesto de retroceso del sistema retorne al visor de la cámara en lugar de cerrar la aplicación, y `./gradlew testDebugUnitTest ktlintCheck` compile y pase al 100% en verde.  
  *Archivos afectados:* `app/src/main/kotlin/com/oqaris/geonotecam/app/MainActivity.kt`, `feature/settings/presentation/src/main/kotlin/com/oqaris/geonotecam/feature/settings/presentation/SettingsScreen.kt`, `feature/gallery/presentation/src/main/kotlin/com/oqaris/geonotecam/feature/gallery/presentation/PhotoPreviewScreen.kt`, `feature/settings/presentation/build.gradle.kts`

---

## Fase 9: Robustez Multi-Esquema en Decodificación de Bitmaps y Manejo de Error en Visor

- [x] **T09: Soporte multi-esquema (content/file/path) en `BitmapDecoderUtils` y estado visual de error en `ZoomableImage`**  
  *Requisitos cubiertos:* `RF-008`, Principio 3 (TDD), Principio 4 (Resiliencia)  
  *Hecho cuando:* `BitmapDecoderUtils` decodifique correctamente URIs con esquema `file://`, rutas absolutas directas y URIs `content://` mediante `FileDescriptor` sin fallos por `ContentResolver`, `ZoomableImage` muestre un estado visual de error si la imagen no puede decodificarse en vez de mantener un spinner indefinido, las pruebas en `BitmapDecoderUtilsTest` cubran los esquemas, y `./gradlew :core:designsystem:testDebugUnitTest :feature:gallery:presentation:testDebugUnitTest :feature:camera:presentation:testDebugUnitTest` pase al 100% en verde.  
  *Archivos afectados:* `core/designsystem/src/main/kotlin/com/oqaris/geonotecam/core/designsystem/util/BitmapDecoderUtils.kt`, `core/designsystem/src/test/kotlin/com/oqaris/geonotecam/core/designsystem/util/BitmapDecoderUtilsTest.kt`, `feature/gallery/presentation/src/main/kotlin/com/oqaris/geonotecam/feature/gallery/presentation/components/ZoomableImage.kt`



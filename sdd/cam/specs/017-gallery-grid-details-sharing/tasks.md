# Tareas 017: Galería propia, ficha completa y compartir sin ubicación

> **Estado:** Aprobado
> **Plan:** [plan.md](plan.md) · **Especificación:** [spec.md](spec.md)

## Fase 1: Dominio y puertos

- [x] **T01** Modelos de galería, puerto ampliado y agrupación por día
  - Requisitos: RF-002, RF-003, RF-006
  - Archivos: `core/model/.../GalleryPhoto.kt`, `core/model/.../PhotoDetailInfo.kt`, `core/model/.../repository/PhotoStorageRepository.kt`, `core/testing/.../fakes/FakePhotoStorageRepository.kt`, `feature/gallery/domain/.../model/GalleryGrouping.kt`, `feature/gallery/domain/src/test/.../GalleryGroupingTest.kt`
  - Hecho cuando: la agrupación por día (zona local, orden descendente) está probada y el fake soporta listar, borrar con consentimiento y compartir.

## Fase 2: Adaptadores

- [x] **T02** Carpeta propia, listado, borrado en lote y copias para compartir
  - Requisitos: RF-001, RF-002, RF-006, RF-011
  - Archivos: `core/storage/.../mediastore/MediaStoreDataSource.kt`, `core/storage/.../fallback/PrivateStorageDataSource.kt`, `core/storage/.../share/ShareCopyDataSource.kt`, `core/storage/.../exif/ExifLocationStripper.kt`, `core/storage/.../repository/PhotoStorageRepositoryImpl.kt`, `core/storage/.../di/StorageModule.kt`, `core/storage/src/main/AndroidManifest.xml`, `core/storage/src/main/res/xml/share_paths.xml`, `core/storage/src/test/.../ExifLocationStripperTest.kt`, `core/storage/src/test/.../PhotoStorageRepositoryImplTest.kt`
  - Hecho cuando: las pruebas de quitar ubicación, carpeta en el guardado y listado privado pasan.

## Fase 3: Casos de uso y presentación

- [x] **T03** Casos de uso de galería y captura con carpeta
  - Requisitos: RF-001, RF-003, RF-005, RF-006, RF-008, RF-011
  - Archivos: `feature/gallery/domain/.../usecase/ListGalleryPhotosUseCase.kt`, `feature/gallery/domain/.../usecase/DeletePhotosUseCase.kt`, `feature/gallery/domain/.../usecase/SharePhotosUseCase.kt`, `feature/gallery/domain/.../usecase/GetPhotoDetailsUseCase.kt`, `feature/gallery/domain/.../di/GalleryDomainModule.kt`, `feature/gallery/domain/src/test/.../GetPhotoDetailsUseCaseTest.kt`, `feature/gallery/domain/src/test/.../SharePhotosUseCaseTest.kt`, `feature/camera/domain/.../usecase/CaptureAndSavePhotoUseCase.kt`, `feature/camera/domain/src/test/.../CaptureAndSavePhotoUseCaseTest.kt`
  - Hecho cuando: las pruebas de formato de coordenadas, valor inicial de compartir, límite de 100 y carpeta en la captura pasan.

- [x] **T04** Galería en rejilla con selección múltiple
  - Requisitos: RF-002, RF-003, RF-004, RF-005, RF-006, RF-012
  - Archivos: `feature/gallery/presentation/.../GalleryViewModel.kt`, `feature/gallery/presentation/.../GalleryUiState.kt`, `feature/gallery/presentation/.../GalleryScreen.kt`, `feature/gallery/presentation/.../components/GalleryThumbnail.kt`, `feature/gallery/presentation/.../components/ShareOptionsDialog.kt`, `feature/gallery/presentation/.../telemetry/GalleryAnalytics.kt`, `feature/gallery/presentation/.../di/GalleryPresentationModule.kt`, `feature/gallery/presentation/src/main/res/values*/strings.xml`, `feature/gallery/presentation/src/test/.../GalleryViewModelTest.kt`
  - Hecho cuando: las pruebas del ViewModel (carga, paginación, vacía, selección, compartir, borrar y consentimiento) pasan y el código Compose compila.

- [x] **T05** Visor con deslizamiento, ficha completa, mapa y copiar coordenadas
  - Requisitos: RF-007, RF-008, RF-009, RF-010, RF-011, RF-012
  - Archivos: `feature/gallery/presentation/.../PhotoPreviewViewModel.kt`, `feature/gallery/presentation/.../PhotoPreviewUiState.kt`, `feature/gallery/presentation/.../PhotoPreviewScreen.kt`, `feature/gallery/presentation/.../components/PhotoDetailsBottomSheet.kt`, `feature/gallery/presentation/.../telemetry/PhotoPreviewAnalytics.kt`, `feature/gallery/presentation/src/test/.../PhotoPreviewViewModelTest.kt`
  - Hecho cuando: las pruebas del ViewModel (índice y páginas, ficha de la página visible, mapa, copiar, compartir sin ubicación) pasan y el código Compose compila.

- [x] **T06** Navegación, carpeta en Ajustes, permiso en Android 8–9 y constitución
  - Requisitos: RF-001, RF-007
  - Archivos: `app/src/main/kotlin/com/oqaris/geonotecam/app/navigation/GeoNoteCamRoutes.kt`, `app/src/main/kotlin/com/oqaris/geonotecam/app/navigation/GeoNoteCamNavHost.kt`, `feature/settings/presentation/.../components/CameraSettingsSection.kt`, `feature/settings/presentation/src/main/res/values*/strings.xml`, `feature/camera/presentation/.../CameraScreen.kt`, `docs/constitution.md`
  - Hecho cuando: la app compila con la ruta de galería, la suite JVM y `ktlintCheck` están en verde.

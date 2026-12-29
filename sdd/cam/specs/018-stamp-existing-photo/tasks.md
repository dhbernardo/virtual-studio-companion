# Tareas 018: Estampar una foto existente y lanzamiento 1.0.3

> **Estado:** Aprobado
> **Plan:** [plan.md](plan.md) · **Especificación:** [spec.md](spec.md)

## Fase 1: Dominio y adaptador

- [x] **T01** Modelo de foto importada, fecha EXIF y lector
  - Requisitos: RF-001, RF-006
  - Archivos: `core/model/.../ImportedPhoto.kt`, `core/model/.../repository/PhotoStorageRepository.kt`, `core/testing/.../fakes/FakePhotoStorageRepository.kt`, `core/storage/.../exif/ExifDateParser.kt`, `core/storage/.../importing/ImportedPhotoReader.kt`, `core/storage/.../repository/PhotoStorageRepositoryImpl.kt`, `core/storage/.../di/StorageModule.kt`, `core/storage/src/test/.../ExifDateParserTest.kt`
  - Hecho cuando: las pruebas del parser (con y sin desplazamiento, vacía, ceros, mal formada) pasan y el adaptador compila.

- [x] **T02** Origen de datos y caso de uso de estampado
  - Requisitos: RF-003, RF-004, RF-005
  - Archivos: `feature/gallery/domain/.../model/ImportDataResolver.kt`, `feature/gallery/domain/.../usecase/StampExistingPhotoUseCase.kt`, `feature/gallery/domain/.../usecase/ObserveImportAvailabilityUseCase.kt`, `feature/gallery/domain/.../di/GalleryDomainModule.kt`, `feature/gallery/domain/src/test/.../ImportDataResolverTest.kt`, `feature/gallery/domain/src/test/.../StampExistingPhotoUseCaseTest.kt`
  - Hecho cuando: las pruebas del resolver y del caso de uso (datos elegidos, contador solo con éxito, configuración efectiva, carpeta) pasan.

## Fase 2: Presentación

- [x] **T03** Pantalla de importación y acción en la galería
  - Requisitos: RF-001, RF-002, RF-003, RF-004, RF-006, RF-007
  - Archivos: `feature/gallery/presentation/.../ImportPhotoViewModel.kt`, `feature/gallery/presentation/.../ImportPhotoUiState.kt`, `feature/gallery/presentation/.../ImportPhotoScreen.kt`, `feature/gallery/presentation/.../GalleryViewModel.kt`, `feature/gallery/presentation/.../GalleryUiState.kt`, `feature/gallery/presentation/.../GalleryScreen.kt`, `feature/gallery/presentation/.../telemetry/GalleryAnalytics.kt`, `feature/gallery/presentation/.../di/GalleryPresentationModule.kt`, `feature/gallery/presentation/src/main/res/values*/strings.xml`, `app/src/main/kotlin/com/oqaris/geonotecam/app/navigation/GeoNoteCamRoutes.kt`, `app/src/main/kotlin/com/oqaris/geonotecam/app/navigation/GeoNoteCamNavHost.kt`, `feature/gallery/presentation/src/test/.../ImportPhotoViewModelTest.kt`, `feature/gallery/presentation/src/test/.../GalleryViewModelTest.kt`
  - Hecho cuando: las pruebas del ViewModel de importación y de la acción de galería pasan y el código Compose compila.

## Fase 3: Lanzamiento

- [x] **T04** Versión 1.0.3, notas, privacidad, README e icono
  - Requisitos: RF-008, RF-009, RF-010, RF-011
  - Archivos: `build-logic/convention/src/main/kotlin/extensions/AndroidBuildConfig.kt`, `distribution/whatsnew/whatsnew-es-419`, `distribution/whatsnew/whatsnew-en-US`, `docs/PRIVACY_POLICY.md`, `README.md`, `docs/plan-2.0/release-notes-2.0.0.md`, `docs/plan-2.0/branding/ic_launcher_foreground.xml`, `docs/plan-2.0/branding/ic_launcher_background.xml`, `docs/plan-2.0/branding/ic_launcher_monochrome.xml`, `docs/plan-2.0/branding/README.md`, `docs/plan-2.0/implementation-notes.md`, `AGENTS.md`
  - Hecho cuando: la versión es 1.0.3/5 (antes 2.0.0; spec A-06), las notas tienen ≤ 500 caracteres por idioma, la política y el README están actualizados, los vectores del icono están entregados, la suite JVM y `ktlintCheck` están en verde.

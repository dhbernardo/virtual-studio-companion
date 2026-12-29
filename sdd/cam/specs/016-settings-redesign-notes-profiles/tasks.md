# Tareas 016: Ajustes rediseñados, notas rápidas y perfiles

> **Estado:** Aprobado
> **Plan:** [plan.md](plan.md) · **Especificación:** [spec.md](spec.md)

## Fase 1: Dominio puro y puertos

- [x] **T01** Perfiles, notas e idioma
  - Requisitos: RF-004, RF-005, RF-006, RF-007, RF-009, RF-014
  - Archivos: `core/model/.../WatermarkProfile.kt`, `core/model/.../NoteHistory.kt`, `core/model/.../AppLanguage.kt`, `core/model/.../repository/WatermarkProfileRepository.kt`, `core/model/.../repository/NoteHistoryRepository.kt`, `core/model/.../repository/AppLanguageRepository.kt`, `core/model/src/test/kotlin/com/oqaris/geonotecam/core/model/ProfileModelTest.kt`, `core/model/src/test/kotlin/com/oqaris/geonotecam/core/model/NoteHistoryTest.kt`, `core/testing/.../fakes/FakeWatermarkProfileRepository.kt`, `core/testing/.../fakes/FakeNoteHistoryRepository.kt`, `core/testing/.../fakes/FakeAppLanguageRepository.kt`
  - Hecho cuando: las pruebas cubren recientes (≤ 10, sin duplicados, vacías ignoradas), fijadas (≤ 10, primero), límite de perfiles y normalización de nombres.

## Fase 2: Adaptadores

- [x] **T02** Repositorios de perfiles y notas sobre DataStore
  - Requisitos: RF-004, RF-005, RF-006, RF-009
  - Archivos: `core/datastore/.../mapper/WatermarkProfilesMapper.kt`, `core/datastore/.../repository/WatermarkProfileRepositoryImpl.kt`, `core/datastore/.../repository/NoteHistoryRepositoryImpl.kt`, `core/datastore/.../di/DataStoreModule.kt`, `core/datastore/src/test/.../WatermarkProfileRepositoryImplTest.kt`, `core/datastore/src/test/.../NoteHistoryRepositoryImplTest.kt`
  - Hecho cuando: crear (copia del activo), renombrar, eliminar (activo → primero; último → error), activar y notas probados, incluido un archivo 1.x.

- [x] **T03** Nombre de archivo con contador
  - Requisitos: RF-011
  - Archivos: `core/storage/.../naming/PhotoFileNamer.kt`, `core/storage/.../repository/PhotoStorageRepositoryImpl.kt`, `core/storage/src/test/.../PhotoFileNamerTest.kt`
  - Hecho cuando: las pruebas cubren sin contador, con contador sin proyecto, proyecto con acentos y espacios, recorte a 20 y contador ≥ 1000.

- [x] **T04** Idioma de la app (adaptador)
  - Requisitos: RF-014
  - Archivos: `app/src/main/kotlin/com/oqaris/geonotecam/app/locale/PlatformAppLanguageRepository.kt`, `app/src/main/kotlin/com/oqaris/geonotecam/app/di/AppModule.kt`, `app/src/main/res/xml/locales_config.xml`, `app/src/main/AndroidManifest.xml`
  - Hecho cuando: el adaptador compila contra la API de la plataforma y está enlazado en Koin.

## Fase 3: Casos de uso y presentación

- [x] **T05** Casos de uso de perfiles, notas e idioma
  - Requisitos: RF-003, RF-005, RF-006, RF-007, RF-009, RF-010, RF-014
  - Archivos: `feature/settings/domain/.../usecase/ManageProfilesUseCase.kt`, `feature/settings/domain/.../usecase/ManageNotesUseCase.kt`, `feature/settings/domain/.../usecase/ManageAppLanguageUseCase.kt`, `feature/settings/domain/.../di/SettingsDomainModule.kt`, `feature/settings/domain/src/test/.../ManageProfilesUseCaseTest.kt`, `feature/settings/domain/src/test/.../ManageNotesUseCaseTest.kt`
  - Hecho cuando: las pruebas de límite remoto, copia, último perfil, reinicio de contador, guardar/aplicar nota y fijar pasan.

- [x] **T06** Cámara: chips de perfil y nota con hojas inferiores
  - Requisitos: RF-003, RF-005, RF-008, RF-017
  - Archivos: `feature/camera/presentation/.../CameraViewModel.kt`, `feature/camera/presentation/.../CameraUiState.kt`, `feature/camera/presentation/.../components/CameraTopChips.kt`, `feature/camera/presentation/.../components/ProfileSwitcherSheet.kt`, `feature/camera/presentation/.../components/QuickNoteSheet.kt`, `feature/camera/presentation/.../CameraScreen.kt`, `feature/camera/presentation/.../telemetry/CameraAnalytics.kt`, `feature/camera/presentation/src/main/res/values*/strings.xml`, `feature/camera/presentation/src/test/.../CameraViewModelTest.kt`
  - Hecho cuando: las pruebas del ViewModel (nota guardada y registrada, nota aplicada, cambio de perfil registrado) pasan y el código Compose compila.

- [x] **T07** Ajustes: pestañas, vista previa fija, perfiles, contador, Cámara y General
  - Requisitos: RF-001, RF-002, RF-006, RF-007, RF-009, RF-010, RF-012, RF-013, RF-014, RF-015, RF-016, RF-017
  - Archivos: `feature/settings/presentation/.../SettingsScreen.kt`, `feature/settings/presentation/.../SettingsTab.kt`, `feature/settings/presentation/.../SettingsViewModel.kt`, `feature/settings/presentation/.../SettingsUiState.kt`, `feature/settings/presentation/.../CameraSettingsViewModel.kt`, `feature/settings/presentation/.../GeneralSettingsViewModel.kt`, `feature/settings/presentation/.../components/ProfileSelector.kt`, `feature/settings/presentation/.../components/CounterSection.kt`, `feature/settings/presentation/.../components/CameraSettingsSection.kt`, `feature/settings/presentation/.../components/GeneralSettingsSection.kt`, `feature/settings/presentation/.../di/SettingsPresentationModule.kt`, `feature/settings/presentation/.../telemetry/SettingsAnalytics.kt`, `feature/settings/presentation/src/main/res/values*/strings.xml`, `app/src/main/kotlin/com/oqaris/geonotecam/app/navigation/GeoNoteCamNavHost.kt`, pruebas `SettingsViewModelProfilesTest`, `CameraSettingsViewModelTest`, `GeneralSettingsViewModelTest`
  - Hecho cuando: las pruebas de los tres ViewModels pasan, el código Compose compila, la suite JVM y `ktlintCheck` están en verde.

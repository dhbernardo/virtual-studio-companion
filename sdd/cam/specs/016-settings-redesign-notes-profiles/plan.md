# Plan técnico 016: Ajustes rediseñados, notas rápidas y perfiles

> **Estado:** Aprobado
> **Especificación:** [spec.md](spec.md) · **Constitución:** `docs/constitution.md`

## 1. Resumen del enfoque

- **Modelos puros** (`:core:model`): `WatermarkProfile`, `WatermarkProfiles`, `ProfileRules` (límite y nombre), `NoteHistory` (recientes ≤ 10 sin duplicados, fijadas ≤ 10), `AppLanguage`, `PhotoFileNamer`-independiente.
- **Puertos nuevos** (A-01): `WatermarkProfileRepository` y `NoteHistoryRepository`, implementados en `:core:datastore` sobre el mismo `DataStore<WatermarkPreferences>` (campos 11–14 ya existentes, sin cambio de esquema); `AppLanguageRepository` con adaptador `PlatformAppLanguageRepository` en `app/` (`LocaleManager`, Android 13+).
- **Casos de uso** (`:feature:settings:domain`): `ManageProfilesUseCase` (límite min(5, remoto), copia del activo, último perfil, reinicio del contador), `ManageNotesUseCase` (guardar/aplicar nota en el perfil activo + recientes, fijar), `ManageAppLanguageUseCase`.
- **Nombre de archivo**: `PhotoFileNamer` puro en `:core:storage` con `metadata.sequence` y `metadata.projectName` (spec 015).
- **Ajustes**: `SettingsScreen` con selector de perfil, vista previa fija (Campos/Estilo), `TabRow` y una `LazyColumn` por pestaña. Tres ViewModels: `SettingsViewModel` (marca y perfiles), `CameraSettingsViewModel`, `GeneralSettingsViewModel`.
- **Cámara**: chips «perfil» y «Nota» bajo la barra superior con hojas inferiores (`GeoNoteCamBottomSheet`).

## 2. Componentes existentes a reutilizar

| Componente existente | Ubicación | Para qué se usa aquí |
|----------------------|-----------|----------------------|
| `WatermarkPreferences` (profiles, active_profile_id, recent/pinned_notes, photo_counter) | spec 011 | Persistencia sin cambio de esquema |
| `WatermarkPreferencesMapper` (`activeProfile`, `withActiveConfig`, `withPhotoCounter`) | specs 011/015 | Base de las operaciones de perfiles |
| `CameraPreferences`/`AppPreferences` + casos de uso Observe/Update | spec 011 | Pestañas Cámara y General |
| Secciones de la spec 015 (`WatermarkStyleSection`, `WatermarkFormatSection`, `ExtraFieldsSection`, `FieldOrderSection`, `WatermarkPreviewSection`) | `:feature:settings:presentation` | Contenido de Campos y Estilo |
| `GeoNoteCamBottomSheet`, `GeoNoteCamChip`, `GeoNoteCamSegmented`, `GeoNoteCamSwitchRow` | spec 010 | Hojas y controles |
| `SettingsRoute(tab)` | spec 011 | Pestaña inicial desde la navegación |
| `res/raw/ofl_archivo.txt`, `ofl_ibm_plex_mono.txt` | spec 010 | Licencias de fuentes |

## 3. Diseño

```text
core/model/.../WatermarkProfile.kt          (nuevo) WatermarkProfile, WatermarkProfiles, ProfileRules, ProfileError/ProfileException
core/model/.../NoteHistory.kt               (nuevo)
core/model/.../AppLanguage.kt               (nuevo)
core/model/.../repository/WatermarkProfileRepository.kt, NoteHistoryRepository.kt, AppLanguageRepository.kt (nuevos)
core/testing/.../FakeWatermarkProfileRepository.kt, FakeNoteHistoryRepository.kt, FakeAppLanguageRepository.kt (nuevos)
core/datastore/.../mapper/WatermarkProfilesMapper.kt (nuevo), repository/WatermarkProfileRepositoryImpl.kt, NoteHistoryRepositoryImpl.kt (nuevos), di
core/storage/.../naming/PhotoFileNamer.kt   (nuevo) + PhotoStorageRepositoryImpl (usa el nombre)
feature/settings/domain/.../ManageProfilesUseCase.kt, ManageNotesUseCase.kt, ManageAppLanguageUseCase.kt (nuevos), di
feature/settings/presentation/
  SettingsScreen.kt (pestañas), SettingsTab.kt, SettingsViewModel.kt (+perfiles, contador, pestaña),
  CameraSettingsViewModel.kt, GeneralSettingsViewModel.kt (nuevos), components/ProfileSelector.kt,
  components/CameraSettingsSection.kt, components/GeneralSettingsSection.kt, components/CounterSection.kt, telemetry
feature/camera/presentation/
  CameraViewModel.kt (+perfiles y notas), CameraUiState.kt, components/CameraTopChips.kt,
  components/ProfileSwitcherSheet.kt, components/QuickNoteSheet.kt, CameraScreen.kt, telemetry
app/  locale/PlatformAppLanguageRepository.kt, di/AppModule.kt, res/xml/locales_config.xml, AndroidManifest.xml, navigation
```

- **Perfiles en el mapper**: `profiles(preferences)` (si el archivo es 1.x, un perfil predeterminado con su configuración), `withNewProfile(prefs, id, name)` (copia la configuración del activo, contador a 0, lo activa), `withRenamedProfile`, `withoutProfile` (si era el activo, activa el primero restante), `withActiveProfile`. Todas pasan primero por `withActiveConfig(prefs, toDomain(prefs))` cuando el archivo aún no es v2.
- **Notas**: `NoteHistory.withRecent(note)` recorta, ignora vacías, mueve al inicio y limita a 10; `withPinned(note, true)` falla si ya hay 10 fijadas; `suggestions` = fijadas + recientes no fijadas.
- **`ManageNotesUseCase.saveNote(note)`**: recorta y limita al máximo remoto; actualiza `customNote` (y `isNoteEnabled = true` si no está vacía) del perfil activo y la añade a recientes.
- **`PhotoFileNamer.fileName(timestamp, sequence, project, zone)`**: sin secuencia `IMG_yyyyMMdd_HHmmss.jpg`; con secuencia `IMG_[SLUG_]NNN.jpg` donde SLUG = proyecto sin diacríticos, mayúsculas, no alfanumérico → `_`, colapsado, ≤ 20; NNN con al menos 3 dígitos.
- **Ajustes**: `SettingsTab { FIELDS, STYLE, CAMERA, GENERAL }`; `SettingsScreen(initialTab)`. Campos: campos visibles, campos adicionales, nota, contador (valor + reinicio con diálogo), orden, restablecer. Estilo: estilo, posición, formatos, logo. Cámara: segmentados/interruptores sobre `CameraPreferences`. General: tema, colores del sistema (SDK ≥ 31), idioma (si `isSupported`), compartir sin ubicación, Acerca de (versión con `PackageManager`, enlace de privacidad, diálogo de licencias con los textos OFL).
- **Cámara**: `CameraTopChips` (chip con el nombre del perfil activo y chip «Nota»); `ProfileSwitcherSheet` (lista con selección); `QuickNoteSheet` (campo + contador con límite remoto + chips de sugerencias con fijar/desfijar por pulsación larga).

## 4. Trazabilidad

| Requisito | Componentes que lo implementan | Prueba que lo demuestra |
|-----------|--------------------------------|-------------------------|
| RF-001 | `SettingsTab`, `SettingsScreen`, `SettingsViewModel.onTabSelected` | `SettingsViewModelProfilesTest.tabSelection_isTrackedAndStored` |
| RF-002 | `SettingsScreen` (vista previa fuera de la `LazyColumn`) | Compilación Compose + validación local |
| RF-003 | `ManageNotesUseCase.saveNote`, `CameraViewModel.onSaveQuickNote`, `QuickNoteSheet` | `ManageNotesUseCaseTest.saveNote_updatesActiveProfileAndRecents`, `CameraViewModelTest.quickNote_isSavedAndTracked` |
| RF-004 | `NoteHistory.withRecent` | `NoteHistoryTest` |
| RF-005 | `NoteHistory.withPinned`, `ManageNotesUseCase.applyNote/setPinned` | `NoteHistoryTest.pinned_comeFirstAndAreLimited`, `ManageNotesUseCaseTest.applyNote` |
| RF-006 | `ManageProfilesUseCase`, `WatermarkProfilesMapper`, `ProfileSelector` | `WatermarkProfileRepositoryImplTest`, `ManageProfilesUseCaseTest.create_copiesActive` |
| RF-007 | `ProfileRules.limitFor`, `ManageProfilesUseCase.create` | `ManageProfilesUseCaseTest.limitReached_isRejected` |
| RF-008 | `CameraViewModel.onSwitchProfile`, `ProfileSwitcherSheet` | `CameraViewModelTest.switchProfile_activatesAndTracks` |
| RF-009 | `withoutProfile`, `ManageProfilesUseCase.delete` | `WatermarkProfileRepositoryImplTest.deleteActive_activatesFirst`, `ManageProfilesUseCaseTest.deleteLast_isRejected` |
| RF-010 | `ManageProfilesUseCase.resetCounter`, `CounterSection` | `SettingsViewModelProfilesTest.resetCounter_setsZero` |
| RF-011 | `PhotoFileNamer`, `PhotoStorageRepositoryImpl` | `PhotoFileNamerTest` |
| RF-012 | `CameraSettingsViewModel`, `CameraSettingsSection` | `CameraSettingsViewModelTest` |
| RF-013 | `GeneralSettingsViewModel`, `MainActivity` (ya observa `AppPreferences`) | `GeneralSettingsViewModelTest.theme_isPersisted` |
| RF-014 | `AppLanguageRepository`, `PlatformAppLanguageRepository`, `locales_config.xml` | `GeneralSettingsViewModelTest.language_isAppliedOnlyWhenSupported` + validación local |
| RF-015 | `GeneralSettingsViewModel.onShareWithoutLocationChange` | `GeneralSettingsViewModelTest.shareWithoutLocation_isPersisted` |
| RF-016 | `GeneralSettingsSection` (Acerca de, licencias) | Compilación Compose + validación local |
| RF-017 | `CameraAnalytics`, `SettingsAnalytics` | `CameraViewModelTest.quickNote_isSavedAndTracked`, `SettingsViewModelProfilesTest.profileCreated_isTracked` |

## 5. Contratos

```kotlin
// :core:model
data class WatermarkProfile(val id: String, val name: String, val photoCounter: Int)
data class WatermarkProfiles(val profiles: List<WatermarkProfile>, val activeProfileId: String) { val active: WatermarkProfile? }
object ProfileRules { const val MAX_NAME_LENGTH = 24; fun limitFor(remote: RemoteAppConfig): Int; fun normalizeName(name: String): String? }
sealed interface ProfileError { LimitReached; LastProfile; InvalidName; NotFound }
class ProfileException(val error: ProfileError) : Exception()
data class NoteHistory(val recent: List<String> = emptyList(), val pinned: List<String> = emptyList()) {
    fun withRecent(note: String): NoteHistory; fun withPinned(note: String, pinned: Boolean): NoteHistory?; val suggestions: List<String> }
enum class AppLanguage(val tag: String?) { SYSTEM(null), SPANISH("es"), ENGLISH("en") }
interface WatermarkProfileRepository { fun observeProfiles(): Flow<WatermarkProfiles>
    suspend fun createProfile(name: String): AppResult<String>; suspend fun renameProfile(id: String, name: String): AppResult<Unit>
    suspend fun deleteProfile(id: String): AppResult<Unit>; suspend fun setActiveProfile(id: String): AppResult<Unit> }
interface NoteHistoryRepository { fun observeNoteHistory(): Flow<NoteHistory>
    suspend fun updateNoteHistory(transform: (NoteHistory) -> NoteHistory): AppResult<Unit> }
interface AppLanguageRepository { fun isSupported(): Boolean; fun currentLanguage(): AppLanguage; fun setLanguage(language: AppLanguage) }

// :core:storage
object PhotoFileNamer { fun fileName(timestamp: Instant, sequence: Int?, projectName: String?, zoneId: ZoneId): String }
```

## 6. Modelo de datos

Sin cambios de esquema: se usan `profiles` (11), `active_profile_id` (12), `recent_notes` (13), `pinned_notes` (14) y `WatermarkProfileProto.photo_counter` (4). Los ids de perfil nuevos son UUID.

## 7. Decisiones

### D-01: Puertos separados sobre el mismo DataStore
- **Elegido:** `WatermarkProfileRepository` y `NoteHistoryRepository` con implementación en `:core:datastore`.
- **Descartado:** ampliar `SettingsRepository` (mezclaría la configuración del perfil activo con la gestión de perfiles).
- **Motivo:** responsabilidades claras y fakes simples; una sola fuente de verdad en disco.

### D-02: Tres ViewModels en Ajustes
- **Elegido:** `SettingsViewModel` (marca y perfiles), `CameraSettingsViewModel`, `GeneralSettingsViewModel`.
- **Descartado:** un único ViewModel con más de 15 dependencias.
- **Motivo:** pruebas pequeñas y recomposición acotada por pestaña.

### D-03: Idioma con `LocaleManager` de la plataforma
- **Elegido:** `LocaleManager.applicationLocales` en Android 13+ desde un adaptador en `app/`.
- **Descartado:** AppCompat (`AppCompatDelegate.setApplicationLocales`) por añadir una dependencia solo para esto (P8).
- **Motivo:** la opción solo se ofrece en Android 13+ (RF-014).

### D-04: Versión leída del `PackageManager`
- **Elegido:** `packageManager.getPackageInfo(packageName, 0).versionName` en la sección Acerca de.
- **Descartado:** pasar `BuildConfig` del módulo app a la feature.
- **Motivo:** sin acoplar la feature al módulo de la app.

## 8. Riesgos

| Riesgo | Impacto | Mitigación |
|--------|---------|------------|
| Cambiar de perfil durante una captura | Bajo | La captura lee la configuración al empezar; el contador se confirma en el perfil activo del momento de guardar (documentado) |
| Pestañas con mucho contenido en pantallas pequeñas | Bajo | `LazyColumn` por pestaña y vista previa compacta (alto máximo) |
| Fabricantes con `LocaleManager` defectuoso | Bajo | La opción solo cambia el idioma de la app; el sistema sigue intacto |

## 9. Estrategia de pruebas

- **Unitarias:** `ProfileModelTest`, `NoteHistoryTest`, `WatermarkProfileRepositoryImplTest`, `NoteHistoryRepositoryImplTest`, `PhotoFileNamerTest`, `ManageProfilesUseCaseTest`, `ManageNotesUseCaseTest`, `SettingsViewModelProfilesTest`, `CameraSettingsViewModelTest`, `GeneralSettingsViewModelTest`, `CameraViewModelTest` (notas y perfiles).
- **Integración:** en dispositivo (pestañas, hojas, idioma en Android 13+, nombres de archivo en la galería).
- **De extremo a extremo:** no aplica (F-43).

## 10. Cumplimiento de la constitución

| Principio | Cómo lo cumple este plan |
|-----------|--------------------------|
| P1 | Perfiles, notas, reglas y nombres de archivo en Kotlin puro; `LocaleManager` en un adaptador |
| P2 | Spec, plan y tareas aprobados antes del código |
| P3 | Pruebas primero en modelos, mapper, casos de uso y ViewModels |
| P4 | Errores de perfiles y notas sin cierre: aviso y `CrashReporter` |
| P5 | Todos los textos nuevos en strings ES/EN |
| P6 | Repositorios, casos de uso y ViewModels con Koin DSL |
| P7 | DataStore en `Dispatchers.IO`; listas perezosas por pestaña |
| P8 | Sin dependencias nuevas |
| P9 | Commit `feat(settings)` |
| P10 | Eventos `quick_note_saved`, `profile_created`, `profile_switched`, `settings_tab_selected` en `telemetry/` de cada feature |

## 11. Auditoría de consistencia

**Resultado:** APROBADA
**Fecha:** 2026-10-25

| Comprobación | Resultado | Observaciones |
|--------------|-----------|---------------|
| Cada requisito de spec.md tiene diseño y prueba | Sí | RF-002, RF-014 y RF-016 se completan en dispositivo |
| Nada del plan excede el alcance de spec.md | Sí | Carpeta de guardado y compartir en 017 |
| Ningún principio de la constitución se incumple | Sí | |
| El stack usado está autorizado | Sí | APIs de plataforma |
| Se reutiliza lo existente; no hay abstracciones duplicadas | Sí | Secciones de la spec 015 reubicadas |
| Cada caso límite y cada RNF tiene respuesta | Sí | |

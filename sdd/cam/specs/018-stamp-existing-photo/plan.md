# Plan técnico 018: Estampar una foto existente y lanzamiento 1.0.3

> **Estado:** Aprobado
> **Especificación:** [spec.md](spec.md) · **Constitución:** `docs/constitution.md`

## 1. Resumen del enfoque

- **Lectura de la foto**: `PhotoStorageRepository.readPhotoForStamping(uri)` devuelve `ImportedPhoto` (bytes, dimensiones, orientación EXIF, fecha EXIF con desplazamiento y coordenadas EXIF). Adaptador `ImportedPhotoReader` en `:core:storage` con `ExifDateParser` puro.
- **Decisión de datos pura**: `ImportDataResolver` (en `:feature:gallery:domain`) elige el origen por defecto y resuelve fecha y ubicación con avisos de datos faltantes.
- **Estampado**: `StampExistingPhotoUseCase` aplica la configuración efectiva del perfil activo (remoto, logo, contador), las etiquetas y la calidad JPEG; guarda la copia en la carpeta propia y confirma el contador solo si se guardó.
- **Presentación**: acción «Estampar foto existente» en la galería (si el remoto la habilita) → selector de fotos → `ImportPhotoScreen` con vista previa fiel (misma spec de layout) y selector de origen → visor con la copia.
- **Lanzamiento**: `versionName` 1.0.3 / `versionCode` 5 (spec A-06), notas ES/EN, política de privacidad, README, notas de versión y vectores del icono recoloreado en `docs/plan-2.0/branding/`.

## 2. Componentes existentes a reutilizar

| Componente existente | Ubicación | Para qué se usa aquí |
|----------------------|-----------|----------------------|
| `WatermarkEngine`, `RenderOptions`, `WatermarkConfig.effectiveFor` | specs 012/015 | Estampado con plantilla, logo y etiquetas |
| `SettingsRepository` (contador), `LogoRepository`, `RemoteConfigRepository` | spec 015 | Perfil activo, logo, `isImportEnabled` |
| `CameraPreferencesRepository` (`jpegQuality`, `saveLocation`) | specs 012/017 | Calidad y carpeta de la copia |
| `LocationRepository` | 1.x | Ubicación y dirección actuales o de las coordenadas EXIF |
| `WatermarkTextBuilder`, `WatermarkSpecOverlay`, `rememberWatermarkLabels`, `rememberLogoBitmap` | specs 012/015 | Vista previa fiel |
| `GalleryScreen`, navegación tipada | specs 011/017 | Entrada y salida del flujo |

## 3. Diseño

```text
core/model/.../ImportedPhoto.kt                     (nuevo)
core/model/.../repository/PhotoStorageRepository.kt (modificado: readPhotoForStamping)
core/testing/.../FakePhotoStorageRepository.kt      (modificado)
core/storage/.../exif/ExifDateParser.kt             (nuevo, puro) ; importing/ImportedPhotoReader.kt (nuevo) ; PhotoStorageRepositoryImpl, di
feature/gallery/domain/.../model/ImportDataResolver.kt (nuevo, puro)
feature/gallery/domain/.../usecase/StampExistingPhotoUseCase.kt (nuevo), ObserveImportAvailabilityUseCase.kt (nuevo), di
feature/gallery/presentation/ ImportPhotoScreen.kt, ImportPhotoViewModel.kt, ImportPhotoUiState.kt (nuevos),
  GalleryScreen/GalleryViewModel (acción importar), telemetry/GalleryAnalytics.kt, strings
app/ navigation (ImportPhotoRoute)
build-logic/.../AndroidBuildConfig.kt (1.0.3 / 5)
distribution/whatsnew/*, docs/PRIVACY_POLICY.md, README.md, docs/plan-2.0/release-notes-1.0.3.md, docs/plan-2.0/branding/*
```

- **`ExifDateParser.parse(dateTime, offset, zone)`**: `yyyy:MM:dd HH:mm:ss` (+ `±hh:mm` opcional) → `Instant`; vacío, `0000:00:00 00:00:00` o mal formado → nulo.
- **`ImportedPhotoReader.read(uri)`**: lee los bytes (selector de fotos o `file://`), dimensiones con `inJustDecodeBounds`, `ExifInterface(stream)` para orientación (`rotationDegrees`), fecha original (o `DateTime`) y GPS. Sin dimensiones → error de decodificación.
- **`ImportDataResolver`**: `defaultSource(imported)` = `PHOTO` si hay fecha o coordenadas EXIF, si no `CURRENT`; `resolve(source, imported, now, current)` → `ResolvedImportData(timestamp, coordinates, isTimestampFallback, isLocationMissing)`.
- **`StampExistingPhotoUseCase`**: `load(uri)`, `currentCoordinates()`, `resolveAddress(coordinates)`, `observePreviewConfig()` (configuración efectiva), `observeLogoPath()` e `invoke(imported, resolved, address, labels)` → `SavedPhoto`. Registra en `CrashReporter` las degradaciones (sin ubicación actual, logo omitido, respaldo privado).
- **Vista previa**: imagen submuestreada a ≤ 1440 px y rotada según EXIF dentro de un contenedor con la proporción final; encima `WatermarkSpecOverlay` con el contenido construido con los datos resueltos.

## 4. Trazabilidad

| Requisito | Componentes que lo implementan | Prueba que lo demuestra |
|-----------|--------------------------------|-------------------------|
| RF-001 | `GalleryScreen` (selector), `ImportPhotoViewModel.load`, `ImportPhotoScreen` | `ImportPhotoViewModelTest.load_showsPreviewData` |
| RF-002 | `ObserveImportAvailabilityUseCase`, `GalleryViewModel` | `GalleryViewModelTest.importAction_followsRemoteFlag` |
| RF-003 | `ImportDataResolver`, `ImportPhotoViewModel.onDataSourceChange` | `ImportDataResolverTest`, `ImportPhotoViewModelTest.currentSource_usesNowAndLocation` |
| RF-004 | `ImportDataResolver` (avisos), `ImportPhotoScreen` | `ImportDataResolverTest.missingDataFallsBack` |
| RF-005 | `StampExistingPhotoUseCase`, `PhotoStorageRepository.savePhoto` | `StampExistingPhotoUseCaseTest.stamp_savesCopyWithChosenData` |
| RF-006 | `ImportedPhotoReader` (error), `ImportPhotoViewModel` | `ImportPhotoViewModelTest.unreadableImage_showsError` |
| RF-007 | `GalleryAnalytics.trackPhotoImported` | `ImportPhotoViewModelTest.save_tracksDataSource` |
| RF-008 | `AndroidBuildConfig` | `AppConfigurationTest` + validación local |
| RF-009 | `distribution/whatsnew/*` | Revisión de longitud en las notas de implementación |
| RF-010 | `docs/PRIVACY_POLICY.md` | Revisión |
| RF-011 | `docs/plan-2.0/branding/*` | Validación local al copiar al submódulo de marca |

## 5. Contratos

```kotlin
// :core:model
data class ImportedPhoto(val photo: CapturedPhoto, val photoTimestamp: Instant?, val photoCoordinates: LocationCoordinates?)
interface PhotoStorageRepository { …; suspend fun readPhotoForStamping(uri: String): AppResult<ImportedPhoto> }

// :feature:gallery:domain
enum class ImportDataSource { PHOTO, CURRENT }
data class ResolvedImportData(val timestamp: Instant, val coordinates: LocationCoordinates?, val isTimestampFallback: Boolean, val isLocationMissing: Boolean)
object ImportDataResolver {
    fun defaultSource(imported: ImportedPhoto): ImportDataSource
    fun resolve(source: ImportDataSource, imported: ImportedPhoto, now: Instant, currentCoordinates: LocationCoordinates?): ResolvedImportData }
class StampExistingPhotoUseCase { suspend fun load(uri: String): AppResult<ImportedPhoto>; suspend fun currentCoordinates(): LocationCoordinates?
    suspend fun resolveAddress(coordinates: LocationCoordinates): LocationAddress?; fun observePreviewConfig(): Flow<WatermarkConfig>
    fun observeLogoPath(): Flow<String?>
    suspend operator fun invoke(imported: ImportedPhoto, resolved: ResolvedImportData, address: LocationAddress?, labels: WatermarkLabels): AppResult<SavedPhoto> }
```

## 6. Modelo de datos

Sin cambios de esquema.

## 7. Decisiones

### D-01: Caso de uso propio en la galería
- **Elegido:** `StampExistingPhotoUseCase` en `:feature:gallery:domain` (A-02).
- **Descartado:** reutilizar `CaptureAndSavePhotoUseCase` (acoplaría la galería a la feature de cámara y mezclaría captura con importación).
- **Motivo:** fronteras entre features; el flujo difiere (sin rumbo, espejo ni cámara).

### D-02: Selector de fotos sin permisos
- **Elegido:** `PickVisualMedia` (solo imágenes) con permiso temporal sobre la URI elegida.
- **Descartado:** permiso `READ_MEDIA_IMAGES`.
- **Motivo:** privacidad y política de Google Play (RNF-002).

### D-03: Icono entregado como recursos en `docs/`
- **Elegido:** vectores recoloreados en `docs/plan-2.0/branding/` para copiar al submódulo de marca.
- **Descartado:** modificar el submódulo desde esta sesión (sin acceso al repositorio de marca).
- **Motivo:** A-03; queda como validación local.

## 8. Riesgos

| Riesgo | Impacto | Mitigación |
|--------|---------|------------|
| Fechas EXIF con zona desconocida | Bajo | Se interpreta en la zona del dispositivo y se muestra en la confirmación |
| Imágenes enormes (100 MP) | Medio | Vista previa submuestreada; el motor reduce por memoria y lo avisa (spec 012) |
| GPS falso en EXIF | Bajo | El origen de cada dato se muestra antes de guardar |

## 9. Estrategia de pruebas

- **Unitarias:** `ExifDateParserTest`, `ImportDataResolverTest`, `StampExistingPhotoUseCaseTest`, `ImportPhotoViewModelTest`, `GalleryViewModelTest` (acción importar).
- **Integración:** en dispositivo (fotos de otra cámara con y sin GPS, HEIF, orientación 90°, Android 9 y 14).
- **De extremo a extremo:** no aplica (F-43).

## 10. Cumplimiento de la constitución

| Principio | Cómo lo cumple este plan |
|-----------|--------------------------|
| P1 | Resolver de datos y caso de uso en Kotlin puro; lectura de imagen y EXIF en `:core:storage` |
| P2 | Spec, plan y tareas aprobados antes del código |
| P3 | Pruebas primero en parser, resolver, caso de uso y ViewModel |
| P4 | Sin ubicación, logo ilegible o respaldo privado: degradación con aviso y `CrashReporter.log` |
| P5 | Textos nuevos en strings ES/EN; notas de lanzamiento en ambos idiomas |
| P6 | Casos de uso y ViewModel con Koin DSL |
| P7 | Lectura y estampado en `Dispatchers.IO`/`Default`; vista previa submuestreada |
| P8 | Sin dependencias nuevas |
| P9 | Commits `feat(gallery)` y `chore(release)` |
| P10 | Evento `photo_imported` en `telemetry/` de la galería |

## 11. Auditoría de consistencia

**Resultado:** APROBADA
**Fecha:** 2026-10-25

| Comprobación | Resultado | Observaciones |
|--------------|-----------|---------------|
| Cada requisito de spec.md tiene diseño y prueba | Sí | RF-009 a RF-011 se verifican por revisión y en local |
| Nada del plan excede el alcance de spec.md | Sí | Capturas de tienda fuera |
| Ningún principio de la constitución se incumple | Sí | |
| El stack usado está autorizado | Sí | APIs de plataforma |
| Se reutiliza lo existente; no hay abstracciones duplicadas | Sí | Motor, vista previa y puertos existentes |
| Cada caso límite y cada RNF tiene respuesta | Sí | |

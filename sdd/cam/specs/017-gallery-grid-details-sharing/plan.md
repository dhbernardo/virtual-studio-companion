# Plan técnico 017: Galería propia, ficha completa y compartir sin ubicación

> **Estado:** Aprobado
> **Especificación:** [spec.md](spec.md) · **Constitución:** `docs/constitution.md`

## 1. Resumen del enfoque

- **Carpeta propia**: `PhotoStorageRepository.savePhoto(photo, metadata, saveLocation)`; `MediaStoreDataSource` usa `RELATIVE_PATH` (Android 10+) o la ruta `DATA` bajo `DCIM`/`Pictures` (Android 8–9, con permiso de almacenamiento pedido junto a la cámara).
- **Galería**: `PhotoStorageRepository.listPhotos(offset, limit)` combina MediaStore (carpetas propias) y el almacenamiento privado, ordenados por fecha; `GalleryGrouping` (puro) agrupa por día; `GalleryScreen` con `LazyVerticalGrid`, cabeceras por día, selección múltiple, compartir y eliminar.
- **Borrado en lote**: `deletePhotos(uris)` devuelve las borradas y las que requieren consentimiento; la pantalla lanza `MediaStore.createDeleteRequest` y confirma con `confirmDeleted(uris)`.
- **Visor**: `HorizontalPager` en `PhotoPreviewScreen` sobre la lista de la galería (`ZoomableImage` existente, solo la página visible y vecinas).
- **Ficha**: `PhotoDetailInfo` con latitud y longitud; `GetPhotoDetailsUseCase` formatea las coordenadas con el formato del perfil activo; acciones «Abrir en mapa» (`geo:`) y «Copiar coordenadas».
- **Compartir sin ubicación**: `createShareCopies(uris, stripLocation)` copia a `cacheDir/share`, quita GPS/dirección con `ExifLocationStripper` y devuelve URIs de `FileProvider`; limpia las copias anteriores.

## 2. Componentes existentes a reutilizar

| Componente existente | Ubicación | Para qué se usa aquí |
|----------------------|-----------|----------------------|
| `MediaStoreDataSource`, `PrivateStorageDataSource`, `PhotoStorageRepositoryImpl` | `:core:storage` | Guardado con carpeta, listado y borrado |
| `ExifMetadataReader`/`Writer`, `XmpPacket` | spec 015 | Ficha completa y quitar ubicación |
| `SaveLocation` en `CameraPreferences` | spec 011 | Carpeta elegida |
| `AppPreferences.isShareWithoutLocationDefault` | spec 016 | Valor inicial de «Quitar ubicación» |
| `CoordinateFormatter`, `HeadingFormatter`, `rememberWatermarkLabels` | spec 015 | Coordenadas y rumbo en la ficha |
| `ZoomableImage`, `PhotoDetailsBottomSheet`, `PhotoPreviewViewModel` | `:feature:gallery:presentation` | Visor y ficha ampliados |
| `CameraSettingsSection` | spec 016 | Opción de carpeta |

## 3. Diseño

```text
core/model/.../GalleryPhoto.kt             (nuevo) GalleryPhoto, GalleryPage, DeleteResult
core/model/.../PhotoDetailInfo.kt          (modificado: latitude, longitude)
core/model/.../repository/PhotoStorageRepository.kt (modificado: saveLocation, listPhotos, deletePhotos, confirmDeleted, createShareCopies)
core/testing/.../FakePhotoStorageRepository.kt (modificado)
core/storage/.../mediastore/MediaStoreDataSource.kt (carpeta, listado, borrado con consentimiento)
core/storage/.../fallback/PrivateStorageDataSource.kt (listado)
core/storage/.../share/ShareCopyDataSource.kt (nuevo), exif/ExifLocationStripper.kt (nuevo)
core/storage/.../repository/PhotoStorageRepositoryImpl.kt, di, AndroidManifest.xml (FileProvider), res/xml/share_paths.xml
feature/camera/domain/.../CaptureAndSavePhotoUseCase.kt (carpeta) ; feature/camera/presentation/.../CameraScreen.kt (permiso Android ≤ 9)
feature/gallery/domain/.../model/GalleryGrouping.kt (nuevo, puro)
feature/gallery/domain/.../usecase/ListGalleryPhotosUseCase.kt, DeletePhotosUseCase.kt, SharePhotosUseCase.kt (nuevos), GetPhotoDetailsUseCase.kt (formato)
feature/gallery/presentation/ GalleryScreen.kt, GalleryViewModel.kt, GalleryUiState.kt, components/GalleryThumbnail.kt,
  components/ShareOptionsDialog.kt, PhotoPreviewScreen.kt (pager), PhotoPreviewViewModel.kt, components/PhotoDetailsBottomSheet.kt, telemetry
feature/settings/presentation/.../CameraSettingsSection.kt (carpeta)
app/ navigation (GalleryRoute), docs/constitution.md (P4)
```

- **`listPhotos(offset, limit)`**: consulta MediaStore (`_ID`, `DISPLAY_NAME`, `DATE_TAKEN`) filtrando `RELATIVE_PATH IN ('DCIM/GeoNoteCam/', 'Pictures/GeoNoteCam/')` (Android 10+) o `DATA LIKE '%/DCIM/GeoNoteCam/%' OR … Pictures/GeoNoteCam` (8–9), más los archivos de `getExternalFilesDir(PICTURES)`; une, ordena por fecha descendente y devuelve la página con `hasMore`.
- **`GalleryGrouping.group(photos, zone)`**: secciones `(LocalDate, fotos)` en orden; la UI rotula «Hoy», «Ayer» o la fecha larga.
- **`deletePhotos`**: borra las privadas con `File.delete`; en MediaStore intenta `delete`; si lanza `RecoverableSecurityException` (Android 10+) la URI pasa a `needsConsent`.
- **`createShareCopies(uris, stripLocation)`**: vacía `cacheDir/share`, copia cada foto con su nombre, si `stripLocation` borra las etiquetas GPS e ImageDescription y reescribe el XMP sin dirección; devuelve `content://<applicationId>.fileprovider/share/<nombre>`.
- **Visor**: `PhotoPreviewViewModel.loadPhoto(uri)` carga páginas de la galería hasta encontrar la URI (si no está, lista de una sola foto); `onPageChanged(index)` carga la ficha de la foto visible; pide más páginas cerca del final.

## 4. Trazabilidad

| Requisito | Componentes que lo implementan | Prueba que lo demuestra |
|-----------|--------------------------------|-------------------------|
| RF-001 | `CaptureAndSavePhotoUseCase` (carpeta), `MediaStoreDataSource`, `CameraSettingsSection` | `CaptureAndSavePhotoUseCaseTest.saveLocation_isPassedToStorage`, `PhotoStorageRepositoryImplTest.savePhoto_usesRelativePath` |
| RF-002 | `listPhotos`, `GalleryGrouping`, `GalleryScreen`, `GalleryThumbnail` | `GalleryGroupingTest`, `GalleryViewModelTest.loads_firstPageGroupedByDay` |
| RF-003 | `GalleryViewModel.onLoadMore` | `GalleryViewModelTest.loadMore_appendsUntilExhausted` |
| RF-004 | `GalleryUiState.isEmpty`, `GalleryScreen` | `GalleryViewModelTest.empty_isExposed` |
| RF-005 | `GalleryViewModel` (selección, compartir, borrar) | `GalleryViewModelTest.selection_shareAndDelete` |
| RF-006 | `deletePhotos` (`needsConsent`), `GalleryScreen` (`createDeleteRequest`), `confirmDeleted` | `GalleryViewModelTest.deleteNeedingConsent_waitsForConfirmation` |
| RF-007 | `PhotoPreviewViewModel` (lista, página), `HorizontalPager` | `PhotoPreviewViewModelTest.loadPhoto_locatesIndexAndPages` |
| RF-008 | `ExifMetadataReader`, `PhotoDetailInfo`, `GetPhotoDetailsUseCase`, `PhotoDetailsBottomSheet` | `GetPhotoDetailsUseCaseTest.coordinates_useActiveProfileFormat` |
| RF-009 | `PhotoPreviewViewModel.onOpenMap` + intent `geo:` | `PhotoPreviewViewModelTest.openMap_emitsGeoEventAndTracks` |
| RF-010 | `PhotoPreviewViewModel.onCopyCoordinates` | `PhotoPreviewViewModelTest.copyCoordinates_emitsFormattedText` |
| RF-011 | `SharePhotosUseCase`, `ShareCopyDataSource`, `ExifLocationStripper`, `ShareOptionsDialog` | `ExifLocationStripperTest`, `SharePhotosUseCaseTest` |
| RF-012 | `GalleryAnalytics`, `PhotoPreviewAnalytics` | `GalleryViewModelTest.selection_shareAndDelete`, `PhotoPreviewViewModelTest.openMap_emitsGeoEventAndTracks` |

## 5. Contratos

```kotlin
// :core:model
data class GalleryPhoto(val uri: String, val displayName: String, val timestamp: Instant, val isPrivateFallback: Boolean = false)
data class GalleryPage(val photos: List<GalleryPhoto>, val hasMore: Boolean)
data class DeleteResult(val deleted: List<String>, val needsConsent: List<String>)
interface PhotoStorageRepository {
    suspend fun savePhoto(photo: WatermarkedPhoto, metadata: WatermarkMetadata, saveLocation: SaveLocation = SaveLocation.DCIM_GEONOTECAM): AppResult<SavedPhoto>
    suspend fun deletePhoto(uri: String): AppResult<Unit>
    suspend fun getPhotoDetails(uri: String): AppResult<PhotoDetailInfo>
    suspend fun listPhotos(offset: Int, limit: Int): AppResult<GalleryPage>
    suspend fun deletePhotos(uris: List<String>): AppResult<DeleteResult>
    suspend fun createShareCopies(uris: List<String>, stripLocation: Boolean): AppResult<List<String>>
}

// :feature:gallery:domain
data class GallerySection(val date: LocalDate, val photos: List<GalleryPhoto>)
object GalleryGrouping { fun group(photos: List<GalleryPhoto>, zoneId: ZoneId): List<GallerySection> }
```

## 6. Modelo de datos

Sin cambios de esquema. `SaveLocation` ya existe en `camera_preferences.pb` (spec 011).

## 7. Decisiones

### D-01: Página en memoria sobre un cursor ligero
- **Elegido:** consultar solo `_ID`, nombre y fecha de las carpetas propias, unir con las privadas y paginar en memoria.
- **Descartado:** `LIMIT/OFFSET` en `sortOrder` (falla en Android 11+) o `QUERY_ARG_LIMIT` (solo 11+).
- **Motivo:** compatible desde Android 8 y suficiente para miles de fotos (unos pocos KB por fila).

### D-02: Consentimiento de borrado desde la pantalla
- **Elegido:** el adaptador devuelve `needsConsent` y la pantalla lanza `createDeleteRequest` (A-03).
- **Descartado:** devolver un `PendingIntent` al dominio.
- **Motivo:** el dominio no conoce tipos de Android (P1).

### D-03: Copias para compartir en caché con `FileProvider`
- **Elegido:** copia temporal en `cacheDir/share` con etiquetas de ubicación quitadas; se vacía al compartir de nuevo.
- **Descartado:** modificar el original o reescribir píxeles.
- **Motivo:** el original no cambia y la marca visible se conserva (RF-011).

### D-04: Permiso de almacenamiento en Android 8–9 junto con la cámara
- **Elegido:** pedir `WRITE_EXTERNAL_STORAGE` (ya declarado con `maxSdkVersion=28`) en la misma solicitud de la cámara.
- **Descartado:** dejar Android 8–9 siempre en almacenamiento privado.
- **Motivo:** las fotos quedan visibles en la galería del sistema también en versiones antiguas; si se deniega, se mantiene el respaldo privado.

## 8. Riesgos

| Riesgo | Impacto | Mitigación |
|--------|---------|------------|
| Fabricantes que no rellenan `DATE_TAKEN` | Bajo | Respaldo a `DATE_ADDED` |
| Muchas miniaturas a la vez | Medio | Submuestreo a 128 px, caché LRU acotada y decodificación en IO |
| Apps de mensajería que no aceptan `content://` de `FileProvider` | Bajo | Permiso de lectura temporal y tipo `image/jpeg` explícito |

## 9. Estrategia de pruebas

- **Unitarias:** `GalleryGroupingTest`, `GalleryViewModelTest`, `PhotoPreviewViewModelTest`, `GetPhotoDetailsUseCaseTest`, `SharePhotosUseCaseTest`, `ExifLocationStripperTest`, `CaptureAndSavePhotoUseCaseTest` (carpeta), `PhotoStorageRepositoryImplTest` (carpeta y listado privado).
- **Integración:** en dispositivo (MediaStore real, consentimiento de borrado, compartir por WhatsApp/correo, Android 9).
- **De extremo a extremo:** no aplica (F-43).

## 10. Cumplimiento de la constitución

| Principio | Cómo lo cumple este plan |
|-----------|--------------------------|
| P1 | Agrupación y casos de uso en Kotlin puro; MediaStore, EXIF y `FileProvider` en `:core:storage` |
| P2 | Spec, plan y tareas aprobados antes del código; P4 enmendado (A-04) |
| P3 | Pruebas primero en agrupación, casos de uso, ViewModels y quitar ubicación |
| P4 | Carpeta propia con respaldo privado; fallos de borrado/compartir informados y registrados |
| P5 | Textos nuevos en strings ES/EN |
| P6 | Casos de uso y ViewModels con Koin DSL |
| P7 | IO en `Dispatchers.IO`; miniaturas ≤ 128 px; visor submuestreado |
| P8 | Sin dependencias nuevas (`FileProvider` de androidx.core ya presente) |
| P9 | Commit `feat(gallery)` |
| P10 | `screen_view` de galería y eventos en `telemetry/` |

## 11. Auditoría de consistencia

**Resultado:** APROBADA
**Fecha:** 2026-10-25

| Comprobación | Resultado | Observaciones |
|--------------|-----------|---------------|
| Cada requisito de spec.md tiene diseño y prueba | Sí | RF-001, RF-006 y RF-011 se completan en dispositivo |
| Nada del plan excede el alcance de spec.md | Sí | Estampar existentes en 018 |
| Ningún principio de la constitución se incumple | Sí | P4 enmendado según Q-03 |
| El stack usado está autorizado | Sí | APIs de plataforma y androidx.core |
| Se reutiliza lo existente; no hay abstracciones duplicadas | Sí | Visor y ficha ampliados |
| Cada caso límite y cada RNF tiene respuesta | Sí | |

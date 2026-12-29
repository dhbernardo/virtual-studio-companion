# Desglose de Tareas: 006-photo-storage

> **Instrucciones para el Agente:**
> 1. Implementa **una sola tarea a la vez** respetando el orden secuencial de dependencias.
> 2. Aplica **TDD estricto**: redacta primero la prueba que falle (Red) antes de escribir el código de producción (Green).
> 3. Marca con `[x]` el checkbox **únicamente** cuando se cumpla la condición exacta descrita en `Hecho cuando:`.
> 4. **Pausa obligatoria:** Muestra la evidencia de los tests ejecutados y detente para confirmación del usuario antes de iniciar la siguiente tarea.

---

## Fase 1: Modelos en `:core:model` y Puerto en `:core:storage` (TDD)

- [x] **T01: Incorporación y validación de `SavedPhoto`, `StorageError` y el puerto `PhotoStorageRepository` en `:core:model`**  
  *Requisitos cubiertos:* `RF-001`, `RF-003`, `RF-006`, `RF-007`, Principio 1 (Aislamiento Estricto de Dominio)  
  *Hecho cuando:* Se ejecute `./gradlew :core:model:test` validando la inmutabilidad de los modelos `SavedPhoto` y `StorageError`, y se verifique el puerto `PhotoStorageRepository` en `com.oqaris.geonotecam.core.model.repository`.  
  *Archivos afectados:* `core/model/src/main/kotlin/com/oqaris/geonotecam/core/model/SavedPhoto.kt`, `core/model/src/main/kotlin/com/oqaris/geonotecam/core/model/StorageError.kt`, `core/model/src/main/kotlin/com/oqaris/geonotecam/core/model/repository/PhotoStorageRepository.kt`, `core/model/src/test/kotlin/com/oqaris/geonotecam/core/model/StorageModelTest.kt`

---

## Fase 2: Configuración del Módulo `:core:storage` y Utilidades EXIF

- [x] **T02: Configuración del módulo Android Library `:core:storage`**  
  *Requisitos cubiertos:* `RF-001`, Principio 6 (Koin DSL y Dependencias Mínimas)  
  *Hecho cuando:* Se agregue `androidx-exifinterface` al catálogo de dependencias, se configure `:core:storage` en `settings.gradle.kts` con el plugin de convención `geonotecam.android.library` y `./gradlew :core:storage:assembleDebug` compile exitosamente.  
  *Archivos afectados:* `gradle/libs.versions.toml`, `settings.gradle.kts`, `core/storage/build.gradle.kts`, `core/storage/src/main/AndroidManifest.xml`

- [x] **T03: Implementación con TDD del escritor/lector de metadatos EXIF (`ExifMetadataWriter` y `ExifMetadataReader`)**  
  *Requisitos cubiertos:* `RF-002` (Incrustación de Metadatos EXIF Estándar con Altitud), `RF-007` (Lectura de Detalles)  
  *Hecho cuando:* Se ejecute `./gradlew :core:storage:testDebugUnitTest --tests "com.oqaris.geonotecam.core.storage.ExifMetadataWriterTest"` pasando en verde con pruebas de conversión de coordenadas y altitud (`TAG_GPS_ALTITUDE`) y lectura estructurada de cabeceras.  
  *Archivos afectados:* `core/storage/src/main/kotlin/com/oqaris/geonotecam/core/storage/exif/ExifMetadataWriter.kt`, `core/storage/src/main/kotlin/com/oqaris/geonotecam/core/storage/exif/ExifMetadataReader.kt`, `core/storage/src/test/kotlin/com/oqaris/geonotecam/core/storage/ExifMetadataWriterTest.kt`

---

## Fase 3: Adaptadores de Almacenamiento (MediaStore & Fallback Privado)

- [x] **T04: Implementación de `MediaStoreDataSource` y `PrivateStorageDataSource`**  
  *Requisitos cubiertos:* `RF-001`, `RF-003`, `RF-004` (Flag `IS_PENDING`), `RF-005` (Dispatchers.IO)  
  *Hecho cuando:* Se compilen las clases interactuando con MediaStore en `DCIM/Camera` y el fallback en `getExternalFilesDir`, y `./gradlew :core:storage:assembleDebug` compile limpiamente.  
  *Archivos afectados:* `core/storage/src/main/kotlin/com/oqaris/geonotecam/core/storage/mediastore/MediaStoreDataSource.kt`, `core/storage/src/main/kotlin/com/oqaris/geonotecam/core/storage/fallback/PrivateStorageDataSource.kt`

- [x] **T05: Implementación con TDD de `PhotoStorageRepositoryImpl` con guardado, borrado y consulta de detalles**  
  *Requisitos cubiertos:* `RF-001`, `RF-003`, `RF-005`, `RF-007`, Principio 4 (Resiliencia en MediaStore)  
  *Hecho cuando:* Se ejecute `./gradlew :core:storage:testDebugUnitTest --tests "com.oqaris.geonotecam.core.storage.PhotoStorageRepositoryImplTest"` pasando en verde comprobando guardado con fallback, eliminación de archivo (`deletePhoto`) y lectura de ficha técnica (`getPhotoDetails`).  
  *Archivos afectados:* `core/storage/src/main/kotlin/com/oqaris/geonotecam/core/storage/repository/PhotoStorageRepositoryImpl.kt`, `core/storage/src/test/kotlin/com/oqaris/geonotecam/core/storage/PhotoStorageRepositoryImplTest.kt`

---

## Fase 4: Testing Fakes, Módulo Koin y Cierre de Especificación

- [x] **T06: Implementación de `FakePhotoStorageRepository` en `:core:testing`**  
  *Requisitos cubiertos:* Principio 2 (TDD), Principio 7 (Puertos y Adaptadores)  
  *Hecho cuando:* Se ejecute `./gradlew :core:testing:test` pasando en verde con pruebas unitarias sobre `FakePhotoStorageRepository` para certificar que simula adecuadamente el guardado en memoria.  
  *Archivos afectados:* `core/testing/src/main/kotlin/com/oqaris/geonotecam/core/testing/fakes/FakePhotoStorageRepository.kt`, `core/testing/src/test/kotlin/com/oqaris/geonotecam/core/testing/fakes/FakePhotoStorageRepositoryTest.kt`

- [x] **T07: Configuración del módulo Koin `StorageModule.kt` y Auditoría de Calidad**  
  *Requisitos cubiertos:* Principio 6 (Koin DSL Puro), Principio 9 (Pipeline CI y Calidad)  
  *Hecho cuando:* Se ejecute `./gradlew :core:storage:testDebugUnitTest`, `./gradlew ktlintCheck` pase limpio sin errores de formato y `python .agents/skills/sdd-workflow/scripts/validate_sdd.py` certifique el 100% de la especificación.  
  *Archivos afectados:* `core/storage/src/main/kotlin/com/oqaris/geonotecam/core/storage/di/StorageModule.kt`, `core/storage/src/test/kotlin/com/oqaris/geonotecam/core/storage/StorageModuleTest.kt`

# Plan Técnico: 006-photo-storage

## 1. Arquitectura y Árbol de Componentes

La funcionalidad sigue estrictamente la arquitectura hexagonal de **Puertos y Adaptadores (Clean Architecture)** descrita en la [Constitución](../../docs/constitution.md) y en [AGENTS.md](../../AGENTS.md). 

El contrato del puerto (`PhotoStorageRepository`) reside en `:core:model` (módulo JVM puro), mientras que el adaptador de interacción con MediaStore API y el almacenamiento en disco reside en `:core:storage`:

```text
geonotecam/
├── core/
│   ├── model/src/main/kotlin/com/oqaris/geonotecam/core/model/
│   │   ├── SavedPhoto.kt                             [DTO inmutable con URI, ruta, nombre y flag isPrivateFallback]
│   │   └── StorageError.kt                           [Jerarquía sellada de errores: DiskFull, WriteFailed]
│   ├── storage/                                      [:core:storage - Adaptador MediaStore y Fallback Privado]
│   │   ├── build.gradle.kts                          [geonotecam.android.library, androidx.exifinterface, Koin]
│   │   └── src/
│   │       ├── main/kotlin/com/oqaris/geonotecam/core/storage/
│   │       │   ├── repository/
│   │       │   │   └── PhotoStorageRepositoryImpl.kt [Implementación del puerto PhotoStorageRepository de :core:model]
│   │       │   ├── mediastore/
│   │       │   │   └── MediaStoreDataSource.kt       [Inserción y borrado en DCIM/Camera con IS_PENDING y ContentResolver]
│   │       │   ├── fallback/
│   │       │   │   └── PrivateStorageDataSource.kt   [Resguardo en context.getExternalFilesDir ante fallas]
│   │       │   ├── exif/
│   │       │   │   ├── ExifMetadataWriter.kt         [Incrustación de cabeceras EXIF: Fecha, GPS, Altitud, Software]
│   │       │   │   └── ExifMetadataReader.kt         [Lectura de cabeceras EXIF y dimensiones para PhotoDetailInfo]
│   │       │   └── di/
│   │       │       └── StorageModule.kt              [Módulo Koin DSL]
│   │       └── test/kotlin/com/oqaris/geonotecam/core/storage/
│   │           ├── ExifMetadataWriterTest.kt         [Pruebas de escritura y conversión de coordenadas a grados EXIF]
│   │           └── PhotoStorageRepositoryImplTest.kt [Pruebas de fallback transparente ante excepción de MediaStore]
│   └── testing/src/main/kotlin/com/oqaris/geonotecam/core/testing/
│       └── fakes/
│           └── FakePhotoStorageRepository.kt         [Fake en memoria para pruebas de integración de la cámara]
```

---

## 2. Mapeo de Componentes y Cobertura de Requisitos

| Componente / Archivo | Capa Arquitectónica | Requisitos Cubiertos | Responsabilidad Principal |
|---|---|---|---|
| `core:model/.../PhotoStorageRepository.kt` | Dominio / Puerto | `RF-001`, `RF-003`, `RF-006` | Contrato abstracto para guardar fotos sin acoplamiento a clases de Android. |
| `core:model/.../SavedPhoto.kt` | Dominio / Modelo | `RF-001`, `RF-003` | DTO que transporta la URI de la foto guardada y si proviene de almacenamiento privado. |
| `core:model/.../StorageError.kt` | Dominio / Modelo | `RNF-002` | Jerarquía sellada tipada para modelar errores de almacenamiento (`DiskFull`, `WriteFailed`). |
| `core:storage/.../MediaStoreDataSource.kt` | Infraestructura / Adaptador | `RF-001`, `RF-004` | Inserta en `DCIM/Camera` mediante MediaStore API y gestiona el flag `IS_PENDING`. |
| `core:storage/.../PrivateStorageDataSource.kt` | Infraestructura / Fallback | `RF-003` | Resguarda la foto en el almacenamiento privado de la app si MediaStore falla. |
| `core:storage/.../ExifMetadataWriter.kt` | Infraestructura / EXIF | `RF-002` | Escribe los metadatos EXIF (fecha, GPS cardinal y "GeoNote Cam") sobre el archivo físico. |
| `core:storage/.../PhotoStorageRepositoryImpl.kt` | Infraestructura / Repositorio | `RF-001` a `RF-005` | Orquesta el guardado en `Dispatchers.IO`, llamando a MediaStore con fallback a almacenamiento privado. |
| `core:testing/.../FakePhotoStorageRepository.kt` | Testing / Fakes | `RF-001`, `RF-006` | Fake en memoria que simula el guardado retornando URIs ficticias para pruebas sin disco. |

---

## 3. Contratos de Comunicación e Interfaces (Puertos y DTOs)

### Contrato del Puerto de Almacenamiento (Definido en `:core:model`)
```kotlin
package com.oqaris.geonotecam.core.model.repository

import com.oqaris.geonotecam.core.common.result.AppResult
import com.oqaris.geonotecam.core.model.PhotoDetailInfo
import com.oqaris.geonotecam.core.model.SavedPhoto
import com.oqaris.geonotecam.core.model.WatermarkMetadata
import com.oqaris.geonotecam.core.model.WatermarkedPhoto

interface PhotoStorageRepository {
    /**
     * Guarda la fotografía estampada en la galería pública (DCIM/Camera),
     * con fallback automático a almacenamiento privado si MediaStore no responde.
     * Ejecuta en Dispatchers.IO.
     */
    suspend fun savePhoto(
        photo: WatermarkedPhoto,
        metadata: WatermarkMetadata
    ): AppResult<SavedPhoto>

    /**
     * Elimina físicamente el archivo del disco y el registro en MediaStore.
     */
    suspend fun deletePhoto(uri: String): AppResult<Unit>

    /**
     * Extrae las dimensiones, peso y metadatos EXIF de la foto persistida.
     */
    suspend fun getPhotoDetails(uri: String): AppResult<PhotoDetailInfo>
}
```

### Contrato de Modelos y DTOs (`:core:model`)
```kotlin
package com.oqaris.geonotecam.core.model

data class SavedPhoto(
    val uri: String,
    val filePath: String,
    val displayName: String,
    val isPrivateFallback: Boolean,
    val timestamp: Long
)

sealed interface StorageError {
    data object DiskFull : StorageError
    data object PermissionDenied : StorageError
    data class WriteFailed(val message: String) : StorageError
}
```

---

## 4. Decisiones de Diseño y Alternativas Descartadas

### Decisión 1: Guardado en `DCIM/Camera` vs. Directorio Aislado `Pictures/GeoNoteCam`
- **Opción elegida:** Registrar las fotos en `DCIM/Camera`.
- **Alternativa descartada:** Directorio aislado `Pictures/GeoNoteCam`.
- **Justificación técnica:** 
  1. Alinea las fotografías tomadas con GeoNote Cam con el flujo natural del usuario en su galería principal y backup automático de Google Fotos.
  2. Cumple con la solicitud explícita del usuario en la entrevista de clarificación.
- **Alineación con la Constitución:** Cumple con el Principio 1 (Puertos y Adaptadores).

### Decisión 2: Fallback Silencioso a Almacenamiento Privado vs. Error Crítico
- **Opción elegida:** Ante cualquier excepción al escribir en MediaStore, guardar automáticamente en `context.getExternalFilesDir(Environment.DIRECTORY_PICTURES)` con `isPrivateFallback = true`.
- **Alternativa descartada:** Retornar `AppResult.Error` y descartar la foto.
- **Justificación técnica:** En una aplicación de documentación en terreno (peritajes, auditorías), la pérdida de una foto irrepetible es inaceptable. El fallback privado asegura la supervivencia física de la evidencia fotográfica.
- **Alineación con la Constitución:** Cumple con el Principio 4 (Resiliencia en Geocodificación y MediaStore).

### Decisión 3: Uso de `androidx.exifinterface:exifinterface` vs. Clase Nativa de la Plataforma
- **Opción elegida:** Dependencia oficial `androidx.exifinterface:exifinterface`.
- **Alternativa descartada:** `android.media.ExifInterface` nativa del SDK.
- **Justificación técnica:** La implementación nativa del SDK en versiones anteriores a Android 10 contiene errores conocidos de corrupción de cabeceras en ciertos fabricantes (Samsung, Xiaomi) y no soporta escritura directa sobre FileDescriptors de MediaStore en Scoped Storage.
- **Alineación con la Constitución:** Cumple con el Principio 8 (YAGNI, Dependencias Robustas y Licenciamiento).

---

## 5. Estrategia de Pruebas (Test Strategy)

### Pruebas Unitarias (TDD Puro)
- **Objetivo:** Validar la lógica de degradación resiliente (fallback), la conversión matemática de coordenadas a formato de grados EXIF (Rationals) y el manejo de excepciones de I/O en `Dispatchers.IO`.
- **Archivos de prueba:**
  - `core/storage/src/test/kotlin/com/oqaris/geonotecam/core/storage/ExifMetadataWriterTest.kt`
  - `core/storage/src/test/kotlin/com/oqaris/geonotecam/core/storage/PhotoStorageRepositoryImplTest.kt`
  - `core/testing/src/test/kotlin/com/oqaris/geonotecam/core/testing/fakes/FakePhotoStorageRepositoryTest.kt`
- **Comando de ejecución:**
  ```powershell
  .\gradlew.bat :core:storage:testDebugUnitTest :core:testing:test
  ```

### Matriz de Verificación de Requisitos
- `RF-001` (MediaStore DCIM/Camera) cubierto por: `PhotoStorageRepositoryImplTest.savePhoto_whenMediaStoreSucceeds_returnsPublicUri`
- `RF-002` (Metadatos EXIF) cubierto por: `ExifMetadataWriterTest.writeExif_withGpsAndTimestamp_setsCorrectHeaders`
- `RF-003` (Degradación Resiliente) cubierto por: `PhotoStorageRepositoryImplTest.savePhoto_whenMediaStoreFails_savesToPrivateStorageWithFallbackFlag`
- `RF-004` (Flag IS_PENDING) cubierto por: `MediaStoreDataSourceTest.insert_setsPendingWhileWriting`
- `RF-005` (Operaciones No Bloqueantes) cubierto por: `PhotoStorageRepositoryImplTest.savePhoto_executesOnIoDispatcher`
- `RF-006` (Aislamiento de Dominio) cubierto por: `ModelImmutabilityTest` en `:core:model` (cero imports de MediaStore/ContentResolver).

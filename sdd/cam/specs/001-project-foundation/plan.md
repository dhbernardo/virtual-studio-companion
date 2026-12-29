# Plan Técnico: 001-project-foundation

## 1. Arquitectura y Árbol de Componentes

La solución se estructura sobre el patrón de **Puertos y Adaptadores (Clean Architecture)** y modularización orientada a características, implementada mediante **Convention Plugins** en `build-logic` y el catálogo centralizado `gradle/libs.versions.toml`:

```text
geonotecam/
├── .github/
│   └── workflows/
│       └── ci.yml                                            # Pipeline CI/CD (ktlintCheck, testDebugUnitTest, assembleDevDebug)
├── gradle/
│   ├── libs.versions.toml                                    # Catálogo centralizado de versiones, dependencias y plugins
│   └── wrapper/
│       ├── gradle-wrapper.jar
│       └── gradle-wrapper.properties                         # Gradle 8.11.1
├── build-logic/
│   ├── settings.gradle.kts                                   # Configuración de build-logic
│   ├── build.gradle.kts                                      # Dependencias de build-logic (AGP, Kotlin)
│   └── convention/
│       ├── build.gradle.kts                                  # Declaración de convention plugins (gradlePlugin)
│       └── src/main/kotlin/
│           ├── AndroidApplicationConventionPlugin.kt         # geonotecam.android.application (SDKs, Flavors)
│           ├── AndroidApplicationComposeConventionPlugin.kt  # geonotecam.android.application.compose
│           ├── AndroidLibraryConventionPlugin.kt             # geonotecam.android.library
│           ├── AndroidLibraryComposeConventionPlugin.kt      # geonotecam.android.library.compose
│           ├── AndroidFeatureConventionPlugin.kt             # geonotecam.android.feature
│           ├── AndroidKoinConventionPlugin.kt                # geonotecam.android.koin
│           ├── JvmLibraryConventionPlugin.kt                 # geonotecam.jvm.library (Kotlin JVM puro)
│           └── extensions/
│               ├── AndroidBuildConfig.kt                     # Constantes: compileSdk=35, minSdk=26, targetSdk=35
│               ├── KotlinConfiguration.kt                    # Configuración de compilador Kotlin y Java 17/21
│               └── FlavorConfiguration.kt                    # Sabores dev, qa, prod con dimension environment
├── app/
│   ├── build.gradle.kts                                      # Módulo orquestador
│   └── src/
│       ├── main/
│       │   ├── AndroidManifest.xml                           # Application y MainActivity declaradas
│       │   ├── kotlin/com/oqaris/geonotecam/app/
│       │   │   ├── GeoNoteCamApplication.kt                     # Application class con inicialización de Koin
│       │   │   └── MainActivity.kt                           # Entrypoint Compose
│       │   └── res/
│       │       ├── values/strings.xml                        # Recursos de texto en español (es)
│       │       └── values-en/strings.xml                     # Recursos de texto en inglés (en)
│       └── test/kotlin/com/oqaris/geonotecam/app/
│           └── AppConfigurationTest.kt                       # Test de configuración y módulos Koin
├── core/
│   ├── common/
│   │   ├── build.gradle.kts                                  # Aplica geonotecam.jvm.library
│   │   └── src/
│   │       ├── main/kotlin/com/oqaris/geonotecam/core/common/
│   │       │   ├── dispatchers/
│   │       │   │   ├── CoroutineDispatchers.kt               # Puerto/Abstracción inyectable de dispatchers
│   │       │   │   └── DefaultCoroutineDispatchers.kt        # Adaptador producción (Default, IO, Main)
│   │       │   └── result/
│   │       │       └── AppResult.kt                          # Envoltorio funcional seguro (Success / Error)
│   │       └── test/kotlin/com/oqaris/geonotecam/core/common/
│   │           ├── dispatchers/CoroutineDispatchersTest.kt   # Tests de inyección de dispatchers
│   │           └── result/AppResultTest.kt                   # Tests de AppResult
│   ├── model/
│   │   ├── build.gradle.kts                                  # Aplica geonotecam.jvm.library (100% puro JVM)
│   │   └── src/
│   │       ├── main/kotlin/com/oqaris/geonotecam/core/model/
│   │       │   ├── LocationCoordinates.kt                    # Value Object con validación de rangos y altitud
│   │       │   ├── LocationAddress.kt                        # Value Object de dirección postal desglosada
│   │       │   ├── CameraOrientation.kt                      # Enum de rotación física (PORTRAIT, LANDSCAPE, etc.)
│   │       │   ├── WatermarkConfig.kt                        # Agregado de preferencias (con isAltitudeEnabled)
│   │       │   ├── WatermarkMetadata.kt                      # Agregado inmutable de metadatos de captura
│   │       │   ├── CapturedPhoto.kt                          # Entidad de imagen capturada en memoria
│   │       │   ├── WatermarkedPhoto.kt                       # Entidad de imagen estampada comprimida
│   │       │   ├── SavedPhoto.kt                             # Entidad de foto persistida
│   │       │   ├── PhotoDetailInfo.kt                        # DTO de ficha técnica para visor y galería
│   │       │   ├── RemoteAppConfig.kt                        # DTO de configuración remota y feature flags
│   │       │   ├── FlashMode.kt                              # Enum de modos de flash
│   │       │   ├── LensFacing.kt                             # Enum de lente activa
│   │       │   ├── WatermarkPosition.kt                      # Enum de esquinas de estampado
│   │       │   ├── CameraError.kt                            # Jerarquía sellada de errores de cámara
│   │       │   ├── LocationError.kt                          # Jerarquía sellada de errores de GPS
│   │       │   ├── WatermarkError.kt                         # Jerarquía sellada de errores de renderizado
│   │       │   ├── StorageError.kt                           # Jerarquía sellada de errores de persistencia
│   │       │   ├── TelemetryError.kt                         # Jerarquía sellada de errores de analítica y config
│   │       │   └── repository/
│   │       │       ├── CameraRepository.kt                   # Puerto abstracto de control de cámara
│   │       │       ├── OrientationSensorPort.kt              # Puerto abstracto del sensor de orientación
│   │       │       ├── LocationRepository.kt                 # Puerto abstracto de geolocalización y geocoding
│   │       │       ├── WatermarkEngine.kt                    # Puerto abstracto del motor de marca de agua
│   │       │       ├── SettingsRepository.kt                 # Puerto abstracto de persistencia de preferencias
│   │       │       ├── PhotoStorageRepository.kt             # Puerto abstracto de guardado, lectura y borrado
│   │       │       ├── AnalyticsTracker.kt                   # Puerto abstracto de analítica de eventos
│   │       │       ├── CrashReporter.kt                      # Puerto abstracto de reporte de crashes y logs
│   │       │       └── RemoteConfigRepository.kt             # Puerto abstracto de feature flags y configuración remota
│   │       └── test/kotlin/com/oqaris/geonotecam/core/model/
│   │           └── ModelImmutabilityTest.kt                  # Tests unitarios de inmutabilidad y contratos de datos
│   └── testing/
│       ├── build.gradle.kts                                  # Aplica geonotecam.jvm.library + kotlinx-coroutines-test
│       └── src/
│           ├── main/kotlin/com/oqaris/geonotecam/core/testing/
│           │   ├── dispatchers/TestCoroutineDispatchers.kt   # Test double con TestDispatcher
│           │   ├── rules/MainDispatcherRule.kt               # JUnit TestRule para reemplazar Dispatchers.Main
│           │   └── fakes/
│           │       ├── FakeCameraRepository.kt               # Fake en memoria de CameraRepository
│           │       ├── FakeOrientationSensorPort.kt          # Fake en memoria de OrientationSensorPort
│           │       ├── FakeLocationRepository.kt             # Fake en memoria de LocationRepository
│           │       ├── FakeWatermarkEngine.kt                # Fake en memoria de WatermarkEngine
│           │       ├── FakeSettingsRepository.kt             # Fake en memoria de SettingsRepository
│           │       ├── FakePhotoStorageRepository.kt         # Fake en memoria de PhotoStorageRepository
│           │       ├── FakeAnalyticsTracker.kt               # Fake en memoria de AnalyticsTracker
│           │       ├── FakeCrashReporter.kt                  # Fake en memoria de CrashReporter
│           │       └── FakeRemoteConfigRepository.kt         # Fake en memoria de RemoteConfigRepository
│           └── test/kotlin/com/oqaris/geonotecam/core/testing/
│               ├── MainDispatcherRuleTest.kt                 # Verificación de la regla de corrutinas
│               └── fakes/FakeRepositoriesTest.kt             # Verificación de comportamiento de los fakes
│   └── designsystem/
│       ├── build.gradle.kts                                  # Aplica geonotecam.android.library.compose
│       └── src/
│           ├── main/kotlin/com/oqaris/geonotecam/core/designsystem/
│           │   ├── theme/
│           │   │   ├── Color.kt                              # Paletas LightColorScheme, DarkColorScheme y acentos
│           │   │   ├── Type.kt                               # Escala tipográfica Material 3 (Typography)
│           │   │   ├── Shape.kt                              # Formas M3 (Shapes)
│           │   │   ├── Spacing.kt                            # Tokens de espaciado y dimensiones táctiles
│           │   │   └── Theme.kt                              # GeoNoteCamTheme con soporte claro, oscuro y dynamic color
│           │   └── component/
│           │       ├── topbar/GeoNoteCamTopAppBar.kt            # Barra superior estándar (modo opaco y translúcido)
│           │       ├── dialog/GeoNoteCamAlertDialog.kt          # Diálogo unificado (título, mensaje, confirm destructivo, dismiss)
│           │       ├── button/GeoNoteCamCircleIconButton.kt     # Botón circular translúcido para controles superpuestos
│           │       ├── button/GeoNoteCamShutterButton.kt        # Disparador concéntrico animado con spinner de captura
│           │       ├── card/GeoNoteCamSectionCard.kt            # Tarjeta de sección unificada con padding y forma M3
│           │       └── loading/GeoNoteCamLoadingIndicator.kt    # Spinner de carga centrado con estilo unificado
│           └── test/kotlin/com/oqaris/geonotecam/core/designsystem/
│               └── theme/GeoNoteCamThemeTest.kt                 # Verificación unitaria de paletas, contraste y tokens
├── build.gradle.kts                                          # Root build script
├── settings.gradle.kts                                       # Root settings (includeBuild build-logic, include core y app)
└── gradle.properties                                         # Configuración JVM, caching y parallel build
```

---

## 2. Mapeo de Componentes y Cobertura de Requisitos

| Componente / Archivo | Capa Arquitectónica | Requisitos Cubiertos | Responsabilidad Principal |
|---|---|---|---|
| `gradle/libs.versions.toml` | Infraestructura Build | `RF-001` | Catálogo centralizado de versiones y dependencias para todo el proyecto. |
| `build-logic/convention/...` | Infraestructura Build | `RF-002` | Estandarización de SDKs, Java 17/21 y plugins de convención para librerías y aplicaciones. |
| `build-logic/.../FlavorConfiguration.kt` | Infraestructura Build | `RF-003` | Configuración tipada de sabores `dev`, `qa` y `prod` en la dimensión `environment`. |
| `.github/workflows/ci.yml` | Integración Continua | `RF-004` | Automatización de chequeo de linter, suite completa de tests y empaquetado de artefactos. |
| `:core:model` (`src/main/...`) | Dominio Puro | `RF-005` | Entidades y DTOs inmutables de GeoNote Cam sin dependencias de Android framework. |
| `:core:common` (`dispatchers/`, `result/`) | Dominio / Utilidades | `RF-006` | Abstracción inyectable de dispatchers y tipo monádico `AppResult` para concurrencia segura. |
| `:core:testing` (`rules/`, `dispatchers/`) | Testing Compartido | `RF-007` | Infraestructura de pruebas unitarias (`MainDispatcherRule`, `TestCoroutineDispatchers`). |
| `settings.gradle.kts` / `build.gradle.kts` | Infraestructura Build | `RF-008` | Coordinación de evaluación de módulos y detención estricta ante errores de configuración. |
| `:core:designsystem` (`src/main/...`) | UI / Design System | `RF-009` | Tokens M3, tema claro/oscuro/dinámico y componentes reutilizables (TopAppBar, Dialog, Buttons, Cards, Loader). |
| `app/src/main/res/values*/strings.xml` | Presentación / i18n | `Principio 5 (Constitución)` | Textos centralizados de la app en Español e Inglés sin strings quemados. |

---

## 3. Contratos de Comunicación e Interfaces (Puertos y DTOs)

### Contrato de Concurrencia (Puerto en `:core:common`)
```kotlin
package com.oqaris.geonotecam.core.common.dispatchers

import kotlinx.coroutines.CoroutineDispatcher

/**
 * Abstracción inyectable para el despacho de corrutinas.
 * Permite alternar deterministamente entre hilos de producción y TestDispatchers.
 */
interface CoroutineDispatchers {
    val default: CoroutineDispatcher
    val io: CoroutineDispatcher
    val main: CoroutineDispatcher
    val immediate: CoroutineDispatcher
}
```

### Contrato de Resultados Funcionales (DTO Monádico en `:core:common`)
```kotlin
package com.oqaris.geonotecam.core.common.result

sealed interface AppResult<out T> {
    data class Success<out T>(val data: T) : AppResult<T>
    data class Error(val throwable: Throwable, val message: String? = throwable.message) : AppResult<Nothing>

    val isSuccess: Boolean get() = this is Success
    val isError: Boolean get() = this is Error

    fun getOrNull(): T? = when (this) {
        is Success -> data
        is Error -> null
    }
}
```

### Entidades y Value Objects de Dominio (`:core:model`)
```kotlin
package com.oqaris.geonotecam.core.model

import java.time.Instant

/**
 * Value Object de coordenadas geográficas con validación de invariantes.
 */
data class LocationCoordinates(
    val latitude: Double,
    val longitude: Double,
    val altitude: Double? = null,
    val accuracyMeters: Float? = null
) {
    init {
        require(latitude in -90.0..90.0) { "Latitude must be between -90 and 90, but was $latitude" }
        require(longitude in -180.0..180.0) { "Longitude must be between -180 and 180, but was $longitude" }
        accuracyMeters?.let { require(it >= 0f) { "Accuracy cannot be negative: $it" } }
    }
}

/**
 * Value Object de dirección postal física resuelta mediante geocodificación inversa.
 */
data class LocationAddress(
    val street: String? = null,
    val locality: String? = null,
    val subAdminArea: String? = null,
    val adminArea: String? = null,
    val countryName: String? = null,
    val postalCode: String? = null,
    val formattedAddress: String,
    val isFallback: Boolean = false
)

/**
 * Orientación física de los sensores del dispositivo para rotación reactiva sin recrear Activity.
 */
enum class CameraOrientation(val degrees: Int) {
    PORTRAIT(0),
    LANDSCAPE_90(90),
    PORTRAIT_180(180),
    LANDSCAPE_270(270);

    companion object {
        fun fromDegrees(degrees: Int): CameraOrientation {
            val normalized = ((degrees + 45) / 90 * 90) % 360
            return entries.firstOrNull { it.degrees == normalized } ?: PORTRAIT
        }
    }
}

enum class FlashMode { OFF, ON, AUTO, TORCH }
enum class LensFacing { BACK, FRONT }
enum class WatermarkPosition { BOTTOM_LEFT, BOTTOM_RIGHT, TOP_LEFT, TOP_RIGHT }

/**
 * Agregado de configuración de visibilidad, posición y formato de la marca de agua.
 */
data class WatermarkConfig(
    val isDateTimeEnabled: Boolean = true,
    val dateFormatPattern: String = "yyyy-MM-dd HH:mm:ss",
    val isLocationEnabled: Boolean = true,
    val isCoordinatesEnabled: Boolean = true,
    val isAltitudeEnabled: Boolean = true,
    val isNoteEnabled: Boolean = true,
    val customNote: String = "",
    val position: WatermarkPosition = WatermarkPosition.BOTTOM_LEFT,
    val livePreviewEnabled: Boolean = true
) {
    init {
        require(customNote.length <= 100) { "Custom note must not exceed 100 characters" }
    }
}

/**
 * Agregado inmutable de metadatos estampables en una fotografía.
 */
data class WatermarkMetadata(
    val timestamp: Instant = Instant.now(),
    val coordinates: LocationCoordinates? = null,
    val address: LocationAddress? = null,
    val customNote: String? = null,
    val orientation: CameraOrientation = CameraOrientation.PORTRAIT
) {
    val timestampEpochMillis: Long get() = timestamp.toEpochMilli()
}

/**
 * Entidad inmutable de imagen capturada en memoria.
 */
data class CapturedPhoto(
    private val rawBytes: ByteArray,
    val width: Int,
    val height: Int,
    val orientationDegrees: Int,
    val timestamp: Instant = Instant.now()
) {
    val bytes: ByteArray get() = rawBytes.clone()

    override fun equals(other: Any?): Boolean {
        if (this === other) return true
        if (javaClass != other?.javaClass) return false
        other as CapturedPhoto
        return rawBytes.contentEquals(other.rawBytes) &&
            width == other.width &&
            height == other.height &&
            orientationDegrees == other.orientationDegrees &&
            timestamp == other.timestamp
    }

    override fun hashCode(): Int {
        var result = rawBytes.contentHashCode()
        result = 31 * result + width
        result = 31 * result + height
        result = 31 * result + orientationDegrees
        result = 31 * result + timestamp.hashCode()
        return result
    }
}

/**
 * Entidad de imagen con marca de agua estampada.
 */
data class WatermarkedPhoto(
    private val rawBytes: ByteArray,
    val width: Int,
    val height: Int,
    val timestamp: Instant = Instant.now()
) {
    val bytes: ByteArray get() = rawBytes.clone()

    override fun equals(other: Any?): Boolean {
        if (this === other) return true
        if (javaClass != other?.javaClass) return false
        other as WatermarkedPhoto
        return rawBytes.contentEquals(other.rawBytes) &&
            width == other.width &&
            height == other.height &&
            timestamp == other.timestamp
    }

    override fun hashCode(): Int {
        var result = rawBytes.contentHashCode()
        result = 31 * result + width
        result = 31 * result + height
        result = 31 * result + timestamp.hashCode()
        return result
    }
}

/**
 * Entidad de fotografía persistida en almacenamiento del sistema o privado.
 */
data class SavedPhoto(
    val uri: String,
    val filePath: String,
    val displayName: String,
    val isPrivateFallback: Boolean,
    val timestamp: Instant = Instant.now()
)

/**
 * DTO para previsualización y ficha técnica de metadatos en la galería.
 */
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

sealed interface CameraError {
    data object CameraNotAvailable : CameraError
    data object CaptureFailed : CameraError
    data object FlashNotSupported : CameraError
    data class Unknown(val message: String) : CameraError
}

sealed interface LocationError {
    data object PermissionDenied : LocationError
    data object GpsDisabled : LocationError
    data object LocationUnavailable : LocationError
    data object Timeout : LocationError
    data class Unknown(val message: String) : LocationError
}

sealed interface WatermarkError {
    data object OutOfMemory : WatermarkError
    data object DecodeFailed : WatermarkError
    data object CompressionFailed : WatermarkError
    data class RenderFailed(val message: String) : WatermarkError
}

sealed interface StorageError {
    data object DiskFull : StorageError
    data object PermissionDenied : StorageError
    data object FileNotFound : StorageError
    data class WriteFailed(val message: String) : StorageError
}

/**
 * Value Object de configuración remota y feature flags.
 */
data class RemoteAppConfig(
    val isAltitudeEnabledDefault: Boolean = true,
    val maxCustomNoteLength: Int = 100,
    val defaultCustomNote: String = "",
    val minSupportedVersionCode: Int = 1,
    val isHighAccuracyLocationEnabled: Boolean = true
)

sealed interface TelemetryError {
    data object NetworkUnavailable : TelemetryError
    data class RemoteFetchFailed(val message: String) : TelemetryError
    data class Unknown(val message: String) : TelemetryError
}
```

### Contratos de Puertos de Dominio (`:core:model/repository`)
```kotlin
package com.oqaris.geonotecam.core.model.repository

import com.oqaris.geonotecam.core.common.result.AppResult
import com.oqaris.geonotecam.core.model.*
import kotlinx.coroutines.flow.Flow

interface CameraRepository {
    suspend fun switchLens(lensFacing: LensFacing): AppResult<Unit>
    suspend fun setFlashMode(flashMode: FlashMode): AppResult<Unit>
    suspend fun capturePhoto(): AppResult<CapturedPhoto>
}

interface OrientationSensorPort {
    fun observeOrientation(): Flow<CameraOrientation>
}

interface LocationRepository {
    fun observeCoordinates(): Flow<LocationCoordinates>
    suspend fun getCurrentCoordinates(): AppResult<LocationCoordinates>
    suspend fun resolveAddress(coordinates: LocationCoordinates): AppResult<LocationAddress>
}

interface WatermarkEngine {
    suspend fun applyWatermark(
        photo: CapturedPhoto,
        metadata: WatermarkMetadata,
        config: WatermarkConfig
    ): AppResult<WatermarkedPhoto>
}

interface SettingsRepository {
    fun observeWatermarkConfig(): Flow<WatermarkConfig>
    suspend fun getWatermarkConfig(): AppResult<WatermarkConfig>
    suspend fun updateWatermarkConfig(config: WatermarkConfig): AppResult<Unit>
    suspend fun resetToDefaults(): AppResult<Unit>
}

interface PhotoStorageRepository {
    suspend fun savePhoto(photo: WatermarkedPhoto, metadata: WatermarkMetadata): AppResult<SavedPhoto>
    suspend fun deletePhoto(uri: String): AppResult<Unit>
    suspend fun getPhotoDetails(uri: String): AppResult<PhotoDetailInfo>
}

interface AnalyticsTracker {
    fun trackEvent(name: String, params: Map<String, Any> = emptyMap())
    fun setUserProperty(name: String, value: String)
}

interface CrashReporter {
    fun recordException(throwable: Throwable, message: String? = null)
    fun setCustomKey(key: String, value: String)
    fun log(message: String)
}

interface RemoteConfigRepository {
    suspend fun fetchAndActivate(): AppResult<Boolean>
    fun getRemoteConfig(): RemoteAppConfig
    fun observeRemoteConfig(): Flow<RemoteAppConfig>
}
```

### Contrato de Infraestructura de Pruebas (`:core:testing`)
```kotlin
package com.oqaris.geonotecam.core.testing.rules

import kotlinx.coroutines.Dispatchers
import kotlinx.coroutines.test.TestDispatcher
import kotlinx.coroutines.test.StandardTestDispatcher
import kotlinx.coroutines.test.resetMain
import kotlinx.coroutines.test.setMain
import org.junit.rules.TestWatcher
import org.junit.runner.Description

/**
 * JUnit TestRule que reemplaza Dispatchers.Main por un TestDispatcher durante la ejecución de pruebas.
 */
class MainDispatcherRule(
    val testDispatcher: TestDispatcher = StandardTestDispatcher()
) : TestWatcher() {
    override fun starting(description: Description) {
        Dispatchers.setMain(testDispatcher)
    }

    override fun finished(description: Description) {
        Dispatchers.resetMain()
    }
}
```

---

## 4. Decisiones de Diseño y Alternativas Descartadas

### Decisión 1: Convenciones Gradle mediante `build-logic` en Kotlin DSL
- **Opción elegida:** Convención moderna de Gradle mediante `includeBuild("build-logic")` con Kotlin DSL precompilado y registro explícito en `gradlePlugin`.
- **Alternativa descartada:** Uso del directorio clásico `buildSrc` o scripts `.gradle` aplicados mediante `apply from:`.
- **Justificación técnica:** `build-logic` evita la invalidación total de caché ante cambios menores que sufría `buildSrc`, permite compilar las extensiones de forma incremental y proporciona autocompletado y tipado estricto en todos los módulos hijos.
- **Alineación con la Constitución:** Cumple con el Principio 8 (Catálogo centralizado, Convention Plugins y Mantenibilidad).

### Decisión 2: `:core:model` como Biblioteca JVM Pura (Sin Dependencias de Android)
- **Opción elegida:** Aplicar `geonotecam.jvm.library` sobre `:core:model`.
- **Alternativa descartada:** Configurar `:core:model` como biblioteca Android (`com.android.library`).
- **Justificación técnica:** Garantiza que los modelos no contengan acoplamiento accidental con APIs de Android (`Context`, `Parcelable`, `Bitmap`), permitiendo ejecutar las suites de pruebas a máxima velocidad en la JVM estándar sin necesidad de emuladores ni Robolectric.
- **Alineación con la Constitución:** Cumple con el Principio 1 (Clean Architecture y Aislamiento Estricto de Dominio).

### Decisión 3: Abstracción Inyectable de CoroutineDispatchers
- **Opción elegida:** Interfaz `CoroutineDispatchers` provista mediante Koin con implementaciones de producción (`DefaultCoroutineDispatchers`) y prueba (`TestCoroutineDispatchers`).
- **Alternativa descartada:** Invocar `Dispatchers.IO` o `Dispatchers.Default` directamente de forma estática en casos de uso y repositorios.
- **Justificación técnica:** El llamado estático a `Dispatchers.IO` en pruebas unitarias provoca fallos de concurrencia y carreras no deterministas (*flaky tests*). La inyección permite a `kotlinx-coroutines-test` controlar el tiempo virtual sin sleeps reales.
- **Alineación con la Constitución:** Cumple con el Principio 3 (Mentalidad de Verificación y TDD) y Principio 4 (Procesamiento Asíncrono Seguro).

### Decisión 4: Sabores de Compilación (`dev`, `qa`, `prod`) en Dimensión `environment`
- **Opción elegida:** Configurar tres sabores en la dimensión `environment`: `dev` (`applicationIdSuffix = ".dev"`), `qa` (`applicationIdSuffix = ".qa"`), y `prod` (sin sufijo).
- **Alternativa descartada:** Manejar ambientes mediante builds de debug/release genéricos o variables de entorno en tiempo de compilación.
- **Justificación técnica:** Permite que desarrolladores, testers de QA y usuarios finales tengan instaladas las tres variantes simultáneamente en el mismo dispositivo físico sin conflicto de Application ID.

### Decisión 5: Módulo Centralizado `:core:designsystem` para Tokens y Componentes Compartidos
- **Opción elegida:** Crear el módulo `:core:designsystem` aplicando `geonotecam.android.library.compose` que expone tokens de color (Claro/Oscuro/Dinámico), tipografía M3, formas, espaciados y componentes transversales (`GeoNoteCamTopAppBar`, `GeoNoteCamAlertDialog`, `GeoNoteCamCircleIconButton`, `GeoNoteCamShutterButton`, `GeoNoteCamSectionCard`, `GeoNoteCamLoadingIndicator`).
- **Alternativa descartada:** Definir estilos y colores ad-hoc dentro de cada módulo `feature:*:presentation` o en `app/`.
- **Justificación técnica:** Centralizar el Design System garantiza el cumplimiento del Principio 7 (consistencia y rendimiento de UI), evita la duplicación de diálogos y botones en las tres pantallas (`CameraScreen`, `PhotoPreviewScreen`, `SettingsScreen`) y asegura que la conmutación entre modo claro y oscuro sea transparente y coherente en toda la aplicación.

### Decisión 6: Diseño Adaptativo con `WindowSizeClass` y Tokens de Espaciado con `LocalSpacing`
- **Opción elegida:** Integrar `androidx.compose.material3:material3-window-size-class` en `:core:designsystem` y `app/`. Modelar `GeoNoteCamSpacingTokens` parametrizado para `Compact`, `Medium` y `Expanded`. Exponer `LocalSpacing` mediante `staticCompositionLocalOf` y la extensión `MaterialTheme.spacing`. En `MainActivity.kt`, calcular `calculateWindowSizeClass(this)` y transmitir `windowWidthSizeClass` a `GeoNoteCamTheme`.
- **Alternativa descartada:** Usar carpetas legacy `res/values-sw600dp/dimens.xml` o fijar dimensiones estáticas no adaptativas en toda la aplicación.
- **Justificación técnica:** Sigue el estándar oficial de Material 3 y Jetpack Compose para interfaces responsivas en smartphones, teléfonos plegables y tablets. Mantiene la separación de responsabilidades: `Type.kt` preserva el escalado no lineal con `sp`, `Shape.kt` mantiene geometrías visuales armónicas con `dp`, y `Spacing.kt` adapta los márgenes y paddings dinámicamente según el espacio de ventana disponible.
- **Alineación con la Constitución:** Cumple con el Principio 7 (Consistencia y Rendimiento de UI) y Principio 10 (Arquitectura robusta y escalable).

---

## 5. Estrategia de Pruebas (Test Strategy)

### Pruebas Unitarias (TDD Puro en JVM)
- **Objetivo:** Validar la inmutabilidad de los modelos de dominio, la normalización de ángulos de rotación de la cámara (`CameraOrientation`), el comportamiento de `AppResult`, la correcta intercepción de `MainDispatcherRule`, la integridad de los tokens de color y tema de `:core:designsystem`, y la resolución adaptativa de tokens según `WindowWidthSizeClass`.
- **Archivos de prueba:**
  - `core/model/src/test/kotlin/com/oqaris/geonotecam/core/model/ModelImmutabilityTest.kt`
  - `core/common/src/test/kotlin/com/oqaris/geonotecam/core/common/result/AppResultTest.kt`
  - `core/common/src/test/kotlin/com/oqaris/geonotecam/core/common/dispatchers/CoroutineDispatchersTest.kt`
  - `core/testing/src/test/kotlin/com/oqaris/geonotecam/core/testing/MainDispatcherRuleTest.kt`
  - `core/designsystem/src/test/kotlin/com/oqaris/geonotecam/core/designsystem/theme/GeoNoteCamThemeTest.kt`
  - `core/designsystem/src/test/kotlin/com/oqaris/geonotecam/core/designsystem/theme/GeoNoteCamAdaptiveThemeTest.kt`
  - `app/src/test/kotlin/com/oqaris/geonotecam/app/AppConfigurationTest.kt`
- **Comando:** `./gradlew testDebugUnitTest`

### Pruebas de Integración de Build y Variantes
- **Objetivo:** Verificar que Gradle resuelva correctamente las dependencias desde `libs.versions.toml`, compile los convention plugins de `build-logic`, arme las variantes `dev`, `qa` y `prod` y ejecute el linter.
- **Comandos:**
  - `./gradlew assembleDevDebug`
  - `./gradlew ktlintCheck`

### Matriz de Verificación de Requisitos
- `RF-001` (Version Catalog): Verificado en sincronización y compilación sin advertencias de dependencias.
- `RF-002` (Convention Plugins): Verificado mediante la evaluación correcta de `:app`, `:core:model`, `:core:common`, `:core:testing`, `:core:designsystem`.
- `RF-003` (Flavors): Verificado por compilación de `assembleDevDebug` generando `com.oqaris.geonotecam.dev`.
- `RF-004` (CI/CD): Verificado por la existencia y validez sintáctica de `.github/workflows/ci.yml`.
- `RF-005` (Modelos Puros): Verificado por `ModelImmutabilityTest.kt` sin dependencias de Android.
- `RF-006` (Concurrencia): Verificado por `CoroutineDispatchersTest.kt` y `AppResultTest.kt`.
- `RF-007` (Infraestructura Test): Verificado por `MainDispatcherRuleTest.kt`.
- `RF-008` (Manejo de Errores): Verificado por detención estricta ante errores en suite `./gradlew testDebugUnitTest`.
- `RF-009` (Design System): Verificado por `GeoNoteCamThemeTest.kt` comprobando inicialización de esquemas claro/oscuro y contraste.
- `RF-010` (Diseño Adaptativo WindowSizeClass): Verificado por `GeoNoteCamAdaptiveThemeTest.kt` comprobando la correcta inyección de tokens de espaciado en `Compact`, `Medium` y `Expanded`.
- `RF-011` (Convention Plugin Multi-Servicio): Verificado mediante compilación de `:core:telemetry` y `:core:location` aplicando `geonotecam.android.library.services` y comprobando la existencia de los sourceSets y variantes `gms` y `hms`.

---

## 6. Plugin de Convención para Bibliotecas Multi-Servicio (`AndroidLibraryServicesConventionPlugin`)

### Justificación
Para erradicar la duplicación de configuración manual de `flavorDimensions` y `productFlavors` en módulos de biblioteca periféricos como `:core:telemetry` y `:core:location`, se introduce el plugin `geonotecam.android.library.services`.

### Estructura de Componentes
```text
build-logic/convention/
├── src/main/kotlin/
│   ├── AndroidLibraryServicesConventionPlugin.kt  # Aplica configureServicesFlavor() sobre LibraryExtension
│   └── extensions/
│       └── FlavorConfiguration.kt                 # configureServicesFlavor() existente
└── build.gradle.kts                               # Registra geonotecam.android.library.services
```

### Comportamiento
1. Verifica la presencia de `com.android.library`.
2. Invoca `configureServicesFlavor(this)` para registrar la dimensión `services` con `gms` y `hms`.
3. Permite a los módulos cliente declarar directamente dependencias segregadas vía `gmsImplementation` y `hmsImplementation`.

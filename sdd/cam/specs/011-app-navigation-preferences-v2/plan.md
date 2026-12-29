# Plan técnico 011: Navegación tipada, preferencias v2, puertos y telemetría 2.0

> **Estado:** Aprobado
> **Especificación:** [spec.md](spec.md) · **Constitución:** `docs/constitution.md`

## 1. Resumen del enfoque

1. **Navegación:** `MainActivity` sustituye el `when` manual por un `NavHost` de Navigation Compose 2.8 con rutas `@Serializable` (kotlinx-serialization) definidas solo en `app`. Las pantallas de feature siguen recibiendo callbacks y no conocen el `NavController`.
2. **Preferencias v2:** el `.proto` de marca de agua conserva sus campos 1–9 (solo lectura para migrar) y añade versión de esquema, lista de perfiles, perfil activo y notas (13–14, usadas en 016). Una `DataMigration` de DataStore traslada la configuración 1.x al perfil predeterminado. Se crean dos archivos nuevos: `camera_preferences.pb` y `app_preferences.pb`, cada uno con su serializador, *mapper* tolerante a valores desconocidos y repositorio.
3. **Puertos:** `DeviceSensorPort` sustituye a `OrientationSensorPort` (misma operación, ampliable en 014/015); nuevos `CameraPreferencesRepository` y `AppPreferencesRepository` con actualización atómica por transformación. Un *fake* por puerto en `:core:testing`.
4. **Telemetría:** `RemoteAppConfig` gana los interruptores de 2.0 (logo, importación, plantillas, HDR, máximo de perfiles) con defaults y saneado; la app registra `design_direction = expedition` al iniciar.
5. **Tema:** `MainActivity` observa las preferencias generales y pasa modo y colores del sistema a `GeoNoteCamTheme`.

## 2. Componentes existentes a reutilizar

| Componente existente | Ubicación | Para qué se usa aquí |
|----------------------|-----------|----------------------|
| `WatermarkPreferencesSerializer`, `WatermarkPreferencesMapper`, `SettingsRepositoryImpl` | `core/datastore` | Se amplían a v2 (perfil activo) sin cambiar el puerto `SettingsRepository` |
| `DataStoreFactory` + `ReplaceFileCorruptionHandler` | `core/datastore/di` | Mismo patrón para los archivos nuevos (RF-006) |
| `DeviceOrientationSensor` | `core/camera` | Pasa a ser `DeviceSensorAdapter` e implementa `DeviceSensorPort` |
| `RemoteConfigRepositoryImpl`, `RemoteConfigDefaults` | `core/telemetry` | Se añaden claves y saneado |
| `PhotoPreviewViewModel` | `feature/gallery` | Ya informa del error de carga (RF-003); se navega a él con argumento tipado |
| `GeoNoteCamTheme(themeMode, dynamicColor)` | `core/designsystem` (spec 010) | Recibe la preferencia general |

## 3. Diseño

```text
gradle/libs.versions.toml                                  (modificado: navigation-compose 2.8.4, kotlinx-serialization 1.7.3, plugin)
build.gradle.kts                                           (modificado: plugin de serialización apply false)
core/model/src/main/kotlin/.../core/model/
  CameraPreferences.kt          (nuevo) AspectRatioMode, GridMode, CaptureQuality, JpegQuality, TimerDuration, SaveLocation, CameraPreferences
  AppPreferences.kt             (nuevo)
  WatermarkTemplate.kt          (nuevo)
  RemoteAppConfig.kt            (modificado) + interruptores 2.0
  repository/DeviceSensorPort.kt            (nuevo; sustituye a OrientationSensorPort.kt, eliminado)
  repository/CameraPreferencesRepository.kt (nuevo)
  repository/AppPreferencesRepository.kt    (nuevo)
core/testing/.../fakes/
  FakeDeviceSensorPort.kt (nuevo; sustituye a FakeOrientationSensorPort.kt), FakeCameraPreferencesRepository.kt, FakeAppPreferencesRepository.kt (nuevos)
core/datastore/src/main/proto/
  watermark_preferences.proto   (modificado: v2)
  camera_preferences.proto      (nuevo)
  app_preferences.proto         (nuevo)
core/datastore/src/main/kotlin/.../core/datastore/
  mapper/EnumParsing.kt                        (nuevo) parseo tolerante de enums
  mapper/WatermarkPreferencesMapper.kt         (modificado) perfiles y perfil activo
  mapper/CameraPreferencesMapper.kt, AppPreferencesMapper.kt   (nuevos)
  migration/WatermarkPreferencesV1Migration.kt (nuevo)
  serializer/CameraPreferencesSerializer.kt, AppPreferencesSerializer.kt (nuevos); WatermarkPreferencesSerializer.kt (modificado: default v2)
  repository/SettingsRepositoryImpl.kt         (modificado)
  repository/CameraPreferencesRepositoryImpl.kt, AppPreferencesRepositoryImpl.kt (nuevos)
  di/DataStoreModule.kt                        (modificado)
core/datastore/src/test/resources/watermark_preferences_v1.pb (nuevo: archivo real 1.x)
core/camera/.../DeviceSensorAdapter.kt (renombrado desde DeviceOrientationSensor.kt), di/CameraModule.kt (modificado)
core/telemetry/.../config/RemoteConfigDefaults.kt, RemoteConfigRepositoryImpl.kt (modificados); docs/remote_config_template.json (modificado)
feature/camera/domain/.../ObserveOrientationUseCase.kt (modificado: DeviceSensorPort)
feature/settings/domain/.../usecase/
  ObserveCameraPreferencesUseCase.kt, UpdateCameraPreferencesUseCase.kt,
  ObserveAppPreferencesUseCase.kt, UpdateAppPreferencesUseCase.kt (nuevos); di (modificado)
app/build.gradle.kts                        (modificado: plugin de serialización, navigation-compose)
app/proguard-rules.pro                      (modificado: rutas serializables)
app/src/main/kotlin/.../app/navigation/GeoNoteCamRoutes.kt   (nuevo)
app/src/main/kotlin/.../app/navigation/GeoNoteCamNavHost.kt  (nuevo)
app/src/main/kotlin/.../app/telemetry/AppAnalytics.kt        (nuevo)
app/src/main/kotlin/.../app/MainActivity.kt                  (modificado)
app/src/main/kotlin/.../app/GeoNoteCamApplication.kt         (modificado)
app/src/test/... (modificados: grafos Koin con DeviceSensorPort)
```

- **Rutas:** `CameraRoute` (objeto), `SettingsRoute(tab: Int = 0)`, `PhotoViewerRoute(photoUri: String)`. `launchSingleTop = true` evita apilar dos veces la misma pantalla.
- **Migración:** `WatermarkPreferencesV1Migration.shouldMigrate(p) = p.schemaVersion < 2`; `migrate` construye un `WatermarkConfigProto` con los campos 1–9 (con las mismas reglas de defaults que el mapper 1.x), lo mete en el perfil `profile-default`, marca `active_profile_id` y `schema_version = 2` en el mismo objeto devuelto (DataStore lo escribe de forma atómica).
- **Tolerancia:** `EnumParsing.parseOrDefault(name, default)` devuelve el default ante cadenas vacías o desconocidas (RF-009). Para booleanos cuyo default es `true` se usa `optional bool` (presencia explícita).
- **Repositorios de preferencias:** `observe(): Flow<T>` con `catch(IOException) → default` y `flowOn(io)`; `update(transform)` usa `dataStore.updateData` en `io` y devuelve `AppResult`.
- **Remote config:** `RemoteConfigRepositoryImpl.buildCurrentConfig()` lee las claves nuevas, sanea plantillas (RF-014) y máximo de perfiles (RF-015).

## 4. Trazabilidad

| Requisito | Componentes que lo implementan | Prueba que lo demuestra |
|-----------|--------------------------------|-------------------------|
| RF-001 | `GeoNoteCamNavHost`, `MainActivity` | `GeoNoteCamRoutesTest` (rutas) + validación local de navegación |
| RF-002 | `PhotoViewerRoute`, `GeoNoteCamNavHost` | `GeoNoteCamRoutesTest.photoViewerRoute_keepsUri` |
| RF-003 | `PhotoPreviewViewModel` (existente) | `PhotoPreviewViewModelTest.loadPhoto_failure_setsError` (existente) |
| RF-004 | `WatermarkPreferencesV1Migration`, `WatermarkPreferencesMapper` | `WatermarkPreferencesV1MigrationTest` (lee `watermark_preferences_v1.pb`) |
| RF-005 | `WatermarkPreferencesSerializer.defaultValue` | `WatermarkPreferencesSerializerTest.defaultValue_hasSingleDefaultProfile` |
| RF-006 | `ReplaceFileCorruptionHandler` en `DataStoreModule`, serializadores | `CameraPreferencesSerializerTest.corruptBytes_throwCorruption` |
| RF-007 | `CameraPreferences`, `CameraPreferencesMapper`, `CameraPreferencesRepositoryImpl` | `CameraPreferencesRepositoryImplTest`, `CameraPreferencesMapperTest` |
| RF-008 | `AppPreferences`, `AppPreferencesMapper`, `AppPreferencesRepositoryImpl` | `AppPreferencesRepositoryImplTest` |
| RF-009 | `EnumParsing`, mappers | `CameraPreferencesMapperTest.unknownGrid_fallsBackToDefault` |
| RF-010 | `MainActivity` + `ObserveAppPreferencesUseCase` | `ObserveAppPreferencesUseCaseTest` + validación local |
| RF-011 | `DeviceSensorPort`, `DeviceSensorAdapter`, `ObserveOrientationUseCase` | `ObserveOrientationUseCaseTest`, `DeviceSensorAdapterTest` |
| RF-012 | `RemoteAppConfig`, `RemoteConfigRepositoryImpl` | `RemoteConfigRepositoryImplTest.v2Flags_readFromDataSource` |
| RF-013 | `RemoteConfigDefaults` | `RemoteConfigRepositoryImplTest.defaultConfig_hasV2Defaults` |
| RF-014 | `RemoteConfigRepositoryImpl.parseTemplates` | `RemoteConfigRepositoryImplTest.unknownTemplates_areIgnored` |
| RF-015 | `RemoteConfigRepositoryImpl` | `RemoteConfigRepositoryImplTest.maxProfiles_isClamped` |
| RF-016 | `AppAnalytics.trackDesignDirection`, `GeoNoteCamApplication` | `AppAnalyticsTest` |

## 5. Contratos

```kotlin
// :core:model
enum class AspectRatioMode { RATIO_4_3, RATIO_16_9, RATIO_1_1, FULL }
enum class GridMode { NONE, RULE_OF_THIRDS, GOLDEN_RATIO, DIAGONALS, CENTER_CROSS }
enum class CaptureQuality(val targetMegapixels: Int?) { MAXIMUM(null), HIGH(12), MEDIUM(8) }
enum class JpegQuality(val value: Int) { STANDARD(85), HIGH(92), MAXIMUM(97) }
enum class TimerDuration(val seconds: Int) { OFF(0), THREE_SECONDS(3), TEN_SECONDS(10) }
enum class SaveLocation(val relativePath: String) { DCIM_GEONOTECAM("DCIM/GeoNoteCam"), PICTURES_GEONOTECAM("Pictures/GeoNoteCam") }
data class CameraPreferences(aspectRatio, gridMode, isLevelEnabled, timer, isVolumeShutterEnabled, isShutterSoundEnabled,
    isHapticsEnabled, isMirrorFrontCamera, captureQuality, jpegQuality, saveLocation, isResolutionNoticeShown)
data class AppPreferences(themeMode: ThemeMode = SYSTEM, isDynamicColorEnabled: Boolean = false, isShareWithoutLocationDefault: Boolean = false)
enum class WatermarkTemplate { CLASSIC, BAND, MINIMAL, LABEL }

interface DeviceSensorPort { fun observeOrientation(): Flow<CameraOrientation> }
interface CameraPreferencesRepository {
    fun observeCameraPreferences(): Flow<CameraPreferences>
    suspend fun getCameraPreferences(): AppResult<CameraPreferences>
    suspend fun updateCameraPreferences(transform: (CameraPreferences) -> CameraPreferences): AppResult<Unit>
}
interface AppPreferencesRepository {
    fun observeAppPreferences(): Flow<AppPreferences>
    suspend fun updateAppPreferences(transform: (AppPreferences) -> AppPreferences): AppResult<Unit>
}
data class RemoteAppConfig(..., val isLogoEnabled: Boolean = true, val isImportEnabled: Boolean = true,
    val enabledTemplates: Set<WatermarkTemplate> = WatermarkTemplate.entries.toSet(), val isHdrEnabled: Boolean = false,
    val maxProfiles: Int = 5)

// :app
@Serializable data object CameraRoute
@Serializable data class SettingsRoute(val tab: Int = 0)
@Serializable data class PhotoViewerRoute(val photoUri: String)
fun AnalyticsTracker.trackDesignDirection()   // design_direction = expedition
```

## 6. Modelo de datos

```proto
message WatermarkPreferences {        // watermark_preferences.pb
  // 1–9: esquema 1.x, solo lectura para migrar (no reutilizar)
  int32 schema_version = 10;          // 0 = archivo 1.x; 2 = esquema actual
  repeated WatermarkProfileProto profiles = 11;
  string active_profile_id = 12;
  repeated string recent_notes = 13;  // spec 016
  repeated string pinned_notes = 14;  // spec 016
  // 15–29 reservados
}
message WatermarkProfileProto { string id = 1; string name = 2; WatermarkConfigProto config = 3; int32 photo_counter = 4; }
message WatermarkConfigProto { 1–9: campos de 1.x renumerados; 10–49 reservados para estilo, plantillas y formatos (spec 015) }

message CameraPreferences {           // camera_preferences.pb
  string aspect_ratio = 1; string grid_mode = 2; bool level_enabled = 3; int32 timer_seconds = 4;
  optional bool volume_shutter_enabled = 5; optional bool shutter_sound_enabled = 6; optional bool haptics_enabled = 7;
  bool mirror_front_camera = 8; string capture_quality = 9; int32 jpeg_quality = 10; string save_location = 11;
  bool resolution_notice_shown = 12;
}
message AppPreferences {              // app_preferences.pb
  string theme_mode = 1; bool dynamic_color = 2; bool share_without_location_default = 3;
}
```

La migración 1.x → 2 se ejecuta una sola vez (versión de esquema) y es atómica (una única transacción de DataStore).

## 7. Decisiones

### D-01: Rutas tipadas con kotlinx-serialization
- **Elegido:** Navigation Compose 2.8.4 con rutas `@Serializable` solo en `app` (Q-07).
- **Descartado:** rutas de texto (frágiles con argumentos como URIs que contienen «/»).
- **Motivo:** argumentos seguros en compilación; las features siguen desacopladas por callbacks.

### D-02: Perfiles dentro del mismo archivo de marca
- **Elegido:** `repeated WatermarkProfileProto` en `watermark_preferences.pb` desde ya, con un único perfil hasta la spec 016.
- **Descartado:** migrar dos veces (ahora a v2 plano y en 016 a perfiles).
- **Motivo:** una sola migración de datos de usuario, que es el cambio más arriesgado del plan.

### D-03: Puertos ampliados con la funcionalidad que los usa
- **Elegido:** en 011 solo `DeviceSensorPort` (orientación) y los de preferencias; enfoque, zoom, recorte, listado de fotos, logo, inclinación y rumbo se añaden en 012–018.
- **Descartado:** declarar todos los métodos ya con adaptadores vacíos.
- **Motivo:** evita métodos de puerto sin implementación real y mantiene cada spec verificable.

### D-04: `optional bool` para booleanos con default verdadero
- **Elegido:** presencia explícita de proto3 para volumen, sonido y háptica.
- **Descartado:** nombres invertidos (`disable_*`).
- **Motivo:** el archivo refleja la intención y un valor ausente toma el default correcto.

## 8. Riesgos

| Riesgo | Impacto | Mitigación |
|--------|---------|------------|
| Migración que pierde datos de usuarios 1.x | Alto | Prueba con `.pb` real de 1.x; versión de esquema escrita en la misma transacción |
| R8 elimina serializadores de rutas | Medio | Reglas `-keep` para el paquete de rutas en `proguard-rules.pro`; validar `assembleProdGmsRelease` en local |
| Rutas con URIs `content://` | Bajo | Argumento `String` codificado por la serialización de Navigation |
| Sin compilación Android en remoto | Medio | Harness con *stubs*; validación local listada en `implementation-notes.md` |

## 9. Estrategia de pruebas

- **Unitarias:** modelos (`CameraPreferencesTest`), mappers, migración con archivo real, repositorios con `DataStore` en memoria, serializadores, remote config, casos de uso de preferencias, `ObserveOrientationUseCase`, `AppAnalyticsTest`, `GeoNoteCamRoutesTest`. Comando: `./gradlew testDebugUnitTest`.
- **Integración:** grafos Koin de `app` (`CameraKoinGraphTest`, `GalleryKoinGraphTest`) actualizados.
- **De extremo a extremo:** no aplica (F-43). Navegación y tema se validan manualmente en local.

## 10. Cumplimiento de la constitución

| Principio | Cómo lo cumple este plan |
|-----------|--------------------------|
| P1 | Modelos y puertos nuevos en `:core:model` (JVM puro); DataStore, sensores y navegación quedan en adaptadores y `app` |
| P2 | Spec, plan y tareas aprobados antes del código |
| P3 | Fakes nuevos en `:core:testing`; pruebas primero en mappers, migración y repositorios |
| P4 | Lecturas en `Dispatchers.IO`; corrupción y valores desconocidos degradan a defaults |
| P5 | Nombre del perfil predeterminado localizado en UI; sin literales nuevos de interfaz |
| P6 | Repositorios nuevos con Koin DSL (`single`, `factoryOf`) |
| P7 | La orientación sigue llegando por flujo, sin recrear la Activity |
| P8 | Dependencias Apache 2.0 registradas en `libs.versions.toml` |
| P9 | Commits `feat(datastore)`, `feat(app)`… |
| P10 | Interruptores remotos en GMS y HMS por el mismo `RemoteConfigDataSource`; plantilla JSON actualizada |

## 11. Auditoría de consistencia

**Resultado:** APROBADA
**Fecha:** 2026-10-25

| Comprobación | Resultado | Observaciones |
|--------------|-----------|---------------|
| Cada requisito de spec.md tiene diseño y prueba | Sí | RF-001 y RF-010 se completan con validación manual local |
| Nada del plan excede el alcance de spec.md | Sí | Notas y perfiles solo reservan campos |
| Ningún principio de la constitución se incumple | Sí | |
| El stack usado está autorizado | Sí | Navigation y kotlinx-serialization (Apache 2.0) previstos en el plan 2.0 |
| Se reutiliza lo existente; no hay abstracciones duplicadas | Sí | `OrientationSensorPort` se absorbe, no se duplica |
| Cada caso límite y cada RNF tiene respuesta | Sí | |

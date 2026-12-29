# Tareas 011: Navegación tipada, preferencias v2, puertos y telemetría 2.0

> **Estado:** Aprobado
> **Plan:** [plan.md](plan.md) · **Especificación:** [spec.md](spec.md)

## Fase 1: Modelos y puertos (dominio)

- [x] **T01** Modelos de preferencias de cámara y generales, y plantillas
  - Requisitos: RF-007, RF-008
  - Archivos: `core/model/src/main/kotlin/com/oqaris/geonotecam/core/model/CameraPreferences.kt`, `core/model/src/main/kotlin/com/oqaris/geonotecam/core/model/AppPreferences.kt`, `core/model/src/main/kotlin/com/oqaris/geonotecam/core/model/WatermarkTemplate.kt`, `core/model/src/test/kotlin/com/oqaris/geonotecam/core/model/PreferencesModelTest.kt`
  - Hecho cuando: `PreferencesModelTest` verifica todos los valores por defecto de RF-007 y RF-008.

- [x] **T02** Puertos de sensores y de preferencias con sus fakes
  - Requisitos: RF-007, RF-008, RF-011
  - Archivos: `core/model/.../repository/DeviceSensorPort.kt`, `core/model/.../repository/CameraPreferencesRepository.kt`, `core/model/.../repository/AppPreferencesRepository.kt`, `core/testing/.../fakes/FakeDeviceSensorPort.kt`, `core/testing/.../fakes/FakeCameraPreferencesRepository.kt`, `core/testing/.../fakes/FakeAppPreferencesRepository.kt`, `core/testing/src/test/kotlin/com/oqaris/geonotecam/core/testing/fakes/FakePreferencesRepositoriesTest.kt`
  - Hecho cuando: `OrientationSensorPort` y su fake desaparecen, los fakes nuevos tienen prueba y `:core:testing` pasa.

- [x] **T03** Configuración remota 2.0 en el modelo
  - Requisitos: RF-012, RF-013
  - Archivos: `core/model/src/main/kotlin/com/oqaris/geonotecam/core/model/RemoteAppConfig.kt`
  - Hecho cuando: `RemoteAppConfig()` tiene logo y importación activados, las cuatro plantillas, HDR desactivado y 5 perfiles.

## Fase 2: Persistencia v2 (DataStore)

- [x] **T04** Esquemas proto v2 y archivo real 1.x de prueba
  - Requisitos: RF-004, RF-005
  - Archivos: `core/datastore/src/main/proto/watermark_preferences.proto`, `core/datastore/src/main/proto/camera_preferences.proto`, `core/datastore/src/main/proto/app_preferences.proto`, `core/datastore/src/test/resources/watermark_preferences_v1.pb`
  - Hecho cuando: `protoc` genera las clases lite y los campos 1–9 de 1.x conservan su número.

- [x] **T05** Migración 1.x → v2 y mapper por perfiles
  - Requisitos: RF-004, RF-005
  - Archivos: `core/datastore/.../migration/WatermarkPreferencesV1Migration.kt`, `core/datastore/.../mapper/WatermarkPreferencesMapper.kt`, `core/datastore/.../serializer/WatermarkPreferencesSerializer.kt`, `core/datastore/src/test/kotlin/com/oqaris/geonotecam/core/datastore/WatermarkPreferencesV1MigrationTest.kt`, `core/datastore/src/test/kotlin/com/oqaris/geonotecam/core/datastore/WatermarkPreferencesSerializerTest.kt`
  - Hecho cuando: la prueba que lee `watermark_preferences_v1.pb` obtiene en el perfil activo exactamente los valores 1.x y el default tiene un único perfil.

- [x] **T06** Repositorio de marca sobre el perfil activo
  - Requisitos: RF-004, RF-005
  - Archivos: `core/datastore/.../repository/SettingsRepositoryImpl.kt`, `core/datastore/src/test/kotlin/com/oqaris/geonotecam/core/datastore/SettingsRepositoryImplTest.kt`
  - Hecho cuando: actualizar y restablecer modifican solo el perfil activo y las pruebas existentes siguen pasando.

- [x] **T07** Preferencias de cámara: serializador, mapper y repositorio
  - Requisitos: RF-006, RF-007, RF-009
  - Archivos: `core/datastore/.../mapper/EnumParsing.kt`, `core/datastore/.../mapper/CameraPreferencesMapper.kt`, `core/datastore/.../serializer/CameraPreferencesSerializer.kt`, `core/datastore/.../repository/CameraPreferencesRepositoryImpl.kt`, `core/datastore/src/test/kotlin/com/oqaris/geonotecam/core/datastore/CameraPreferencesMapperTest.kt`, `core/datastore/src/test/kotlin/com/oqaris/geonotecam/core/datastore/CameraPreferencesRepositoryImplTest.kt`
  - Hecho cuando: las pruebas cubren defaults, ida y vuelta, valor desconocido y bytes corruptos.

- [x] **T08** Preferencias generales: serializador, mapper, repositorio y DI
  - Requisitos: RF-006, RF-008, RF-009
  - Archivos: `core/datastore/.../mapper/AppPreferencesMapper.kt`, `core/datastore/.../serializer/AppPreferencesSerializer.kt`, `core/datastore/.../repository/AppPreferencesRepositoryImpl.kt`, `core/datastore/.../di/DataStoreModule.kt`, `core/datastore/src/test/kotlin/com/oqaris/geonotecam/core/datastore/AppPreferencesRepositoryImplTest.kt`
  - Hecho cuando: el módulo Koin crea los tres DataStore (marca con migración) y las pruebas pasan.

## Fase 3: Sensores, telemetría y casos de uso

- [x] **T09** Adaptador de sensores y caso de uso de orientación
  - Requisitos: RF-011
  - Archivos: `core/camera/.../DeviceSensorAdapter.kt`, `core/camera/.../di/CameraModule.kt`, `core/camera/src/test/kotlin/com/oqaris/geonotecam/core/camera/DeviceSensorAdapterTest.kt`, `core/camera/src/test/kotlin/com/oqaris/geonotecam/core/camera/CameraModuleTest.kt`, `feature/camera/domain/.../usecase/ObserveOrientationUseCase.kt`, `feature/camera/domain/src/test/kotlin/com/oqaris/geonotecam/feature/camera/domain/ObserveOrientationUseCaseTest.kt`
  - Hecho cuando: la orientación llega por `DeviceSensorPort` y las pruebas de cámara pasan.

- [x] **T10** Interruptores remotos con saneado
  - Requisitos: RF-012, RF-013, RF-014, RF-015
  - Archivos: `core/telemetry/.../config/RemoteConfigDefaults.kt`, `core/telemetry/.../config/RemoteConfigRepositoryImpl.kt`, `core/telemetry/src/test/kotlin/com/oqaris/geonotecam/core/telemetry/config/RemoteConfigRepositoryImplTest.kt`, `docs/remote_config_template.json`
  - Hecho cuando: las pruebas cubren lectura, defaults, plantillas desconocidas o vacías y máximo acotado.

- [x] **T11** Casos de uso de preferencias
  - Requisitos: RF-007, RF-008, RF-010
  - Archivos: `feature/settings/domain/.../usecase/ObserveCameraPreferencesUseCase.kt`, `UpdateCameraPreferencesUseCase.kt`, `ObserveAppPreferencesUseCase.kt`, `UpdateAppPreferencesUseCase.kt`, `feature/settings/domain/.../di/SettingsDomainModule.kt`, `feature/settings/domain/src/test/kotlin/com/oqaris/geonotecam/feature/settings/domain/PreferencesUseCasesTest.kt`
  - Hecho cuando: los cuatro casos de uso tienen prueba con fakes y están en el módulo Koin.

## Fase 4: App (navegación, tema y analítica)

- [x] **T12** Dependencias y rutas tipadas
  - Requisitos: RF-001, RF-002
  - Archivos: `gradle/libs.versions.toml`, `build.gradle.kts`, `app/build.gradle.kts`, `app/proguard-rules.pro`, `app/src/main/kotlin/com/oqaris/geonotecam/app/navigation/GeoNoteCamRoutes.kt`, `app/src/test/kotlin/com/oqaris/geonotecam/app/GeoNoteCamRoutesTest.kt`
  - Hecho cuando: las rutas compilan con el plugin de serialización y la prueba de rutas verifica los argumentos.

- [x] **T13** NavHost, tema desde preferencias y propiedad de usuario
  - Requisitos: RF-001, RF-002, RF-003, RF-010, RF-016
  - Archivos: `app/src/main/kotlin/com/oqaris/geonotecam/app/navigation/GeoNoteCamNavHost.kt`, `app/src/main/kotlin/com/oqaris/geonotecam/app/MainActivity.kt`, `app/src/main/kotlin/com/oqaris/geonotecam/app/GeoNoteCamApplication.kt`, `app/src/main/kotlin/com/oqaris/geonotecam/app/telemetry/AppAnalytics.kt`, `app/src/test/kotlin/com/oqaris/geonotecam/app/AppAnalyticsTest.kt`, `app/src/test/kotlin/com/oqaris/geonotecam/app/CameraKoinGraphTest.kt`
  - Hecho cuando: `MainActivity` usa `NavHost`, el tema sale de las preferencias generales, `AppAnalyticsTest` pasa y la suite completa y `ktlintCheck` están en verde.

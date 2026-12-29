# Tareas 015: Estilos, campos y formatos de la marca de agua

> **Estado:** Aprobado
> **Plan:** [plan.md](plan.md) · **Especificación:** [spec.md](spec.md)

## Fase 1: Dominio puro

- [x] **T01** Modelos de estilo, formatos, campos y configuración ampliada
  - Requisitos: RF-001, RF-003, RF-004, RF-018, RF-020
  - Archivos: `core/model/.../WatermarkStyle.kt`, `core/model/.../WatermarkFormats.kt`, `core/model/.../WatermarkField.kt`, `core/model/.../WatermarkLabels.kt`, `core/model/.../WatermarkConfig.kt`, `core/model/.../WatermarkPosition.kt`, `core/model/src/test/kotlin/com/oqaris/geonotecam/core/model/WatermarkStyleModelTest.kt`
  - Hecho cuando: las pruebas cubren valores por defecto, opacidad fuera de rango, normalización del orden y `effectiveFor` con plantilla y logo desactivados.

- [x] **T02** Coordenadas DD, DMS, DDM y UTM
  - Requisitos: RF-005, RF-006
  - Archivos: `core/model/.../format/CoordinateFormatter.kt`, `core/model/.../format/Utm.kt`, `core/model/src/test/kotlin/com/oqaris/geonotecam/core/model/format/CoordinateFormatterTest.kt`
  - Hecho cuando: los valores UTM coinciden con PROJ (≤ 1 m) en siete puntos de referencia, incluidas 32V y 33X, y fuera de rango se degrada a DD.

- [x] **T03** Fecha, unidades, dirección y rumbo
  - Requisitos: RF-007, RF-008, RF-009, RF-010, RF-011
  - Archivos: `core/model/.../format/DateTimeTextFormatter.kt`, `core/model/.../format/UnitFormatter.kt`, `core/model/.../format/AddressFormatter.kt`, `core/model/.../format/HeadingFormatter.kt`, `core/model/.../Heading.kt`, pruebas `DateTimeTextFormatterTest`, `UnitFormatterTest`, `AddressFormatterTest`, `HeadingTest`
  - Hecho cuando: las pruebas cubren los ejemplos de la especificación, el patrón no válido y el rumbo 359.6° → 0° N.

- [x] **T04** Contenido de la marca: etiquetas, orden y título
  - Requisitos: RF-013, RF-014, RF-019, RF-020
  - Archivos: `core/model/.../watermark/WatermarkTextBuilder.kt`, `core/model/.../WatermarkMetadata.kt`, `core/model/src/test/kotlin/com/oqaris/geonotecam/core/model/watermark/WatermarkContentTest.kt`
  - Hecho cuando: las pruebas cubren orden, etiquetas inyectadas, título de Etiqueta, precisión, contador y compatibilidad de `buildLines`.

- [x] **T05** Layout por plantilla, posición, margen, iconos y logo
  - Requisitos: RF-001, RF-002, RF-003, RF-004, RF-016
  - Archivos: `core/model/.../watermark/WatermarkLayoutSpec.kt`, `core/model/src/test/kotlin/com/oqaris/geonotecam/core/model/watermark/WatermarkTemplatesLayoutTest.kt`
  - Hecho cuando: hay pruebas de geometría por plantilla, Banda con 4 líneas y elipsis, centro inferior con margen L, tamaño y opacidad, y logo a la izquierda; las pruebas previas del calculador siguen en verde.

## Fase 2: Puertos, persistencia y adaptadores

- [x] **T06** Puertos y fakes
  - Requisitos: RF-011, RF-012, RF-015, RF-016, RF-021
  - Archivos: `core/model/.../repository/DeviceSensorPort.kt`, `core/model/.../repository/LogoRepository.kt`, `core/model/.../repository/SettingsRepository.kt`, `core/model/.../RenderOptions.kt`, `core/model/.../WatermarkedPhoto.kt`, `core/model/.../PhotoDetailInfo.kt`, `core/testing/.../fakes/FakeDeviceSensorPort.kt`, `core/testing/.../fakes/FakeLogoRepository.kt`, `core/testing/.../fakes/FakeSettingsRepository.kt`
  - Hecho cuando: los módulos compilan con los fakes ampliados y las pruebas existentes siguen en verde.

- [x] **T07** Esquema y mapper de estilo; contador por perfil
  - Requisitos: RF-015, RF-020
  - Archivos: `core/datastore/src/main/proto/watermark_preferences.proto`, `core/datastore/.../mapper/WatermarkPreferencesMapper.kt`, `core/datastore/.../repository/SettingsRepositoryImpl.kt`, `core/datastore/src/test/kotlin/com/oqaris/geonotecam/core/datastore/WatermarkPreferencesStyleMapperTest.kt`, `core/datastore/src/test/kotlin/com/oqaris/geonotecam/core/datastore/SettingsRepositoryCounterTest.kt`
  - Hecho cuando: ida y vuelta de todos los campos, valores por defecto con campos ausentes, `date_style` derivado del patrón y contador del perfil activo probados.

- [x] **T08** Sensor de rumbo, logo, EXIF/XMP y motor con plantillas
  - Requisitos: RF-001, RF-011, RF-012, RF-016, RF-017, RF-021
  - Archivos: `core/camera/.../DeviceSensorAdapter.kt`, `core/camera/src/test/.../DeviceSensorAdapterTest.kt`, `core/storage/.../logo/LogoRepositoryImpl.kt`, `core/storage/.../exif/XmpPacket.kt`, `core/storage/.../exif/ExifMetadataWriter.kt`, `core/storage/.../exif/ExifMetadataReader.kt`, `core/storage/.../repository/PhotoStorageRepositoryImpl.kt`, `core/storage/.../di/StorageModule.kt`, `core/storage/src/test/.../XmpPacketTest.kt`, `core/storage/src/test/.../ExifMetadataWriterTest.kt`, `core/watermark/.../renderer/CanvasWatermarkRenderer.kt`, `core/watermark/.../engine/DefaultWatermarkEngine.kt`, `core/watermark/.../engine/BitmapDecoder.kt`, `core/watermark/src/test/.../DefaultWatermarkEngineTest.kt`
  - Hecho cuando: las pruebas de sensor sin hardware, XMP, EXIF ampliado y logo (dibujado y omitido) pasan.

## Fase 3: Casos de uso y presentación

- [x] **T09** Captura con etiquetas, rumbo, contador, logo y configuración remota
  - Requisitos: RF-011, RF-012, RF-015, RF-017, RF-018
  - Archivos: `feature/camera/domain/.../usecase/CaptureAndSavePhotoUseCase.kt`, `feature/camera/domain/.../di/CameraDomainModule.kt`, `feature/camera/domain/src/test/.../CaptureAndSavePhotoUseCaseTest.kt`, `feature/settings/domain/.../usecase/ManageLogoUseCase.kt`, `feature/settings/domain/.../usecase/CheckHeadingAvailabilityUseCase.kt`, `feature/settings/domain/.../di/SettingsDomainModule.kt`, `feature/settings/domain/src/test/.../ManageLogoUseCaseTest.kt`
  - Hecho cuando: las pruebas de declinación, rumbo ausente, contador solo con éxito, logo omitido y plantilla deshabilitada pasan.

- [x] **T10** Cámara: etiquetas, rumbo en vivo y vista previa con plantilla y logo
  - Requisitos: RF-001, RF-011, RF-012, RF-016, RF-019
  - Archivos: `core/designsystem/.../component/watermark/WatermarkSpecOverlay.kt`, `core/designsystem/.../component/watermark/WatermarkLabelsResources.kt`, `core/designsystem/.../component/watermark/LogoBitmap.kt`, `core/designsystem/src/main/res/values*/strings.xml`, `feature/camera/presentation/.../CameraViewModel.kt`, `feature/camera/presentation/.../CameraUiState.kt`, `feature/camera/presentation/.../components/LiveWatermarkOverlay.kt`, `feature/camera/presentation/.../CameraScreen.kt`, `feature/camera/presentation/src/test/.../CameraViewModelTest.kt`
  - Hecho cuando: las pruebas del ViewModel (rumbo solo visible y activo, sin sensor, etiquetas y plantilla efectiva en la captura) pasan y el código Compose compila.

- [x] **T11** Ajustes: vista previa, estilo, formatos, campos, logo y orden
  - Requisitos: RF-001, RF-003, RF-004, RF-005, RF-007, RF-008, RF-009, RF-010, RF-012, RF-014, RF-016, RF-017, RF-018, RF-020, RF-022
  - Archivos: `feature/settings/presentation/.../SettingsViewModel.kt`, `feature/settings/presentation/.../SettingsUiState.kt`, `feature/settings/presentation/.../SettingsScreen.kt`, `feature/settings/presentation/.../components/WatermarkPreviewSection.kt`, `feature/settings/presentation/.../components/WatermarkStyleSection.kt`, `feature/settings/presentation/.../components/WatermarkFormatSection.kt`, `feature/settings/presentation/.../components/ExtraFieldsSection.kt`, `feature/settings/presentation/.../components/FieldOrderSection.kt`, `feature/settings/presentation/.../components/FormatAndPositionSection.kt`, `feature/settings/presentation/.../telemetry/SettingsAnalytics.kt`, `feature/settings/presentation/src/main/res/values*/strings.xml`, `feature/settings/presentation/src/test/.../SettingsViewModelStyleTest.kt`
  - Hecho cuando: las pruebas del ViewModel (patrón no válido, mover campo, logo, plantillas remotas, analítica) pasan, el código Compose compila, la suite JVM y `ktlintCheck` están en verde.

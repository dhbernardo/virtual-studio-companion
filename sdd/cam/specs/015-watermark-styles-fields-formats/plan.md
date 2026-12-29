# Plan técnico 015: Estilos, campos y formatos de la marca de agua

> **Estado:** Aprobado
> **Especificación:** [spec.md](spec.md) · **Constitución:** `docs/constitution.md`

## 1. Resumen del enfoque

- **Todo lo visual y textual en Kotlin puro (`:core:model`)**: formateadores (coordenadas con UTM, fecha, unidades, dirección, rumbo), constructor de contenido (`WatermarkTextBuilder` → título + líneas por campo en el orden del usuario y con etiquetas inyectadas) y calculador de layout por plantilla (`WatermarkLayoutCalculator` → `WatermarkLayoutSpec` con fondo, barra de acento, marcadores, logo, colores y sombra). El motor (Canvas) y las vistas previas (Compose) solo pintan la spec.
- **Configuración** ampliada en `WatermarkConfig` (por perfil) con `WatermarkStyle`; persistida en `WatermarkConfigProto` campos 10–33 con presencia explícita (`optional`) donde el valor por defecto no es cero.
- **Rumbo**: `DeviceSensorPort.observeHeading()` (vector de rotación; respaldo acelerómetro + magnetómetro) y `declinationDegrees()` (`GeomagneticField`). La cámara lo escucha solo visible y con el campo activo; el caso de uso aplica la declinación con las coordenadas de la captura.
- **Logo**: puerto `LogoRepository`; adaptador en `:core:storage` que copia y reduce la imagen a `filesDir/watermark/logo.png`. El caso de uso pasa la ruta en `RenderOptions` y el motor la decodifica submuestreada.
- **Contador**: `SettingsRepository.getPhotoCounter()` / `commitPhotoCounter()` sobre `WatermarkProfileProto.photo_counter`; se confirma solo tras guardar (A-06).
- **Etiquetas**: `WatermarkLabels` (Kotlin puro) construida con `stringResource` en `:core:designsystem` (`rememberWatermarkLabels()`), entregada al `CameraViewModel` y al caso de uso, y usada por la vista previa de Ajustes.
- **EXIF**: `ExifMetadataWriter` escribe ImageDescription, UserComment, Artist, GPSImgDirection y un paquete XMP propio (`XmpPacket`, puro); `ExifMetadataReader` los lee para `PhotoDetailInfo`.
- **Ajustes**: secciones nuevas en la pantalla actual (vista previa, estilo, formatos, campos y logo, orden); la 016 las reubica en pestañas.

## 2. Componentes existentes a reutilizar

| Componente existente | Ubicación | Para qué se usa aquí |
|----------------------|-----------|----------------------|
| `WatermarkTextBuilder`, `WatermarkLayoutCalculator`, `TextMeasure` | spec 012 (`:core:model`) | Se amplían con plantillas, orden, etiquetas y logo |
| `CanvasWatermarkRenderer`, `DefaultWatermarkEngine`, `BitmapDecoder` | `:core:watermark` | Pintan la spec ampliada y el logo |
| `WatermarkSpecOverlay`, `WatermarkPreviewCard` | `:core:designsystem` | Vista previa del visor y de Ajustes |
| `DeviceSensorPort`, `DeviceSensorAdapter` | specs 011/014 | Se amplían con rumbo y declinación |
| `WatermarkProfileProto.photo_counter`, `WatermarkPreferencesMapper` | spec 011 | Contador por perfil y campos nuevos |
| `ExifMetadataWriter`/`Reader` | `:core:storage` | EXIF ampliado |
| `RemoteAppConfig.enabledTemplates`, `isLogoEnabled` | spec 011 | Plantillas y logo por configuración remota |
| `GeoNoteCamSegmented`, `GeoNoteCamSlider`, `GeoNoteCamSwitchRow`, `GeoNoteCamChip` | spec 010 | Controles de Ajustes |

## 3. Diseño

```text
core/model/src/main/kotlin/.../core/model/
  WatermarkStyle.kt          (nuevo) WatermarkStyle, WatermarkSize, WatermarkMargin, LogoSize, StylePalette
  WatermarkFormats.kt        (nuevo) CoordinateFormat, DateStyle, TimeZoneMode, UnitSystem, AddressFormat
  WatermarkField.kt          (nuevo) WatermarkField + normalizeOrder
  WatermarkLabels.kt         (nuevo) etiquetas inyectables (por defecto en inglés)
  Heading.kt                 (nuevo) HeadingReading, HeadingInfo, HeadingCalculator
  WatermarkConfig.kt         (modificado: plantilla, estilo, formatos, campos, logo, orden, effectiveFor)
  WatermarkPosition.kt       (modificado: TOP_CENTER, BOTTOM_CENTER)
  WatermarkMetadata.kt       (modificado: heading, sequence, projectName, authorName)
  RenderOptions.kt           (modificado: labels, logoPath)
  WatermarkedPhoto.kt        (modificado: isLogoOmitted)
  PhotoDetailInfo.kt         (modificado: project, author, heading)
  format/CoordinateFormatter.kt, format/Utm.kt, format/DateTimeTextFormatter.kt,
  format/UnitFormatter.kt, format/AddressFormatter.kt, format/HeadingFormatter.kt (nuevos, puros)
  watermark/WatermarkTextBuilder.kt (modificado: WatermarkContent, etiquetas, orden, título)
  watermark/WatermarkLayoutSpec.kt  (modificado: plantillas, posiciones, margen, logo, marcadores, elipsis)
  repository/DeviceSensorPort.kt    (modificado: observeHeading, declinationDegrees, isHeadingAvailable)
  repository/LogoRepository.kt      (nuevo)
  repository/SettingsRepository.kt  (modificado: getPhotoCounter, commitPhotoCounter)
core/testing/.../FakeDeviceSensorPort, FakeLogoRepository (nuevo), FakeSettingsRepository (modificados)
core/datastore/  watermark_preferences.proto (campos 10–33), WatermarkPreferencesMapper, SettingsRepositoryImpl
core/camera/     DeviceSensorAdapter (rumbo, declinación)
core/storage/    logo/LogoRepositoryImpl, exif/XmpPacket, ExifMetadataWriter, ExifMetadataReader, PhotoStorageRepositoryImpl, di
core/watermark/  CanvasWatermarkRenderer (plantillas, logo), DefaultWatermarkEngine (logo), BitmapDecoder (decodeLogo)
core/designsystem/ WatermarkSpecOverlay (plantillas, logo), watermark/WatermarkLabelsResources.kt, LogoBitmap.kt, strings
feature/camera/   CaptureAndSavePhotoUseCase, ObserveHeadingUseCase, CameraViewModel (etiquetas, rumbo, remoto, logo), LiveWatermarkOverlay, CameraScreen
feature/settings/ domain: ManageLogoUseCase, CheckHeadingAvailabilityUseCase; presentation: secciones nuevas, VM, analítica, strings
```

### 3.1 Formatos

- **DD**: `%.5f, %.5f` (Locale.US). **DMS**: `12°02'47.0"S 77°02'34.1"W` (segundos con 1 decimal; acarreo si redondea a 60). **DDM**: `12°02.784'S 77°02.568'W` (3 decimales).
- **UTM** (`Utm.fromLatLon`): proyección transversa de Mercator WGS84 (a = 6378137, f = 1/298.257223563, k0 = 0.9996, serie de Krüger/Snyder), zona `floor((lon+180)/6)+1` con excepciones 32V y 31X/33X/35X/37X, banda `CDEFGHJKLMNPQRSTUVWX` (X hasta 84°), falso norte 10 000 000 en el hemisferio sur. Texto `18L 277617 E 8667488 N` (redondeo al metro). Fuera de −80°..84° devuelve nulo → DD (RF-006).
- **Fecha** (`DateTimeTextFormatter`): `DateStyle` con 8 patrones + `CUSTOM`; 12 h convierte `H`→`h` y añade ` a` fuera de literales entrecomillados; zona `DEVICE` o `UTC`; con «mostrar zona» añade ` UTC` o ` UTC±hh:mm`. `DatePatternValidator.isValid` (patrón no vacío que formatea una fecha de prueba sin excepción).
- **Unidades**: altitud `154.0 m` / `505 ft`; precisión `±4 m` / `±14 ft` (1 m = 3.28084 ft).
- **Dirección**: Completa = `formattedAddress`; Corta = calle + localidad; Ciudad y país = localidad (o subregión/región) + país; Solo lugar = localidad (o subregión/región). Si el resultado queda vacío → completa.
- **Rumbo**: `HeadingCalculator.trueHeading(magnético, declinación)` normalizado a 0..359 redondeado; `cardinalIndex` de 8 puntos (sectores de 45° centrados); `cameraAzimuth(matrizRotación)` = `atan2(−R[2], −R[5])` (eje −Z de la cámara en el mundo) con respaldo al eje Y si la cámara mira al cenit o al nadir.

### 3.2 Contenido y layout

- `WatermarkTextBuilder.buildContent(metadata, config, labels, zoneId, locale)` → `WatermarkContent(title, lines: List<WatermarkLine(field, text)>)`. Recorre `config.fieldOrder` normalizado; con plantilla Etiqueta el proyecto sale de las líneas y pasa a `title`. Sin dirección pero con coordenadas, el campo dirección muestra las coordenadas en el formato elegido (comportamiento previo). La nota sigue limitada a 3 líneas. `buildLines()` se mantiene (textos de las líneas) para compatibilidad.
- `WatermarkLayoutCalculator.compute(content, canvasW, canvasH, config, measure, logoAspectRatio)`:
  - escala = lado menor / 1080; texto = 24 × escala × tamaño (0.8/1/1.25/1.5); márgenes 16/32/56 × escala.
  - **Clásica**: tarjeta con radio 16 × escala y fondo negro con la opacidad del estilo.
  - **Banda**: ancho completo, pegada arriba o abajo, fondo degradado (transparente → opacidad), máx. 4 líneas, bloque de texto alineado a izquierda, centro o derecha según la posición.
  - **Mínima**: sin fondo, sombra reforzada.
  - **Etiqueta**: radio 4 × escala, barra de acento de 6 × escala a la izquierda y título 1.2× en color de acento.
  - Iconos: círculo de acento de 0.45 × texto antes de cada línea. Logo: alto = líneas × alto de línea (2/3/4), ancho ≤ 40 % del lienzo, a la izquierda del texto y centrado verticalmente.
  - Toda línea más ancha que el espacio disponible se acorta con «…» (búsqueda binaria con el medidor).
  - Seis posiciones; `WatermarkPosition.isTop` y `horizontal` (START, CENTER, END).
- `CanvasWatermarkRenderer.render(canvas, spec, logo)` y `WatermarkSpecOverlay(content, config, rotationDegrees, logo)` pintan fondo (tarjeta o degradado), barra, marcadores, título, líneas y logo desde la spec.

### 3.3 Captura

`CaptureAndSavePhotoUseCase(…, deviceSensorPort, logoRepository, remoteConfigRepository)`, `invoke(cachedCoordinates, cachedAddress, cachedHeading, labels)`:
1. Config efectiva = `config.effectiveFor(remote)` (plantilla no habilitada → Clásica; logo desactivado si el remoto lo desactiva).
2. Rumbo: si el campo está activo y hay lectura → `HeadingInfo` (verdadero con `declinationDegrees` si hay coordenadas). Sin lectura → `CrashReporter.log`.
3. Contador: `getPhotoCounter() + 1` como `metadata.sequence`; `commitPhotoCounter` tras guardar con éxito.
4. `RenderOptions(jpegQuality, mirror, labels, logoPath)`; si el motor omite el logo → `CrashReporter.log`.
5. `metadata` con proyecto y autor (activos y no vacíos) para EXIF.

## 4. Trazabilidad

| Requisito | Componentes que lo implementan | Prueba que lo demuestra |
|-----------|--------------------------------|-------------------------|
| RF-001 | `WatermarkLayoutCalculator` por plantilla, renderers, `WatermarkStyleSection` | `WatermarkTemplatesLayoutTest` (una prueba por plantilla) |
| RF-002 | Calculador (Banda: 4 líneas, elipsis) | `WatermarkTemplatesLayoutTest.band_limitsToFourLinesAndEllipsizes` |
| RF-003 | `WatermarkStyle`, calculador | `WatermarkTemplatesLayoutTest.sizeAndOpacity_areApplied` |
| RF-004 | `WatermarkPosition`, `WatermarkMargin`, `cardBounds` | `WatermarkTemplatesLayoutTest.bottomCenter_withLargeMargin` |
| RF-005 | `CoordinateFormatter`, `Utm` | `CoordinateFormatterTest` (Lima, Nueva York, Londres, Sídney, 0/0, 32V, 33X contra PROJ) |
| RF-006 | `Utm.fromLatLon` nulo → DD | `CoordinateFormatterTest.utmOutsideRange_fallsBackToDd` |
| RF-007 | `DateTimeTextFormatter` | `DateTimeTextFormatterTest` |
| RF-008 | `DatePatternValidator`, `SettingsViewModel.onCustomDatePatternSubmit`, fallback del formateador | `DateTimeTextFormatterTest.invalidPattern_fallsBack`, `SettingsViewModelStyleTest.invalidPattern_isRejected` |
| RF-009 | `UnitFormatter` | `UnitFormatterTest` |
| RF-010 | `AddressFormatter` | `AddressFormatterTest` |
| RF-011 | `HeadingCalculator`, `HeadingFormatter`, `DeviceSensorAdapter.observeHeading`, caso de uso | `HeadingTest`, `CaptureAndSavePhotoUseCaseTest.heading_appliesDeclination` |
| RF-012 | Flujo vacío, `isHeadingAvailable`, `CameraViewModel`, Ajustes | `CaptureAndSavePhotoUseCaseTest.headingMissing_logsAndOmits`, `DeviceSensorAdapterTest.observeHeading_withoutSensor_completes` |
| RF-013 | `WatermarkTextBuilder` + `UnitFormatter.accuracy` | `WatermarkContentTest.accuracyLine` |
| RF-014 | `WatermarkTextBuilder` (título en Etiqueta) | `WatermarkContentTest.labelTemplate_usesProjectAsTitle` |
| RF-015 | `SettingsRepository` contador, caso de uso | `CaptureAndSavePhotoUseCaseTest.counter_incrementsOnlyOnSuccess`, `SettingsRepositoryCounterTest` |
| RF-016 | `LogoRepositoryImpl`, `ManageLogoUseCase`, calculador (logo), motor | `WatermarkTemplatesLayoutTest.logo_isPlacedLeftOfText`, `DefaultWatermarkEngineTest.logo_isDecodedAndDrawn`, `ManageLogoUseCaseTest` |
| RF-017 | Motor (`isLogoOmitted`), caso de uso, `SettingsViewModel` | `DefaultWatermarkEngineTest.brokenLogo_isOmitted`, `CaptureAndSavePhotoUseCaseTest.logoOmitted_isLogged` |
| RF-018 | `WatermarkConfig.effectiveFor`, Ajustes | `WatermarkStyleModelTest.effectiveFor_disabledTemplate_fallsBackToClassic` |
| RF-019 | `WatermarkLabels`, `rememberWatermarkLabels`, strings ES/EN | `WatermarkContentTest.labelsAreInjected` + paridad de strings |
| RF-020 | `fieldOrder`, `normalizeOrder`, `FieldOrderSection`, `SettingsViewModel.onMoveField` | `WatermarkContentTest.fieldOrder_isRespected`, `SettingsViewModelStyleTest.moveField_persistsOrder` |
| RF-021 | `ExifMetadataWriter`, `XmpPacket`, `ExifMetadataReader` | `ExifMetadataWriterTest.writesExtendedMetadata`, `XmpPacketTest` |
| RF-022 | `SettingsAnalytics` (claves nuevas) | `SettingsViewModelStyleTest.styleChanges_areTracked` |

## 5. Contratos

```kotlin
// :core:model
enum class WatermarkSize(val factor: Float) { SMALL(0.8f), MEDIUM(1f), LARGE(1.25f), EXTRA_LARGE(1.5f) }
enum class WatermarkMargin(val baseDp: Float) { SMALL(16f), MEDIUM(32f), LARGE(56f) }
enum class LogoSize(val lines: Int) { SMALL(2), MEDIUM(3), LARGE(4) }
data class WatermarkStyle(val size: WatermarkSize = MEDIUM, val backgroundOpacity: Int = 50,
    val textColor: Long = 0xFFFFFFFF, val accentColor: Long = 0xFFFF7A1A, val showIcons: Boolean = false,
    val margin: WatermarkMargin = MEDIUM)
enum class CoordinateFormat { DD, DMS, DDM, UTM }
enum class DateStyle(val pattern: String?) { ISO_SECONDS, ISO_MINUTES, DAY_MONTH_YEAR, DAY_MONTH_YEAR_SHORT,
    MONTH_DAY_YEAR, LONG, WEEKDAY_LONG, COMPACT, CUSTOM }
enum class TimeZoneMode { DEVICE, UTC }; enum class UnitSystem { METRIC, IMPERIAL }
enum class AddressFormat { FULL, SHORT, CITY_COUNTRY, PLACE }
enum class WatermarkField { DATE_TIME, ADDRESS, COORDINATES, ALTITUDE, HEADING, ACCURACY, PROJECT, AUTHOR, COUNTER, NOTE }
data class WatermarkLabels(val coordinates: String = "GPS", val altitude: String = "Alt", val heading: String = "Heading",
    val accuracy: String = "Accuracy", val project: String = "Project", val author: String = "Author",
    val cardinalPoints: List<String> = listOf("N","NE","E","SE","S","SW","W","NW"))
data class HeadingReading(val magneticDegrees: Float, val isLowAccuracy: Boolean)
data class HeadingInfo(val degrees: Int, val isTrueNorth: Boolean, val isApproximate: Boolean)
data class WatermarkConfig(…existentes…, val template: WatermarkTemplate = CLASSIC, val style: WatermarkStyle = WatermarkStyle(),
    val coordinateFormat: CoordinateFormat = DD, val dateStyle: DateStyle = ISO_SECONDS, val is24HourClock: Boolean = true,
    val timeZoneMode: TimeZoneMode = DEVICE, val isTimeZoneEnabled: Boolean = false, val unitSystem: UnitSystem = METRIC,
    val addressFormat: AddressFormat = FULL, val isHeadingEnabled: Boolean = false, val isAccuracyEnabled: Boolean = false,
    val isProjectEnabled: Boolean = false, val projectName: String = "", val isAuthorEnabled: Boolean = false,
    val authorName: String = "", val isCounterEnabled: Boolean = false, val isLogoEnabled: Boolean = false,
    val logoSize: LogoSize = MEDIUM, val fieldOrder: List<WatermarkField> = WatermarkField.DEFAULT_ORDER) {
    fun effectiveFor(remote: RemoteAppConfig): WatermarkConfig }
data class RenderOptions(val jpegQuality: Int = 92, val mirrorHorizontally: Boolean = false,
    val labels: WatermarkLabels = WatermarkLabels(), val logoPath: String? = null)
interface DeviceSensorPort { …; fun observeHeading(): Flow<HeadingReading>; fun isHeadingAvailable(): Boolean
    fun declinationDegrees(latitude: Double, longitude: Double, altitudeMeters: Double, epochMillis: Long): Float }
interface LogoRepository { fun observeLogoPath(): Flow<String?>; suspend fun getLogoPath(): String?
    suspend fun importLogo(sourceUri: String): AppResult<Unit>; suspend fun clearLogo(): AppResult<Unit> }
interface SettingsRepository { …; suspend fun getPhotoCounter(): AppResult<Int>; suspend fun commitPhotoCounter(value: Int): AppResult<Unit> }
object CoordinateFormatter { fun format(latitude: Double, longitude: Double, format: CoordinateFormat): String }
object Utm { fun fromLatLon(latitude: Double, longitude: Double): UtmCoordinate? }
object DateTimeTextFormatter { fun format(instant: Instant, config: WatermarkConfig, deviceZone: ZoneId, locale: Locale): String }
object DatePatternValidator { fun isValid(pattern: String): Boolean }
object UnitFormatter { fun altitude(meters: Double, unit: UnitSystem): String; fun accuracy(meters: Float, unit: UnitSystem): String }
object AddressFormatter { fun format(address: LocationAddress, format: AddressFormat): String }
object HeadingCalculator { fun trueHeading(magnetic: Float, declination: Float): Float; fun cameraAzimuth(rotationMatrix: FloatArray): Float }
object HeadingFormatter { fun format(heading: HeadingInfo, labels: WatermarkLabels): String }
```

## 6. Modelo de datos

`WatermarkConfigProto` (por perfil), campos nuevos; los numéricos y booleanos cuyo valor por defecto no es cero usan `optional` para distinguir «ausente»:

| Campo | N.º | Tipo | Ausente → |
|-------|-----|------|-----------|
| template | 10 | string | CLASSIC |
| style_size | 11 | string | MEDIUM |
| background_opacity | 12 | optional int32 | 50 |
| text_color | 13 | optional int64 | 0xFFFFFFFF |
| accent_color | 14 | optional int64 | 0xFFFF7A1A |
| show_icons | 15 | bool | false |
| style_margin | 16 | string | MEDIUM |
| coordinate_format | 17 | string | DD |
| date_style | 18 | string | derivado de `date_format_pattern` (preset igual o CUSTOM) |
| use_24_hour_clock | 19 | optional bool | true |
| time_zone_mode | 20 | string | DEVICE |
| is_time_zone_enabled | 21 | bool | false |
| unit_system | 22 | string | METRIC |
| address_format | 23 | string | FULL |
| is_heading_enabled … is_logo_enabled | 24–31 | bool / string | false / "" |
| logo_size | 32 | string | MEDIUM |
| field_order | 33 | repeated string | orden por defecto (normalizado) |

Rango 34–49 reservado. El logo vive en `filesDir/watermark/logo.png` (sin campo en el proto).

## 7. Decisiones

### D-01: Spec de layout como única fuente para las cuatro plantillas
- **Elegido:** el calculador puro devuelve todas las primitivas (fondo, degradado, barra, marcadores, logo, colores); los renderers no deciden geometría.
- **Descartado:** un renderer por plantilla con su propia geometría (duplicaría la lógica en Canvas y en Compose).
- **Motivo:** fidelidad visor ↔ foto (RNF-001) y pruebas JVM por plantilla.

### D-02: UTM propio en lugar de una biblioteca
- **Elegido:** serie de Krüger de 6.º orden en Kotlin puro, validada contra PROJ (pyproj) con error < 1 m.
- **Descartado:** dependencias de proyección (tamaño y licencias, P8).
- **Motivo:** cero dependencias y control de excepciones de zona.

### D-03: Proyecto y nota en XMP
- **Elegido:** XMP mínimo con espacio de nombres propio, además de las etiquetas EXIF estándar.
- **Descartado:** codificar varios valores en UserComment (otras apps mostrarían texto ilegible).
- **Motivo:** cada dato queda legible en su etiqueta estándar y recuperable sin ambigüedad.

### D-04: Iconos geométricos
- **Elegido:** marcador circular de acento por línea (A-03).
- **Descartado:** iconos vectoriales por campo (requieren rasterizar vectores en el motor y en Compose de forma idéntica).
- **Motivo:** idéntico en ambos mundos con coste mínimo; iconos por campo se evaluarán después de 2.0.

### D-05: Etiquetas inyectadas
- **Elegido:** `WatermarkLabels` pura, construida con recursos en la UI y pasada por `RenderOptions`.
- **Descartado:** que el motor lea recursos de Android.
- **Motivo:** dominio sin Android (P1) y textos traducibles (P5).

### D-06: Contador confirmado tras guardar
- **Elegido:** leer + 1 antes de estampar y confirmar al guardar con éxito.
- **Descartado:** incrementar al inicio (huecos en la numeración ante fallos).
- **Motivo:** numeración continua de la evidencia (A-06).

## 8. Riesgos

| Riesgo | Impacto | Mitigación |
|--------|---------|------------|
| Brújula descalibrada | Medio | «~» con precisión baja; nota en la validación local |
| Diferencias de medición Paint/TextMeasurer en la elipsis | Bajo | Tolerancia del 2 % y misma fuente |
| Logos enormes | Medio | Reducción a 1024 px al importar y submuestreo al estampar |
| Pantalla de Ajustes larga hasta la 016 | Bajo | Secciones con cabecera; la 016 introduce pestañas |

## 9. Estrategia de pruebas

- **Unitarias (JVM):** `WatermarkStyleModelTest`, `CoordinateFormatterTest` (contra PROJ), `DateTimeTextFormatterTest`, `UnitFormatterTest`, `AddressFormatterTest`, `HeadingTest`, `WatermarkContentTest`, `WatermarkTemplatesLayoutTest`, `WatermarkPreferencesStyleMapperTest`, `SettingsRepositoryCounterTest`, `XmpPacketTest`, `ExifMetadataWriterTest`, `DefaultWatermarkEngineTest`, `CaptureAndSavePhotoUseCaseTest`, `ManageLogoUseCaseTest`, `CameraViewModelTest`, `SettingsViewModelStyleTest`, `DeviceSensorAdapterTest`.
- **Integración:** en dispositivo (rumbo real con brújula calibrada, logo PNG/JPG, EXIF leído con otra app).
- **De extremo a extremo:** no aplica (F-43).

## 10. Cumplimiento de la constitución

| Principio | Cómo lo cumple este plan |
|-----------|--------------------------|
| P1 | Formateadores, contenido y layout en `:core:model` sin Android; sensores, logo y EXIF en adaptadores |
| P2 | Spec, plan y tareas aprobados antes del código |
| P3 | Pruebas primero en formateadores, layout, mapper, caso de uso y ViewModels |
| P4 | Sin sensor de rumbo o con logo ilegible: degradación sin error y `CrashReporter.log` |
| P5 | Etiquetas de la marca y textos de Ajustes en strings ES/EN |
| P6 | `LogoRepositoryImpl`, casos de uso nuevos con Koin DSL |
| P7 | Decodificación del logo y estampado en `Dispatchers.Default`/`IO`; logo submuestreado |
| P8 | Sin dependencias nuevas |
| P9 | Commit `feat(watermark)` |
| P10 | Claves `template`, `coordinate_format`, `logo` en `SettingsAnalytics` |

## 11. Auditoría de consistencia

**Resultado:** APROBADA
**Fecha:** 2026-10-25

| Comprobación | Resultado | Observaciones |
|--------------|-----------|---------------|
| Cada requisito de spec.md tiene diseño y prueba | Sí | RF-011 y RF-016 se completan en dispositivo |
| Nada del plan excede el alcance de spec.md | Sí | Pestañas y perfiles en 016; ficha en 017 |
| Ningún principio de la constitución se incumple | Sí | |
| El stack usado está autorizado | Sí | APIs de plataforma |
| Se reutiliza lo existente; no hay abstracciones duplicadas | Sí | Calculador y renderers ampliados |
| Cada caso límite y cada RNF tiene respuesta | Sí | |

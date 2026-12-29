# Plan técnico 012: Relación de aspecto fiel (WYSIWYG), resolución real y vista previa de marca fiel

> **Estado:** Aprobado
> **Especificación:** [spec.md](spec.md) · **Constitución:** `docs/constitution.md`

## 1. Resumen del enfoque

1. **ViewPort compartido:** `CameraXManager` vincula `Preview` e `ImageCapture` en un `UseCaseGroup` con un `ViewPort` de la proporción elegida (en orientación de pantalla) y un `ResolutionSelector` por caso de uso (estrategia de aspecto 4:3 o 16:9; resolución según `CaptureQuality`). La matemática (proporción del ViewPort, estrategia, tamaño límite) es Kotlin puro en `ViewPortCalculator`.
2. **Visor letterbox:** el `PreviewView` (`FIT_CENTER`) vive dentro de un contenedor Compose con la proporción del modo; en Full el contenedor ocupa todo el área y su medida define la proporción.
3. **Recorte en el motor:** `ImageCapture` en memoria entrega el JPEG completo y el `cropRect` del ViewPort; el adaptador lo pasa en `CapturedPhoto.cropRect` (dato puro `PixelRect`). `DefaultWatermarkEngine` decodifica solo esa región (`BitmapRegionDecoder`) con un `inSampleSize` calculado por memoria disponible (sin tope de 4096), rota, estampa y comprime con la calidad de `RenderOptions`.
4. **Spec de layout compartida:** `WatermarkTextBuilder` (líneas) y `WatermarkLayoutCalculator` (geometría relativa al lado menor) en `:core:model`. `CanvasWatermarkRenderer` y el nuevo `WatermarkSpecOverlay` de Compose consumen la misma spec con su propio medidor de texto.
5. **Orquestación:** `CaptureAndSavePhotoUseCase` lee la calidad JPEG de las preferencias, informa de la reducción por memoria (`SavedPhoto.wasDownscaled`) y el `CameraViewModel` muestra el aviso una sola vez.

## 2. Componentes existentes a reutilizar

| Componente existente | Ubicación | Para qué se usa aquí |
|----------------------|-----------|----------------------|
| `CameraXManager`, `CameraRepositoryImpl` | `core/camera` | Se reestructuran con un único `rebind()` |
| `DefaultWatermarkEngine`, `BitmapDecoder` | `core/watermark` | Recorte por región, presupuesto de memoria, calidad |
| `TextLayoutHelper`, `WatermarkScaleCalculator`, `CanvasWatermarkRenderer` | `core/watermark` | Delegan en el builder y el calculador puros |
| `CaptureAndSavePhotoUseCase` | `feature/camera/domain` | Calidad JPEG y aviso de reducción |
| `CameraPreferencesRepository`, casos de uso de preferencias | spec 011 | Relación, resolución, calidad y bandera de aviso |
| `GeoNoteCamChip`, `WatermarkPreviewCard` | spec 010 | Selector de relación y vista previa |
| `CameraViewfinder`, `WatermarkOverlayPreview` | `feature/camera/presentation` | Se sustituyen por el visor letterbox y `WatermarkSpecOverlay` |

## 3. Diseño

```text
core/model/src/main/kotlin/.../core/model/
  PixelRect.kt                         (nuevo)
  RenderOptions.kt                     (nuevo)
  CapturedPhoto.kt                     (modificado: cropRect)
  WatermarkedPhoto.kt                  (modificado: wasDownscaled)
  SavedPhoto.kt                        (modificado: wasDownscaled)
  repository/CameraRepository.kt       (modificado: setAspectRatio, setCaptureQuality)
  repository/WatermarkEngine.kt        (modificado: options = RenderOptions())
  watermark/WatermarkTextBuilder.kt    (nuevo, puro)
  watermark/WatermarkLayoutSpec.kt     (nuevo, puro: spec + calculador + medidor)
core/testing/.../FakeCameraRepository.kt, FakeWatermarkEngine.kt   (modificados)
core/camera/src/main/kotlin/.../core/camera/
  ViewPortCalculator.kt                (nuevo, puro)
  CameraXManager.kt                    (modificado: UseCaseGroup + ViewPort + ResolutionSelector, cropRect)
  CameraRepositoryImpl.kt              (modificado)
core/watermark/src/main/kotlin/.../core/watermark/
  engine/MemoryBudget.kt               (nuevo: proveedor de memoria + cálculo puro de inSampleSize)
  engine/BitmapDecoder.kt              (modificado: decodeRegion)
  engine/DefaultWatermarkEngine.kt     (modificado)
  renderer/TextLayoutHelper.kt         (modificado: delega en WatermarkTextBuilder)
  renderer/CanvasWatermarkRenderer.kt  (modificado: usa WatermarkLayoutCalculator)
core/designsystem/.../component/watermark/WatermarkSpecOverlay.kt   (nuevo, Compose)
feature/camera/domain/.../CaptureAndSavePhotoUseCase.kt, di            (modificados)
feature/camera/presentation/.../
  CameraUiState.kt, CameraViewModel.kt (modificados)
  components/CameraViewfinder.kt       (modificado: contenedor con proporción, FIT_CENTER, medida para Full)
  components/AspectRatioSelector.kt    (nuevo)
  components/WatermarkOverlayPreview.kt (eliminado: sustituido por WatermarkSpecOverlay)
  util/WatermarkLayoutMath.kt          (modificado: se elimina la alineación manual)
  CameraScreen.kt                      (modificado)
  telemetry/CameraAnalytics.kt         (modificado: aspect_ratio_changed)
  res/values*/strings.xml              (modificados)
app/src/main/AndroidManifest.xml       (modificado: largeHeap)
```

- **ViewPortCalculator** (puro): `viewPortRatio(mode, fullWidth, fullHeight)` devuelve numerador/denominador en vertical (3:4, 9:16, 1:1 o la medida; 9:16 si la medida es 0); `aspectFamily(mode)` (4:3 para 4:3 y 1:1; 16:9 para 16:9 y Full); `captureBoundSize(quality, family)` (nulo para la máxima).
- **CameraXManager.rebind()**: `unbindAll` → `Preview` y `ImageCapture` con `ResolutionSelector` → `ViewPort.Builder(Rational, displayRotation).setScaleType(FILL_CENTER)` → `UseCaseGroup` → `bindToLifecycle`. Lo usan `bindToLifecycle`, `switchLens`, `setAspectRatio`, `setCaptureQuality` y `setFullFrameSize`. Si falla al cambiar de relación, restaura la anterior y re-vincula (RF-006).
- **takePicture**: lee `image.cropRect` (coordenadas del búfer sin rotar) → `PixelRect`.
- **MemoryBudget**: `sampleSizeFor(width, height, availableBytes)` = menor potencia de 2 tal que `(w/s)·(h/s)·4 B · 2.5 copias ≤ 0.8 · disponible` (RNF-002). `RuntimeMemoryProvider` = `maxMemory − (total − free)`.
- **Engine**: `decodeBounds` → región = `cropRect` acotado (o la imagen completa) → `sampleSize` por memoria → `decodeRegion` → `rotate` → spec + render → `compress(options.jpegQuality)` → `WatermarkedPhoto(wasDownscaled = sampleSize > 1)`.
- **WatermarkLayoutCalculator**: con las constantes base actuales (texto 24, padding 24/18, interlínea 8, margen 32, radio 16 sobre referencia 1080 en el lado menor, escala mínima 0.2) calcula tamaño de texto, interlineado, tarjeta (rectángulo) y líneas base de cada línea, a partir de un `TextMeasure` inyectado.
- **WatermarkSpecOverlay** (Compose): `Canvas` del tamaño del contenedor; dimensiones de foto intercambiadas a 90/270°; `withTransform { rotate(grados, centro); translate(...) }` y dibujo de tarjeta y texto (`TextMeasurer`, `FontFamily.Default` negrita, sombra) usando la misma spec (RF-011, RF-012).
- **CaptureAndSavePhotoUseCase**: `RenderOptions(jpegQuality = prefs.jpegQuality.value)`; si `wasDownscaled`, `crashReporter.log` y `SavedPhoto.copy(wasDownscaled = true)`.
- **Orientación:** `CameraScreen` bloquea la Activity en vertical mientras está visible (D-05) y `CameraViewfinder` pasa la rotación real de la pantalla al vincular.
- **CameraViewModel**: observa preferencias de cámara → `cameraRepository.setAspectRatio/setCaptureQuality` cuando cambian; `onAspectRatioSelected` guarda la preferencia y registra la analítica; tras captura reducida con la bandera sin mostrar, publica el aviso y marca la bandera.

## 4. Trazabilidad

| Requisito | Componentes que lo implementan | Prueba que lo demuestra |
|-----------|--------------------------------|-------------------------|
| RF-001 | `AspectRatioSelector`, `CameraViewfinder`, `CameraViewModel.onAspectRatioSelected` | `CameraViewModelTest.onAspectRatioSelected_updatesPreferenceAndCamera` |
| RF-002 | `ViewPortCalculator`, `CameraXManager.rebind`, `DefaultWatermarkEngine` (recorte) | `ViewPortCalculatorTest`, `DefaultWatermarkEngineTest.applyWatermark_withCropRect_decodesOnlyRegion` |
| RF-003 | `ViewPortCalculator.viewPortRatio(FULL, w, h)`, `CameraXManager.setFullFrameSize` | `ViewPortCalculatorTest.full_usesMeasuredViewfinder` |
| RF-004 | `CameraViewModel` (observa preferencias) | `CameraViewModelTest.storedAspectRatio_isAppliedOnStart` |
| RF-005 | `AspectRatioSelector` + `CameraUiState.isCropAspectRatio` | `CameraViewModelTest.nonFourThree_flagsCropNotice` |
| RF-006 | `CameraViewModel` + `CameraXManager` (restauración) | `CameraViewModelTest.setAspectRatioFailure_keepsPreviousAndShowsError` |
| RF-007 | `ViewPortCalculator.captureBoundSize`, `CameraXManager`, `MemoryBudget` (sin tope) | `ViewPortCalculatorTest.captureBoundSize`, `DefaultWatermarkEngineTest.applyWatermark_largePhotoWithEnoughMemory_keepsFullResolution` |
| RF-008 | `RenderOptions`, `CaptureAndSavePhotoUseCase`, `DefaultWatermarkEngine` | `CaptureAndSavePhotoUseCaseTest.usesJpegQualityFromPreferences`, `DefaultWatermarkEngineTest.applyWatermark_usesJpegQualityFromOptions` |
| RF-009 | `MemoryBudget`, `WatermarkedPhoto.wasDownscaled`, `CameraViewModel` | `MemoryBudgetTest`, `DefaultWatermarkEngineTest.applyWatermark_lowMemory_downscalesAndFlags`, `CameraViewModelTest.downscaledCapture_showsNoticeOnce` |
| RF-010 | `DefaultWatermarkEngine` (OOM) | `DefaultWatermarkEngineTest.applyWatermark_whenOom_returnsOutOfMemoryError` |
| RF-011 | `WatermarkTextBuilder`, `WatermarkLayoutCalculator`, `CanvasWatermarkRenderer`, `WatermarkSpecOverlay` | `WatermarkLayoutCalculatorTest.sameProportions_onScreenAndPhoto` |
| RF-012 | `WatermarkSpecOverlay` (rotación), `WatermarkLayoutCalculator.photoSize` | `WatermarkLayoutCalculatorTest.photoSizeForRotation_swapsAt90` |
| RF-013 | `CameraAnalytics.trackAspectRatioChanged` | `CameraViewModelTest.onAspectRatioSelected_tracksEvent` |

## 5. Contratos

```kotlin
// :core:model
data class PixelRect(val left: Int, val top: Int, val right: Int, val bottom: Int) { val width: Int; val height: Int; fun coerceIn(w: Int, h: Int): PixelRect }
data class RenderOptions(val jpegQuality: Int = 92)
class CapturedPhoto(rawBytes, width, height, orientationDegrees, timestamp, val cropRect: PixelRect? = null)
class WatermarkedPhoto(rawBytes, width, height, timestamp, val wasDownscaled: Boolean = false)
data class SavedPhoto(..., val wasDownscaled: Boolean = false)
interface CameraRepository { …; suspend fun setAspectRatio(mode: AspectRatioMode): AppResult<Unit>; suspend fun setCaptureQuality(quality: CaptureQuality): AppResult<Unit> }
interface WatermarkEngine { suspend fun applyWatermark(photo, metadata, config, options: RenderOptions = RenderOptions()): AppResult<WatermarkedPhoto> }

object WatermarkTextBuilder { fun buildLines(metadata: WatermarkMetadata, config: WatermarkConfig): List<String> }
fun interface TextMeasure { fun widthOf(text: String, textSizePx: Float): Float }
data class LayoutRect(val left: Float, val top: Float, val width: Float, val height: Float)
data class WatermarkLayoutSpec(val canvasWidth: Int, val canvasHeight: Int, val scale: Float, val textSizePx: Float,
    val lineHeightPx: Float, val paddingXPx: Float, val paddingYPx: Float, val cornerRadiusPx: Float, val marginPx: Float,
    val card: LayoutRect, val lines: List<String>, val baselines: List<Float>, val textLeftPx: Float)
object WatermarkLayoutCalculator {
    fun compute(lines: List<String>, canvasWidth: Int, canvasHeight: Int, position: WatermarkPosition, measure: TextMeasure): WatermarkLayoutSpec?
    fun photoSize(containerWidth: Int, containerHeight: Int, rotationDegrees: Int): Pair<Int, Int>
}

// :core:camera (puro)
object ViewPortCalculator { fun viewPortRatio(mode, fullWidth: Int, fullHeight: Int): Pair<Int, Int>; fun aspectFamily(mode): AspectFamily; fun captureBoundSize(q: CaptureQuality, f: AspectFamily): Pair<Int, Int>? }

// :core:watermark
fun interface AvailableMemoryProvider { fun availableBytes(): Long }
object MemoryBudget { fun sampleSizeFor(width: Int, height: Int, availableBytes: Long): Int }
interface BitmapDecoder { …; fun decodeRegion(bytes: ByteArray, region: PixelRect, sampleSize: Int): Bitmap? }

// :core:designsystem
@Composable fun WatermarkSpecOverlay(lines: List<String>, position: WatermarkPosition, rotationDegrees: Int, modifier: Modifier = Modifier)
```

## 6. Modelo de datos

Sin cambios de esquema: la relación, la resolución, la calidad y la bandera del aviso ya existen en `camera_preferences.pb` (spec 011). Los campos nuevos de `CapturedPhoto`, `WatermarkedPhoto` y `SavedPhoto` son modelos en memoria con valor por defecto.

## 7. Decisiones

### D-01: Recorte en el motor con el `cropRect` del ViewPort
- **Elegido:** captura en memoria del JPEG completo + `cropRect` del `ImageProxy`, decodificando solo la región con `BitmapRegionDecoder`.
- **Descartado:** `ImageCapture.setCropAspectRatio` sin ViewPort (no garantiza el mismo campo visual que el visor) y guardar a archivo con recorte de CameraX (perdería el estampado en memoria).
- **Motivo:** mismo campo visual exacto que el visor y menos memoria al decodificar solo lo guardado.

### D-02: Presupuesto de memoria en lugar de tope fijo (Q-06)
- **Elegido:** `inSampleSize` calculado con la memoria disponible (2.5 copias, 80 % máximo) y `android:largeHeap="true"`.
- **Descartado:** subir el tope a 8192 px (seguiría siendo arbitrario y fallaría en gama baja).
- **Motivo:** resolución completa cuando cabe y degradación mínima cuando no.

### D-03: Layout puro compartido con medidor inyectado
- **Elegido:** `WatermarkLayoutCalculator` en `:core:model`; Canvas mide con `Paint`, Compose con `TextMeasurer`.
- **Descartado:** reproducir a mano en Compose los valores del motor (situación actual, que diverge).
- **Motivo:** una sola fuente de verdad para líneas, márgenes y escala (tolerancia 2 % por diferencias de medición).

### D-04: `RenderOptions` como parámetro opcional del puerto
- **Elegido:** `applyWatermark(..., options = RenderOptions())`.
- **Descartado:** meter la calidad JPEG en `WatermarkConfig` (es una preferencia de cámara, no de la marca).
- **Motivo:** mantiene la firma compatible y separa conceptos; 014 y 015 añaden espejo, etiquetas y logo.

### D-05: Cámara bloqueada en vertical mientras está visible
- **Elegido:** `CameraScreen` fija `requestedOrientation = PORTRAIT` mientras está en pantalla y la restaura al salir; los controles y la marca giran con el sensor (P7).
- **Descartado:** dejar que la Activity rote (hoy no hay bloqueo): recrea la pantalla, duplica el giro de los controles y cambia la rotación del ViewPort.
- **Motivo:** el encuadre WYSIWYG asume la rotación de pantalla 0; Ajustes y Galería siguen pudiendo rotar.

## 8. Riesgos

| Riesgo | Impacto | Mitigación |
|--------|---------|------------|
| Algunos dispositivos devuelven `cropRect` incoherente | Medio | Se acota a la imagen; si está vacío se usa la imagen completa |
| `BitmapRegionDecoder` no disponible para un formato | Bajo | Si devuelve nulo, se decodifica completo y se recorta con `Bitmap.createBitmap` |
| Rebind de CameraX lento en gama baja | Medio | Una sola reconfiguración por cambio; la UI no se bloquea |
| Diferencias de medición Paint vs Compose | Bajo | Misma fuente del sistema; tolerancia 2 % (RF-011) |
| Sin dispositivo en remoto | Alto | Validación local con 4:3/16:9/1:1/Full en vertical y horizontal (`implementation-notes.md`) |

## 9. Estrategia de pruebas

- **Unitarias:** `ViewPortCalculatorTest`, `MemoryBudgetTest`, `WatermarkTextBuilderTest`, `WatermarkLayoutCalculatorTest`, `DefaultWatermarkEngineTest` (región, calidad, memoria), `CaptureAndSavePhotoUseCaseTest`, `CameraViewModelTest`, pruebas existentes de `TextLayoutHelper` y `CanvasWatermarkRenderer`. Comando: `./gradlew testDebugUnitTest`.
- **Integración:** validación en dispositivo: comparar visor y foto en las cuatro relaciones y en horizontal.
- **De extremo a extremo:** no aplica (F-43).

## 10. Cumplimiento de la constitución

| Principio | Cómo lo cumple este plan |
|-----------|--------------------------|
| P1 | `PixelRect`, `RenderOptions` y el layout son Kotlin puro en `:core:model`; CameraX y Bitmap solo en adaptadores |
| P2 | Spec, plan y tareas aprobados antes del código |
| P3 | Pruebas primero en calculadores puros, motor y caso de uso |
| P4 | Estampado en `Dispatchers.Default`; presupuesto de memoria y manejo de `OutOfMemoryError`; reducción reportada con `CrashReporter.log` |
| P5 | Selector, aviso de recorte y aviso de memoria con strings ES/EN |
| P6 | Sin DI nueva salvo el parámetro de preferencias en el caso de uso |
| P7 | El cambio de relación re-vincula CameraX sin recrear la Activity; overlay sin análisis de frames |
| P8 | Sin dependencias nuevas |
| P9 | Commits `feat(camera)`, `feat(watermark)` |
| P10 | Evento `aspect_ratio_changed` en `telemetry/CameraAnalytics.kt` con constantes privadas |

## 11. Auditoría de consistencia

**Resultado:** APROBADA
**Fecha:** 2026-10-25

| Comprobación | Resultado | Observaciones |
|--------------|-----------|---------------|
| Cada requisito de spec.md tiene diseño y prueba | Sí | RF-002 y RF-012 se completan con validación en dispositivo |
| Nada del plan excede el alcance de spec.md | Sí | La UI de resolución/calidad queda en 016 |
| Ningún principio de la constitución se incumple | Sí | `largeHeap` es configuración de manifiesto, no viola principios |
| El stack usado está autorizado | Sí | CameraX existente |
| Se reutiliza lo existente; no hay abstracciones duplicadas | Sí | El overlay duplicado se elimina |
| Cada caso límite y cada RNF tiene respuesta | Sí | |

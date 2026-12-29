# Plan técnico 014: Ayudas de composición y disparo

> **Estado:** Aprobado
> **Especificación:** [spec.md](spec.md) · **Constitución:** `docs/constitution.md`

## 1. Resumen del enfoque

- **Guías:** `CompositionGuides.linesFor(mode)` (Kotlin puro, coordenadas normalizadas) dibujadas con un `Canvas` dentro del contenedor del encuadre (spec 012).
- **Nivel:** `DeviceSensorPort.observeTilt()` (nuevo) con `TiltReading`; el adaptador usa el sensor de gravedad (o acelerómetro) y la matemática pura `TiltCalculator`; `LevelIndicator` decide desviación y «nivelado». El flujo se recoge en la UI con `collectAsStateWithLifecycle` solo con el nivel activo (RF-005).
- **Temporizador:** cuenta regresiva en el `CameraViewModel` con un `Job` cancelable.
- **Volumen:** `VolumeShutterDispatcher` (Kotlin puro, Koin `single`) que la cámara activa mientras está visible y con la opción encendida; `MainActivity` le reenvía las teclas de volumen.
- **Háptica y sonido:** la UI vibra con `LocalHapticFeedback` ante un contador de disparos del estado; el adaptador de cámara reproduce `MediaActionSound` si está activado o si el sistema lo exige.
- **Espejo:** `CapturedPhoto.lensFacing` + `RenderOptions.mirrorHorizontally`; el motor espeja tras rotar y antes de estampar.

## 2. Componentes existentes a reutilizar

| Componente existente | Ubicación | Para qué se usa aquí |
|----------------------|-----------|----------------------|
| `DeviceSensorPort`, `DeviceSensorAdapter`, `FakeDeviceSensorPort` | spec 011 | Se amplían con la inclinación |
| `CameraPreferences` (cuadrícula, nivel, temporizador, volumen, sonido, háptica, espejo) | spec 011 | Fuente de verdad de las opciones |
| `CameraViewfinder` (contenedor del encuadre) | spec 012 | Guías y nivel dentro del encuadre |
| `RenderOptions`, `DefaultWatermarkEngine`, `BitmapDecoder` | spec 012 | Espejo en el motor |
| `GeoNoteCamCircleIconButton`, `GeoNoteCamTextStyles.dataDisplay` | spec 010 | Botones y cuenta regresiva |

## 3. Diseño

```text
core/model/src/main/kotlin/.../core/model/
  Tilt.kt                         (nuevo) TiltReading, TiltCalculator, LevelIndicator/LevelState
  CapturedPhoto.kt                (modificado: lensFacing)
  RenderOptions.kt                (modificado: mirrorHorizontally)
  repository/DeviceSensorPort.kt  (modificado: observeTilt)
  repository/CameraRepository.kt  (modificado: setShutterSoundEnabled)
core/testing/.../FakeDeviceSensorPort.kt, FakeCameraRepository.kt (modificados)
core/camera/src/main/kotlin/.../core/camera/
  DeviceSensorAdapter.kt          (modificado: gravedad/acelerómetro)
  ShutterSoundPlayer.kt           (nuevo: MediaActionSound)
  CameraXManager.kt, CameraRepositoryImpl.kt, di/CameraModule.kt (modificados)
core/watermark/.../engine/BitmapDecoder.kt, DefaultWatermarkEngine.kt (modificados: espejo)
feature/camera/domain/.../
  model/CompositionGuides.kt      (nuevo, puro)
  usecase/ObserveTiltUseCase.kt   (nuevo)
  usecase/CaptureAndSavePhotoUseCase.kt (modificado: espejo)
  di/CameraDomainModule.kt        (modificado)
feature/camera/presentation/.../
  input/VolumeShutterDispatcher.kt       (nuevo)
  CameraUiState.kt, CameraViewModel.kt   (modificados)
  components/CompositionGridOverlay.kt   (nuevo)
  components/LevelOverlay.kt             (nuevo)
  components/CountdownOverlay.kt         (nuevo)
  components/CameraControls.kt           (modificado: botones de cuadrícula, nivel y temporizador)
  CameraScreen.kt                        (modificado: overlays, háptica, despachador)
  di/CameraPresentationModule.kt         (modificado)
  telemetry/CameraAnalytics.kt           (modificado)
  res/values*/strings.xml                (modificados)
app/src/main/kotlin/.../app/MainActivity.kt (modificado: onKeyDown/onKeyUp)
```

- **TiltCalculator.fromGravity(x, y, z)**: `roll = atan2(x, y)` en grados (0 en vertical, +90 con el lado derecho arriba, −90 girado en sentido horario), `pitch = atan2(z, √(x²+y²))`.
- **LevelIndicator.evaluate(reading)**: desviación = roll − múltiplo de 90 más cercano; `isLevel = |desviación| ≤ 1°` y `|pitch| < 70°`; `isFlat` si `|pitch| ≥ 70°`. La línea de horizonte se dibuja girada `roll` en pantalla (en Compose, positivo = horario), calculado como la rotación de los controles más la desviación.
- **DeviceSensorAdapter.observeTilt()**: `callbackFlow` con `SensorManager.registerListener(TYPE_GRAVITY o TYPE_ACCELEROMETER, SENSOR_DELAY_UI)`, `awaitClose { unregister }`; sin sensor, el flujo termina vacío y la UI informa (RF-004).
- **Cuenta regresiva**: `onCaptureClicked()` con temporizador > 0 inicia `countdownJob` que publica `countdownSeconds` y captura al llegar a 0; otra pulsación lo cancela. Cambio de lente o `onScreenHidden()` lo cancelan.
- **VolumeShutterDispatcher**: `isActive` (volátil) + `SharedFlow<Unit>`; `onVolumeKey(repeatCount)` devuelve si consumió la tecla y emite solo con `repeatCount == 0`.
- **Sonido**: `ShutterSoundPlayer.play(enabled)` reproduce si `enabled || MediaActionSound.mustPlayShutterSound()` (API 33+; en anteriores solo si está activado).
- **Espejo**: el caso de uso pone `mirrorHorizontally = prefs.isMirrorFrontCamera && photo.lensFacing == FRONT`; el motor llama a `bitmapDecoder.mirror()` tras `rotate()`.

## 4. Trazabilidad

| Requisito | Componentes que lo implementan | Prueba que lo demuestra |
|-----------|--------------------------------|-------------------------|
| RF-001 | `CameraViewModel.onCycleGridMode`, preferencias | `CameraViewModelTest.cycleGrid_persistsNextMode` |
| RF-002 | `CompositionGuides`, `CompositionGridOverlay` en el contenedor | `CompositionGuidesTest` |
| RF-003 | `TiltCalculator`, `LevelIndicator`, `LevelOverlay` | `TiltTest.levelWithinOneDegree_isGreen`, `TiltTest.rollFromGravity` |
| RF-004 | `DeviceSensorAdapter` (flujo vacío), `CameraViewModel.onTiltUnavailable` | `CameraViewModelTest.tiltUnavailable_showsMessageOnce` |
| RF-005 | `collectAsStateWithLifecycle` + `callbackFlow`/`awaitClose` | `DeviceSensorAdapterTest.observeTilt_withoutSensor_completes` + validación local |
| RF-006 | `CameraViewModel` (cuenta regresiva), `CountdownOverlay` | `CameraViewModelTest.timer_countsDownAndCaptures` |
| RF-007 | `CameraViewModel.onCaptureClicked` durante la cuenta | `CameraViewModelTest.pressDuringCountdown_cancels` |
| RF-008 | `VolumeShutterDispatcher`, `MainActivity.onKeyDown`, `CameraViewModel` | `VolumeShutterDispatcherTest`, `CameraViewModelTest.volumeKey_triggersCapture` |
| RF-009 | `VolumeShutterDispatcher.isActive` | `VolumeShutterDispatcherTest.inactive_doesNotConsume` |
| RF-010 | `CameraUiState.captureFeedbackTick` + háptica en `CameraScreen` | `CameraViewModelTest.capture_incrementsFeedbackTick` |
| RF-011 | `ShutterSoundPlayer`, `CameraXManager`, `setShutterSoundEnabled` | `CameraViewModelTest.shutterSoundPreference_isAppliedToCamera` |
| RF-012 | `ShutterSoundPlayer.shouldPlay` | `ShutterSoundPolicyTest` |
| RF-013 | `CaptureAndSavePhotoUseCase`, `RenderOptions.mirrorHorizontally`, motor | `CaptureAndSavePhotoUseCaseTest.frontCameraWithMirror_requestsMirror`, `DefaultWatermarkEngineTest.applyWatermark_mirrorsBeforeStamping` |
| RF-014 | `CameraAnalytics` | `CameraViewModelTest.compositionAids_areTracked` |

## 5. Contratos

```kotlin
// :core:model
data class TiltReading(val rollDegrees: Float, val pitchDegrees: Float)
object TiltCalculator { fun fromGravity(x: Float, y: Float, z: Float): TiltReading }
data class LevelState(val deviationDegrees: Float, val isLevel: Boolean, val isFlat: Boolean)
object LevelIndicator { const val TOLERANCE_DEGREES = 1f; fun evaluate(reading: TiltReading): LevelState }
interface DeviceSensorPort { fun observeOrientation(): Flow<CameraOrientation>; fun observeTilt(): Flow<TiltReading> }
interface CameraRepository { …; suspend fun setShutterSoundEnabled(enabled: Boolean): AppResult<Unit> }
class CapturedPhoto(..., val lensFacing: LensFacing = LensFacing.BACK)
data class RenderOptions(val jpegQuality: Int = 92, val mirrorHorizontally: Boolean = false)

// :feature:camera:domain
data class GuideLine(val x1: Float, val y1: Float, val x2: Float, val y2: Float)
object CompositionGuides { fun linesFor(mode: GridMode): List<GuideLine> }
class ObserveTiltUseCase(deviceSensorPort: DeviceSensorPort) { operator fun invoke(): Flow<TiltReading> }

// :feature:camera:presentation
class VolumeShutterDispatcher { var isActive: Boolean; val events: SharedFlow<Unit>; fun onVolumeKey(repeatCount: Int): Boolean }
```

## 6. Modelo de datos

Sin cambios de esquema: todas las opciones existen en `camera_preferences.pb` (spec 011).

## 7. Decisiones

### D-01: Sensor de gravedad con respaldo de acelerómetro
- **Elegido:** `TYPE_GRAVITY` (filtrado por el sistema) y, si no existe, `TYPE_ACCELEROMETER`.
- **Descartado:** vector de rotación (más consumo y deriva magnética; se usará para el rumbo en 015).
- **Motivo:** el nivel solo necesita la dirección de la gravedad.

### D-02: Despachador de volumen en memoria
- **Elegido:** `VolumeShutterDispatcher` inyectado en `MainActivity` y activado por la cámara.
- **Descartado:** que la feature conozca la Activity o el `NavController`.
- **Motivo:** desacople por callbacks y prueba JVM sin Android.

### D-03: Espejo en el motor antes de estampar
- **Elegido:** espejar el bitmap rotado y después dibujar la marca.
- **Descartado:** `ImageCapture.Metadata.setReversedHorizontal` (CameraX solo lo aplica al guardar en archivo, no en memoria).
- **Motivo:** la marca queda legible y la ruta en memoria se conserva.

## 8. Riesgos

| Riesgo | Impacto | Mitigación |
|--------|---------|------------|
| Fabricantes que interceptan las teclas de volumen | Bajo | Si no llegan a la app, el disparador en pantalla sigue disponible |
| `mustPlayShutterSound` solo existe en API 33+ | Bajo | En versiones previas se respeta la preferencia del usuario |
| Sensor ruidoso en gama baja | Bajo | `TYPE_GRAVITY` filtrado; tolerancia de 1° |

## 9. Estrategia de pruebas

- **Unitarias:** `TiltTest`, `CompositionGuidesTest`, `VolumeShutterDispatcherTest`, `ShutterSoundPolicyTest`, `CameraViewModelTest` (cuadrícula, nivel, temporizador, volumen, háptica, sonido, analítica), `CaptureAndSavePhotoUseCaseTest` y `DefaultWatermarkEngineTest` (espejo), `DeviceSensorAdapterTest`. Comando: `./gradlew testDebugUnitTest`.
- **Integración:** validación en dispositivo (nivel real, volumen, sonido obligatorio en región configurada, selfie).
- **De extremo a extremo:** no aplica (F-43).

## 10. Cumplimiento de la constitución

| Principio | Cómo lo cumple este plan |
|-----------|--------------------------|
| P1 | Inclinación, guías y despachador en Kotlin puro; `SensorManager` y `MediaActionSound` en `core:camera` |
| P2 | Spec, plan y tareas aprobados antes del código |
| P3 | Pruebas primero en cálculo de inclinación, guías, despachador y ViewModel |
| P4 | Sin sensor: degradación con mensaje (RF-004) y registro con `CrashReporter.log` |
| P5 | Etiquetas, descripciones y mensajes en strings ES/EN |
| P6 | `VolumeShutterDispatcher` y `ObserveTiltUseCase` con Koin DSL |
| P7 | Sensores ligados al ciclo de vida de la UI; overlays sin análisis de frames ni recreación |
| P8 | Sin dependencias nuevas |
| P9 | Commits `feat(camera)` |
| P10 | Eventos `grid_mode_changed`, `level_toggled`, `timer_used` en `telemetry/CameraAnalytics.kt` |

## 11. Auditoría de consistencia

**Resultado:** APROBADA
**Fecha:** 2026-10-25

| Comprobación | Resultado | Observaciones |
|--------------|-----------|---------------|
| Cada requisito de spec.md tiene diseño y prueba | Sí | RF-005, RF-008 y RF-012 se completan en dispositivo |
| Nada del plan excede el alcance de spec.md | Sí | HDR/Noche fuera |
| Ningún principio de la constitución se incumple | Sí | |
| El stack usado está autorizado | Sí | APIs de plataforma |
| Se reutiliza lo existente; no hay abstracciones duplicadas | Sí | `DeviceSensorPort` ampliado |
| Cada caso límite y cada RNF tiene respuesta | Sí | |

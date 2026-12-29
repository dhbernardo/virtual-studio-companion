# Plan técnico 013: Enfoque táctil, exposición y dial de zoom

> **Estado:** Aprobado
> **Especificación:** [spec.md](spec.md) · **Constitución:** `docs/constitution.md`

## 1. Resumen del enfoque

El puerto `CameraRepository` gana enfoque/medición por punto normalizado (con o sin bloqueo), cancelación del bloqueo, compensación de exposición y flujos de estado de zoom y exposición, todo con modelos puros (`ZoomState`, `ExposureState`, `FocusResult`). El adaptador usa `FocusMeteringAction` con el `MeteringPointFactory` del `PreviewView` (referencia débil registrada por el visor), `setExposureCompensationIndex` y la `LiveData` de `ZoomState` publicada en un `StateFlow`. El `CameraViewModel` elimina las constantes 1x–8x y trabaja con el rango real; la UI añade el anillo de enfoque, el deslizador vertical de EV y el dial de zoom del sistema de diseño (spec 010).

## 2. Componentes existentes a reutilizar

| Componente existente | Ubicación | Para qué se usa aquí |
|----------------------|-----------|----------------------|
| `CameraXManager`, `CameraRepositoryImpl` | `core/camera` | Enfoque, exposición y estados |
| `CameraViewModel`, `CameraUiState`, `CameraControls` | `feature/camera/presentation` | Gestos, estado y controles |
| `FocusRing`, `GeoNoteCamVerticalSlider`, `GeoNoteCamZoomDial`, `ZoomPreset` | `core/designsystem` (spec 010) | Componentes visuales |
| `CameraViewfinder` | spec 012 | Contenedor del encuadre: los toques se normalizan sobre él |

## 3. Diseño

```text
core/model/src/main/kotlin/.../core/model/
  CameraControlState.kt          (nuevo) ZoomState (+ presets), ExposureState (+ ev), FocusResult
  repository/CameraRepository.kt (modificado)
core/testing/.../FakeCameraRepository.kt (modificado)
core/camera/src/main/kotlin/.../core/camera/
  CameraXManager.kt              (modificado: metering, exposición, estados)
  CameraRepositoryImpl.kt        (modificado)
feature/camera/presentation/.../
  CameraUiState.kt, CameraViewModel.kt (modificados)
  components/CameraViewfinder.kt       (modificado: toque y pulsación larga, registro del PreviewView)
  components/FocusExposureOverlay.kt   (nuevo: anillo, deslizador EV, indicador de bloqueo)
  components/CameraControls.kt         (modificado: dial de zoom)
  telemetry/CameraAnalytics.kt         (modificado: focus_tapped, exposure_changed)
  res/values*/strings.xml              (modificados)
```

- **ZoomState.presets()** (puro): `[min si min < 0.95] + 1 + {2, 5, 10 ≤ max}`.
- **ExposureState.evFor(index)** = `index × stepNumerator / stepDenominator`; `isSupported` = rango no vacío.
- **CameraXManager**: `attachPreviewView(view)` guarda una `WeakReference<PreviewView>`; `focusAt(x, y, lock)` crea el punto con `meteringPointFactory.createPoint(x·w, y·h)`, construye la acción AF+AE+AWB (`disableAutoCancel()` si `lock`, si no `setAutoCancelDuration(5 s)`), comprueba `isFocusMeteringSupported` y espera el futuro; cualquier excepción devuelve `FocusResult(false)`. `zoomStateFlow`/`exposureStateFlow` (`MutableStateFlow`) se actualizan tras cada vinculación (observador de `LiveData` en el hilo principal, que se retira al re-vincular) y tras cada cambio de exposición.
- **CameraViewModel**: `onFocusTap(x, y, lock)` muestra el anillo de inmediato (RNF-001), llama al puerto, registra `focus_tapped` y programa el ocultado a 5 s si no hay bloqueo; si el resultado no es exitoso, oculta el anillo y `crashReporter.log`. Un toque nuevo libera el bloqueo (`cancelFocusLock`). `onExposureChange(index)` acota al rango, aplica y registra `exposure_changed`. El zoom usa `zoomState.min..max`. Tras cambiar de lente: exposición 0 y zoom de la cámara nueva.

## 4. Trazabilidad

| Requisito | Componentes que lo implementan | Prueba que lo demuestra |
|-----------|--------------------------------|-------------------------|
| RF-001 | `CameraViewfinder` (toque), `CameraViewModel.onFocusTap`, `CameraXManager.focusAt` | `CameraViewModelTest.onFocusTap_focusesAndShowsRing` |
| RF-002 | `CameraViewModel` (ocultado a 5 s), auto-cancelación de CameraX | `CameraViewModelTest.focusRing_hidesAfterFiveSeconds` |
| RF-003 | `onFocusTap(lock = true)`, `cancelFocusLock`, `FocusExposureOverlay` | `CameraViewModelTest.longPress_locksAndNextTapReleases` |
| RF-004 | `CameraViewModel` (resultado no exitoso) | `CameraViewModelTest.unsupportedFocus_hidesRingAndLogs` |
| RF-005 | `ExposureState.evFor`, `onExposureChange`, `GeoNoteCamVerticalSlider` | `CameraControlStateTest.evFor_sixthSteps`, `CameraViewModelTest.onExposureChange_clampsAndApplies` |
| RF-006 | `CameraViewModel.onSwitchLens` | `CameraViewModelTest.switchLens_resetsExposure` |
| RF-007 | `ExposureState.isSupported`, `FocusExposureOverlay` | `CameraControlStateTest.emptyRange_isNotSupported` |
| RF-008 | `CameraViewModel.onZoomChange/onSetZoomRatio` con `ZoomState` | `CameraViewModelTest.zoom_isClampedToDeviceRange` |
| RF-009 | `ZoomState.presets` | `CameraControlStateTest.presets_matchExamples` |
| RF-010 | `GeoNoteCamZoomDial` en `CameraControls`, `onSetZoomRatio` | `CameraViewModelTest.onSetZoomRatio_appliesPreset` |
| RF-011 | `CameraAnalytics.trackFocusTapped/trackExposureChanged` | `CameraViewModelTest.focusAndExposure_areTracked` |

## 5. Contratos

```kotlin
// :core:model
data class ZoomState(val minRatio: Float = 1f, val maxRatio: Float = 1f, val ratio: Float = 1f) { fun presets(): List<Float> }
data class ExposureState(val minIndex: Int = 0, val maxIndex: Int = 0, val index: Int = 0, val stepNumerator: Int = 1, val stepDenominator: Int = 1) {
    val isSupported: Boolean; fun evFor(index: Int): Float; fun coerce(index: Int): Int
}
data class FocusResult(val isFocusSuccessful: Boolean)

interface CameraRepository {
    …
    suspend fun focusAt(xNormalized: Float, yNormalized: Float, lock: Boolean): AppResult<FocusResult>
    suspend fun cancelFocusLock(): AppResult<Unit>
    suspend fun setExposureCompensation(index: Int): AppResult<Int>
    fun observeZoomState(): Flow<ZoomState>
    fun observeExposureState(): Flow<ExposureState>
}
```

## 6. Modelo de datos

Sin cambios persistidos: enfoque, exposición y zoom son estado de sesión.

## 7. Decisiones

### D-01: Coordenadas normalizadas en el dominio
- **Elegido:** `focusAt(x, y)` con 0..1 sobre el área del encuadre; el adaptador usa el `MeteringPointFactory` del `PreviewView`.
- **Descartado:** pasar píxeles o `MeteringPoint` (tipos de Android/CameraX en el puerto).
- **Motivo:** dominio puro (P1) y el `PreviewView` ya resuelve la transformación al sensor.

### D-02: Estados de cámara como `StateFlow` en el adaptador
- **Elegido:** el adaptador republica `ZoomState` (de `LiveData`) y `ExposureState` (lectura tras cada cambio) en `StateFlow`.
- **Descartado:** exponer `LiveData` al ViewModel.
- **Motivo:** el puerto es Kotlin puro con `Flow` y se prueba con fakes.

### D-03: Anillo optimista
- **Elegido:** el anillo aparece al tocar y se oculta si el enfoque no es posible.
- **Descartado:** esperar al resultado (latencia visible de cientos de ms).
- **Motivo:** RNF-001 y sensación de respuesta inmediata.

## 8. Riesgos

| Riesgo | Impacto | Mitigación |
|--------|---------|------------|
| Dispositivos HMS antiguos sin medición | Medio | `isFocusMeteringSupported` y degradación sin error (RF-004) |
| 0.5x no expuesto por CameraX en algunos modelos | Bajo | Los accesos se calculan del rango real |
| Conflicto entre toque y pellizco | Bajo | Detectores separados: toque/pulsación y transformación |

## 9. Estrategia de pruebas

- **Unitarias:** `CameraControlStateTest` (presets, EV, rango), `CameraViewModelTest` (enfoque, bloqueo, exposición, zoom, analítica), `CameraRepositoryImplTest` (delegación). Comando: `./gradlew testDebugUnitTest`.
- **Integración:** validación en dispositivo (enfoque real, bloqueo, EV, 0.5x).
- **De extremo a extremo:** no aplica (F-43).

## 10. Cumplimiento de la constitución

| Principio | Cómo lo cumple este plan |
|-----------|--------------------------|
| P1 | Modelos y puerto puros; CameraX solo en `core:camera` |
| P2 | Spec, plan y tareas aprobados antes del código |
| P3 | Pruebas primero en modelos y ViewModel con `FakeCameraRepository` |
| P4 | Fallos de enfoque degradan sin error y se registran (`CrashReporter.log`) |
| P5 | Textos de EV, bloqueo y zoom en strings ES/EN |
| P6 | Sin DI nueva |
| P7 | Gestos y overlay en Compose sin recrear la Activity ni analizar frames |
| P8 | Sin dependencias nuevas |
| P9 | Commits `feat(camera)` |
| P10 | Eventos en `telemetry/CameraAnalytics.kt` con constantes privadas |

## 11. Auditoría de consistencia

**Resultado:** APROBADA
**Fecha:** 2026-10-25

| Comprobación | Resultado | Observaciones |
|--------------|-----------|---------------|
| Cada requisito de spec.md tiene diseño y prueba | Sí | |
| Nada del plan excede el alcance de spec.md | Sí | |
| Ningún principio de la constitución se incumple | Sí | |
| El stack usado está autorizado | Sí | CameraX existente |
| Se reutiliza lo existente; no hay abstracciones duplicadas | Sí | Componentes de 010 |
| Cada caso límite y cada RNF tiene respuesta | Sí | |

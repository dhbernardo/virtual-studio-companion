# Plan técnico 010: Design System 2.0 «Expedición»

> **Estado:** Aprobado
> **Especificación:** [spec.md](spec.md) · **Constitución:** `docs/constitution.md`

## 1. Resumen del enfoque

Se sustituyen los tokens de `core:designsystem` por la dirección «Expedición»: los valores hexadecimales viven en un archivo Kotlin puro (`ExpeditionPalette`) que se puede probar en JVM, y `Color.kt` construye a partir de ellos los esquemas M3 claro/oscuro y una clase `GeoNoteCamColors` (semánticos sin slot M3) expuesta por `CompositionLocal`. El tema recibe el modo (`ThemeMode`, modelo puro de `:core:model`) y la bandera de colores del sistema (apagada por defecto); la resolución de ambos es una función pura. Un envoltorio `GeoNoteCamCameraTheme` fuerza el esquema oscuro en cámara y visor. Se añaden nueve componentes y se re-estilizan cinco existentes; la matemática de los controles continuos (acotado de deslizadores y mapeo logarítmico del dial de zoom) también es pura y probada.

## 2. Componentes existentes a reutilizar

| Componente existente | Ubicación | Para qué se usa aquí |
|----------------------|-----------|----------------------|
| `GeoNoteCamTheme` | `core/designsystem/.../theme/Theme.kt` | Se amplía (modo, dinámico apagado por defecto) sin romper su firma |
| `LocalSpacing`, `spacingForWindowSize` | `theme/Spacing.kt` | Se conservan; se añade el token de 12 dp |
| `NoteCamDimensions` | `theme/Spacing.kt` | Tamaños de disparador y objetivo táctil |
| `GeoNoteCamShutterButton`, `GeoNoteCamCircleIconButton`, `GeoNoteCamSectionCard`, `GeoNoteCamAlertDialog`, `GeoNoteCamTopAppBar` | `component/*` | Re-estilizado con tokens 2.0 (RF-010) |
| `ModalBottomSheet`, `Slider`, `FilterChip` de Material 3 | dependencia existente | Base de los componentes nuevos |

## 3. Diseño

```text
core/model/src/main/kotlin/.../core/model/ThemeMode.kt                         (nuevo)
core/designsystem/build.gradle.kts                                             (modificado: + :core:model)
core/designsystem/src/main/res/font/archivo_{regular,medium,semibold,bold,extrabold}.ttf   (nuevo)
core/designsystem/src/main/res/font/ibm_plex_mono_{regular,medium,semibold}.ttf            (nuevo)
core/designsystem/src/main/res/raw/ofl_archivo.txt, ofl_ibm_plex_mono.txt      (nuevo, licencias)
core/designsystem/src/main/kotlin/.../theme/
  ExpeditionPalette.kt     (nuevo)  valores ARGB puros + resolveDarkTheme + shouldUseDynamicColor
  Color.kt                 (reescrito) esquemas M3, GeoNoteCamColors, LocalGeoNoteCamColors
  Type.kt                  (reescrito) ArchivoFamily, PlexMonoFamily, escala y estilo «data»
  Shape.kt                 (modificado) radios 10/8/16 dp
  Spacing.kt               (modificado) token de 12 dp
  Theme.kt                 (modificado) modo, dinámico opcional, GeoNoteCamCameraTheme, accesor GeoNoteCamTheme.colors
core/designsystem/src/main/kotlin/.../component/
  chip/GeoNoteCamChip.kt                  (nuevo)
  segmented/GeoNoteCamSegmented.kt        (nuevo)
  slider/SliderMath.kt                    (nuevo, puro)
  slider/GeoNoteCamSlider.kt              (nuevo: horizontal y vertical)
  settings/GeoNoteCamSettingsRow.kt       (nuevo)
  settings/GeoNoteCamSectionHeader.kt     (nuevo)
  sheet/GeoNoteCamBottomSheet.kt          (nuevo)
  zoom/ZoomDialMath.kt                    (nuevo, puro)
  zoom/GeoNoteCamZoomDial.kt              (nuevo)
  focus/FocusRing.kt                      (nuevo)
  card/WatermarkPreviewCard.kt            (nuevo)
  button/*, card/GeoNoteCamSectionCard.kt, dialog/*, topbar/*   (modificados, RF-010)
feature/camera/presentation/.../CameraScreen.kt          (modificado: envuelto en GeoNoteCamCameraTheme)
feature/gallery/presentation/.../PhotoPreviewScreen.kt   (modificado: envuelto en GeoNoteCamCameraTheme)
```

- **ExpeditionPalette** concentra los valores del §4 del plan 2.0 como `Long` ARGB para que las pruebas JVM verifiquen cada token sin Compose (RF-001, RF-004). Contiene además `resolveDarkTheme(mode, isSystemDark)` (RF-005) y `shouldUseDynamicColor(enabled, sdkInt)` (RF-007, RF-008).
- **Color.kt** crea `GeoNoteCamDarkColorScheme` y `GeoNoteCamLightColorScheme` y `GeoNoteCamColors(success, warning, info, overlay, outlineStrong, onOverlay)` en dos variantes; `LocalGeoNoteCamColors` lo expone.
- **Type.kt** define `ArchivoFamily` (400–800) y `PlexMonoFamily` (400–600) desde `res/font`, la `Typography` M3 con la escala del plan y `GeoNoteCamTextStyles.data` / `dataSmall` para valores (RF-002, RF-003).
- **Theme.kt**: `GeoNoteCamTheme(darkTheme, dynamicColor = false, windowWidthSizeClass, content)` y la sobrecarga `GeoNoteCamTheme(themeMode, dynamicColor, …)`; publica `LocalGeoNoteCamThemeConfig` para que `GeoNoteCamCameraTheme { }` reutilice la bandera dinámica e imponga oscuro (RF-006).
- **Componentes**: reciben textos, iconos y estados por parámetro; los continuos delegan el acotado en `SliderMath`/`ZoomDialMath` (RF-009, RF-011). Cada archivo incluye `@PreviewLightDark`.

## 4. Trazabilidad

| Requisito | Componentes que lo implementan | Prueba que lo demuestra |
|-----------|--------------------------------|-------------------------|
| RF-001 | `ExpeditionPalette`, `Color.kt`, `Theme.kt` | `ExpeditionPaletteTest.darkAndLightTokens_matchPlan`, `GeoNoteCamThemeTest` |
| RF-002 | `Type.kt`, `res/font/*` | `GeoNoteCamThemeTest.typography_usesBundledFamilies` |
| RF-003 | `Type.kt`, `Shape.kt`, `Spacing.kt` | `GeoNoteCamThemeTest.shapeAndSpacingTokens_matchPlan`, `ExpeditionPaletteTest.dimensionTokens` |
| RF-004 | `GeoNoteCamColors`, `ExpeditionPalette` | `ExpeditionPaletteTest.semanticTokens_differFromAccent` |
| RF-005 | `resolveDarkTheme`, `GeoNoteCamTheme(themeMode)` | `ThemeResolutionTest` |
| RF-006 | `GeoNoteCamCameraTheme`, `CameraScreen`, `PhotoPreviewScreen` | `ThemeResolutionTest.cameraTheme_alwaysDark` |
| RF-007 | `shouldUseDynamicColor`, `Theme.kt` | `ThemeResolutionTest.dynamicColor_onlyWhenEnabledAndAndroid12` |
| RF-008 | `shouldUseDynamicColor` | `ThemeResolutionTest.dynamicColor_belowAndroid12_fallsBackToBrand` |
| RF-009 | `component/*` nuevos | `SliderMathTest`, `ZoomDialMathTest`; vistas previas claro/oscuro |
| RF-010 | componentes re-estilizados | revisión de vistas previas (validación local) |
| RF-011 | `SliderMath.coerce`, `ZoomDialMath.coerce` | `SliderMathTest.outOfRange_isClamped`, `ZoomDialMathTest.outOfRange_isClamped` |

## 5. Contratos

```kotlin
// :core:model
enum class ThemeMode { SYSTEM, LIGHT, DARK }

// :core:designsystem (puro)
object ExpeditionPalette { const val DARK_BACKGROUND = 0xFF0F1214; /* … un const por token … */ }
fun resolveDarkTheme(mode: ThemeMode, isSystemDark: Boolean): Boolean
fun shouldUseDynamicColor(enabled: Boolean, sdkInt: Int): Boolean   // true solo si enabled && sdkInt >= 31
object SliderMath { fun coerce(value: Float, range: ClosedFloatingPointRange<Float>): Float; fun fraction(...): Float; fun valueAt(...): Float }
object ZoomDialMath { fun coerce(value: Float, min: Float, max: Float): Float; fun toFraction(zoom: Float, min: Float, max: Float): Float; fun fromFraction(f: Float, min: Float, max: Float): Float }

// :core:designsystem (Compose)
@Composable fun GeoNoteCamTheme(darkTheme: Boolean = isSystemInDarkTheme(), dynamicColor: Boolean = false, windowWidthSizeClass: WindowWidthSizeClass = Compact, content: @Composable () -> Unit)
@Composable fun GeoNoteCamTheme(themeMode: ThemeMode, dynamicColor: Boolean = false, windowWidthSizeClass: WindowWidthSizeClass = Compact, content: @Composable () -> Unit)
@Composable fun GeoNoteCamCameraTheme(content: @Composable () -> Unit)
object GeoNoteCamTheme { val colors: GeoNoteCamColors @Composable get }
@Composable fun GeoNoteCamChip(text: String, selected: Boolean, onClick: () -> Unit, modifier: Modifier = Modifier, leadingIcon: ImageVector? = null, onOverlay: Boolean = false)
@Composable fun <T> GeoNoteCamSegmented(options: List<T>, selected: T, label: (T) -> String, onSelect: (T) -> Unit, modifier: Modifier = Modifier)
@Composable fun GeoNoteCamSlider(value: Float, onValueChange: (Float) -> Unit, valueRange: ClosedFloatingPointRange<Float>, modifier: Modifier = Modifier, steps: Int = 0, enabled: Boolean = true)
@Composable fun GeoNoteCamVerticalSlider(value: Float, onValueChange: (Float) -> Unit, valueRange: ClosedFloatingPointRange<Float>, modifier: Modifier = Modifier, icon: ImageVector? = null, contentDescription: String? = null)
@Composable fun GeoNoteCamSettingsRow(title: String, modifier: Modifier = Modifier, subtitle: String? = null, icon: ImageVector? = null, onClick: (() -> Unit)? = null, trailing: (@Composable () -> Unit)? = null)
@Composable fun GeoNoteCamSectionHeader(text: String, modifier: Modifier = Modifier)
@Composable fun GeoNoteCamBottomSheet(onDismissRequest: () -> Unit, modifier: Modifier = Modifier, title: String? = null, content: @Composable ColumnScope.() -> Unit)
data class ZoomPreset(val value: Float, val label: String)
@Composable fun GeoNoteCamZoomDial(value: Float, minValue: Float, maxValue: Float, presets: List<ZoomPreset>, valueLabel: String, onValueChange: (Float) -> Unit, modifier: Modifier = Modifier, rotationDegrees: Float = 0f)
@Composable fun FocusRing(isLocked: Boolean, modifier: Modifier = Modifier, size: Dp = 72.dp)
@Composable fun WatermarkPreviewCard(modifier: Modifier = Modifier, aspectRatio: Float = 4f / 3f, content: @Composable BoxScope.() -> Unit)
```

## 6. Modelo de datos

Sin cambios en datos persistidos. Nuevo enum puro `ThemeMode` en `:core:model` (su persistencia llega en 011).

## 7. Decisiones

### D-01: Valores de la paleta en un archivo Kotlin puro
- **Elegido:** `ExpeditionPalette` con constantes `Long` ARGB y `Color.kt` construido a partir de ellas.
- **Descartado:** solo objetos `Color` de Compose (las pruebas requieren el runtime de Compose para comparar valores).
- **Motivo:** pruebas JVM rápidas de cada token y una sola fuente de verdad.

### D-02: IBM Plex Mono completa, Archivo subconjuntada
- **Elegido:** Plex Mono sin modificar (convertida de WOFF2 a TTF), Archivo recortada al juego latino.
- **Descartado:** subconjuntar ambas (~300 KB).
- **Motivo:** la OFL de Plex reserva el nombre «Plex»; empaquetar una versión modificada con ese nombre no es conforme. ≈ 700 KB en total, dentro de RNF-001.

### D-03: Cámara oscura por envoltorio
- **Elegido:** `GeoNoteCamCameraTheme` que reutiliza la configuración del tema activo e impone `darkTheme = true`.
- **Descartado:** un segundo `setContent` o lógica de color por pantalla.
- **Motivo:** una sola línea en cada pantalla inmersiva y respeto de la bandera de colores del sistema.

### D-04: `ThemeMode` en `:core:model`
- **Elegido:** enum puro compartido por preferencias (011), app y sistema de diseño (que pasa a depender de `:core:model`).
- **Descartado:** un enum propio del sistema de diseño más un mapeo en app.
- **Motivo:** evita duplicar el mismo concepto; `:core:model` es JVM puro y no arrastra dependencias.

## 8. Riesgos

| Riesgo | Impacto | Mitigación |
|--------|---------|------------|
| Contraste insuficiente del naranja sobre blanco en tema claro | Medio | Se usa `#E8640F` en claro (más oscuro) y texto blanco sobre acento |
| Fuentes empaquetadas aumentan el APK | Bajo | ≈700 KB medidos; `isShrinkResources` no las elimina por estar referenciadas |
| Cambios de firma rompen pantallas existentes | Medio | Se conservan parámetros públicos de los componentes existentes |
| Sin compilación Android en el entorno remoto | Medio | Lógica pura probada en JVM; compilación y vistas previas en la validación local (`docs/plan-2.0/implementation-notes.md`) |

## 9. Estrategia de pruebas

- **Unitarias (JVM puro):** `ExpeditionPaletteTest`, `ThemeResolutionTest`, `SliderMathTest`, `ZoomDialMathTest` en `core/designsystem/src/test`. Comando: `./gradlew :core:designsystem:testDebugUnitTest`.
- **Unitarias con Compose en JVM:** `GeoNoteCamThemeTest` y `GeoNoteCamAdaptiveThemeTest` actualizados (tokens de forma, espaciado y tipografía).
- **Integración:** compilación `./gradlew assembleDevGmsDebug` y revisión de vistas previas claro/oscuro en Android Studio (validación local).
- **De extremo a extremo:** no aplica (F-43 rechazada).

## 10. Cumplimiento de la constitución

| Principio | Cómo lo cumple este plan |
|-----------|--------------------------|
| P1 | `ThemeMode` es Kotlin puro en `:core:model`; Compose solo en `:core:designsystem` |
| P2 | Spec, plan y tareas aprobados antes del código |
| P3 | Pruebas primero para paleta, resolución de tema y matemática de controles |
| P4 | Sin trabajo pesado en el hilo principal (solo dibujo) |
| P5 | Los componentes reciben todos los textos por parámetro; cero literales |
| P6 | Sin cambios de DI |
| P7 | El anillo de enfoque y el dial se dibujan con Compose sin análisis de frames |
| P8 | Fuentes OFL (licencia permisiva de fuentes) registradas con su licencia en `res/raw`; sin dependencias nuevas |
| P9 | Commits convencionales `feat(designsystem)` |
| P10 | Sin impacto en telemetría ni secretos |

## 11. Auditoría de consistencia

**Resultado:** APROBADA
**Fecha:** 2026-10-25

| Comprobación | Resultado | Observaciones |
|--------------|-----------|---------------|
| Cada requisito de spec.md tiene diseño y prueba | Sí | RF-010 se verifica visualmente (vistas previas) en la validación local |
| Nada del plan excede el alcance de spec.md | Sí | Persistencia de tema e interruptor quedan en 011/016 |
| Ningún principio de la constitución se incumple | Sí | |
| El stack usado está autorizado | Sí | Sin dependencias nuevas; fuentes OFL |
| Se reutiliza lo existente; no hay abstracciones duplicadas | Sí | Se amplían tema y componentes existentes |
| Cada caso límite y cada RNF tiene respuesta | Sí | Fuente no cargable: Compose recurre a la fuente por defecto |

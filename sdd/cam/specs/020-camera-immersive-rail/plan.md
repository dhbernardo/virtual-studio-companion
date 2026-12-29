# Plan técnico 020: Cámara inmersiva con carril lateral

> **Estado:** Aprobado
> **Especificación:** [spec.md](spec.md) · **Constitución:** `docs/constitution.md`
> **Depende de:** spec 019 (componentes propios del sistema de diseño). Se implementa después de la 019 y es independiente de la 021 y la 022.

## 1. Resumen del enfoque

Cambio solo de presentación en `:feature:camera:presentation`: el dominio, los puertos, los casos de uso, el adaptador CameraX y la persistencia no se tocan. Se sustituye la pila de controles superiores de `CameraScreen` (columna de chips de relación + chips de perfil/nota + fila superior de `CameraControls`) por tres piezas en posiciones fijas construidas con los componentes de la 019: una barra superior (`CameraContextPill` + botón de Ajustes), un carril vertical de cinco `GeoNoteCamOverlayButton` (`CameraAidRail`) con un selector de relación anclado (`AspectRatioPopover`, `GeoNoteCamPopoverRow`) y una hoja única (`CameraContextSheet`) que fusiona `ProfileSwitcherSheet` y `QuickNoteSheet`. El estado visual de cada botón se calcula en una función pura (`CameraRailState.from(uiState)`) probada en JVM; el `CameraViewModel` solo gana dos piezas de estado efímero (`openPopover`, `isContextSheetOpen`), sus intents y un evento de analítica (`aspect_ratio_picker_opened`). Los intents de flash, relación, cuadrícula, nivel, temporizador, perfil y nota se reutilizan tal cual, de modo que las 61 pruebas actuales del ViewModel siguen válidas y los eventos existentes no cambian. La parte baja, los overlays del encuadre, los permisos, el volumen y la navegación quedan intactos: el bloque inferior se compone por encima del velo del selector, así que el disparador sigue capturando con el selector abierto (RF-024). La hoja de contexto lista los perfiles como filas con su contador (A-04) y el campo de nota sigue siendo el de la plataforma con los colores del tema (A-13). Los componentes de la 019 se consumen con las firmas que su plan fija en la sección 5 (`rotationDegrees`, `expanded` y la sobrecarga de texto del botón sobre imagen, `label`/`contentDescription`, `leadingIconTint`, `overlayPopover`, `overlayOutline`): el borde de acento del botón de relación con el selector abierto y la reducción del texto «4:3» los dibuja la 019, no esta spec (D-08), y su botón circular antiguo se retira al quedar sin usos (A-14).

## 2. Componentes existentes a reutilizar

| Componente existente | Ubicación | Para qué se usa aquí |
|----------------------|-----------|----------------------|
| `CameraViewModel` (intents `onToggleFlash`, `onAspectRatioSelected`, `onCycleGridMode`, `onToggleLevel`, `onCycleTimer`, `onSwitchProfile`, `onSaveQuickNote`, `onApplySuggestedNote`, `onToggleNotePin`, `onCaptureClicked`, `onScreenHidden`) | `feature/camera/presentation/src/main/kotlin/com/oqaris/geonotecam/feature/camera/presentation/CameraViewModel.kt` | El carril y la hoja llaman a los mismos intents; se añaden solo los del selector y la hoja |
| `CameraUiState` (`flashMode`, `aspectRatio`, `cameraPreferences`, `isLevelVisible`, `isCropAspectRatio`, `controlsRotationDegrees`, `profiles`, `watermarkConfig.customNote`, `noteHistory`, `maxNoteLength`) | `.../presentation/CameraUiState.kt` | Fuente del estado del carril, la píldora y la hoja |
| `CameraViewfinder` + overlays (`CompositionGridOverlay`, `LiveWatermarkOverlay`, `LevelOverlay`, `FocusExposureOverlay`, `CountdownOverlay`) | `.../presentation/components/` | Sin cambios: la vista previa y la marca se dejan como están |
| Bloque inferior de `CameraControls` (badge de zoom, `GeoNoteCamZoomDial`, `PhotoThumbnailButton`, `GeoNoteCamShutterButton`, cambio de cámara) | `.../presentation/components/CameraControls.kt` | Se conserva; solo se elimina la fila superior |
| Iconos y descripciones de flash/cuadrícula/nivel/temporizador (`FlashOff/FlashOn/FlashAuto/Highlight`, `GridOff/GridOn`, `Straighten`, `TimerOff/Timer3/Timer10`; `camera_btn_flash_*`, `camera_btn_grid`, `camera_grid_*`, `camera_btn_level_on/off`, `camera_btn_timer`, `camera_timer_*`) | `CameraControls.kt` (`CompositionAidButtons`) y `src/main/res/values{,-en}/strings.xml` | Se mueven al carril sin cambios de texto; la descripción del nivel se elige con `CameraRailState.isLevelActive` (hoy con `cameraPreferences.isLevelEnabled`) |
| `AspectRatioMode.labelRes()` y `camera_aspect_4_3/16_9/1_1/full`, `camera_aspect_ratio_label`, `camera_aspect_crop_notice`, `camera_error_aspect_ratio` | `AspectRatioSelector.kt`, `strings.xml` | Texto del botón, opciones del selector y aviso de recorte |
| `profileDisplayName(profile)` y `profile_default_name` | `CameraTopChips.kt`, `core/designsystem/src/main/res/values{,-en}/strings.xml` | Nombre del perfil en la píldora y en la hoja |
| Cuerpos de `ProfileSwitcherSheet` y `QuickNoteSheet` (lista de perfiles con contador `#%04d` y marca en el activo, campo con `take(maxLength)` y `camera_note_counter`, botón Guardar, `SuggestionChip` con `combinedClickable`, `camera_note_*`, `camera_profiles_title`, `camera_profile_selected`) | `.../presentation/components/ProfileSwitcherSheet.kt`, `QuickNoteSheet.kt` | Se funden en `CameraContextSheet`; el formato del contador pasa a un recurso (`camera_profile_counter`, como `settings_counter_next` en Ajustes) |
| `GeoNoteCamBottomSheet` | `core/designsystem/src/main/kotlin/com/oqaris/geonotecam/core/designsystem/component/sheet/GeoNoteCamBottomSheet.kt` | Contenedor de la hoja de contexto (reestilizado por la 019) |
| `Modifier.rotateWithBounds`, `RotatedBounds.isSideways` | `core/designsystem/src/main/kotlin/com/oqaris/geonotecam/core/designsystem/util/RotatedBounds.kt` | Giro de la píldora y del selector; `isSideways` solo decide el ancho máximo de la píldora (200 dp en horizontal, A-07) |
| `animateFloatAsState(controlsRotationDegrees, tween(300))` | `CameraControls.kt` | Se eleva a `CameraScreen` y se comparte con la barra superior y el carril |
| `GeoNoteCamTheme.colors` (`overlay`, `onOverlay`, `accent`, `onAccent` y, de la 019, `overlayControl`, `overlayPopover`, `overlayOutline`), `GeoNoteCamShapeTokens.pill`/`button` (019), `GeoNoteCamCameraTheme` | `core/designsystem/.../theme/` | Colores y formas del carril, la línea de aviso (fondo `overlayPopover` y borde `overlayOutline`, el mismo que la fila emergente de la 019; `outlineStrong` no se usa en esta spec: la 019 lo reserva al pulgar apagado y al chip discontinuo, A-14 y D-12 de la 019), el campo de nota y el fondo grafito (`colorScheme.background`); el estilo del texto «4:3» lo pone la sobrecarga de texto de la 019, no un estilo de la 020 |
| Componentes de la 019: `GeoNoteCamOverlayButton` (con `expanded` y su sobrecarga de texto), `GeoNoteCamOverlayPill`, `GeoNoteCamPopoverRow`, `GeoNoteCamListGroup`, `GeoNoteCamListRow` (`ListRowTrailing`), `GeoNoteCamIconTile` (`IconTileTint`), `GeoNoteCamSectionLabel`, `GeoNoteCamPrimaryButton` | `core/designsystem/.../component/` (rutas fijadas por la 019) | Botones del carril (el de relación con texto y con el borde de acento del estado «selector abierto») y de Ajustes, píldora de contexto, fila del selector, filas de perfil con contador, etiquetas y botón Guardar de la hoja |
| `telemetry/CameraAnalytics.kt` (`trackFlashModeChanged`, `trackAspectRatioChanged`, `trackGridModeChanged`, `trackLevelToggled`, `trackTimerUsed`, `trackProfileSwitched`, `trackQuickNoteSaved`) | `.../presentation/telemetry/CameraAnalytics.kt` | Eventos conservados; se añade `trackAspectRatioPickerOpened` |
| Fakes y reglas de prueba (`FakeCameraRepository`, `FakeCameraPreferencesRepository`, `FakeDeviceSensorPort`, `FakeAnalyticsTracker`, `FakeCrashReporter`, `MainDispatcherRule`) | `core/testing/src/main/kotlin/com/oqaris/geonotecam/core/testing/` | Pruebas del ViewModel en la última fase |
| Navegación (`onNavigateToSettings`, `onNavigateToGallery`) | `app/src/main/kotlin/com/oqaris/geonotecam/app/navigation/GeoNoteCamNavHost.kt` | `CameraScreen` sigue llamando a `onNavigateToSettings`; el destino lo fija `GeoNoteCamNavHost` (`SettingsRoute()` hoy, `SettingsGraphRoute` cuando se implemente la 021, que lo cambia en su T17); esta spec no toca `app/navigation`, así que el orden entre la 020 y la 021 es libre (RF-008) |

## 3. Diseño

```text
feature/camera/presentation/src/main/kotlin/com/oqaris/geonotecam/feature/camera/presentation/
├── CameraScreen.kt                         (modificado: fondo grafito, barra superior, carril, hoja única, animación de giro compartida)
├── CameraUiState.kt                        (modificado: RailPopover, openPopover, isContextSheetOpen, isAspectRatioPickerOpen)
├── CameraViewModel.kt                      (modificado: intents del selector y de la hoja; cierre del selector al capturar/ocultar)
├── rail/CameraRailState.kt                 (nuevo, Kotlin puro: estado activo de cada botón del carril a partir de CameraUiState)
├── components/CameraTopBar.kt              (nuevo: píldora a la izquierda + GeoNoteCamOverlayButton de Ajustes a la derecha)
├── components/CameraContextPill.kt         (nuevo: GeoNoteCamOverlayPill «perfil · nota»; aquí vive profileDisplayName)
├── components/CameraContextSheet.kt        (nuevo: perfiles como píldoras + nota rápida; sustituye a las dos hojas)
├── components/CameraAidRail.kt             (nuevo: columna de 5 GeoNoteCamOverlayButton, velo y selector anclado)
├── components/AspectRatioPopover.kt        (nuevo: GeoNoteCamPopoverRow + línea de aviso; aquí vive AspectRatioMode.labelRes)
├── components/CameraControls.kt            (modificado: sin fila superior ni CompositionAidButtons; recibe rotationDegrees; cambio de cámara con GeoNoteCamOverlayButton)
├── components/AspectRatioSelector.kt       (eliminado en T15)
├── components/CameraTopChips.kt            (eliminado en T15)
├── components/ProfileSwitcherSheet.kt      (eliminado en T09)
├── components/QuickNoteSheet.kt            (eliminado en T09)
└── telemetry/CameraAnalytics.kt            (modificado: trackAspectRatioPickerOpened)
feature/camera/presentation/src/main/res/values/strings.xml      (modificado: 9 claves nuevas en T03; camera_chip_note y camera_chip_profile_desc retiradas en T15, junto con CameraTopChips.kt)
feature/camera/presentation/src/main/res/values-en/strings.xml   (modificado: ídem en inglés)
core/designsystem/src/main/kotlin/com/oqaris/geonotecam/core/designsystem/component/button/GeoNoteCamCircleIconButton.kt
                                            (eliminado en T08: sin usos tras sustituir el cambio de cámara; A-07 de la 019, A-14)
feature/camera/presentation/src/test/kotlin/com/oqaris/geonotecam/feature/camera/presentation/
├── rail/CameraRailStateTest.kt             (nuevo, última fase)
└── CameraViewModelTest.kt                  (modificado, última fase)
docs/plan-2.0/implementation-notes.md       (modificado en el cierre: decisiones y lista de comprobación en dispositivo de la 020)
```

- **`CameraRailState`** (puro): a partir de `CameraUiState` decide `isFlashActive` (`flashMode != OFF`), `aspectRatio`, `isAspectRatioPickerOpen` (`openPopover == ASPECT_RATIO`), `isGridActive` (`gridMode != NONE`), `isLevelActive` (`isLevelVisible`, es decir preferencia activada **y** sensor disponible, A-06) e `isTimerActive` (`timer != OFF`). Es la única fuente de «activo» del carril.
- **`CameraUiState`**: `openPopover: RailPopover? = null` (enum con un solo valor, `ASPECT_RATIO`, para que «solo un selector abierto» sea un invariante del tipo) e `isContextSheetOpen: Boolean = false`. Ambos son estado efímero de la pantalla que pasa al ViewModel para poder probarlo (hoy las hojas usan banderas locales).
- **`CameraViewModel`**: `onOpenAspectRatioPicker()` abre y registra `aspect_ratio_picker_opened`; `onDismissPopover()` cierra; `onAspectRatioSelected(mode)` cierra el selector **antes** del `return` por relación repetida y después sigue el flujo actual (preferencia → `applyAspectRatio` → revertir con `camera_error_aspect_ratio` si falla, RF-019); `onCaptureClicked()` y `onScreenHidden()` cierran el selector (A-09); `onOpenContextSheet()` / `onDismissContextSheet()`; `onSaveQuickNote` y `onApplySuggestedNote` cierran la hoja de forma optimista; `onSwitchProfile` y `onToggleNotePin` no la tocan (A-03).
- **`CameraScreen`** (pila dentro del `Box` raíz, ahora con fondo `MaterialTheme.colorScheme.background`, grafito en el tema de cámara; el orden es el orden Z): `CameraViewfinder` con sus overlays (sin cambios) → `CameraTopBar` (`Alignment.TopStart`, `fillMaxWidth`, padding horizontal 16 dp y superior 4 dp bajo el inset del sistema) → `CameraAidRail` (`fillMaxSize`: columna de botones, velo y selector, en ese orden) → `CameraControls` (solo bloque inferior, **por encima del velo**: su `Column` no consume toques fuera de sus botones, así que la imagen sigue bajo el velo y el disparador, la miniatura, el cambio de cámara y el dial responden con el selector abierto, RF-024) → flash de pantalla → diálogos de permisos → `CameraContextSheet` si `isContextSheetOpen` → `GpsDisabledDialog`. La animación `animateFloatAsState(controlsRotationDegrees, tween(300))` se calcula una vez aquí y se pasa a la barra, al carril y a `CameraControls` (D-05).
- **`CameraTopBar` / `CameraContextPill`**: `Row(fillMaxWidth, SpaceBetween, verticalAlignment = Top)`. La píldora es `GeoNoteCamOverlayPill(onClick, leadingIcon = Icons.Default.Layers, leadingIconTint = GeoNoteCamTheme.colors.accent, contentDescription = …)` de 40 dp con `modifier = Modifier.rotateWithBounds(rotation).widthIn(max = if (RotatedBounds.isSideways(rotation)) 200.dp else 260.dp)`; contenido en `RowScope` con `spacedBy(4.dp)`: `Text(nombre, color = onSurfaceVariant)` + `Text(stringResource(camera_context_pill_separator), color = onSurfaceVariant)` + `Text(nota o camera_context_note_empty, maxLines = 1, overflow = Ellipsis)`. Descripción `camera_context_pill_desc(nombre, nota)` o `camera_context_pill_desc_no_note(nombre)`. En horizontal la píldora gira completa y solo cambia su ancho máximo (A-07). Sin perfil activo (lista vacía) se omiten el nombre y el separador. A la derecha, `GeoNoteCamOverlayButton(onClick = onOpenSettings, contentDescription = camera_btn_settings, size = 44.dp, rotationDegrees = rotation, content = Icon(Settings))`.
- **`CameraAidRail`** (`Box(fillMaxSize)`; sus hijos, en orden Z): (1) `Column(verticalArrangement = spacedBy(6.dp))` alineada a `TopEnd` con padding final 10 dp y superior 70 dp, de cinco `GeoNoteCamOverlayButton(size = 44.dp, rotationDegrees = rotation)`. Cada botón ocupa una caja de layout de 48 dp con el círculo de 44 dp centrado (contrato de la 019), así que el círculo queda a 12 dp del borde y 72 dp bajo el inset, con 10 dp visuales entre botones, como el lienzo; el grupo lleva `semantics { contentDescription = camera_rail_desc }`. Flash, cuadrícula, nivel y temporizador reciben `active` de `railState = CameraRailState.from(uiState)` y su descripción de estado con las claves actuales; la del nivel se elige con `CameraRailState.isLevelActive` (`camera_btn_level_on` si activo, `camera_btn_level_off` si no), la misma fuente que el relleno, para que sin sensor TalkBack no anuncie «activado» sobre un botón apagado (A-06). El botón de relación usa la sobrecarga de texto de la 019: `GeoNoteCamOverlayButton(text = labels.getValue(aspectRatio), onClick = onOpenAspectRatioPicker, contentDescription = stringResource(camera_btn_aspect_ratio, labels.getValue(aspectRatio)), active = false, expanded = railState.isAspectRatioPickerOpen, size = 44.dp, rotationDegrees = rotation)` (etiquetas resueltas en composición, véase `AspectRatioPopover`; el texto va a 12 sp · 700 y baja de 1 en 1 sp hasta 10 sp antes de recortarse, D-14 de la 019, así que «16:9» y «Full» caben sin ningún estilo propio de la 020). Con el selector abierto, `expanded` hace que la propia 019 dibuje el borde de 1 dp de acento sobre el fondo translúcido (estado «selector abierto», RF-007 y A-16 de la 019); la 020 no dibuja ningún anillo ni borde propio, así se ve un solo anillo sin relleno (RF-015, D-08). (2) Solo con `isAspectRatioPickerOpen`, el velo: `Box(fillMaxSize)` con `pointerInput` que consume el toque y llama a `onDismissPopover`, con `semantics { contentDescription = camera_aspect_picker_close_desc; role = Button }`, más `BackHandler(enabled = true) { onDismissPopover() }`; al componerse después de la columna cubre los cinco botones (RF-018: tocar el de relación o el de flash solo cierra) y, por estar `CameraAidRail` después de `CameraTopBar`, también la píldora y Ajustes. (3) Solo con `isAspectRatioPickerOpen`, `AspectRatioPopover` dentro de un `Box(height = 48.dp)` alineado a `TopEnd` con padding final 66 dp (12 + 44 + 10 desde el borde de la pantalla: el selector queda a 10 dp del círculo) y superior 124 dp (70 + 48 + 6: la caja del segundo botón), `contentAlignment = CenterEnd` y contenido `wrapContentSize(unbounded = true)`, de modo que la fila de 48 dp de la 019 queda centrada con el botón «4:3» y, al girar con `rotateWithBounds`, sigue centrada en él y anclada a su izquierda (RF-021).
- **`AspectRatioPopover`**: las etiquetas se resuelven en composición, `val labels = AspectRatioMode.entries.associateWith { stringResource(it.labelRes()) }` (`stringResource` no puede llamarse dentro de la lambda `label`), y se pasan a `GeoNoteCamPopoverRow(options = AspectRatioMode.entries, selected, label = { labels.getValue(it) }, onSelect, contentDescription = stringResource(camera_aspect_ratio_label))` dentro de `Column(horizontalAlignment = End, spacedBy 4.dp)`; si `showCropNotice`, debajo una línea `Text(camera_aspect_crop_notice, labelMedium, onOverlay, maxLines 1)` de 28 dp con fondo `GeoNoteCamTheme.colors.overlayPopover`, borde de 1 dp `GeoNoteCamTheme.colors.overlayOutline` y forma `GeoNoteCamShapeTokens.pill` (la misma superficie y el mismo borde que la fila emergente de la 019, para que se lea como parte del selector, A-02; `overlayOutline` es el token de todo control sobre la imagen, A-14 y D-12 de la 019, y `outlineStrong` queda reservado al pulgar apagado y al chip discontinuo). Todo con `Modifier.rotateWithBounds(rotation)`.
- **`CameraContextSheet`**: `GeoNoteCamBottomSheet(title = camera_context_sheet_title)` con `GeoNoteCamSectionLabel(camera_profiles_title)` → `GeoNoteCamListGroup` con una `GeoNoteCamListRow` por perfil: `title = profileDisplayName(profile)`, `summary = stringResource(camera_profile_counter, profile.photoCounter)` con `summaryMonospace = true` (el contador en IBM Plex Mono, como los datos), `leading = GeoNoteCamIconTile(Check, IconTileTint.Accent)` si es el activo o `GeoNoteCamIconTile(Layers, IconTileTint.Neutral)` si no, `trailing = ListRowTrailing.None`, `onClick = { onSelectProfile(profile.id) }` sin cerrar, y `Modifier.semantics { contentDescription = camera_profile_selected(nombre) }` en el activo (A-04, D-09) → `GeoNoteCamSectionLabel(camera_note_title)` → `OutlinedTextField` con `shape = GeoNoteCamShapeTokens.button` y `OutlinedTextFieldDefaults.colors(focusedBorderColor = colors.accent, unfocusedBorderColor = colorScheme.outline)` (A-13: no hay campo propio en la 019), `rememberSaveable(inputs = arrayOf(profiles.activeProfileId)) { mutableStateOf(currentNote) }` (el campo se reinicia al cambiar de perfil, A-03), `take(maxLength)` y `camera_note_counter` → `GeoNoteCamPrimaryButton(camera_note_save)` → sugerencias con el chip privado actual de `QuickNoteSheet` (renombrado `NoteSuggestionChip` para no chocar con el original hasta que se borre en T09) reestilizado con `GeoNoteCamShapeTokens.pill` (toque = aplicar, pulsación larga = fijar) y `camera_note_pin_hint`. La hoja no cierra por sí misma: `onSaveNote` y `onApplySuggestion` llegan al ViewModel, que pone `isContextSheetOpen = false`.
- **`CameraControls`**: se eliminan la fila superior, `CompositionAidButtons`, la animación propia y los parámetros `onToggleFlash`, `onOpenSettings`, `onCycleGrid`, `onToggleLevel`, `onCycleTimer`; recibe `rotationDegrees` y el `Column` pasa a alinear el bloque inferior abajo. El botón de cambio de cámara pasa a `GeoNoteCamOverlayButton(size = 48.dp, rotationDegrees = rotationDegrees)` con la misma geometría (D-04, A-14); el resto del bloque no cambia. Al no quedar ningún uso de `GeoNoteCamCircleIconButton`, su archivo se borra en la misma tarea (A-07 de la 019).
- **Strings**: nuevas en `values/` y `values-en/` (T03): `camera_context_note_empty`, `camera_context_pill_separator`, `camera_context_pill_desc`, `camera_context_pill_desc_no_note`, `camera_context_sheet_title`, `camera_profile_counter`, `camera_rail_desc`, `camera_btn_aspect_ratio`, `camera_aspect_picker_close_desc` (tabla en la sección 5). `camera_chip_note` y `camera_chip_profile_desc` se retiran junto con `CameraTopChips.kt`, su único usuario, en T15 (hasta entonces el módulo las necesita para compilar).

## 4. Trazabilidad

| Requisito | Componentes que lo implementan | Prueba que lo demuestra |
|-----------|--------------------------------|-------------------------|
| RF-001 | `CameraScreen` (nueva pila), `CameraControls` (sin fila superior), borrado de `AspectRatioSelector`/`CameraTopChips` | Comprobación en dispositivo (T13); compilación sin los componentes retirados |
| RF-002 | `CameraScreen` (`colorScheme.background`), `CameraViewfinder` sin cambios | Comprobación en dispositivo (T13): bandas grafito con 4:3, sin bandas con Full |
| RF-003 | `CameraScreen` (bloque `permissionStatus == Granted`) | `CameraViewModelTest.permissionStatus_transitionsThroughRationaleAndSettings` (existente) + dispositivo (T13) |
| RF-004 | `CameraContextPill`, `profileDisplayName` | Comprobación en dispositivo (T13); `CameraViewModelTest.contextPill_dataFollowsProfileAndNote` |
| RF-005 | `CameraContextPill` (onClick → `onOpenContextSheet`), `CameraContextSheet` (filas de perfil con `camera_profile_counter`, activo con baldosa en acento), `CameraViewModel.onOpenContextSheet` | `CameraViewModelTest.contextSheet_opensAndClosesOnSaveOrSuggestion` + dispositivo (T13: hoja con perfiles, contadores y nota) |
| RF-006 | `CameraContextSheet` (píldoras, campo reiniciado por perfil), `CameraViewModel.onSwitchProfile` | `CameraViewModelTest.contextSheet_staysOpenOnProfileSwitchAndPin`, `switchProfile_activatesAndTracks` (existente) + dispositivo (T13, nota del perfil en el campo) |
| RF-007 | `CameraContextSheet`, `CameraViewModel.onSaveQuickNote`/`onApplySuggestedNote`/`onToggleNotePin` | `CameraViewModelTest.contextSheet_opensAndClosesOnSaveOrSuggestion`, `contextSheet_staysOpenOnProfileSwitchAndPin`, `quickNote_isSavedAndTracked` (existente) |
| RF-008 | `CameraTopBar` (botón Ajustes → `onNavigateToSettings`) | Comprobación en dispositivo (T13) |
| RF-009 | `CameraAidRail` (orden y descripciones; la del nivel desde `CameraRailState.isLevelActive`) | Comprobación en dispositivo con TalkBack (T13) |
| RF-010 | `CameraRailState.from`, `CameraAidRail` (`active`) | `CameraRailStateTest.flashOff_isInactive`, `flashOnAutoTorch_areActive`, `gridNone_isInactive_andOthersActive`, `timerThreeAndTen_areActive`, `levelActive_requiresPreferenceAndSensor`; `CameraViewModelTest.railState_followsFlashGridLevelTimer` + dispositivo (T13: botones activos rellenos de acento) |
| RF-011 | `CameraRailState.isLevelActive` (`isLevelVisible`; relleno y descripción del botón salen de él), `CameraViewModel.onTiltUnavailable` (existente) | `CameraRailStateTest.levelActive_requiresPreferenceAndSensor` (preferencia activada sin sensor → inactivo), `CameraViewModelTest.levelUnavailable_turnsRailButtonOff`, `tiltUnavailable_showsMessageOnce` (existente) |
| RF-012 | `CameraAidRail` → `onToggleFlash`, `onCycleGridMode`, `onToggleLevel`, `onCycleTimer` (existentes) | `CameraViewModelTest.setFlashMode_cyclesCorrectly`, `cycleGrid_persistsNextMode`, `cycleTimer_goesOffThreeTenOff` (existentes) + dispositivo (T13) |
| RF-013 | `CameraViewModel.onToggleFlash` (rama de error, existente), `CameraRailState` | `CameraViewModelTest.flashFailure_keepsRailStateAndReportsError` (amplía `onToggleFlash_failure_recordsExceptionInCrashReporter`) |
| RF-014 | `CameraAidRail` (botón de relación con la sobrecarga de texto de la 019: 12 sp · 700 que baja hasta 10 sp, D-14 de la 019), `AspectRatioMode.labelRes` | `CameraRailStateTest.aspectRatio_followsUiState` (el modo expuesto es el aplicado; la etiqueta es `labelRes()` de ese modo) + dispositivo (T13) |
| RF-015 | `CameraViewModel.onOpenAspectRatioPicker`, `CameraAidRail` (botón de relación con `expanded = railState.isAspectRatioPickerOpen`: borde de acento del estado «selector abierto» de la 019, D-08), `AspectRatioPopover` | `CameraViewModelTest.openAspectRatioPicker_opensAndTracks`, `CameraRailStateTest.pickerOpen_followsPopover` + dispositivo (T13: un solo anillo) |
| RF-016 | `CameraViewModel.onAspectRatioSelected` (cierra; mismo flujo que hoy) | `CameraViewModelTest.aspectRatioSelected_closesPopoverAndApplies`, `aspectRatioSelected_sameRatioOnlyCloses`, `onAspectRatioSelected_updatesPreferenceAndCamera` (existente) + dispositivo (T13: elegir 16:9) |
| RF-017 | `AspectRatioPopover` (`showCropNotice = uiState.isCropAspectRatio`) | `CameraViewModelTest.nonFourThree_flagsCropNotice` (existente) + dispositivo (T13) |
| RF-018 | `CameraAidRail` (velo compuesto tras la columna, `BackHandler`), orden `CameraTopBar` → `CameraAidRail` en `CameraScreen`, `CameraViewModel.onDismissPopover` | `CameraViewModelTest.dismissPopover_keepsRatio` + dispositivo (T13: toque en la imagen, en el botón de flash, en la píldora y «Atrás» solo cierran) |
| RF-019 | `CameraViewModel.applyAspectRatio` (existente), `CameraAidRail` (texto del botón = `uiState.aspectRatio`) | `CameraViewModelTest.setAspectRatioFailure_keepsPreviousAndShowsError` (existente) + `aspectRatioSelected_whenCameraRejects_closesPopoverAndKeepsPrevious` |
| RF-020 | `CameraScreen` (animación compartida), `CameraTopBar`, `CameraContextPill` (`rotateWithBounds`, ancho máximo 200 dp con `isSideways`), `CameraAidRail` (`rotationDegrees`) | `CameraViewModelTest.onOrientationChanged_updatesRotationAngleAnimated` (existente) + dispositivo (T13, cuatro orientaciones, píldora completa en horizontal) |
| RF-021 | `CameraAidRail` (anclaje con `wrapContentSize(unbounded)`), `AspectRatioPopover` (`rotateWithBounds`) | Comprobación en dispositivo (T13, selector abierto en horizontal) |
| RF-022 | `CameraAnalytics.trackAspectRatioPickerOpened`, `CameraViewModel.onOpenAspectRatioPicker` | `CameraViewModelTest.openAspectRatioPicker_opensAndTracks` |
| RF-023 | Intents existentes llamados desde el carril y la hoja | `CameraViewModelTest.compositionAids_areTracked`, `onToggleFlash_success_tracksAnalytics`, `onAspectRatioSelected_tracksEvent`, `switchProfile_activatesAndTracks`, `quickNote_isSavedAndTracked` (existentes) |
| RF-024 | `CameraScreen` (`CameraControls` compuesto después de `CameraAidRail`, por encima del velo), `CameraViewModel.onCaptureClicked` (cierra el selector, A-09), `VolumeShutterDispatcher` (existente) | `CameraViewModelTest.captureAndScreenHidden_closePopover` + dispositivo (T13: disparador y volumen capturan y cierran; el acceso 2× del dial actúa y el selector sigue abierto) |
| RNF-001 | `GeoNoteCamOverlayButton`/`GeoNoteCamOverlayPill` (48 dp táctiles, 019), descripciones por botón, `BackHandler` del velo, `ModalBottomSheet` (Atrás) | Dispositivo con TalkBack y «Mostrar límites táctiles» (T13); con el selector abierto los focos son el velo, las opciones del selector y el bloque inferior |
| RNF-002 | Tokens `overlayControl`/`overlayOutline`/`onOverlay`/`accent`/`onAccent` de la 019; «16:9» y «Full» con la sobrecarga de texto de la 019 (12 sp → 10 sp, D-14) caben en el círculo de 44 dp | Cálculo de contraste en T13: inactivo, onOverlay #F2F4F5 sobre overlayControl 72 % sobre blanco ≈ 6.5:1; activo, onAccent #1A0E00 sobre accent #FF7A1A ≈ 7:1 |
| RNF-003 | Selector y hoja fuera de `CameraViewfinder` (no se re-vincula), `tween(300)` | Dispositivo (T13): sin reinicio del preview al abrir/cerrar y al girar |

## 5. Contratos

```kotlin
// feature/camera/presentation — estado (Kotlin puro, probado en JVM)
enum class RailPopover { ASPECT_RATIO }

data class CameraUiState(
    /* …campos actuales sin cambios… */
    val openPopover: RailPopover? = null,
    val isContextSheetOpen: Boolean = false,
) {
    val isAspectRatioPickerOpen: Boolean get() = openPopover == RailPopover.ASPECT_RATIO
}

data class CameraRailState(
    val isFlashActive: Boolean,
    val aspectRatio: AspectRatioMode,
    val isAspectRatioPickerOpen: Boolean,
    val isGridActive: Boolean,
    val isLevelActive: Boolean,
    val isTimerActive: Boolean,
) {
    companion object {
        fun from(uiState: CameraUiState): CameraRailState
    }
}

// CameraViewModel — intents nuevos o ampliados (el resto conserva su firma)
fun onOpenAspectRatioPicker()            // openPopover = ASPECT_RATIO; trackAspectRatioPickerOpened()
fun onDismissPopover()                   // openPopover = null
fun onAspectRatioSelected(mode: AspectRatioMode)  // existente: ahora cierra el selector aunque mode == aspectRatio
fun onOpenContextSheet()                 // isContextSheetOpen = true
fun onDismissContextSheet()              // isContextSheetOpen = false
fun onSaveQuickNote(note: String)        // existente: además isContextSheetOpen = false
fun onApplySuggestedNote(note: String)   // existente: además isContextSheetOpen = false
fun onCaptureClicked()                   // existente: además openPopover = null
fun onScreenHidden()                     // existente: además openPopover = null

// telemetry/CameraAnalytics.kt
fun AnalyticsTracker.trackAspectRatioPickerOpened()   // evento "aspect_ratio_picker_opened", sin parámetros

// components
@Composable fun CameraTopBar(
    activeProfile: WatermarkProfile?, note: String, rotationDegrees: Float,
    onOpenContext: () -> Unit, onOpenSettings: () -> Unit, modifier: Modifier = Modifier,
)
@Composable fun CameraContextPill(
    activeProfile: WatermarkProfile?, note: String, rotationDegrees: Float,
    onClick: () -> Unit, modifier: Modifier = Modifier,
)
@Composable fun CameraContextSheet(
    profiles: WatermarkProfiles, currentNote: String, history: NoteHistory, maxLength: Int,
    onSelectProfile: (String) -> Unit, onSaveNote: (String) -> Unit, onApplySuggestion: (String) -> Unit,
    onTogglePin: (String) -> Unit, onDismiss: () -> Unit,
)
@Composable fun CameraAidRail(
    uiState: CameraUiState, rotationDegrees: Float,
    onToggleFlash: () -> Unit, onOpenAspectRatioPicker: () -> Unit, onAspectRatioSelected: (AspectRatioMode) -> Unit,
    onDismissPopover: () -> Unit, onCycleGrid: () -> Unit, onToggleLevel: () -> Unit, onCycleTimer: () -> Unit,
    modifier: Modifier = Modifier,
)
@Composable fun AspectRatioPopover(
    selected: AspectRatioMode, showCropNotice: Boolean, rotationDegrees: Float,
    onSelect: (AspectRatioMode) -> Unit, modifier: Modifier = Modifier,
)
@Composable fun CameraControls(                      // sin la fila superior
    uiState: CameraUiState, rotationDegrees: Float, onCaptureClick: () -> Unit, onSwitchLens: () -> Unit,
    onSetZoomRatio: (Float) -> Unit, onOpenGallery: () -> Unit, modifier: Modifier = Modifier,
)
internal fun AspectRatioMode.labelRes(): Int                       // se mueve a AspectRatioPopover.kt
@Composable internal fun profileDisplayName(profile: WatermarkProfile): String   // se mueve a CameraContextPill.kt
```

Componentes de la 019 que consume este plan (firmas copiadas de la sección 5 del plan de la 019; aquí los parámetros que se usan):

| Componente (019) | Uso en la 020 |
|------------------|---------------|
| `GeoNoteCamOverlayButton(onClick, contentDescription, modifier, active = false, expanded = false, enabled = true, size = 44.dp, rotationDegrees = 0f, containerColor = Unspecified, content)` — layout `max(size, 48 dp)`; `active` prevalece sobre `expanded` (A-16 de la 019). Sobrecarga de texto: `GeoNoteCamOverlayButton(text, onClick, contentDescription, modifier, active = false, expanded = false, enabled = true, size = 44.dp, rotationDegrees = 0f, containerColor = Unspecified)` — 12 sp · 700 que baja hasta 10 sp antes de recortar (D-14 de la 019) | Carril: flash, cuadrícula, nivel y temporizador con `size = 44.dp`, `active` de `CameraRailState`, `rotationDegrees = rotation` y `content` = `Icon` de 20 dp; relación con la sobrecarga de texto (`text = labels.getValue(aspectRatio)`, `active = false`, `expanded = railState.isAspectRatioPickerOpen`, `size = 44.dp`, `rotationDegrees = rotation`): con el selector abierto el borde de acento lo dibuja la 019, sin dibujo propio (D-08). Ajustes: `size = 44.dp`, `rotationDegrees = rotation`. Cambio de cámara: `size = 48.dp`, `rotationDegrees = rotationDegrees` |
| `GeoNoteCamOverlayPill(onClick, modifier, leadingIcon, leadingIconTint = Unspecified, contentDescription, enabled = true, content: RowScope.() -> Unit)` | Píldora de contexto: `leadingIcon = Icons.Default.Layers`, `leadingIconTint = GeoNoteCamTheme.colors.accent`, `contentDescription = stringResource(camera_context_pill_desc…)`, `modifier = Modifier.rotateWithBounds(rotation).widthIn(max = 260.dp o 200.dp)` |
| `GeoNoteCamPopoverRow<T>(options, selected, label: (T) -> String, onSelect, modifier, contentDescription)` — fila de 48 dp sobre `overlayPopover` | Selector: `options = AspectRatioMode.entries`, `selected = uiState.aspectRatio`, `label = { labels.getValue(it) }` (etiquetas `camera_aspect_*` resueltas en composición), `contentDescription = stringResource(camera_aspect_ratio_label)` |
| `GeoNoteCamListGroup(modifier, content)` | Grupo de filas de perfil en la hoja |
| `GeoNoteCamListRow(title, modifier, summary, summaryMonospace, leading, trailing: ListRowTrailing, onClick, enabled)` | Fila por perfil: `title = nombre`, `summary = camera_profile_counter`, `summaryMonospace = true`, `leading = GeoNoteCamIconTile`, `trailing = ListRowTrailing.None`, `onClick = onSelectProfile(id)` |
| `GeoNoteCamIconTile(icon, tint: IconTileTint, modifier, size, contentDescription)` | Baldosa de cada fila de perfil: `Check` + `Accent` en el activo, `Layers` + `Neutral` en el resto |
| `GeoNoteCamSectionLabel(text, modifier)` | Etiquetas «Perfil de marca» y «Nota rápida» en la hoja |
| `GeoNoteCamPrimaryButton(text, onClick, modifier, enabled, leadingIcon)` | Botón «Guardar» de la hoja |
| `GeoNoteCamBottomSheet(onDismissRequest, modifier, title, sheetState, content)` (reestilizado) | Contenedor de la hoja de contexto |
| `GeoNoteCamTheme.colors.overlayPopover`, `GeoNoteCamTheme.colors.overlayOutline`, `GeoNoteCamShapeTokens.pill`, `GeoNoteCamShapeTokens.button` | Línea de aviso del selector (`overlayPopover` + borde `overlayOutline` + `pill`, el mismo borde que la fila emergente), `NoteSuggestionChip` (`pill`), campo de nota (`button`); el texto del botón de relación lo dibuja la sobrecarga de texto de la 019 (12 sp → 10 sp, D-14), sin `GeoNoteCamTextStyles.control` en la 020 |

Claves de recursos nuevas (`feature/camera/presentation/src/main/res/values/strings.xml` y `values-en/strings.xml`):

| Clave | Español (`values/`) | Inglés (`values-en/`) |
|-------|---------------------|-----------------------|
| `camera_context_note_empty` | Añadir nota | Add note |
| `camera_context_pill_separator` | · | · |
| `camera_context_pill_desc` | Perfil %1$s, nota %2$s. Toca para cambiar | Profile %1$s, note %2$s. Tap to change |
| `camera_context_pill_desc_no_note` | Perfil %1$s, sin nota. Toca para cambiar | Profile %1$s, no note. Tap to change |
| `camera_context_sheet_title` | Perfil y nota | Profile and note |
| `camera_profile_counter` | #%1$04d | #%1$04d |
| `camera_rail_desc` | Ayudas de captura | Capture aids |
| `camera_btn_aspect_ratio` | Relación de aspecto: %1$s. Toca para elegir | Aspect ratio: %1$s. Tap to choose |
| `camera_aspect_picker_close_desc` | Cerrar el selector de relación | Close the aspect ratio picker |

Nueve claves en total; el separador «·» y el formato del contador son recursos (idénticos en los dos idiomas) para que ningún literal de interfaz quede en Compose (P5). Claves retiradas en T15, con `CameraTopChips.kt`: `camera_chip_note`, `camera_chip_profile_desc`. El resto de claves de flash, cuadrícula, nivel, temporizador, relación, perfiles y notas se reutiliza sin cambios.

## 6. Modelo de datos

Sin cambios de esquema ni de persistencia: cuadrícula, nivel, temporizador y relación siguen en las preferencias de cámara (spec 011) y perfiles y notas en las preferencias de marca (spec 016). Los únicos datos nuevos son efímeros y viven en `CameraUiState` (`openPopover`, `isContextSheetOpen`); no se guardan.

## 7. Decisiones

### D-01: Estado activo del carril en una función pura

- **Elegido:** `CameraRailState.from(uiState)` en `rail/` del módulo de presentación, sin Android, probada en JVM.
- **Descartado:** calcular «activo» dentro de cada composable (no se puede probar sin Compose UI test, que el proyecto no usa) o añadir seis booleanos derivados a `CameraUiState`.
- **Motivo:** una sola fuente de verdad para las cinco reglas (A-06 incluida) y pruebas rápidas sin emulador (F-43).

### D-02: Selector y hoja como estado del ViewModel

- **Elegido:** `openPopover: RailPopover?` e `isContextSheetOpen` en `CameraUiState`, con intents de abrir y cerrar.
- **Descartado:** banderas `rememberSaveable` locales en `CameraScreen`, como hoy con las dos hojas.
- **Motivo:** el cierre al capturar, al ocultarse la cámara y al guardar la nota (A-03, A-09) se prueba en `CameraViewModelTest` sin UI; el tipo `RailPopover?` hace imposible tener dos selectores abiertos (A-12). Coste: tras una muerte de proceso la hoja no se reabre sola (aceptable).

### D-03: Selector dibujado en la misma jerarquía, no en una ventana, con el bloque inferior por encima del velo

- **Elegido:** el selector es un composable dentro del `Box` de la cámara, anclado por geometría fija (caja de layout de 48 dp por botón de 44 dp, `spacedBy(6.dp)`, columna a 10 dp del borde y 70 dp bajo el inset: 12 / 72 / 10 visuales) con un velo `fillMaxSize` que consume el toque. Orden Z fijo: dentro de `CameraAidRail`, columna → velo → selector; en `CameraScreen`, `CameraTopBar` → `CameraAidRail` → `CameraControls`. Así el velo cubre la imagen, la píldora, Ajustes y los cinco botones (RF-018), pero no el bloque inferior, que se compone después y sigue operativo (RF-024, A-05).
- **Descartado:** `Popup`/`DropdownMenu` de Compose (ventana aparte): complican el giro con `rotateWithBounds`, el tema forzado a oscuro y el orden Z sobre la vista previa; `Modifier.onGloballyPositioned` para medir el botón (innecesario con geometría fija); velo que también cubre el bloque inferior (anulaba el disparador, parte «NO cambia»).
- **Motivo:** cumple RF-018, RF-021 y RF-024 con menos piezas y sin recrear nada; el cierre del selector al disparar ya vive en `onCaptureClicked` (A-09), así que no hace falta ninguna lógica extra para el disparador.

### D-04: Un solo botón translúcido en toda la cámara

- **Elegido:** todos los botones redondos de la cámara (Ajustes, carril y cambio de cámara) usan `GeoNoteCamOverlayButton` de la 019; el de cambio de cámara mantiene 48 dp (A-14) y `GeoNoteCamCircleIconButton.kt` se borra en T08 al quedar sin usos (su único usuario era `CameraControls.kt`).
- **Descartado:** conservar `GeoNoteCamCircleIconButton` en el bloque inferior o dejar el archivo sin usos en `:core:designsystem` (código muerto que `lintDebug` no detecta).
- **Motivo:** el bloque inferior no cambia de aspecto ni de geometría, y la 019 (A-07 y D-05) marca el botón antiguo como sustituido y retirado por la 020; así no conviven dos componentes iguales.

### D-05: Una sola animación de giro en la pantalla

- **Elegido:** `CameraScreen` calcula `animateFloatAsState(controlsRotationDegrees, tween(300))` y la pasa a `CameraTopBar`, `CameraAidRail` y `CameraControls`.
- **Descartado:** repetir la animación en cada componente (hoy la tiene `CameraControls`; la columna superior usaba el valor crudo).
- **Motivo:** todos los controles giran a la vez y con la misma curva (RF-020, RNF-003).

### D-06: Aviso de recorte como segunda línea del selector

- **Elegido:** bajo `GeoNoteCamPopoverRow`, una línea con la misma superficie y borde, visible solo con `isCropAspectRatio`.
- **Descartado:** aviso permanente junto al botón del carril (ocupa la imagen, contra HU-01) o un snackbar al elegir (ruido en cada cambio).
- **Motivo:** decisión del propietario (A-02): el aviso vive dentro del selector.

### D-07: Campo de nota reiniciado al cambiar de perfil

- **Elegido:** `rememberSaveable(inputs = arrayOf(activeProfileId)) { mutableStateOf(currentNote) }`.
- **Descartado:** conservar el texto escrito al cambiar de perfil (mezclaría la nota de un perfil con otro).
- **Motivo:** RF-006 y A-03: el campo muestra la nota del perfil elegido; el texto sin guardar se descarta.

### D-08: Borde de acento del botón de relación con el estado `expanded` de la 019

- **Elegido:** con el selector abierto, el botón de relación recibe `expanded = railState.isAspectRatioPickerOpen` (y `active = false`): el estado «selector abierto» del botón sobre imagen de la 019 (RF-007 y A-16 de la 019) dibuja dentro del propio botón el borde de 1 dp de acento sobre el fondo translúcido, sin dibujo propio de la 020.
- **Descartado:** dibujar el anillo a mano con `Modifier.drawWithContent { drawContent(); drawCircle(colors.accent, radius = 22.dp, style = Stroke(1.dp)) }` sobre la caja de 48 dp (primera versión de este plan, redactada contra un contrato de la 019 sin `expanded`: repetía lo que la 019 ya hace y dependía de su geometría interna); `Modifier.border(1.dp, accent, CircleShape)` en el `modifier` (se dibuja en la caja de 48 dp, 2 dp fuera del círculo, y deja el borde `overlayOutline` del botón debajo: anillo doble); pedir a la 019 un parámetro `borderColor` (innecesario: `expanded` ya está en su contrato).
- **Motivo:** RF-015 con el contrato final de la 019, cuya sección 5 define `expanded` y cuyo R-08 y nota cruzada de la sección 11 piden expresamente a la 020 retirar el borde manual; un solo anillo, como en el lienzo, sin acoplar la 020 al tamaño de layout del botón.

### D-09: Perfiles como filas con contador en la hoja de contexto

- **Elegido:** `GeoNoteCamListGroup` + `GeoNoteCamListRow` por perfil con el contador como resumen monoespaciado y la baldosa en acento con marca de verificación en el activo (A-04).
- **Descartado:** píldoras `GeoNoteCamChip` solo con el nombre (perdían el contador que hoy muestra `ProfileSwitcherSheet`); chips con «Obra Norte · #0037» en el texto (mezclan nombre y dato en un mismo estilo y crecen hasta desplazar).
- **Motivo:** no desaparece ningún dato de las hojas que se fusionan (parte «NO cambia»); el contador en IBM Plex Mono sigue el lenguaje visual (datos en mono) y el resumen de la fila de la 019 ya existe para eso.

### D-10: Píldora completa en horizontal

- **Elegido:** la píldora gira entera con `rotateWithBounds` y solo reduce su ancho máximo a 200 dp cuando `isSideways` (A-07).
- **Descartado:** reducirla al icono como hoy los chips (no está en el lienzo y oculta perfil y nota al girar); mostrar solo el nombre (sigue ocultando la nota).
- **Motivo:** el propietario valoró de la opción B que «funciona igual en horizontal»; 200 dp mantienen la píldora en el tercio superior de la pantalla vertical y lejos del bloque inferior.

## 8. Riesgos

| Riesgo | Impacto | Mitigación |
|--------|---------|------------|
| La 019 no está fusionada cuando empieza la fase 2 de la 020 | T04 a T07 y T14 no compilan | Orden fijado por el propietario (019 primero); la tabla de la sección 5 copia los contratos de la sección 5 del plan de la 019 (`rotationDegrees`, `expanded`, la sobrecarga de texto, `label`/`contentDescription`, `leadingIconTint`, `overlayPopover`, `overlayOutline`), de modo que cualquier desviación se detecta en la primera compilación de T04 |
| El carril (hasta 332 dp desde arriba, borde derecho) se superpone al deslizador de exposición cuando se toca cerca del borde derecho superior | Deslizador tapado parcialmente | El deslizador ya se dibuja a la izquierda del anillo cuando `indicator.xNormalized > 0.75f` (`sliderOnLeft` en `feature/camera/presentation/src/main/kotlin/com/oqaris/geonotecam/feature/camera/presentation/components/FocusExposureOverlay.kt`, implementación de la spec 013: el umbral no figura ni en la spec ni en el plan de la 013); se comprueba en T13 y, si molestara, bajar el umbral exigiría primero una enmienda a la spec 013 (anti-spec-drift) antes de tocar ese archivo; esta spec no lo modifica |
| Marca de agua configurada arriba a la derecha bajo el carril | Vista previa de la marca parcialmente tapada | Riesgo aceptado por el propietario (la vista previa de la marca no se mueve); el carril es translúcido; la foto guardada no se ve afectada |
| El bloque inferior queda por encima del velo (D-03): la miniatura, el cambio de cámara o el dial actúan con el selector abierto sin cerrarlo | El selector sigue abierto tras un gesto del bloque inferior | Comportamiento especificado (RF-024, A-05): el disparador lo cierra por `onCaptureClicked`, abrir la galería lo cierra por `onScreenHidden`, y el resto lo deja abierto hasta tocar fuera, elegir o «Atrás»; T13 lo comprueba |
| Selector girado 90° (≈ 250 dp de alto) en un teléfono bajo | Sale por el borde superior | Anclado al centro del botón «4:3» (caja de 48 dp a 124 dp del inset: centro a ≈ 148 dp), se extiende ±125 dp: cabe; `wrapContentSize(unbounded)` evita el recorte; se verifica en el moto g84 y el S24 Ultra en T13 |
| `lintDebug` avisa de recursos sin uso tras retirar los chips | Aviso en CI | `camera_chip_note` y `camera_chip_profile_desc` se retiran en T15 en la misma tarea que borra `CameraTopChips.kt`; las claves heredadas sin uso ya existían y no son de esta spec |
| Con 24 requisitos y pruebas al final, una regresión en el ViewModel se detecta tarde | Retrabajo en la fase 3 | Los intents existentes no cambian de firma, así que las 61 pruebas actuales se pueden ejecutar tras T02 y tras T15 como red de seguridad aunque no sean el «Hecho cuando»; T11 enumera las pruebas nuevas por escenario |

## 9. Estrategia de pruebas

Excepción del propietario (A-01): las pruebas unitarias se escriben en la última fase, «Pruebas y cierre», no en cada tarea. Las tareas de implementación se cierran con la compilación del módulo y `ktlintCheck`.

- **Unitarias (JVM, fase 3):** `rail/CameraRailStateTest` (reglas de activo por ayuda, incluido el nivel con preferencia activada sin sensor; relación expuesta; selector abierto) y `CameraViewModelTest` (abrir/cerrar selector con analítica, cierre al elegir con éxito y con rechazo de la cámara, al capturar y al ocultarse, hoja abierta/cerrada, estado del carril tras cada intent, nivel sin sensor, fallo de flash). Comando: `./gradlew :feature:camera:presentation:testDebugUnitTest`. Las 61 pruebas existentes deben seguir en verde sin cambios de aserción (los intents no cambian de firma); tras T02 se comprueba que compilan con `./gradlew :feature:camera:presentation:compileDebugUnitTestKotlin`.
- **Integración:** suite completa `./gradlew testDebugUnitTest ktlintCheck lintDebug assembleDevGmsDebug assembleDevHmsDebug` y `python .agents/skills/sdd-workflow/scripts/validate.py --feature 020`.
- **En dispositivo (T13):** moto g84 (GMS) y Galaxy S24 Ultra (GMS), en vertical y horizontal: pila de controles (RF-001/002/003), píldora y hoja (RF-004 a RF-007), Ajustes (RF-008), carril y estados (RF-009, RF-010, RF-012, RF-014), selector (RF-015 a RF-018 y RF-024), giro (RF-020/021), TalkBack y límites táctiles (RNF-001), contraste sobre una imagen blanca en los dos estados (RNF-002), sin reinicio del preview (RNF-003). RF-011, RF-013 y RF-019 no se pueden provocar en estos teléfonos (tienen sensor y la cámara no rechaza cambios): quedan cubiertos solo por las pruebas JVM con los fakes. Resultado registrado en `docs/plan-2.0/implementation-notes.md`.
- **De extremo a extremo:** no aplica (F-43, rechazada para 2.0).

## 10. Cumplimiento de la constitución

| Principio | Cómo lo cumple este plan |
|-----------|--------------------------|
| P1 | Cambia `:feature:camera:presentation` y, en `:core:designsystem`, solo la retirada de `GeoNoteCamCircleIconButton.kt` al quedar sin usos (A-07 de la 019); dominio, puertos, `:core:camera` y DataStore intactos; `CameraRailState` es Kotlin puro y el ViewModel sigue hablando solo con casos de uso y puertos |
| P2 | Spec, plan y tareas (puertas 1 y 2) antes de tocar código; la opción A descartada queda fuera de alcance |
| P3 | Excepción del propietario para esta spec (A-01): las pruebas existen (`CameraRailStateTest`, ampliación de `CameraViewModelTest`) pero se escriben en la última fase; cada tarea de la fase 3 cierra con evidencia de `testDebugUnitTest` |
| P4 | Fallos de flash y de relación siguen pasando por `CrashReporter.recordException` y mensajes al usuario (RF-013, RF-019); sin I/O nuevo ni trabajo en el hilo principal (el selector y la hoja son estado en memoria) |
| P5 | Nueve claves nuevas en ES y EN; ningún literal de interfaz en Compose: el separador «·» (`camera_context_pill_separator`) y el formato del contador (`camera_profile_counter`) son recursos; el formato numérico del zoom ya existente no cambia |
| P6 | Sin cambios en Koin: `viewModelOf(::CameraViewModel)` y `singleOf(::VolumeShutterDispatcher)` siguen igual |
| P7 | Giro por sensor con transformaciones Compose (`rotate`, `rotateWithBounds`) sin recrear la Activity ni re-vincular CameraX; el velo y el selector viven fuera de `CameraViewfinder`; la marca en vivo no cambia |
| P8 | Sin dependencias nuevas; `BackHandler` viene de `activity-compose`, ya declarado |
| P9 | Commits `feat(camera)`, `refactor(camera)` y `test(camera)` según git-conventions |
| P10 | `aspect_ratio_picker_opened` como extensión tipada en `telemetry/CameraAnalytics.kt` con constantes privadas; los eventos existentes se conservan (RF-023); `screen_view` de la cámara no cambia |

## 11. Auditoría de consistencia

**Resultado:** APROBADA
**Fecha:** 2026-10-26

Auditoría cruzada de `docs/constitution.md`, `spec.md` y este plan hecha con dos revisiones independientes (fidelidad al lienzo y a las decisiones del propietario; auditoría de cobertura, alcance, constitución, stack y reutilización) y `validate.py --feature 020` (0 errores, 0 avisos). La primera auditoría se rechazó por un bloqueante (H-01); corregido junto con los hallazgos menores, no queda ninguno abierto. Después, la revisión de coherencia entre las specs 019 a 022 (2026-10-26, ya con los contratos finales de la 019) añadió cinco hallazgos (H-20 a H-24), uno bloqueante (H-20: la 020 dibujaba a mano el borde de acento que la 019 ya resuelve con `expanded`); los cinco quedan corregidos en este plan y en tasks.md, sin renumerar nada, y `validate.py --feature 020` sigue en 0 errores. El estado de los tres artefactos sigue en Borrador: solo el propietario aprueba.

| Comprobación | Resultado | Observaciones |
|--------------|-----------|---------------|
| Cada requisito de spec.md tiene diseño y prueba | Sí | 24 RF, 3 RNF y 14 casos límite con fila en la sección 4 y tarea; RF-011, RF-013 y RF-019 se demuestran solo con pruebas JVM (no se pueden provocar en los teléfonos de T13, sección 9) |
| Nada del plan excede el alcance de spec.md | Sí | Solo la opción B; la parte baja, EV, enfoque, nivel, cuenta atrás, marca en vivo, permisos y volumen no cambian; el cambio de pieza del botón de cambio de cámara queda registrado en spec.md (A-14) |
| Ningún principio de la constitución se incumple | Sí | P3 con la excepción del propietario (A-01); P5 sin literales tras pasar «·» y el formato del contador a recursos (H-07) |
| El stack usado está autorizado | Sí | Sin dependencias nuevas; `BackHandler` de `activity-compose` ya declarado |
| Se reutiliza lo existente; no hay abstracciones duplicadas | Sí | Intents, fakes, `rotateWithBounds`, `GeoNoteCamBottomSheet` y los componentes de la 019 con sus firmas finales (`expanded` y la sobrecarga de texto en lugar del anillo y el texto que la 020 dibujaba por su cuenta, H-20 y H-21); `GeoNoteCamCircleIconButton` se retira al quedar sin usos (H-17) |
| Cada caso límite y cada RNF tiene respuesta | Sí | Casos límite en la sección 3 (velo, hoja, giro) y en los riesgos; RNF-002 calculado para los dos estados del botón |

Hallazgos de la auditoría y su resolución:

| ID | Hallazgo | Resolución |
|----|----------|------------|
| H-01 (bloqueante) | T03 retiraba `camera_chip_note` y `camera_chip_profile_desc`, que `CameraTopChips.kt` usa hasta que se borra: la fase 1 no compilaba | T03 solo añade las claves nuevas; la retirada va en T15 con el borrado de `CameraTopChips.kt` (sección 3, «Strings») |
| H-02 | Geometría del carril con cajas de 44 dp y `spacedBy(10.dp)`, contra el layout de 48 dp de la 019 | `spacedBy(6.dp)`, padding final 10 / superior 70 (12 / 72 visuales), selector en `Box(48.dp)` a 124 / 66 dp (sección 3, D-03, T07, T14) |
| H-03 | Parámetros distintos de los contratos de la 019 (`Modifier.rotate`, `label = stringResource(…)`, `labelLarge`, «surface al 96 %», sin `leadingIconTint`) | Firmas finales copiadas en la sección 5; `rotationDegrees`, etiquetas resueltas en composición con `contentDescription`, `GeoNoteCamTextStyles.control` (sustituido después por la sobrecarga de texto, H-21), `overlayPopover`, `leadingIconTint = accent` (secciones 2, 3 y 5; T04, T06, T07) |
| H-04 | A-04 retiraba el contador de perfil de la hoja sin pedirlo el propietario | La hoja conserva el contador como resumen de cada fila (RF-005, A-04, D-09, `camera_profile_counter`, T05) |
| H-05 | A-05 hacía que el velo tragara el toque del disparador (parte «NO cambia») | El bloque inferior se compone por encima del velo: RF-018 reescrito, RF-024 nuevo, A-05 revisada, D-03 y riesgo actualizados (T02, T11, T13, T15) |
| H-06 | A-07 reducía la píldora a su icono en horizontal, sin apoyo en el lienzo | La píldora gira completa con ancho máximo de 200 dp (RF-020, A-07, D-10, T04, T13) |
| H-07 | Literal «·» en un composable | `camera_context_pill_separator` y `camera_profile_counter` como recursos: 9 claves (sección 5, P5, T03) |
| H-08 | Descripción del nivel elegida con la preferencia, no con el estado real del botón | Descripción desde `CameraRailState.isLevelActive` (secciones 2, 3 y 4; RF-011 con escenario ampliado; T07, T10) |
| H-09 | Sustitución de 012 RF-001 y RF-005 sin trazabilidad | Nota en spec.md §1 y en A-02/A-10; la nota al pie en la 012 queda pendiente (fuera de esta carpeta) |
| H-10 | `OutlinedTextField` de Material 3 sin registrar como excepción a «controles propios» | A-13 en spec.md y colores/forma de tokens en la sección 3 (T05) |
| H-11 | Requisitos de T13 incompletos frente a su «Hecho cuando» y la sección 4 | T13 cita RF-005, RF-007, RF-010, RF-016 y RF-024; RF-011, RF-013 y RF-019 se excluyen de dispositivo con motivo (sección 9) |
| H-12 | Borde de acento con `Modifier.border` en la caja de 48 dp: anillo doble | Primero, anillo dibujado por la 020 sobre el círculo de 44 dp; tras la revisión cruzada, estado `expanded` del botón de la 019 (A-16 de la 019) sin dibujo propio (D-08, T14, H-20) |
| H-13 | `overlayControl`/`overlayPopover` ausentes de la sección 2 | Añadidos a la fila de tokens |
| H-14 | T02 afirmaba que las pruebas compilan con `compileDebugKotlin` | `./gradlew :feature:camera:presentation:compileDebugUnitTestKotlin` en T02 y en la sección 9 |
| H-15 | T07 y T08 superaban los 30 minutos | Divididas en T07 + T14 (carril / velo y selector) y T08 + T15 (bloque inferior / montaje y borrados), con los siguientes números libres |
| H-16 | Nombres de pruebas que no correspondían al comportamiento (`ratioLabel_matchesAppliedRatio`, una prueba para RF-016 y RF-019) | `aspectRatio_followsUiState`; `aspectRatioSelected_closesPopoverAndApplies` y `aspectRatioSelected_whenCameraRejects_closesPopoverAndKeepsPrevious` (sección 4, T10, T11) |
| H-17 | `GeoNoteCamCircleIconButton.kt` quedaba sin usos y sin borrar; P1 decía que solo cambia la cámara | Se borra en T08 (árbol de archivos, D-04, P1); A-14 en spec.md |
| H-18 | Orden Z del velo sin fijar | Columna → velo → selector dentro de `CameraAidRail`; `CameraTopBar` → `CameraAidRail` → `CameraControls` en `CameraScreen` (sección 3, D-03, T14, T15) |
| H-19 | Riesgo «la 019 cambia el nombre de algún parámetro» ya sin sentido con los contratos escritos | Sustituido por «la 019 no está fusionada» con los contratos copiados |
| H-20 (bloqueante, revisión cruzada) | La 020 dibujaba a mano el borde de acento del botón de relación (`drawWithContent`) contra un contrato anterior de la 019 sin `expanded`; la 019 final define ese estado en RF-007/A-16 y en su sección 5, y pide en R-08 retirar el borde manual | El botón de relación pasa `expanded = railState.isAspectRatioPickerOpen` y `active = false`; D-08 reescrita; riesgo del anillo retirado de la sección 8; `expanded` en la firma copiada (sección 5), en RF-015 (sección 4) y en T14 |
| H-21 (revisión cruzada) | El texto «4:3» iba por el slot `content` con `GeoNoteCamTextStyles.control` (13 sp), ignorando la sobrecarga de texto de la 019 (12 sp → 10 sp, D-14) creada para ese botón | Sobrecarga de texto `GeoNoteCamOverlayButton(text = …)` en las secciones 3, 4 (RF-014, RNF-002) y 5 y en T07; `GeoNoteCamTextStyles.control` deja de usarse en la 020 |
| H-22 (revisión cruzada) | La fila «Navegación» de la sección 2 citaba `SettingsRoute()`, destino que la 021 retira (`SettingsGraphRoute` en su T17) | Fila neutral: `CameraScreen` llama a `onNavigateToSettings` y el destino lo fija `GeoNoteCamNavHost`; esta spec no toca `app/navigation` |
| H-23 (revisión cruzada) | La línea de aviso de recorte usaba `outlineStrong`, que la 019 reserva al pulgar apagado y al chip discontinuo (A-14, D-12 de la 019) | `GeoNoteCamTheme.colors.overlayOutline` en las secciones 2, 3 (`AspectRatioPopover`), 4 (RNF-002) y 5 y en T06 |
| H-24 (revisión cruzada) | El riesgo del deslizador de exposición citaba el umbral 0,75 como requisito de la spec 013, pero vive en `FocusExposureOverlay.kt` | Fuente real citada; bajar el umbral exigiría una enmienda a la 013 antes de tocar ese archivo (sección 8) |

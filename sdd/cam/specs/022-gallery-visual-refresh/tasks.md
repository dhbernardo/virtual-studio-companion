# Tareas 022: Galería y visor: refresco visual

> **Estado:** Aprobado
> **Plan:** [plan.md](plan.md) · **Especificación:** [spec.md](spec.md)

Pruebas al final por decisión del propietario (A-01): las tareas de las fases 1 y 2 se cierran con la compilación del módulo y el linter, y la fase 3 escribe y ejecuta las pruebas, la suite completa y la comprobación en dispositivo. Requiere la spec 019 implementada (`./gradlew :core:designsystem:compileDebugKotlin` en verde con `GeoNoteCamScreenHeader`, `GeoNoteCamOverlayButton`, `GeoNoteCamPrimaryButton` y `GeoNoteCamSecondaryButton`; `MaterialTheme.typography.titleMedium` sigue siendo el estilo de título de diálogo y hoja, 019 requisito 14 de la 019).

## Fase 1: Galería (estado, cabecera, rejilla y cabeceras de día)

- [x] **T01** Añadir el modo selección explícito al estado y al ViewModel de la galería
  - Requisitos: RF-002, RF-003, RF-004
  - Archivos: `feature/gallery/presentation/src/main/kotlin/com/oqaris/geonotecam/feature/gallery/presentation/GalleryUiState.kt`, `feature/gallery/presentation/src/main/kotlin/com/oqaris/geonotecam/feature/gallery/presentation/GalleryViewModel.kt`
  - Hecho cuando: `./gradlew :feature:gallery:presentation:compileDebugKotlin` y `./gradlew ktlintCheck` terminan sin errores con `isSelecting`, `hasSelection`, `canSelect`, `onStartSelection()` (enciende el modo con la selección vacía), `isSelecting = selected.isNotEmpty()` recalculado en cada escritura de `selected` (la pulsación larga lo enciende; desmarcar la última foto, `onClearSelection`, compartir y eliminar lo apagan, como hoy) y `onDeleteSelected` guardado por `hasSelection` (D-01).

- [x] **T02** Sustituir la barra superior de la galería por la cabecera propia en modo normal
  - Requisitos: RF-001, RF-002
  - Archivos: `feature/gallery/presentation/src/main/kotlin/com/oqaris/geonotecam/feature/gallery/presentation/GalleryScreen.kt`, `feature/gallery/presentation/src/main/res/values/strings.xml`, `feature/gallery/presentation/src/main/res/values-en/strings.xml`
  - Hecho cuando: `./gradlew :feature:gallery:presentation:compileDebugKotlin` y `./gradlew ktlintCheck` terminan sin errores con `GeoNoteCamScreenHeader` (acciones como `ScreenHeaderAction`, sin relleno propio) y la clave `gallery_btn_select` («Seleccionar fotos» / «Select photos»); en el dispositivo la galería muestra el botón redondo de volver, «Galería» a 28 sp y las acciones redondas «Estampar foto existente» (con el remoto activo) y «Seleccionar fotos», y con la galería vacía no aparece «Seleccionar fotos».

- [x] **T03** Componer la cabecera del modo selección con «Cancelar selección», Compartir y Eliminar
  - Requisitos: RF-003, RF-004
  - Archivos: `feature/gallery/presentation/src/main/kotlin/com/oqaris/geonotecam/feature/gallery/presentation/GalleryScreen.kt`, `feature/gallery/presentation/src/main/res/values/strings.xml`, `feature/gallery/presentation/src/main/res/values-en/strings.xml`
  - Hecho cuando: `./gradlew :feature:gallery:presentation:compileDebugKotlin` y `./gradlew ktlintCheck` terminan sin errores con `backIcon = Icons.Default.Close`, `backContentDescription = gallery_btn_close_selection`, las acciones con `enabled = hasSelection` y la clave `gallery_select_prompt` (ES/EN); en el dispositivo, tocar «Seleccionar fotos» muestra «Selecciona fotos» con Compartir y Eliminar deshabilitados, marcar 3 fotos muestra «3 seleccionadas» con ambas habilitadas, desmarcarlas todas vuelve a la cabecera normal (como hoy) y «Cancelar selección» también.

- [x] **T04** Restilar la rejilla (margen y separación de 5 dp) y la miniatura (esquinas de 8 dp y borde de acento)
  - Requisitos: RF-004, RF-006
  - Archivos: `feature/gallery/presentation/src/main/kotlin/com/oqaris/geonotecam/feature/gallery/presentation/GalleryScreen.kt`, `feature/gallery/presentation/src/main/kotlin/com/oqaris/geonotecam/feature/gallery/presentation/components/GalleryThumbnail.kt`
  - Hecho cuando: `./gradlew :feature:gallery:presentation:compileDebugKotlin` y `./gradlew ktlintCheck` terminan sin errores conservando `GridCells.Adaptive(minSize = 104.dp)` y con `spacedBy(5.dp)`, 16 dp de margen lateral y `clip(GeoNoteCamShapeTokens.chip)` sin tocar `loadThumbnail` ni `ThumbnailCache`; en el dispositivo en vertical se ven tres columnas de miniaturas con esquinas redondeadas y 5 dp entre ellas, en horizontal más columnas del mismo tamaño, y la foto marcada lleva borde de acento con marca de verificación.

- [x] **T05** Extraer la etiqueta de día a una función pura
  - Requisitos: RF-005
  - Archivos: `feature/gallery/presentation/src/main/kotlin/com/oqaris/geonotecam/feature/gallery/presentation/GalleryDayLabel.kt`, `feature/gallery/presentation/src/main/kotlin/com/oqaris/geonotecam/feature/gallery/presentation/GalleryScreen.kt`
  - Hecho cuando: `./gradlew :feature:gallery:presentation:compileDebugKotlin` y `./gradlew ktlintCheck` terminan sin errores con `GalleryDayLabel.of(date, today)` (`Today`, `Yesterday`, `Date(date, showYear)`) y sin el antiguo `dayLabel(date: LocalDate)`: la cabecera de día de `GalleryScreen.kt` recibe un `GalleryDayLabel` y solo lo traduce con los textos y el formato actuales (T16 la sustituye por `GalleryDayHeader`); en el dispositivo la galería se ve como hoy.

- [x] **T06** Restilar el estado vacío con el botón principal propio y el título en proporción de diálogo
  - Requisitos: RF-007, RF-011
  - Archivos: `feature/gallery/presentation/src/main/kotlin/com/oqaris/geonotecam/feature/gallery/presentation/GalleryScreen.kt`
  - Hecho cuando: `./gradlew :feature:gallery:presentation:compileDebugKotlin` y `./gradlew ktlintCheck` terminan sin errores sin ningún `androidx.compose.material3.Button` en `GalleryScreen.kt` y con el título `gallery_empty_title` en `MaterialTheme.typography.titleMedium` (RF-011, A-11); en el dispositivo la galería vacía muestra «Aún no hay fotos» a 17 sp bajo la cabecera «Galería» de 28 sp, con el botón principal «Ir a la cámara», que vuelve a la cámara.

- [x] **T16** Crear la cabecera de día con recuento en plural (tras T05)
  - Requisitos: RF-005
  - Archivos: `feature/gallery/presentation/src/main/kotlin/com/oqaris/geonotecam/feature/gallery/presentation/components/GalleryDayHeader.kt`, `feature/gallery/presentation/src/main/kotlin/com/oqaris/geonotecam/feature/gallery/presentation/GalleryScreen.kt`, `feature/gallery/presentation/src/main/res/values/strings.xml`, `feature/gallery/presentation/src/main/res/values-en/strings.xml`
  - Hecho cuando: `./gradlew :feature:gallery:presentation:compileDebugKotlin` y `./gradlew ktlintCheck` terminan sin errores con `GalleryDayHeader` (nombre del día en `titleSmall` con `FontWeight.Bold`; `Date` sin año con `DateFormat.getBestDateTimePattern(locale, "MMMMd")` y con año con `FormatStyle.LONG`) compuesto desde `GalleryGrid` en lugar de la traducción provisional de T05, y con el `plurals` `gallery_day_photo_count` (ES con `one`/`many`/`other`, EN con `one`/`other`); en el dispositivo cada día muestra «Hoy», «Ayer», «23 de octubre» (sin año) o «15 de marzo de 2025» (otro año) seguido de «N fotos» («1 foto» en singular), en español e inglés.

## Fase 2: Visor y «Estampar foto»

- [x] **T07** Crear la barra del visor con botones translúcidos redondos y el nombre de archivo
  - Requisitos: RF-008, RF-009
  - Archivos: `feature/gallery/presentation/src/main/kotlin/com/oqaris/geonotecam/feature/gallery/presentation/components/PhotoViewerTopBar.kt`, `feature/gallery/presentation/src/main/kotlin/com/oqaris/geonotecam/feature/gallery/presentation/PhotoPreviewScreen.kt`
  - Hecho cuando: `./gradlew :feature:gallery:presentation:compileDebugKotlin` y `./gradlew ktlintCheck` terminan sin errores con `PhotoViewerTopBar` (cinco `GeoNoteCamOverlayButton`, relleno lateral de 12 dp, `spacedBy(4.dp)`, título en `GeoNoteCamTextStyles.data` con `weight(1f)`, `maxLines = 1` y `TextOverflow.Ellipsis`: 76 dp para el nombre en un teléfono de 360 dp) y sin `GeoNoteCamTopAppBar` ni `IconButton` en `PhotoPreviewScreen.kt`; en el dispositivo el visor muestra el nombre de archivo entre el botón de volver y las cuatro acciones, los cinco botones siguen funcionando (galería, compartir, ficha, eliminar) y un nombre largo se recorta con puntos suspensivos sin mover los botones.

- [x] **T08** [P] Restilar «Estampar foto» con los botones principal y secundario propios
  - Requisitos: RF-007, RF-010
  - Archivos: `feature/gallery/presentation/src/main/kotlin/com/oqaris/geonotecam/feature/gallery/presentation/ImportPhotoScreen.kt`
  - Hecho cuando: `./gradlew :feature:gallery:presentation:compileDebugKotlin` y `./gradlew ktlintCheck` terminan sin errores con `GeoNoteCamPrimaryButton` («Guardar copia», `enabled = canSave`) y `GeoNoteCamSecondaryButton` («Volver» del error), sin `androidx.compose.material3.Button` en el archivo y conservando `GeoNoteCamTopAppBar` (A-10); en el dispositivo la confirmación muestra su barra superior de hoy, el selector de origen con el aspecto nuevo y «Guardar copia» como botón principal, en vertical y en horizontal.

- [x] **T09** [P] Restilar la ficha con dos botones secundarios apilados, sus iconos y el título en proporción de hoja
  - Requisitos: RF-007, RF-011
  - Archivos: `feature/gallery/presentation/src/main/kotlin/com/oqaris/geonotecam/feature/gallery/presentation/components/PhotoDetailsBottomSheet.kt`
  - Hecho cuando: `./gradlew :feature:gallery:presentation:compileDebugKotlin` y `./gradlew ktlintCheck` terminan sin errores sin ningún `OutlinedButton` en el archivo y con dos `GeoNoteCamSecondaryButton` a ancho completo en una `Column` con 8 dp de separación, con sus iconos (`leadingIcon = Icons.Default.Map` e `Icons.Default.ContentCopy`) y mostrados solo con latitud y longitud, y con el título `gallery_details_title` en `MaterialTheme.typography.titleMedium` sin `fontWeight` explícito (regla de hoja de la 019 (requisito 14); RF-011, A-04); en el dispositivo la ficha abre con «Ficha Técnica» a 17 sp en una línea, «Abrir en mapa» abre el mapa y «Copiar coordenadas» copia y confirma, con icono y texto completos en español e inglés.

- [x] **T17** [P] Fijar el título del diálogo de compartir en la proporción de diálogo
  - Requisitos: RF-011
  - Archivos: `feature/gallery/presentation/src/main/kotlin/com/oqaris/geonotecam/feature/gallery/presentation/components/ShareOptionsDialog.kt`
  - Hecho cuando: `./gradlew :feature:gallery:presentation:compileDebugKotlin` y `./gradlew ktlintCheck` terminan sin errores con el `Text` del `title` del `AlertDialog` en `MaterialTheme.typography.titleMedium` y sin ningún otro cambio en el archivo (mismo `GeoNoteCamSwitchRow`, mismos textos y botones; A-07, A-11, D-08); en el dispositivo, con 2 fotos marcadas, Compartir abre el diálogo con «2 fotos» a 17 sp y el interruptor «Quitar ubicación» debajo, y con 1 foto el título es «Compartir».

## Fase 3: Pruebas y cierre

- [x] **T10** Escribir `GalleryDayLabelTest` para la etiqueta de día pura
  - Requisitos: RF-005
  - Archivos: `feature/gallery/presentation/src/test/kotlin/com/oqaris/geonotecam/feature/gallery/presentation/GalleryDayLabelTest.kt`
  - Hecho cuando: `./gradlew :feature:gallery:presentation:testDebugUnitTest --tests "*GalleryDayLabelTest"` pasa con `today_isToday` y `yesterday_isYesterday` (escenario «hoy y ayer»), `olderDateSameYear_isDateWithoutYear` (escenario «día anterior a ayer»: `Date` con `showYear = false`), `otherYear_isDateWithYear` (escenario «foto de otro año»: `showYear = true`), `yearBoundary_dec31IsYesterdayOfJan1` (escenario «cambio de año») y `futureDate_isDate` (caso límite del reloj mal ajustado).

- [x] **T11** [P] Añadir a `GalleryViewModelTest` los casos del modo selección y mantener en verde los existentes
  - Requisitos: RF-001, RF-002, RF-003, RF-004, RNF-004
  - Archivos: `feature/gallery/presentation/src/test/kotlin/com/oqaris/geonotecam/feature/gallery/presentation/GalleryViewModelTest.kt`
  - Hecho cuando: `./gradlew :feature:gallery:presentation:testDebugUnitTest --tests "*GalleryViewModelTest"` pasa con los casos nuevos `selectAction_entersSelectionWithoutPhotos` (escenario «entrar desde la cabecera»: `isSelectionMode` verdadero, `hasSelection` falso, un toque marca en vez de abrir, y `storage.listCallCount` sigue en 1 tras `onStartSelection()`, marcar dos fotos, desmarcar una y `onScreenResumed()`, RNF-004), `deselectingLastPhoto_exitsSelectionMode` (escenario «desmarcar la última foto vuelve a la cabecera normal»: tras la pulsación larga y el toque sobre la misma foto, `isSelectionMode` falso y un toque abre la foto) y `clearSelection_exitsSelectionMode` (escenario «salir con Cancelar selección»); con los existentes ampliados `empty_isExposed` (gana `assertFalse(uiState.canSelect)`, RF-002) y `selection_shareAndDelete` (gana `assertTrue(uiState.hasSelection)` tras marcar las dos fotos, RF-004, y sigue comprobando que el modo termina al compartir y al eliminar); y con los otros 6 sin modificar, en particular `importAction_followsRemoteFlag` (acción «Estampar foto existente» según el remoto, RF-001).

- [x] **T12** [P] Comprobar en verde `PhotoPreviewViewModelTest` tras el cambio de barra del visor
  - Requisitos: RF-007, RF-008, RF-009
  - Archivos: `feature/gallery/presentation/src/test/kotlin/com/oqaris/geonotecam/feature/gallery/presentation/PhotoPreviewViewModelTest.kt`
  - Hecho cuando: `./gradlew :feature:gallery:presentation:testDebugUnitTest --tests "*PhotoPreviewViewModelTest"` pasa con sus 9 pruebas sin modificar, en particular `init_tracksScreenView` y `loadPhoto_locatesIndexAndPages` (nombre de archivo en `details` para RF-008), `loadPhoto_sameRouteAgain_keepsSwipedPhoto` (giro sin perder la foto) y `copyCoordinates_emitsFormattedText` (acción de la ficha conservada, RF-007).

- [x] **T13** [P] Comprobar en verde `ImportPhotoViewModelTest` tras el restilado de «Estampar foto»
  - Requisitos: RF-007, RF-010
  - Archivos: `feature/gallery/presentation/src/test/kotlin/com/oqaris/geonotecam/feature/gallery/presentation/ImportPhotoViewModelTest.kt`
  - Hecho cuando: `./gradlew :feature:gallery:presentation:testDebugUnitTest --tests "*ImportPhotoViewModelTest"` pasa con sus 8 pruebas sin modificar, en particular `load_showsPreviewData` (`canSave` que habilita «Guardar copia», RF-007), `currentSource_usesNowAndLocation` (selector de origen conservado, RF-010) y `unreadableImage_showsError` (error con el botón secundario «Volver»).

- [x] **T14** Ejecutar la suite completa, el estilo, el lint y las compilaciones GMS y HMS
  - Requisitos: RF-001, RF-002, RF-003, RF-004, RF-005, RF-006, RF-007, RF-008, RF-009, RF-010, RF-011, RNF-001, RNF-004
  - Archivos: —
  - Hecho cuando: `./gradlew testDebugUnitTest ktlintCheck lintDebug assembleDevGmsDebug assembleDevHmsDebug` termina sin errores (incluido el `plurals` en español sin `MissingQuantity`) y `python .agents/skills/sdd-workflow/scripts/validate.py --feature 022` devuelve 0 errores.

- [x] **T15** Comprobar en dispositivo la galería, el visor y «Estampar foto» en vertical y horizontal
  - Requisitos: RF-001, RF-002, RF-003, RF-004, RF-005, RF-006, RF-007, RF-008, RF-009, RF-010, RF-011, RNF-002, RNF-003
  - Archivos: `docs/plan-2.0/implementation-notes.md` (evidencia de la validación)
  - Hecho cuando: en el moto g84 (Android 15) y en el Galaxy S24 Ultra (Android 16), en vertical y en horizontal y en tema claro y oscuro, se cumplen todos estos puntos y la evidencia queda anotada: (1) cabecera con botón redondo, «Galería» a 28 sp, «Estampar foto existente» solo con el remoto activo y «Seleccionar fotos» solo con fotos; (2) «Seleccionar fotos» → «Selecciona fotos» con Compartir y Eliminar deshabilitados, 3 marcadas → «3 seleccionadas» con borde de acento y marca, desmarcar todas vuelve a la cabecera normal (como hoy), «Cancelar selección» sale; (3) cabeceras «Hoy · N fotos», «Ayer · 1 foto», «23 de octubre» sin año y una foto de otro año con año, en ES y EN; (4) tres columnas con 5 dp y esquinas de 8 dp en vertical, más columnas del mismo tamaño en horizontal; (5) galería vacía con el botón principal «Ir a la cámara»; (6) visor con cinco botones redondos translúcidos y el nombre en tipografía de datos, nombre largo recortado sin mover botones (también en una ventana de 360 dp del emulador API 26); (7) ficha con los dos botones secundarios apilados, con sus iconos, funcionando en ES y EN; (8) «Estampar foto» con su barra superior actual, selector nuevo, «Guardar copia» principal y «Volver» secundario en el error; (9) sin sombras en ninguna superficie nueva y botones de al menos 44 dp con descripción de contenido (TalkBack anuncia «Foto X, seleccionada»); (10) títulos «Ficha Técnica», «Compartir» / «2 fotos» y «Aún no hay fotos» a 17 sp en seminegrita (no a 28 sp), en una línea en ES y EN y en dos líneas sin recorte con la fuente del sistema al 130 % (RF-011).

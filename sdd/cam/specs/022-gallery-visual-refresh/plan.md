# Plan técnico 022: Galería y visor: refresco visual

> **Estado:** Aprobado
> **Especificación:** [spec.md](spec.md) · **Constitución:** `docs/constitution.md`
> **Depende de:** especificación 019 (`GeoNoteCamScreenHeader`, `GeoNoteCamOverlayButton`, `GeoNoteCamPrimaryButton`/`GeoNoteCamSecondaryButton`; firmas en su plan §5; `GeoNoteCamSegmented` y `GeoNoteCamSwitchRow` restilados con la firma intacta; regla de título de diálogo y hoja de su requisito 14). Se implementa después de la 019; independiente de la 020 y la 021.

## 1. Resumen del enfoque

- **Solo presentación de la galería.** Todo el cambio vive en `:feature:gallery:presentation`; no se tocan `:feature:gallery:domain`, `:core:model`, la navegación (`app/`) ni la telemetría. Los ViewModels del visor y de importación no cambian; el de la galería gana un estado explícito de modo selección (`isSelecting`) y el intent `onStartSelection()` (RF-003, A-02); la selección termina como hoy (A-03).
- **Los componentes vienen de la 019.** La galería sustituye `GeoNoteCamTopAppBar` por `GeoNoteCamScreenHeader` (solo en la galería: «Estampar foto» conserva su barra, A-10), los `IconButton` del visor por `GeoNoteCamOverlayButton` dentro de una barra propia del módulo (`PhotoViewerTopBar`), y los `Button`/`OutlinedButton` de Material 3 por `GeoNoteCamPrimaryButton`/`GeoNoteCamSecondaryButton` (la ficha conserva sus iconos con `leadingIcon`). `GeoNoteCamSegmented` (selector de origen) y `GeoNoteCamSwitchRow` (diálogo de compartir) cambian de aspecto solos al restilarse en la 019: se llaman igual. Los tres títulos de la galería que la 019 deja fuera de su catálogo y que heredarían los 28 sp del token (`PhotoDetailsBottomSheet`, `ShareOptionsDialog` y `EmptyGallery`) se fijan aquí en `MaterialTheme.typography.titleMedium` (17 sp · 600), la regla de diálogo y hoja de la 019 (requisito 14), sin migrarlos al catálogo (RF-011, A-11, D-08).
- **Rejilla y cabeceras.** `GalleryGrid` conserva `GridCells.Adaptive(104.dp)` (ya lo usa hoy) y añade `Arrangement.spacedBy(5.dp)` y 16 dp de margen lateral (tres columnas en un teléfono en vertical y, como hoy, más en horizontal); `GalleryThumbnail` se recorta con `GeoNoteCamShapeTokens.chip` (8 dp) y marca la selección con un borde de 2 dp en `GeoNoteCamTheme.colors.accent`. La etiqueta del día se resuelve en una función pura nueva (`GalleryDayLabel.of`, que también decide si la fecha lleva año: sin año en el año en curso, A-08) y se pinta junto al recuento (`GallerySection.photos.size`) en `GalleryDayHeader`.
- **Pruebas al final (A-01).** `GalleryDayLabelTest` (nueva), tres casos nuevos y dos ampliados en `GalleryViewModelTest` y las clases existentes del visor e importación en verde se escriben y ejecutan en la última fase; la suite completa, el lint, las compilaciones GMS/HMS y la comprobación en dispositivo cierran la spec.

## 2. Componentes existentes a reutilizar

| Componente existente | Ubicación | Para qué se usa aquí |
|----------------------|-----------|----------------------|
| `GeoNoteCamScreenHeader`, `GeoNoteCamOverlayButton`, `GeoNoteCamPrimaryButton`, `GeoNoteCamSecondaryButton` (spec 019) | `core/designsystem/src/main/kotlin/com/oqaris/geonotecam/core/designsystem/component/` (los crea la 019; firmas en su `plan.md`) | Cabecera de la galería, barra del visor, botones del estado vacío, del error, de «Guardar copia» y de la ficha (con `leadingIcon`) |
| `GeoNoteCamTopAppBar` | `core/designsystem/src/main/kotlin/com/oqaris/geonotecam/core/designsystem/component/topbar/GeoNoteCamTopAppBar.kt` | Se conserva en `ImportPhotoScreen` (A-10); deja de usarse en `GalleryScreen` y `PhotoPreviewScreen` |
| `GeoNoteCamSegmented` | `core/designsystem/src/main/kotlin/com/oqaris/geonotecam/core/designsystem/component/segmented/GeoNoteCamSegmented.kt` | Selector de origen de `ImportPhotoScreen`; misma llamada, aspecto nuevo por la 019 (RF-010) |
| `GeoNoteCamSwitchRow` | `core/designsystem/src/main/kotlin/com/oqaris/geonotecam/core/designsystem/component/settings/GeoNoteCamSettingsRow.kt` | «Quitar ubicación» en `ShareOptionsDialog`; la llamada no se toca, usa `GeoNoteCamSwitch` por dentro desde la 019 (A-07); el diálogo solo fija su título (RF-011, T17) |
| `GeoNoteCamShapeTokens.chip` (8 dp) | `core/designsystem/src/main/kotlin/com/oqaris/geonotecam/core/designsystem/theme/Shape.kt` | Esquinas de las miniaturas (RF-006) |
| `GeoNoteCamTheme.colors` (`accent`, `onOverlay`) | `core/designsystem/src/main/kotlin/com/oqaris/geonotecam/core/designsystem/theme/Theme.kt`, `theme/Color.kt` | Borde de selección (RF-004); nombre de archivo del visor (RF-008) |
| `GeoNoteCamTextStyles.data` (IBM Plex Mono 14 sp) | `core/designsystem/src/main/kotlin/com/oqaris/geonotecam/core/designsystem/theme/Type.kt` | Nombre de archivo en la barra del visor (RF-008, A-06) |
| `MaterialTheme.typography.titleMedium` (Archivo SemiBold 17 sp) | `core/designsystem/src/main/kotlin/com/oqaris/geonotecam/core/designsystem/theme/Type.kt` | Título de la ficha, del diálogo de compartir y del estado vacío (RF-011): el estilo que la 019 fija para sus diálogos y hojas (requisito 14 de la 019, D-10), sin crear uno nuevo |
| `GeoNoteCamCameraTheme` | `core/designsystem/src/main/kotlin/com/oqaris/geonotecam/core/designsystem/theme/Theme.kt` | El visor sigue forzado a oscuro (RNF-003) |
| `GalleryGrouping` / `GallerySection` | `feature/gallery/domain/src/main/kotlin/com/oqaris/geonotecam/feature/gallery/domain/model/GalleryGrouping.kt` | Secciones por día; `photos.size` es el recuento (RF-005) sin tocar el dominio |
| Cargador de miniaturas (`ThumbnailCache`, `loadThumbnail`, `THUMBNAIL_MAX_PX`) | `feature/gallery/presentation/src/main/kotlin/com/oqaris/geonotecam/feature/gallery/presentation/components/GalleryThumbnail.kt` | Se conserva íntegro (RNF-001); solo cambia el dibujo de la miniatura |
| `ZoomableImage`, `PhotoDetailsBottomSheet`, `ShareOptionsDialog`, `DeleteConfirmDialog`, `Context.sharePhotos` | `feature/gallery/presentation/src/main/kotlin/com/oqaris/geonotecam/feature/gallery/presentation/components/` | Visor y diálogos sin cambios funcionales (la ficha cambia sus dos botones y fija su título en `titleMedium`, A-04; el diálogo de compartir solo fija su título, A-11; `DeleteConfirmDialog` ya usa `GeoNoteCamAlertDialog` y no se toca) |
| `GeoNoteCamAlertDialog`, `GeoNoteCamLoadingIndicator`, `WatermarkSpecOverlay`, `rememberLogoBitmap`, `rememberWatermarkLabels` | `core/designsystem/src/main/kotlin/com/oqaris/geonotecam/core/designsystem/component/` | Borrado múltiple, carga y vista previa de importación, sin cambios |
| `GalleryViewModel`, `PhotoPreviewViewModel`, `ImportPhotoViewModel` y sus `UiState`/eventos | `feature/gallery/presentation/src/main/kotlin/com/oqaris/geonotecam/feature/gallery/presentation/` | Intents y eventos existentes; solo `GalleryViewModel`/`GalleryUiState` cambian (modo selección) |
| Fakes y reglas de `:core:testing` (`FakePhotoStorageRepository`, `FakeAnalyticsTracker`, `FakeCrashReporter`, `FakeRemoteConfigRepository`, `FakeAppPreferencesRepository`, `MainDispatcherRule`) y Turbine | `core/testing/src/main/kotlin/com/oqaris/geonotecam/core/testing/` | Pruebas de ViewModel de la última fase |
| Textos existentes (`gallery_grid_title`, `gallery_btn_back`, `gallery_btn_close_selection`, `gallery_selected_count`, `gallery_btn_share`, `gallery_btn_delete`, `gallery_btn_open_grid`, `gallery_btn_details`, `gallery_title`, `gallery_today`, `gallery_yesterday`, `gallery_empty_*`, `import_action`, `import_title`, `import_btn_back`, `import_btn_save`, `gallery_details_open_map`, `gallery_details_copy_coordinates`) | `feature/gallery/presentation/src/main/res/values/strings.xml`, `values-en/strings.xml` | Se reutilizan tal cual; solo se añaden tres claves (sección 3) |
| Navegación (`GeoNoteCamNavHost`, `GeoNoteCamRoutes`) | `app/src/main/kotlin/com/oqaris/geonotecam/app/navigation/` | Sin cambios: las tres pantallas conservan sus parámetros y callbacks |

## 3. Diseño

```text
feature/gallery/presentation/src/main/kotlin/com/oqaris/geonotecam/feature/gallery/presentation/
├── GalleryScreen.kt                      (modificado) GeoNoteCamScreenHeader en ambos modos, rejilla de 3 columnas, cabeceras de día, estado vacío con GeoNoteCamPrimaryButton y título en titleMedium (RF-011)
├── GalleryUiState.kt                     (modificado) isSelecting, hasSelection, canSelect
├── GalleryViewModel.kt                   (modificado) onStartSelection; isSelecting recalculado en cada escritura de selected: sale al desmarcar la última foto, como hoy
├── GalleryDayLabel.kt                    (nuevo, Kotlin puro) Today | Yesterday | Date(date, showYear) y of(date, today)
├── PhotoPreviewScreen.kt                 (modificado) PhotoViewerTopBar en lugar de GeoNoteCamTopAppBar
├── ImportPhotoScreen.kt                  (modificado) GeoNoteCamPrimaryButton («Guardar copia»), GeoNoteCamSecondaryButton («Volver»); conserva GeoNoteCamTopAppBar (A-10)
└── components/
    ├── GalleryDayHeader.kt               (nuevo) nombre del día (15 sp · 700) + recuento en plural; fecha sin año en el año en curso
    ├── GalleryThumbnail.kt               (modificado) recorte 8 dp, borde de acento 2 dp y marca de verificación; cargador intacto
    ├── PhotoViewerTopBar.kt              (nuevo) fila de GeoNoteCamOverlayButton con el nombre de archivo en GeoNoteCamTextStyles.data
    ├── PhotoDetailsBottomSheet.kt        (modificado) dos GeoNoteCamSecondaryButton apilados, con leadingIcon, en lugar de OutlinedButton; título en titleMedium (RF-011)
    └── ShareOptionsDialog.kt             (modificado) título del AlertDialog en titleMedium (RF-011, A-11)
feature/gallery/presentation/src/main/res/values/strings.xml      (modificado) gallery_btn_select, gallery_select_prompt, plurals gallery_day_photo_count
feature/gallery/presentation/src/main/res/values-en/strings.xml   (modificado) las mismas claves en inglés
feature/gallery/presentation/src/test/kotlin/com/oqaris/geonotecam/feature/gallery/presentation/
├── GalleryDayLabelTest.kt                (nuevo) hoy, ayer, anterior del mismo año, otro año, cambio de año, fecha futura
└── GalleryViewModelTest.kt               (modificado) selectAction_entersSelectionWithoutPhotos, deselectingLastPhoto_exitsSelectionMode, clearSelection_exitsSelectionMode; empty_isExposed y selection_shareAndDelete ampliadas
```

- **`GalleryUiState`**: nuevo campo `isSelecting` (falso por defecto); `isSelectionMode` pasa a leerlo en vez de `selected.isNotEmpty()`; `hasSelection` (`selected.isNotEmpty()`) habilita Compartir y Eliminar; `canSelect` (`photos.isNotEmpty()`) muestra la acción «Seleccionar fotos» (RF-002).
- **`GalleryViewModel`**: una sola regla, la de hoy: cada escritura de `selected` deja `isSelecting = selected.isNotEmpty()` (`toggle` tras marcar o desmarcar, `onClearSelection`, `onConfirmShare` en éxito, `onConfirmDelete` sin consentimiento pendiente, `onDeleteConsentResult(granted = true)` y la retirada de las fotos borradas), de modo que desmarcar la última foto sale del modo como hoy (A-03); la única excepción es `onStartSelection()`, que pone `isSelecting = true` sin tocar `selected` (A-02). `onPhotoLongPress` sigue siendo `toggle`; `onDeleteSelected` abre el diálogo solo si `hasSelection`; `onPhotoClick`, `onScreenResumed` (no recarga en modo selección) y la paginación no cambian. El consentimiento rechazado conserva el modo, como hoy.
- **`GalleryScreen`**: el `Scaffold` recibe en `topBar` un `GeoNoteCamScreenHeader`, que ya lleva `statusBarsPadding()` y 16 dp laterales (019 §3): la galería no añade relleno propio. Modo normal: `title = gallery_grid_title`, `onBack = onNavigateBack`, `backContentDescription = gallery_btn_back` y `actions = listOfNotNull(ScreenHeaderAction(Icons.Default.AddPhotoAlternate, import_action, onClick = { pickPhotoLauncher.launch(...) }).takeIf { isImportEnabled }, ScreenHeaderAction(Icons.Outlined.CheckBox, gallery_btn_select, onClick = viewModel::onStartSelection).takeIf { canSelect })`. Modo selección: `title = gallery_selected_count(selected.size)` o `gallery_select_prompt` con cero, `onBack = viewModel::onClearSelection`, `backIcon = Icons.Default.Close`, `backContentDescription = gallery_btn_close_selection` y `actions = listOf(ScreenHeaderAction(Icons.Default.Share, gallery_btn_share, viewModel::onShareSelected, enabled = hasSelection), ScreenHeaderAction(Icons.Default.Delete, gallery_btn_delete, viewModel::onDeleteSelected, enabled = hasSelection))`. `EmptyGallery` usa `GeoNoteCamPrimaryButton(gallery_empty_action)` y su título `gallery_empty_title` pasa de `titleLarge` a `MaterialTheme.typography.titleMedium` para no heredar los 28 sp del token de la 019 (RF-011, A-11). Los lanzadores, los eventos, el snackbar y los diálogos no cambian.
- **`GalleryGrid`**: conserva `columns = GridCells.Adaptive(minSize = 104.dp)` (ya es así hoy) y añade `contentPadding = PaddingValues(start = 16.dp, end = 16.dp, bottom = 16.dp)`, `horizontalArrangement = Arrangement.spacedBy(5.dp)` y `verticalArrangement = Arrangement.spacedBy(5.dp)`; con 104 dp de mínimo y 5 dp de separación, un ancho útil de 328–380 dp (teléfonos de 360–412 dp) da exactamente tres columnas y un teléfono en horizontal da seis o siete, como hoy (D-03, A-05). La cabecera de día sigue siendo un `item` con `GridItemSpan(maxLineSpan)` y ahora compone `GalleryDayHeader(label = GalleryDayLabel.of(section.date, today), photoCount = section.photos.size)` con `today = LocalDate.now()` leído en cada composición de la rejilla. La paginación (`snapshotFlow`, `LOAD_MORE_THRESHOLD = 12`) no cambia.
- **`GalleryDayLabel`**: `of(date, today)` devuelve `Today` si `date == today`, `Yesterday` si `date == today.minusDays(1)` y `Date(date, showYear = date.year != today.year)` en cualquier otro caso (incluida una fecha futura), de modo que solo las fechas de otro año llevan año (A-08). Kotlin puro: solo `java.time`.
- **`GalleryDayHeader`**: fila alineada por línea base con el nombre del día (`Today` → `gallery_today`, `Yesterday` → `gallery_yesterday`, `Date` con `showYear` → `DateTimeFormatter.ofLocalizedDate(FormatStyle.LONG)`, `Date` sin año → `DateTimeFormatter.ofPattern(DateFormat.getBestDateTimePattern(locale, "MMMMd"), locale)` de `android.text.format`, que da «23 de octubre» en español y «October 23» en inglés) en `titleSmall` con `fontWeight = FontWeight.Bold` (15 sp · 700 como el lienzo) sobre `onSurface` y el recuento con `pluralStringResource(R.plurals.gallery_day_photo_count, count, count)` en `bodySmall` con peso `SemiBold` sobre `onSurfaceVariant`, separados 8 dp; relleno superior 15 dp e inferior 1 dp que, sumados a los 5 dp de la rejilla, dejan 20 dp sobre la cabecera y 6 dp bajo ella como en el lienzo.
- **`GalleryThumbnail`**: `Modifier.aspectRatio(1f).clip(GeoNoteCamShapeTokens.chip).background(surfaceVariant)` y, si está seleccionada, `.border(2.dp, GeoNoteCamTheme.colors.accent, GeoNoteCamShapeTokens.chip)`; desaparece el `padding(1.dp)` (la separación la pone la rejilla). La marca `Icons.Default.CheckCircle` se tiñe con `accent` sobre un círculo `surface` en la esquina superior derecha (6 dp). `combinedClickable`, la semántica (`gallery_thumbnail_desc` / `gallery_thumbnail_selected_desc`), `produceState`, la caché y `loadThumbnail` no cambian.
- **`PhotoViewerTopBar`** (`internal`): `Row` con `statusBarsPadding()`, relleno horizontal 12 dp y vertical 8 dp, `spacedBy(4.dp)` (cada `GeoNoteCamOverlayButton` ocupa 48 dp de layout con 44 dp dibujados, así que entre círculos quedan 8 dp y en un teléfono de 360 dp el nombre dispone de 76 dp), centrada verticalmente: `GeoNoteCamOverlayButton` atrás (`Icons.AutoMirrored.Filled.ArrowBack`, `gallery_btn_back`), `Text(title, style = GeoNoteCamTextStyles.data, color = GeoNoteCamTheme.colors.onOverlay, maxLines = 1, overflow = TextOverflow.Ellipsis, modifier = Modifier.weight(1f))` y cuatro `GeoNoteCamOverlayButton`: `GridView` (`gallery_btn_open_grid`), `Share` (`gallery_btn_share`), `Info` (`gallery_btn_details`), `Delete` (`gallery_btn_delete`). Sin fondo propio: la franja es el `Box` negro del visor (A-06). `PhotoPreviewScreen` la pasa a `Scaffold.topBar` con `title = details?.fileName ?: gallery_title` y conserva `innerPadding` sobre el `HorizontalPager`, el `BackHandler`, la ficha y los diálogos.
- **`ImportPhotoScreen`**: conserva `GeoNoteCamTopAppBar` con `import_title` e `import_btn_back` (A-10); `ImportOptions` cierra con `GeoNoteCamPrimaryButton(text = import_btn_save, onClick = onSave, enabled = uiState.canSave, modifier = fillMaxWidth())`; `ImportError` usa `GeoNoteCamSecondaryButton(import_btn_back)`. Disposición vertical/apaisada, `ImportPreview`, `DataRow` y `GeoNoteCamSegmented` (restilado por la 019, misma llamada) no cambian.
- **`PhotoDetailsBottomSheet`**: la fila de dos `OutlinedButton` pasa a una `Column` con `spacedBy(8.dp)` y dos `GeoNoteCamSecondaryButton` a ancho completo (`gallery_details_open_map` con `leadingIcon = Icons.Default.Map` → `onOpenMap`, `gallery_details_copy_coordinates` con `leadingIcon = Icons.Default.ContentCopy` → `onCopyCoordinates`), con los mismos iconos que hoy (D-04). Se siguen mostrando solo con latitud y longitud. El título `gallery_details_title` pasa de `titleLarge` + `FontWeight.Bold` a `MaterialTheme.typography.titleMedium` (17 sp · 600), la regla de hoja de la 019 (requisito 14) (RF-011, A-04); la hoja sigue siendo `ModalBottomSheet` con su `sheetState` actual (D-08).
- **`ShareOptionsDialog`**: sigue siendo un `AlertDialog` de Material 3 con `GeoNoteCamSwitchRow` dentro (restilado por la 019, A-07); su `title` pasa a `Text(..., style = MaterialTheme.typography.titleMedium)` en lugar del `headlineSmall` por defecto del diálogo, que la 019 sube a 28 sp (RF-011, A-11, D-08). Textos, botones, `onConfirm` y `onDismiss` no cambian.

Textos nuevos (regla de cero strings quemados; los demás se reutilizan):

| Clave | ES (`values/`) | EN (`values-en/`) | Uso |
|-------|----------------|-------------------|-----|
| `gallery_btn_select` | Seleccionar fotos | Select photos | Descripción de la acción redonda «Seleccionar fotos» (RF-001), como el lienzo; distinta del título «Selecciona fotos» |
| `gallery_select_prompt` | Selecciona fotos | Select photos | Título de la cabecera en modo selección con cero fotos (RF-004, A-09) |
| `gallery_day_photo_count` (`<plurals>`) | `one`: %1$d foto · `many`: %1$d fotos · `other`: %1$d fotos | `one`: %1$d photo · `other`: %1$d photos | Recuento de la cabecera de día (RF-005); `many` en español lo exige la regla CLDR que aplica lint (D-07) |

## 4. Trazabilidad

| Requisito | Componentes que lo implementan | Prueba que lo demuestra |
|-----------|--------------------------------|-------------------------|
| RF-001 | `GalleryScreen` (cabecera normal con `GeoNoteCamScreenHeader`), `GalleryUiState.canSelect`, `R.string.gallery_btn_select` | `GalleryViewModelTest.importAction_followsRemoteFlag` (acción estampar según remoto) + T15 en dispositivo (cabecera) |
| RF-002 | `GalleryUiState.canSelect`, `GalleryScreen` (acción condicionada) | `GalleryViewModelTest.empty_isExposed` ampliada con `assertFalse(uiState.canSelect)` (vacía → sin «Seleccionar fotos») + T15 (galería vacía) |
| RF-003 | `GalleryUiState.isSelecting`, `GalleryViewModel.onStartSelection`, `onPhotoLongPress`, `onClearSelection`, `onConfirmShare`, `onConfirmDelete` | `GalleryViewModelTest.selectAction_entersSelectionWithoutPhotos`, `deselectingLastPhoto_exitsSelectionMode` (como hoy, A-03), `clearSelection_exitsSelectionMode`, `selection_shareAndDelete` (el modo termina al compartir y al eliminar) |
| RF-004 | `GalleryScreen` (cabecera de selección), `GalleryUiState.hasSelection`, `GalleryThumbnail` (borde de acento y marca), `R.string.gallery_select_prompt` | `GalleryViewModelTest.selectAction_entersSelectionWithoutPhotos` (`hasSelection` falso con cero), `selection_shareAndDelete` ampliada con `assertTrue(uiState.hasSelection)` tras marcar dos fotos (Compartir y Eliminar habilitados) + T15 (borde de acento, acciones deshabilitadas) |
| RF-005 | `GalleryDayLabel.of`, `GalleryDayHeader`, `GalleryGrid`, `R.plurals.gallery_day_photo_count` | `GalleryDayLabelTest` (hoy, ayer, anterior del mismo año sin año, otro año con año, cambio de año, fecha futura) + T15 («1 foto», «4 fotos», «23 de octubre» sin año) |
| RF-006 | `GalleryGrid` (`Adaptive(104.dp)` conservado, `spacedBy(5.dp)`, 16 dp), `GalleryThumbnail` (`clip` 8 dp) | T15 en vertical y horizontal (moto g84 y Galaxy S24 Ultra) |
| RF-007 | `EmptyGallery`, `ImportOptions`, `ImportError`, `PhotoDetailsBottomSheet` (con `leadingIcon`) | `ImportPhotoViewModelTest.load_showsPreviewData` (`canSave` que habilita «Guardar copia»), `PhotoPreviewViewModelTest.copyCoordinates_emitsFormattedText` (acción conservada) + T15 |
| RF-008 | `PhotoViewerTopBar`, `PhotoPreviewScreen` | `PhotoPreviewViewModelTest.init_tracksScreenView`, `loadPhoto_locatesIndexAndPages` (nombre en `details`) + T15 |
| RF-009 | `PhotoViewerTopBar` (`weight(1f)`, `maxLines = 1`, `TextOverflow.Ellipsis`) | T15 con una copia importada de nombre largo en una ventana de 360 dp (emulador API 26) |
| RF-010 | `ImportPhotoScreen` (`GeoNoteCamTopAppBar` conservada, `GeoNoteCamSegmented` restilado por la 019, `GeoNoteCamPrimaryButton`) | `ImportPhotoViewModelTest.currentSource_usesNowAndLocation` (origen conservado) + T15 |
| RF-011 | `EmptyGallery` (`GalleryScreen`), `PhotoDetailsBottomSheet`, `ShareOptionsDialog` (título en `MaterialTheme.typography.titleMedium`) | T15 (10) en dispositivo: los tres títulos a 17 sp en una línea en ES y EN y en dos líneas sin recorte con la fuente al 130 % (solo estilo; sin prueba JVM posible, F-43 rechazada) |

RNF-001: el cargador de miniaturas y `ZoomableImage` no se tocan; `clip` y `border` son modificadores de dibujo. RNF-002: `GeoNoteCamOverlayButton` y las acciones de `GeoNoteCamScreenHeader` miden 44 dp y reciben `contentDescription`; los colores vienen de los esquemas Expedición (contraste ya validado en la spec 010). RNF-003: temas sin cambios; `GeoNoteCamCameraTheme` en el visor. RNF-004: el modo selección solo cambia `GalleryUiState`; `onScreenResumed` sigue sin recargar en ese modo; lo afirma `GalleryViewModelTest.selectAction_entersSelectionWithoutPhotos` (`storage.listCallCount` sigue en 1 tras `onStartSelection()`, marcar dos fotos, desmarcar una y `onScreenResumed()`).

## 5. Contratos

```kotlin
// :feature:gallery:presentation — GalleryDayLabel.kt (nuevo, Kotlin puro)
sealed interface GalleryDayLabel {
    data object Today : GalleryDayLabel
    data object Yesterday : GalleryDayLabel
    data class Date(val date: LocalDate, val showYear: Boolean) : GalleryDayLabel   // showYear = date.year != today.year (A-08)

    companion object {
        fun of(date: LocalDate, today: LocalDate): GalleryDayLabel
    }
}

// GalleryUiState.kt (modificado)
data class GalleryUiState(
    val photos: List<GalleryPhoto> = emptyList(),
    val isLoading: Boolean = false,
    val isLoaded: Boolean = false,
    val hasMore: Boolean = true,
    val selected: Set<String> = emptySet(),
    val isSelecting: Boolean = false,                 // nuevo (RF-003)
    val isDeleteDialogOpen: Boolean = false,
    val shareDialog: ShareDialogState? = null,
    val isImportEnabled: Boolean = false,
    @StringRes val messageRes: Int? = null,
) {
    val isSelectionMode: Boolean                      // ahora = isSelecting
    val hasSelection: Boolean                         // nuevo: selected.isNotEmpty() (RF-004)
    val canSelect: Boolean                            // nuevo: photos.isNotEmpty() (RF-002)
    val isEmpty: Boolean                              // sin cambios
}

// GalleryViewModel.kt (modificado; el resto de intents y eventos no cambia)
fun onStartSelection()                                // RF-003: entra en modo selección sin fotos marcadas
fun onPhotoLongPress(uri: String)                     // toggle: marca o desmarca; isSelecting = selected.isNotEmpty() (sale al desmarcar la última, como hoy)
fun onClearSelection()                                // isSelecting = false, selected vacío
fun onDeleteSelected()                                // abre el diálogo solo si hasSelection

// components/GalleryDayHeader.kt (nuevo)
@Composable
fun GalleryDayHeader(label: GalleryDayLabel, photoCount: Int, modifier: Modifier = Modifier)

// components/PhotoViewerTopBar.kt (nuevo)
@Composable
internal fun PhotoViewerTopBar(
    title: String,
    onBack: () -> Unit,
    onOpenGallery: () -> Unit,
    onShare: () -> Unit,
    onShowDetails: () -> Unit,
    onDelete: () -> Unit,
    modifier: Modifier = Modifier,
)

// components/GalleryThumbnail.kt (misma firma; cambia solo el dibujo)
@Composable
fun GalleryThumbnail(uri: String, displayName: String, isSelected: Boolean, onClick: () -> Unit, onLongClick: () -> Unit, modifier: Modifier = Modifier)

// Pantallas (firmas sin cambios; la navegación no se toca)
@Composable fun GalleryScreen(onNavigateBack: () -> Unit, onOpenPhoto: (String) -> Unit, modifier: Modifier = Modifier, onImportPhoto: (String) -> Unit = {}, viewModel: GalleryViewModel = koinViewModel())
@Composable fun PhotoPreviewScreen(viewModel: PhotoPreviewViewModel, onNavigateBack: () -> Unit, modifier: Modifier = Modifier, onOpenGallery: () -> Unit = {})
@Composable fun ImportPhotoScreen(photoUri: String, onNavigateBack: () -> Unit, onOpenSavedPhoto: (String) -> Unit, modifier: Modifier = Modifier, viewModel: ImportPhotoViewModel = koinViewModel())

// Contratos consumidos de la spec 019 (nombres fijos del inventario; firmas copiadas de specs/019-design-system-custom-controls/plan.md §5)
data class ScreenHeaderAction(val icon: ImageVector, val contentDescription: String, val onClick: () -> Unit, val enabled: Boolean = true)
@Composable fun GeoNoteCamScreenHeader(
    title: String,
    modifier: Modifier = Modifier,
    onBack: (() -> Unit)? = null,
    backContentDescription: String? = null,            // obligatoria cuando onBack != null
    backIcon: ImageVector = Icons.AutoMirrored.Filled.ArrowBack,   // la galería pasa Icons.Default.Close en modo selección
    eyebrow: String? = null,
    actions: List<ScreenHeaderAction> = emptyList(),
)                                                      // ya lleva statusBarsPadding() y 16 dp laterales (019 §3)
@Composable fun GeoNoteCamOverlayButton(
    onClick: () -> Unit,
    contentDescription: String?,
    modifier: Modifier = Modifier,
    active: Boolean = false,
    expanded: Boolean = false,                         // 019 A-16; la 022 no lo usa
    enabled: Boolean = true,
    size: Dp = NoteCamDimensions.overlayButton,        // 44 dp; layout = max(size, 48 dp)
    rotationDegrees: Float = 0f,
    containerColor: Color = Color.Unspecified,         // Unspecified = colors.overlayControl
    content: @Composable () -> Unit,                   // Icon de 20 dp en el visor
)
@Composable fun GeoNoteCamPrimaryButton(text: String, onClick: () -> Unit, modifier: Modifier = Modifier, enabled: Boolean = true, leadingIcon: ImageVector? = null)
@Composable fun GeoNoteCamSecondaryButton(text: String, onClick: () -> Unit, modifier: Modifier = Modifier, enabled: Boolean = true, leadingIcon: ImageVector? = null)   // la ficha pasa Map y ContentCopy
@Composable fun <T> GeoNoteCamSegmented(options: List<T>, selected: T, label: (T) -> String, onSelect: (T) -> Unit, modifier: Modifier = Modifier, onOverlay: Boolean = false)   // firma intacta
@Composable fun GeoNoteCamSwitchRow(title: String, checked: Boolean, onCheckedChange: (Boolean) -> Unit, modifier: Modifier = Modifier, subtitle: String? = null, icon: ImageVector? = null, enabled: Boolean = true)   // firma intacta; usa GeoNoteCamSwitch por dentro
GeoNoteCamShapeTokens.chip                                                     // 8 dp (existente)
```

Recursos nuevos: `R.string.gallery_btn_select`, `R.string.gallery_select_prompt`, `R.plurals.gallery_day_photo_count` (ES y EN).

## 6. Modelo de datos

Sin cambios. `isSelecting` es estado de interfaz en memoria del `GalleryViewModel`; no se persiste ni viaja por la navegación.

## 7. Decisiones

### D-01: Modo selección explícito en el estado, con la salida de hoy
- **Elegido:** `isSelecting` en `GalleryUiState`, encendido por «Seleccionar fotos» (`onStartSelection`, con la selección vacía) o por la pulsación larga, y recalculado como `selected.isNotEmpty()` en cada escritura de `selected`: desmarcar la última foto sale del modo como hoy, y «Cancelar selección», compartir y eliminar lo apagan al vaciar la selección (A-02, A-03).
- **Descartado:** derivarlo solo de `selected.isNotEmpty()` como hoy y tratar «Seleccionar fotos» con cero fotos como estado local de la pantalla (se desincroniza del ViewModel y no se puede probar sin Compose); mantener el modo con cero marcadas hasta «Cancelar selección» (cambiaría cómo termina la selección, que el propietario pidió «como hoy»).
- **Motivo:** la única novedad de comportamiento es la entrada con cero fotos; el resto es idéntico a la 017, así que las pruebas existentes siguen válidas y las tres nuevas cubren los escenarios de RF-003.

### D-02: Cabecera de la 019 en los dos modos de la galería
- **Elegido:** `GeoNoteCamScreenHeader` también en modo selección, con `backIcon = Icons.Default.Close` y `backContentDescription = gallery_btn_close_selection` como «Cancelar selección», y Compartir/Eliminar como `ScreenHeaderAction(enabled = hasSelection)`.
- **Descartado:** una cabecera propia del módulo para el modo selección, o conservar `GeoNoteCamTopAppBar` en ese modo.
- **Motivo:** un único origen del estilo (28 sp, botones redondos de 44 dp); la 019 ya expone `backIcon`, `backContentDescription` y `ScreenHeaderAction.enabled`, y su cabecera lleva el relleno de barra de estado y los 16 dp laterales, así que la galería no añade relleno propio (evita el doble relleno).

### D-03: Conservar `GridCells.Adaptive(104.dp)` y añadir margen, separación y recorte
- **Elegido:** se conserva el mínimo de 104 dp por columna que `GalleryGrid` ya usa y se añaden 16 dp de margen lateral, `spacedBy(5.dp)` y el recorte de 8 dp de la miniatura: tres columnas en vertical en teléfonos de 360–412 dp, como el lienzo, y, como hoy, seis o siete en horizontal (A-05).
- **Descartado:** `GridCells.Fixed(3)` (en horizontal las miniaturas de 128 px se verían a 250 dp, borrosas) o cambiar el tamaño de decodificación (RNF-001 de la 017).
- **Motivo:** cumple el lienzo en vertical sin tocar la regla de columnas ni la guarda de memoria; el cambio real es de relleno, separación y recorte.

### D-04: Botones de la ficha apilados y con sus iconos
- **Elegido:** dos `GeoNoteCamSecondaryButton` a ancho completo, uno bajo otro, con los textos existentes y los iconos de hoy mediante `leadingIcon` (`Icons.Default.Map`, `Icons.Default.ContentCopy`), que la 019 ya ofrece (A-04).
- **Descartado:** mantener la fila (en 360 dp «Abrir en mapa» y «Copiar coordenadas» con icono no caben en media fila con 14 sp: hoy ya desbordan) o quitar los iconos (el propietario dejó la ficha fuera de alcance salvo el cambio de control M3 → propio; perderlos sería un cambio no pedido).
- **Motivo:** los textos ES/EN con icono caben a ancho completo en cualquier teléfono; el resto de la ficha no cambia.

### D-05: Barra del visor propia del módulo
- **Elegido:** `PhotoViewerTopBar` en `feature/gallery/presentation/components/`, compuesta con `GeoNoteCamOverlayButton` y `GeoNoteCamTextStyles.data`, sin fondo.
- **Descartado:** añadir un modo «transparente real» con acciones redondas a `GeoNoteCamTopAppBar` (la usan también «Estampar foto», Ajustes y la cámara) o pedir a la 019 una barra de visor.
- **Motivo:** la 022 no toca el design system (orden de implementación 019 → 022) y la barra solo existe en el visor.

### D-06: Etiqueta de día en una función pura
- **Elegido:** `GalleryDayLabel.of(date, today)` con `today` inyectado, que además decide si la fecha lleva año (`showYear`, A-08); la composición traduce el resultado a textos y formato de fecha.
- **Descartado:** dejar `dayLabel` como composable privado con `LocalDate.now()` dentro (no se puede probar sin Compose) o mover la regla al dominio (es presentación).
- **Motivo:** permite la prueba pura de la última fase (A-01) con los escenarios de RF-005, incluidos el cambio de año y la foto de otro año.

### D-07: Recuento con `<plurals>`
- **Elegido:** `gallery_day_photo_count` como `plurals` (`one`, `many`, `other` en ES; `one`, `other` en EN) leído con `pluralStringResource`.
- **Descartado:** una cadena con formato «%1$d fotos» como `gallery_share_count` (daría «1 fotos»).
- **Motivo:** RF-005 exige singular y plural correctos; `many` evita el aviso `MissingQuantity` de lint para español.

### D-08: Títulos fuera del catálogo a `titleMedium`, sin migrar al catálogo
- **Elegido:** fijar `MaterialTheme.typography.titleMedium` (17 sp · 600, el estilo que la 019 D-10 da a `GeoNoteCamAlertDialog` y `GeoNoteCamBottomSheet`) en los tres títulos de la galería que no pasan por el catálogo: `PhotoDetailsBottomSheet`, `ShareOptionsDialog` y `EmptyGallery` (A-11), cada uno en la tarea que ya toca su archivo (T09, T17, T06).
- **Descartado:** dejarlos en 28 sp · 800 (la 019 D-10 limita ese estilo a títulos de pantalla y ningún lienzo lo pide para diálogos; en el estado vacío competiría con «Galería» a 28 sp en la misma pantalla); migrar la ficha a `GeoNoteCamBottomSheet` (su `sheetState` por defecto salta el estado medio expandido y cambiaría el comportamiento de una hoja que el propietario marcó «no cambia» salvo los botones); migrar el diálogo de compartir a `GeoNoteCamAlertDialog` (su `message: String` no admite el `GeoNoteCamSwitchRow`); pedir a la 019 un estilo nuevo de diálogo (la 019 lo descartó en su D-10).
- **Motivo:** una línea por título, con el mismo estilo que el resto de diálogos y hojas de la app y sin tocar el design system (orden 019 → 022); si el propietario prefiere los 28 sp al aprobar, se retira RF-011 sin otro cambio (A-11).

## 8. Riesgos

| Riesgo | Impacto | Mitigación |
|--------|---------|------------|
| La implementación de la 019 se desvía de su plan (nombres o valores por defecto de `backIcon`, `backContentDescription`, `ScreenHeaderAction.enabled`, `leadingIcon` o el slot `content`) | T02, T03, T07, T08 y T09 no compilan | Leer la sección «Contratos» de `specs/019-design-system-custom-controls/plan.md` y el código real de `core/designsystem` antes de T02; si difieren, corregir la 019 (es su contrato) antes de escribir código de la 022 |
| La 019 aún no está implementada cuando se empieza la 022 | Nada compila | Orden fijado por el propietario: 019 primero; T02 exige `./gradlew :core:designsystem:compileDebugKotlin` en verde con los componentes nuevos |
| Lint falla por el plural en español (`MissingQuantity: many`) o avisa por cantidad no usada | `lintDebug` rojo en T14 | ES incluye `one`, `many` y `other`; EN solo `one` y `other` (D-07); si lint discrepa, ajustar las cantidades en T14 |
| Cinco `GeoNoteCamOverlayButton` de 48 dp de layout (44 dp dibujados) en un teléfono de 360 dp: 360 − 24 de relleno − 240 − 20 de separación = 76 dp para el nombre (unos 9 caracteres de IBM Plex Mono 14 sp) | Nombre poco legible en vertical | RF-009: el nombre se recorta, nunca los botones; en horizontal cabe entero; la ficha muestra el nombre completo (017 RF-008); comprobado en T15 |
| Cambiar `isSelectionMode` rompe pruebas existentes de `GalleryViewModelTest` | Suite roja en T11 | `isSelecting` se recalcula en cada escritura de `selected`, así que `selection_shareAndDelete`, `deleteNeedingConsent_waitsForConfirmation` y `click_withoutSelection_opensPhoto` ven el mismo comportamiento que hoy; verificado en T11 |
| Los textos ES/EN de la ficha, con icono, no caben en los nuevos botones | Recorte con puntos suspensivos | Botones apilados a ancho completo (D-04); comprobado en EN y ES en T15 |
| `Icons.Outlined.CheckBox` no existe con ese nombre en `material-icons-extended` | T02 no compila | El módulo ya depende de `material-icons-extended`; alternativas `Icons.Default.CheckBox` o `Icons.Default.Checklist`, misma descripción `gallery_btn_select` |
| `DateFormat.getBestDateTimePattern(locale, "MMMMd")` devuelve en alguna configuración regional un patrón distinto del esperado (mes abreviado o sin «de») | Cabecera de día distinta del lienzo | El esqueleto `MMMMd` pide el mes completo; se comprueba en T15 en ES y EN y, si una variante regional falla, esa fecha cae a `FormatStyle.LONG` con año (como la 017) |
| El propietario, al ver la 019 en dispositivo (su T24), acepta los 28 sp en la ficha, el diálogo de compartir o el estado vacío y la 022 ya los ha bajado a 17 sp | RF-011 contradice su veredicto | A-11 lo registra como decisión delegada: se retira RF-011 (T06, T09 y T17 dejan el título con el token de la 019) sin tocar nada más; si lo rechaza, esta spec ya lo resuelve y la 019 no tiene que anotar nada para la galería |

## 9. Estrategia de pruebas

Pruebas al final por decisión del propietario (A-01): cada tarea de implementación termina con `./gradlew :feature:gallery:presentation:compileDebugKotlin` y `./gradlew ktlintCheck`, y la fase «Pruebas y cierre» escribe y ejecuta las pruebas.

- **Unitarias** (`./gradlew :feature:gallery:presentation:testDebugUnitTest`): `GalleryDayLabelTest` (nueva: `today_isToday`, `yesterday_isYesterday`, `olderDateSameYear_isDateWithoutYear`, `otherYear_isDateWithYear`, `yearBoundary_dec31IsYesterdayOfJan1`, `futureDate_isDate`); `GalleryViewModelTest` (6 existentes intactas, 2 ampliadas: `empty_isExposed` con `assertFalse(canSelect)` y `selection_shareAndDelete` con `assertTrue(hasSelection)`, y 3 nuevas: `selectAction_entersSelectionWithoutPhotos` (con `listCallCount == 1` tras entrar, marcar, desmarcar y reanudar, RNF-004), `deselectingLastPhoto_exitsSelectionMode` y `clearSelection_exitsSelectionMode`); `PhotoPreviewViewModelTest` (9) e `ImportPhotoViewModelTest` (8) sin cambios, en verde. Dominio sin cambios: `./gradlew :feature:gallery:domain:testDebugUnitTest`.
- **Integración:** en dispositivo (moto g84 Android 15 y Galaxy S24 Ultra Android 16; vertical y horizontal; tema claro y oscuro; ES y EN) con la lista de T15; emulador API 26 con ventana de 360 dp para RF-009. RF-011 es solo estilo: se comprueba en el punto (10) de T15 (17 sp en ES y EN; dos líneas sin recorte con la fuente del sistema al 130 %).
- **De extremo a extremo:** no aplica (F-43, rechazada para 2.0). Nada visual se verifica con pruebas automáticas: por eso cada tarea de interfaz dice qué mirar en el dispositivo.

## 10. Cumplimiento de la constitución

| Principio | Cómo lo cumple este plan |
|-----------|--------------------------|
| P1 | Solo cambia `:feature:gallery:presentation`; `GalleryDayLabel` es Kotlin puro (`java.time`); el dominio, `:core:model` y los puertos no se tocan |
| P2 | Spec, plan y tareas antes del código; la única novedad de comportamiento (entrar en modo selección con cero fotos, A-02) está escrita en RF-003 y la salida del modo no cambia (A-03); la consecuencia del token de título de la 019 sobre la galería está decidida en RF-011 (A-11), no improvisada al implementar |
| P3 | Excepción del propietario para esta spec (A-01): las pruebas existen (`GalleryDayLabelTest`, casos nuevos de `GalleryViewModelTest`, clases existentes) pero se escriben en la última fase; cada tarea se cierra con compilación y lint y la fase final con la suite y su evidencia |
| P4 | Sin I/O nuevo; miniaturas y visor siguen submuestreados en `Dispatchers.IO` (RNF-001); el recorte de esquinas y el borde son modificadores de dibujo; nada bloquea `Main` |
| P5 | Tres claves nuevas en `values/` y `values-en/`; ningún literal en composables; los demás textos se reutilizan |
| P6 | Sin cambios en Koin: los mismos tres `viewModelOf` |
| P7 | Giro sin recrear: rejilla adaptativa y barra del visor se recomponen; el pager conserva la foto (017); la cabecera de la 019 lleva el relleno de barra de estado |
| P8 | Sin dependencias nuevas (`material-icons-extended` ya está en el módulo; `java.time` y `android.text.format.DateFormat` son API de plataforma) |
| P9 | Commits `feat(gallery)`, `refactor(gallery)` y `test(gallery)` |
| P10 | Telemetría intacta: `screen_view` de galería, visor e importación y los eventos de la 017/018 se siguen registrando desde `telemetry/`; los errores siguen pasando por `CrashReporter` |

## 11. Auditoría de consistencia

**Resultado:** APROBADA
**Fecha:** 2026-10-26

| Comprobación | Resultado | Observaciones |
|--------------|-----------|---------------|
| Cada requisito de spec.md tiene diseño y prueba | Sí | RF-001 a RF-005 con pruebas de ViewModel o puras nombradas caso a caso (incluidas las aserciones de `canSelect`, `hasSelection` y `listCallCount` añadidas en la corrección); RF-006, RF-008, RF-009 y RF-011 son maquetación y se completan en dispositivo (T15; F-43 rechazada) |
| Nada del plan excede el alcance de spec.md | Sí | La cabecera de 28 sp en «Estampar foto» se retiró (A-10); la ficha conserva sus iconos (A-04); los tres títulos de RF-011 cambian solo de estilo, sin migrar al catálogo (A-11, D-08); la selección termina como hoy (A-03); cámara A y Ajustes B no aparecen |
| Ningún principio de la constitución se incumple | Sí | P3 con la excepción A-01 del propietario (pruebas en la fase 3) |
| El stack usado está autorizado | Sí | Compose Foundation, `material-icons-extended` (ya en el módulo), `java.time` y `android.text.format.DateFormat` (plataforma); sin dependencias nuevas |
| Se reutiliza lo existente; no hay abstracciones duplicadas | Sí | Contratos de la 019 copiados tal cual en §5 (`ScreenHeaderAction`, `backIcon`, `leadingIcon`); `GridCells.Adaptive(104.dp)`, cargador de miniaturas, diálogos, `GalleryGrouping`, `GeoNoteCamTopAppBar` en «Estampar foto» y textos existentes se conservan |
| Cada caso límite y cada RNF tiene respuesta | Sí | RNF-004 con aserción en `selectAction_entersSelectionWithoutPhotos`; fecha futura y foto de otro año en `GalleryDayLabel.of`; medianoche con `today` leído en cada composición; cero marcadas con `hasSelection` |
| Coherencia interna | Sí | Nombres de estado, intents, componentes y pruebas iguales en §3, §4, §5, §9 y tasks.md (T05/T16 divididas; T11 con RF-001 y RNF-004; RF-011 en T06, T09, T17, T14 y T15) |
| Viabilidad | Sí | Nueve riesgos con mitigación accionable; ninguna decisión abierta (A-05, A-10 y A-11 son decisiones delegadas, registradas con fecha) |
| Fidelidad | Sí | Lienzo `Galeria.dc.html`: «Seleccionar fotos», nombre del día a 15 sp · 700, «23 de octubre» sin año, rejilla de 3 con 5 dp y radio de 8 dp, título 28 sp; lámina `Lenguaje.dc.html`: nombre de archivo en Plex Mono |

Hallazgos de la revisión del 2026-10-26 (lentes de fidelidad y auditoría, y corrección de coherencia entre specs), todos resueltos en esta versión:

| ID | Tipo | Hallazgo | Resolución |
|----|------|----------|------------|
| H-01 | Bloqueante | A-03 cambiaba cómo termina el modo selección (no salía al desmarcar la última foto), contra el «como hoy» del propietario | RF-003, A-03, D-01, §3 y T01/T03/T11/T15 reescritos: `isSelecting = selected.isNotEmpty()` en cada escritura de `selected`; caso `deselectingLastPhoto_exitsSelectionMode` |
| H-02 | Menor | La ficha perdía los iconos Map/ContentCopy con una justificación errónea (la 019 sí ofrece `leadingIcon`) | `leadingIcon` en los dos `GeoNoteCamSecondaryButton`; D-04, A-04, RF-007 y T09 actualizados |
| H-03 | Menor | §5, §3, D-02 y el riesgo 1 trataban como abiertos parámetros que la 019 ya fija (`backIcon`, `backContentDescription`, `ScreenHeaderAction.enabled`, relleno de la cabecera) | Firmas exactas de la 019 copiadas en §5; acciones descritas como `ScreenHeaderAction`; sin relleno propio; riesgo 1 reducido a la desviación de la implementación de la 019 respecto a su plan |
| H-04 | Menor | RF-010 cambiaba la barra superior de «Estampar foto» sin decisión del propietario | Se conserva `GeoNoteCamTopAppBar`; RF-010, §1, §2, §3, §4 y T08 reducidos al selector y a los botones; A-10 registra la propuesta para el propietario |
| H-05 | Menor | La fecha larga llevaba año contra el lienzo («23 de octubre») | Año solo para fotos de otro año (`Date.showYear`); RF-005 con el escenario «foto de otro año»; A-08, D-06, `GalleryDayHeader`, T10 y T16 actualizados |
| H-06 | Menor | El nombre del día iba en `titleSmall` (600) y el lienzo usa 700 | `FontWeight.Bold` sobre `titleSmall` en `GalleryDayHeader` (T16) |
| H-07 | Menor | La aritmética de la barra del visor ignoraba los 48 dp de layout de cada botón (quedaban unos 48 dp al nombre, no 76) | Relleno lateral de 12 dp y `spacedBy(4.dp)`: 76 dp para el nombre en 360 dp; riesgo 4 y T07 corregidos |
| H-08 | Menor | `empty_isExposed` no afirmaba `canSelect` | Ampliada con `assertFalse(uiState.canSelect)` (T11, §4, §9) |
| H-09 | Menor | `gallery_btn_select` decía «Seleccionar» / «Select» y el lienzo «Seleccionar fotos» | Clave y textos de spec, plan y tareas pasan a «Seleccionar fotos» / «Select photos» |
| H-10 | Menor | §1 y D-03 presentaban `GridCells.Adaptive(104.dp)` como cambio (ya existe) y A-05 como decisión del propietario | §1 y D-03 reescritos (se conserva; se añaden margen, separación y recorte); A-05 pasa a «como hoy», decisión delegada al redactor |
| H-11 | Menor | D-04 descartaba «pedir un slot de icono a la 019 (fuera del inventario)» pese a que `leadingIcon` existe | Resuelto con H-02: D-04 cita `leadingIcon` y mantiene el apilado solo por el ancho de 360 dp |
| H-12 | Menor | T11 no listaba RF-001 ni `importAction_followsRemoteFlag` | Añadidos a T11 |
| H-13 | Menor | T05 tocaba cinco archivos de producción | Dividida: T05 (`GalleryDayLabel.kt` + `GalleryScreen.kt`) y T16 (`GalleryDayHeader.kt`, plurals ES/EN, cableado en `GalleryGrid`); T10 sin cambios de alcance |
| H-14 | Menor | RF-004 no tenía aserción unitaria de `hasSelection == true` | `selection_shareAndDelete` ampliada con `assertTrue(uiState.hasSelection)` (T11, §4) |
| H-15 | Menor | RNF-004 no tenía prueba automática | `selectAction_entersSelectionWithoutPhotos` afirma `storage.listCallCount == 1` tras `onStartSelection()`, marcar, desmarcar y `onScreenResumed()` (T11, §4, §9) |
| H-16 | Menor | La 019 (§7, A-04, R-01) deja a la 022 decidir sobre los tres títulos de la galería que heredan los 28 sp sin pasar por el catálogo (ficha, diálogo de compartir, estado vacío) y la 022 los declaraba intactos | RF-011 y A-11 en spec; HU-03, A-04 y A-07 reescritas; `titleMedium` en §1, §2, §3, §4, D-08 y riesgo 9; T06 y T09 ampliadas, T17 nueva; T14 y T15 con RF-011 |
| H-17 | Menor | La dependencia de la 019 faltaba en la cabecera del plan, al contrario que en 020 y 021 | Línea «Depende de» en la cabecera |

`python .agents/skills/sdd-workflow/scripts/validate.py --feature 022` → «1 funcionalidades revisadas: 0 errores, 0 avisos.» El estado de los tres artefactos sigue en Borrador: solo el propietario aprueba.

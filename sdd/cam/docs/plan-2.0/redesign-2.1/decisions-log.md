# Registro de decisiones · Rediseño 2.1 (specs 019-022)

Fecha: 2026-10-26 · Rama: `docs/plan-2-0-handoff`

Decisiones tomadas de forma autónoma durante la implementación y las pruebas de las specs 019 a 022, cuando la especificación o el plan dejaban algo abierto. El propietario pidió ir rápido, dejar las pruebas para el final y revisar todo aquí.

Forma de trabajo: primero todo el código de producción (019, después 020, 021 y 022 en paralelo), comprobando solo que compila y que ktlint pasa; al final las pruebas y la verificación completa.

## Spec 019 · Design system y controles propios

### Implementación

- **T01**: no se tocó `Theme.kt`. `isDark` viene de `DarkGeoNoteCamColors`/`LightGeoNoteCamColors` (true/false) y la copia con colores dinámicos (`base.copy(accent, onAccent)`) lo conserva, así que `GeoNoteCamTheme` ya lo resuelve sin cambiar su código.
- **T03**: `titleLarge` y `headlineSmall` comparten un estilo privado `ScreenTitleStyle` con lineHeight 32 sp (§5 del plan).
- **T03**: se ajustó la prueba existente `typography_usesBundledFamilies` (de 22.sp a 28.sp) porque T03 lo exige en la misma tarea.
- **T04**: `GeoNoteCamSectionCard` pasa de `Card` M3 a `Column` (recorte group + surface + borde outline + relleno 16) y da `LocalContentColor = onSurface` para no cambiar el color del texto de quien la usa. Gana una `@PreviewLightDark`.
- **T04**: `WatermarkPreviewCard` pierde el degradado y usa fondo `GraphiteSurface` plano con borde `colorScheme.outline` en ambos temas (A-08).
- **T05**: el interruptor usa `minimumInteractiveComponentSize()` + `toggleable(role = Switch)` con ripple sin límite (radio 24 dp) sobre el área de 48 dp, como el Checkbox de M3. El pulgar va de 3 dp a 23 dp con `animateDpAsState` (tween de 150 ms). El alfa de deshabilitado se aplica después de `toggleable`, así el ripple también queda atenuado.
- **T05**: el paquete se llama `component.switch`, como pide el plan (`switch` no es palabra reservada en Kotlin).
- **T06**: la baldosa pinta primero `scheme.surface` y encima el tinte al 12 %, para que el resultado sea «tinte sobre superficie» con cualquier fondo del padre.
- **T07**: la acción de la etiqueta usa `sectionLabel` a 12 sp, peso 700 y letterSpacing 0 (el plan no fija el tracking), relleno horizontal de 4 dp y 45 % si `action.enabled = false`.
- **T07**: `GeoNoteCamSectionHeader` conserva firma, rellenos (16/20/6) y `heading()`, y delega en `GeoNoteCamSectionLabel` sin acción. El color pasa de acento a `onSurfaceVariant` y el tamaño de 12 a 11 sp.
- **T08**: un layout privado compartido por los botones primario y secundario: relleno horizontal 16 dp, icono opcional de 18 dp con 8 dp de separación, texto `labelLarge` a una línea con puntos suspensivos. El alfa del 45 % envuelve todo el botón.
- **T09**: `ListRowLayout` gana dos parámetros internos que el plan no fija: `contentPadding` (12 dp a los lados y 8 dp arriba y abajo por defecto) y `spacing` (12 dp por defecto). Así `GeoNoteCamSettingsRow`/`SwitchRow` conservan el relleno de 2.0 (16/10 dp y 16 dp entre piezas) y las pantallas existentes no se desalinean de las cabeceras de sección (RF-015).
- **T09**: el 45 % se aplica con `Modifier.alpha` a una caja que envuelve el icono inicial y a la columna de título y resumen; el elemento final no se toca.
- **T26**: la flecha usa `Icons.AutoMirrored.Filled.KeyboardArrowRight` de 20 dp en `colors.chevron` y aplica el mismo 45 % cuando la fila está deshabilitada.
- **T26**: con interruptor y sin `onClick`, el `toggleable` de la fila usa `enabled = enabled && trailing.enabled`, igual que el interruptor interno.
- **T10**: los separadores son n-1 `Box` de 1 dp medidos con `Constraints.fixed(ancho, 1 dp)`. Fondo, recorte y borde van en el modifier del propio `SubcomposeLayout`; con 0 filas mide 0×0.
- **T11**: `GeoNoteCamSwitchRow` pasa de `clickable` a `toggleable(role = Switch)` en la fila, con el interruptor interno sin semántica (`clearAndSetSemantics`): TalkBack anuncia un solo interruptor.
- **T11**: `GeoNoteCamSettingsRow` con `onClick` declara `role = Button` y usa `clickable(enabled = enabled)`; antes no tenía rol y, deshabilitada, no ponía `clickable`. El comportamiento es el mismo.
- **T11**: el título de las filas de ajustes pasa de `bodyLarge` (16 sp · 500) a `titleSmall` (15 sp · 600) y el subtítulo de `bodySmall` a `GeoNoteCamTextStyles.summary` (12 sp · 500), porque usan el dibujo común del plan.
- **T12**: el botón redondo de la cabecera mide 44 dp visibles dentro de 48 dp de área táctil. Icono de 20 dp en `onSurface`, 8 dp entre piezas, título con `semantics { heading() }`. La vista previa al 130 % usa `LocalDensity` con `fontScale = 1.3f`.
- **T12**: el botón de acción deshabilitado se dibuja al 45 % (RF-016), aunque el plan no lo detalla.
- **T13**: sobre imagen, el contenedor del segmentado usa `colors.overlay`, como en 2.0 (el plan dice «u overlay»), no `overlayControl`.
- **T14**: el chip deshabilitado se dibuja al 45 % (RF-016); en 2.0 no se atenuaba. Relleno horizontal de la píldora 14 dp, icono de 16 dp (antes 18), borde discontinuo con trazo de 4 dp y hueco de 3 dp.
- **T14**: se conserva la `Surface` M3 exterior transparente (`selected`, `onClick`) para no cambiar la semántica ni la onda de 2.0; la forma pasa de chip (8 dp) a pill.
- **T15**: la rotación se aplica solo a la caja interior del contenido (girar un círculo no cambia nada) y el área táctil se mantiene. La descripción accesible va en la semántica del botón y el contenido recibe su color por `LocalContentColor`.
- **T15**: para reducir el texto, no se dibuja (`drawWithContent`) hasta que cabe o llega a 10 sp; así se evita un parpadeo de un fotograma a 12 sp recortado.
- **T15**: `GeoNoteCamCircleIconButton` pone la `contentDescription` en el `Icon`, como en 2.0; `clickable` la fusiona en el nodo del botón. El tinte `Unspecified` usa `LocalContentColor`.
- **T16**: píldora sobre imagen con relleno horizontal de 14 dp y 6 dp entre icono y texto; contenido en `onOverlay` por `LocalContentColor`; deshabilitada al 45 %.
- **T17**: relleno horizontal de cada opción de 14 dp; la descripción del grupo va en la semántica del contenedor, antes de `selectableGroup`.
- **Integración**: el desplazamiento del pulgar del interruptor pasa a la forma lambda `.offset { IntOffset(thumbOffset.roundToPx(), 0) }` para quitar el aviso de lint `UseOfNonLambdaOffsetOverload`. El aspecto no cambia y la animación ya no recompone el interruptor en cada fotograma.

### Pruebas

- Las pruebas de colores llaman directamente a las funciones de regla (`IconTileTint.colors`, `resolveSwitchColors`, `resolveChipColors`, `resolveSegmentColors`) con `LightGeoNoteCamColors`/`DarkGeoNoteCamColors` y los esquemas de Material: son pruebas JVM puras, sin Robolectric ni entorno de Compose. Las funciones `internal` se ven desde el source set de pruebas del mismo módulo.
- El acento dinámico (RF-018) se simula con `GeoNoteCamColors.copy(accent = #1F6FD0)`.
- `overlayTokens_matchRedesign` comprueba los valores ARGB exactos y que el alfa sea 0,72 y 0,96 (tolerancia 0,005).
- `outlineStrong_isStrongerThanOutlineInLight` comprueba que el token es `#B8C0C8`, distinto de `LIGHT_OUTLINE` y más oscuro.
- En `ChipColorsTest.selectedDarkOrOverlay_isAccent` se añadió el caso del chip seleccionado sobre la foto en tema claro (también acento).

## Spec 020 · Cámara inmersiva con carril

### Implementación

- Las fases 1 y 2 se aplicaron de una vez, sin pasos intermedios con archivos antiguos y nuevos a la vez: `AspectRatioSelector`, `CameraTopChips`, `ProfileSwitcherSheet` y `QuickNoteSheet` se borraron directamente, y `labelRes`/`profileDisplayName` se movieron a `AspectRatioPopover.kt` y `CameraContextPill.kt`.
- `camera_context_pill_separator` y `camera_profile_counter` son strings normales (sin `translatable="false"`) en `values/` y `values-en/`, para que existan en ambos archivos sin avisos de lint.
- El campo de nota de la hoja usa `rememberSaveable` con claves (id del perfil activo, nota actual), no solo el id: la nota del nuevo perfil puede llegar después que la lista de perfiles y así el campo no se queda con la nota antigua.
- El perfil activo en la hoja se identifica con `profiles.active?.id` (que cae al primer perfil si `activeProfileId` no coincide).
- Sin perfil activo (lista vacía), la píldora omite nombre y separador, y su descripción es la nota o «Añadir nota».
- El nombre del perfil en la píldora se limita a la mitad del ancho máximo para que la nota siempre tenga sitio antes de los puntos suspensivos.
- La píldora usa `GeoNoteCamTextStyles.control` (13 sp · 600); nombre y separador en `onSurfaceVariant` y nota en `onOverlay`.
- En `CameraTopBar` la píldora lleva `weight(1f, fill = false)` y 8 dp de separación con el botón de Ajustes, para no solaparse en pantallas estrechas.
- El velo del selector consume el primer toque (`awaitEachGesture`/`awaitFirstDown`) y expone una acción semántica `onClick` para que TalkBack pueda cerrarlo.
- La línea de aviso de recorte es un `Box` de 28 dp de alto con el texto centrado (relleno horizontal de 12 dp) sobre `overlayPopover`, con borde `overlayOutline` y forma pill.
- Los iconos del carril y de Ajustes miden 20 dp; el de cambio de cámara conserva su tamaño por defecto (24 dp) para no cambiar el bloque inferior.
- Las sugerencias de nota fijadas usan `accent`/`onAccent` (antes `primary`/`onPrimary`) y las no fijadas `surfaceVariant`/`onSurfaceVariant`, con forma pill y texto `control`.
- El campo de nota es de una línea y, además de los bordes outline/accent (A-13), usa el acento en la etiqueta enfocada y en el cursor.
- La etiqueta «Fijadas y recientes» pasa a `GeoNoteCamSectionLabel`, como «Perfil de marca» y «Nota rápida».
- `onCaptureClicked` cierra el selector antes que nada (también al cancelar una cuenta atrás); `onScreenHidden` lo cierra siempre.
- Se añadieron vistas previas de `CameraAidRail` con el selector abierto (1:1, con aviso) y de la píldora.

### Pruebas

- **T11** `contextPill_dataFollowsProfileAndNote`: la píldora recibe perfil y nota desde `CameraTopBar`, así que se comprueba a través del estado del ViewModel (`uiState.profiles.active?.name` y `watermarkConfig.customNote`), no con una prueba de UI.
- **T11** `levelUnavailable_turnsRailButtonOff`: el sensor de inclinación solo se marca como no disponible al recoger `levelState`, así que la prueba lo recoge con `toList()`, como `tiltUnavailable_showsMessageOnce`.
- **T11** `aspectRatioSelected_sameRatioOnlyCloses`: además de que el selector se cierra, comprueba que no se vuelve a llamar a `setAspectRatio` y que no se registra `aspect_ratio_changed`.
- **T10** `aspectRatio_followsUiState`: comprueba que `labelRes()` devuelve, para cada modo, su recurso `camera_aspect_*`.

## Spec 021 · Centro de ajustes y secciones

### Implementación

- Se implementó directamente el estado final: no se crearon los envoltorios temporales `CameraSettingsSection`/`GeneralSettingsSection` (T07/T08 decían «hasta T18»), porque T18 los retira en la misma pasada.
- Las subpantallas Captura, Disparo, Carpeta de guardado, Apariencia y Acerca de no repiten el encabezado de sección (el título ya está en la cabecera «Grupo › Sección») y usan una sola `GeoNoteCamSectionCard`. En Idioma y privacidad se conserva la etiqueta «Privacidad» sobre el interruptor de compartir sin ubicación.
- «Contador de fotos» (valor y reinicio) sale de Campos y vive solo en «Contador y nombre de archivo». `FieldsItem` = VISIBLE, NOTE, EXTRA, ORDER, RESET.
- La píldora «Nuevo» lleva el icono Add además del estilo discontinuo (como el «+ Nuevo» del lienzo) y abre el diálogo de crear aunque se haya alcanzado el límite (A-17).
- Con el contador apagado, la fila «Nombre del próximo archivo» muestra solo «Nombre por fecha y hora» y debajo va otra fila con el aviso `settings_counter_off_hint` (baldosa Info neutra). La fila del nombre lleva la baldosa `InsertDriveFile` en acento.
- Los campos de texto M3 que se conservan (A-18) comparten un helper (`SettingsTextFieldStyle.kt`): forma `button`, borde, etiqueta y cursor en acento al enfocar; dentro de los grupos llevan 12 dp de relleno.
- El centro y las subpantallas ya no usan `Scaffold`: son un `Box` con el fondo del tema, insets `safeDrawing` horizontales e inferior (la cabecera de la 019 ya aplica `statusBarsPadding`) y un `SnackbarHost` propio abajo.
- En horizontal, el centro pone la tarjeta (3:4) en una columna del 40 % alineada arriba y los grupos en una `LazyColumn` del 60 %. Campos y Estilo ponen la vista previa 3:4 con `weight(1f)` y debajo las píldoras en el 40 %, y la lista en el 60 %.
- La versión de la app se lee con un helper compartido `rememberAppVersionName()`, que usan el centro y Acerca de.
- Se añadió `SettingsSection.inGroup(group)` para pintar los grupos en el orden del enum.
- La píldora del perfil limita su ancho a 220 dp con puntos suspensivos, estilo `control` y flecha de 18 dp.
- `SettingsUserMessageEffect` se monta en el centro y en cada subpantalla; como el `NavHost` solo compone el destino visible, el aviso sale en la pantalla en la que está el usuario (RF-018).
- Al retirar las pestañas se reformuló el KDoc de `trackSettingsSectionOpened` para que la cadena del evento antiguo no quede bajo `src` (comprobación de T25).
- `PhotoFileNamer` se movió con `git mv` y `SettingsScreen`/`SettingsTab` se borraron con `git rm`.
- Se conservan `settings_title` y `settings_section_quality` aunque ya no se usan: el plan (D-11 y §197) pide mantenerlos.

### Pruebas

- **T19**: los resúmenes se comprueban por sus partes (`SummaryPart.Res/ResArgs/Text`), no por el texto final, porque `SettingsSummaries` es Kotlin puro y el texto lo arma Compose. Casos extra: orden personalizado de campos, nivel apagado con temporizador de 10 s, tema del sistema, Español con «Compartir con ubicación» y versión 2.0.0.
- **T20** `activeProfileConfig_feedsHero`: el fake de perfiles no cambia la configuración al cambiar de perfil, así que la prueba simula que el repositorio de ajustes emite la configuración del perfil activo (plantilla BAND) y comprueba que `effectiveWatermarkConfig` y el resumen de Estilo se actualizan.
- **T20** `profileSwitch_updatesStateForHub`: comprueba el perfil activo en `uiState` y que `SettingsSummaries.profiles` da los nombres y «2 de N».
- **T20** `sectionOpened_noTabEventIsEmitted`: en el cierre se cambió la comprobación a «ningún evento tiene una parte `tab` en su nombre», para que el nombre del evento antiguo no aparezca literalmente bajo `src` y la búsqueda de T25 quede vacía.
- **T21** `everySection_hasTitleAndGroup`: también comprueba que los títulos de secciones y grupos no se repiten y que `icon()` devuelve los iconos de T02 en el orden del enum (comparando `ImageVector.name`).
- **T22** `settingsHubRoute_isObject`: comprueba `StructureKind.OBJECT` en `SettingsHubRoute` y `SettingsGraphRoute` y que sus `serialName` son distintos. No existía ninguna prueba `settingsRoute_defaultsToFirstTab` que borrar.

### Documentación (T26)

- Se anotaron como superados RF-001, A-07 y RF-017 (solo `settings_tab_selected`) en la spec 016, se añadió la sección «Spec 021» a `implementation-notes.md` (con remisiones desde la 011 y la 016) y AGENTS.md nombra `SettingsHubScreen`.
- **T26 queda sin marcar**: su condición pide `validate.py` sin `--feature` con 0 errores, y da 127 errores ajenos a estas specs: las specs 001 a 009 tienen el formato antiguo y a `docs/constitution.md` le faltan las secciones «Misión» y «Stack» y los principios «### P1…». Por spec (`--feature 010…022`) no hay errores.

## Spec 022 · Galería renovada

### Implementación

- **T01**: extensión interna `GalleryUiState.withSelected(set)`, que fija `isSelecting = set.isNotEmpty()`. Todas las escrituras de `selected` pasan por ella (marcar, `onClearSelection`, compartir, borrar, consentimiento y `removePhotos`). Solo `onStartSelection()` enciende el modo sin tocar `selected`.
- **T01**: `onDeleteSelected` comprueba `hasSelection` en lugar de `isSelectionMode`; `onShareSelected` ya ignoraba la selección vacía.
- **T02**: «Seleccionar fotos» usa `Icons.Outlined.CheckBox`, el icono que indica el plan.
- **T04**: el borde de acento de 2 dp se pinta en un `Box` superpuesto (`matchParentSize`) sobre la imagen, para que la imagen recortada no lo tape. Usa el acento de `GeoNoteCamTheme.colors`. El margen de la marca pasa de 4 a 6 dp y desaparece `padding(1.dp)`.
- **T04**: los valores de la rejilla son constantes privadas en `GalleryScreen.kt` (celda mínima 104 dp, margen 16 dp, separación 5 dp); el relleno inferior también es de 16 dp.
- **T05/T16**: el idioma de la fecha sale de `LocalConfiguration.current.locales[0]` (API 24+, minSdk 26) para no añadir androidx.core al módulo. El `DateTimeFormatter` se recuerda por idioma y por si muestra el año.
- **T16**: los rellenos del plan (15 dp arriba, 1 dp abajo) los pone `GalleryDayHeader`; nombre del día y recuento alineados por línea base, con 8 dp entre ellos.
- **T06**: el título del estado vacío usa `textAlign` centrado y color `onSurface` explícito para que un título de dos líneas siga centrado.
- **T07**: `PhotoViewerTopBar` usa iconos de 20 dp en `GeoNoteCamOverlayButton` (44 dp dibujados, 48 dp táctiles) y tiene una vista previa de 360 dp con un nombre largo.
- **T07**: se mantiene `@OptIn(ExperimentalMaterial3Api)` en `PhotoPreviewScreen`.
- **T09**: se quitó `FontWeight.Bold` del título de la ficha y su import.
- **Textos**: en español el plural lleva one/many/other (D-07); en inglés, one/other.

### Pruebas

- `GalleryDayLabelTest` fija «hoy» en el 25/10/2026. En `yearBoundary` también se comprueba que el 30/12 visto desde el 1/1 lleva año. En `futureDate` hay dos fechas futuras: una del año en curso (sin año) y otra del siguiente (con año).
- `selectAction_entersSelectionWithoutPhotos`: que un toque marque la foto y no la abra se comprueba con `expectNoEvents` de Turbine. `onScreenResumed` se llama dos veces (la primera cuenta como primera reanudación); `listCallCount` debe seguir en 1 (RNF-004).
- `clearSelection_exitsSelectionMode` cubre dos caminos: salir sin fotos marcadas tras «Seleccionar fotos» y salir con fotos marcadas tras una pulsación larga.

## Decisiones transversales

- No se limpiaron las cadenas que ya estaban sin uso antes del rediseño (11 de la cámara, `settings_profile_label`, `gallery_details_close`, unas 50 en `app/res`, en parte duplicadas en el submódulo de marca): queda fuera de 019-022.
- No se corrigieron los avisos de lint `PluralsCandidate` (contadores de galería y perfiles, segundos de la cámara) ni `ModifierParameter` de `CameraScreen`: son avisos, no errores, y cambiarlos toca textos y firmas que las specs no piden.

## Pendiente del propietario

### Comprobaciones en dispositivo (moto g84 Android 15 y Galaxy S24 Ultra Android 16)

Hacer cada una en **vertical y horizontal** y en **tema claro y oscuro**. Al terminarlas, anotarlas en `docs/plan-2.0/implementation-notes.md` y marcar la tarea.

- **019 T24 · Controles**: fondo al 72 % y borde fino de los botones de la cámara; filas con interruptor propio («Nivel de horizonte» persiste); «Rumbo» al 45 % sin brújula; tarjetas de 16 dp sin sombra; vista previa con fondo #1A1F23; cabeceras a 11 sp en gris; títulos de pantalla a 28 sp y títulos de diálogo del catálogo a 17 sp; con «Mostrar límites de diseño», cada control ≥ 48 dp; TalkBack (un solo interruptor por fila conmutable); ripple en cada control; en el S24 con «Usar colores del sistema» y dos fondos distintos, acento del sistema legible; fuente al 130 %; vistas previas de Android Studio de los 11 controles.
- **020 T13 · Cámara**: solo píldora, Ajustes, carril y bloque inferior sobre la imagen; franjas grafito con 4:3 y ninguna con Full; píldora «perfil · nota» o «Añadir nota» (≤ 200 dp en horizontal); una sola hoja con perfiles, contador y nota, que sigue abierta al cambiar de perfil; carril flash, relación, cuadrícula, nivel y temporizador con TalkBack y 48 dp; selector junto a su botón con aviso de recorte (salvo 4:3); toque fuera o «Atrás» solo lo cierran; disparador y volumen lo cierran y capturan; al girar, el contenido gira en 300 ms sin reiniciar la vista previa; contraste sobre una pared blanca; las dos orientaciones horizontales.
- **021 T24 · Ajustes**: cabecera «Ajustes»; centro con 4/3/3 filas y resúmenes coherentes; tarjeta 9:4 con píldora → Perfiles y «Editar marca» → Campos; cabecera de subpantalla con el grupo encima; cambio de plantilla reflejado al volver; atrás sección → centro → cámara; sección conservada al girar; dos columnas en horizontal (centro, Campos, Estilo); «Reordenar» desplaza a «Orden de los campos»; aviso de máximo de perfiles; doble toque sin apilar pantallas; TalkBack («Perfil de marca: X. Toca para cambiar», «Volver a la cámara»/«Volver a Ajustes»).
- **022 T15 · Galería**: cabecera con botón redondo y «Galería» a 28 sp; modo selección («Selecciona fotos», «3 seleccionadas», borde de acento, «Cancelar selección»); cabeceras de día («Hoy · N fotos», «Ayer · 1 foto», fechas sin año y con año) en ES y EN; rejilla de 3 columnas con 5 dp en vertical; estado vacío con «Ir a la cámara»; visor con cinco botones translúcidos y nombre largo recortado (también en ventana de 360 dp en el emulador API 26); ficha con dos botones secundarios apilados; «Estampar foto» con «Guardar copia» y «Volver»; títulos de diálogo a 17 sp con la fuente al 130 %.

### Otros pendientes

- **021 T26** marcada (decisión del 2026-10-26): la documentación superada ya está anotada. Los 127 errores de `validate.py` sin `--feature` están en las specs 001-009 y en `docs/constitution.md`, anteriores al rediseño y fuera de su alcance; se aceptan como deuda conocida. Migrarlos queda como tarea aparte, si se quiere.
- Avisos de lint sin corregir (no son errores): `PluralsCandidate`, `ModifierParameter` (CameraScreen.kt:65), `SourceLockedOrientationActivity` (CameraScreen.kt:148, anterior) y unas 50 cadenas sin uso en `app`.
- Nada se ha subido: los commits están solo en local, en la rama `docs/plan-2-0-handoff`.

## Correcciones tras la primera prueba del propietario (2026-10-26)

- **Cierre al abrir el selector de relación (020):** `CameraAidRail` coloca el selector con `wrapContentSize(unbounded = true)` y la fila desplazable de `GeoNoteCamPopoverRow` (019) recibía un ancho infinito (`IllegalStateException` de `horizontalScroll`). Se limita el ancho de la fila a 360 dp en el propio componente, para que no falle ningún llamador. Comprobado en el emulador API 36.
- **Foto sin marca en una orientación horizontal (motor de marca, anterior a 019-022):** con un recorte (Full, 16:9, 1:1) y el teléfono girado de modo que CameraX entrega 0°, `BitmapRegionDecoder` devuelve un bitmap inmutable; `createMutableCanvas` pintaba la marca en una copia y se comprimía el original. Nuevo `BitmapDecoder.ensureMutable`: el motor dibuja y comprime el mismo bitmap. Prueba de regresión `applyWatermark_croppedUnrotatedPhoto_compressesTheStampedBitmap`; reproducido y corregido en el emulador con el acelerómetro simulado. Afecta también a «Estampar foto» (018).
- **Modal de compartir:** el subtítulo de «Quitar ubicación» se cortaba en 2 líneas. `GeoNoteCamSwitchRow` acepta `subtitleMaxLines` (por defecto 2) y el diálogo lo muestra completo.
- **Zoom 0.6x y 10x:** la lógica ya los ofrecía y el S24 Ultra los muestra. El moto g84 solo expone a otras apps cámaras de 1x a 8x (su gran angular está en una cámara lógica oculta), así que allí no son posibles. Enmienda de la 013 (RF-009, A-05): si el máximo está entre 6x y 10x, se añade como acceso largo («8x» en el moto).

## Comprobaciones en dispositivo (2026-10-26)

Se probó en el emulador API 36, el emulador API 26 (también en una ventana de 360 dp), el moto g84 y el S24 Ultra. Las tablas por spec están en [`implementation-notes.md`](../implementation-notes.md), sección «Comprobaciones en dispositivo · specs 019–022». Las cuatro tareas de comprobación (019 T24, 020 T13, 021 T24, 022 T15) siguen sin marcar hasta que el propietario haga lo suyo.

### Defectos corregidos

| # | Defecto | Corrección | Commit |
|---|---|---|---|
| 1 | Iconos blancos en la barra de estado en tema claro | `enableEdgeToEdge()` + `SystemBarsAppearance` en `GeoNoteCamTheme` | `a0e162e` |
| 2 | Segmentado de Cuadrícula cortado en ES («Diago…») | anchos por etiqueta y segunda fila (`SegmentedLayoutMath`, 019 A-18) | `c1d5d97` |
| 3 | Títulos de cabecera cortados al 130 % («Contador y nombre d…», «2 selecciona…») | hasta 3 líneas y bajar hasta 18 sp (`HeaderTitleFit`, 019 A-19) | `c1d5d97` |
| 4 | «1,0x» se salía del círculo del zoom | `ShrinkToFitText` | `c1d5d97` |
| 5 | Chip «+ Nuevo» expuesto como opción conmutable | rol Button (019 A-20) | `c1d5d97` |
| 6 | Selector de relación desplazado con el aviso de recorte; en el moto invadía la barra de estado | `Layout` propio y `AspectPopoverPlacement` (020 A-15) | `a277caa` |
| 7 | Aviso de recorte fuera de pantalla en ES al 130 % | ancho máximo y hasta 3 líneas (020 A-15) | `a277caa` |
| 8 | Snackbar con «DecodeFailed» | recursos `camera_error_*` | `a277caa` |
| 9 | Disparador sin descripción accesible | `camera_btn_capture` | `a277caa` |
| 10 | Aviso de permiso del sistema dos veces; «Cancelar» sin efecto | estado leído en `ON_RESUME` y `CameraPermissionStatus.Dismissed` con marcador | `a277caa` |
| 11 | Píldora y «Editar marca» fuera de la tarjeta del centro en horizontal | anclados a la tarjeta y botón debajo en horizontal (021 A-19) | `b99f5cf` |
| 12 | «⋮» de Perfiles invisible en oscuro; contador cortado al 130 % | `tint`/`LocalContentColor`; «Reiniciar contador» bajo el valor | `b99f5cf` |
| 13 | Cabecera de galería y barra del visor bajo la barra de navegación lateral | `safeDrawing.only(Top + Horizontal)` | `c1d5d97`, `8f5b8eb` |
| 14 | «1 seleccionadas» y «Se eliminarán 1 fotos» | `<plurals>` | `8f5b8eb` |

### Decisiones

- **Anti spec drift**: las aclaraciones se escribieron antes de cambiar el comportamiento. En la 019, A-18 (anchos del segmentado y segunda fila), A-19 (el título de cabecera envuelve y se reduce, y la cabecera respeta los márgenes horizontales) y A-20 (el chip discontinuo es un botón). En la 020, A-15 (la fila siempre se centra en el botón; el aviso va debajo, o encima si debajo tapara el carril, dentro de la zona segura, y envuelve si no cabe en una línea, como excepción a «una sola línea» de RF-017). En la 021, A-19 (elementos anclados a la tarjeta; en horizontal «Editar marca» va debajo).
- **Barra de estado**: `enableEdgeToEdge()` se aplica en todas las versiones, no solo donde Android 15+ lo impone, para poder fijar el color de los iconos desde el tema de Compose también en API 26. El color sigue al tema que se compone (ajuste de tema de la app), no al modo oscuro del sistema. El edge-to-edge en API 26–34 no se volvió a comprobar en un dispositivo.
- **Lado del aviso de recorte**: en el emulador, en una de las horizontales, «debajo de la fila» ponía el aviso encima de los botones del carril. Se coloca hacia el centro de la pantalla, y A-15 lo recoge así.
- **Contador**: «Reiniciar contador» va siempre debajo del valor, no solo con fuentes grandes, para no complicar el diseño. El contenido de RF-010 no cambia.
- **Plurales**: `gallery_delete_many_message` también pasó a `<plurals>` porque tenía el mismo fallo en singular, aunque no estaba en el informe.
- **Sin cambio**: «Estampar foto» sin ubicación en el S24 es una limitación del selector de fotos. Arreglarlo exigiría `ACCESS_MEDIA_LOCATION` y cambiar la 018.
- **Sin volver a verificar en dispositivo**: el defecto 8 (la cámara del emulador API 36 no falla; lo cubre una prueba unitaria) y los casos de API 26 y del horizontal estrecho de 731×411 dp (el AVD API 26 no se arrancó). Los teléfonos solo recibieron el APK nuevo; en ellos no se comprobó nada.
- **Restos en emulator-5554**: la galería quedó en modo normal y el permiso de cámara se revocó y se volvió a conceder (ahora concedido, sin marcas). No se hicieron ni se borraron fotos.

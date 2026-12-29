# Tareas 019: Lenguaje visual 2.1: controles propios

> **Estado:** Aprobado
> **Plan:** [plan.md](plan.md) · **Especificación:** [spec.md](spec.md)

> **Pruebas al final (A-01):** por decisión del propietario, las pruebas automáticas nuevas se escriben en la fase 5. Cada tarea de implementación termina cuando el módulo compila y `ktlintCheck` pasa; las que cambian componentes usados por las pantallas añaden la compilación de `:app` para demostrar RF-015; toda prueba existente que una tarea rompa se ajusta en esa misma tarea (T03), de modo que cada fase termina con `./gradlew :core:designsystem:testDebugUnitTest` en verde. Rutas base: `DS = core/designsystem/src/main/kotlin/com/oqaris/geonotecam/core/designsystem` y `DST = core/designsystem/src/test/kotlin/com/oqaris/geonotecam/core/designsystem` (se escriben completas en cada tarea). Los identificadores no se renumeran: T25 (fase 5) y T26 (fase 3) son las tareas añadidas en la revisión del 2026-10-26.

## Fase 1: Tokens del lenguaje

- [x] **T01** Ampliar la paleta y los colores semánticos con los tokens 2.1
  - Requisitos: RF-004, RF-007, RF-008, RF-009, RF-014, RF-016, RF-018
  - Archivos: `core/designsystem/src/main/kotlin/com/oqaris/geonotecam/core/designsystem/theme/ExpeditionPalette.kt`, `core/designsystem/src/main/kotlin/com/oqaris/geonotecam/core/designsystem/theme/Color.kt`, `core/designsystem/src/main/kotlin/com/oqaris/geonotecam/core/designsystem/theme/Theme.kt`
  - Hecho cuando: `./gradlew :core:designsystem:compileDebugKotlin` y `./gradlew ktlintCheck` terminan sin errores con `LIGHT_OUTLINE_STRONG`, `OVERLAY_CONTROL`, `OVERLAY_POPOVER`, `TINT_ALPHA`, `DISABLED_ALPHA` y los radios `RADIUS_GROUP_DP`, `RADIUS_TILE_DP`, `RADIUS_BUTTON_DP`, `RADIUS_SEGMENT_DP` y `RADIUS_PILL_DP` en la paleta; `isDark`, `overlayControl`, `overlayPopover`, `overlayOutline` (= `DARK_OUTLINE`, blanco al 14 %, en `DarkGeoNoteCamColors` y `LightGeoNoteCamColors`, A-14) y `chevron` (= `DARK_ON_SURFACE_VARIANT`, #9BA4AC, en ambos, A-17) en `GeoNoteCamColors`; `outlineStrong` claro en `#B8C0C8` (A-08) e `isDark` resuelto en `GeoNoteCamTheme`.

- [x] **T02** Añadir las formas y las medidas de los controles
  - Requisitos: RF-002, RF-003, RF-004, RF-011, RF-012, RF-014, RNF-001
  - Archivos: `core/designsystem/src/main/kotlin/com/oqaris/geonotecam/core/designsystem/theme/Shape.kt`, `core/designsystem/src/main/kotlin/com/oqaris/geonotecam/core/designsystem/theme/Spacing.kt`
  - Hecho cuando: `./gradlew :core:designsystem:compileDebugKotlin` y `./gradlew ktlintCheck` terminan sin errores con `GeoNoteCamShapeTokens.group/tile/button/segment/pill` y `NoteCamDimensions.switchWidth/switchHeight/switchThumb/iconTile/listRowHeight/overlayButton/overlayPill/pillHeight/buttonHeight/headerButton` (y `settingsRowMinHeight` intacto en 64 dp).

- [x] **T03** [P] Cambiar los títulos a 28 sp y añadir los estilos de resumen, control y etiqueta
  - Requisitos: RF-010, RF-011, RF-014
  - Archivos: `core/designsystem/src/main/kotlin/com/oqaris/geonotecam/core/designsystem/theme/Type.kt`, `core/designsystem/src/test/kotlin/com/oqaris/geonotecam/core/designsystem/theme/GeoNoteCamThemeTest.kt`
  - Hecho cuando: `./gradlew :core:designsystem:compileDebugKotlin`, `./gradlew :app:compileDevGmsDebugKotlin` y `./gradlew ktlintCheck` terminan sin errores con `titleLarge` y `headlineSmall` en Archivo 800 · 28 sp · −0,5 sp, `GeoNoteCamTextStyles.summary` (12 sp · 500), `control` (13 sp · 600) y `sectionLabel` (11 sp · 700 · 1,2 sp), y `./gradlew :core:designsystem:testDebugUnitTest` pasa con `typography_usesBundledFamilies` actualizada a `28.sp` (la prueba existente se ajusta en esta misma tarea para que la fase termine en verde, A-01). En el dispositivo: el título «Ajustes» y el de la galería se ven a 28 sp en extranegrita.

- [x] **T04** Quitar las elevaciones, fijar el título de diálogo y hoja y redondear las tarjetas a 16 dp
  - Requisitos: RF-013, RF-014, RF-015
  - Archivos: `core/designsystem/src/main/kotlin/com/oqaris/geonotecam/core/designsystem/component/card/GeoNoteCamSectionCard.kt`, `core/designsystem/src/main/kotlin/com/oqaris/geonotecam/core/designsystem/component/card/WatermarkPreviewCard.kt`, `core/designsystem/src/main/kotlin/com/oqaris/geonotecam/core/designsystem/component/dialog/GeoNoteCamAlertDialog.kt`, `core/designsystem/src/main/kotlin/com/oqaris/geonotecam/core/designsystem/component/sheet/GeoNoteCamBottomSheet.kt`
  - Hecho cuando: `./gradlew :core:designsystem:compileDebugKotlin`, `./gradlew :app:compileDevGmsDebugKotlin` y `./gradlew ktlintCheck` terminan sin errores, sin `Card` elevada en la tarjeta de sección, con `WatermarkPreviewCard` en radio 16 dp, fondo `GraphiteSurface` plano y borde `outline` (A-08), y con `tonalElevation = 0.dp` y título `MaterialTheme.typography.titleMedium` en `GeoNoteCamAlertDialog` y `GeoNoteCamBottomSheet` (A-04, D-10). En el dispositivo: Ajustes › Estilo muestra las tarjetas con esquinas de 16 dp y sin sombra, la vista previa con fondo #1A1F23 y borde fino también en tema claro, y el diálogo «Restablecer» en oscuro tiene el fondo #1A1F23 sin aclarado y el título a 17 sp.

## Fase 2: Controles básicos

- [x] **T05** Crear el interruptor propio con su regla de colores
  - Requisitos: RF-001, RF-016, RNF-001, RNF-002, RNF-005
  - Archivos: `core/designsystem/src/main/kotlin/com/oqaris/geonotecam/core/designsystem/component/switch/GeoNoteCamSwitch.kt`
  - Hecho cuando: `./gradlew :core:designsystem:compileDebugKotlin` y `./gradlew ktlintCheck` terminan sin errores con `GeoNoteCamSwitch`, `SwitchColors`, `resolveSwitchColors`, `toggleable(role = Switch)`, `minimumInteractiveComponentSize()`, transición del pulgar de 150 ms y `@PreviewLightDark`. En Android Studio: la vista previa muestra activado, desactivado y deshabilitado en claro y oscuro (46 × 26 dp, pulgar blanco, borde en el pulgar apagado).

- [x] **T06** [P] Crear la baldosa de icono con sus cuatro tintes
  - Requisitos: RF-002
  - Archivos: `core/designsystem/src/main/kotlin/com/oqaris/geonotecam/core/designsystem/component/tile/GeoNoteCamIconTile.kt`
  - Hecho cuando: `./gradlew :core:designsystem:compileDebugKotlin` y `./gradlew ktlintCheck` terminan sin errores con `IconTileTint`, `IconTileColors`, `IconTileTint.colors` y `GeoNoteCamIconTile` (36 dp, radio 10 dp, icono 20 dp) y `@PreviewLightDark`. En Android Studio: la vista previa muestra los tintes acento, información, éxito y neutro en claro y oscuro.

- [x] **T07** [P] Crear la etiqueta de sección con acción de texto opcional y hacer que la cabecera existente la use
  - Requisitos: RF-010, RF-015, RNF-001
  - Archivos: `core/designsystem/src/main/kotlin/com/oqaris/geonotecam/core/designsystem/component/settings/GeoNoteCamSectionLabel.kt`, `core/designsystem/src/main/kotlin/com/oqaris/geonotecam/core/designsystem/component/settings/GeoNoteCamSectionHeader.kt`
  - Hecho cuando: `./gradlew :core:designsystem:compileDebugKotlin`, `./gradlew :app:compileDevGmsDebugKotlin` y `./gradlew ktlintCheck` terminan sin errores con `SectionLabelAction`, `GeoNoteCamSectionLabel` (11 sp, mayúsculas, `onSurfaceVariant`; con `action`, fila de 48 dp con el texto de la acción a 12 sp · 700 en `colors.accent`, `clickable(role = Button)` y `minimumInteractiveComponentSize()`, A-15) y `GeoNoteCamSectionHeader` delegando sin cambiar su firma, y `@PreviewLightDark` con una etiqueta sola y otra con «CAMPOS VISIBLES · Reordenar». En el dispositivo: las cabeceras de Ajustes («CAMPOS ADICIONALES», «CAPTURA», «APARIENCIA») se ven a 11 sp en gris, ya no en naranja.

- [x] **T08** [P] Crear los botones primario y secundario
  - Requisitos: RF-012, RF-016
  - Archivos: `core/designsystem/src/main/kotlin/com/oqaris/geonotecam/core/designsystem/component/button/GeoNoteCamButtons.kt`
  - Hecho cuando: `./gradlew :core:designsystem:compileDebugKotlin` y `./gradlew ktlintCheck` terminan sin errores con `GeoNoteCamPrimaryButton` y `GeoNoteCamSecondaryButton` (40 dp, radio 12 dp, `minimumInteractiveComponentSize()`, deshabilitado al 45 %) y `@PreviewLightDark`. En Android Studio: la vista previa muestra «Guardar copia» en acento y «Cancelar» con borde, habilitados y deshabilitados, en claro y oscuro.

## Fase 3: Listas y cabecera de pantalla

- [x] **T09** Crear el dibujo común de fila
  - Requisitos: RF-004, RF-016, RF-017, RNF-001
  - Archivos: `core/designsystem/src/main/kotlin/com/oqaris/geonotecam/core/designsystem/component/list/ListRowLayout.kt`
  - Hecho cuando: `./gradlew :core:designsystem:compileDebugKotlin` y `./gradlew ktlintCheck` terminan sin errores con `ListRowLayout` (internal; `heightIn(min = minHeight)`; título `titleSmall` a 2 líneas con elipsis; resumen `summary` o `dataSmall` si `summaryMonospace`, a `summaryMaxLines` líneas con elipsis, 1 por defecto; con `enabled = false` el alfa del 45 % se aplica solo a `leading`, título y resumen, nunca al remate) y una `@PreviewLightDark` privada con una fila con resumen largo recortado, una con resumen a dos líneas, una sin resumen y una deshabilitada.

- [x] **T26** Crear la fila de lista tipada con sus dos modos de semántica
  - Requisitos: RF-004, RF-016, RF-017, RNF-001, RNF-002
  - Archivos: `core/designsystem/src/main/kotlin/com/oqaris/geonotecam/core/designsystem/component/list/GeoNoteCamListRow.kt`
  - Hecho cuando: `./gradlew :core:designsystem:compileDebugKotlin` y `./gradlew ktlintCheck` terminan sin errores con `ListRowTrailing` (`None`, `Chevron`, `Switch(checked, onCheckedChange, enabled)`) y `GeoNoteCamListRow` (56 dp; flecha en `colors.chevron`; interruptor con `enabled = enabled && trailing.enabled`, que aplica su propio 45 % una sola vez; con interruptor y sin `onClick`, fila `toggleable(role = Switch)` e interruptor interno con `Modifier.clearAndSetSemantics { }`, un solo nodo accesible; con `onClick`, fila `clickable(role = Button)` e interruptor con semántica propia, dos nodos) y `@PreviewLightDark`. En Android Studio: la vista previa muestra una fila con flecha, una con interruptor sin acción, una con interruptor y acción, una sin remate, una con resumen monoespaciado («DCIM/GeoNoteCam») y una deshabilitada con interruptor.

- [x] **T10** [P] Crear el grupo de lista con separadores entre filas
  - Requisitos: RF-003
  - Archivos: `core/designsystem/src/main/kotlin/com/oqaris/geonotecam/core/designsystem/component/list/GeoNoteCamListGroup.kt`
  - Hecho cuando: `./gradlew :core:designsystem:compileDebugKotlin` y `./gradlew ktlintCheck` terminan sin errores con `GeoNoteCamListGroup` (`SubcomposeLayout`, radio 16 dp, borde 1 dp, `n − 1` líneas de 1 dp en `surfaceVariant`, nada con 0 filas) y `@PreviewLightDark`. En Android Studio: la vista previa muestra un grupo de 3 filas con 2 separadores y un grupo de 1 fila sin separadores.

- [x] **T11** Pasar la fila de ajustes y la fila con interruptor al dibujo común y al interruptor propio
  - Requisitos: RF-001, RF-015, RF-016, RF-017
  - Archivos: `core/designsystem/src/main/kotlin/com/oqaris/geonotecam/core/designsystem/component/settings/GeoNoteCamSettingsRow.kt`
  - Hecho cuando: `./gradlew :core:designsystem:compileDebugKotlin`, `./gradlew :app:compileDevGmsDebugKotlin` y `./gradlew ktlintCheck` terminan sin errores con `GeoNoteCamSettingsRow` y `GeoNoteCamSwitchRow` con sus firmas intactas sobre `ListRowLayout` (64 dp, `summaryMaxLines = 2`, icono plano de 24 dp en `onSurfaceVariant` como hoy y sin baldosa, `GeoNoteCamSwitch` en el remate; A-05). En el dispositivo: Ajustes › Cámara «Nivel de horizonte» muestra el interruptor propio y sigue guardando la preferencia; Galería › Compartir «Quitar ubicación» usa el interruptor propio y muestra el subtítulo completo en dos líneas («…La marca visible no cambia») en un ancho de 360 dp; Ajustes › General «Usar colores del sistema» y «Licencias» conservan sus dos líneas de subtítulo; Ajustes › Campos «Rumbo» sin brújula se ve al 45 % y no responde.

- [x] **T12** [P] Crear la cabecera de pantalla con botón atrás, etiqueta superior y acciones
  - Requisitos: RF-011, RF-017, RNF-002, RNF-004
  - Archivos: `core/designsystem/src/main/kotlin/com/oqaris/geonotecam/core/designsystem/component/header/GeoNoteCamScreenHeader.kt`
  - Hecho cuando: `./gradlew :core:designsystem:compileDebugKotlin` y `./gradlew ktlintCheck` terminan sin errores con `ScreenHeaderAction` y `GeoNoteCamScreenHeader` (`heightIn(min = NoteCamDimensions.headerButton)` con `statusBarsPadding()` y botones centrados verticalmente, botón atrás redondo de 44 dp con `backIcon`, `eyebrow` opcional, título `titleLarge` a 1 línea con elipsis y nunca recortado en alto, acciones como botones redondos iguales) y `@PreviewLightDark`. En Android Studio: la vista previa muestra «Galería» con dos acciones, «Campos» con la etiqueta «MARCA DE AGUA» y esa misma cabecera con `fontScale = 1.3f`, en claro y oscuro, sin recortar el título.

## Fase 4: Selectores y controles sobre imagen

- [x] **T13** Reestilizar el selector segmentado con su regla de colores
  - Requisitos: RF-005, RF-015, RF-018, RNF-001
  - Archivos: `core/designsystem/src/main/kotlin/com/oqaris/geonotecam/core/designsystem/component/segmented/GeoNoteCamSegmented.kt`
  - Hecho cuando: `./gradlew :core:designsystem:compileDebugKotlin`, `./gradlew :app:compileDevGmsDebugKotlin` y `./gradlew ktlintCheck` terminan sin errores con la firma intacta, `SegmentColors`, `resolveSegmentColors`, contenedor `surfaceVariant` de radio 12 dp sin borde y 48 dp de alto (6 dp vertical, 4 dp horizontal) que conserva `fillMaxWidth()`, segmentos de 36 dp con radio 9 dp que conservan `weight(1f)` (los 15 usos de Ajustes 2.0 e `ImportPhotoScreen` dependen de ello), texto `control` a 700 en el seleccionado y 600 en el resto. En el dispositivo: Ajustes › General «Tema» muestra en claro el segmento elegido blanco con borde y texto naranja, y en oscuro naranja con texto oscuro; Ajustes › Estilo «Tamaño» sigue cambiando la vista previa y los segmentos siguen repartiendo el ancho a partes iguales.

- [x] **T14** [P] Reestilizar el chip como píldora con los estilos contorno, relleno y discontinuo
  - Requisitos: RF-006, RF-015, RF-016
  - Archivos: `core/designsystem/src/main/kotlin/com/oqaris/geonotecam/core/designsystem/component/chip/GeoNoteCamChip.kt`
  - Hecho cuando: `./gradlew :core:designsystem:compileDebugKotlin`, `./gradlew :app:compileDevGmsDebugKotlin` y `./gradlew ktlintCheck` terminan sin errores con la firma intacta más `style: ChipStyle = Outlined`, `ChipColors`, `resolveChipColors` (contorno sobre imagen con fondo `overlayControl` y borde `overlayOutline`, A-14), píldora de 36 dp dentro de la superficie de 48 dp, borde discontinuo dibujado con `PathEffect.dashPathEffect` y `@PreviewLightDark` con los tres estilos. En el dispositivo: Ajustes › Campos muestra el perfil activo como píldora #15181B con texto blanco; la cámara muestra «4:3 · 16:9 · 1:1 · Full» y «Nota» como píldoras translúcidas con la elegida en naranja.

- [x] **T15** Crear el botón sobre imagen con sus tres estados y hacer que el botón circular lo use
  - Requisitos: RF-007, RF-015, RF-016, RNF-001
  - Archivos: `core/designsystem/src/main/kotlin/com/oqaris/geonotecam/core/designsystem/component/button/GeoNoteCamOverlayButton.kt`, `core/designsystem/src/main/kotlin/com/oqaris/geonotecam/core/designsystem/component/button/GeoNoteCamCircleIconButton.kt`
  - Hecho cuando: `./gradlew :core:designsystem:compileDebugKotlin`, `./gradlew :app:compileDevGmsDebugKotlin` y `./gradlew ktlintCheck` terminan sin errores con `GeoNoteCamOverlayButton` (44 dp; normal con `overlayControl` y borde `overlayOutline`; `expanded` con borde 1 dp `colors.accent` sobre el fondo translúcido, A-16; `active` en acento con prioridad sobre `expanded`; `rotationDegrees`, `containerColor`, `minimumInteractiveComponentSize()`; sobrecarga `GeoNoteCamOverlayButton(text, …)` que reduce el texto de 12 sp a 10 sp antes de recortarlo, D-14; `@PreviewLightDark` con icono, texto «4:3», abierto, activo, deshabilitado y texto largo «16:9») y `GeoNoteCamCircleIconButton` delegando con su firma intacta (`backgroundColor = Color.Unspecified`). En el dispositivo: los botones de flash, cuadrícula, nivel, temporizador y ajustes de la cámara y el de cambio de lente (excepción A-07) tienen el fondo al 72 % con borde fino, siguen funcionando y giran al poner el teléfono en horizontal sin que la vista de la cámara se reinicie.

- [x] **T16** [P] Crear la píldora sobre imagen
  - Requisitos: RF-008, RF-017
  - Archivos: `core/designsystem/src/main/kotlin/com/oqaris/geonotecam/core/designsystem/component/button/GeoNoteCamOverlayPill.kt`
  - Hecho cuando: `./gradlew :core:designsystem:compileDebugKotlin` y `./gradlew ktlintCheck` terminan sin errores con `GeoNoteCamOverlayPill` (40 dp, `overlayControl`, borde `overlayOutline` (A-14), icono opcional de 16 dp con `leadingIconTint`, `content` en `RowScope`, `minimumInteractiveComponentSize()`) y `@PreviewLightDark`. En Android Studio: la vista previa muestra «Predeterminado · Obra Puente Norte» con el icono en naranja y una variante con texto largo recortado con puntos suspensivos, con el mismo aspecto en claro y en oscuro.

- [x] **T17** [P] Crear la fila de opciones emergente del carril
  - Requisitos: RF-009, RNF-001
  - Archivos: `core/designsystem/src/main/kotlin/com/oqaris/geonotecam/core/designsystem/component/popover/GeoNoteCamPopoverRow.kt`
  - Hecho cuando: `./gradlew :core:designsystem:compileDebugKotlin` y `./gradlew ktlintCheck` terminan sin errores con `GeoNoteCamPopoverRow<T>` (píldora de 48 dp con `overlayPopover` y borde `overlayOutline` (A-14), opciones de 36 dp con `selectable(role = RadioButton)` en `selectableGroup`, seleccionada en acento, desplazamiento horizontal si no caben) y `@PreviewLightDark`. En Android Studio: la vista previa muestra «4:3 · 16:9 · 1:1 · Full» con «4:3» en naranja sobre un fondo de foto.

## Fase 5: Pruebas y cierre

- [x] **T18** [P] Escribir las pruebas de los tintes de la baldosa de icono
  - Requisitos: RF-002, RF-018, RNF-006
  - Archivos: `core/designsystem/src/test/kotlin/com/oqaris/geonotecam/core/designsystem/component/IconTileTintTest.kt`
  - Hecho cuando: `./gradlew :core:designsystem:testDebugUnitTest` pasa con `accent_isTintAt12PercentOverSurface` (escenario RF-002 «baldosa de acento en tema claro»: contenedor `#E8640F` con alfa 0,12 e icono `#E8640F`), `infoAndSuccess_useSemanticTokens`, `neutral_usesSurfaceVariantAndOnSurfaceVariant` (escenario RF-002 «baldosa neutra»: `#E9ECEF` y `#5B6670`) y `accent_followsAccentToken` (acento dinámico, RF-018).

- [x] **T19** [P] Escribir las pruebas de los colores del interruptor
  - Requisitos: RF-001, RF-016, RF-018, RNF-006
  - Archivos: `core/designsystem/src/test/kotlin/com/oqaris/geonotecam/core/designsystem/component/SwitchColorsTest.kt`
  - Hecho cuando: `./gradlew :core:designsystem:testDebugUnitTest` pasa con `checked_usesAccentTrackAndWhiteThumb` (escenario RF-001 «activar en tema claro»: pista `#E8640F`, pulgar blanco sin borde), `unchecked_usesOutlineTrackAndBorderedThumb` (pista `#D5DAE0`, pulgar blanco con borde `#B8C0C8`), `darkUnchecked_usesTranslucentOutline` (escenario RF-001 «desactivar en tema oscuro»: pista blanco al 14 %) y `checked_followsAccentToken` (escenario RF-018: con acento azul la pista es azul).

- [x] **T20** [P] Escribir las pruebas de los colores del chip
  - Requisitos: RF-006, RNF-006
  - Archivos: `core/designsystem/src/test/kotlin/com/oqaris/geonotecam/core/designsystem/component/ChipColorsTest.kt`
  - Hecho cuando: `./gradlew :core:designsystem:testDebugUnitTest` pasa con `selectedLight_isOnSurfaceInverted` (escenario RF-006 «perfil seleccionado en tema claro»: `#15181B` con texto blanco), `outlinedLight_isSurfaceWithOutline` (fondo blanco, borde `#D5DAE0`, texto `#15181B`), `dashed_hasNoFillAndStrongDashedBorder` (escenario «chip discontinuo»: transparente, borde `#B8C0C8` discontinuo, texto `#5B6670`), `selectedDarkOrOverlay_isAccent` (escenario «chip seleccionado sobre la foto»: `#FF7A1A` con `#1A0E00`), `outlinedOverlay_usesOverlayControl` (fondo `#14181C` al 72 %, borde blanco al 14 % por `overlayOutline`, texto `#F2F4F5`, con el mismo resultado para `LightGeoNoteCamColors` y `DarkGeoNoteCamColors`, A-14) y `filled_usesSurfaceVariantWithoutBorder`.

- [x] **T21** [P] Escribir las pruebas de los colores del selector segmentado
  - Requisitos: RF-005, RNF-006
  - Archivos: `core/designsystem/src/test/kotlin/com/oqaris/geonotecam/core/designsystem/component/SegmentedColorsTest.kt`
  - Hecho cuando: `./gradlew :core:designsystem:testDebugUnitTest` pasa con `selectedLight_isSurfaceWithOutlineAndAccentText` (escenario RF-005 «tema claro»: blanco, borde `#D5DAE0`, texto `#E8640F`), `unselected_isTransparentWithOnSurface` (texto `#15181B`, sin fondo ni borde), `selectedDarkOrOverlay_isAccent` (escenario RF-005 «tema oscuro»: `#FF7A1A` con `#1A0E00`) y `unselectedOverlay_usesOnOverlay`.

- [x] **T22** [P] Ampliar las pruebas de tema a los estilos, formas y colores 2.1
  - Requisitos: RF-003, RF-004, RF-007, RF-008, RF-010, RF-011, RF-012, RF-013, RF-014, RNF-006
  - Archivos: `core/designsystem/src/test/kotlin/com/oqaris/geonotecam/core/designsystem/theme/GeoNoteCamThemeTest.kt`
  - Hecho cuando: `./gradlew :core:designsystem:testDebugUnitTest` pasa con `titleStyles_are28spExtraBold` (`titleLarge` y `headlineSmall`: Archivo, 800, 28 sp, −0,5 sp; escenario RF-014 «título de Ajustes» y RF-011), `sectionLabel_is11spBoldWithTracking` (RF-010), `summaryAndControlStyles_matchRedesign`, `groupShape_is16dp` y `tileShape_is10dp` (RF-003, RF-013), `buttonAndSegmentShapes_match` (RF-012, RF-005), `pillShape_isPill`, `listRowHeight_is56dp` (RF-004), `overlayOutline_isWhite14InBothThemes` (RF-007, RF-008, A-14) y `chevron_is9BA4ACInBothThemes` (RF-004, A-17), y las pruebas existentes del módulo (`ThemeResolutionTest`, `GeoNoteCamAdaptiveThemeTest`, `SliderMathTest`, `ZoomDialMathTest`, `RotatedBoundsTest`, `BitmapDecoderUtilsTest`) siguen en verde.

- [x] **T25** [P] Actualizar las pruebas de la paleta a los tokens 2.1
  - Requisitos: RF-007, RF-009, RF-014, RF-016, RNF-006
  - Archivos: `core/designsystem/src/test/kotlin/com/oqaris/geonotecam/core/designsystem/theme/ExpeditionPaletteTest.kt`
  - Hecho cuando: `./gradlew :core:designsystem:testDebugUnitTest` pasa con `radiusTokens_matchRedesign` (16 / 10 / 12 / 9 / 999, RF-014), `overlayTokens_matchRedesign` (`OVERLAY_CONTROL` al 72 % y `OVERLAY_POPOVER` al 96 %, RF-007 y RF-009), `disabledAlpha_is45Percent` (RF-016) y `outlineStrong_isStrongerThanOutlineInLight` (`LIGHT_OUTLINE_STRONG` = `#B8C0C8` distinto de `LIGHT_OUTLINE`, A-08), y las pruebas existentes del archivo (`darkTokens_matchPlan`, `lightTokens_matchPlan`, `semanticTokens_differFromAccent`, `dimensionTokens_matchPlan`) siguen en verde.

- [x] **T23** Ejecutar la suite completa y la validación SDD
  - Requisitos: RF-001, RF-002, RF-003, RF-004, RF-005, RF-006, RF-007, RF-008, RF-009, RF-010, RF-011, RF-012, RF-013, RF-014, RF-015, RF-016, RF-017, RF-018, RNF-004, RNF-005
  - Archivos: `specs/019-design-system-custom-controls/tasks.md`
  - Hecho cuando: `./gradlew testDebugUnitTest ktlintCheck lintDebug assembleDevGmsDebug assembleDevHmsDebug` termina sin errores (incluidas las pruebas de ViewModel de cámara, Ajustes y galería, que demuestran RF-015) y `python .agents/skills/sdd-workflow/scripts/validate.py --feature 019` da 0 errores.

- [x] **T24** Comprobar los controles en dispositivo, vertical y horizontal, claro y oscuro
  - Requisitos: RF-001, RF-002, RF-003, RF-004, RF-005, RF-006, RF-007, RF-008, RF-009, RF-010, RF-011, RF-012, RF-013, RF-014, RF-015, RF-016, RF-017, RF-018, RNF-001, RNF-002, RNF-003, RNF-004, RNF-006
  - Archivos: `docs/plan-2.0/implementation-notes.md`
  - Hecho cuando: la sección «Spec 019» de las notas de implementación recoge, marcada como comprobada en un moto g84 (Android 15) y en un Galaxy S24 Ultra (Android 16, colores del sistema activados y fuente al 130 %), en vertical y en horizontal y en tema claro y oscuro, esta lista: (1) cámara 2.0: botones de flash, cuadrícula, nivel, temporizador, ajustes y cambio de lente con fondo al 72 % y borde fino, giro con el sensor sin reinicio del visor, chips de relación de aspecto, perfil y nota como píldoras translúcidas; (2) Ajustes 2.0: todas las filas con interruptor propio (activar «Nivel de horizonte» persiste), «Usar colores del sistema» y «Licencias» con su subtítulo completo en dos líneas, «Rumbo» deshabilitado al 45 % sin brújula y sin opacidad acumulada, segmentados «Tema» y «Tamaño» a ancho completo, chips de perfil y plantilla, tarjetas de 16 dp sin sombra, vista previa con fondo #1A1F23 y borde #D5DAE0 en claro, cabeceras a 11 sp en gris, título «Ajustes» a 28 sp, diálogos del catálogo «Restablecer», «¿Reiniciar el contador?» y «¿Eliminar perfil?» con título a 17 sp y fondo #1A1F23 sin aclarado en oscuro, y diálogos crudos «Licencias», «Nuevo perfil» y «Renombrar perfil» con título a 28 sp legible en dos líneas como máximo (R-01); (3) galería y visor: diálogo de compartir («Compartir», crudo, título a 28 sp) con interruptor propio y subtítulo completo de «Quitar ubicación» en dos líneas, diálogos del catálogo «¿Eliminar fotografía?» y «¿Eliminar las fotos seleccionadas?» a 17 sp, título «Galería» y estado vacío a 28 sp, ficha del visor «Ficha Técnica» a 28 sp sin desbordar (R-04), hojas «Perfil de marca» y «Nota rápida» de la cámara con título a 17 sp, y diálogos de permisos de la cámara (3, crudos) con título a 28 sp legible (R-01); (4) accesibilidad: con «Mostrar límites de diseño» cada control responde en ≥ 48 dp, TalkBack anuncia un solo interruptor en una fila conmutable y dos elementos en una fila con acción propia, anuncia chips y segmentos (selección) y botones de cabecera (descripción), el inspector de accesibilidad solo marca la excepción A-03, y la cabecera con etiqueta superior al 130 % no recorta el título; (5) vistas previas de Android Studio en claro y oscuro de los 11 controles nuevos, incluido el botón sobre imagen en sus estados normal, abierto, activo y deshabilitado (RNF-006); (6) nota en la misma sección de que «Campos visibles», «Nota» y «Posición» conservan el aspecto 2.0 hasta la 021 (R-03); (7) respuesta visual al tocar (ripple) en interruptor, chip, segmento, botones primario y secundario, botón y píldora sobre imagen, fila emergente y acción de la etiqueta (R-06); (8) Galaxy S24 Ultra con «Usar colores del sistema» y dos fondos de pantalla distintos: segmento seleccionado en claro legible y acento del sistema en interruptores y botones (R-07, RF-018).

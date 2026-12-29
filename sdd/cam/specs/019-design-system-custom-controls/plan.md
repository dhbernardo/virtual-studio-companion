# Plan técnico 019: Lenguaje visual 2.1: controles propios

> **Estado:** Aprobado
> **Especificación:** [spec.md](spec.md) · **Constitución:** `docs/constitution.md`
> **Orden:** primera del rediseño 2.1; 020, 021 y 022 dependen de los contratos de §5 y se implementan después (independientes entre sí). La 020 retira `GeoNoteCamCircleIconButton.kt` en su T08 tras T15 de esta spec.

## 1. Resumen del enfoque

- Todo ocurre en `:core:designsystem` (paquete `com.oqaris.geonotecam.core.designsystem`); no se toca ninguna pantalla, ningún ViewModel ni ningún módulo de dominio. Las pantallas de 2.0 cambian de aspecto porque los componentes compartidos que ya usan (`GeoNoteCamSwitchRow`, `GeoNoteCamSettingsRow`, `GeoNoteCamSegmented`, `GeoNoteCamChip`, `GeoNoteCamSectionCard`, `WatermarkPreviewCard`, `GeoNoteCamSectionHeader`, `GeoNoteCamCircleIconButton`, `GeoNoteCamAlertDialog`, `GeoNoteCamBottomSheet`) se reestilizan conservando su firma (RF-015).
- **Tokens primero**: `ExpeditionPalette` (Kotlin puro) gana los valores nuevos (borde fuerte claro `#B8C0C8`, fondo de control sobre imagen al 72 %, fondo de la fila emergente al 96 %, opacidad de tinte 12 %, opacidad de deshabilitado 45 %, radios 16 / 10 / 12 / 9 / píldora); `GeoNoteCamColors` gana `isDark`, `overlayControl`, `overlayPopover`, `overlayOutline` (borde blanco al 14 % de los controles sobre imagen en ambos temas, A-14) y `chevron` (#9BA4AC en ambos temas, A-17); `GeoNoteCamShapeTokens` gana `group`, `tile`, `button`, `segment` y `pill`; `GeoNoteCamTypography` cambia `titleLarge` y `headlineSmall` a Archivo 800 · 28 sp · −0,5 sp; `GeoNoteCamTextStyles` gana `summary` (12 sp · 500) y `control` (13 sp · 600) y `sectionLabel` pasa a 11 sp · 700 · 1,2 sp; `NoteCamDimensions` gana las medidas de los controles.
- **Reglas de color puras por control**: cada control nuevo o reestilizado resuelve sus colores en una función pura (`resolveSwitchColors`, `resolveChipColors`, `resolveSegmentColors`, `IconTileTint.colors`) que recibe `GeoNoteCamColors` y el `ColorScheme`; así las reglas por tema (claro / oscuro / sobre imagen / colores del sistema) se prueban en JVM sin pantalla, como ya hacen `SliderMath`, `ZoomDialMath` y `ExpeditionPaletteTest`. El botón sobre imagen no calcula nada por tema: sus tres estados (normal, selector abierto, activo) eligen tokens directamente y se verifican en la vista previa y en dispositivo (D-01).
- **Controles nuevos** dibujados a mano con `Box`/`Row`/`Canvas` + `toggleable`/`selectable`/`clickable` con `Role` y `minimumInteractiveComponentSize()` (48 dp): `GeoNoteCamSwitch`, `GeoNoteCamIconTile`, `GeoNoteCamListGroup`, `GeoNoteCamListRow`, `GeoNoteCamOverlayButton`, `GeoNoteCamOverlayPill`, `GeoNoteCamPopoverRow`, `GeoNoteCamSectionLabel` (con `SectionLabelAction`, la acción de texto «Reordenar», A-15), `GeoNoteCamScreenHeader`, `GeoNoteCamPrimaryButton` y `GeoNoteCamSecondaryButton`. Ningún control contiene texto: todo llega por parámetro (A-13).
- **Un solo dibujo de fila** (`ListRowLayout`, interno) compartido por `GeoNoteCamListRow` (56 dp, remate tipado, resumen de una línea) y por `GeoNoteCamSettingsRow`/`GeoNoteCamSwitchRow` (64 dp, slot libre, icono plano y subtítulo de dos líneas como en 2.0) (A-05). `GeoNoteCamSectionHeader` delega en `GeoNoteCamSectionLabel` (A-06) y `GeoNoteCamCircleIconButton` delega en `GeoNoteCamOverlayButton` (A-07).
- **Sin elevaciones**: `tonalElevation = 0.dp` explícito en diálogo y hoja, cuyos títulos pasan a `titleMedium` para no heredar los 28 sp del título de pantalla (A-04, D-10); tarjetas con borde `outline` y radio 16 dp sin `Card` elevada; ningún `Modifier.shadow`.
- **Pruebas al final** (A-01): la fase 5 contiene las pruebas JVM de las funciones puras y las pruebas nuevas de tema y paleta, la suite completa y la comprobación en dispositivo. Toda prueba existente que una tarea rompa se ajusta en esa misma tarea (T03 actualiza `typography_usesBundledFamilies` a 28 sp), así cada fase termina con `./gradlew :core:designsystem:testDebugUnitTest` en verde.

## 2. Componentes existentes a reutilizar

| Componente existente | Ubicación | Para qué se usa aquí |
|----------------------|-----------|----------------------|
| `ExpeditionPalette` (ARGB crudos, radios, 48 dp) + `ExpeditionPaletteTest` | `core/designsystem/src/main/kotlin/com/oqaris/geonotecam/core/designsystem/theme/ExpeditionPalette.kt` | Base de todos los tokens nuevos; mismo patrón Kotlin puro testeable |
| `GeoNoteCamColors`, `Dark/LightGeoNoteCamColors`, `LocalGeoNoteCamColors`, esquemas M3 | `core/designsystem/.../theme/Color.kt` | Se amplían con `isDark`, `overlayControl`, `overlayPopover`, `overlayOutline`, `chevron`; `outlineStrong` claro cambia (A-08) |
| `GeoNoteCamTheme` (copia `accent/onAccent` del esquema dinámico), `GeoNoteCamCameraTheme`, `GeoNoteCamTheme.colors` | `core/designsystem/.../theme/Theme.kt` | RF-018: el acento dinámico ya fluye a `colors.accent`; se añade `isDark` al construir los colores |
| `GeoNoteCamShapeTokens`, `GeoNoteCamShapes` | `core/designsystem/.../theme/Shape.kt` | Se añaden `group`, `tile`, `button`, `segment`, `pill` |
| `GeoNoteCamTypography`, `GeoNoteCamTextStyles`, `ArchivoFamily`, `PlexMonoFamily` | `core/designsystem/.../theme/Type.kt` | Títulos 28 sp; estilos `summary`, `control`; `sectionLabel` a 11 sp; `dataSmall` para resúmenes monoespaciados |
| `NoteCamDimensions` (`minTouchTarget`, `chipHeight`, `settingsRowMinHeight`) | `core/designsystem/.../theme/Spacing.kt` | Se añaden las medidas de los controles nuevos; `settingsRowMinHeight` se conserva (lo usa `FieldOrderSection`) |
| `GeoNoteCamSettingsRow` (5 usos: Ajustes y cámara), `GeoNoteCamSwitchRow` (17 usos: Ajustes y galería) | `core/designsystem/.../component/settings/GeoNoteCamSettingsRow.kt` | Conservan la firma, el icono plano de 24 dp y el subtítulo de dos líneas; pasan al dibujo común y al interruptor propio (RF-015, A-05) |
| `GeoNoteCamSectionHeader` (12 usos en Ajustes) | `core/designsystem/.../component/settings/GeoNoteCamSectionHeader.kt` | Delegará en `GeoNoteCamSectionLabel` (RF-010) |
| `GeoNoteCamChip` (cámara: relación de aspecto, perfil, nota; Ajustes: perfiles, plantillas, dirección) | `core/designsystem/.../component/chip/GeoNoteCamChip.kt` | Misma firma + `style`; nuevo aspecto de píldora (RF-006) |
| `GeoNoteCamSegmented` (Ajustes ×15, galería ×1) | `core/designsystem/.../component/segmented/GeoNoteCamSegmented.kt` | Misma firma; nuevo aspecto (RF-005) |
| `GeoNoteCamCircleIconButton` (cámara ×6) | `core/designsystem/.../component/button/GeoNoteCamCircleIconButton.kt` | Misma firma; delega en `GeoNoteCamOverlayButton` (A-07) |
| `GeoNoteCamSectionCard`, `WatermarkPreviewCard` | `core/designsystem/.../component/card/` | Misma firma; radio 16, borde `outline` y sin sombra (RF-013, A-08) |
| `GeoNoteCamAlertDialog`, `GeoNoteCamBottomSheet` | `core/designsystem/.../component/dialog/`, `.../component/sheet/` | `tonalElevation = 0.dp` y título `titleMedium` (RF-014, A-04) |
| `GeoNoteCamVerticalSlider` (deslizador de exposición) | `core/designsystem/.../component/slider/GeoNoteCamSlider.kt` | No se toca; su pista inactiva usa `outlineStrong` y sigue en blanco al 14 % porque solo vive en la cámara (tema oscuro) (A-08) |
| `Modifier.rotateWithBounds`, `RotatedBounds.isSideways` | `core/designsystem/.../util/RotatedBounds.kt` | Giro de la píldora sobre imagen desde la cámara (A-09); el botón sobre imagen usa `Modifier.rotate` como el circular |
| Patrón `@PreviewLightDark private fun XxxPreview()` envuelto en `GeoNoteCamTheme` | todos los componentes del módulo | RNF-006: vista previa claro/oscuro de cada control nuevo |
| Pruebas JVM puras (`GeoNoteCamThemeTest`, `ExpeditionPaletteTest`, `ThemeResolutionTest`) | `core/designsystem/src/test/kotlin/com/oqaris/geonotecam/core/designsystem/theme/` | Se actualizan a los tokens nuevos (`typography_usesBundledFamilies` en T03, el resto en T22 y T25); mismo estilo para las pruebas de resolución de colores |
| `.editorconfig` (`ktlint_function_naming_ignore_when_annotated_with = Composable`) | raíz | Nombres en PascalCase para los composables nuevos |

## 3. Diseño

```text
core/designsystem/src/main/kotlin/com/oqaris/geonotecam/core/designsystem/
├── theme/
│   ├── ExpeditionPalette.kt            (modificado) LIGHT_OUTLINE_STRONG, OVERLAY_CONTROL, OVERLAY_POPOVER, TINT_ALPHA,
│   │                                                DISABLED_ALPHA, RADIUS_GROUP_DP, RADIUS_TILE_DP, RADIUS_BUTTON_DP,
│   │                                                RADIUS_SEGMENT_DP, RADIUS_PILL_DP
│   ├── Color.kt                        (modificado) GeoNoteCamColors(isDark, overlayControl, overlayPopover, overlayOutline, chevron); outlineStrong claro
│   ├── Theme.kt                        (modificado) isDark en los colores; sin cambios de firma
│   ├── Shape.kt                        (modificado) GeoNoteCamShapeTokens.group/tile/button/segment/pill
│   ├── Type.kt                         (modificado) titleLarge/headlineSmall 28 sp 800 −0,5 sp; summary, control; sectionLabel 11 sp
│   └── Spacing.kt                      (modificado) NoteCamDimensions: switchWidth/Height/Thumb, iconTile, listRowHeight,
│                                                    overlayButton, overlayPill, pillHeight, buttonHeight, headerButton
├── component/
│   ├── switch/GeoNoteCamSwitch.kt      (nuevo) interruptor propio + SwitchColors + resolveSwitchColors
│   ├── tile/GeoNoteCamIconTile.kt      (nuevo) baldosa + IconTileTint + IconTileColors + IconTileTint.colors
│   ├── list/ListRowLayout.kt           (nuevo, internal) dibujo común de fila (inicio · título · resumen a summaryMaxLines · remate)
│   ├── list/GeoNoteCamListRow.kt       (nuevo) fila tipada + ListRowTrailing
│   ├── list/GeoNoteCamListGroup.kt     (nuevo) grupo con separadores (SubcomposeLayout)
│   ├── settings/GeoNoteCamSettingsRow.kt (modificado) SettingsRow/SwitchRow sobre ListRowLayout + GeoNoteCamSwitch
│   ├── settings/GeoNoteCamSectionLabel.kt (nuevo) etiqueta 11 sp + SectionLabelAction
│   ├── settings/GeoNoteCamSectionHeader.kt (modificado) delega en GeoNoteCamSectionLabel
│   ├── header/GeoNoteCamScreenHeader.kt (nuevo) cabecera + ScreenHeaderAction
│   ├── button/GeoNoteCamButtons.kt     (nuevo) GeoNoteCamPrimaryButton, GeoNoteCamSecondaryButton
│   ├── button/GeoNoteCamOverlayButton.kt (nuevo) botón redondo sobre imagen (normal · abierto · activo) + sobrecarga de texto
│   ├── button/GeoNoteCamOverlayPill.kt (nuevo) píldora sobre imagen
│   ├── button/GeoNoteCamCircleIconButton.kt (modificado) delega en GeoNoteCamOverlayButton
│   ├── popover/GeoNoteCamPopoverRow.kt (nuevo) fila de opciones emergente
│   ├── segmented/GeoNoteCamSegmented.kt (modificado) nuevo aspecto + SegmentColors + resolveSegmentColors
│   ├── chip/GeoNoteCamChip.kt          (modificado) píldora + ChipStyle + ChipColors + resolveChipColors
│   ├── card/GeoNoteCamSectionCard.kt   (modificado) radio 16, sin Card M3
│   ├── card/WatermarkPreviewCard.kt    (modificado) radio 16, fondo GraphiteSurface plano, borde outline
│   ├── dialog/GeoNoteCamAlertDialog.kt (modificado) tonalElevation = 0.dp, título titleMedium
│   └── sheet/GeoNoteCamBottomSheet.kt  (modificado) tonalElevation = 0.dp, título titleMedium
core/designsystem/src/test/kotlin/com/oqaris/geonotecam/core/designsystem/
├── component/IconTileTintTest.kt       (nuevo)
├── component/SwitchColorsTest.kt       (nuevo)
├── component/ChipColorsTest.kt         (nuevo)
├── component/SegmentedColorsTest.kt    (nuevo)
├── theme/GeoNoteCamThemeTest.kt        (modificado) typography_usesBundledFamilies en T03; títulos 28 sp, sectionLabel, formas, overlayOutline y chevron en T22
└── theme/ExpeditionPaletteTest.kt      (modificado en T25) radios, alfas y colores nuevos
```

**Responsabilidad de cada pieza**

- **Tokens** (`theme/`): única fuente de valores. `ExpeditionPalette` guarda ARGB y medidas crudas (testeables); `Color.kt` los convierte en `Color` y en `GeoNoteCamColors`; `Theme.kt` elige `Dark/LightGeoNoteCamColors` por `darkTheme` (de ahí sale `isDark`) y, con colores del sistema, copia `accent/onAccent` del esquema dinámico como hoy (RF-018). `overlay`/`onOverlay` existentes se conservan para los badges de la cámara; `overlayControl` (72 %) es el fondo de botones y píldoras sobre imagen y `overlayPopover` (96 %) el de la fila emergente. `overlayOutline` es el borde de los controles sobre imagen: blanco al 14 % (`DARK_OUTLINE`) en ambos temas, porque la 021 pone la píldora de perfil sobre la vista previa en tema claro (A-14, D-12). `chevron` es #9BA4AC (`DARK_ON_SURFACE_VARIANT`) en ambos temas para la flecha de la fila (A-17).
- **`GeoNoteCamSwitch`** (RF-001, RF-016): `Box` de 46 × 26 dp con `clip(pill)`, pista y pulgar (`animateDpAsState` 3 dp → 23 dp, 150 ms), `toggleable(role = Role.Switch)` con ripple, `minimumInteractiveComponentSize()`; colores de `resolveSwitchColors`; deshabilitado con `alpha(DISABLED_ALPHA)` y `enabled = false` en la semántica.
- **`GeoNoteCamIconTile`** (RF-002): `Box` de `iconTile` dp, `clip(tile)`, fondo y tinte de `IconTileTint.colors`: Accent/Info/Success → `colors.accent/info/success` al 12 % sobre la superficie y el icono del color pleno; Neutral → `scheme.surfaceVariant` + `scheme.onSurfaceVariant`. Icono de 20 dp.
- **`ListRowLayout`** (internal; RF-004, RF-016, RF-017): `Row` con `heightIn(min = minHeight)`, `padding(horizontal = 12.dp)`, `spacedBy(12.dp)`; slot `leading`; `Column(weight 1)` con título `titleSmall` (15 sp · 600, `maxLines = 2`, elipsis) y resumen `GeoNoteCamTextStyles.summary` o `dataSmall` si `summaryMonospace` (`maxLines = summaryMaxLines`, 1 por defecto, elipsis); slot `trailing`. Con `enabled = false` aplica `alpha(DISABLED_ALPHA)` solo a `leading`, título y resumen; el remate se atenúa por su cuenta (el interruptor por su propio `enabled`, la flecha con el mismo alfa), así el 45 % nunca se multiplica.
- **`GeoNoteCamListRow`** (RF-004, RF-016): envuelve `ListRowLayout` con `minHeight = listRowHeight` y remate tipado: `Chevron` → icono `KeyboardArrowRight` automirrored en `colors.chevron` (#9BA4AC, A-17); `Switch` → `GeoNoteCamSwitch` con `enabled = enabled && trailing.enabled` (aplica su propio 45 % una sola vez); `None`. Semántica: `Switch` sin `onClick` → fila `toggleable(role = Switch)` y el interruptor interno se dibuja con `Modifier.clearAndSetSemantics { }` (un solo nodo accesible: TalkBack anuncia un interruptor; el toque sobre el interruptor sigue conmutando por su propio gesto); con `onClick` → fila `clickable(role = Button)` y el interruptor conserva su semántica (dos nodos accesibles).
- **`GeoNoteCamListGroup`** (RF-003): `SubcomposeLayout` que compone las filas, cuenta `n`, compone `n − 1` líneas de 1 dp (`surfaceVariant`) y las coloca entre filas; `clip(group)`, fondo `surface`, `border(1.dp, outline)`; con 0 filas no dibuja nada (D-06).
- **`GeoNoteCamSettingsRow`/`GeoNoteCamSwitchRow`** (RF-015, RF-017, A-05): misma firma; dibujan con `ListRowLayout` (`minHeight = settingsRowMinHeight`, 64 dp; `summaryMaxLines = 2` como hoy, para no perder los subtítulos largos de 2.0: «Quitar ubicación» del diálogo de compartir y las filas de colores del sistema, compartir sin ubicación y licencias), el `icon` como hoy (`Icon` plano de 24 dp en `onSurfaceVariant`, sin baldosa: la baldosa neutra significa «apagado», RF-002) y el `trailing` de `SwitchRow` con `GeoNoteCamSwitch`.
- **`GeoNoteCamSectionLabel`** (RF-010, A-15): `Text(text.uppercase(Locale.getDefault()))` con `GeoNoteCamTextStyles.sectionLabel` y `onSurfaceVariant`; con `action` se convierte en `Row(verticalAlignment = CenterVertically)` con la etiqueta en `weight(1f)` y la acción como `Text` de 12 sp · 700 en `colors.accent` con `clickable(role = Button)` y `minimumInteractiveComponentSize()` (la fila mide 48 dp cuando hay acción, D-13; sin acción conserva el alto del texto). `GeoNoteCamSectionHeader` conserva firma, paddings (16 / 20 / 6) y `semantics { heading() }` y delega sin acción.
- **`GeoNoteCamScreenHeader`** (RF-011, RF-017, A-12): `Row` con `heightIn(min = NoteCamDimensions.headerButton)` (44 dp; crece con `eyebrow` y con la escala de fuente del sistema) y `verticalAlignment = CenterVertically`, `statusBarsPadding()` y 16 dp laterales; botón «atrás» redondo (`surface` + `border(outline)`, `minimumInteractiveComponentSize`) si `onBack != null`, con `backIcon` (flecha, o «cerrar» en modo selección, RF-011); `eyebrow` opcional como `GeoNoteCamSectionLabel` sobre el título; título `titleLarge` (`maxLines = 1`, elipsis en ancho, nunca recortado en alto); `actions` como botones redondos iguales (`ScreenHeaderAction`). Pensado para el slot `topBar` de `Scaffold` o como primer elemento de una columna.
- **`GeoNoteCamPrimaryButton`/`GeoNoteCamSecondaryButton`** (RF-012, RF-016): `Row` de `buttonHeight` (40 dp) con `clip(button)`, `clickable(role = Button)`, `minimumInteractiveComponentSize`, `labelLarge`; primario `accent/onAccent` (blanco en claro por `LIGHT_ON_PRIMARY`), secundario `surface` + `border(outline)` + `onSurface`; deshabilitado al 45 %.
- **`GeoNoteCamOverlayButton`** (RF-007, RF-016, A-09, A-16): `Box` circular de `size` (44 dp), `clickable(role = Button)`, `rotate(rotationDegrees)`, `minimumInteractiveComponentSize`; tres estados resueltos con un `when`: `active` → `accent`/`onAccent` sin borde (prevalece); `expanded` → `containerColor o colors.overlayControl`, `border(1.dp, colors.accent)`, contenido `onOverlay`; normal → `containerColor o colors.overlayControl`, `border(1.dp, colors.overlayOutline)`, contenido `onOverlay`. El `content` recibe el color de contenido por `LocalContentColor`. La sobrecarga de texto dibuja `Text` a 12 sp · 700 (como «4:3» en el lienzo) con `softWrap = false`, `maxLines = 1` y `onTextLayout` que baja el tamaño de 1 en 1 sp hasta 10 sp mientras `didOverflowWidth`, y a 10 sp recorta con elipsis (D-14). Tamaño de layout = `max(size, 48 dp)`: para reproducir el carril del lienzo (44 dp + 10 dp) la 020 usa `spacedBy(6.dp)`.
- **`GeoNoteCamCircleIconButton`** (A-07): misma firma; `backgroundColor` pasa a `Color.Unspecified` por defecto (= `overlayControl`, 72 %) y delega en `GeoNoteCamOverlayButton` con `size = 48.dp` y un `Icon` tintado. Alcanza a los seis usos de `CameraControls`, incluido el botón de cambio de lente de la barra inferior, que pasa del 78 % (`CameraOverlayBlack`) al 72 % como lo dibuja `CamaraB` (excepción registrada en A-07 y en «Fuera de alcance»).
- **`GeoNoteCamOverlayPill`** (RF-008, RF-017, A-14): `Row` de `overlayPill` (40 dp) con `clip(pill)`, `overlayControl`, `border(overlayOutline)`, icono opcional de 16 dp, `content` en `RowScope` (la 020 compone «perfil · nota» con dos `Text` y elipsis), `clickable`, `minimumInteractiveComponentSize`. Gira desde fuera con `rotateWithBounds`.
- **`GeoNoteCamPopoverRow`** (RF-009, A-02, A-14): `Row` de 48 dp con `clip(pill)`, `overlayPopover`, `border(overlayOutline)`, `padding(vertical = 6.dp, horizontal = 4.dp)`, `horizontalScroll`, `selectableGroup`; cada opción `Box` de 36 dp `clip(pill)` con `selectable(role = RadioButton)`, seleccionada `accent/onAccent`, no seleccionada transparente con `onOverlay`; texto `GeoNoteCamTextStyles.control`.
- **`GeoNoteCamSegmented`** (RF-005, A-02): misma firma; conserva `fillMaxWidth()` en el contenedor y `weight(1f)` en cada segmento (los 15 usos de Ajustes 2.0 e `ImportPhotoScreen` dependen de ello); contenedor `clip(button)` + `surfaceVariant` (u `overlay` con `onOverlay`), sin borde, `padding(vertical = 6.dp, horizontal = 4.dp)`, `heightIn(min = 48.dp)`; segmento `heightIn(min = 36.dp)` + `clip(segment)`; colores de `resolveSegmentColors`: seleccionado y (`isDark` u `onOverlay`) → `accent/onAccent` sin borde; seleccionado en claro → `surface` + `border(outline)` + texto `accent`; no seleccionado → transparente + `onSurface` (`onOverlay` sobre imagen). Texto `GeoNoteCamTextStyles.control` con peso 700 en el segmento seleccionado y 600 en el resto, como el lienzo.
- **`GeoNoteCamChip`** (RF-006, RF-016, A-10): misma firma + `style: ChipStyle = Outlined`; píldora de `pillHeight` (36 dp) dentro de la superficie de 48 dp actual; colores de `resolveChipColors`: seleccionado y (`isDark` u `onOverlay`) → `accent/onAccent`; seleccionado en claro → `onSurface/surface`; `Outlined` → `surface` + `border(outline)` (`overlayControl` + `overlayOutline` sobre imagen, A-14); `Filled` → `surfaceVariant` sin borde; `Dashed` → transparente, borde discontinuo `outlineStrong` dibujado con `drawBehind` + `PathEffect.dashPathEffect`, texto `onSurfaceVariant`. Texto `GeoNoteCamTextStyles.control` (700 si seleccionado).
- **Tarjetas y elevaciones** (RF-013, RF-014): `GeoNoteCamSectionCard` → `Column` con `clip(group)`, `surface`, `border(outline)` y padding 16 dp (sin `Card`); `WatermarkPreviewCard` → `clip(group)`, fondo `GraphiteSurface` plano, `border(outline)` (inventario; A-08); `GeoNoteCamAlertDialog` y `GeoNoteCamBottomSheet` → `tonalElevation = 0.dp` y título `MaterialTheme.typography.titleMedium` (17 sp · 600, A-04, D-10), sin tocar las pantallas que los usan.
- **Textos de interfaz nuevos**: ninguno. El módulo no declara claves nuevas en `core/designsystem/src/main/res/values*/strings.xml`; títulos, etiquetas y descripciones accesibles llegan por parámetro desde cada pantalla (A-13, RNF-002).

## 4. Trazabilidad

| Requisito | Componentes que lo implementan | Prueba que lo demuestra |
|-----------|--------------------------------|-------------------------|
| RF-001 | `GeoNoteCamSwitch`, `resolveSwitchColors`, tokens `switchWidth/Height/Thumb` | `SwitchColorsTest.checked_usesAccentTrackAndWhiteThumb`, `SwitchColorsTest.unchecked_usesOutlineTrackAndBorderedThumb`; T24 (toque y anuncio) |
| RF-002 | `GeoNoteCamIconTile`, `IconTileTint.colors`, `GeoNoteCamShapeTokens.tile` | `IconTileTintTest.accent_isTintAt12PercentOverSurface`, `IconTileTintTest.neutral_usesSurfaceVariantAndOnSurfaceVariant` |
| RF-003 | `GeoNoteCamListGroup`, `GeoNoteCamShapeTokens.group` | `GeoNoteCamThemeTest.groupShape_is16dp`; T24 (3 filas → 2 separadores; 1 fila → 0) |
| RF-004 | `GeoNoteCamListRow`, `ListRowTrailing`, `ListRowLayout` (`summaryMonospace`), `GeoNoteCamColors.chevron`, `NoteCamDimensions.listRowHeight` | `GeoNoteCamThemeTest.listRowHeight_is56dp`, `GeoNoteCamThemeTest.chevron_is9BA4ACInBothThemes`; T24 (flecha, resumen monoespaciado, interruptor sin acción, interruptor con acción) |
| RF-005 | `GeoNoteCamSegmented`, `resolveSegmentColors`, `GeoNoteCamShapeTokens.button/segment` | `SegmentedColorsTest.selectedLight_isSurfaceWithOutlineAndAccentText`, `SegmentedColorsTest.selectedDarkOrOverlay_isAccent`, `SegmentedColorsTest.unselected_isTransparentWithOnSurface`, `GeoNoteCamThemeTest.buttonAndSegmentShapes_match` |
| RF-006 | `GeoNoteCamChip`, `ChipStyle`, `resolveChipColors`, `GeoNoteCamShapeTokens.pill` | `ChipColorsTest.selectedLight_isOnSurfaceInverted`, `ChipColorsTest.selectedDarkOrOverlay_isAccent`, `ChipColorsTest.dashed_hasNoFillAndStrongDashedBorder`, `ChipColorsTest.outlinedOverlay_usesOverlayControl` |
| RF-007 | `GeoNoteCamOverlayButton` (`active`, `expanded`, sobrecarga de texto), `GeoNoteCamColors.overlayControl/overlayOutline`, `GeoNoteCamCircleIconButton` (delegación) | `ExpeditionPaletteTest.overlayTokens_matchRedesign` (72 %, 96 %), `GeoNoteCamThemeTest.overlayOutline_isWhite14InBothThemes`; T15 (vista previa: normal, abierto, activo, deshabilitado, texto largo); T24 (activo, texto «4:3», selector abierto, giro 90° sin recrear) |
| RF-008 | `GeoNoteCamOverlayPill`, `GeoNoteCamColors.overlayOutline` | `GeoNoteCamThemeTest.overlayOutline_isWhite14InBothThemes`; T24 (píldora «perfil · nota» de 40 dp con elipsis) |
| RF-009 | `GeoNoteCamPopoverRow`, `GeoNoteCamColors.overlayPopover/overlayOutline` | `ExpeditionPaletteTest.overlayTokens_matchRedesign`; T24 (elegir 16:9) |
| RF-010 | `GeoNoteCamSectionLabel`, `SectionLabelAction`, `GeoNoteCamSectionHeader` (delegación), `GeoNoteCamTextStyles.sectionLabel` | `GeoNoteCamThemeTest.sectionLabel_is11spBoldWithTracking`; T07 (vista previa «CAMPOS VISIBLES · Reordenar»); T24 (cabeceras de Ajustes 2.0) |
| RF-011 | `GeoNoteCamScreenHeader` (`heightIn(min = headerButton)`, `backIcon`), `ScreenHeaderAction`, `NoteCamDimensions.headerButton` | `GeoNoteCamThemeTest.titleStyles_are28spExtraBold`; T12 (vista previa con `fontScale = 1.3f`); T24 (galería con dos acciones, subpantalla con etiqueta al 130 %) |
| RF-012 | `GeoNoteCamPrimaryButton`, `GeoNoteCamSecondaryButton`, `GeoNoteCamShapeTokens.button` | `GeoNoteCamThemeTest.buttonAndSegmentShapes_match`; T24 («Guardar copia» / «Cancelar» en la vista previa de Android Studio) |
| RF-013 | `GeoNoteCamSectionCard`, `WatermarkPreviewCard` (borde `outline`) | `GeoNoteCamThemeTest.groupShape_is16dp`; T24 (vista previa oscura con borde #D5DAE0 en claro, tarjeta «Captura») |
| RF-014 | `Shape.kt`, `Type.kt`, `GeoNoteCamAlertDialog` y `GeoNoteCamBottomSheet` (`tonalElevation = 0.dp`, título `titleMedium`) | `GeoNoteCamThemeTest.titleStyles_are28spExtraBold` (T22), `ExpeditionPaletteTest.radiusTokens_matchRedesign` (T25); T24 (diálogo en oscuro con fondo #1A1F23 y título a 17 sp) |
| RF-015 | `GeoNoteCamSwitchRow`, `GeoNoteCamSettingsRow`, `GeoNoteCamSegmented`, `GeoNoteCamChip`, tarjetas, `GeoNoteCamSectionHeader`, `GeoNoteCamCircleIconButton` (firmas intactas) | `./gradlew :app:compileDevGmsDebugKotlin` (T04, T07, T11, T13, T14, T15) y suite `testDebugUnitTest` de las features en T23; T24 (nivel de horizonte, flash y cambio de lente, «Quitar ubicación» con subtítulo completo) |
| RF-016 | `enabled` + `ExpeditionPalette.DISABLED_ALPHA` en `GeoNoteCamSwitch`, `ListRowLayout` (solo inicio, título y resumen), `GeoNoteCamListRow` (remate por su cuenta), `GeoNoteCamChip`, botones y `GeoNoteCamOverlayButton` | `ExpeditionPaletteTest.disabledAlpha_is45Percent` (T25); T09 y T26 (vista previa de fila deshabilitada); T24 (fila «Rumbo» sin brújula, sin opacidad acumulada) |
| RF-017 | `ListRowLayout` (`maxLines`/elipsis, `summaryMaxLines` = 1 en la fila de lista y 2 en la fila existente), `GeoNoteCamOverlayPill`, `GeoNoteCamScreenHeader` | T24 (resumen largo en 360 dp, subtítulo de dos líneas de «Quitar ubicación», título de cabecera largo) |
| RF-018 | `GeoNoteCamTheme` (copia de `accent/onAccent` dinámicos, existente), resolutores que leen `colors.accent` | `ThemeResolutionTest` (existente, color dinámico solo en API ≥ 31), `SwitchColorsTest.checked_followsAccentToken`; T24 en Galaxy S24 Ultra con colores del sistema |
| RNF-001 | `minimumInteractiveComponentSize()` / superficie de 48 dp en todos los controles; A-02 en segmentado y fila emergente | T24 con «Mostrar límites de diseño» (área táctil ≥ 48 dp) |
| RNF-002 | Parámetros `contentDescription` / `ScreenHeaderAction.contentDescription`; `Role` en `toggleable`/`selectable`/`clickable` | T24 con TalkBack (interruptor, chip, segmento, botones de cabecera) |
| RNF-003 | Tokens de color del lienzo; excepción A-03 | T24 con el inspector de accesibilidad en claro y oscuro |
| RNF-004 | Solo APIs disponibles desde API 26; `isDark` por tema; dp fijos | T23 (`assembleDevGmsDebug`, `assembleDevHmsDebug`), T24 en moto g84 (Android 15) y Galaxy S24 Ultra (fuente 130 %) |
| RNF-005 | `animateDpAsState`/`animateColorAsState` ≤ 200 ms; sin I/O en el módulo | Revisión de código en T23; T24 |
| RNF-006 | `@PreviewLightDark` en cada archivo nuevo; funciones puras `resolve*` / `IconTileTint.colors` | Fase 5 (T18–T22, T25) |

## 5. Contratos

```kotlin
// theme/ExpeditionPalette.kt (modificado: constantes nuevas)
object ExpeditionPalette {
    const val LIGHT_OUTLINE_STRONG = 0xFFB8C0C8   // A-08; DARK usa DARK_OUTLINE
    const val OVERLAY_CONTROL = 0xB814181C        // rgba(20,24,28,0.72): botones y píldoras sobre imagen
    const val OVERLAY_POPOVER = 0xF51A1F23        // superficie oscura al 96 %: fila de opciones emergente
    const val TINT_ALPHA = 0.12f                  // fondo de las baldosas de icono
    const val DISABLED_ALPHA = 0.45f              // RF-016
    const val RADIUS_GROUP_DP = 16f
    const val RADIUS_TILE_DP = 10f
    const val RADIUS_BUTTON_DP = 12f
    const val RADIUS_SEGMENT_DP = 9f
    const val RADIUS_PILL_DP = 999f
}

// theme/Color.kt (modificado)
@Immutable
data class GeoNoteCamColors(
    val isDark: Boolean,
    val success: Color, val warning: Color, val info: Color, val danger: Color,
    val overlay: Color, val onOverlay: Color,
    val overlayControl: Color, val overlayPopover: Color,
    val overlayOutline: Color,                 // A-14: borde de los controles sobre imagen, DARK_OUTLINE en ambos temas
    val chevron: Color,                        // A-17: flecha de la fila, DARK_ON_SURFACE_VARIANT (#9BA4AC) en ambos temas
    val outlineStrong: Color,
    val accent: Color, val onAccent: Color,
)
val DarkGeoNoteCamColors: GeoNoteCamColors   // isDark = true, outlineStrong = DARK_OUTLINE, overlayOutline = DARK_OUTLINE
val LightGeoNoteCamColors: GeoNoteCamColors  // isDark = false, outlineStrong = LIGHT_OUTLINE_STRONG, overlayOutline = DARK_OUTLINE

// theme/Shape.kt (modificado)
object GeoNoteCamShapeTokens {
    val chip: RoundedCornerShape; val base: RoundedCornerShape; val sheet: RoundedCornerShape; val sheetTop: RoundedCornerShape
    val group: RoundedCornerShape   // 16 dp: grupos de lista, tarjetas
    val tile: RoundedCornerShape    // 10 dp: baldosas de icono
    val button: RoundedCornerShape  // 12 dp: botones y contenedor del segmentado
    val segment: RoundedCornerShape //  9 dp: segmento seleccionado
    val pill: RoundedCornerShape    // 999 dp: chips, píldoras, interruptor, fila emergente
}

// theme/Type.kt (modificado)
// GeoNoteCamTypography.titleLarge y headlineSmall = Archivo ExtraBold 28.sp / lineHeight 32.sp / letterSpacing (-0.5).sp
object GeoNoteCamTextStyles {
    val data: TextStyle; val dataSmall: TextStyle; val dataLarge: TextStyle; val dataDisplay: TextStyle
    val sectionLabel: TextStyle   // Archivo Bold 11.sp / 14.sp / letterSpacing 1.2.sp
    val summary: TextStyle        // Archivo Medium 12.sp / 16.sp (resumen de fila)
    val control: TextStyle        // Archivo SemiBold 13.sp / 16.sp (chips, segmentos, fila emergente)
}

// theme/Spacing.kt (modificado)
object NoteCamDimensions {
    // existentes: minTouchTarget 48, chipHeight 36, settingsRowMinHeight 64, shutterSize 76, focusRingSize 72, ...
    val switchWidth: Dp     // 46
    val switchHeight: Dp    // 26
    val switchThumb: Dp     // 20
    val iconTile: Dp        // 36
    val listRowHeight: Dp   // 56
    val overlayButton: Dp   // 44
    val overlayPill: Dp     // 40
    val pillHeight: Dp      // 36
    val buttonHeight: Dp    // 40
    val headerButton: Dp    // 44
}

// component/switch/GeoNoteCamSwitch.kt (nuevo)
data class SwitchColors(val track: Color, val thumb: Color, val thumbBorder: Color?)
internal fun resolveSwitchColors(checked: Boolean, colors: GeoNoteCamColors, scheme: ColorScheme): SwitchColors
@Composable
fun GeoNoteCamSwitch(
    checked: Boolean,
    onCheckedChange: (Boolean) -> Unit,
    modifier: Modifier = Modifier,
    enabled: Boolean = true,
    contentDescription: String? = null,
)

// component/tile/GeoNoteCamIconTile.kt (nuevo)
enum class IconTileTint { Accent, Info, Success, Neutral }
data class IconTileColors(val container: Color, val content: Color)
fun IconTileTint.colors(colors: GeoNoteCamColors, scheme: ColorScheme): IconTileColors
@Composable
fun GeoNoteCamIconTile(
    icon: ImageVector,
    tint: IconTileTint,
    modifier: Modifier = Modifier,
    size: Dp = NoteCamDimensions.iconTile,
    contentDescription: String? = null,
)

// component/list/ListRowLayout.kt (nuevo, internal)
@Composable
internal fun ListRowLayout(
    title: String,
    modifier: Modifier = Modifier,
    summary: String? = null,
    summaryMonospace: Boolean = false,
    summaryMaxLines: Int = 1,                          // GeoNoteCamListRow 1; GeoNoteCamSettingsRow/SwitchRow 2 (A-05)
    leading: (@Composable () -> Unit)? = null,
    trailing: (@Composable () -> Unit)? = null,
    enabled: Boolean = true,                           // alfa solo en leading, título y resumen; el remate aplica el suyo
    minHeight: Dp = NoteCamDimensions.listRowHeight,
)

// component/list/GeoNoteCamListRow.kt (nuevo)
sealed interface ListRowTrailing {
    data object None : ListRowTrailing
    data object Chevron : ListRowTrailing
    data class Switch(val checked: Boolean, val onCheckedChange: (Boolean) -> Unit, val enabled: Boolean = true) : ListRowTrailing
}
@Composable
fun GeoNoteCamListRow(
    title: String,
    modifier: Modifier = Modifier,
    summary: String? = null,
    summaryMonospace: Boolean = false,
    leading: (@Composable () -> Unit)? = null,
    trailing: ListRowTrailing = ListRowTrailing.None,
    onClick: (() -> Unit)? = null,
    enabled: Boolean = true,
)

// component/list/GeoNoteCamListGroup.kt (nuevo)
@Composable
fun GeoNoteCamListGroup(
    modifier: Modifier = Modifier,
    content: @Composable () -> Unit,   // hijos directos = filas; entre cada dos se dibuja 1 dp surfaceVariant
)

// component/settings/GeoNoteCamSettingsRow.kt (modificado: firmas intactas)
@Composable fun GeoNoteCamSettingsRow(title: String, modifier: Modifier = Modifier, subtitle: String? = null, icon: ImageVector? = null, onClick: (() -> Unit)? = null, enabled: Boolean = true, trailing: (@Composable () -> Unit)? = null)
@Composable fun GeoNoteCamSwitchRow(title: String, checked: Boolean, onCheckedChange: (Boolean) -> Unit, modifier: Modifier = Modifier, subtitle: String? = null, icon: ImageVector? = null, enabled: Boolean = true)

// component/settings/GeoNoteCamSectionLabel.kt (nuevo) y GeoNoteCamSectionHeader.kt (modificado: firma intacta, delega)
data class SectionLabelAction(val text: String, val onClick: () -> Unit, val enabled: Boolean = true)   // A-15: «Reordenar»
@Composable fun GeoNoteCamSectionLabel(text: String, modifier: Modifier = Modifier, action: SectionLabelAction? = null)
@Composable fun GeoNoteCamSectionHeader(text: String, modifier: Modifier = Modifier)

// component/header/GeoNoteCamScreenHeader.kt (nuevo)
data class ScreenHeaderAction(
    val icon: ImageVector,
    val contentDescription: String,
    val onClick: () -> Unit,
    val enabled: Boolean = true,
)
@Composable
fun GeoNoteCamScreenHeader(
    title: String,
    modifier: Modifier = Modifier,
    onBack: (() -> Unit)? = null,
    backContentDescription: String? = null,            // obligatoria cuando onBack != null (RNF-002)
    backIcon: ImageVector = Icons.AutoMirrored.Filled.ArrowBack,
    eyebrow: String? = null,                            // etiqueta de sección sobre el título
    actions: List<ScreenHeaderAction> = emptyList(),
)

// component/button/GeoNoteCamButtons.kt (nuevo)
@Composable fun GeoNoteCamPrimaryButton(text: String, onClick: () -> Unit, modifier: Modifier = Modifier, enabled: Boolean = true, leadingIcon: ImageVector? = null)
@Composable fun GeoNoteCamSecondaryButton(text: String, onClick: () -> Unit, modifier: Modifier = Modifier, enabled: Boolean = true, leadingIcon: ImageVector? = null)

// component/button/GeoNoteCamOverlayButton.kt (nuevo)
@Composable
fun GeoNoteCamOverlayButton(
    onClick: () -> Unit,
    contentDescription: String?,
    modifier: Modifier = Modifier,
    active: Boolean = false,                           // acento sólido; prevalece sobre expanded
    expanded: Boolean = false,                         // A-16: selector abierto = fondo overlayControl + borde 1 dp colors.accent
    enabled: Boolean = true,
    size: Dp = NoteCamDimensions.overlayButton,
    rotationDegrees: Float = 0f,                       // A-09; layout = max(size, 48 dp)
    containerColor: Color = Color.Unspecified,         // Unspecified = colors.overlayControl
    content: @Composable () -> Unit,                   // Icon de 20 dp o Text corto
)
@Composable
fun GeoNoteCamOverlayButton(                           // sobrecarga de texto («4:3», «16:9», «1:1», «Full»): 12 sp · 700,
    text: String,                                      // se reduce de 1 en 1 sp hasta 10 sp antes de recortar (D-14)
    onClick: () -> Unit,
    contentDescription: String?,
    modifier: Modifier = Modifier,
    active: Boolean = false,
    expanded: Boolean = false,
    enabled: Boolean = true,
    size: Dp = NoteCamDimensions.overlayButton,
    rotationDegrees: Float = 0f,
    containerColor: Color = Color.Unspecified,
)

// component/button/GeoNoteCamCircleIconButton.kt (modificado: firma intacta salvo el valor por defecto de backgroundColor)
@Composable fun GeoNoteCamCircleIconButton(imageVector: ImageVector, contentDescription: String?, onClick: () -> Unit, modifier: Modifier = Modifier, rotationDegrees: Float = 0f, tint: Color = Color.Unspecified, backgroundColor: Color = Color.Unspecified, size: Dp = 48.dp)

// component/button/GeoNoteCamOverlayPill.kt (nuevo)
@Composable
fun GeoNoteCamOverlayPill(
    onClick: () -> Unit,
    modifier: Modifier = Modifier,
    leadingIcon: ImageVector? = null,
    leadingIconTint: Color = Color.Unspecified,        // Unspecified = colors.onOverlay; la cámara pasa colors.accent
    contentDescription: String? = null,
    enabled: Boolean = true,
    content: @Composable RowScope.() -> Unit,          // Text(s) con maxLines = 1 y elipsis
)

// component/popover/GeoNoteCamPopoverRow.kt (nuevo)
@Composable
fun <T> GeoNoteCamPopoverRow(
    options: List<T>,
    selected: T,
    label: (T) -> String,
    onSelect: (T) -> Unit,
    modifier: Modifier = Modifier,
    contentDescription: String? = null,                // descripción del grupo (p. ej. «Relación de aspecto»)
)

// component/segmented/GeoNoteCamSegmented.kt (modificado: firma intacta)
data class SegmentColors(val container: Color, val content: Color, val border: Color?)
internal fun resolveSegmentColors(selected: Boolean, onOverlay: Boolean, colors: GeoNoteCamColors, scheme: ColorScheme): SegmentColors
@Composable fun <T> GeoNoteCamSegmented(options: List<T>, selected: T, label: (T) -> String, onSelect: (T) -> Unit, modifier: Modifier = Modifier, onOverlay: Boolean = false)

// component/chip/GeoNoteCamChip.kt (modificado: firma intacta + style)
enum class ChipStyle { Outlined, Filled, Dashed }
data class ChipColors(val container: Color, val content: Color, val border: Color?, val dashed: Boolean)
internal fun resolveChipColors(style: ChipStyle, selected: Boolean, onOverlay: Boolean, colors: GeoNoteCamColors, scheme: ColorScheme): ChipColors
@Composable fun GeoNoteCamChip(text: String, selected: Boolean, onClick: () -> Unit, modifier: Modifier = Modifier, leadingIcon: ImageVector? = null, onOverlay: Boolean = false, enabled: Boolean = true, contentDescription: String? = null, style: ChipStyle = ChipStyle.Outlined)

// component/card/*.kt, dialog/*.kt, sheet/*.kt (modificados: firmas intactas)
@Composable fun GeoNoteCamSectionCard(modifier: Modifier = Modifier, content: @Composable ColumnScope.() -> Unit)
@Composable fun WatermarkPreviewCard(modifier: Modifier = Modifier, aspectRatio: Float = 4f / 3f, content: @Composable BoxScope.() -> Unit)
@Composable fun GeoNoteCamAlertDialog(isOpen: Boolean, title: String, message: String, confirmButtonText: String, onConfirm: () -> Unit, onDismiss: () -> Unit, modifier: Modifier = Modifier, dismissButtonText: String? = null, isDestructive: Boolean = false)
@Composable fun GeoNoteCamBottomSheet(onDismissRequest: () -> Unit, modifier: Modifier = Modifier, title: String? = null, sheetState: SheetState = rememberModalBottomSheetState(skipPartiallyExpanded = true), content: @Composable ColumnScope.() -> Unit)
```

Reglas de color (las que prueban T18–T21), con `c = GeoNoteCamColors` y `s = ColorScheme`:

| Función | Entrada | Resultado |
|---------|---------|-----------|
| `resolveSwitchColors` | `checked = true` | `track = c.accent`, `thumb = WHITE`, `thumbBorder = null` |
| `resolveSwitchColors` | `checked = false` | `track = s.outline`, `thumb = WHITE`, `thumbBorder = c.outlineStrong` |
| `IconTileTint.colors` | `Accent` / `Info` / `Success` | `container = tinte.copy(alpha = 0.12f)` (compuesto sobre `s.surface` al dibujar), `content = tinte` (`c.accent` / `c.info` / `c.success`) |
| `IconTileTint.colors` | `Neutral` | `container = s.surfaceVariant`, `content = s.onSurfaceVariant` |
| `resolveSegmentColors` | `selected && (c.isDark || onOverlay)` | `container = c.accent`, `content = c.onAccent`, `border = null` |
| `resolveSegmentColors` | `selected && !c.isDark && !onOverlay` | `container = s.surface`, `content = c.accent`, `border = s.outline` |
| `resolveSegmentColors` | `!selected` | `container = Transparent`, `content = onOverlay ? c.onOverlay : s.onSurface`, `border = null` |
| `resolveChipColors` | `selected && (c.isDark || onOverlay)` | `container = c.accent`, `content = c.onAccent`, `border = null`, `dashed = false` |
| `resolveChipColors` | `selected && !c.isDark && !onOverlay` | `container = s.onSurface`, `content = s.surface`, `border = null` |
| `resolveChipColors` | `Outlined, !selected` | `onOverlay ? (c.overlayControl, c.onOverlay, c.overlayOutline) : (s.surface, s.onSurface, s.outline)` |
| `resolveChipColors` | `Filled, !selected` | `container = s.surfaceVariant`, `content = s.onSurface`, `border = null` |
| `resolveChipColors` | `Dashed, !selected` | `container = Transparent`, `content = s.onSurfaceVariant`, `border = c.outlineStrong`, `dashed = true` |

Estados del botón sobre imagen (`when` dentro de `GeoNoteCamOverlayButton`, sin función aparte; se ven en la vista previa de T15 y en T24, A-16):

| Estado | Contenedor | Borde | Contenido |
|--------|------------|-------|-----------|
| `active` (prevalece) | `c.accent` | ninguno | `c.onAccent` |
| `expanded` | `containerColor` o `c.overlayControl` | 1 dp `c.accent` | `c.onOverlay` |
| normal | `containerColor` o `c.overlayControl` | 1 dp `c.overlayOutline` | `c.onOverlay` |

## 6. Modelo de datos

Sin cambios: el módulo no persiste nada ni define entidades. No hay esquemas, migraciones ni claves de recursos nuevas.

## 7. Decisiones

### D-01: Reglas de color en funciones puras por control

- **Elegido:** cada control resuelve sus colores en una función pura (`resolveSwitchColors`, `resolveChipColors`, `resolveSegmentColors`, `IconTileTint.colors`) que recibe `GeoNoteCamColors` y `ColorScheme` y devuelve un `data class` de colores.
- **Descartado:** `when` de colores dentro de cada composable (como hoy en `GeoNoteCamChip`): no se puede probar sin pantalla y el módulo no tiene pruebas de interfaz.
- **Motivo:** RNF-006 y A-01 (las pruebas de la fase 5 deben cubrir las reglas por tema); sigue el patrón `SliderMath`/`ZoomDialMath` del módulo. Excepción: el botón sobre imagen no tiene regla por tema (sus tres estados eligen tokens fijos, A-16), así que se queda con un `when` verificado en la vista previa y en dispositivo; extraer una función exigiría un archivo de pruebas más y la fase 5 ya tiene las 8 tareas que permite el flujo.

### D-02: `isDark`, `overlayControl` y `overlayPopover` como tokens de `GeoNoteCamColors`

- **Elegido:** ampliar el `data class` existente (solo el módulo lo construye) con `isDark`, `overlayControl`, `overlayPopover`, `overlayOutline` (A-14) y `chevron` (A-17), y cambiar `outlineStrong` claro a `#B8C0C8` (A-08).
- **Descartado:** nuevos `CompositionLocal` o leer la luminancia de `surface` para saber si el tema es oscuro.
- **Motivo:** un único punto de verdad por tema, testeable (`Dark/LightGeoNoteCamColors` ya se comparan en `GeoNoteCamThemeTest`) y sin cambiar el contrato de `GeoNoteCamTheme`.

### D-03: Un dibujo de fila interno para la fila existente y la nueva

- **Elegido:** `ListRowLayout` (internal) usado por `GeoNoteCamSettingsRow`/`GeoNoteCamSwitchRow` (64 dp, `trailing` libre, icono plano de 24 dp, `summaryMaxLines = 2`) y por `GeoNoteCamListRow` (56 dp, `ListRowTrailing`, baldosa en `leading`, `summaryMaxLines = 1`) (A-05).
- **Descartado:** dejar `GeoNoteCamSettingsRow` con su aspecto actual (dos lenguajes conviviendo en Ajustes hasta la 021) o eliminarla (toca cinco pantallas, fuera de alcance).
- **Motivo:** RF-015 sin duplicar la fila y sin perder texto: los subtítulos de 2.0 que hoy ocupan dos líneas (`gallery_share_strip_location_subtitle`, `settings_share_without_location_subtitle`, `settings_dynamic_color_subtitle`, `settings_about_licenses_subtitle`) siguen completos; la baldosa no se aplica a las filas existentes porque la neutra significa «apagado» (RF-002) y tintarla por estado exigiría tocar las pantallas; `settingsRowMinHeight` se mantiene en 64 dp porque `FieldOrderSection` calcula el arrastre con ese token.

### D-04: `GeoNoteCamSectionHeader` delega en `GeoNoteCamSectionLabel`

- **Elegido:** el componente nuevo es la etiqueta (11 sp, `onSurfaceVariant`); la cabecera existente conserva firma, paddings y `heading()` y la usa (A-06).
- **Descartado:** dos etiquetas con estilos distintos (acento 12 sp y secundario 11 sp).
- **Motivo:** RF-010 pide que las cabeceras de Ajustes 2.0 adopten el aspecto nuevo sin tocar las pantallas; evita una abstracción paralela.

### D-05: `GeoNoteCamCircleIconButton` delega en `GeoNoteCamOverlayButton`

- **Elegido:** conservar el botón circular con su firma (valor por defecto de `backgroundColor` a `Color.Unspecified`, es decir `overlayControl` al 72 %) y dibujarlo con el botón sobre imagen (A-07); la 020 retira el archivo al sustituir los seis usos de la cámara. El botón de cambio de lente, que no cambia por decisión del propietario, pasa con ello del 78 % al 72 % de fondo: lo dibuja así `CamaraB` y queda registrado como excepción.
- **Descartado:** `@Deprecated` (introduce avisos en la cámara sin beneficio) o no tocarlo (la cámara 2.0 mostraría dos aspectos a la vez).
- **Motivo:** RF-015 para la cámara sin modificar `CameraControls`.

### D-06: `GeoNoteCamListGroup` con `SubcomposeLayout` para los separadores

- **Elegido:** subcomponer las filas, contar `n` y subcomponer `n − 1` líneas de 1 dp que se colocan entre ellas; con `n = 0` el grupo no se dibuja.
- **Descartado:** `Column` con separadores puestos por el llamador (cada pantalla repetiría la regla y se equivocaría en el primero/último); `Layout` con posiciones guardadas en estado durante la medida para dibujarlas en `drawBehind` (escritura de estado en la fase de layout).
- **Motivo:** RF-003 exige exactamente `n − 1` separadores sin cargar a las pantallas; los grupos tienen como mucho diez filas, así que el coste de subcomponer es despreciable.

### D-07: Acciones de la cabecera como lista tipada

- **Elegido:** `actions: List<ScreenHeaderAction>` (icono, descripción accesible, acción, habilitado) y la cabecera dibuja botones redondos iguales (A-12).
- **Descartado:** `actions: @Composable RowScope.() -> Unit` como en `GeoNoteCamTopAppBar`.
- **Motivo:** garantiza RF-011 (botones iguales) y RNF-002 (descripción obligatoria por tipo) para las tres pantallas que la usarán.

### D-08: Contenedores de opciones de 48 dp y `minimumInteractiveComponentSize` en el resto

- **Elegido:** segmentado y fila emergente miden 48 dp (36 dp de opción + 6 dp vertical, 4 dp horizontal, A-02); interruptor, chips, botones, botón y píldora sobre imagen usan `Modifier.minimumInteractiveComponentSize()` (dibujo menor, layout de 48 dp).
- **Descartado:** extender el área táctil con `pointerInput` fuera de los límites (frágil con listas y gestos del visor) o dibujar los controles a 48 dp (rompe las medidas del lienzo).
- **Motivo:** RNF-001 con el mínimo de desviación visual; la 020 compensa el layout de 48 dp del botón de 44 dp con `spacedBy(6.dp)`.

### D-09: Estilos de texto nuevos en vez de alterar los existentes

- **Elegido:** `GeoNoteCamTextStyles.summary` (12 sp · 500) y `control` (13 sp · 600); `sectionLabel` cambia a 11 sp · 1,2 sp; `titleLarge`/`headlineSmall` cambian según el inventario.
- **Descartado:** cambiar `bodySmall` a peso 500 y `labelLarge` a 13 sp (afectaría a textos de galería, Ajustes y cámara fuera del catálogo).
- **Motivo:** el lienzo pide esos pesos y tamaños exactos solo en los controles; el resto de la tipografía 2.0 no está en el alcance.

### D-10: Título de pantalla a 28 sp; diálogo y hoja del catálogo a `titleMedium`

- **Elegido:** `titleLarge`/`headlineSmall` pasan a 28 sp · 800 · −0,5 sp (inventario), y `GeoNoteCamAlertDialog` y `GeoNoteCamBottomSheet` fijan su título en `titleMedium` (17 sp · 600, estilo existente) sin tocar pantallas (A-04).
- **Descartado:** dejar diálogo y hoja en `titleLarge` (28 sp en un diálogo de 280 dp: el lienzo limita ese estilo a «títulos de pantalla» y ningún lienzo lo pide para diálogos); un estilo nuevo de 22 sp solo para diálogos (más estilos sin respaldo en el lienzo).
- **Motivo:** fidelidad al lienzo y proporción del diálogo con un estilo que ya existe. Los seis `AlertDialog` crudos (permisos ×3, compartir, licencias, nuevo/renombrar perfil), `PhotoDetailsBottomSheet` y el estado vacío de la galería no usan el catálogo y reciben los 28 sp de forma inevitable por el token del inventario: riesgo R-01, revisado en T24.

### D-11: Borde discontinuo dibujado a mano

- **Elegido:** `Modifier.drawBehind` con `Stroke(width = 1.dp, pathEffect = PathEffect.dashPathEffect(floatArrayOf(6f, 4f)))` y la forma de píldora.
- **Descartado:** una dependencia de dibujo o un recurso `drawable` por tema.
- **Motivo:** P8 (sin dependencias nuevas); la API existe desde API 26.

### D-12: Borde propio para los controles sobre imagen (`overlayOutline`)

- **Elegido:** token `overlayOutline` = `DARK_OUTLINE` (blanco al 14 %) en `DarkGeoNoteCamColors` y `LightGeoNoteCamColors`, usado por botón, píldora y fila emergente sobre imagen y por `resolveChipColors` con `onOverlay` (A-14). `outlineStrong` queda para el pulgar apagado y el chip discontinuo (A-08).
- **Descartado:** seguir con `outlineStrong` y declarar que los controles sobre imagen solo se componen bajo `GeoNoteCamCameraTheme` (falso: la 021 pone la píldora de perfil sobre la vista previa de Ajustes en tema claro y se vería con borde #B8C0C8 opaco); dejar `outlineStrong` blanco al 14 % en ambos temas y crear otro token para #B8C0C8 (cambiaría el significado de un token existente).
- **Motivo:** el caso límite «los controles sobre imagen son siempre oscuros» y las pruebas de T20 se cumplen con cualquier tema; el inventario describe el borde por su aspecto (blanco al 14 %), que no cambia en la cámara.

### D-13: Acción de texto tipada en la etiqueta de sección

- **Elegido:** `SectionLabelAction(text, onClick, enabled)` como parámetro opcional de `GeoNoteCamSectionLabel`, dibujada por la etiqueta a 12 sp · 700 en acento con área táctil de 48 dp (A-15), igual que las acciones tipadas de la cabecera (D-07).
- **Descartado:** un slot `trailing` libre (la 021 dibujaría «Reordenar» a mano, contra HU-02); dejar «Reordenar» a la 021 con el `TextButton` de la plataforma (justo el aspecto que el propietario quiere sustituir).
- **Motivo:** el lienzo de «Campos» muestra la acción en la línea de la etiqueta y es la entrada al reordenado de campos (specs 015/016); con la pieza en el catálogo no se pierde ni se improvisa.

### D-14: Reducción manual del texto del botón sobre imagen

- **Elegido:** sobrecarga `GeoNoteCamOverlayButton(text, …)` con `Text(softWrap = false, maxLines = 1)` y `onTextLayout` que baja el tamaño de 1 en 1 sp desde 12 sp hasta 10 sp mientras `didOverflowWidth`, y a 10 sp recorta con elipsis.
- **Descartado:** `BasicText(autoSize = TextAutoSize.StepBased(...))` (llega con Compose Foundation 1.8; el BOM 2024.11.00 del proyecto trae 1.7, y subir el BOM está fuera de alcance); dejar la reducción al llamador (la 020 repetiría la regla).
- **Motivo:** el caso límite «texto de más de 4 caracteres» queda resuelto dentro del catálogo con las API del BOM actual; solo se esperan «4:3», «16:9», «1:1» y «Full».

## 8. Riesgos

| Riesgo | Impacto | Mitigación |
|--------|---------|------------|
| R-01: los títulos que no pasan por el catálogo reciben los 28 sp · 800 del token del inventario y pueden verse desproporcionados (A-04) | Medio: de los 11 diálogos de 2.0, los 6 `AlertDialog` crudos (permisos ×3 en `CameraPermissionDialogs`, compartir en `ShareOptionsDialog`, licencias en `GeneralSettingsSection`, nuevo/renombrar perfil en `ProfileSelector`) toman `headlineSmall` por defecto; de las 3 hojas, la ficha del visor (`PhotoDetailsBottomSheet`, `titleLarge` directo) cambia; también el estado vacío de la galería (`GalleryScreen`). Los 5 diálogos y 2 hojas del catálogo conservan `titleMedium` (D-10) | T24 (2)-(3) recorre uno por uno esos 6 diálogos, la ficha y el estado vacío en moto g84 y Galaxy S24 Ultra; los títulos largos se parten en dos líneas; si el propietario rechaza el tamaño, se anota en `implementation-notes.md` para que la spec de cada pantalla (020, 021, 022) los pase a `GeoNoteCamAlertDialog`/`GeoNoteCamBottomSheet`; esta spec no toca pantallas |
| R-02: `SubcomposeLayout` en grupos largos o dentro de `LazyColumn` | Bajo: coste de medida por grupo | Grupos de ≤ 10 filas (lienzo); el grupo no es perezoso y se mide una vez; si T24 muestra tirones, se sustituye por `Column` + separadores explícitos sin cambiar la firma |
| R-03: el interruptor crudo de «Campos visibles» y las tres `OutlinedCard` de la plataforma (`VisibleFieldsSection`, `CustomNoteSection`, `FormatAndPositionSection`) siguen en Ajustes 2.0 hasta la 021 (A-11) | Bajo: inconsistencia visible en una pestaña durante el intervalo 019 → 021 | Documentado en spec (fuera de alcance) y anotado en `implementation-notes.md` por T24 (6); la 021 reescribe esas tres secciones |
| R-04: cambiar `titleLarge`/`headlineSmall` y `outlineStrong` alcanza a pantallas que no se tocan aquí: la barra superior (`GeoNoteCamTopAppBar`: Ajustes, galería, importar), el estado vacío de la galería, la ficha del visor (`PhotoDetailsBottomSheet.kt:78`, pantalla «no cambia» salvo botones) y los 6 diálogos crudos (R-01); `outlineStrong` claro (#B8C0C8) solo lo usan el interruptor y el chip discontinuo, y el deslizador de exposición sigue en oscuro | Bajo: solo tamaño de título; consecuencia inevitable del token del inventario | T03 y T04 compilan `:app`; T24 (2)-(3) recorre cámara, Ajustes (4 pestañas), galería, visor con su ficha e importación en claro y oscuro |
| R-05: `minimumInteractiveComponentSize` agranda el layout de botones de 44/40/36 dp y descoloca composiciones ajustadas al lienzo | Medio para la 020 (carril de 44 dp + 10 dp) | Documentado en el contrato (`layout = max(size, 48 dp)`); la 020 usa `spacedBy(6.dp)`; T24 comprueba con «Mostrar límites de diseño» |
| R-06: pulsaciones sin respuesta visual al abandonar los componentes M3 (ripple) | Medio: el usuario no sabe si tocó | Todos los `clickable`/`toggleable`/`selectable` usan la indicación por defecto (`LocalIndication`, ripple M3); T24 (7) lo verifica en interruptor, chip, segmento, botones, botón y píldora sobre imagen, fila emergente y acción de la etiqueta |
| R-07: colores del sistema (API ≥ 31) con acentos poco saturados dejan el segmento seleccionado en claro con texto ilegible | Bajo | El fondo blanco y el borde distinguen el estado (A-03); T24 (8) en Galaxy S24 Ultra con dos fondos de pantalla distintos y «Usar colores del sistema» activado |
| R-08: la 020, 021 y 022 se redactan en paralelo con el inventario y no con estos contratos | Medio: parámetros que no existen o controles dibujados a mano | Los nombres del inventario se respetan; los parámetros añadidos son opcionales con valor por defecto (`eyebrow`, `backIcon`, `containerColor`, `expanded`, `summaryMonospace`, `summaryMaxLines`, `leadingIconTint`, `style`, `action`) y la sobrecarga de texto del botón sobre imagen es adicional; el único cambio obligatorio es `label` en `GeoNoteCamPopoverRow`, documentado en la sección 5. Avisos para las otras specs: la 020 debe retirar el `Modifier.border(1.dp, colors.accent, CircleShape)` manual de su plan y usar `expanded` (A-16); la 021 debería componer «MARCA DE AGUA › Campos» con `eyebrow` y «Reordenar» con `SectionLabelAction` (A-15) |

## 9. Estrategia de pruebas

- **Pruebas al final (A-01):** por decisión del propietario, las pruebas automáticas nuevas se escriben en la fase 5 («Pruebas y cierre»), no en cada tarea. Cada tarea de implementación termina con `./gradlew :core:designsystem:compileDebugKotlin` y `./gradlew ktlintCheck` sin errores; las que tocan componentes usados por las pantallas añaden `./gradlew :app:compileDevGmsDebugKotlin` para demostrar RF-015 (las pantallas compilan sin cambios). La excepción traslada la escritura de pruebas nuevas, no autoriza a dejar rotas las existentes: toda prueba existente que una tarea rompa se ajusta en esa misma tarea (T03 actualiza `typography_usesBundledFamilies` a 28 sp), de modo que `./gradlew testDebugUnitTest` y `ci.yml` siguen en verde al cerrar cada fase.
- **Unitarias (JVM puro, `./gradlew :core:designsystem:testDebugUnitTest`):** `IconTileTintTest` (T18, RF-002), `SwitchColorsTest` (T19, RF-001, RF-018), `ChipColorsTest` (T20, RF-006, con `overlayOutline` en claro y en oscuro), `SegmentedColorsTest` (T21, RF-005), `GeoNoteCamThemeTest` (T03: `typography_usesBundledFamilies`; T22: RF-003, RF-004, RF-007, RF-008, RF-010, RF-011, RF-012, RF-013, RF-014) y `ExpeditionPaletteTest` (T25: RF-007, RF-009, RF-014, RF-016, A-08). Las pruebas existentes de tema (`ThemeResolutionTest`, `GeoNoteCamAdaptiveThemeTest`, `SliderMathTest`, `ZoomDialMathTest`, `RotatedBoundsTest`, `BitmapDecoderUtilsTest`) deben seguir en verde. Sin `ui-test-junit4`, Robolectric ni capturas (F-43).
- **Integración:** la suite completa del proyecto (`./gradlew testDebugUnitTest ktlintCheck lintDebug assembleDevGmsDebug assembleDevHmsDebug`) demuestra que los ViewModels y pantallas de cámara, Ajustes y galería compilan y pasan sus pruebas con los componentes reestilizados (RF-015) y que `validate.py --feature 019` no da errores.
- **En dispositivo (T24):** moto g84 (Android 15) y Galaxy S24 Ultra (Android 16, colores del sistema, fuente al 130 %), vertical y horizontal, claro y oscuro: cámara 2.0 (botones circulares incluido el cambio de lente, chips de relación/perfil/nota, giro), Ajustes 2.0 (interruptores, subtítulos de dos líneas, segmentados, chips, tarjetas, cabeceras, vista previa, diálogos de restablecer, contador, perfil y licencias), galería y visor (diálogo de compartir con su subtítulo completo, ficha del visor, estado vacío, títulos), los 6 diálogos crudos y las 3 hojas (R-01), respuesta táctil (R-06), colores del sistema con dos fondos (R-07), nota de R-03 en `implementation-notes.md`, vistas previas de Android Studio de cada control nuevo (RNF-006).
- **De extremo a extremo:** no aplica (sin pruebas de interfaz instrumentadas, F-43).

## 10. Cumplimiento de la constitución

| Principio | Cómo lo cumple este plan |
|-----------|--------------------------|
| P1 | Solo cambia `:core:designsystem` (adaptador de interfaz); `:core:model` y los dominios no se tocan; ninguna dependencia nueva entre módulos |
| P2 | Esta tríada (spec, plan, tareas) se redacta y aprueba antes de tocar código; las pantallas se reservan a las specs 020, 021 y 022 |
| P3 | **Excepción del propietario para esta spec (A-01):** las pruebas existen (funciones puras de color, tokens, pruebas de tema) pero se escriben en la última fase, no antes de cada tarea; cada tarea aporta como evidencia la compilación y `ktlintCheck`, y T23 la suite completa en verde. La excepción no cubre las pruebas existentes: la que una tarea rompa se ajusta en esa misma tarea (T03), así ninguna fase termina en rojo |
| P4 | El módulo no hace I/O ni decodifica imágenes; las animaciones (≤ 200 ms) corren en el hilo de interfaz sin bloquearlo; sin bitmaps nuevos |
| P5 | Ningún texto en el módulo: títulos, etiquetas y descripciones accesibles llegan por parámetro; no se añaden claves a `strings.xml` (A-13) |
| P6 | Sin cambios de inyección: el módulo no tiene Koin |
| P7 | `GeoNoteCamOverlayButton` conserva `rotationDegrees` y la píldora gira con `rotateWithBounds` (A-09); nada recrea la Activity ni reinicia la cámara; vista previa de la marca intacta |
| P8 | Sin dependencias nuevas: todo con Compose Foundation/Material 3 ya en el BOM; borde discontinuo dibujado a mano (D-11) |
| P9 | Commits `feat(designsystem): …` y `test(designsystem): …` (spec 019); sin cambios de gobernanza |
| P10 | El módulo no registra telemetría ni errores (no hay fallos posibles); las pantallas conservan su `screen_view`; R8 y flavors sin cambios |

## 11. Auditoría de consistencia

**Resultado:** APROBADA
**Fecha:** 2026-10-26

Auditoría cruzada de `docs/constitution.md`, `spec.md` y este plan tras las revisiones de fidelidad y de auditoría del 2026-10-26 (tres hallazgos bloqueantes y catorce menores, todos resueltos en los tres artefactos; el estado de los artefactos sigue en Borrador hasta la aprobación del propietario). `python .agents/skills/sdd-workflow/scripts/validate.py --feature 019` → 0 errores, 0 avisos.

| Comprobación | Resultado | Observaciones |
|--------------|-----------|---------------|
| Cada requisito de spec.md tiene diseño y prueba | Sí | Los 18 RF están en la sección 4 con componente y prueba o comprobación (T15, T24); el estado «selector abierto» (RF-007) y la acción de texto (RF-010) entraron en esta revisión |
| Nada del plan excede el alcance de spec.md | Sí | `summaryMonospace` y `backIcon` quedaron respaldados en RF-004 y RF-011; `expanded`, `summaryMaxLines`, `overlayOutline`, `chevron`, `SectionLabelAction` y la sobrecarga de texto nacen de RF-007, RF-017, A-14, A-17, A-15 y el caso límite del texto largo; solo cambia `:core:designsystem` |
| Ningún principio de la constitución se incumple | Sí | P3 con excepción del propietario (A-01), que no cubre las pruebas existentes: T03 ajusta `typography_usesBundledFamilies` y cada fase termina en verde |
| El stack usado está autorizado | Sí | Compose Foundation/Material 3 del BOM 2024.11.00; sin dependencias nuevas (D-11, D-14) |
| Se reutiliza lo existente; no hay abstracciones duplicadas | Sí | D-03, D-04, D-05; la fila existente conserva icono plano y subtítulo de dos líneas (A-05) |
| Cada caso límite y cada RNF tiene respuesta | Sí | Controles sobre imagen en tema claro (D-12), texto > 4 caracteres (D-14), opacidad no acumulada y un solo interruptor anunciado (§3 `ListRowLayout`/`GeoNoteCamListRow`), cabecera con etiqueta al 130 % (§3 `GeoNoteCamScreenHeader`); R-03, R-06 y R-07 tienen tarea en T24 (6)-(8) |
| Coherencia interna | Sí | Nombres y contratos iguales en §3, §4, §5 y tasks.md; T22/T25 una tarea por archivo de pruebas; T26 añadido sin renumerar |
| Fidelidad a los lienzos y a las decisiones del propietario | Sí | Cámara B y ajustes A; dial de zoom, EV, enfoque y marca en vivo intactos; única excepción registrada: fondo del botón de lente al 72 % (A-07) |

Hallazgos de las revisiones y cómo quedaron resueltos:

| ID | Hallazgo | Resolución |
|----|----------|------------|
| H-01 | Bloqueante: el estado «selector abierto» del botón del carril no tenía requisito ni parámetro y la 020 lo dibujaba a mano | RF-007 con escenario propio, A-16, `expanded` en §5, estados en §3 y §5, vista previa de T15; aviso a la 020 en R-08 |
| H-02 | Bloqueante: el dibujo común recortaba a una línea subtítulos de 2.0 que ocupan dos | `summaryMaxLines` (1 en la fila de lista, 2 en la fila existente), A-05, RF-017 con escenario, T11 comprueba «Quitar ubicación» |
| H-03 | Bloqueante: T03 dejaba en rojo `typography_usesBundledFamilies` hasta T22 | T03 ajusta la prueba en la misma tarea; regla en A-01, §1, §9 y P3 |
| H-04 | El ejemplo de RF-006 usaba el dial de zoom, que no es chip | Escenario con los chips de relación de aspecto; el dial queda explícitamente sin cambios |
| H-05 | El botón de cambio de lente pasaba del 78 % al 72 % sin registrarlo | Excepción explícita en A-07, «Fuera de alcance», RF-015 y D-05 |
| H-06 | La tarjeta de vista previa llevaba borde fuerte sin respaldo en lienzo ni inventario | Borde `outline` (inventario); A-08 reescrita; RF-013 y T04 ajustados |
| H-07 | La baldosa neutra en las filas existentes significaba «apagado» | Icono plano de 24 dp como hoy (A-05, D-03, T11) |
| H-08 | Títulos de diálogo y hoja a 28 sp sin respaldo en lienzo; recuento real de pantallas alcanzadas | `titleMedium` en diálogo y hoja del catálogo (RF-014, A-04, D-10, T04); R-01 y R-04 con los 6 diálogos crudos, la ficha del visor y el estado vacío; T24 los enumera |
| H-09 | T22 agrupaba dos archivos de pruebas | T22 (`GeoNoteCamThemeTest`) y T25 (`ExpeditionPaletteTest`) sin renumerar; la contingencia de R-01 desaparece con D-10 |
| H-10 | «Reordenar» no tenía pieza en el catálogo | `SectionLabelAction` (RF-010, A-15, D-13, T07) |
| H-11 | Flecha, peso del segmento seleccionado y ancho completo del segmentado sin fijar | `chevron` #9BA4AC (A-17), 700/600 y `fillMaxWidth()` + `weight(1f)` en §3 y T13 |
| H-12 | Cabecera de 44 dp fijos no cabía con etiqueta y fuente al 130 % | `heightIn(min = headerButton)`, RF-011, caso límite, T12 y T24 |
| H-13 | Controles sobre imagen con `outlineStrong` opaco en tema claro | `overlayOutline` (A-14, D-12) en botón, píldora, fila emergente y chip sobre imagen; T01, T14–T17, T20 |
| H-14 | Opacidad acumulada y dos interruptores anunciados en la fila | §3 fija el alfa en inicio/título/resumen y `clearAndSetSemantics` en modo conmutable; T09 dividido en T09 y T26; T24 (4) |
| H-15 | `summaryMonospace` y `backIcon` sin respaldo en la spec | RF-004 (monoespaciada para nombre de archivo o ruta) y RF-011 («cerrar» en modo selección) |
| H-16 | El caso límite del texto largo no tenía diseño | Sobrecarga de texto con reducción hasta 10 sp (D-14, T15) |
| H-17 | R-03, R-06 y R-07 sin tarea que las ejecute | T24 (6), (7) y (8) |

Nota cruzada (fuera de esta spec; revisada el 2026-10-26 por el juez de coherencia): la 020 usa `expanded` en el botón de relación, sin borde manual; la 021 usa `eyebrow` para «MARCA DE AGUA › Campos» y `SectionLabelAction` para «Reordenar», y no usa el modo de fila con interruptor y toque a la vez (`ListRowTrailing.Switch` más `onClick`), que queda en el catálogo sin consumidor previsto.

# Tareas 010: Design System 2.0 «Expedición»

> **Estado:** Aprobado
> **Plan:** [plan.md](plan.md) · **Especificación:** [spec.md](spec.md)

## Fase 1: Tokens y resolución de tema (puro)

- [x] **T01** Modelo `ThemeMode` y dependencia del sistema de diseño
  - Requisitos: RF-005
  - Archivos: `core/model/src/main/kotlin/com/oqaris/geonotecam/core/model/ThemeMode.kt`, `core/designsystem/build.gradle.kts`
  - Hecho cuando: `:core:model` compila con el enum y `:core:designsystem` declara `implementation(project(":core:model"))`.

- [x] **T02** Paleta «Expedición» pura con pruebas
  - Requisitos: RF-001, RF-004, RF-003
  - Archivos: `core/designsystem/src/main/kotlin/com/oqaris/geonotecam/core/designsystem/theme/ExpeditionPalette.kt`, `core/designsystem/src/test/kotlin/com/oqaris/geonotecam/core/designsystem/theme/ExpeditionPaletteTest.kt`
  - Hecho cuando: `ExpeditionPaletteTest` pasa comprobando cada hexadecimal del §4 del plan 2.0 y que aviso/éxito/información/error difieren del acento.

- [x] **T03** Resolución de tema y de colores del sistema
  - Requisitos: RF-005, RF-006, RF-007, RF-008
  - Archivos: `theme/ExpeditionPalette.kt`, `core/designsystem/src/test/kotlin/com/oqaris/geonotecam/core/designsystem/theme/ThemeResolutionTest.kt`
  - Hecho cuando: `ThemeResolutionTest` cubre la tabla de RF-005, la cámara siempre oscura y el corte de Android 12 (SDK 31).

## Fase 2: Tema Compose

- [x] **T04** Esquemas M3 y colores semánticos
  - Requisitos: RF-001, RF-004
  - Archivos: `theme/Color.kt`
  - Hecho cuando: `GeoNoteCamLightColorScheme`, `GeoNoteCamDarkColorScheme`, `GeoNoteCamColors` y `LocalGeoNoteCamColors` se construyen desde `ExpeditionPalette`.

- [x] **T05** Tipografía empaquetada y escala
  - Requisitos: RF-002, RF-003
  - Archivos: `core/designsystem/src/main/res/font/*.ttf`, `core/designsystem/src/main/res/raw/ofl_*.txt`, `theme/Type.kt`
  - Hecho cuando: `GeoNoteCamTypography` usa `ArchivoFamily` y existe `GeoNoteCamTextStyles.data` con `PlexMonoFamily` 14 sp.

- [x] **T06** Formas, espaciado y tema con modo
  - Requisitos: RF-003, RF-005, RF-006, RF-007, RF-008
  - Archivos: `theme/Shape.kt`, `theme/Spacing.kt`, `theme/Theme.kt`, `core/designsystem/src/test/kotlin/com/oqaris/geonotecam/core/designsystem/theme/GeoNoteCamThemeTest.kt`, `core/designsystem/src/test/kotlin/com/oqaris/geonotecam/core/designsystem/theme/GeoNoteCamAdaptiveThemeTest.kt`
  - Hecho cuando: `GeoNoteCamTheme` acepta `ThemeMode`, `dynamicColor` vale `false` por defecto, existe `GeoNoteCamCameraTheme` y las pruebas de tokens se actualizan (radios 10/8/16 dp y token de 12 dp).

## Fase 3: Componentes

- [x] **T07** Matemática de controles continuos
  - Requisitos: RF-011
  - Archivos: `component/slider/SliderMath.kt`, `component/zoom/ZoomDialMath.kt`, `core/designsystem/src/test/kotlin/com/oqaris/geonotecam/core/designsystem/component/SliderMathTest.kt`, `core/designsystem/src/test/kotlin/com/oqaris/geonotecam/core/designsystem/component/ZoomDialMathTest.kt`
  - Hecho cuando: las pruebas verifican acotado, fracciones, rango vacío y el mapeo logarítmico ida y vuelta.

- [x] **T08** Chip, segmentado, deslizadores y filas
  - Requisitos: RF-009, RF-011
  - Archivos: `component/chip/GeoNoteCamChip.kt`, `component/segmented/GeoNoteCamSegmented.kt`, `component/slider/GeoNoteCamSlider.kt`, `component/settings/GeoNoteCamSettingsRow.kt`, `component/settings/GeoNoteCamSectionHeader.kt`
  - Hecho cuando: cada componente recibe textos por parámetro y tiene `@PreviewLightDark`.

- [x] **T09** Hoja inferior, dial de zoom, anillo de enfoque y tarjeta de vista previa
  - Requisitos: RF-009, RF-011
  - Archivos: `component/sheet/GeoNoteCamBottomSheet.kt`, `component/zoom/GeoNoteCamZoomDial.kt`, `component/focus/FocusRing.kt`, `component/card/WatermarkPreviewCard.kt`
  - Hecho cuando: el dial usa `ZoomDialMath` para acotar y posicionar, y los cuatro componentes tienen vista previa clara y oscura.

- [x] **T10** Re-estilizado de componentes existentes y cámara oscura
  - Requisitos: RF-010, RF-006
  - Archivos: `component/button/GeoNoteCamShutterButton.kt`, `component/button/GeoNoteCamCircleIconButton.kt`, `component/card/GeoNoteCamSectionCard.kt`, `component/dialog/GeoNoteCamAlertDialog.kt`, `component/topbar/GeoNoteCamTopAppBar.kt`, `feature/camera/presentation/src/main/kotlin/com/oqaris/geonotecam/feature/camera/presentation/CameraScreen.kt`, `feature/gallery/presentation/src/main/kotlin/com/oqaris/geonotecam/feature/gallery/presentation/PhotoPreviewScreen.kt`
  - Hecho cuando: los cinco componentes usan los tokens 2.0 sin cambiar parámetros públicos y cámara y visor se envuelven en `GeoNoteCamCameraTheme`; suite JVM y `ktlintCheck` en verde.

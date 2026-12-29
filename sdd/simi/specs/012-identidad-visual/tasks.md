# Tareas 012: Identidad visual

> **Estado:** Aprobado
> **Plan:** [plan.md](plan.md) · **Especificación:** [spec.md](spec.md)

Convenciones de este desglose: los comandos se ejecutan desde la raíz del repositorio; `./gradlew` es `.\gradlew` en PowerShell. Paquete base `com.makisimi`; las rutas de Kotlin siguen `<módulo>/src/main/kotlin/com/makisimi/<módulo>/` y las pruebas `<módulo>/src/test/kotlin/...` o `<módulo>/src/androidTest/kotlin/...`; `…/designsystem/` abrevia `core/designsystem/src/main/kotlin/com/makisimi/core/designsystem/`. Cada tarea que añade comportamiento escribe primero su prueba, con el nombre de la trazabilidad del plan (en JVM entre comillas invertidas; en las instrumentadas, en camelCase). Los filtros de una clase JVM van en `testDebugUnitTest --tests`; los de una instrumentada, con `-Pandroid.testInstrumentationRunnerArguments.class=…`, una clase por invocación. Las instrumentadas corren con el flavor `mock` en el moto g84 (`ANDROID_SERIAL=ZT322JPN6C`, navegación de tres botones, `wm user-rotation lock 0`) y, cuando se indica, en los AVD `maki_x86_64_api36` (gestos) y `Pixel_4_-_API_29_-_10`, con `adb shell settings put secure show_ime_with_hard_keyboard 1` antes de las pruebas de teclado. Las búsquedas de código se ejecutan en Git Bash con `git grep --untracked`, que ve también los archivos nuevos aún sin añadir y, como respeta `.gitignore`, no entra en `build/`. Los iconos se dibujan desde los SVG de los bocetos: cada `<path>` se copia de su atributo `d`, y cada `<circle>` y `<rect>` se traslada con su misma geometría (el círculo, como dos arcos; el rectángulo, con las esquinas de su `rx`), todos con trazo de 2 y sin relleno. Toda tarea termina además, como pide AGENTS.md, con `./gradlew test lint detekt`, `python tools/check_design_tokens.py` y `python .claude/skills/sdd-workflow/scripts/validate.py` sin errores; la que restila un archivo que importa `androidx.compose.material.icons` termina también con `git grep --untracked -n "androidx.compose.material.icons" -- <ese archivo>` sin resultados. La implementación se detiene al final de cada fase.

**Orden (D-13):** las fases 1 a 4 (bloques 1 y 2 del plan); después la fase 6 de la 003 (sus T33 a T41, sin cambios); después las fases 5 a 9 (bloques 3 y 4). La 003 se certifica después de la T49 de esta lista: A-18 lo construye la T37, A-19 la T41 y la T43, y la T49 prueba la franja con letra grande.

## Fase 1: Paleta, formas, tipografía y logo

- [x] **T01** Fijar la paleta clara y oscura por papeles y ampliar la prueba de contraste
  - Requisitos: RF-001, RF-011, RNF-001, D-01, D-08, A-07, A-09
  - Archivos: `…/designsystem/theme/MakiPalette.kt`, `…/designsystem/theme/ColorSchemes.kt` (constructor completo de `ColorScheme`), `…/designsystem/theme/Tokens.kt` (`MakiExtendedColors.accentText`), `core/designsystem/src/test/kotlin/com/makisimi/core/designsystem/theme/MakiThemeContrastTest.kt`
  - Hecho cuando: `./gradlew :core:designsystem:testDebugUnitTest --tests "*MakiThemeContrastTest*"` pasa con «cada par de la tabla cumple su umbral en claro y en oscuro» (la lista de pares de §5 del plan, con «surface / accentText» en lugar de «surface / accent»), «la tinta sobre el naranja y el blanco sobre el turquesa pleno superan 4,5 a 1» y «cada papel del esquema claro y del oscuro tiene el valor de la tabla de §5»; `./gradlew :app:compileMockDevDebugKotlin` termina sin errores

- [x] **T02** Añadir las familias de categoría con sus cinco tonos
  - Requisitos: RF-007, RF-010, RF-011, RNF-001, D-05, D-08, A-05
  - Archivos: `…/designsystem/theme/Tokens.kt` (`MakiCategoryColor`, `MakiCategoryPalette`, `MakiCategoryFamily`, `of`), `…/designsystem/theme/MakiPalette.kt`, `…/designsystem/theme/MakiTheme.kt` (`categoryPalette`), `core/designsystem/src/test/kotlin/com/makisimi/core/designsystem/theme/MakiThemeContrastTest.kt`
  - Hecho cuando: `./gradlew :core:designsystem:testDebugUnitTest --tests "*MakiThemeContrastTest*"` pasa con «el texto y el recuento contrastan 4,5 a 1 sobre cada contenedor de categoría en claro y en oscuro», «cada icono y cada marca de texto contrastan 3 a 1 sobre su cuadrado en claro y en oscuro» y «of devuelve la familia pedida y Neutral es el turquesa claro»; los valores son los de la tabla de familias de §5 (en oscuro, el icono en su tono claro)

- [x] **T03** Fijar los cuatro radios, la esquina protagonista, la elevación, el alfa y los tamaños nuevos
  - Requisitos: RF-003, RF-004, RNF-001, D-03, D-12
  - Archivos: `…/designsystem/theme/Shapes.kt`, `…/designsystem/theme/Tokens.kt` (`MakiHeroCorner`, `MakiExtendedShapes`, `MakiElevation`, `MakiAlpha`, `MakiSizes`), `…/designsystem/theme/MakiTheme.kt` (`extendedShapes`, `elevation`, `alpha`), `core/designsystem/src/test/kotlin/com/makisimi/core/designsystem/theme/MakiTokensTest.kt`
  - Hecho cuando: `./gradlew :core:designsystem:testDebugUnitTest --tests "*MakiTokensTest*"` pasa con «los radios son 8, 16 y 28 más la píldora», «los huecos de Material, el botón de icono, los campos y los chips solo usan esos radios», «hero deja pequeña la esquina indicada y grandes las otras tres», «dock y chip son altos mínimos y los controles alcanzan touchTarget» y «MakiElevation y MakiAlpha tienen sus valores por defecto», además de las existentes
  - Nota de A-10: MakiElevation pasa a MakiShadows; la prueba se llama ahora «MakiAlpha tiene su valor por defecto» y las sombras tienen las suyas en MakiTokensTest y MakiShadowsTest

- [x] **T04** [P] Empaquetar Nunito con la reserva del 900 y definir los quince papeles tipográficos
  - Requisitos: RF-002, RF-015, RNF-002, D-02, A-04
  - Archivos: `core/designsystem/src/main/res/font/nunito_wght.ttf` (Nunito variable de Google Fonts, licencia OFL), `core/designsystem/NUNITO-OFL.txt`, `…/designsystem/theme/Typography.kt`, `core/designsystem/src/test/kotlin/com/makisimi/core/designsystem/theme/MakiTypographyTest.kt`
  - Hecho cuando: `./gradlew :core:designsystem:testDebugUnitTest --tests "*MakiTypographyTest*"` pasa con «los quince estilos usan Nunito», «títulos en Black y cuerpo y etiquetas en SemiBold», «la familia son dos ResourceFont de nunito_wght con carga local opcional y eje wght 600 y 900» y «detrás del 900 está sans-serif-black y el 600 cae en la negrita del sistema»; `MakiFontFamily` lleva `@OptIn(ExperimentalTextApi::class)` con su motivo; el tamaño del archivo de la fuente queda anotado en el mensaje del commit; `./gradlew :app:assembleMockDevDebug` termina sin errores

- [x] **T05** [P] Mover el logo al sistema de diseño sin cambiar el splash ni el icono de la app
  - Requisitos: RF-013, D-14
  - Archivos: `core/designsystem/src/main/res/drawable/maki_logo.xml` (desde `app/src/main/res/drawable/ic_splash_logo.xml`, relleno blanco), `app/src/main/res/values/themes.xml`, `app/src/main/res/drawable/ic_launcher_foreground.xml`, `app/src/main/res/values/colors.xml` (sin `splash_logo`), `specs/012-identidad-visual/evidencia/`
  - Hecho cuando: `./gradlew :app:assembleMockDevDebug lint` termina sin errores; `git grep --untracked -n "ic_splash_logo\|splash_logo" -- app core feature` no devuelve nada; las capturas del splash y del icono del lanzador en el moto g84, antes y después, son iguales (las cuatro en `specs/012-identidad-visual/evidencia/`)

## Fase 2: Iconos y cierre del bloque 1

- [x] **T06** Dibujar el tipo de las marcas, las dos de texto y las ocho primeras marcas de categoría
  - Requisitos: RF-007, RF-014, D-06, A-05
  - Archivos: `…/designsystem/icons/MakiIcons.kt` (`MakiCategoryMark`; `alphabet`, `numbers`, `greeting`, `question`, `family`, `heart`, `cutlery`, `house`, `shirt`, `palette`), `core/designsystem/src/main/res/values/strings.xml` («Aa», «12», `translatable="false"`), `core/designsystem/src/test/kotlin/com/makisimi/core/designsystem/icons/MakiIconsTest.kt`
  - Hecho cuando: `./gradlew :core:designsystem:testDebugUnitTest --tests "*MakiIconsTest*"` pasa con «cada icono mide 24 y solo tiene trazos de 2 con extremos y uniones redondeados» y «las marcas de texto apuntan a sus recursos»; los vectores salen de los SVG de `specs/012-identidad-visual/bocetos/Iconos.dc.html` con la regla del preámbulo (rutas, círculos y rectángulos); la captura de la vista previa de estas marcas, a 24 dp y a 28 dp sobre su cuadrado de 44, queda en `specs/012-identidad-visual/evidencia/` para David

- [x] **T07** Dibujar las diez marcas de categoría restantes y la genérica
  - Requisitos: RF-007, RF-014, D-06, A-05
  - Archivos: `…/designsystem/icons/MakiIcons.kt` (`paw`, `leaf`, `clock`, `pin`, `book`, `briefcase`, `ball`, `star`, `sparkle`, `motion`, `generic`), `core/designsystem/src/test/kotlin/com/makisimi/core/designsystem/icons/MakiIconsTest.kt`
  - Hecho cuando: `MakiIconsTest` pasa con «hay dieciocho marcas de vector, dos de texto y la genérica» y la comprobación de trazo sobre todas; los vectores salen de `Iconos.dc.html` con la regla del preámbulo; la captura de la vista previa de las veinte marcas y la genérica queda en `evidencia/`

- [x] **T08** Dibujar la primera mitad de los iconos de interfaz
  - Requisitos: RF-014, D-10
  - Archivos: `…/designsystem/icons/MakiIcons.kt` (`MakiIcons.Ui`: `translator`, `catalog`, `settings`, `play`, `pause`, `stop`, `repeat`, `edit`, `close`, `check`, `dropDown`), `core/designsystem/src/test/kotlin/com/makisimi/core/designsystem/icons/MakiIconsTest.kt`
  - Hecho cuando: `MakiIconsTest` pasa con la comprobación de trazo sobre estos once; los del menú y de los flotantes salen de `Main.dc.html` y `Menus.dc.html` con la regla del preámbulo; la captura de su vista previa queda en `evidencia/`

- [x] **T09** Dibujar la segunda mitad de los iconos de interfaz
  - Requisitos: RF-014, D-10
  - Archivos: `…/designsystem/icons/MakiIcons.kt` (`warning`, `info`, `chevronRight`, `chevronUp`, `chevronDown`, `back`, `search`, `framingFace`, `framingTorso`, `framingFull`), `core/designsystem/src/test/kotlin/com/makisimi/core/designsystem/icons/MakiIconsTest.kt`
  - Hecho cuando: `MakiIconsTest` pasa con «hay veintiún iconos de interfaz» y la comprobación de trazo sobre todos los vectores; los chevrones salen de `Catalogo.dc.html` con la regla del preámbulo; la captura de la vista previa de los veintiuno queda en `evidencia/`

- [x] **T10** Cerrar el bloque 1 con la suite en verde
  - Requisitos: RF-001, RF-002, RF-003, D-13
  - Archivos: las pruebas existentes que hayan roto la paleta, la fuente o las formas (solo se ajustan esperas, nunca aserciones)
  - Hecho cuando: `./gradlew test lint detekt` y `./gradlew :app:connectedMockDevDebugAndroidTest` en el moto g84 terminan en verde

## Fase 3: Componentes

- [x] **T11** Restilar `MakiButton`: principal naranja con esquina protagonista y sombra, contorno blanco, deshabilitado por alfa
  - Requisitos: RF-003, RF-005, RNF-001, D-04
  - Archivos: `…/designsystem/components/MakiButton.kt`, `app/src/androidTest/kotlin/com/makisimi/app/MakiComponentsTest.kt` (nueva, con `createComposeRule`)
  - Hecho cuando: `./gradlew :app:connectedMockDevDebugAndroidTest -Pandroid.testInstrumentationRunnerArguments.class=com.makisimi.app.MakiComponentsTest` pasa con «el botón principal tiene pequeña la esquina inferior izquierda» y «deshabilitado conserva el tono y baja la opacidad» en Primary; `git grep --untracked -n "MakiButtonStyle.Accent" -- app core feature` no devuelve nada; la vista previa usa `MakiIcons.Ui.repeat` y `git grep --untracked -n "androidx.compose.material.icons" -- core/designsystem/src/main/kotlin/com/makisimi/core/designsystem/components/MakiButton.kt` no devuelve nada

- [x] **T12** Dar estilos a `MakiIconButton` y `MakiFloatingButton`
  - Requisitos: RF-003, RF-005, RNF-001, D-04
  - Archivos: `…/designsystem/components/MakiIconButton.kt`, `…/designsystem/components/MakiFloatingButton.kt`, `app/src/androidTest/kotlin/com/makisimi/app/MakiComponentsTest.kt`
  - Hecho cuando: `MakiComponentsTest` pasa en el moto g84 con «deshabilitado conserva el tono y baja la opacidad» en las cuatro variantes de cada componente, «el botón de icono es un cuadrado de al menos 48 dp con esquinas de 16», «el flotante con corner usa la esquina protagonista» y «el flotante de texto crece a lo ancho»; las vistas previas usan `MakiIcons.Ui`

- [x] **T13** Restilar `MakiTextField` con la forma de campo y el icono inicial
  - Requisitos: RF-006, D-03, D-04
  - Archivos: `…/designsystem/components/MakiTextField.kt`, `app/src/androidTest/kotlin/com/makisimi/app/MakiComponentsTest.kt`
  - Hecho cuando: `MakiComponentsTest` pasa con «con el foco el borde del campo pasa a turquesa pleno», «el icono inicial se muestra» y «con cuatro líneas el texto queda dentro del borde»; el botón de borrar usa `MakiIcons.Ui.close`

- [x] **T14** Crear `MakiChip`
  - Requisitos: RF-009, RNF-001, D-03, D-04
  - Archivos: `…/designsystem/components/MakiChip.kt`, `app/src/androidTest/kotlin/com/makisimi/app/MakiComponentsTest.kt`
  - Hecho cuando: `MakiComponentsTest` pasa con «un chip pulsable mide al menos 48 dp de alto», «highlightRange pinta esas letras con highlight», «colors prevalece sobre el relleno del estilo», «Dashed dibuja un borde discontinuo» y «con cuatro líneas el texto queda dentro de la forma del chip»; hay vistas previas de los cinco estilos en claro y en oscuro

- [x] **T15** Crear `MakiCard` y `MakiCategoryTile`
  - Requisitos: RF-003, RF-007, RNF-001, D-05
  - Archivos: `…/designsystem/components/MakiCard.kt`, `…/designsystem/components/MakiCategoryTile.kt`, `app/src/androidTest/kotlin/com/makisimi/app/MakiCategoryTileTest.kt` (nueva), `app/src/androidTest/kotlin/com/makisimi/app/MakiComponentsTest.kt`
  - Hecho cuando: `MakiComponentsTest` pasa con «MakiCard deja pequeña la esquina que recibe y grandes las otras tres»; `MakiCategoryTileTest` pasa con «Preguntas y pronombres cabe en dos líneas sin desbordar», «la tarjeta se anuncia con nombre y recuento sin leer la marca», «la marca de texto se pinta y está oculta para la accesibilidad», «la tarjeta usa la esquina que recibe» y «la marca de vector se pinta a 28 dp en su cuadrado de 44»

- [x] **T16** [P] Crear `MakiDock`
  - Requisitos: RF-004, RNF-001, RNF-004, D-09
  - Archivos: `…/designsystem/components/MakiDock.kt`, `app/src/androidTest/kotlin/com/makisimi/app/MakiDockTest.kt` (nueva)
  - Hecho cuando: `./gradlew :app:connectedMockDevDebugAndroidTest -Pandroid.testInstrumentationRunnerArguments.class=com.makisimi.app.MakiDockTest` pasa con «el activo muestra icono y nombre y los otros solo el icono con su nombre como descripción», «cada sección es una pestaña y la activa está seleccionada», «pulsar una sección avisa su identificador», «cada ítem mide al menos 48 dp», «la píldora es blanca», «con visible falso no hay píldora» y «el resalte termina de moverse en 250 ms»

## Fase 4: Escena, margen y cierre del bloque 2

- [x] **T17** Crear la escena del avatar y la insignia del logo
  - Requisitos: RF-010, RF-013, D-07, D-14
  - Archivos: `…/designsystem/components/MakiAvatarScene.kt` (`MakiScene`, `MakiSceneStyle`, `MakiSceneSemantics`), `…/designsystem/components/MakiLogoBadge.kt`, `app/src/androidTest/kotlin/com/makisimi/app/MakiComponentsTest.kt`
  - Hecho cuando: `MakiComponentsTest` pasa con «con circle 1 la escena es un círculo y las esquinas de su caja quedan transparentes», «Panel deja pequeña la esquina pedida y pinta su forma orgánica dentro», «la escena expone su valor en la propiedad semántica de prueba» y «la insignia pinta el logo sobre el turquesa pleno»; hay vistas previas de Blob, Panel, Panel a medio camino y círculo, en claro y en oscuro

- [x] **T18** Transportar la escena con el rectángulo del avatar
  - Requisitos: RF-010, D-07
  - Archivos: `core/ui/src/main/kotlin/com/makisimi/core/ui/avatar/AvatarFrame.kt` (`AvatarFrame.scene`, `publish(…, scene)`, `slotFrame(owner, bounds, scene)` y `AvatarSlot(scene)`, que vuelve a publicar si cambia la escena), `core/ui/src/test/kotlin/com/makisimi/core/ui/avatar/AvatarFrameStateTest.kt`, `app/src/androidTest/kotlin/com/makisimi/app/AvatarSceneTest.kt` (nueva)
  - Hecho cuando: `./gradlew :core:ui:testDebugUnitTest --tests "*AvatarFrameStateTest*"` pasa con «la escena viaja con el rectángulo» y «publicar otra escena en el mismo sitio la sustituye», además de las existentes; `AvatarSceneTest` pasa con «cambiar solo la escena la vuelve a publicar»

- [x] **T19** Pintar la escena en el escenario
  - Requisitos: RF-010, D-07
  - Archivos: `feature/stage/presentation/src/main/kotlin/com/makisimi/feature/stage/presentation/StageScreen.kt`, `feature/stage/presentation/src/main/kotlin/com/makisimi/feature/stage/presentation/StageRoute.kt`, `app/src/main/kotlin/com/makisimi/app/ui/AvatarHost.kt`, `app/src/androidTest/kotlin/com/makisimi/app/AvatarSceneTest.kt`
  - Hecho cuando: `./gradlew :app:connectedMockDevDebugAndroidTest -Pandroid.testInstrumentationRunnerArguments.class=com.makisimi.app.AvatarSceneTest` pasa, con la superficie vacía, con «StageScreen pinta la escena detrás de la superficie y sin escena no hay forma», «Panel pinta la forma orgánica dentro de la tarjeta» y «la escena oscura se pinta detrás de la superficie»; `StageScreenTest` y `MainActivityMockTest` siguen pasando

- [x] **T20** [P] Añadir el margen de la píldora a `:core:ui`
  - Requisitos: RF-004, D-12
  - Archivos: `core/ui/src/main/kotlin/com/makisimi/core/ui/DockInset.kt` (`LocalDockInset` como `compositionLocalOf { Dp.Hairline }`, `sectionBottomPadding()`), `app/src/androidTest/kotlin/com/makisimi/app/DockInsetTest.kt` (nueva)
  - Hecho cuando: `DockInsetTest` pasa con «sin teclado, sectionBottomPadding es el margen de la píldora» y «sin píldora, sectionBottomPadding es cero»; `python tools/check_design_tokens.py` no marca nada en `core/ui`

- [x] **T21** Restilar el mensaje de estado, la etiqueta, el indicador de carga y los avisos
  - Requisitos: RF-012, RF-014, D-04
  - Archivos: `…/designsystem/components/MakiStateMessage.kt` (`visual`), `…/designsystem/components/MakiTag.kt`, `…/designsystem/components/MakiLoadingIndicator.kt`, `…/designsystem/components/MakiSnackbarHost.kt`, `app/src/androidTest/kotlin/com/makisimi/app/MakiComponentsTest.kt`
  - Hecho cuando: `MakiComponentsTest` pasa con «el indicador de carga es turquesa pleno» y «el aviso tiene fondo tinta y texto menta pálida»; `StageErrorPopupTest` y `CatalogScreenTest` siguen pasando en el moto g84; los cuatro componentes usan `MakiIcons.Ui` y ningún icono de `androidx.compose.material.icons`

- [x] **T22** Restilar los chips de elección, el menú y la hoja inferior
  - Requisitos: RF-003, RF-014, D-03, D-04
  - Archivos: `…/designsystem/components/MakiChoiceChips.kt`, `…/designsystem/components/MakiMenuButton.kt`, `…/designsystem/components/MakiBottomSheet.kt`
  - Hecho cuando: `git grep --untracked -n "androidx.compose.material.icons" -- core/designsystem/src/main` solo devuelve `MakiNavigationBar.kt`; `TranslatorKeyboardTest` y `TranslateScreenTest` (la hoja) siguen pasando en el moto g84

- [x] **T23** Cerrar el bloque 2 con la suite completa en verde
  - Requisitos: RF-003, RF-005, D-13
  - Archivos: las pruebas existentes que hayan roto la fuente o los componentes (solo se ajustan esperas, nunca aserciones)
  - Hecho cuando: `./gradlew test lint detekt` y `./gradlew :app:connectedMockDevDebugAndroidTest` en el moto g84 y en `maki_x86_64_api36` terminan en verde, incluida la medida de 200 ms de `CatalogFlowTest`; `python .claude/skills/android-architecture/scripts/audit_modules.py .` sin hallazgos

## Fase 5: Márgenes y píldora (después de la fase 6 de la 003)

- [x] **T24** [P] Pasar las listas del catálogo a `sectionBottomPadding()`, sin cambio visible todavía
  - Requisitos: RF-004, D-12
  - Archivos: `feature/catalog/presentation/src/main/kotlin/com/makisimi/feature/catalog/presentation/components/CategoryList.kt`, `…/components/SignList.kt`, `…/components/SearchResults.kt`, `…/components/SignDetail.kt` (desplazable con el mismo relleno). Hecho así: `CatalogScreen.kt` calcula el relleno una vez y los cuatro lo reciben por `contentPadding` (revisión de la fase 5)
  - Hecho cuando: `./gradlew :feature:catalog:presentation:compileDebugKotlin` termina sin errores; `CatalogFlowTest`, `CatalogScreenTest` y `AvatarHeaderTest` siguen pasando en el moto g84 (con la barra inferior, el margen de la píldora es cero y el relleno es el del teclado)

- [x] **T25** [P] Terminar la zona del traductor y los avisos del catálogo sobre el margen de la píldora
  - Requisitos: RF-004, RF-012, D-12
  - Archivos: `feature/translate/presentation/src/main/kotlin/com/makisimi/feature/translate/presentation/TranslateScreen.kt` (relleno inferior `LocalDockInset` en el `Box` del escenario y sus tres `Popup`), `feature/catalog/presentation/src/main/kotlin/com/makisimi/feature/catalog/presentation/SignCatalogRoute.kt` (avisos), `app/src/androidTest/kotlin/com/makisimi/app/TranslateScreenTest.kt`
  - Hecho cuando: `TranslateScreenTest` pasa con «con el margen de la píldora, el escenario, el lápiz y el anfitrión de avisos quedan por encima de él» (con `LocalDockInset` provisto en la prueba); `MainActivityMockTest` y `TranslatorFlowTest` siguen pasando

- [x] **T26** [P] Llevar `MainTestTags` a su propio archivo con las etiquetas de la píldora
  - Requisitos: RF-004, D-09
  - Archivos: `app/src/main/kotlin/com/makisimi/app/ui/MainTestTags.kt` (nuevo: `DOCK`, `dockItem(id)` y las existentes), `app/src/main/kotlin/com/makisimi/app/ui/PlaceholderScreen.kt`
  - Hecho cuando: `./gradlew :app:compileMockDevDebugKotlin :app:compileMockDevDebugAndroidTestKotlin` termina sin errores y `MainActivityMockTest` sigue pasando

- [x] **T27** Conectar la píldora del menú, medida antes que el contenido, y pasar las pruebas que eligen sección a su etiqueta
  - Requisitos: RF-004, D-09, D-12, D-13
  - Archivos: `app/src/main/kotlin/com/makisimi/app/ui/MainScaffold.kt` (sin `bottomBar`; `MakiDock` en el `Box` acolchado; `SubcomposeLayout` que mide la píldora antes que el contenido y provee `LocalDockInset` con su alto), `app/src/main/kotlin/com/makisimi/app/navigation/Routes.kt` (iconos de `MakiIcons.Ui`), `…/designsystem/components/MakiNavigationBar.kt` (se borra), `app/src/androidTest/kotlin/com/makisimi/app/MainActivityMockTest.kt`, `app/src/androidTest/kotlin/com/makisimi/app/CatalogTestSupport.kt` (`openCatalog` sobre `ComposeTestRule`), `…/CatalogEngineStatesTest.kt`, `…/TranslatorRestoreTest.kt`, `…/FontScaleTest.kt` (primera aserción: `DOCK` visible, «Traductor» como texto del ítem activo, Catálogo y Ajustes por su descripción), `…/AvatarHeaderTest.kt` (si elige sección por texto)
  - Hecho cuando: `MainActivityMockTest`, con sus dos casos nuevos escritos antes que el código, pasa en el moto g84 y en `maki_x86_64_api36` con «la píldora está y la sección cambia al pulsarla» y «el rectángulo publicado del traductor no cambia tras el primer fotograma»; `TranslatorRestoreTest`, `TranslatorAppendTest`, `CatalogFlowTest`, `CatalogEngineStatesTest`, `AvatarHeaderTest` y `FontScaleTest` pasan en el moto g84; `git grep --untracked -nE "onNodeWithText\(.(Catálogo|Traductor|Ajustes).\)|NAVIGATION_BAR" -- app/src/androidTest` no devuelve nada

- [x] **T28** Ocultar la píldora con el teclado conservando su margen, y probarla sobre el hueco y los avisos
  - Requisitos: RF-004, RF-012, RNF-001, D-09, D-12
  - Archivos: `app/src/main/kotlin/com/makisimi/app/ui/MainScaffold.kt` (se oculta si el teclado se abre con la Activity enfocada y vuelve al cerrarse; `LocalDockInset` conserva el último alto medido mientras está oculta), `app/src/androidTest/kotlin/com/makisimi/app/DockKeyboardTest.kt` (nueva), `app/src/androidTest/kotlin/com/makisimi/app/MainActivityMockTest.kt`, `app/src/androidTest/kotlin/com/makisimi/app/CatalogEngineStatesTest.kt`, `feature/catalog/presentation/src/main/kotlin/com/makisimi/feature/catalog/presentation/CatalogTestTags.kt` (`NOTICE`) y `…/SignCatalogRoute.kt` (la etiqueta del anfitrión de avisos)
  - Hecho cuando: `DockKeyboardTest`, escrita antes que el código, pasa en el moto g84 y en `maki_x86_64_api36` (este con `show_ime_with_hard_keyboard 1`) con «el teclado de la búsqueda oculta la píldora y cerrarlo la devuelve» y «al llegar desde la búsqueda con Traducir “…”, el rectángulo del traductor no se corrige»; `MainActivityMockTest` pasa en los dos con «en el traductor, el hueco del avatar y el lápiz quedan enteros encima de la píldora»; `CatalogEngineStatesTest` pasa en el moto g84 con «el aviso del catálogo queda entero encima de la píldora»

## Fase 6: Traductor

- [x] **T29** [P] Guardar en el estado del traductor el tramo alcanzado
  - Requisitos: RF-009, D-11, A-08
  - Archivos: `feature/translate/domain/src/main/kotlin/com/makisimi/feature/translate/domain/TranslationState.kt` (`reached`), `…/domain/TranslationReducer.kt`, `feature/translate/presentation/src/main/kotlin/com/makisimi/feature/translate/presentation/TranslateContract.kt` (`PhraseUi.reachedSpan`), `…/presentation/TranslateUiMapping.kt`, `feature/translate/domain/src/test/kotlin/com/makisimi/feature/translate/domain/TranslationReducerTest.kt`, `…/ObserveTranslationUseCaseTest.kt`, `feature/translate/presentation/src/test/kotlin/com/makisimi/feature/translate/presentation/TranslateViewModelTest.kt`
  - Hecho cuando: `./gradlew :feature:translate:domain:test :feature:translate:presentation:test` pasa con «cada tramo actualiza el alcanzado», «sync sin tramo conserva el alcanzado», «repetir la misma frase vacía el alcanzado», «detener vacía el tramo alcanzado» y, en `TranslateViewModelTest`, «el motor sin tramo deja en la frase el tramo alcanzado», además de las existentes, cuyas comparaciones de la fase no cambian; «un tramo nuevo cambia solo el tramo en curso del estado» pasa sin cambios, porque con tramo en curso `reachedSpan` es nulo

- [x] **T30** [P] Añadir el texto deletreado compartido
  - Requisitos: RF-009, D-11
  - Archivos: `feature/translate/presentation/src/main/kotlin/com/makisimi/feature/translate/presentation/components/PhraseSegments.kt` (`SpelledText`), `feature/translate/presentation/src/test/kotlin/com/makisimi/feature/translate/presentation/PhraseSegmentsTest.kt`
  - Hecho cuando: `./gradlew :feature:translate:presentation:testDebugUnitTest --tests "*PhraseSegmentsTest*"` pasa con «David se muestra como D·A·V·I·D», «la tercera letra de David resalta la posición 4 del texto con puntos» y «una palabra de 41 letras se muestra con 81 caracteres y su última letra en la posición 80», además de las existentes

- [x] **T31** Calcular el papel de cada pieza por clase y avance
  - Requisitos: RF-009, D-11, A-08
  - Archivos: `feature/translate/presentation/src/main/kotlin/com/makisimi/feature/translate/presentation/components/PhraseSegments.kt` (`of(text, words, playback, reachedSpan)`, `StyleRole.Pending`, `displayText`, `displayLetterRange`), `…/components/HighlightedPhrase.kt` (nueva firma y rama `Pending`, con los colores de `Plain` hasta la T32), `…/components/PhraseStrip.kt` (pasa la reproducción y el tramo alcanzado), `feature/translate/presentation/src/test/kotlin/com/makisimi/feature/translate/presentation/PhraseSegmentsTest.kt`
  - Hecho cuando: `PhraseSegmentsTest` pasa con «mientras suena buenos, Hola está signada, buenos suena y días está pendiente», «antes del primer tramo todas las palabras con seña están pendientes», «en pausa antes del primer tramo siguen pendientes», «entre dos señas la última sigue en curso», «en reposo las palabras con seña son de clase» y «mientras se deletrea David su papel sigue siendo Spelled y solo la letra en curso se resalta»; se reescriben las existentes que A-08 invierte («la palabra en curso lleva el estilo de resaltado y ninguna otra», con «días» Pending; «una letra en curso resalta la letra y mantiene la palabra deletreada marcada», con David Spelled) y las que llaman a `of` con la firma vieja; `./gradlew :feature:translate:presentation:test` y `TranslateScreenTest` pasan

- [x] **T32** Pintar la franja del traductor con chips
  - Requisitos: RF-009, RNF-001, D-11
  - Archivos: `feature/translate/presentation/src/main/kotlin/com/makisimi/feature/translate/presentation/components/PhraseStrip.kt`, `…/components/HighlightedPhrase.kt`, `app/src/androidTest/kotlin/com/makisimi/app/TranslateScreenTest.kt`
  - Hecho cuando: `TranslateScreenTest` pasa en el moto g84 con «la franja del escenario de RF-009 muestra Hola relleno, buenos naranja, días con borde y D·A·V·I·D discontinuo», «mientras se deletrea David, su chip sigue discontinuo y la letra en curso se resalta», «tocar un chip de palabra la repite», «un chip de palabra tiene zona táctil de 48 dp» y «la palabra de 41 letras se ve entera dentro del ancho»; `TranslatorFlowTest` sigue pasando

- [x] **T33** Pasar el análisis previo de la hoja a chips con su leyenda
  - Requisitos: RF-009, D-11, A-08
  - Archivos: `feature/translate/presentation/src/main/kotlin/com/makisimi/feature/translate/presentation/components/PreviewPanel.kt`, `app/src/androidTest/kotlin/com/makisimi/app/TranslatorPreviewTest.kt`
  - Hecho cuando: `TranslatorPreviewTest` pasa con «el análisis previo muestra Hola en un chip relleno y D·A·V·I·D discontinuo» (antes buscaba «David»), «la leyenda muestra Con seña, Deletreada e Ignorada» y su prueba de 41 letras (por la descripción, que sigue siendo la palabra original); `git grep --untracked -nE "MakiTag|androidx\.compose\.material\.icons" -- feature/translate/presentation/src/main/kotlin/com/makisimi/feature/translate/presentation/components/PreviewPanel.kt` no devuelve nada

- [x] **T34** Restilar los flotantes y la hoja del traductor
  - Requisitos: RF-001, RF-005, RF-006, RF-014, D-04, D-10
  - Archivos: `feature/translate/presentation/src/main/kotlin/com/makisimi/feature/translate/presentation/components/FloatingControls.kt`, `…/components/ComposerSheet.kt`, `…/components/TranslateInput.kt`, `feature/translate/presentation/src/main/res/drawable/ic_translate_*.xml` (se borran), `app/src/androidTest/kotlin/com/makisimi/app/TranslateScreenTest.kt`
  - Hecho cuando: `TranslateScreenTest` pasa con «el campo de la hoja tiene el borde turquesa al enfocar»; `TranslatorControlsTest`, `TranslatorKeyboardTest` y `PopupAccessibilityTest` siguen pasando (la velocidad se lee «1×»); `git grep --untracked -nE "ic_translate_|androidx\.compose\.material\.icons" -- feature/translate` no devuelve nada

- [x] **T35** [P] Publicar la escena del traductor
  - Requisitos: RF-010, D-07
  - Archivos: `app/src/main/kotlin/com/makisimi/app/navigation/MainNavHost.kt` (`scene = MakiScene(primaryContainer, neutral.scene, Blob)` en el `AvatarSlot` del traductor), `app/src/androidTest/kotlin/com/makisimi/app/MainActivityMockTest.kt`
  - Hecho cuando: `MainActivityMockTest` pasa con «el traductor publica la escena Blob turquesa clara» (por la propiedad semántica de la escena); `AvatarSceneTest` sigue pasando

## Fase 7: Catálogo

- [x] **T36** [P] Escribir la tabla de categorías
  - Requisitos: RF-007, RF-003, D-05
  - Archivos: `feature/catalog/presentation/src/main/kotlin/com/makisimi/feature/catalog/presentation/CategoryAppearance.kt`, `feature/catalog/presentation/src/test/kotlin/com/makisimi/feature/catalog/presentation/CategoryAppearanceTest.kt`
  - Hecho cuando: `./gradlew :feature:catalog:presentation:testDebugUnitTest --tests "*CategoryAppearanceTest*"` pasa con «las veinte categorías del catálogo tienen familia y marca», «una categoría desconocida recibe la neutra y la marca genérica» y «heroCornerFor alterna BottomStart, BottomEnd, TopEnd y TopStart»

- [x] **T37** Mostrar las categorías en una cuadrícula de tarjetas con «n señas»
  - Requisitos: RF-007, RF-011, D-05, D-13
  - Archivos: `feature/catalog/presentation/src/main/kotlin/com/makisimi/feature/catalog/presentation/components/CategoryList.kt`, `feature/catalog/presentation/src/main/res/values/strings.xml` (`<plurals name="catalog_sign_count">`), `app/src/androidTest/kotlin/com/makisimi/app/CatalogScreenTest.kt`, `app/src/androidTest/kotlin/com/makisimi/app/CatalogEngineStatesTest.kt`
  - Hecho cuando: `CatalogScreenTest` pasa con «Familia es coral con la marca de dos personas y 22 señas», «Alfabeto es lila con Aa y 29 señas», «las dos primeras tarjetas comparten fila y la tercera va debajo», «una categoría nueva se ve en turquesa claro con la marca genérica», «el recuento dice 0 señas, 1 seña y 22 señas» y, en la cuadrícula, «Vacía» con «0 señas»; `CatalogEngineStatesTest` pasa leyendo «Alfabeto» con «29 señas» y «Familia» con «22 señas», lo que demuestra el escenario de RF-001 y el caso límite de la categoría vacía de la 003 (A-18); `CatalogFlowTest` y `AvatarHeaderTest` siguen pasando (se conservan `CATEGORY_LIST`, `category(id)` y el desplazamiento anidado de la cabecera)

- [x] **T38** Restilar las filas y la cabecera de la lista
  - Requisitos: RF-008, RF-012, RF-014
  - Archivos: `feature/catalog/presentation/src/main/kotlin/com/makisimi/feature/catalog/presentation/components/SignRow.kt`, `…/components/SignList.kt` (nombre y recuento atenuado, anunciados con el plural), `feature/catalog/presentation/src/main/res/values/strings.xml` (se retira `catalog_category_count`), `app/src/androidTest/kotlin/com/makisimi/app/CatalogScreenTest.kt`
  - Hecho cuando: `CatalogScreenTest` pasa con «la fila en curso tiene fondo naranja claro, el punto Reproduciendo y el botón Accent, y las demás el botón Tonal», la cabecera de la lista con «Familia» y «3» (antes «Familia (3)») y la lista vacía sin «Reproducir todo», con «Vacía» y «0» y anunciada como «Vacía, 0 señas»; `AvatarHeaderTest` y `CatalogFlowTest` siguen pasando

- [x] **T39** Restilar la búsqueda y sus resultados
  - Requisitos: RF-006, RF-012, RF-014
  - Archivos: `feature/catalog/presentation/src/main/kotlin/com/makisimi/feature/catalog/presentation/components/SearchBar.kt`, `…/components/SearchResults.kt`, `app/src/androidTest/kotlin/com/makisimi/app/CatalogScreenTest.kt`, `app/src/androidTest/kotlin/com/makisimi/app/CatalogFlowTest.kt`
  - Hecho cuando: `CatalogScreenTest` pasa con «sin resultados muestra la lupa, el mensaje y el botón principal»; `CatalogFlowTest` pasa con «enfocar la búsqueda pone el borde en turquesa pleno y muestra la lupa» y sus casos existentes, incluida la medida de 200 ms

- [x] **T40** Restilar el detalle de una seña
  - Requisitos: RF-005, RF-009, RF-003
  - Archivos: `feature/catalog/presentation/src/main/kotlin/com/makisimi/feature/catalog/presentation/components/SignDetail.kt`, `feature/catalog/presentation/src/main/kotlin/com/makisimi/feature/catalog/presentation/CatalogTestTags.kt` (`DETAIL_TITLE`, `detailWord(index)`), `app/src/androidTest/kotlin/com/makisimi/app/CatalogScreenTest.kt`
  - Hecho cuando: `CatalogScreenTest` pasa con «el detalle muestra Reproducir como botón principal y Usar en el traductor como contorno» y «el detalle muestra la primera palabra rellena y las demás con borde» (título y chips por etiqueta de prueba, en lugar de las palabras unidas por comas)

- [x] **T41** [P] Calcular en `HeaderMetrics` la escena, la tarjeta de la franja y su alto
  - Requisitos: RF-010, RF-003, RNF-003, D-07
  - Archivos: `feature/catalog/presentation/src/main/kotlin/com/makisimi/feature/catalog/presentation/HeaderMetrics.kt` (`sceneCircle`, `stripCard`, `stripHeight`), `feature/catalog/presentation/src/test/kotlin/com/makisimi/feature/catalog/presentation/HeaderMetricsTest.kt`
  - Hecho cuando: `./gradlew :feature:catalog:presentation:testDebugUnitTest --tests "*HeaderMetricsTest*"` pasa con «sceneCircle va de 0 expandida a 1 compacta», «la tarjeta de la franja no se cruza con el rectángulo del avatar en ningún progreso» y «stripHeight es el mayor entre avatarStrip y el contenido», además de las existentes de la 003 (003 A-19)

- [x] **T42** [P] Publicar la escena junto con el rectángulo forzado
  - Requisitos: RF-010, D-07
  - Archivos: `core/ui/src/main/kotlin/com/makisimi/core/ui/avatar/AvatarFrame.kt` (`slotFrame` recibe `frameOverride`), `core/ui/src/test/kotlin/com/makisimi/core/ui/avatar/AvatarFrameStateTest.kt`
  - Hecho cuando: `./gradlew :core:ui:testDebugUnitTest --tests "*AvatarFrameStateTest*"` pasa con «con frameOverride, cambiar la escena no publica los límites del hueco» y «la escena y el rectángulo llegan en la misma publicación»; `AvatarHeaderTest` sigue pasando

- [x] **T43** Publicar la escena de la cabecera y restilar su franja
  - Requisitos: RF-010, RF-003, RNF-003, D-07
  - Archivos: `feature/catalog/presentation/src/main/kotlin/com/makisimi/feature/catalog/presentation/components/AvatarHeader.kt` (recibe la familia de la escena), `feature/catalog/presentation/src/main/kotlin/com/makisimi/feature/catalog/presentation/CatalogScreen.kt` (le pasa la familia resuelta con `categoryAppearance`: la de la categoría abierta, la de `detail.categoryId` en el detalle, venga de una categoría o de la búsqueda, y Neutral en la cuadrícula, en la búsqueda y mientras `detail` es nulo), `app/src/androidTest/kotlin/com/makisimi/app/AvatarHeaderTest.kt`
  - Hecho cuando: `./gradlew :app:connectedMockDevDebugAndroidTest -Pandroid.testInstrumentationRunnerArguments.class=com.makisimi.app.AvatarHeaderTest` pasa en el moto g84 y en `maki_x86_64_api36` con «expandida, la escena publicada es una tarjeta con la esquina inferior izquierda pequeña y el botón de plegar es tonal», «abrir Familia publica la escena coral clara y volver la devuelve a turquesa clara», «compacta, la escena publicada es el círculo turquesa claro» y «la búsqueda publica la escena turquesa clara y el detalle abierto desde ella, la de la familia de su seña» (por la propiedad semántica), además de las de la 003; el botón de plegar usa `MakiIcons.Ui.chevronUp` y `chevronDown` y «Detener», `Ui.stop`; si queda `ic_catalog_stop`, se borra

## Fase 8: Arranque, Ajustes y retirada de los iconos de Material

- [x] **T44** [P] Mostrar el logo en la pantalla de actualización obligatoria
  - Requisitos: RF-013, RF-005, D-14
  - Archivos: `feature/launch/presentation/src/main/kotlin/com/makisimi/feature/launch/presentation/UpdateRequiredScreen.kt`, `app/src/androidTest/kotlin/com/makisimi/app/UpdateRequiredScreenTest.kt`
  - Hecho cuando: `./gradlew :app:connectedMockDevDebugAndroidTest -Pandroid.testInstrumentationRunnerArguments.class=com.makisimi.app.UpdateRequiredScreenTest` pasa con «muestra el logo y Actualizar es el botón principal», además de las existentes

- [x] **T45** [P] Restilar la tarjeta de error del escenario y el fondo de la ventana
  - Requisitos: RF-013, RF-012, RF-011
  - Archivos: `feature/stage/presentation/src/main/kotlin/com/makisimi/feature/stage/presentation/StageScreen.kt` (tarjeta de error con `MakiCard` e icono `MakiIcons.Ui.warning`), `app/src/main/res/values/colors.xml`, `app/src/main/res/values-night/colors.xml` (`window_background` con el `background` de §5)
  - Hecho cuando: `StageErrorPopupTest` y `StageScreenTest` pasan en el moto g84; los valores de `window_background` son los de `background` de la tabla de §5

- [x] **T46** [P] Construir el marcador de Ajustes con la tarjeta «Acerca de»
  - Requisitos: RF-013, RF-004, D-14
  - Archivos: `app/src/main/kotlin/com/makisimi/app/ui/PlaceholderScreen.kt` → `SettingsPlaceholderScreen.kt`, `app/src/main/kotlin/com/makisimi/app/navigation/MainNavHost.kt`, `app/src/main/kotlin/com/makisimi/app/ui/MainScaffold.kt` (pasa `AppInfo`), `app/src/main/res/values/strings.xml`, `app/src/androidTest/kotlin/com/makisimi/app/MainActivityMockTest.kt`
  - Hecho cuando: `MainActivityMockTest` pasa con «Ajustes muestra el título Ajustes y la tarjeta Acerca de con logo, nombre, versión y aviso de validación»; la pantalla es desplazable con `sectionBottomPadding()`; `git grep --untracked -n "androidx.compose.material.icons" -- app/src/main` no devuelve nada

- [x] **T47** Retirar los iconos de Material y su dependencia, y cerrar el bloque 3 en verde
  - Requisitos: RF-014, D-10, P7
  - Archivos: `tools/check_forbidden_imports.py` (la regla y su mención en el docstring), `tools/tests/test_checks.py` (el recuento de la muestra mala pasa a «3 import(s) fuera de su adaptador.»), `tools/tests/fixtures/imports/bad/feature/catalog/presentation/src/main/kotlin/CatalogIcons.kt` (nueva, con `import androidx.compose.material.icons.Icons`), `core/designsystem/build.gradle.kts`, `gradle/libs.versions.toml`
  - Hecho cuando: `python -m unittest discover -s tools/tests` pasa con «check_forbidden_imports rechaza los iconos de Material»; `python tools/check_forbidden_imports.py`, `python tools/check_versions.py` y `python .claude/skills/android-architecture/scripts/audit_modules.py .` terminan sin hallazgos; `./gradlew test lint detekt` y `./gradlew :app:connectedMockDevDebugAndroidTest` en el moto g84 y en `maki_x86_64_api36` terminan en verde

## Fase 9: Verificación y documentación

- [x] **T48** [P] Probar la píldora con el teclado, la hoja y las listas
  - Requisitos: RF-004, RNF-001
  - Archivos: `app/src/androidTest/kotlin/com/makisimi/app/DockKeyboardTest.kt`
  - Hecho cuando: `./gradlew :app:connectedMockDevDebugAndroidTest -Pandroid.testInstrumentationRunnerArguments.class=com.makisimi.app.DockKeyboardTest` pasa en el moto g84 (tres botones), en `maki_x86_64_api36` (gestos) y en `Pixel_4_-_API_29_-_10`, estos dos con `show_ime_with_hard_keyboard 1`, con «la última categoría, la última seña de Verbos y el último resultado de búsqueda se pulsan con un toque real por encima de la píldora», «con la hoja abierta, la hoja es una raíz distinta por encima de la píldora», «con la hoja y su teclado abiertos, la píldora sigue y el hueco del traductor no cambia de tamaño» y «al traducir desde la hoja con el teclado abierto, la píldora no se oculta y el rectángulo publicado del traductor no cambia», además de los dos casos de la T28; si el teclado no aparece, la prueba falla en lugar de omitirse

- [x] **T49** [P] Ampliar la prueba de tamaño de letra al 130 % y al 200 %
  - Requisitos: RF-002, RNF-003
  - Archivos: `app/src/androidTest/kotlin/com/makisimi/app/FontScaleTest.kt`
  - Nota de la revisión de la fase 9: desde Android 14 la escala de la letra no es lineal, así que «1,3 veces» es la escala que se pide y cada texto crece lo que el sistema da a su tamaño con ella (14 sp, 1,34 veces; 16 sp, 1,26), que es con lo que la prueba compara el tamaño de la letra maquetada; el alto de la línea no crece menos. Los `Popup` toman la escala real al crearse: la prueba del `font_scale` real recrea la Activity tras cambiarlo y comprueba que «1.25×» se maquetó al 200 %
  - Hecho cuando: `FontScaleTest` pasa en el moto g84 y en `maki_x86_64_55in` con, por `LocalDensity`, «al 130 % la glosa, las palabras y Reproducir todo de Familia miden 1,3 veces lo que al 100 % y no desbordan», «al 130 % Preguntas y pronombres y Deportes y juegos caben en dos líneas sin desbordar», «al 130 % la píldora ocupa menos del 90 % del ancho», «al 130 % la franja compacta muestra la seña en curso sin desbordar», «al 130 % el rectángulo publicado del traductor no cambia tras el primer fotograma», «al 200 % la franja del traductor, la píldora (menos del 90 % del ancho) y la franja de la cabecera expandida y compacta no desbordan ni se superponen» y «al 200 % la última categoría y el lápiz quedan por encima de la píldora», y, con el `font_scale` real a 2,0 restaurado en `@After`, «al 200 % la velocidad 1.25× y los flotantes no desbordan ni se superponen», además de las existentes

- [x] **T50** [P] Comprobar la identidad en claro y en oscuro
  - Requisitos: RF-001, RF-010, RF-011
  - Archivos: `app/src/androidTest/kotlin/com/makisimi/app/ThemeIdentityTest.kt` (nueva)
  - Hecho cuando: `ThemeIdentityTest` pasa en el moto g84 (API 35) con «el traductor en reposo tiene fondo menta, lápiz naranja con icono en tinta, pausa turquesa pleno atenuada con icono blanco y los demás flotantes blancos con icono en tinta» (tema claro por `UserPreferencesRepository.setTheme`, restaurado en `@After`; la pausa, detener y, sin frase, repetir se comparan con su color mezclado con `alpha.disabled`; la velocidad y el encuadre, con blanco), «en oscuro el fondo es verde azulado, las tarjetas conservan su color atenuado con el icono en su tono claro y los textos son menta pálida» y «en oscuro el traductor publica la escena con el tinte oscuro» (preferencia «Sistema» y `setApplicationNightMode`, con `assumeTrue` de API 31)

- [x] **T51** Comprobar la fuente y la letra grande en los dispositivos de prueba
  - Requisitos: RF-015, RF-002, RNF-003, D-02
  - Archivos: `specs/012-identidad-visual/evidencia.md`, `specs/012-identidad-visual/evidencia/`
  - Hecho cuando: el AVD `maki_x86_64_api26` existe (`sdkmanager "system-images;android-26;google_apis;x86_64"` y `avdmanager create avd -n maki_x86_64_api26 …`); `evidencia.md` recoge capturas de los pesos 600 y 900 en API 26, en `Pixel_4_-_API_29_-_10` y en el moto g84; la compilación de prueba con `nunito_wght.ttf` vacío arranca sin fallar en API 26 y en el moto g84, con el 900 en `sans-serif-black` más grueso que el 600 (el archivo de verdad se restaura después); y capturas con `font_scale` 1,3 en `maki_x86_64_55in` y en el moto g84 sin recortes

- [x] **T52** Comprobar la identidad con el motor real frente a los bocetos
  - Requisitos: RF-001, RF-004, RF-010, RF-011, RF-013, RF-014
  - Archivos: `specs/012-identidad-visual/evidencia.md`, `specs/012-identidad-visual/evidencia/`
  - Nota de la revisión de la fase 6: comparar con el boceto el tamaño del lápiz, el de los chips de la franja y su separación, y el espaciado de «D·A·V·I·D»
  - Nota de la revisión de la fase 7: comparar también la escena y la tarjeta de la franja, que van de borde a borde y pegadas (el boceto, a 16 dp con 8 entre ellas), la disposición del detalle (título y chip apilados; botones de ancho natural) y la franja sin «Avatar listo» con el motor listo (plan, D-07); y, de A-10, las sombras y las esquinas de los flotantes, el lápiz, la píldora, el buscador y las tarjetas
  - Hecho cuando: `evidencia.md` recoge, con `unityDevDebug` en el moto g84, en claro y en oscuro: el traductor en reposo y signando con los tres encuadres, con el lápiz y la píldora enteros y la escena tras Lucía; la cuadrícula, Familia expandida y compacta, el detalle, Ajustes, la actualización obligatoria y la tarjeta de error del motor, cada una junto a su boceto

- [x] **T53** Medir el tamaño, el arranque y las transiciones
  - Requisitos: RNF-002, RNF-004, D-02
  - Nota del cierre (2026-10-22, decidido por delegación de David, con su aprobación del 2026-10-24): el resalte se desliza en los 250 ms de `MakiMotion.medium` (`MakiDockTest`) y, desde `2e6aef7`, arranca antes del primer fotograma de la sección nueva; con el motor simulado en la versión de tienda llega a su sitio en 250 ms o menos desde el toque en las seis transiciones. Con Lucía llega en 250 a 333 ms en `unityDevRelease` y en unos 420 en `unityDevDebug`, porque el primer fotograma del traductor (las ventanas de sus tres `Popup`) y el cambio de tamaño de la superficie de Unity tapan el deslizamiento. La tarea se cierra con el deslizamiento de 250 ms; queda propuesto a David conservar las ventanas de los `Popup` del traductor entre secciones (003 D-02). Medidas en `evidencia.md`
  - Archivos: `specs/012-identidad-visual/evidencia.md`, `specs/012-identidad-visual/evidencia/`
  - Hecho cuando: `evidencia.md` recoge `apkanalyzer apk file-size` del APK `mockDevRelease` antes y después, con menos de 400 KB de diferencia (si no, el subconjunto latino con `pyftsubset` y una medida nueva); el tiempo hasta la pantalla principal (por debajo de 2 s) y hasta el primer fotograma (no más de 100 ms peor) antes y después en el moto g84; y la grabación a 15 fotogramas por segundo de traductor ↔ catálogo con `unityDevDebug`, sin fotogramas negros y con el resalte en 250 ms o menos

- [x] **T54** Documentar la identidad y ejecutar la suite completa
  - Requisitos: RF-001, RF-014, P5, P10
  - Archivos: `docs/diseno.md` (nuevo), `docs/arquitectura.md`, `docs/unity.md`, `AGENTS.md` (enlace a `docs/diseno.md` en «Convenciones»)
  - Hecho cuando: `docs/diseno.md` describe tokens, componentes, reglas de contraste (cada `onXFixedVariant` solo sobre su `XFixed`), de esquina protagonista y del hueco, y cómo añadir una categoría o un icono; `./gradlew test lint detekt`, `./gradlew -p build-logic test`, `./gradlew :core:database:connectedDebugAndroidTest`, `./gradlew :app:connectedMockDevDebugAndroidTest` (moto g84 y `maki_x86_64_api36`), `python -m unittest discover -s tools/tests`, las cuatro comprobaciones de `tools/` y las dos auditorías terminan con 0; `python .claude/skills/sdd-workflow/scripts/validate.py` termina sin errores

## Fase 10: Arreglos de la certificación (2026-10-22)

La certificación independiente del 2026-10-22 encontró los defectos que corrigen estas tareas (commits `b78048c` a `d9ba103`), con prueba primero donde hay comportamiento; A-11 y la enmienda 1.1.1 de la constitución se decidieron por delegación de David y cuentan con su aprobación del 2026-10-24. Las pruebas JVM ya pasan; cada tarea se marca hecha cuando sus pruebas instrumentadas pasan en los dispositivos que indica.

- [x] **T55** Dejar que las palabras de una fila de señas sigan en otra línea
  - Requisitos: RNF-003, RF-002, RF-008
  - Archivos: `feature/catalog/presentation/src/main/kotlin/com/makisimi/feature/catalog/presentation/components/SignRow.kt`, `app/src/androidTest/kotlin/com/makisimi/app/FontScaleTest.kt`, `docs/diseno.md`, `specs/012-identidad-visual/plan.md`
  - Hecho cuando: `FontScaleTest` pasa en el moto g84 y en `maki_x86_64_55in` con «al 130 % las palabras de cada fila de Familia y la de computadora en Colegio se leen enteras»; la fila conserva su alto mínimo de 48 dp; `./gradlew :feature:catalog:presentation:testDebugUnitTest detekt` sin errores

- [x] **T56** Pasar la cuadrícula de categorías a una columna cuando los nombres no caben
  - Requisitos: RF-007, RNF-003, A-11, caso límite de 200 %
  - Archivos: `core/designsystem/src/main/kotlin/com/makisimi/core/designsystem/components/MakiCategoryTile.kt`, `feature/catalog/presentation/src/main/kotlin/com/makisimi/feature/catalog/presentation/components/CategoryList.kt`, `feature/catalog/presentation/src/test/kotlin/com/makisimi/feature/catalog/presentation/components/CategoryGridTest.kt` (nueva), `app/src/androidTest/kotlin/com/makisimi/app/FontScaleTest.kt`, `specs/012-identidad-visual/spec.md` (A-11, RF-007 y el caso límite de 200 %), `specs/012-identidad-visual/plan.md`, `docs/diseno.md`
  - Hecho cuando: `./gradlew :feature:catalog:presentation:testDebugUnitTest --tests "*CategoryGridTest*"` pasa con sus tres casos («con los nombres en media cuadrícula van dos columnas», «si algún nombre no cabe en media cuadrícula va una columna» y «las celdas reparten el ancho sin el hueco y todas miden lo mismo salvo el redondeo»); `FontScaleTest` pasa en el moto g84 y en `maki_x86_64_55in` con «al 130 % la cuadrícula de categorías sigue en dos columnas», «al 200 % los nombres largos caben en dos líneas sin partir palabras con la cuadrícula en una columna» y la existente «al 130 % Preguntas y pronombres y Deportes y juegos caben en dos líneas sin desbordar»; `CatalogScreenTest` y `MakiCategoryTileTest` siguen en verde; RF-007 y el caso límite de 200 % de spec.md citan A-11; David revisa A-11

- [x] **T57** Dejar sin contenido los `Popup` del traductor mientras cambia la sección
  - Requisitos: RF-004, RNF-001, RNF-004, D-09
  - Archivos: `feature/translate/presentation/src/main/kotlin/com/makisimi/feature/translate/presentation/TranslateScreen.kt`, `feature/translate/presentation/src/main/kotlin/com/makisimi/feature/translate/presentation/TranslateRoute.kt`, `app/src/main/kotlin/com/makisimi/app/navigation/MainNavHost.kt`, `app/src/androidTest/kotlin/com/makisimi/app/MainActivityMockTest.kt`, `docs/diseno.md`, `specs/012-identidad-visual/plan.md`
  - Hecho cuando: `MainActivityMockTest` pasa en el moto g84 con «los flotantes del traductor se ocultan mientras cambia la sección al salir y al volver» (el lápiz no está en el árbol de semántica a mitad del fundido en los dos sentidos y sí al final) y «al tocar otra sección, el resalte de la píldora arranca antes de que se componga la sección nueva» (la medida de la T53); `PopupAccessibilityTest`, `IdentityShadowsTest`, `TranslateScreenTest`, `DockKeyboardTest` y `ThemeIdentityTest` siguen en verde

- [x] **T58** Ajustar tres pruebas instrumentadas: los nombres de la píldora, el oscuro del sistema y la letra restaurada
  - Requisitos: RF-004, RF-011, RNF-003
  - Archivos: `app/src/androidTest/kotlin/com/makisimi/app/MainActivityMockTest.kt`, `app/src/androidTest/kotlin/com/makisimi/app/ThemeIdentityTest.kt`, `app/src/androidTest/kotlin/com/makisimi/app/StageErrorPopupTest.kt`, `specs/012-identidad-visual/plan.md` (fila de RF-004)
  - Hecho cuando: «la píldora está y la sección cambia al pulsarla» comprueba que Catálogo muestra su nombre y que el traductor no tiene texto y sí la descripción «Traductor»; `ThemeIdentityTest` pasa en el moto g84 (API 35) con las dos pruebas en oscuro por la preferencia «Sistema» y `MODE_NIGHT_YES` (omitidas por debajo de API 31); `StageErrorPopupTest` pasa con el cierre del escenario en un `try` y la restauración del motor y del `font_scale` en un `finally`, y `adb shell settings get system font_scale` devuelve después el valor previo

- [x] **T59** Enmendar P8 para la regla de los recursos de Unity
  - Requisitos: P8, P10
  - Archivos: `docs/constitution.md`, `core/signavatar/src/main/res/raw/signavatar_keep.xml`
  - Hecho cuando: la constitución está en 1.1.1 con su fila en el registro de enmiendas y P8 admite la regla `tools:keep` de los recursos que el reproductor de Unity busca por su nombre; el comentario de `signavatar_keep.xml` cita la 1.1.1; `python .claude/skills/android-security/scripts/audit_security.py .` termina con 0 errores; David aprueba la enmienda o la revierte

## Fase 11: Arreglos de la segunda ronda de la certificación (2026-10-22)

La segunda ronda de la certificación del 2026-10-22 encontró los defectos que corrigen estas tareas, con prueba primero donde hay comportamiento; cada arreglo viaja en el mismo commit que los cambios de la especificación y del plan que lo describen. Las aclaraciones nuevas se decidieron por delegación de David y cuentan con su aprobación del 2026-10-24. Las pruebas JVM ya pasan; cada tarea se marca hecha cuando sus pruebas instrumentadas pasan en los dispositivos que indica.

- [x] **T60** Mostrar siempre entero el recuento de la cabecera de la lista
  - Requisitos: RNF-003, A-12, caso límite de 200 %; hallazgo H-15 de la certificación
  - Archivos: `feature/catalog/presentation/src/main/kotlin/com/makisimi/feature/catalog/presentation/components/SignList.kt`, `feature/catalog/presentation/src/main/kotlin/com/makisimi/feature/catalog/presentation/CatalogTestTags.kt`, `feature/catalog/presentation/src/test/kotlin/com/makisimi/feature/catalog/presentation/components/ListHeaderTest.kt` (nueva), `app/src/androidTest/kotlin/com/makisimi/app/FontScaleTest.kt`, `app/src/androidTest/kotlin/com/makisimi/app/CatalogScreenTest.kt`, `docs/diseno.md`, `specs/012-identidad-visual/spec.md` (A-12 y el caso límite de 200 %), `specs/012-identidad-visual/plan.md`
  - Hecho cuando: `./gradlew :feature:catalog:presentation:testDebugUnitTest --tests "*ListHeaderTest*"` pasa con sus cinco casos (contra el reparto de la `Row` anterior fallaban cuatro); `FontScaleTest` pasa en el moto g84, en `maki_x86_64_api36` y en `maki_x86_64_55in` con «al 100 % la cabecera de Preguntas y pronombres muestra el recuento entero con Reproducir todo al lado», «al 130 % la cabecera de Preguntas y pronombres muestra el recuento entero sin partir el nombre» y «al 200 % la cabecera de Preguntas y pronombres muestra el recuento entero sin partir el nombre»; `CatalogScreenTest` pasa en los mismos tres con «con un nombre largo el recuento se ve entero al 100 % con Reproducir todo al lado y al 200 % con él debajo» y las adaptadas «una categoría muestra glosa, palabras y reproducir» y «una categoría vacía no ofrece Reproducir todo»; David revisa A-12

- [x] **T61** Hacer que puedan fallar tres pruebas: la de una columna al 200 %, la del texto en tinta de «Reproducir» y la de los textos de la pantalla principal al 200 %
  - Requisitos: RF-005, RF-007, RNF-003, A-07, A-11, caso límite de 200 %; hallazgos H-10, H-11 y H-19 de la certificación
  - Archivos: `app/src/androidTest/kotlin/com/makisimi/app/FontScaleTest.kt`, `app/src/androidTest/kotlin/com/makisimi/app/CatalogScreenTest.kt`, `specs/012-identidad-visual/plan.md`
  - Hecho cuando: «al 200 % los nombres largos caben en dos líneas sin partir palabras con la cuadrícula en una columna» compara los bordes izquierdos con Alfabeto (índice 0, que con dos columnas iría en la izquierda) y exige que cada tarjeta mida más de media cuadrícula (H-10); «el detalle muestra Reproducir como botón principal y Usar en el traductor como contorno» captura solo el nodo del texto de «Reproducir» y encuentra en él píxeles de `onAccent` (H-11); «con font scale 2 ningún texto de la pantalla principal queda recortado» comprueba que «Traductor» se maqueta al 200 % y que cada texto de la ventana principal y de los flotantes cabe en su nodo, sin puntos suspensivos ni más líneas de las que admite (H-19); `FontScaleTest` pasa en el moto g84, en `maki_x86_64_api36` y en `maki_x86_64_55in`, y `CatalogScreenTest` en el moto g84 y en `maki_x86_64_api36`

- [x] **T62** Tomar de `MakiTheme` la forma del botón de la cara y vigilar las formas escritas a mano
  - Requisitos: RF-003, P5, D-03; hallazgo H-18 de la certificación
  - Archivos: `feature/catalog/presentation/src/main/kotlin/com/makisimi/feature/catalog/presentation/components/AvatarHeader.kt`, `tools/check_design_tokens.py`, `tools/tests/test_checks.py`, `tools/tests/fixtures/designtokens/bad/feature/stage/presentation/src/main/kotlin/StageShapes.kt` (nueva), `tools/tests/fixtures/designtokens/good/core/designsystem/src/main/kotlin/Tokens.kt`, `tools/tests/fixtures/designtokens/good/feature/stage/presentation/src/main/kotlin/StageScreen.kt`, `tools/tests/fixtures/designtokens/good/feature/stage/presentation/src/test/kotlin/StageShapesTest.kt` (nueva), `docs/diseno.md`, `docs/arquitectura.md`, `specs/012-identidad-visual/plan.md`
  - Hecho cuando: el botón de la cara de la franja compacta recorta su pulsación con `MakiTheme.extendedShapes.pill`; `python tools/check_design_tokens.py` informa de `CircleShape`, `RectangleShape`, `GenericShape`, `RoundedCornerShape(…)`, `CutCornerShape(…)`, sus variantes `Absolute…` y `CornerSize(…)` fuera de `core/designsystem/` (sin contar las líneas `import`, las vistas previas ni las pruebas) y termina con 0 en el repositorio (con el `CircleShape` de `AvatarHeader.kt` terminaba con 1 y lo nombraba); `python -m unittest discover -s tools/tests` pasa con «una forma escrita a mano en una pantalla termina con 1 y nombra el archivo», «los imports y las vistas previas con formas no cuentan» y «las formas del sistema de diseño, de las vistas previas y de las pruebas no cuentan»; `./gradlew :feature:catalog:presentation:testDebugUnitTest detekt lint` sin errores

- [x] **T63** Conservar el aspecto de la frase terminada mientras se repite una palabra tocada
  - Requisitos: RF-009, A-13; 002 RF-012, A-03 y A-21; hallazgo H-16 de la certificación
  - Archivos: `feature/translate/presentation/src/main/kotlin/com/makisimi/feature/translate/presentation/TranslateContract.kt`, `feature/translate/presentation/src/main/kotlin/com/makisimi/feature/translate/presentation/TranslateUiMapping.kt`, `feature/translate/presentation/src/main/kotlin/com/makisimi/feature/translate/presentation/TranslateViewModel.kt`, `feature/translate/presentation/src/main/kotlin/com/makisimi/feature/translate/presentation/components/PhraseSegments.kt`, `feature/translate/presentation/src/main/kotlin/com/makisimi/feature/translate/presentation/components/HighlightedPhrase.kt`, `feature/translate/presentation/src/main/kotlin/com/makisimi/feature/translate/presentation/components/PhraseStrip.kt`, `feature/translate/presentation/src/test/kotlin/com/makisimi/feature/translate/presentation/PhraseSegmentsTest.kt`, `feature/translate/presentation/src/test/kotlin/com/makisimi/feature/translate/presentation/TranslateViewModelTest.kt`, `app/src/androidTest/kotlin/com/makisimi/app/TranslateScreenTest.kt`, `app/src/androidTest/kotlin/com/makisimi/app/TranslatorFlowTest.kt`, `specs/012-identidad-visual/spec.md` (A-13, RF-009 y su escenario nuevo), `specs/012-identidad-visual/plan.md`, `specs/002-traductor/spec.md` (A-21), `specs/002-traductor/plan.md` (fila de RF-012)
  - Hecho cuando: `./gradlew :feature:translate:presentation:testDebugUnitTest --tests "*PhraseSegmentsTest*" --tests "*TranslateViewModelTest*"` pasa con las diez pruebas nuevas (seis fallaban antes del arreglo); `TranslateScreenTest` pasa con «mientras se repite buenos sola las demás conservan el aspecto de la frase terminada» y `TranslatorFlowTest` con «mientras se repite una palabra las de después no quedan pendientes» en el moto g84 y en `maki_x86_64_api36`, y siguen en verde las demás de `TranslateScreenTest`, `TranslatorFlowTest` y `TranslatorControlsTest`; David revisa A-13 y 002 A-21

- [x] **T64** Cerrar la segunda ronda: suites en el moto g84, `maki_x86_64_api36` y `maki_x86_64_55in`
  - Requisitos: RNF-003, caso límite de 200 %; hallazgos H-10, H-11, H-12, H-15, H-16, H-18 y H-19 de la certificación
  - Archivos: ninguno; la evidencia (los XML de cada ejecución) va a la certificación
  - Hecho cuando: `./gradlew :app:connectedMockDevDebugAndroidTest` pasa entera en el moto g84 (`ANDROID_SERIAL=ZT322JPN6C`); en `maki_x86_64_api36`, `./gradlew :app:connectedMockDevDebugAndroidTest` pasa clase a clase (`-Pandroid.testInstrumentationRunnerArguments.class=…`, una por invocación); en `maki_x86_64_55in`, `./gradlew :app:connectedMockDevDebugAndroidTest -Pandroid.testInstrumentationRunnerArguments.class=com.makisimi.app.FontScaleTest` y la misma con `com.makisimi.app.CatalogScreenTest` pasan, con lo que queda también la ejecución que pedía H-12; con esas ejecuciones se marcan la T55, la T56 (su «Hecho cuando» pedía `FontScaleTest` en `maki_x86_64_55in`, H-12), la T60, la T61, la T62 (que se desmarca mientras tanto, porque la fase 10 vuelve a estar pendiente) y la T63

## Fase 12: Arreglos de la tercera ronda de la certificación (2026-10-22)

La tercera ronda de la certificación del 2026-10-22 encontró los defectos que corrigen estas tareas, con prueba primero donde hay comportamiento; cada arreglo viaja en el mismo commit que los cambios de la especificación y del plan que lo describen. Las decisiones nuevas se tomaron por delegación de David y cuentan con su aprobación del 2026-10-24. Las pruebas JVM y las de `tools/` ya pasan; como las fases 10 y 11 siguen abiertas, cada tarea se marca hecha cuando se cierran aquellas y, si su «Hecho cuando» lo pide, cuando sus pruebas instrumentadas pasan en los dispositivos que indica.

- [x] **T65** Pintar en tinta la etiqueta del indicador de carga
  - Requisitos: RNF-001, RF-010, RF-012, D-01; hallazgo mayor de la lente 2 de la tercera ronda
  - Archivos: `core/designsystem/src/main/kotlin/com/makisimi/core/designsystem/components/MakiLoadingIndicator.kt`, `core/designsystem/src/test/kotlin/com/makisimi/core/designsystem/theme/MakiThemeContrastTest.kt`, `docs/diseno.md`, `specs/012-identidad-visual/plan.md` (§3, §4, la lista de pares de §5 y D-01), `specs/004-avatar-y-apariencia/plan.md` (una nota en la fila de `MakiLoadingIndicator`)
  - Hecho cuando: `./gradlew :core:designsystem:testDebugUnitTest --tests "*MakiThemeContrastTest*"` pasa con «la etiqueta del indicador de carga contrasta 4,5 a 1 sobre la escena de cada familia en claro y en oscuro», que con la etiqueta en `onSurfaceVariant` fallaba con Lilac (4,08), Coral (4,19), Rose (4,25) y Neutral (4,43) en claro; el anillo sigue en `primary`

- [x] **T66** Hacer que puedan fallar dos reglas de A-13: el rechazo de la palabra tocada y la referencia dentro de la repetida
  - Requisitos: RF-009, A-13; hallazgo menor de la lente 1 de la tercera ronda
  - Archivos: `feature/translate/presentation/src/test/kotlin/com/makisimi/feature/translate/presentation/TranslateViewModelTest.kt`, `feature/translate/presentation/src/test/kotlin/com/makisimi/feature/translate/presentation/PhraseSegmentsTest.kt`, `specs/012-identidad-visual/plan.md` (§3 y la fila RF-009 de §4)
  - Hecho cuando: `./gradlew :feature:translate:presentation:testDebugUnitTest` pasa con «si el motor rechaza la palabra tocada en pausa antes del primer tramo al reanudar no la marca» y «al repetir una deletreada una letra de otra deletreada que quedó de referencia no se resalta»; con la mutación de la verificación en `WordReplays.after` (`!failed` → `!failed.and(false)`) falla la primera («expected null, but was:<0>»), y con la del filtro de `PhraseSegments.of` (`replayed == null || span.start >= 0`), la segunda; con cada mutación, el resto de la suite del módulo sigue en verde

- [x] **T67** Dejar fuera los comentarios y vigilar los imports con alias en `check_design_tokens.py`
  - Requisitos: RF-003, P5, D-03; hallazgo menor de la lente 1 de la tercera ronda
  - Archivos: `tools/check_design_tokens.py`, `tools/tests/test_checks.py`, `tools/tests/fixtures/designtokens/bad/feature/stage/presentation/src/main/kotlin/StageAliases.kt` (nueva), `tools/tests/fixtures/designtokens/bad/feature/stage/presentation/src/main/kotlin/StageComments.kt` (nueva), `tools/tests/fixtures/designtokens/good/feature/stage/presentation/src/main/kotlin/StageNotes.kt` (nueva), `docs/diseno.md`, `specs/012-identidad-visual/plan.md` (§3 y §9)
  - Hecho cuando: `python -m unittest discover -s tools/tests` pasa con «los comentarios que nombran formas o literales no cuentan», «un comentario no oculta el código de su línea ni lo que sigue a una cadena» y «una forma importada con alias termina con 1 y nombra el import» (antes del cambio fallaban esas tres y las dos de la carpeta `good`, que contaban los comentarios de `StageNotes.kt`); `python tools/check_design_tokens.py` sigue terminando con 0 en el repositorio y con 1 sobre el `AvatarHeader.kt` de antes de `b629b80`

- [x] **T68** Probar deshabilitados el botón secundario, el de contorno y el de texto
  - Requisitos: RF-005; hallazgo menor de la lente 2 de la tercera ronda
  - Archivos: `app/src/androidTest/kotlin/com/makisimi/app/MakiComponentsTest.kt`, `specs/012-identidad-visual/plan.md` (fila RF-005 de §4)
  - Hecho cuando: `./gradlew :app:compileMockDevDebugAndroidTestKotlin` compila; `MakiComponentsTest` pasa en el moto g84 y en `maki_x86_64_api36` con «deshabilitados el secundario, el de contorno y el de texto conservan su tono y bajan la opacidad», que compara en cada uno el relleno con su color a `alpha.disabled` sobre el fondo (el de texto, sin relleno), busca el texto atenuado en el interior del botón (lejos del borde, que en el de contorno tiene su mismo color) y, en el de contorno, el borde turquesa pleno atenuado; las mutaciones de la verificación (el borde deshabilitado del de contorno en `outline`, o `disabledContentColor` de los estilos que no son Primary en `onSurfaceVariant`) harían fallar la prueba

- [x] **T69** Recoger en la especificación los dos botones principales que van sin halo
  - Requisitos: RF-005, A-10, A-14, P10; hallazgo menor de la lente 2 de la tercera ronda
  - Archivos: `specs/012-identidad-visual/spec.md` (A-14 y RF-005), `specs/012-identidad-visual/plan.md` (D-04 y la fila RF-005 de §4), `docs/diseno.md`
  - Hecho cuando: A-14 recoge que «Traducir» de la hoja de escritura y «Reintentar» de la tarjeta de error del escenario van sin el halo naranja y por qué (su contenedor lo recortaría); RF-005 cita A-14 entre lo que no lleva sombra, y D-04, la fila RF-005 del plan y `docs/diseno.md` también; el código no cambia; `python .claude/skills/sdd-workflow/scripts/validate.py --feature 012` termina sin errores; David revisa A-14

- [x] **T70** Hacer píldora con cualquier alto el campo de una línea
  - Requisitos: RF-003, RF-006, caso límite de 200 %, D-03; hallazgo menor de la lente 2 de la tercera ronda
  - Archivos: `core/designsystem/src/main/kotlin/com/makisimi/core/designsystem/theme/Tokens.kt`, `core/designsystem/src/main/kotlin/com/makisimi/core/designsystem/components/MakiTextField.kt`, `core/designsystem/src/test/kotlin/com/makisimi/core/designsystem/theme/MakiTokensTest.kt`, `app/src/androidTest/kotlin/com/makisimi/app/MakiComponentsTest.kt`, `docs/diseno.md`, `specs/012-identidad-visual/plan.md` (§3, §4, §5 y D-03)
  - Hecho cuando: `./gradlew :core:designsystem:testDebugUnitTest --tests "*MakiTokensTest*"` pasa con «un campo de una línea es píldora con cualquier alto y uno de varias conserva el radio grande», que con la forma `field` en todos los campos fallaba («una línea al 200 %: píldora», 28 en lugar de 40); `MakiTextField` toma su forma, también la de la sombra, de `extendedShapes.fieldFor(maxLines)`; `MakiComponentsTest` pasa en el moto g84 y en `maki_x86_64_api36` con «con la letra al 200 % el campo de una línea sigue siendo una píldora» y siguen en verde «con cuatro líneas el texto queda dentro del borde» y «con el foco el borde del campo pasa a turquesa pleno»; `CatalogScreenTest` («el buscador y Atrás proyectan su sombra como los bocetos») y `CatalogFlowTest` siguen en verde

- [x] **T71** Anotar en el plan la resolución de H-13, H-14 y H-17 y la de cada hallazgo de la tercera ronda
  - Requisitos: RNF-003, RF-006, P10; hallazgos H-13, H-14 y H-17 de la segunda ronda y los nueve de la 012 en la tercera
  - Archivos: `specs/012-identidad-visual/plan.md` (§11)
  - Hecho cuando: la tabla «Segunda ronda de la certificación» de §11 tiene filas para H-13 (las decisiones delegadas constan en los propios documentos), H-14 (a, corregido en la fila RF-007; b, aceptado como historia) y H-17 (aceptado por delegación de David, con su aprobación del 2026-10-24, con su motivo: la insignia solo existe en dev y qa, TalkBack de la 001 y la pulsación larga de la 011, RF-001 y A-01); la tabla «Tercera ronda de la certificación (2026-10-22)» recoge los nueve hallazgos de la 012, cada uno corregido (con su commit y su prueba), aceptado o refutado con su motivo, también la decisión sobre la forma del campo de una línea; el código no cambia; `python .claude/skills/sdd-workflow/scripts/validate.py --feature 012` termina sin errores; David revisa H-17 y la parte aceptada de L1-4

## Fase 13: Arreglos de la cuarta ronda de la certificación (2026-10-22)

La cuarta ronda de la certificación del 2026-10-22 dio la 012 por conforme con hallazgos menores, que corrigen estas tareas, una por arreglo, con prueba primero cuando cambia una prueba o el código; cada arreglo viaja en el mismo commit que los cambios de la especificación y del plan que lo describen. Los documentos no citan por su hash los commits de esta fase, porque el hash cambia al llevarlos a `develop` (es el hallazgo de la T72): se nombran por su asunto. Las tareas siguen sin marcar aunque sus comprobaciones ya pasan: `validate.py` no admite tareas hechas detrás de una fase incompleta, y las fases 10 a 12 siguen abiertas; se marcan al cerrarlas, y la que tiene prueba instrumentada, cuando esta pase en los dispositivos que indica.

- [x] **T72** Citar en la tabla de la tercera ronda los commits que están en `develop`
  - Requisitos: P10; primer hallazgo de la 012 en la cuarta ronda
  - Archivos: `specs/012-identidad-visual/plan.md` (§11, tabla «Tercera ronda de la certificación»)
  - Hecho cuando: las filas L2-1, L1-1, L1-4, L2-2, L2-3 y L2-5 citan `e5a0230`, `2b27be0`, `971f488`, `3634955`, `38a87cd` y `684d59c`, los commits de `develop` con el mismo asunto que los de los worktrees que citaban antes, que ninguna rama alcanza; `git merge-base --is-ancestor <hash> HEAD` termina con 0 para cada hash de commit que citan `spec.md`, `plan.md` y `tasks.md` de la 012 y de la 003, y el asunto que acompaña a cada hash entre «» es el de ese commit; el código no cambia; `python .claude/skills/sdd-workflow/scripts/validate.py --feature 012` termina sin errores

- [x] **T73** Corregir las cifras de contraste de A-07 y de la nota de D-01
  - Requisitos: RNF-001, A-07, D-01; cuarto hallazgo de la 012 en la cuarta ronda
  - Archivos: `specs/012-identidad-visual/spec.md` (A-07), `specs/012-identidad-visual/plan.md` (nota de D-01 de la tercera ronda)
  - Hecho cuando: con la fórmula de `MakiThemeContrastTest` (luminancia WCAG con el umbral 0,03928) y los valores de `MakiPalette.kt`, A-07 da 2,6 a 1 para el turquesa vivo #17B3A3 con blanco (2,62) y 6 a 1 para la tinta sobre el naranja #F2894A (6,04), con la nota de la corrección; la nota de D-01 da sus cotas inferiores redondeadas hacia abajo: la etiqueta en tinta, al menos 10,5 a 1 en claro (Lilac, 10,58) y 7,4 a 1 en oscuro (Neutral, 7,41), y el anillo en `primary`, al menos 3,8 a 1 en claro (Lilac, 3,87) y 5 a 1 en oscuro (Neutral, 5,05); ningún umbral ni el código cambian; `python .claude/skills/sdd-workflow/scripts/validate.py --feature 012` termina sin errores

- [x] **T74** Hacer que pueda fallar la comprobación del texto atenuado de los botones de texto deshabilitados
  - Requisitos: RF-005; segundo hallazgo de la 012 en la cuarta ronda
  - Archivos: `app/src/androidTest/kotlin/com/makisimi/app/MakiComponentsTest.kt`, `specs/012-identidad-visual/plan.md` (fila RF-005 de §4)
  - Hecho cuando: «deshabilitados el secundario, el de contorno y el de texto conservan su tono y bajan la opacidad» y, para Primary, «deshabilitado conserva el tono y baja la opacidad» exigen además que ningún píxel del interior del botón (`LABEL_AREA`) quede cerca del tono pleno del texto, y el KDoc de `fullToneLabelPixels` explica por qué la búsqueda del tono atenuado no podía fallar (el antialias de un texto sin atenuar recorre todos los colores entre el relleno y el tono pleno, también el atenuado) y la nueva sí (con el texto atenuado, el color más cercano al pleno queda a más de 130/255 en algún canal); `./gradlew :app:compileMockDevDebugAndroidTestKotlin detekt lint` sin errores; `MakiComponentsTest` pasa en el moto g84 y en `maki_x86_64_api36`, y con la mutación `disabledContentColor = content` en `MakiButton.colors()` fallan las dos pruebas (en la simulación de la cuarta ronda, con Nunito a 600 y densidades de 2 a 3, el texto sin atenuar deja de 388 a 1548 píxeles en el tono pleno y el atenuado, ninguno)

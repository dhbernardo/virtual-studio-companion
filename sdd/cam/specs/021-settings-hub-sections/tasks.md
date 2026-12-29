# Tareas 021: Centro de ajustes por secciones

> **Estado:** Aprobado
> **Plan:** [plan.md](plan.md) · **Especificación:** [spec.md](spec.md)
> **Pruebas al final (A-11):** por decisión del propietario, las pruebas unitarias se escriben en la última fase «Pruebas y cierre». Cada tarea de implementación termina cuando el módulo compila y `./gradlew ktlintCheck` pasa; si cambia la interfaz, se indica qué mirar en el dispositivo (comprobable desde que T17 cablea las pantallas). Requiere la especificación 019 implementada (componentes compartidos). Los identificadores no se renumeran: T25 a T28 se añadieron tras la revisión del 2026-10-26 y van en la fase que les corresponde.

## Fase 1: Base de presentación

- [x] **T01** Mover `PhotoFileNamer` al dominio compartido
  - Requisitos: RF-003, RF-010, RNF-004 (D-04, A-05)
  - Archivos: `core/model/src/main/kotlin/com/oqaris/geonotecam/core/model/naming/PhotoFileNamer.kt` (nuevo, movido), `core/model/src/test/kotlin/com/oqaris/geonotecam/core/model/naming/PhotoFileNamerTest.kt` (movido), `core/storage/src/main/kotlin/com/oqaris/geonotecam/core/storage/naming/PhotoFileNamer.kt` (eliminado), `core/storage/src/test/kotlin/com/oqaris/geonotecam/core/storage/PhotoFileNamerTest.kt` (eliminado), `core/storage/src/main/kotlin/com/oqaris/geonotecam/core/storage/repository/PhotoStorageRepositoryImpl.kt`
  - Hecho cuando: `./gradlew :core:model:test :core:storage:compileDebugKotlin ktlintCheck` terminan sin errores (la prueba movida pasa sin cambiar ningún caso)

- [x] **T27** [P] Añadir `WatermarkConfig.isFieldEnabled` y usarlo en el motor de texto de la marca
  - Requisitos: RF-003, RNF-002 (D-10)
  - Archivos: `core/model/src/main/kotlin/com/oqaris/geonotecam/core/model/WatermarkConfig.kt`, `core/model/src/main/kotlin/com/oqaris/geonotecam/core/model/watermark/WatermarkTextBuilder.kt`
  - Hecho cuando: `./gradlew :core:model:test ktlintCheck` terminan sin errores con `WatermarkTextBuilderTest` y `WatermarkContentTest` en verde sin cambiar ningún caso (cada rama de `buildContent` lee el interruptor con `config.isFieldEnabled(field)` y conserva sus condiciones de datos)

- [x] **T02** [P] Crear `SettingsSection` y los recursos por sección (títulos, iconos del lienzo, tintes)
  - Requisitos: RF-001, RF-005, RF-017, RNF-005
  - Archivos: `feature/settings/presentation/src/main/kotlin/com/oqaris/geonotecam/feature/settings/presentation/SettingsSection.kt`, `feature/settings/presentation/src/main/kotlin/com/oqaris/geonotecam/feature/settings/presentation/hub/SettingsSectionResources.kt`, `feature/settings/presentation/src/main/res/values/strings.xml`, `feature/settings/presentation/src/main/res/values-en/strings.xml`
  - Hecho cuando: `./gradlew :feature:settings:presentation:compileDebugKotlin ktlintCheck` terminan sin errores con las claves `settings_hub_group_*`, `settings_hub_row_*` (incluida `settings_hub_row_saving` = «Carpeta de guardado» / «Save folder») y `settings_section_back_navigation` en ES y EN, y `icon()` devolviendo `TextFields`, `Palette`, `Layers`, `Tag`, `Crop`, `PhotoCamera`, `Folder`, `LightMode`, `Language` e `Info` en el orden del enum

- [x] **T03** Escribir los resúmenes puros `SettingsSummaries` y su resolución en Compose
  - Requisitos: RF-003, RF-010, RF-011, RNF-002, RNF-005 (D-03, D-10, A-02, A-10)
  - Archivos: `feature/settings/presentation/src/main/kotlin/com/oqaris/geonotecam/feature/settings/presentation/hub/SettingsSummaries.kt`, `feature/settings/presentation/src/main/kotlin/com/oqaris/geonotecam/feature/settings/presentation/hub/SettingsSectionResources.kt`, `feature/settings/presentation/src/main/res/values/strings.xml`, `feature/settings/presentation/src/main/res/values-en/strings.xml`
  - Hecho cuando: `./gradlew :feature:settings:presentation:compileDebugKotlin ktlintCheck` terminan sin errores, `SettingsSummaries.kt` no importa ningún paquete `android.*` ni `androidx.*`, `fields` usa `config.isFieldEnabled`, `counter` y `saving` marcan `isData = true`, y existen en ES y EN todas las claves de resumen: `settings_hub_summary_separator`, `settings_hub_fields_none`, `settings_hub_size_small/_medium/_large/_xl`, `settings_hub_background_opacity`, `settings_hub_counter_off`, `settings_hub_counter_by_date`, `settings_hub_grid_none`, `settings_hub_level_on/_off`, `settings_hub_timer_3/_10/_off`, `settings_hub_level_timer_off`, `settings_hub_shutter_volume/_sound/_haptics/_mirror`, `settings_hub_shutter_none`, `settings_hub_theme_system/_light/_dark`, `settings_hub_dynamic_on/_off`, `settings_hub_share_without_location/_with_location`

- [x] **T04** Añadir `settings_section_opened` y `SettingsViewModel.onSectionOpened`
  - Requisitos: RF-015, RF-016 (D-09)
  - Archivos: `feature/settings/presentation/src/main/kotlin/com/oqaris/geonotecam/feature/settings/presentation/telemetry/SettingsAnalytics.kt`, `feature/settings/presentation/src/main/kotlin/com/oqaris/geonotecam/feature/settings/presentation/SettingsViewModel.kt`
  - Hecho cuando: `./gradlew :feature:settings:presentation:compileDebugKotlin ktlintCheck` terminan sin errores (`onTabSelected` y `trackSettingsTabSelected` siguen existiendo hasta T25)

## Fase 2: Secciones con el aspecto del sistema de diseño

- [x] **T05** Reescribir `VisibleFieldsSection` sobre filas, baldosas e interruptores de la 019, con la acción «Reordenar» en su etiqueta
  - Requisitos: RF-013, RNF-001, RNF-005 (D-07, A-15)
  - Archivos: `feature/settings/presentation/src/main/kotlin/com/oqaris/geonotecam/feature/settings/presentation/components/VisibleFieldsSection.kt`, `feature/settings/presentation/src/main/res/values/strings.xml`, `feature/settings/presentation/src/main/res/values-en/strings.xml`
  - Hecho cuando: `./gradlew :feature:settings:presentation:compileDebugKotlin ktlintCheck` terminan sin errores con cinco `GeoNoteCamListRow` con `ListRowTrailing.Switch` y sin `onClick`, el parámetro nuevo `onReorder: (() -> Unit)? = null`, la etiqueta `GeoNoteCamSectionLabel(action = SectionLabelAction(text = stringResource(settings_field_order_action), onClick = onReorder))` solo cuando `onReorder` no es nulo, y la clave `settings_field_order_action` («Reordenar» / «Reorder») en ES y EN; en el dispositivo (tras T17), en Ajustes › Campos las cinco filas miden 56 dp, muestran baldosa en acento al activar y apagada al desactivar, tocar el título conmuta el interruptor, TalkBack lee cada fila como un solo elemento con su estado y «Reordenar» aparece a la derecha de «CAMPOS VISIBLES» en naranja

- [x] **T28** [P] Reescribir `ExtraFieldsSection` sobre las mismas filas (rumbo, precisión, proyecto, autor, contador)
  - Requisitos: RF-013, RNF-001 (D-07, A-15, A-18)
  - Archivos: `feature/settings/presentation/src/main/kotlin/com/oqaris/geonotecam/feature/settings/presentation/components/ExtraFieldsSection.kt`
  - Hecho cuando: `./gradlew :feature:settings:presentation:compileDebugKotlin ktlintCheck` terminan sin errores con la misma firma de `ExtraFieldsSection`, cinco `GeoNoteCamListRow` (iconos `Explore`, `GpsFixed`, `Work`, `Person`, `Tag`; Rumbo con `enabled = isHeadingAvailable` y resumen `settings_field_heading_unavailable` sin brújula; Contador con resumen `settings_field_counter_subtitle`) y `LogoSection` intacta, y los `OutlinedTextField` de proyecto y autor con `shape = GeoNoteCamShapeTokens.button` y `OutlinedTextFieldDefaults.colors(focusedBorderColor = acento, unfocusedBorderColor = outline)` (A-18); en el dispositivo (tras T17), en Campos › Campos adicionales las filas se ven iguales a las de Campos visibles, activar Proyecto muestra su campo de texto bajo la fila con borde naranja al enfocar y, sin brújula, Rumbo aparece al 45 % con «No disponible en este dispositivo»

- [x] **T06** [P] Reescribir `CustomNoteSection` y `FormatAndPositionSection` sobre grupo y etiqueta de la 019
  - Requisitos: RF-013 (A-18)
  - Archivos: `feature/settings/presentation/src/main/kotlin/com/oqaris/geonotecam/feature/settings/presentation/components/CustomNoteSection.kt`, `feature/settings/presentation/src/main/kotlin/com/oqaris/geonotecam/feature/settings/presentation/components/FormatAndPositionSection.kt`
  - Hecho cuando: `./gradlew :feature:settings:presentation:compileDebugKotlin ktlintCheck` terminan sin errores con el `OutlinedTextField` de la nota y el del desplegable de posición con `shape = GeoNoteCamShapeTokens.button` y `OutlinedTextFieldDefaults.colors(focusedBorderColor = acento, unfocusedBorderColor = outline)` (A-18); en el dispositivo (tras T17), la nota conserva el contador «n / máx», su campo muestra el borde naranja al enfocar y la posición sigue cambiando la vista previa

- [x] **T07** [P] Dividir `CameraSettingsSection` en Captura (con resolución y JPEG), Disparo y Carpeta de guardado
  - Requisitos: RF-005 (D-06, A-02)
  - Archivos: `feature/settings/presentation/src/main/kotlin/com/oqaris/geonotecam/feature/settings/presentation/components/CameraSettingsSection.kt`
  - Hecho cuando: `./gradlew :feature:settings:presentation:compileDebugKotlin ktlintCheck` terminan sin errores con `CaptureSettingsSection` (relación, resolución, calidad JPEG, cuadrícula, nivel, temporizador), `ShutterSettingsSection` y `SavingSettingsSection` (selector de carpeta) públicos y `CameraSettingsSection` apilándolos hasta T18

- [x] **T08** [P] Dividir `GeneralSettingsSection` en Apariencia, Idioma y privacidad y Acerca de
  - Requisitos: RF-005 (D-06, A-03)
  - Archivos: `feature/settings/presentation/src/main/kotlin/com/oqaris/geonotecam/feature/settings/presentation/components/GeneralSettingsSection.kt`
  - Hecho cuando: `./gradlew :feature:settings:presentation:compileDebugKotlin ktlintCheck` terminan sin errores con `AppearanceSettingsSection`, `LanguagePrivacySettingsSection` y `AboutSettingsSection` públicos (el idioma dentro de Idioma y privacidad) y `GeneralSettingsSection` apilándolos hasta T18

- [x] **T09** [P] Píldoras de perfil con «Nuevo», icono en la activa, `showManageMenu` y sección Perfiles
  - Requisitos: RF-008, RF-009, RF-018, RNF-001 (D-10, A-17, A-18)
  - Archivos: `feature/settings/presentation/src/main/kotlin/com/oqaris/geonotecam/feature/settings/presentation/components/ProfileSelector.kt`, `feature/settings/presentation/src/main/kotlin/com/oqaris/geonotecam/feature/settings/presentation/section/ProfilesSettingsSection.kt`, `feature/settings/presentation/src/main/res/values/strings.xml`, `feature/settings/presentation/src/main/res/values-en/strings.xml`
  - Hecho cuando: `./gradlew :feature:settings:presentation:compileDebugKotlin ktlintCheck` terminan sin errores con `ProfileSelector(…, showManageMenu: Boolean = true)`, `internal fun profileDisplayName`, la píldora «Nuevo» (`ChipStyle.Dashed`, `settings_profile_new_chip` en ES y EN) siempre habilitada y la activa con `leadingIcon = Icons.Default.Layers`, y el campo de nombre de los diálogos de crear/renombrar con `shape = GeoNoteCamShapeTokens.button` y los colores de A-18 (sus `TextButton` se conservan); en el dispositivo (tras T17), en Perfiles «Nuevo» abre el diálogo de crear y, con el límite alcanzado, confirmar muestra «Máximo de perfiles alcanzado»; el menú «⋮» solo aparece en Perfiles

- [x] **T10** Sección Contador con el nombre del próximo archivo y el aviso de contador apagado
  - Requisitos: RF-010, RF-011 (A-04, A-10)
  - Archivos: `feature/settings/presentation/src/main/kotlin/com/oqaris/geonotecam/feature/settings/presentation/section/CounterSettingsSection.kt`, `feature/settings/presentation/src/main/res/values/strings.xml`, `feature/settings/presentation/src/main/res/values-en/strings.xml`
  - Hecho cuando: `./gradlew :feature:settings:presentation:compileDebugKotlin ktlintCheck` terminan sin errores con las claves `settings_counter_file_name_title` y `settings_counter_off_hint` en ES y EN y la fila del nombre con `summaryMonospace = fileNameSummary.isData`; en el dispositivo (tras T17), con el contador en 12 y el proyecto «Puente» se ve «Siguiente foto: #0013» y «IMG_PUENTE_013.jpg» en Plex Mono, y con el contador apagado «Nombre por fecha y hora» y el aviso de activarlo en Campos › Campos adicionales

- [x] **T11** [P] Vista previa con proporción y cabecera opcionales
  - Requisitos: RF-002, RF-008, RF-012, RNF-003 (D-08, A-14)
  - Archivos: `feature/settings/presentation/src/main/kotlin/com/oqaris/geonotecam/feature/settings/presentation/components/WatermarkPreviewSection.kt`
  - Hecho cuando: `./gradlew :feature:settings:presentation:compileDebugKotlin ktlintCheck` terminan sin errores y las llamadas existentes compilan sin cambios (valores por defecto 3:4 y con cabecera)

## Fase 3: Centro, subpantallas y navegación

- [x] **T12** Crear `SettingsHeroCard` (vista previa 9:4, píldora de perfil con icono y flecha, «Editar marca» con lápiz)
  - Requisitos: RF-002, RF-005, RNF-001, RNF-003 (D-08)
  - Archivos: `feature/settings/presentation/src/main/kotlin/com/oqaris/geonotecam/feature/settings/presentation/hub/SettingsHeroCard.kt`, `feature/settings/presentation/src/main/res/values/strings.xml`, `feature/settings/presentation/src/main/res/values-en/strings.xml`
  - Hecho cuando: `./gradlew :feature:settings:presentation:compileDebugKotlin ktlintCheck` terminan sin errores con `settings_hub_edit_watermark` y `settings_hub_profile_pill_desc` en ES y EN, `GeoNoteCamOverlayPill(leadingIcon = Icons.Default.Layers, leadingIconTint = acento)` con el nombre y `Icons.Default.KeyboardArrowDown`, y `GeoNoteCamPrimaryButton(leadingIcon = Icons.Default.Edit)`; en el dispositivo (tras T17), la tarjeta oscura mide 9:4 del ancho, la píldora muestra el icono de capas en naranja, «Predeterminado» y la flecha, y «Editar marca» lleva el lápiz y abre Campos

- [x] **T13** Crear `SettingsHubScreen` en vertical con la cabecera «Ajustes», los tres grupos, los resúmenes y el aviso compartido
  - Requisitos: RF-001, RF-003, RF-004, RF-007, RF-015, RF-018, RNF-001, RNF-002 (D-05, D-11)
  - Archivos: `feature/settings/presentation/src/main/kotlin/com/oqaris/geonotecam/feature/settings/presentation/hub/SettingsHubScreen.kt`, `feature/settings/presentation/src/main/kotlin/com/oqaris/geonotecam/feature/settings/presentation/components/SettingsUserMessage.kt`, `feature/settings/presentation/src/main/res/values/strings.xml`, `feature/settings/presentation/src/main/res/values-en/strings.xml`
  - Hecho cuando: `./gradlew :feature:settings:presentation:compileDebugKotlin ktlintCheck` terminan sin errores con la clave nueva `settings_hub_title` («Ajustes» / «Settings»; `settings_title` intacta), `settings_back_navigation` cambiada a «Volver a la cámara» / «Back to camera», la cabecera con `backContentDescription` y cada fila con `summaryMonospace = summary.isData` (la pantalla se cablea en T17; hasta entonces solo compila)

- [x] **T14** Crear `SettingsSectionScreen` con cabecera de grupo, Campos y Estilo (vista previa fija, píldoras debajo, restablecer)
  - Requisitos: RF-005, RF-006, RF-008, RF-013, RF-018 (A-08, A-09, A-15, A-17)
  - Archivos: `feature/settings/presentation/src/main/kotlin/com/oqaris/geonotecam/feature/settings/presentation/section/SettingsSectionScreen.kt`
  - Hecho cuando: `./gradlew :feature:settings:presentation:compileDebugKotlin ktlintCheck` terminan sin errores con `GeoNoteCamScreenHeader(title = titleRes(section), eyebrow = titleRes(group), onBack, backContentDescription = settings_section_back_navigation)`, `WatermarkPreviewSection(config, logoPath, aspectRatio = 9f / 4f, showHeader = false)` seguida de `ProfileSelector(showManageMenu = false)` y la lista, y Campos y Estilo montando las mismas secciones que hoy `SettingsScreen.fieldsTab` y `styleTab`, la lista de Campos sobre `items(FieldsItem.entries, key = { it.name })` con `rememberLazyListState()` y `VisibleFieldsSection(onReorder = { scope.launch { listState.animateScrollToItem(FieldsItem.ORDER.ordinal) } })`; en el dispositivo (tras T17), la cabecera muestra «MARCA DE AGUA» sobre «Campos» a la derecha de «Atrás» en una sola fila, la vista previa sin cabecera «Vista previa» y las píldoras debajo de ella quedan fijas al desplazar la lista, y «Reordenar» desplaza la lista hasta «Orden de los campos» en vertical y en horizontal

- [x] **T15** Completar `SettingsSectionScreen` con Perfiles, Contador, Cámara y General
  - Requisitos: RF-005, RF-009, RF-010, RF-011
  - Archivos: `feature/settings/presentation/src/main/kotlin/com/oqaris/geonotecam/feature/settings/presentation/section/SettingsSectionScreen.kt`
  - Hecho cuando: `./gradlew :feature:settings:presentation:compileDebugKotlin ktlintCheck` terminan sin errores y cada valor de `SettingsSection` tiene su rama de contenido (sin `else`); en el dispositivo (tras T17), cada fila del centro abre solo el contenido de su grupo («Captura» con relación, resolución, JPEG, cuadrícula, nivel y temporizador; «Carpeta de guardado» solo con el selector de carpeta; «Idioma y privacidad» con idioma y compartir sin ubicación) sin elementos de otros grupos, y la cabecera lleva el grupo sobre el título

- [x] **T16** Disposición horizontal del centro y de Campos/Estilo
  - Requisitos: RF-012, RNF-003 (A-06)
  - Archivos: `feature/settings/presentation/src/main/kotlin/com/oqaris/geonotecam/feature/settings/presentation/hub/SettingsHubScreen.kt`, `feature/settings/presentation/src/main/kotlin/com/oqaris/geonotecam/feature/settings/presentation/section/SettingsSectionScreen.kt`
  - Hecho cuando: `./gradlew :feature:settings:presentation:compileDebugKotlin ktlintCheck` terminan sin errores con `BoxWithConstraints` y pesos 0.4/0.6 en el centro y en Campos/Estilo (la comprobación en el dispositivo se hace en T17)

- [x] **T17** Rutas tipadas de Ajustes y grafo anidado con ViewModels compartidos
  - Requisitos: RF-001, RF-005, RF-006, RF-007, RF-012, RF-014, RF-016, RF-017, RF-019 (D-01, D-02)
  - Archivos: `app/src/main/kotlin/com/oqaris/geonotecam/app/navigation/GeoNoteCamRoutes.kt`, `app/src/main/kotlin/com/oqaris/geonotecam/app/navigation/GeoNoteCamNavHost.kt`, `app/src/test/kotlin/com/oqaris/geonotecam/app/GeoNoteCamRoutesTest.kt` (se borra el caso `settingsRoute_defaultsToFirstTab`, único uso de `SettingsRoute` en pruebas; T22 añade `settingsSectionRoute_keepsKey` y `settingsHubRoute_isObject`)
  - Hecho cuando: `./gradlew :app:testDevGmsDebugUnitTest ktlintCheck` terminan sin errores (el source set de pruebas de `:app` compila y pasa sin `SettingsRoute`); en el dispositivo, cámara → Ajustes abre el centro, una fila abre su subpantalla, «Atrás» vuelve al centro y otro «Atrás» a la cámara, girar en una subpantalla la conserva, el doble toque en una fila no la apila dos veces, y en horizontal el centro muestra la tarjeta a la izquierda y los grupos desplazables a la derecha y Campos/Estilo la vista previa con las píldoras a la izquierda y la lista a la derecha

- [x] **T18** Retirar `SettingsScreen` y los envoltorios `CameraSettingsSection` y `GeneralSettingsSection`
  - Requisitos: RF-001, RF-005
  - Archivos: `feature/settings/presentation/src/main/kotlin/com/oqaris/geonotecam/feature/settings/presentation/SettingsScreen.kt` (eliminado), `feature/settings/presentation/src/main/kotlin/com/oqaris/geonotecam/feature/settings/presentation/components/CameraSettingsSection.kt` (queda solo con las tres secciones divididas), `feature/settings/presentation/src/main/kotlin/com/oqaris/geonotecam/feature/settings/presentation/components/GeneralSettingsSection.kt` (ídem)
  - Hecho cuando: `./gradlew :feature:settings:presentation:compileDebugKotlin :app:compileDevGmsDebugKotlin ktlintCheck` terminan sin errores y ninguna referencia a `SettingsScreen(`, `CameraSettingsSection(` ni `GeneralSettingsSection(` queda bajo `**/src/**` (`SettingsTab` y `selectedTab` se retiran en T25)

- [x] **T25** Retirar las pestañas: `SettingsTab`, `selectedTab`, `onTabSelected`, `settings_tab_selected` y los textos `settings_tab_*`
  - Requisitos: RF-001, RF-015 (A-06)
  - Archivos: `feature/settings/presentation/src/main/kotlin/com/oqaris/geonotecam/feature/settings/presentation/SettingsTab.kt` (eliminado), `feature/settings/presentation/src/main/kotlin/com/oqaris/geonotecam/feature/settings/presentation/SettingsUiState.kt`, `feature/settings/presentation/src/main/kotlin/com/oqaris/geonotecam/feature/settings/presentation/SettingsViewModel.kt`, `feature/settings/presentation/src/main/kotlin/com/oqaris/geonotecam/feature/settings/presentation/telemetry/SettingsAnalytics.kt`, `feature/settings/presentation/src/main/res/values/strings.xml`, `feature/settings/presentation/src/main/res/values-en/strings.xml`, `feature/settings/presentation/src/test/kotlin/com/oqaris/geonotecam/feature/settings/presentation/SettingsViewModelProfilesTest.kt` (se borra el caso `tabSelection_isTrackedAndStored`; su sustituto llega en T20)
  - Hecho cuando: `./gradlew :feature:settings:presentation:testDebugUnitTest :app:compileDevGmsDebugKotlin ktlintCheck` terminan sin errores y no queda ninguna referencia a `SettingsTab`, `selectedTab`, `onTabSelected`, `trackSettingsTabSelected`, `settings_tab_selected` ni `settings_tab_` bajo `**/src/**` (las menciones en `specs/` y `docs/` no cuentan)

## Fase 4: Pruebas y cierre

- [x] **T19** Pruebas de los resúmenes `SettingsSummariesTest`
  - Requisitos: RF-003, RF-010, RF-011, RNF-002
  - Archivos: `feature/settings/presentation/src/test/kotlin/com/oqaris/geonotecam/feature/settings/presentation/hub/SettingsSummariesTest.kt`
  - Hecho cuando: `./gradlew :feature:settings:presentation:testDebugUnitTest` pasa con `style_classicMediumHalf`, `fields_followOrder`, `fields_none`, `fields_headingNeedsCompass`, `profiles_namesAndLimit`, `profiles_defaultNameWhenBlank`, `counter_withProject_namesNextPhoto`, `counter_emptyProject_omitsSlug`, `counter_999_namesThousand`, `counter_off_explainsDateName`, `capture_bothOff`, `capture_levelOnTimer3s`, `shutter_activeAids`, `shutter_none`, `saving_folderOnlyIsData`, `appearance_omitsDynamicWhenUnsupported`, `languagePrivacy_omitsLanguageWhenUnsupported` y `about_emptyVersionIsEmpty` (cada fila del Esquema del escenario de RF-003 y los casos límite)

- [x] **T20** Pruebas del ViewModel del centro `SettingsViewModelHubTest`
  - Requisitos: RF-002, RF-004, RF-015, RF-016
  - Archivos: `feature/settings/presentation/src/test/kotlin/com/oqaris/geonotecam/feature/settings/presentation/SettingsViewModelHubTest.kt`
  - Hecho cuando: `./gradlew :feature:settings:presentation:testDebugUnitTest` pasa con `sectionOpened_isTracked` (`settings_section_opened{section=capture}`), `sectionOpened_noTabEventIsEmitted`, `screenView_isTrackedOncePerInstance`, `profileSwitch_updatesStateForHub` y `activeProfileConfig_feedsHero`

- [x] **T21** Pruebas de `SettingsSection` (`SettingsSectionTest`)
  - Requisitos: RF-001, RF-005, RF-008, RF-017
  - Archivos: `feature/settings/presentation/src/test/kotlin/com/oqaris/geonotecam/feature/settings/presentation/SettingsSectionTest.kt`
  - Hecho cuando: `./gradlew :feature:settings:presentation:testDebugUnitTest` pasa con `fromKey_knownKeys_roundTrip`, `fromKey_unknownFallsBackToFields`, `sections_areGroupedInOrder` (4, 3 y 3 filas), `everySection_hasTitleAndGroup` y `onlyFieldsAndStyle_showPreview`

- [x] **T22** Pruebas de las rutas (`GeoNoteCamRoutesTest`)
  - Requisitos: RF-017, RF-019
  - Archivos: `app/src/test/kotlin/com/oqaris/geonotecam/app/GeoNoteCamRoutesTest.kt`
  - Hecho cuando: `./gradlew :app:testDevGmsDebugUnitTest` pasa con `settingsSectionRoute_keepsKey` (argumento serializado «section») y `settingsHubRoute_isObject`, sin `settingsRoute_defaultsToFirstTab` (borrado en T17)

- [x] **T23** Suite completa, estilo, lint, compilaciones GMS/HMS y validación SDD
  - Requisitos: RF-001 a RF-019, RNF-004, RNF-005
  - Archivos: `specs/021-settings-hub-sections/tasks.md`
  - Hecho cuando: `./gradlew testDebugUnitTest ktlintCheck lintDebug assembleDevGmsDebug assembleDevHmsDebug` termina sin errores, cada clave de `values/strings.xml` de Ajustes existe en `values-en/strings.xml` y viceversa, y `python .agents/skills/sdd-workflow/scripts/validate.py --feature 021` devuelve 0 errores

- [x] **T24** Comprobación manual en dispositivo (moto g84 y Galaxy S24 Ultra, vertical y horizontal)
  - Requisitos: RF-001, RF-002, RF-004, RF-005, RF-006, RF-007, RF-008, RF-009, RF-011, RF-012, RF-013, RF-014, RF-018, RF-019, RNF-001, RNF-003
  - Archivos: `docs/plan-2.0/implementation-notes.md`
  - Hecho cuando: en los dos dispositivos y en ambas orientaciones se verifican y anotan en `implementation-notes.md` (sección «Spec 021»): cabecera «Ajustes» (no «Ajustes de Marca de Agua»); centro con 4/3/3 filas, iconos del lienzo y resúmenes coherentes con los valores (nombre de archivo y carpeta en Plex Mono); tarjeta 9:4 con píldora (icono, nombre, flecha) y «Editar marca» (lápiz) → Campos; píldora → Perfiles; cabecera de subpantalla con el grupo sobre el título; cambio de plantilla en Estilo reflejado en la fila y en la tarjeta al volver; atrás sección → centro → cámara; sección conservada al girar; dos columnas en horizontal (centro, Campos, Estilo) y ancho completo en el resto; baldosa en acento/apagada al conmutar un campo visible y uno adicional; «Reordenar» (a la derecha de «CAMPOS VISIBLES») desplaza Campos hasta «Orden de los campos»; Rumbo deshabilitado sin brújula; aviso «Máximo de perfiles alcanzado» al confirmar «Nuevo» en Perfiles con el límite; doble toque sin apilar; TalkBack lee «Perfil de marca: X. Toca para cambiar», «Volver a la cámara» / «Volver a Ajustes» y cada fila con interruptor como un solo elemento

- [x] **T26** Anotar la documentación superada: especificación 016, notas de implementación y AGENTS.md
  - Requisitos: RF-015, RF-016 (A-06, P10)
  - Archivos: `specs/016-settings-redesign-notes-profiles/spec.md` (nota junto a RF-001 y A-07: «superados por la 021: sin pestañas, sección como destino de navegación»; nota junto a RF-017: «superado solo en lo relativo a «settings_tab_selected», sustituido por `settings_section_opened` (los demás eventos siguen vigentes; la 020 (requisito 23) los conserva)»), `docs/plan-2.0/implementation-notes.md` (las líneas de la 011 y la 016 que citan `SettingsRoute(tab)`, `SettingsTab` y `settings_tab_selected` remiten a la sección «Spec 021»), `AGENTS.md` (§4 y §7: `SettingsHubScreen` en lugar de `SettingsScreen` como pantalla que registra `screen_view`)
  - Hecho cuando: `python .agents/skills/sdd-workflow/scripts/validate.py` (sin `--feature`) termina con 0 errores y `grep -rn "SettingsScreen" AGENTS.md` no devuelve ninguna línea

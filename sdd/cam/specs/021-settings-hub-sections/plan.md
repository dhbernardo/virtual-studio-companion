# Plan técnico 021: Centro de ajustes por secciones

> **Estado:** Aprobado
> **Especificación:** [spec.md](spec.md) · **Constitución:** `docs/constitution.md`
> **Depende de:** especificación 019 (componentes compartidos: `GeoNoteCamListGroup`, `GeoNoteCamListRow`, `GeoNoteCamIconTile`, `GeoNoteCamSwitch`, `GeoNoteCamChip` con `ChipStyle`, `GeoNoteCamOverlayPill`, `GeoNoteCamScreenHeader`, `GeoNoteCamSectionLabel` con `SectionLabelAction`, `GeoNoteCamPrimaryButton`, `WatermarkPreviewCard`). Se implementa después de la 019; es independiente de la 020 y la 022. **Orden con la 020:** si la 020 se implementa después de esta, su plan §2 (fila «Navegación») debe leer `SettingsGraphRoute` en lugar de `SettingsRoute()`, porque esta spec retira `SettingsRoute`.

## 1. Resumen del enfoque

Ajustes pasa de una pantalla con pestañas a un **grafo de navegación anidado** con dos destinos tipados: el centro (`SettingsHubRoute`) y la subpantalla de sección (`SettingsSectionRoute(section)`). Los tres ViewModels que ya existen (`SettingsViewModel`, `CameraSettingsViewModel`, `GeneralSettingsViewModel`) se resuelven con el ámbito del grafo, de modo que centro y subpantallas comparten **una sola instancia** de cada uno: un único `screen_view`, el mismo estado y el mismo «debounce» de la nota. Las pestañas (`SettingsTab`, `SettingsRoute.tab`) desaparecen y las sustituye el enum `SettingsSection` (10 secciones en 3 grupos, con una clave estable que es también el nombre analítico).

- **Resúmenes**: `SettingsSummaries` es un objeto puro que, a partir de `SettingsUiState`, `CameraPreferences` y `GeneralSettingsUiState`, devuelve por sección un `SectionSummary` formado por partes (id de recurso, id con argumentos o texto literal) y una marca `isData` para los resúmenes que son un dato (nombre de archivo, carpeta). Compose las resuelve, las une con el separador « · » y dibuja los datos con `summaryMonospace` (A-10). Así la regla de cada resumen (RF-003) se prueba en JVM sin Android. Qué campo está activo lo decide un predicado puro de `:core:model` (`WatermarkConfig.isFieldEnabled`, D-10) que también usa el motor de texto de la marca: una sola fuente de verdad.
- **Nombre de archivo**: `PhotoFileNamer` (regla de la 016) se traslada tal cual de `:core:storage` a `:core:model` para que el guardado y el resumen del contador compartan la misma regla (A-05) sin que la presentación dependa de un adaptador.
- **Centro**: `SettingsHubScreen` = `GeoNoteCamScreenHeader` + `SettingsHeroCard` (vista previa sobre `WatermarkPreviewCard`, píldora de perfil con icono y flecha, «Editar marca» con lápiz) + tres `GeoNoteCamListGroup` con `GeoNoteCamListRow` por sección. En horizontal, tarjeta a la izquierda (40 %) y grupos a la derecha (60 %).
- **Subpantallas**: `SettingsSectionScreen(section)` = `GeoNoteCamScreenHeader` con el grupo en `eyebrow` (A-09) + contenido; en Campos y Estilo, vista previa fija y debajo `ProfileSelector` sin menú de gestión (A-17), sobre la lista (dos columnas en horizontal). El contenido reutiliza los composables de sección existentes; Cámara y General se dividen en composables por grupo (Captura, Disparo, Carpeta de guardado; Apariencia, Idioma y privacidad, Acerca de); la resolución y la calidad JPEG pasan al grupo Captura (A-02).
- **Aspecto**: las cuatro secciones legado de Campos (`VisibleFieldsSection`, `ExtraFieldsSection`, `CustomNoteSection`, `FormatAndPositionSection`) se reescriben sobre las filas, baldosas e interruptores de la 019 sin cambiar su comportamiento (RF-013, A-15); `VisibleFieldsSection` gana el parámetro opcional `onReorder` para la acción «Reordenar» de su etiqueta (`SectionLabelAction` de la 019), que desplaza la lista de Campos hasta `FieldOrderSection`. Los campos de texto, el desplegable de posición y los botones de texto de los diálogos siguen siendo los de Material 3 con los tokens del tema (A-18, como la 020 A-13).
- **Telemetría**: `settings_section_opened{section}` sustituye a `settings_tab_selected{tab}`.
- **Pruebas al final** (A-11): cada tarea de implementación cierra con la compilación del módulo y `ktlintCheck`; las pruebas unitarias se escriben en la última fase.

## 2. Componentes existentes a reutilizar

| Componente existente | Ubicación | Para qué se usa aquí |
|----------------------|-----------|----------------------|
| `SettingsViewModel`, `SettingsUiState` (config, perfiles, logo, remoto, mensajes) | `feature/settings/presentation/src/main/kotlin/com/oqaris/geonotecam/feature/settings/presentation/SettingsViewModel.kt`, `SettingsUiState.kt` | Estado compartido de centro y subpantallas; registra la sección abierta; `onCreateProfile` ya devuelve `settings_profile_limit_reached` al alcanzar el límite (RF-018, A-17) |
| `CameraSettingsViewModel`, `GeneralSettingsViewModel` | `.../presentation/CameraSettingsViewModel.kt`, `GeneralSettingsViewModel.kt` | Estado de Captura/Disparo/Carpeta y de Apariencia/Idioma y privacidad |
| Secciones existentes sin cambios: `LogoSection` (en `ExtraFieldsSection.kt`), `CounterSection`, `FieldOrderSection`, `WatermarkStyleSection`, `WatermarkFormatSection`, `ColorSwatchRow`, `ResetConfirmDialog` | `.../presentation/components/` | Contenido de Campos, Estilo y Contador sin cambios |
| Secciones legado de Campos: `VisibleFieldsSection`, `ExtraFieldsSection` (rumbo, precisión, proyecto, autor, contador), `CustomNoteSection`, `FormatAndPositionSection` | `.../presentation/components/VisibleFieldsSection.kt`, `ExtraFieldsSection.kt`, `CustomNoteSection.kt`, `FormatAndPositionSection.kt` | Se reescriben sobre la 019 con los mismos parámetros y callbacks (RF-013) |
| `CameraSettingsSection` (grupos Captura/Disparo/Calidad) y `GeneralSettingsSection` (Apariencia/Privacidad/Acerca de) | `.../presentation/components/CameraSettingsSection.kt`, `GeneralSettingsSection.kt` | Se dividen en un composable por grupo; el grupo Calidad actual (resolución, JPEG, carpeta) se reparte entre Captura (resolución, JPEG) y Carpeta de guardado (carpeta), A-02 |
| `WatermarkPreviewSection` (vista previa con datos de ejemplo) | `.../presentation/components/WatermarkPreviewSection.kt` | Tarjeta del centro y vista previa fija de Campos/Estilo (gana proporción y cabecera opcionales) |
| `ProfileSelector` (chips + menú «⋮» crear/renombrar/eliminar) y su `displayName` privado | `.../presentation/components/ProfileSelector.kt` | Píldoras de perfil en Campos, Estilo y Perfiles; gana la píldora «Nuevo», el icono de perfil en la activa y `showManageMenu`; `displayName` pasa a `internal fun profileDisplayName` para la tarjeta (D-10) |
| `resolveNames`, `Label` (helpers `internal`) | `.../presentation/components/WatermarkStyleSection.kt` | Etiquetas de los segmentados en las secciones divididas |
| `SettingsAnalytics` (`trackSettingsScreen`, `trackProfileSwitched`, …) | `.../presentation/telemetry/SettingsAnalytics.kt` | Se añade `trackSettingsSectionOpened` y se retira `trackSettingsTabSelected` |
| `PhotoFileNamer` (regla `IMG_[PROYECTO_]NNN.jpg`) | `core/storage/src/main/kotlin/com/oqaris/geonotecam/core/storage/naming/PhotoFileNamer.kt` | Se traslada a `:core:model` y lo usan guardado y resumen |
| `WatermarkTextBuilder.buildContent` (decide por campo si va en la marca: `isDateTimeEnabled`, `isLocationEnabled`, …) | `core/model/src/main/kotlin/com/oqaris/geonotecam/core/model/watermark/WatermarkTextBuilder.kt` | Pasa a leer el interruptor de cada campo con `WatermarkConfig.isFieldEnabled` (D-10), que comparte con `SettingsSummaries.fields` |
| `WatermarkConfig`, `WatermarkField`, `WatermarkProfiles`, `CameraPreferences`, `AppPreferences`, `AppLanguage`, `RemoteAppConfig` | `core/model/src/main/kotlin/com/oqaris/geonotecam/core/model/` | Entradas de los resúmenes |
| `WatermarkPreviewCard`, `WatermarkSpecOverlay`, `rememberLogoBitmap`, `rememberWatermarkLabels` | `core/designsystem/src/main/kotlin/com/oqaris/geonotecam/core/designsystem/component/` | Vista previa fiel (sin cambios) |
| Componentes de la 019: `GeoNoteCamListGroup`, `GeoNoteCamListRow` (con `summaryMonospace`), `GeoNoteCamIconTile`, `GeoNoteCamSwitch`, `GeoNoteCamChip(style, leadingIcon)`, `GeoNoteCamOverlayPill(leadingIcon, leadingIconTint)`, `GeoNoteCamScreenHeader(eyebrow, backContentDescription)`, `GeoNoteCamSectionLabel(action = SectionLabelAction)`, `GeoNoteCamPrimaryButton(leadingIcon)`, `GeoNoteCamSegmented`, `GeoNoteCamSwitchRow` | `core/designsystem` (spec 019, contratos de su plan §5) | Filas, grupos, cabeceras, píldoras y botones del centro y las subpantallas |
| Iconos de `material-icons-extended` (ya dependencia del módulo) | `feature/settings/presentation/build.gradle.kts` (`libs.androidx.compose.material.icons.extended`) | `TextFields`, `Palette`, `Layers`, `Tag`, `Crop`, `PhotoCamera`, `Folder`, `LightMode`, `Language`, `Explore`, `GpsFixed`, `Work` (los de `Icons.Default` básicos: `Info`, `Edit`, `KeyboardArrowDown`, `Person`) |
| Rutas tipadas y `navigateUpSafely()` | `app/src/main/kotlin/com/oqaris/geonotecam/app/navigation/GeoNoteCamRoutes.kt`, `GeoNoteCamNavHost.kt` | Grafo anidado de Ajustes |
| `GeoNoteCamRoutesTest.settingsRoute_defaultsToFirstTab` (usa `SettingsRoute`) | `app/src/test/kotlin/com/oqaris/geonotecam/app/GeoNoteCamRoutesTest.kt` | Se borra en la tarea que retira `SettingsRoute` (T17) para que el source set de pruebas de `:app` siga compilando; sus sustitutos llegan en la última fase |
| `koinViewModel(viewModelStoreOwner = …)` (Koin 4.0), `navigation<T>()`, `getBackStackEntry<T>()` (Navigation 2.8.4) | `gradle/libs.versions.toml` | ViewModels compartidos por el grafo |
| `profile_default_name` | `core/designsystem/src/main/res/values*/strings.xml` | Nombre del perfil sin nombre en píldora y resúmenes |
| `settings_back_navigation` («Volver»), `settings_profile_limit_info`, `settings_field_heading_unavailable`, `settings_field_counter_subtitle`, `settings_order_*`, `settings_section_capture/shutter/appearance/about` | `feature/settings/presentation/src/main/res/values*/strings.xml` | Descripción de «Atrás» del centro (texto cambiado), textos de Perfiles, resumen de Rumbo sin brújula, texto de ayuda del contador, nombres de campo y títulos de sección |
| Fakes y `MainDispatcherRule` | `core/testing` | Pruebas de la última fase |

**Hallazgo de la inspección (recursos duplicados en `app`).** La clave `settings_title` («Ajustes de Marca de Agua») existe en el módulo de la feature y también en `app/src/main/res/values/strings.xml:30`, `app/src/main/res/values-en/strings.xml:30` y `app/src/prod/res/values/strings.xml:30` (esta última dentro del submódulo `geonotecam-branding`, ver `.gitmodules`), junto con copias heredadas de `settings_custom_note_hint` y `settings_position_*`; ninguna la referencia código de `app`. En la fusión de recursos de AGP el recurso del módulo `app` prevalece sobre el de la librería, así que cambiar el valor en la feature no cambiaría la cabecera. Por eso la cabecera del centro usa una clave **nueva** `settings_hub_title` (D-11) y `settings_title` se deja como está. Limpiar las copias de `app` (incluida la del submódulo, que exige su propio commit) queda fuera de esta spec (spec §7).

## 3. Diseño

```text
core/model/src/main/kotlin/com/oqaris/geonotecam/core/model/WatermarkConfig.kt                   (modificado: isFieldEnabled(field), D-10)
core/model/src/main/kotlin/com/oqaris/geonotecam/core/model/watermark/WatermarkTextBuilder.kt    (modificado: usa isFieldEnabled; misma salida)
core/model/src/main/kotlin/com/oqaris/geonotecam/core/model/naming/PhotoFileNamer.kt             (nuevo: movido desde core:storage, misma API)
core/model/src/test/kotlin/com/oqaris/geonotecam/core/model/naming/PhotoFileNamerTest.kt         (movido desde core/storage/src/test)
core/storage/src/main/kotlin/com/oqaris/geonotecam/core/storage/naming/PhotoFileNamer.kt         (eliminado)
core/storage/src/main/kotlin/com/oqaris/geonotecam/core/storage/repository/PhotoStorageRepositoryImpl.kt (modificado: import)
core/storage/src/test/kotlin/com/oqaris/geonotecam/core/storage/PhotoFileNamerTest.kt            (eliminado)

feature/settings/presentation/src/main/kotlin/com/oqaris/geonotecam/feature/settings/presentation/
  SettingsScreen.kt                      (eliminado)
  SettingsTab.kt                         (eliminado)
  SettingsSection.kt                     (nuevo) SettingsGroup, SettingsSection(key, group), showsWatermarkPreview, fromKey
  SettingsUiState.kt                     (modificado: sin selectedTab)
  SettingsViewModel.kt                   (modificado: onSectionOpened sustituye a onTabSelected)
  hub/SettingsSummaries.kt               (nuevo, puro) SummaryPart, SectionSummary, SettingsSummaries
  hub/SettingsSectionResources.kt        (nuevo) títulos, iconos y tintes por sección/grupo; SectionSummary.resolve()
  hub/SettingsHeroCard.kt                (nuevo) tarjeta: vista previa + píldora de perfil (icono + flecha) + «Editar marca» (lápiz)
  hub/SettingsHubScreen.kt               (nuevo) centro (vertical y dos columnas)
  section/SettingsSectionScreen.kt       (nuevo) cabecera con eyebrow, vista previa + perfiles (Campos/Estilo), contenido por sección; lista de Campos con LazyListState y desplazamiento a FieldOrderSection («Reordenar»)
  section/ProfilesSettingsSection.kt     (nuevo) ProfileSelector con menú + «N de M perfiles»
  section/CounterSettingsSection.kt      (nuevo) CounterSection + nombre del próximo archivo + aviso de contador apagado
  components/SettingsUserMessage.kt      (nuevo) efecto de snackbar compartido por centro y subpantallas
  components/VisibleFieldsSection.kt     (modificado: GeoNoteCamListGroup + GeoNoteCamListRow con baldosa por estado e interruptor; etiqueta con SectionLabelAction «Reordenar» y parámetro onReorder)
  components/ExtraFieldsSection.kt       (modificado: ExtraFieldsSection sobre las mismas filas; LogoSection sin cambios)
  components/CustomNoteSection.kt        (modificado: GeoNoteCamSectionLabel + GeoNoteCamListGroup con el campo de texto de Material 3 con tokens del tema, A-18)
  components/FormatAndPositionSection.kt (modificado: GeoNoteCamSectionLabel + GeoNoteCamListGroup con el desplegable de Material 3 con tokens del tema, A-18)
  components/CameraSettingsSection.kt    (modificado: CaptureSettingsSection, ShutterSettingsSection, SavingSettingsSection)
  components/GeneralSettingsSection.kt   (modificado: AppearanceSettingsSection, LanguagePrivacySettingsSection, AboutSettingsSection)
  components/ProfileSelector.kt          (modificado: píldora «Nuevo» Dashed, icono en la activa, showManageMenu, profileDisplayName internal)
  components/WatermarkPreviewSection.kt  (modificado: aspectRatio y showHeader opcionales)
  telemetry/SettingsAnalytics.kt         (modificado: trackSettingsSectionOpened; se retira trackSettingsTabSelected)
feature/settings/presentation/src/main/res/values/strings.xml, values-en/strings.xml (modificados)

app/src/main/kotlin/com/oqaris/geonotecam/app/navigation/GeoNoteCamRoutes.kt   (modificado: SettingsGraphRoute, SettingsHubRoute, SettingsSectionRoute; se retira SettingsRoute)
app/src/main/kotlin/com/oqaris/geonotecam/app/navigation/GeoNoteCamNavHost.kt  (modificado: grafo anidado con ViewModels compartidos)
app/src/test/kotlin/com/oqaris/geonotecam/app/GeoNoteCamRoutesTest.kt         (modificado en T17: se borra settingsRoute_defaultsToFirstTab; en T22: casos nuevos)

Pruebas (última fase, A-11):
feature/settings/presentation/src/test/kotlin/com/oqaris/geonotecam/feature/settings/presentation/hub/SettingsSummariesTest.kt (nuevo)
feature/settings/presentation/src/test/kotlin/com/oqaris/geonotecam/feature/settings/presentation/SettingsViewModelHubTest.kt   (nuevo)
feature/settings/presentation/src/test/kotlin/com/oqaris/geonotecam/feature/settings/presentation/SettingsSectionTest.kt        (nuevo)
feature/settings/presentation/src/test/kotlin/com/oqaris/geonotecam/feature/settings/presentation/SettingsViewModelProfilesTest.kt (modificado: sin tabSelection_isTrackedAndStored)

Documentación (cierre):
docs/plan-2.0/implementation-notes.md        (modificado: sección 021 con la validación en dispositivo; notas de la 016 superadas)
specs/016-settings-redesign-notes-profiles/spec.md (modificado: nota «RF-001 y A-07 superados por la 021; RF-017 superado solo en lo relativo a «settings_tab_selected» (los demás eventos siguen vigentes; la 020 (requisito 23) los conserva)»)
AGENTS.md                                    (modificado: SettingsHubScreen como pantalla de Ajustes en §4 y §7)
```

### 3.1 Navegación (app)

- `SettingsGraphRoute` es el grafo anidado; su destino inicial es `SettingsHubRoute`. La cámara navega a `SettingsGraphRoute` con `launchSingleTop` (sustituye a `SettingsRoute()`): un solo centro aunque se toque dos veces.
- Dentro del grafo, cada destino obtiene la entrada del grafo con `navController.getBackStackEntry<SettingsGraphRoute>()` (memorizada con `remember(entry)`) y resuelve los tres ViewModels con `koinViewModel(viewModelStoreOwner = graphEntry)`. Cuando el centro se cierra, la entrada del grafo sale de la pila y los ViewModels se liberan.
- `SettingsHubScreen.onOpenSection(section)` → `navController.navigate(SettingsSectionRoute(section.key)) { launchSingleTop = true }` (RF-019). «Atrás» de una subpantalla → `navigateUpSafely()` vuelve al centro (RF-006); desde el centro, a la cámara (RF-007).
- `SettingsSectionRoute.section` es una clave de texto; el destino la convierte con `SettingsSection.fromKey`, que devuelve `FIELDS` si no la reconoce (RF-017). La sección abierta se conserva al girar porque es un destino de la pila (RF-014); no se guarda ningún índice (A-06).
- Las reglas R8 existentes (`-keep @Serializable class com.oqaris.geonotecam.navigation.** { *; }`) cubren las rutas nuevas sin cambios.
- Al retirar `SettingsRoute`, la misma tarea borra el caso `GeoNoteCamRoutesTest.settingsRoute_defaultsToFirstTab` (único uso en pruebas) para que `:app:testDevGmsDebugUnitTest` siga compilando; los casos nuevos se escriben en la última fase.

### 3.2 Secciones y recursos

- `SettingsSection(key, group)`: `FIELDS("fields")`, `STYLE("style")`, `PROFILES("profiles")`, `COUNTER("counter")` en `WATERMARK`; `CAPTURE("capture")`, `SHUTTER("shutter")`, `SAVING("saving")` en `CAMERA`; `APPEARANCE("appearance")`, `LANGUAGE_PRIVACY("language_privacy")`, `ABOUT("about")` en `GENERAL`. `showsWatermarkPreview` = `FIELDS || STYLE` (A-02/A-05 de la 016 en espíritu). El orden del enum es el orden de las filas. `SAVING` es la fila «Carpeta de guardado» (A-02): se conserva la clave `saving` del nombre analítico.
- `SettingsSectionResources.kt`: `titleRes(section)`, `titleRes(group)`, `icon(section)` con los iconos del lienzo `AjustesA.dc.html` (Campos `Icons.Default.TextFields`, Estilo `Palette`, Perfiles `Layers`, Contador `Tag`, Captura `Crop`, Disparo `PhotoCamera`, Carpeta de guardado `Folder`, Apariencia `LightMode`, Idioma y privacidad `Language`, Acerca de `Info`; todos en `material-icons-extended`, ya dependencia del módulo) y `tileTint(group)` (`WATERMARK → Accent`, `CAMERA → Info`, `GENERAL → Success`, como los colores del lienzo). Incluye `SectionSummary.resolve()` (composable) que resuelve cada parte con `stringResource` y las une con `settings_hub_summary_separator`.

### 3.3 Resúmenes (puros)

`SettingsSummaries.all(settings, camera, general, versionName, isDynamicColorSupported)` devuelve `Map<SettingsSection, SectionSummary>` aplicando la tabla «Resúmenes» de la especificación:

| Sección | Regla (partes) |
|---------|----------------|
| FIELDS | Por cada `field` de `config.orderedFields` con `config.isFieldEnabled(field)` (D-10) → `Res(settings_order_*)`; `HEADING` cuenta solo si además `isHeadingAvailable`; vacío → `Res(settings_hub_fields_none)` |
| STYLE | `Res(settings_template_*)`, `Res(settings_hub_size_*)`, `ResArgs(settings_hub_background_opacity, [style.backgroundOpacity])` |
| PROFILES | Por perfil: `Text(name)` si `hasCustomName`, si no `Res(profile_default_name)` (misma regla que `profileDisplayName`, D-10); después `ResArgs(settings_profile_limit_info, [size, limit])` |
| COUNTER | Si `isCounterEnabled`: `Text(PhotoFileNamer.fileName(Instant.EPOCH, photoCounter + 1, projectName.trim().takeIf { isProjectEnabled && it.isNotEmpty() }))` con `isData = true`; si no: `Res(settings_hub_counter_off)`, `Res(settings_hub_counter_by_date)` |
| CAPTURE | `Res(settings_aspect_*)`; `Res(settings_grid_*)` o `settings_hub_grid_none`; si nivel y temporizador apagados → `Res(settings_hub_level_timer_off)`; si no → `Res(settings_hub_level_on/off)` y `Res(settings_hub_timer_3/10/off)`. Resolución y JPEG no se resumen (A-02) |
| SHUTTER | Activas entre `settings_hub_shutter_volume/sound/haptics/mirror`; vacío → `settings_hub_shutter_none` |
| SAVING | `Text(saveLocation.relativePath)` con `isData = true` (única parte: «DCIM/GeoNoteCam» o «Pictures/GeoNoteCam», A-02) |
| APPEARANCE | `Res(settings_hub_theme_system/light/dark)`; si `isDynamicColorSupported` → `Res(settings_hub_dynamic_on/off)` |
| LANGUAGE_PRIVACY | Si `isLanguageSupported` → `Res(settings_language_system/es/en)`; `Res(settings_hub_share_without_location)` o `settings_hub_share_with_location` |
| ABOUT | `Text(versionName)` si no está vacío; si no, `SectionSummary.EMPTY` |

`isData` marca los resúmenes que son un dato (nombre de archivo, carpeta): el centro pasa `summaryMonospace = summary.isData` a `GeoNoteCamListRow`, que los dibuja con `GeoNoteCamTextStyles.dataSmall` (Plex Mono) como en el lienzo (A-10, contrato de la 019).

### 3.4 Centro

- Vertical: `LazyColumn` con `GeoNoteCamScreenHeader(title = stringResource(settings_hub_title), onBack = onNavigateBack, backContentDescription = stringResource(settings_back_navigation))`, `SettingsHeroCard`, y por cada `SettingsGroup`: `GeoNoteCamSectionLabel` + `GeoNoteCamListGroup` con una `GeoNoteCamListRow(title, summary = summary.resolve(), summaryMonospace = summary.isData, leading = GeoNoteCamIconTile(section.icon(), group.tileTint()), trailing = ListRowTrailing.Chevron, onClick)` por sección. Los resúmenes se derivan en `remember(uiState, cameraPreferences, generalState, versionName)` → RF-004 sin lógica extra.
- Horizontal (`BoxWithConstraints`, `maxWidth > maxHeight`): cabecera arriba; debajo `Row[Column(weight 0.4){SettingsHeroCard}, LazyColumn(weight 0.6){grupos}]` (RNF-003). Al cambiar de disposición la tarjeta sale de la lista, así que la posición de desplazamiento se reinicia; el caso límite de la spec solo exige conservar el centro (lo garantiza la pila de navegación).
- `SettingsHeroCard`: `WatermarkPreviewSection(config = effectiveWatermarkConfig, logoPath, aspectRatio = 9f / 4f, showHeader = false)` dentro de un `Box` (D-08); encima, arriba a la izquierda, `GeoNoteCamOverlayPill(onClick = onOpenProfiles, leadingIcon = Icons.Default.Layers, leadingIconTint = GeoNoteCamTheme.colors.accent, contentDescription = stringResource(settings_hub_profile_pill_desc, profileName)) { Text(profileName, maxLines = 1, overflow = Ellipsis); Icon(Icons.Default.KeyboardArrowDown, contentDescription = null) }` (mismo icono de capas que la píldora de contexto de la 020) y, abajo a la derecha, `GeoNoteCamPrimaryButton(text = stringResource(settings_hub_edit_watermark), onClick = onEditWatermark, leadingIcon = Icons.Default.Edit)` (RF-002, RF-005). `profileName` lo calcula el centro con `profileDisplayName(profiles.active)`.
- Toda apertura pasa por `viewModel.onSectionOpened(section)` (analítica) y después `onOpenSection(section)` (navegación).
- `versionName` se lee del `PackageManager` en el composable con `remember`, como hoy en Acerca de (D-04 de la 016).
- Mensajes (`userMessageRes`) con `SettingsUserMessageEffect` sobre un `SnackbarHost` propio del centro (RF-018).

### 3.5 Subpantallas

- `SettingsSectionScreen(section)`: `Column { GeoNoteCamScreenHeader(title = stringResource(section.titleRes()), eyebrow = stringResource(section.group.titleRes()), onBack = onNavigateBack, backContentDescription = stringResource(settings_section_back_navigation)); contenido }`: la etiqueta del grupo («MARCA DE AGUA») va en el `eyebrow` de la cabecera de la 019, sobre el título y a la derecha de «Atrás», en una sola fila de 44 dp, como en el lienzo (A-09; 019 RF-011). `BackHandler`: si el diálogo de restablecer está abierto lo cierra; si no, `onNavigateBack()`.
- Campos y Estilo, en este orden (A-17): vista previa fija `WatermarkPreviewSection(config, logoPath, aspectRatio = 9f / 4f, showHeader = false)` en vertical (en horizontal columna izquierda 0.4 a toda altura con proporción 3:4, como hoy); debajo `ProfileSelector(…, showManageMenu = false)` (píldoras; la activa con `leadingIcon = Icons.Default.Layers`; «Nuevo» con `ChipStyle.Dashed`); debajo la `LazyColumn` (RF-008, RF-012). Campos: la `LazyColumn` se compone con `items(FieldsItem.entries, key = { it.name })` sobre un enum privado `FieldsItem { VISIBLE, NOTE, EXTRA, ORDER, RESET }` → `VisibleFieldsSection(…, onReorder = { scope.launch { listState.animateScrollToItem(FieldsItem.ORDER.ordinal) } })` (`listState = rememberLazyListState()`, `scope = rememberCoroutineScope()`; A-15), `CustomNoteSection`, `ExtraFieldsSection`, `FieldOrderSection`, botón de restablecer (A-08) y `ResetConfirmDialog`. En horizontal la misma lista y el mismo `listState` ocupan la columna derecha, así que «Reordenar» funciona igual. Estilo: `WatermarkStyleSection`, `FormatAndPositionSection`, `WatermarkFormatSection`, `LogoSection` (si `isLogoFeatureEnabled`).
- Perfiles: `ProfilesSettingsSection` = `ProfileSelector(…, showManageMenu = true)` (píldoras con icono en la activa; «Nuevo» con `ChipStyle.Dashed`, siempre habilitada: abre el diálogo de nombre y, con el límite alcanzado, `onCreateProfile` responde con `settings_profile_limit_reached`, RF-018; menú «⋮» con renombrar y eliminar) + `GeoNoteCamSectionLabel(settings_profile_limit_info)` (RF-009).
- Contador: `CounterSettingsSection` = `CounterSection(photoCounter, onResetCounter)` + `GeoNoteCamListGroup` con una `GeoNoteCamListRow(title = settings_counter_file_name_title, summary = nombre del archivo o settings_hub_counter_by_date, summaryMonospace = fileNameSummary.isData, trailing = None)` y, si el contador está apagado, otra fila con `settings_counter_off_hint` (RF-010, RF-011). El nombre sale de `SettingsSummaries` (misma regla que el resumen).
- Captura/Disparo/Carpeta de guardado: `CaptureSettingsSection` (relación de aspecto, resolución, calidad JPEG, cuadrícula, nivel, temporizador: los controles de los grupos Captura y Calidad actuales salvo la carpeta, A-02), `ShutterSettingsSection` (los de Disparo) y `SavingSettingsSection` (el selector de carpeta del grupo Calidad actual) con `cameraSettingsViewModel::onPreferencesChange`.
- Apariencia/Idioma y privacidad/Acerca de: `AppearanceSettingsSection` (tema, colores del sistema si SDK ≥ 31), `LanguagePrivacySettingsSection` (idioma si `isLanguageSupported`, compartir sin ubicación) y `AboutSettingsSection` (versión, política, licencias) con los intents de `GeneralSettingsViewModel` (A-03).
- Las subpantallas que no son Campos ni Estilo ocupan todo el ancho en horizontal (RF-012).

### 3.6 Secciones legado sobre la 019 (RF-013, A-15)

- `VisibleFieldsSection` (gana `onReorder: (() -> Unit)? = null`): `GeoNoteCamSectionLabel(text = stringResource(settings_section_visible_fields), action = onReorder?.let { SectionLabelAction(text = stringResource(settings_field_order_action), onClick = it) })` (la acción de texto de la 019, RF-010 y A-15 de la 019: 12 sp · 700 en acento con área táctil de 48 dp; sin `onReorder` la etiqueta se dibuja sin acción) + `GeoNoteCamListGroup` con cinco `GeoNoteCamListRow(title, leading = GeoNoteCamIconTile(icono actual, tint = if (checked) IconTileTint.Accent else IconTileTint.Neutral), trailing = ListRowTrailing.Switch(checked, onCheckedChange))`, **sin `onClick`**: así la 019 hace `toggleable` toda la fila con un solo nodo accesible (RNF-001; 019 RF-004). El modo «interruptor con acción propia» de la fila de la 019 (fila «Nota» con «toca para editar» del lienzo) no se usa en esta spec (A-15). Mismos parámetros y callbacks.
- `ExtraFieldsSection` (misma firma: `config`, `isHeadingAvailable`, `onConfigChange`, `onProjectNameChange`, `onAuthorNameChange`): `GeoNoteCamSectionLabel(settings_section_extra_fields)` + `GeoNoteCamListGroup` con cinco `GeoNoteCamListRow` del mismo estilo que las visibles (sin `onClick`): Rumbo (`Icons.Default.Explore`; `trailing = Switch(checked = isHeadingEnabled && isHeadingAvailable, onCheckedChange, enabled = isHeadingAvailable)`, `enabled = isHeadingAvailable`, `summary = settings_field_heading_unavailable` cuando no hay brújula), Precisión GPS (`GpsFixed`), Proyecto (`Work`), Autor (`Person`) y Contador de fotos (`Tag`, `summary = settings_field_counter_subtitle`). Los `OutlinedTextField` de proyecto y autor siguen apareciendo bajo su fila, dentro del grupo (con relleno de 12 dp), cuando el campo está activo, como hoy, con los tokens del tema (A-18, ver abajo). `LogoSection` (mismo archivo) no cambia.
- `CustomNoteSection`: etiqueta + `GeoNoteCamListGroup` que contiene el `OutlinedTextField` actual (placeholder, contador `%1$d / %2$d`, 3 líneas).
- `FormatAndPositionSection`: etiqueta + `GeoNoteCamListGroup` con el `ExposedDropdownMenuBox` actual.
- **Controles de la plataforma que se conservan (A-18, como la 020 A-13):** la 019 deja fuera de su catálogo los campos de texto, los menús desplegables y los botones de texto de los diálogos. En esta spec siguen siendo los de Material 3 con los tokens del tema: cada `OutlinedTextField` (nota, proyecto, autor, nombre de perfil en los diálogos de `ProfileSelector`, campo del `ExposedDropdownMenuBox` de posición) con `shape = GeoNoteCamShapeTokens.button` y `colors = OutlinedTextFieldDefaults.colors(focusedBorderColor = GeoNoteCamTheme.colors.accent, unfocusedBorderColor = MaterialTheme.colorScheme.outline)`, y los `TextButton` de los diálogos de crear/renombrar perfil tal como están (texto en acento). Las secciones sin cambios de Estilo (`WatermarkFormatSection`, `LogoSection`) conservan sus desplegables y botones de texto bajo la misma excepción. Cuando la 019 ofrezca controles propios, se sustituyen en una spec posterior.

### 3.7 Textos nuevos (ES / EN)

| Clave | Español | English |
|-------|---------|---------|
| `settings_hub_title` (nueva; `settings_title` se deja como está, D-11) | Ajustes | Settings |
| `settings_back_navigation` (modificada: hoy «Volver»; solo la usa la cabecera de Ajustes) | Volver a la cámara | Back to camera |
| `settings_hub_group_watermark` | Marca de agua | Watermark |
| `settings_hub_group_camera` | Cámara | Camera |
| `settings_hub_group_general` | General | General |
| `settings_hub_row_fields` | Campos | Fields |
| `settings_hub_row_style` | Estilo | Style |
| `settings_hub_row_profiles` | Perfiles | Profiles |
| `settings_hub_row_counter` | Contador y nombre de archivo | Counter and file name |
| `settings_hub_row_saving` | Carpeta de guardado | Save folder |
| `settings_hub_row_language_privacy` | Idioma y privacidad | Language and privacy |
| `settings_hub_edit_watermark` | Editar marca | Edit watermark |
| `settings_hub_profile_pill_desc` | Perfil de marca: %1$s. Toca para cambiar | Watermark profile: %1$s. Tap to change |
| `settings_hub_summary_separator` | " · " | " · " |
| `settings_hub_fields_none` | Ningún campo activo | No active fields |
| `settings_hub_size_small` / `_medium` / `_large` / `_xl` | Pequeña / Mediana / Grande / Muy grande | Small / Medium / Large / Extra large |
| `settings_hub_background_opacity` | Fondo al %1$d %% | Background at %1$d %% |
| `settings_hub_counter_off` | Contador apagado | Counter off |
| `settings_hub_counter_by_date` | Nombre por fecha y hora | Named by date and time |
| `settings_hub_grid_none` | Sin cuadrícula | No grid |
| `settings_hub_level_on` / `_off` | Nivel activado / Nivel apagado | Level on / Level off |
| `settings_hub_timer_3` / `_10` / `_off` | Temporizador 3 s / Temporizador 10 s / Temporizador apagado | Timer 3 s / Timer 10 s / Timer off |
| `settings_hub_level_timer_off` | Nivel y temporizador apagados | Level and timer off |
| `settings_hub_shutter_volume` / `_sound` / `_haptics` / `_mirror` | Botones de volumen / Sonido / Vibración / Selfies espejadas | Volume buttons / Sound / Vibration / Mirrored selfies |
| `settings_hub_shutter_none` | Sin ayudas de disparo activas | No shooting aids on |
| `settings_hub_theme_system` / `_light` / `_dark` | Tema del sistema / Tema claro / Tema oscuro | System theme / Light theme / Dark theme |
| `settings_hub_dynamic_on` / `_off` | Colores del sistema activados / apagados | System colors on / off |
| `settings_hub_share_without_location` / `_with_location` | Compartir sin ubicación / Compartir con ubicación | Share without location / Share with location |
| `settings_counter_file_name_title` | Nombre del próximo archivo | Next file name |
| `settings_counter_off_hint` | Activa «Contador de fotos» en Campos › Campos adicionales | Turn on “Photo counter” in Fields › Additional fields |
| `settings_profile_new_chip` | Nuevo | New |
| `settings_section_back_navigation` | Volver a Ajustes | Back to Settings |
| `settings_field_order_action` | Reordenar | Reorder |

Se retiran `settings_tab_fields`, `settings_tab_style`, `settings_tab_camera` y `settings_tab_general` (solo del módulo de la feature). Los nombres de valores (plantillas, relación, cuadrícula, idioma, perfiles, resolución, JPEG) reutilizan las claves existentes. Los títulos Captura, Disparo, Apariencia y Acerca de reutilizan `settings_section_capture`, `settings_section_shutter`, `settings_section_appearance` y `settings_section_about`; `settings_section_quality` («Calidad») deja de usarse en pantalla y se conserva (sin coste) por si la 022 o una spec posterior la reutiliza. `settings_title` y sus copias en `app` quedan intactas (§2).

## 4. Trazabilidad

| Requisito | Componentes que lo implementan | Prueba que lo demuestra |
|-----------|--------------------------------|-------------------------|
| RF-001 | `SettingsSection`, `SettingsHubScreen` (cabecera `settings_hub_title`), `GeoNoteCamNavHost` (cámara → `SettingsGraphRoute`) | `SettingsSectionTest.sections_areGroupedInOrder` + comprobación en dispositivo |
| RF-002 | `SettingsHeroCard` (píldora con `Layers` + flecha, botón con `Edit`), `WatermarkPreviewSection(showHeader = false)`, `profileDisplayName` | `SettingsViewModelHubTest.activeProfileConfig_feedsHero` + dispositivo |
| RF-003 | `SettingsSummaries`, `WatermarkConfig.isFieldEnabled`, `SectionSummary.resolve()`, `summaryMonospace = isData` | `SettingsSummariesTest` (un caso por fila del Esquema del escenario) |
| RF-004 | `SettingsHubScreen` (`remember` sobre los tres estados), ViewModels compartidos por el grafo | `SettingsViewModelHubTest.profileSwitch_updatesStateForHub` + dispositivo |
| RF-005 | `SettingsSectionScreen` (cabecera con `eyebrow`), `SettingsHeroCard`, `Capture/Shutter/SavingSettingsSection`, `Appearance/LanguagePrivacy/AboutSettingsSection` | `SettingsSectionTest.everySection_hasTitleAndGroup` + dispositivo (escenarios de Captura, JPEG «Máxima» y «Editar marca») |
| RF-006 | `SettingsSectionScreen.BackHandler`, `GeoNoteCamNavHost` (`navigateUpSafely`) | Dispositivo |
| RF-007 | `GeoNoteCamNavHost` (centro → `navigateUpSafely`) | Dispositivo |
| RF-008 | `SettingsSectionScreen` (vista previa y `ProfileSelector(showManageMenu = false)` fuera de la `LazyColumn`, en ese orden) | `SettingsSectionTest.onlyFieldsAndStyle_showPreview` + dispositivo |
| RF-009 | `ProfilesSettingsSection`, `ProfileSelector(showManageMenu = true)` (píldora «Nuevo» siempre habilitada) | `SettingsViewModelProfilesTest` (existente: crear, cambiar, límite) + dispositivo |
| RF-010 | `CounterSettingsSection` (fila en `summaryMonospace`), `SettingsSummaries.counter`, `PhotoFileNamer` | `SettingsSummariesTest.counter_withProject_namesNextPhoto`, `PhotoFileNamerTest` (movido) |
| RF-011 | `CounterSettingsSection` (fila de aviso), `SettingsSummaries.counter` | `SettingsSummariesTest.counter_off_explainsDateName` + dispositivo |
| RF-012 | `SettingsHubScreen`, `SettingsSectionScreen` (`BoxWithConstraints`) | Dispositivo (moto g84 y Galaxy S24 Ultra en horizontal) |
| RF-013 | `VisibleFieldsSection` (con `SectionLabelAction` «Reordenar» → `onReorder`), `ExtraFieldsSection`, `CustomNoteSection`, `FormatAndPositionSection` sobre la 019; `SettingsSectionScreen` (desplazamiento a `FieldsItem.ORDER`) | `SettingsViewModelTest` (existente: toggles persisten) + dispositivo (Coordenadas, Proyecto, Rumbo sin brújula, «Reordenar» desplaza hasta «Orden de los campos») |
| RF-014 | `SettingsSectionRoute` como destino de la pila | Dispositivo (girar en Apariencia) |
| RF-015 | `SettingsAnalytics.trackSettingsSectionOpened`, `SettingsViewModel.onSectionOpened` | `SettingsViewModelHubTest.sectionOpened_isTracked`, `…noTabEventIsEmitted` |
| RF-016 | `SettingsViewModel.init` + ViewModel con ámbito de grafo | `SettingsViewModelHubTest.screenView_isTrackedOncePerInstance` + dispositivo |
| RF-017 | `SettingsSection.fromKey`, `GeoNoteCamNavHost` | `SettingsSectionTest.fromKey_unknownFallsBackToFields`, `GeoNoteCamRoutesTest.settingsSectionRoute_keepsKey` |
| RF-018 | `SettingsUserMessageEffect` en centro y subpantallas; `ProfileSelector` («Nuevo» habilitada) + `SettingsViewModel.onCreateProfile` | `SettingsViewModelProfilesTest.limitReached_disablesCreationAndShowsMessage` (existente) + dispositivo |
| RF-019 | `GeoNoteCamNavHost` (`launchSingleTop`) | Dispositivo |
| RNF-001 | Filas de 56 dp y píldoras de la 019; filas con interruptor sin `onClick` (un nodo `toggleable`); `contentDescription` de la píldora; `backContentDescription` en las cabeceras | Dispositivo con TalkBack |
| RNF-002 | `SettingsSummaries` puro; `LazyColumn` en subpantallas; `rememberLogoBitmap` | `SettingsSummariesTest` (sin dependencias de Android) |
| RNF-003 | Proporción 9:4 (D-08) y pesos 0.4/0.6 | Dispositivo |
| RNF-004 | Sin cambios de esquema | Suite existente de `:core:datastore` |
| RNF-005 | Tablas de textos ES/EN | Comprobación de claves ES = EN en la tarea de cierre |

## 5. Contratos

```kotlin
// app — com.oqaris.geonotecam.navigation (GeoNoteCamRoutes.kt)
@Serializable data object SettingsGraphRoute                       // grafo anidado de Ajustes; destino inicial SettingsHubRoute
@Serializable data object SettingsHubRoute                         // centro
@Serializable data class SettingsSectionRoute(val section: String) // clave de SettingsSection (fields, style, …)
// Se retira: SettingsRoute(tab)

// :core:model — WatermarkConfig.kt (modificado, D-10)
data class WatermarkConfig(/* sin cambios */) {
    fun isFieldEnabled(field: WatermarkField): Boolean             // interruptor del campo; HEADING no consulta la brújula
}
// :core:model — watermark/WatermarkTextBuilder.kt (modificado): buildContent usa config.isFieldEnabled(field); misma salida

// feature:settings:presentation — SettingsSection.kt
enum class SettingsGroup { WATERMARK, CAMERA, GENERAL }
enum class SettingsSection(val key: String, val group: SettingsGroup) {
    FIELDS, STYLE, PROFILES, COUNTER, CAPTURE, SHUTTER, SAVING, APPEARANCE, LANGUAGE_PRIVACY, ABOUT;
    val showsWatermarkPreview: Boolean
    companion object { fun fromKey(key: String?): SettingsSection }   // desconocida → FIELDS
}

// hub/SettingsSummaries.kt (Kotlin puro, sin Android)
sealed interface SummaryPart {
    data class Res(val id: Int) : SummaryPart
    data class ResArgs(val id: Int, val args: List<Any>) : SummaryPart
    data class Text(val text: String) : SummaryPart
}
data class SectionSummary(val parts: List<SummaryPart>, val isData: Boolean = false) {
    companion object { val EMPTY: SectionSummary }
}
object SettingsSummaries {
    fun fields(config: WatermarkConfig, isHeadingAvailable: Boolean): SectionSummary
    fun style(config: WatermarkConfig): SectionSummary
    fun profiles(profiles: WatermarkProfiles, limit: Int): SectionSummary
    fun counter(config: WatermarkConfig, photoCounter: Int): SectionSummary
    fun capture(preferences: CameraPreferences): SectionSummary
    fun shutter(preferences: CameraPreferences): SectionSummary
    fun saving(preferences: CameraPreferences): SectionSummary
    fun appearance(preferences: AppPreferences, isDynamicColorSupported: Boolean): SectionSummary
    fun languagePrivacy(preferences: AppPreferences, language: AppLanguage, isLanguageSupported: Boolean): SectionSummary
    fun about(versionName: String): SectionSummary
    fun all(
        settings: SettingsUiState, camera: CameraPreferences, general: GeneralSettingsUiState,
        versionName: String, isDynamicColorSupported: Boolean,
    ): Map<SettingsSection, SectionSummary>
}

// hub/SettingsSectionResources.kt
@StringRes fun SettingsSection.titleRes(): Int
@StringRes fun SettingsGroup.titleRes(): Int
fun SettingsSection.icon(): ImageVector                            // TextFields, Palette, Layers, Tag, Crop, PhotoCamera, Folder, LightMode, Language, Info
fun SettingsGroup.tileTint(): IconTileTint
@Composable fun SectionSummary.resolve(): String                   // une las partes con settings_hub_summary_separator

// hub/SettingsHubScreen.kt y hub/SettingsHeroCard.kt
@Composable fun SettingsHubScreen(
    onNavigateBack: () -> Unit,
    onOpenSection: (SettingsSection) -> Unit,
    viewModel: SettingsViewModel,
    cameraSettingsViewModel: CameraSettingsViewModel,
    generalSettingsViewModel: GeneralSettingsViewModel,
    modifier: Modifier = Modifier,
)
@Composable fun SettingsHeroCard(
    config: WatermarkConfig, logoPath: String?, profileName: String,
    onOpenProfiles: () -> Unit, onEditWatermark: () -> Unit, modifier: Modifier = Modifier,
)

// section/SettingsSectionScreen.kt
@Composable fun SettingsSectionScreen(
    section: SettingsSection,
    onNavigateBack: () -> Unit,
    viewModel: SettingsViewModel,
    cameraSettingsViewModel: CameraSettingsViewModel,
    generalSettingsViewModel: GeneralSettingsViewModel,
    modifier: Modifier = Modifier,
)
@Composable fun ProfilesSettingsSection(profiles: WatermarkProfiles, limit: Int, canCreate: Boolean, canDelete: Boolean,
    onSelect: (String) -> Unit, onCreate: (String) -> Unit, onRename: (String, String) -> Unit, onDelete: (String) -> Unit,
    modifier: Modifier = Modifier)
@Composable fun CounterSettingsSection(photoCounter: Int, fileNameSummary: SectionSummary, isCounterEnabled: Boolean,
    onResetCounter: () -> Unit, modifier: Modifier = Modifier)

// components/ProfileSelector.kt (modificado: firma + showManageMenu; helper compartido)
@Composable fun ProfileSelector(profiles: WatermarkProfiles, limit: Int, canCreate: Boolean, canDelete: Boolean,
    onSelect: (String) -> Unit, onCreate: (String) -> Unit, onRename: (String, String) -> Unit, onDelete: (String) -> Unit,
    modifier: Modifier = Modifier, showManageMenu: Boolean = true)   // false en Campos/Estilo (A-17); «Nuevo» siempre habilitada
@Composable internal fun profileDisplayName(profile: WatermarkProfile): String   // antes displayName privado (D-10)

// components divididos (mismos controles que hoy)
@Composable fun CaptureSettingsSection(preferences: CameraPreferences, onChange: ((CameraPreferences) -> CameraPreferences) -> Unit, modifier: Modifier = Modifier)   // relación, resolución, JPEG, cuadrícula, nivel, temporizador
@Composable fun ShutterSettingsSection(preferences: CameraPreferences, onChange: ((CameraPreferences) -> CameraPreferences) -> Unit, modifier: Modifier = Modifier)
@Composable fun SavingSettingsSection(preferences: CameraPreferences, onChange: ((CameraPreferences) -> CameraPreferences) -> Unit, modifier: Modifier = Modifier)    // carpeta de guardado
@Composable fun AppearanceSettingsSection(uiState: GeneralSettingsUiState, onThemeChange: (ThemeMode) -> Unit, onDynamicColorChange: (Boolean) -> Unit, modifier: Modifier = Modifier)
@Composable fun LanguagePrivacySettingsSection(uiState: GeneralSettingsUiState, onLanguageChange: (AppLanguage) -> Unit, onShareWithoutLocationChange: (Boolean) -> Unit, modifier: Modifier = Modifier)
@Composable fun AboutSettingsSection(modifier: Modifier = Modifier)
@Composable fun VisibleFieldsSection(watermarkConfig: WatermarkConfig, onToggleDateTime: (Boolean) -> Unit, onToggleLocation: (Boolean) -> Unit,
    onToggleCoordinates: (Boolean) -> Unit, onToggleAltitude: (Boolean) -> Unit, onToggleNote: (Boolean) -> Unit,
    modifier: Modifier = Modifier, onReorder: (() -> Unit)? = null)   // onReorder → SectionLabelAction «Reordenar» en la etiqueta (A-15)
@Composable fun WatermarkPreviewSection(config: WatermarkConfig, logoPath: String?, modifier: Modifier = Modifier,
    aspectRatio: Float = 3f / 4f, showHeader: Boolean = true)
@Composable fun SettingsUserMessageEffect(messageRes: Int?, snackbarHostState: SnackbarHostState, onShown: () -> Unit)

// SettingsViewModel (cambios)
fun onSectionOpened(section: SettingsSection)                      // registra settings_section_opened; sustituye a onTabSelected
// SettingsUiState: se retira selectedTab

// telemetry/SettingsAnalytics.kt
fun AnalyticsTracker.trackSettingsSectionOpened(section: String)   // evento settings_section_opened { section }
// Se retira: trackSettingsTabSelected (evento settings_tab_selected)

// :core:model — naming/PhotoFileNamer.kt (movido, misma API)
object PhotoFileNamer {
    const val MAX_PROJECT_SLUG_LENGTH: Int
    fun fileName(timestamp: Instant, sequence: Int?, projectName: String?, zoneId: ZoneId = ZoneId.systemDefault()): String
    fun slug(text: String): String
}
```

Componentes de la 019 usados (parámetros tal como los fija su contrato, plan 019 §5): `GeoNoteCamListGroup(modifier, content)`, `GeoNoteCamListRow(title, modifier, summary, summaryMonospace, leading, trailing = ListRowTrailing.Chevron | Switch(checked, onCheckedChange, enabled) | None, onClick, enabled)`, `GeoNoteCamIconTile(icon, tint = IconTileTint.Accent | Info | Success | Neutral)`, `GeoNoteCamSectionLabel(text, modifier, action = SectionLabelAction(text, onClick, enabled))`, `GeoNoteCamScreenHeader(title, modifier, onBack, backContentDescription, backIcon, eyebrow, actions)`, `GeoNoteCamOverlayPill(onClick, modifier, leadingIcon, leadingIconTint, contentDescription, enabled, content)`, `GeoNoteCamPrimaryButton(text, onClick, modifier, enabled, leadingIcon)`, `GeoNoteCamChip(text, selected, onClick, modifier, leadingIcon, onOverlay, enabled, contentDescription, style = ChipStyle.Outlined | Filled | Dashed)`, `WatermarkPreviewCard(modifier, aspectRatio, content)`, `GeoNoteCamSwitchRow`, `GeoNoteCamSegmented` (misma API).

## 6. Modelo de datos

Sin cambios de esquema ni de persistencia: el centro y las subpantallas leen y escriben las mismas preferencias de las especificaciones 011, 015, 016 y 017 (RNF-004). `SettingsSectionRoute.section` solo vive en el estado de navegación.

## 7. Decisiones

### D-01: Grafo anidado con ViewModels compartidos
- **Elegido:** `SettingsGraphRoute` con `SettingsHubRoute` y `SettingsSectionRoute`; ViewModels resueltos con `koinViewModel(viewModelStoreOwner = entrada del grafo)`.
- **Descartado:** (a) un solo destino con navegación interna por estado (sin rutas tipadas, el botón «Atrás» y la restauración al girar habría que hacerlos a mano); (b) un ViewModel por destino (un `screen_view` y una recolección de flujos por subpantalla, y la nota en edición se perdería al cambiar de pantalla).
- **Motivo:** rutas tipadas como pide el rediseño, RF-014 y RF-016 sin código propio, y el «debounce» de la nota intacto.

### D-02: Clave de texto en la ruta de sección
- **Elegido:** `SettingsSectionRoute(section: String)` con `SettingsSection.key` y `fromKey` con respaldo a `FIELDS`.
- **Descartado:** el enum como argumento de la ruta: acopla el módulo `app` al tipo de la feature en la serialización y deja la restauración de una clave retirada en manos del serializador.
- **Motivo:** la clave coincide con el nombre analítico (RF-015), se serializa igual en R8 y RF-017 queda explícito y probado.

### D-03: Resúmenes como partes con ids de recurso
- **Elegido:** `SettingsSummaries` devuelve `SummaryPart` (recurso, recurso con argumentos o texto) y Compose resuelve y une; la marca `isData` del `SectionSummary` decide la tipografía de datos.
- **Descartado:** calcular cadenas finales en el composable (no se puede probar en JVM) o en el ViewModel con `Context` (viola el aislamiento de presentación y complica las pruebas).
- **Motivo:** RF-003 se prueba con fakes puros (`R.string` son enteros) y el separador es un recurso (P5).

### D-04: `PhotoFileNamer` pasa a `:core:model`
- **Elegido:** mover el objeto y su prueba a `core/model/.../naming/` sin cambiar la API; `:core:storage` lo importa de ahí.
- **Descartado:** duplicar la regla en presentación (dos fuentes de verdad) o depender de `:core:storage` desde `:feature:settings:presentation` (la UI dependería de un módulo adaptador, P1).
- **Motivo:** A-05 exige la misma regla que el guardado; `:core:model` es JVM puro y la regla solo usa `java.text` y `java.time`.

### D-05: Sin ViewModel nuevo para el centro
- **Elegido:** `SettingsViewModel` registra la sección abierta y los resúmenes se derivan en la pantalla con `remember` a partir de los tres estados.
- **Descartado:** `SettingsHubViewModel` que combine los tres flujos: repetiría nueve dependencias y la lógica de recolección, y se parecería a un caso de uso pasamanos (P10).
- **Motivo:** el centro no tiene estado propio más allá de lo derivado; menos código y la misma cobertura de pruebas.

### D-06: Secciones de Cámara y General divididas por grupo
- **Elegido:** un composable por grupo (`Capture/Shutter/SavingSettingsSection`, `Appearance/LanguagePrivacy/AboutSettingsSection`) extraído de los actuales, con los mismos controles; la resolución y la calidad JPEG del grupo Calidad actual pasan a `CaptureSettingsSection` y la carpeta a `SavingSettingsSection` (A-02); `CameraSettingsSection` y `GeneralSettingsSection` se retiran con las pestañas.
- **Descartado:** mantener el composable de tres grupos y ocultar los que no tocan (código condicional y encabezados sobrantes); una fila «Guardado y calidad» que agrupara resolución, JPEG y carpeta (título ajeno al lienzo y resumen que mezcla dato y texto).
- **Motivo:** cada subpantalla muestra solo su grupo (RF-005), el idioma cambia de Apariencia a Idioma y privacidad (A-03) y la fila «Carpeta de guardado» queda como en el lienzo, sin tocar los ViewModels.

### D-07: Secciones legado de Campos reescritas sobre la 019
- **Elegido:** `VisibleFieldsSection`, `ExtraFieldsSection`, `CustomNoteSection` y `FormatAndPositionSection` sobre `GeoNoteCamListGroup`/`GeoNoteCamListRow`/`GeoNoteCamIconTile`, mismos parámetros (más `onReorder` opcional en `VisibleFieldsSection`); las filas con interruptor no llevan `onClick` (un solo nodo accesible). Las dos listas de campos (visibles y adicionales) usan la misma fila de 56 dp con baldosa tintada por estado. «Reordenar» es la `SectionLabelAction` de la etiqueta «Campos visibles» (pieza que la 019 creó para esta spec, 019 A-15 y D-13) y desplaza la lista hasta `FieldOrderSection`, que se conserva.
- **Descartado:** dejarlas con `OutlinedCard` y `Switch` de Material 3 (la subpantalla Campos mezclaría dos lenguajes visuales, contra la dirección «controles propios»); reescribir solo las visibles y dejar las adicionales con `GeoNoteCamSwitchRow` (filas de 64 dp con baldosa siempre neutra conviviendo con filas de 56 dp con tinte por estado: la misma mezcla que se quiere evitar); fundir las dos listas en una sola de nueve filas como dibuja el lienzo (cambiaría la estructura de la 015: campos de texto bajo su fila, texto de ayuda del contador; A-15); dibujar «Reordenar» con un `TextButton` de la plataforma o a mano (justo lo que la 019 evita con `SectionLabelAction`) o no mostrarla (dejaría sin consumidor una pieza que la 019 construye y prueba para esta spec); la fila «Nota» con «toca para editar» del lienzo (modo `Switch` + `onClick` de la 019: dos nodos accesibles, contra RNF-001, y la nota ya se edita en `CustomNoteSection`).
- **Motivo:** RF-013 y coherencia con el lienzo `AjustesACampos.dc.html`; el comportamiento no cambia.

### D-08: Vista previa 9:4 en vertical
- **Elegido:** `WatermarkPreviewSection(aspectRatio = 9f / 4f, showHeader = false)` en la tarjeta del centro y en Campos/Estilo en vertical (≈ 2,25:1: 159 dp de alto con 358 dp de ancho; el lienzo dibuja 160 dp en el centro y 150 dp en Campos); 3:4 a toda altura en la columna izquierda en horizontal.
- **Descartado:** 16:9 (201 dp de alto con 358 dp: un 25 % más que el lienzo, empuja los grupos hacia abajo); un alto fijo de 160/150 dp (en tabletas y en apaisado produce una banda desproporcionada y la vista previa recortaría la marca); conservar el 3:4 con tope de 220 dp en vertical (no cabe en la tarjeta del lienzo ni deja sitio a la píldora y al botón).
- **Motivo:** A-14 y RNF-003; la vista previa sigue usando la misma spec de layout que el motor, y la marca con plantilla Banda cabe porque la banda se dibuja a lo ancho.

### D-09: Analítica solo al abrir desde el centro
- **Elegido:** `settings_section_opened` se registra en `SettingsViewModel.onSectionOpened`, llamado por el centro antes de navegar (fila, píldora o «Editar marca»).
- **Descartado:** registrarlo en el destino de la subpantalla (se repetiría al girar o al restaurar la pila).
- **Motivo:** RF-015 mide intención del usuario, no recomposiciones.

### D-10: Una sola regla para «campo activo» y para el nombre del perfil
- **Elegido:** `WatermarkConfig.isFieldEnabled(field)` en `:core:model`, usado por `WatermarkTextBuilder.buildContent` (en lugar de leer cada `is*Enabled` en su rama) y por `SettingsSummaries.fields` (la brújula se aplica en presentación con `isHeadingAvailable`); `profileDisplayName(profile)` pasa de privado a `internal` en `ProfileSelector.kt` y lo comparten las píldoras y la tarjeta; el lado puro (`SettingsSummaries.profiles`) aplica la misma regla con `hasCustomName` → `profile_default_name`.
- **Descartado:** repetir en `SettingsSummaries` el `when` campo → interruptor que ya tiene el motor (dos fuentes de verdad para «qué campo está activo»); reimplementar `displayName` en la tarjeta.
- **Motivo:** P1 (regla de dominio en `:core:model`) y la misma razón que D-04: una sola fuente; `WatermarkTextBuilderTest` demuestra que la salida del motor no cambia.

### D-11: Clave nueva `settings_hub_title` para la cabecera «Ajustes»
- **Elegido:** añadir `settings_hub_title` («Ajustes» / «Settings») en el módulo de la feature y dejar `settings_title` tal cual (feature y copias de `app`).
- **Descartado:** cambiar el valor de `settings_title` en la feature: el módulo `app` conserva copias de esa clave (`main`, `values-en` y `prod` dentro del submódulo de branding) con «Ajustes de Marca de Agua», que prevalecen en la fusión de recursos de AGP; la cabecera seguiría diciendo lo de hoy y arreglar la copia `prod` exigiría un commit en el submódulo.
- **Motivo:** RF-001 («Ajustes») se cumple sin tocar `app/` ni el submódulo; la limpieza de las copias heredadas queda como tarea aparte (§2).

## 8. Riesgos

| Riesgo | Impacto | Mitigación |
|--------|---------|------------|
| `getBackStackEntry<SettingsGraphRoute>()` lanza si se invoca fuera del grafo o antes de que exista la entrada | Cierre inesperado al abrir Ajustes | Se obtiene solo dentro de los destinos del grafo con `remember(backStackEntry)`; comprobación en dispositivo (cámara → centro → sección → atrás) en la última fase |
| `koinViewModel(viewModelStoreOwner = …)` cambia de firma en una versión futura de Koin | No compila | Se fija Koin 4.0.0 del catálogo; alternativa documentada: `viewModel(viewModelStoreOwner, factory = koinViewModelFactory)` |
| `settings_title` está duplicada en `app` (incluido el submódulo de branding) y prevalecería sobre un cambio en la feature | La cabecera seguiría diciendo «Ajustes de Marca de Agua» (RF-001 incumplido en el dispositivo) | Clave nueva `settings_hub_title` (D-11); T24 comprueba la cabecera «Ajustes» en el dispositivo |
| `GeoNoteCamRoutesTest.settingsRoute_defaultsToFirstTab` deja de compilar al retirar `SettingsRoute` | El source set de pruebas de `:app` (cinco clases) no compila y la fase 3 no cierra en verde | T17 borra ese caso en la misma tarea y cierra con `:app:testDevGmsDebugUnitTest`; T22 escribe `settingsSectionRoute_keepsKey` y `settingsHubRoute_isObject` |
| Mover `PhotoFileNamer` rompe imports en `:core:storage` o su prueba | `:core:storage` no compila | Tarea atómica que mueve objeto y prueba y compila ambos módulos antes de seguir |
| `WatermarkConfig.isFieldEnabled` cambia sin querer qué líneas dibuja el motor | Marca distinta en las fotos | El predicado solo sustituye la lectura del interruptor en cada rama (las condiciones de datos, proyecto no vacío, etc. se quedan); `WatermarkTextBuilderTest` y `WatermarkContentTest` existentes pasan sin cambios (T27) |
| Pruebas al final (A-11): una regresión en resúmenes o rutas pasa inadvertida durante la implementación | Retrabajo en la última fase | Cada tarea compila y pasa ktlint; la suite existente de ViewModels sigue vigente; la última fase cubre todos los escenarios de la spec |
| `SettingsViewModelProfilesTest.tabSelection_isTrackedAndStored` deja de compilar al retirar `onTabSelected` | `testDebugUnitTest` en rojo | La tarea que retira las pestañas (T25) borra ese caso; su sustituto (`sectionOpened_isTracked`) se escribe en la última fase |
| Nombres de perfil o nota muy largos desbordan la fila | Texto cortado sin pista | Una línea con puntos suspensivos (contrato de `GeoNoteCamListRow`); el valor completo se ve en la subpantalla |
| Dos columnas en teléfonos apaisados bajos (≈ 360 dp de alto) | Vista previa diminuta | Proporción 3:4 a toda altura con `matchHeightConstraintsFirst` y grupos desplazables; validado en moto g84 y Galaxy S24 Ultra |
| La subpantalla «Carpeta de guardado» queda con un solo control (A-02) | Pantalla escasa | Es lo que dibuja el lienzo; el selector conserva su texto de ayuda; si el propietario lo rechaza en la puerta 1, la alternativa («Guardado y calidad») está descrita en A-02 y solo cambia D-06 y dos filas de la tabla de resúmenes |

## 9. Estrategia de pruebas

Por decisión del propietario (A-11) las pruebas unitarias se escriben en la última fase «Pruebas y cierre»; hasta entonces cada tarea cierra con la compilación del módulo y `./gradlew ktlintCheck`.

- **Unitarias (JVM, última fase):**
  - `SettingsSummariesTest` (`./gradlew :feature:settings:presentation:testDebugUnitTest`): un caso por fila del Esquema del escenario de RF-003 (`style_classicMediumHalf`, `fields_followOrder`, `fields_none`, `profiles_namesAndLimit`, `counter_withProject_namesNextPhoto`, `counter_off_explainsDateName`, `capture_bothOff`, `capture_levelOnTimer3s`, `shutter_activeAids`, `shutter_none`, `saving_folderOnlyIsData`, `appearance_omitsDynamicWhenUnsupported`, `languagePrivacy_omitsLanguageWhenUnsupported`, `about_emptyVersionIsEmpty`) y los casos límite (rumbo sin brújula, proyecto vacío, contador 999, perfil sin nombre).
  - `SettingsViewModelHubTest`: `sectionOpened_isTracked` (RF-015), `sectionOpened_noTabEventIsEmitted`, `screenView_isTrackedOncePerInstance` (RF-016), `profileSwitch_updatesStateForHub` (RF-004), `activeProfileConfig_feedsHero` (RF-002).
  - `SettingsSectionTest`: `fromKey_knownKeys_roundTrip`, `fromKey_unknownFallsBackToFields` (RF-017), `sections_areGroupedInOrder` (RF-001), `everySection_hasTitleAndGroup` (RF-005), `onlyFieldsAndStyle_showPreview` (RF-008).
  - `GeoNoteCamRoutesTest` (`./gradlew :app:testDevGmsDebugUnitTest`): `settingsSectionRoute_keepsKey`, `settingsHubRoute_isObject` (sustituyen a `settingsRoute_defaultsToFirstTab`, borrado en T17).
  - `PhotoFileNamerTest` movido a `:core:model` (`./gradlew :core:model:test`), sin cambios de casos; `WatermarkTextBuilderTest` y `WatermarkContentTest` existentes siguen en verde tras D-10.
  - Suite existente: `SettingsViewModelTest`, `SettingsViewModelStyleTest`, `SettingsViewModelProfilesTest` (sin el caso de pestañas), `CameraSettingsViewModelTest`, `GeneralSettingsViewModelTest`, `CameraKoinGraphTest`.
- **Integración (dispositivo, última fase):** moto g84 y Galaxy S24 Ultra, vertical y horizontal: RF-001, RF-002, RF-004 a RF-009, RF-011 a RF-014, RF-018, RF-019 y RNF-001 (TalkBack), RNF-003; resultado anotado en `docs/plan-2.0/implementation-notes.md`.
- **De extremo a extremo:** no aplica (F-43, sin pruebas de UI instrumentadas).
- **Cierre:** `./gradlew testDebugUnitTest ktlintCheck lintDebug assembleDevGmsDebug assembleDevHmsDebug` y `python .agents/skills/sdd-workflow/scripts/validate.py --feature 021`.

## 10. Cumplimiento de la constitución

| Principio | Cómo lo cumple este plan |
|-----------|--------------------------|
| P1 | `SettingsSummaries`, `PhotoFileNamer` y `WatermarkConfig.isFieldEnabled` son Kotlin puro; la presentación sigue dependiendo solo de `:core:model`, `:core:common`, `:core:designsystem` y `:feature:settings:domain`; las rutas viven en `app` y las pantallas reciben callbacks |
| P2 | Spec, plan y tareas aprobados antes de tocar código; el alcance excluye el contenido de las secciones (015/016/017) |
| P3 | **Excepción del propietario para esta spec (A-11):** las pruebas existen (resúmenes, ViewModel, secciones, rutas) pero se escriben en la última fase; cada tarea de implementación cierra con compilación y ktlint, y ninguna tarea de la última fase se marca sin `testDebugUnitTest` en verde |
| P4 | Sin I/O nuevo; los resúmenes son puros en el hilo principal (< 1 ms); el logo se decodifica submuestreado con `rememberLogoBitmap`; los fallos de persistencia siguen pasando por `CrashReporter` en los ViewModels existentes |
| P5 | Todos los textos nuevos en `values/` y `values-en/` (tabla 3.7), incluido el separador; las descripciones accesibles de «Atrás» llegan por recurso; las excepciones existentes (`relativePath`, `CoordinateFormat.name`) se mantienen |
| P6 | Los tres ViewModels siguen declarados con `viewModelOf`; el ámbito del grafo se resuelve con `koinViewModel(viewModelStoreOwner)` sin anotaciones |
| P7 | Navegación sin recrear la Activity; la sección se conserva al girar por la pila; listas perezosas en subpantallas; sin cambios en la cámara ni en su vista previa |
| P8 | Sin dependencias nuevas: Navigation 2.8.4, Koin 4.0.0 y `material-icons-extended` ya están en el catálogo y en el módulo |
| P9 | Commits `feat(settings)` (centro y subpantallas), `refactor(core)` (mover `PhotoFileNamer`, `isFieldEnabled`), `feat(app)` (rutas), `test(settings)` y `docs(spec)` (anotación de la 016, notas, AGENTS.md) |
| P10 | `settings_section_opened` en `telemetry/SettingsAnalytics.kt` con constantes privadas; `screen_view` de Ajustes una vez por visita: la pantalla de Ajustes a efectos de P10 (y de AGENTS.md §4/§7, que hoy nombran `SettingsScreen`) pasa a ser `SettingsHubScreen`, que lo registra a través de `SettingsViewModel.init`; AGENTS.md se actualiza en T26 (la constitución no necesita enmienda: el nombre allí es ilustrativo); sin casos de uso pasamanos (D-05) |

## 11. Auditoría de consistencia

**Resultado:** APROBADA
**Fecha:** 2026-10-26

| Comprobación | Resultado | Observaciones |
|--------------|-----------|---------------|
| Cada requisito de spec.md tiene diseño y prueba | Sí | 19 RF y 5 RNF en la tabla de trazabilidad (§4); escenarios repartidos entre `SettingsSummariesTest`, `SettingsViewModelHubTest`, `SettingsSectionTest`, `GeoNoteCamRoutesTest`, las pruebas existentes y la comprobación manual T24; `validate.py --feature 021`: 0 errores |
| Nada del plan excede el alcance de spec.md | Sí | Ninguna función añadida; la opción B y el contenido de 015/016/017 quedan fuera; `isFieldEnabled` (D-10) y `settings_hub_title` (D-11) son medios, no funciones nuevas |
| Ningún principio de la constitución se incumple | Sí | P3: excepción del propietario (A-11); P10: `SettingsHubScreen` asume el `screen_view` de Ajustes y AGENTS.md se actualiza (T26) |
| El stack usado está autorizado | Sí | Navigation 2.8.4, Koin 4.0.0 y `material-icons-extended` ya en `gradle/libs.versions.toml`; reglas R8 existentes cubren las rutas |
| Se reutiliza lo existente; no hay abstracciones duplicadas | Sí | §2 con rutas reales; D-04 y D-10 eliminan las dos duplicaciones detectadas (nombre de archivo, campo activo / nombre de perfil); contratos de la 019 usados con sus parámetros reales (`eyebrow`, `backContentDescription`, `summaryMonospace`, `leadingIconTint`, `leadingIcon`) |
| Cada caso límite y cada RNF tiene respuesta | Sí | Casos límite en §3.3 (rumbo, proyecto vacío, 999, perfil sin nombre), §3.4 (giro en el centro), §3.5 («Nuevo» con límite) y §8; RNF-001 a RNF-005 en §4 |
| Coherencia interna | Sí | Nombres iguales en §3, §4, §5 y tasks.md; la estrategia de pruebas (§9) cubre la columna «Prueba» de §4 |
| Viabilidad | Sí | Todos los riesgos de §8 tienen mitigación; ninguna decisión abierta (A-02 y A-07 decididas por delegación con la alternativa acotada) |
| Fidelidad al lienzo | Sí | Cabecera con etiqueta superior, una sola fila de 56 dp en las dos listas de Campos, píldora con icono y flecha, lápiz en «Editar marca», iconos del lienzo, proporción 9:4, datos en Plex Mono, «Carpeta de guardado» con la carpeta como resumen |

**Hallazgos de la revisión del 2026-10-26 (fidelidad y auditoría) y cómo se resolvieron**

| ID | Hallazgo | Resolución |
|----|----------|------------|
| H-01 | A-09 partía de una premisa falsa («la cabecera de la 019 solo admite un título») y apartaba la cabecera del lienzo | A-09 reescrita; §3.5 usa `eyebrow` y `backContentDescription`; §5 lista los parámetros reales; T14 pide «MARCA DE AGUA / Campos» en una sola fila |
| H-02 | Campos quedaba con dos estilos de fila (visibles de 56 dp con tinte; adicionales de 64 dp neutras) y tres elementos del lienzo sin aclaración | RF-013, D-07, §3.6 y T28 extienden la fila de la 019 a `ExtraFieldsSection`; A-15 registra «Reordenar», «toca para editar», la posición de Rumbo y «Precisión GPS» |
| H-03 | `settings_title` también existe en `app` (`main`, `values-en` y `prod` en el submódulo de branding) y prevalecería | Clave nueva `settings_hub_title` (D-11); hallazgo registrado en §2; riesgo en §8; T13 la añade |
| H-04 | T17 retiraba `SettingsRoute` dejando `GeoNoteCamRoutesTest` sin compilar hasta T22 | T17 borra `settingsRoute_defaultsToFirstTab` y cierra con `:app:testDevGmsDebugUnitTest`; riesgo añadido en §8 |
| H-05 | A-10 dejaba la tipografía de datos condicional cuando la 019 ya ofrece `summaryMonospace` | A-10 cerrada; `summaryMonospace = summary.isData` en §3.3, §3.4 y §3.5; riesgo retirado |
| H-06 | La píldora del perfil y «Editar marca» no llevaban los iconos del lienzo | §3.4: `Layers` en acento + `KeyboardArrowDown`; `Edit` en el botón; T12 lo pide |
| H-07 | Cinco iconos de sección no coincidían con el lienzo | §3.2: `TextFields`, `Layers`, `Crop`, `PhotoCamera`, `LightMode` |
| H-08 | «16:9 como el lienzo» no era cierto (201 dp frente a 160/150 dp) | Proporción 9:4 (RNF-003, A-14, D-08) |
| H-09 | Orden píldoras/vista previa, icono de la activa, menú «⋮» en Campos/Estilo y «Nuevo» con límite sin fijar | A-17; RF-008/RF-009; `ProfileSelector(showManageMenu)`; «Nuevo» siempre habilitada con el aviso de RF-018 |
| H-10 | Campos/Estilo omitían `showHeader = false` | §3.5 y T14 |
| H-11 | Las filas con interruptor llevaban `onClick` (dos nodos accesibles) | §3.6 y D-07: sin `onClick`; RNF-001 lo exige |
| H-12 | Faltaba `backContentDescription` (obligatoria en la 019) y el centro no decía «Volver a la cámara» | §3.4/§3.5; `settings_back_navigation` cambia a «Volver a la cámara» (§3.7) |
| H-13 | A-02 y A-07 cambiaban textos del lienzo por decisión del redactor | A-02 pasa a respetar el lienzo («Carpeta de guardado»; resolución y JPEG a Captura); A-07 se mantiene con la alternativa acotada en la propia aclaración (el propietario delegó las decisiones y pidió que no quedara ningún marcador de aclaración pendiente) |
| H-14 | Nadie anotaba la 016, las notas de implementación ni el plan de la 020 | T26 anota la 016 y las notas; la cabecera de este plan fija el orden con la 020 |
| H-15 | T10, T12, T14 y T15 cambiaban la interfaz sin frase de dispositivo | Añadida «en el dispositivo (tras T17): …» en las cuatro |
| H-16 | T04 marcada [P] dependiendo de T02; T09 y T10 [P] tocando los mismos `strings.xml`; claves repetidas entre T03 y T10 | T04 y T10 sin [P]; T03 enumera todas las claves `settings_hub_*` de resumen; T10 solo las del contador |
| H-17 | La condición de dispositivo de T16 solo era comprobable tras T17 | T16 cierra con compilación + ktlint; la frase de dos columnas pasa a T17 |
| H-18 | T18 tocaba siete archivos de producción y su comprobación daba positivos en `specs/` | T18 conserva las eliminaciones de `SettingsScreen` y los envoltorios; T25 retira `SettingsTab`, `selectedTab`, `onTabSelected`, `trackSettingsTabSelected`, las claves `settings_tab_*` y el caso de prueba (`SettingsTab.kt` se borra en T25 porque `SettingsUiState` lo usa hasta entonces); comprobación acotada a `**/src/**` |
| H-19 | `SettingsSummaries.fields` duplicaba la regla de `WatermarkTextBuilder` y la tarjeta reimplementaba `displayName` | D-10, `WatermarkConfig.isFieldEnabled` (T27) y `profileDisplayName` internal (T09) |
| H-20 | «Acerca de» como tercera fila de General sin aclaración | A-16 |
| H-21 | El caso límite prometía conservar la posición de desplazamiento al girar, imposible con dos listas distintas | Caso límite rebajado a «se conserva el centro»; §3.4 lo explica |
| H-22 | El plan eliminaba `SettingsScreen` sin decir quién asume el `screen_view` de P10 | Fila P10 de §10: `SettingsHubScreen` vía `SettingsViewModel.init`; AGENTS.md en T26 |
| H-23 | Los tres artefactos siguen en Borrador | Correcto: solo el propietario aprueba, en el orden spec (puerta 1) → plan → tareas |
| H-24 | Coherencia con la 019: la 019 crea `SectionLabelAction` y el modo `Switch` + `onClick` con la 021 como único consumidor previsto (019 RF-010, A-15, D-13, R-08 y §11) y la 021 (A-15, §7) no los usaba | La 021 usa `SectionLabelAction` para «Reordenar» (RF-013 con escenario propio, A-15, §3.5, §3.6, §5, D-07, T05, T14 y T24), desplazando la lista hasta `FieldOrderSection`, y descarta de forma explícita el modo `Switch` + `onClick` (fila «Nota» con «toca para editar»); la 019 debe reflejar esta decisión en R-08 y en la nota de §11 (pendiente del corrector de la 019) |
| H-25 | A-06, el bloque «Documentación (cierre)» de §3 y T26 daban por superado todo el RF-017 de la 016, que cubre cuatro eventos; la 020 (requisito 23) sigue necesitando «profile_switched» y «quick_note_saved» | Los tres textos dicen ahora «RF-017 superado solo en lo relativo a «settings_tab_selected» (los demás eventos siguen vigentes; la 020 (requisito 23) los conserva)»; RF-015 ya lo decía bien |
| H-26 | La 019 §7 deja los campos de texto, los desplegables y los botones de texto de los diálogos a decisión de la 021, y la 021 los conservaba sin registrarlo | A-18 en spec.md (citada en §7 y en RF-013), §3.6 con los tokens del tema (`GeoNoteCamShapeTokens.button`, acento al enfocar, `outline`); T06, T09 y T28 lo piden |

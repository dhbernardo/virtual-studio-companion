# Evidencia 005: Ajustes y acerca de

## Fase 1

### T01: entrada y nombres de la 004

- **La base de la 005:** `f4f5f73` (`docs(specs): approve the 005 spec, plan and tasks by delegation`).
- **Entrada:** la 004 y la 012 están cerradas (6/6; la etapa de certificación salió del flujo SDD el 2026-10-22, así que «7/7» se lee «6/6»). `git status --short` sobre `develop` no mostraba nada al empezar. Las suites (`./gradlew test lint detekt` y la instrumentada en el moto g84) quedan para el cierre de la fase (T07), por el modo rápido pedido por David el 2026-10-23.
- **Nombres:** todos existen con la forma de plan §2 y §5; no cambió ninguno, así que el plan y las tareas no se ajustan.

Búsqueda de las definiciones (`git grep --untracked -nE "<los nombres>" -- app core feature`, filtrada a las declaraciones):

```text
app/src/androidTest/kotlin/com/makisimi/app/AvatarSettingsTest.kt:80:class AvatarSettingsTest {
app/src/androidTest/kotlin/com/makisimi/app/AvatarTestSupport.kt:65:internal fun ComposeTestRule.openAvatar() {
app/src/androidTest/kotlin/com/makisimi/app/LaunchContentTest.kt:28:class LaunchContentTest {
app/src/main/kotlin/com/makisimi/app/navigation/Routes.kt:26:data object SettingsGraph
app/src/main/kotlin/com/makisimi/app/navigation/Routes.kt:33:data object AvatarRoute
app/src/main/kotlin/com/makisimi/app/ui/MainTestTags.kt:15:    const val AVATAR_ENTRY = "main_avatar_entry"
core/designsystem/src/main/kotlin/com/makisimi/core/designsystem/components/MakiConfirmDialog.kt:16:public fun MakiConfirmDialog(
core/designsystem/src/main/kotlin/com/makisimi/core/designsystem/components/MakiConfirmDialog.kt:43:private fun MakiConfirmDialogPreview() {
core/designsystem/src/main/kotlin/com/makisimi/core/designsystem/components/MakiNavigationRow.kt:28:public fun MakiNavigationRow(
core/designsystem/src/main/kotlin/com/makisimi/core/designsystem/components/MakiNavigationRow.kt:73:private fun MakiNavigationRowPreview() {
core/designsystem/src/main/kotlin/com/makisimi/core/designsystem/components/MakiSwitchRow.kt:29:public fun MakiSwitchRow(
core/designsystem/src/main/kotlin/com/makisimi/core/designsystem/components/MakiSwitchRow.kt:109:private fun MakiSwitchRowPreview() {
core/model/src/main/kotlin/com/makisimi/core/model/analytics/AnalyticsEvent.kt:55:public sealed interface SettingChange {
core/testing/src/main/kotlin/com/makisimi/core/testing/FakeUserPreferencesRepository.kt:43:    public var failWrites: Boolean = false
core/testing/src/main/kotlin/com/makisimi/core/testing/FakeUserPreferencesRepository.kt:54:    public var holdWrites: Boolean
feature/launch/presentation/src/main/kotlin/com/makisimi/feature/launch/presentation/LaunchContent.kt:22:public fun LaunchContent(
feature/launch/presentation/src/main/kotlin/com/makisimi/feature/launch/presentation/LaunchContract.kt:25:    val holdsSplash: Boolean
```

`AvatarTestSupport` es el archivo `app/src/androidTest/kotlin/com/makisimi/app/AvatarTestSupport.kt`, con `openAvatar()`.

Clases instrumentadas que lanzan `MainActivity` (`git grep --untracked -lE "createAndroidComposeRule<MainActivity>|ActivityScenario.launch" -- app/src/androidTest`):

```text
app/src/androidTest/kotlin/com/makisimi/app/AppNoticeHostTest.kt
app/src/androidTest/kotlin/com/makisimi/app/AvatarEngineStatesTest.kt
app/src/androidTest/kotlin/com/makisimi/app/AvatarHeaderTest.kt
app/src/androidTest/kotlin/com/makisimi/app/AvatarSettingsTest.kt
app/src/androidTest/kotlin/com/makisimi/app/AvatarStartupTest.kt
app/src/androidTest/kotlin/com/makisimi/app/CatalogEngineStatesTest.kt
app/src/androidTest/kotlin/com/makisimi/app/CatalogFlowTest.kt
app/src/androidTest/kotlin/com/makisimi/app/ConfigurationChangeTest.kt
app/src/androidTest/kotlin/com/makisimi/app/DockKeyboardTest.kt
app/src/androidTest/kotlin/com/makisimi/app/FontScaleTest.kt
app/src/androidTest/kotlin/com/makisimi/app/IdentityShadowsTest.kt
app/src/androidTest/kotlin/com/makisimi/app/MainActivityMockTest.kt
app/src/androidTest/kotlin/com/makisimi/app/PopupAccessibilityTest.kt
app/src/androidTest/kotlin/com/makisimi/app/StageErrorPopupTest.kt
app/src/androidTest/kotlin/com/makisimi/app/ThemeIdentityTest.kt
app/src/androidTest/kotlin/com/makisimi/app/TranslatorAppendTest.kt
app/src/androidTest/kotlin/com/makisimi/app/TranslatorControlsTest.kt
app/src/androidTest/kotlin/com/makisimi/app/TranslatorFlowTest.kt
app/src/androidTest/kotlin/com/makisimi/app/TranslatorKeyboardTest.kt
app/src/androidTest/kotlin/com/makisimi/app/TranslatorPreviewTest.kt
app/src/androidTest/kotlin/com/makisimi/app/TranslatorRestoreTest.kt
app/src/androidTest/kotlin/com/makisimi/app/UiModeTest.kt
```

De la 004, dependen del tema, del modo noche o del consentimiento (las reinicia la T50): `AvatarHeaderTest` (lee los colores del tema de la app), `AvatarSettingsTest` (colores de la escena) y `AvatarStartupTest` (arranque con el tema y el fondo guardados).

## Fase 2

### T10: registro automático de pantallas

El manifiesto gana `google_analytics_automatic_screen_reporting_enabled=false` (D-19), sin permisos ni `<queries>` nuevos en el manifiesto de `app/src/main`. Los recuentos de `<uses-permission` y de `<queries>` del manifiesto fusionado de `mockDevRelease` (`./gradlew :app:processMockDevReleaseMainManifest`) y `audit_security.py` quedan para el cierre de la fase (T13), por el modo rápido pedido por David el 2026-10-23; los compara la T119.

## Fase 10

### T50: reinicio de los ajustes en las clases existentes

`MainActivityMockTest`, `IdentityShadowsTest`, `ThemeIdentityTest`, `UiModeTest`, `FontScaleTest` y las clases de la 004 que marcó la T01 (`AvatarHeaderTest`, `AvatarSettingsTest` y `AvatarStartupTest`) llaman a `resetSettings()` al empezar su `@Before` y esperan a que Compose quede ocioso. La invocación única en el moto g84 con la variante local de `SettingsTest` que deja «Oscuro» y el consentimiento concedido, en verde con el reinicio y en rojo sin él, queda para el cierre de la fase (T57), por el modo rápido pedido por David el 2026-10-23.

### T54: identificador de la instalación

`test -f app/google-services.json` termina con 0 en este clon (2026-10-23), así que la prueba no se salta aquí. Las dos ejecuciones en el moto g84 (la roja, sin la llamada a `tracker.resetData()` de `ApplyAnalyticsConsentUseCase`, y la verde) quedan para el cierre de la fase (T57), por el modo rápido; la enlaza la T140.

## Revisión de las dependencias transitivas

Salidas de `./gradlew :app:dependencies --configuration mockProdReleaseRuntimeClasspath` y `--configuration unityProdReleaseRuntimeClasspath` en `evidencia/deps-*.txt`; tabla de `evidencia/transitivas.py` (T64), una fila por coordenada distinta, sin las restricciones `(c)` de los BOM. Coordenadas distintas: 236; archivos locales de Unity: 1.

| Coordenada | Versión | Variantes | Licencia (POM) | META-INF | Entrada |
|------------|---------|-----------|----------------|----------|---------|
| `androidx.activity:activity` | 1.13.0 | mock+unity | The Apache Software License, Version 2.0 | — | `androidx` |
| `androidx.activity:activity-compose` | 1.13.0 | mock+unity | The Apache Software License, Version 2.0 | — | `androidx` |
| `androidx.activity:activity-ktx` | 1.13.0 | mock+unity | The Apache Software License, Version 2.0 | — | `androidx` |
| `androidx.annotation:annotation` | 1.10.0 | mock+unity | The Apache Software License, Version 2.0 | androidx/annotation/annotation/LICENSE.txt | `androidx` |
| `androidx.annotation:annotation-experimental` | 1.5.0 | mock+unity | The Apache Software License, Version 2.0 | — | `androidx` |
| `androidx.annotation:annotation-jvm` | 1.10.0 | mock+unity | The Apache Software License, Version 2.0 | androidx/annotation/annotation/LICENSE.txt | `androidx` |
| `androidx.appcompat:appcompat` | 1.7.1 | mock+unity | The Apache Software License, Version 2.0 | — | `androidx` |
| `androidx.appcompat:appcompat-resources` | 1.7.1 | mock+unity | The Apache Software License, Version 2.0 | — | `androidx` |
| `androidx.arch.core:core-common` | 2.2.0 | mock+unity | The Apache Software License, Version 2.0 | — | `androidx` |
| `androidx.arch.core:core-runtime` | 2.2.0 | mock+unity | The Apache Software License, Version 2.0 | — | `androidx` |
| `androidx.autofill:autofill` | 1.0.0 | mock+unity | The Apache Software License, Version 2.0 | — | `androidx` |
| `androidx.collection:collection` | 1.5.0 | mock+unity | The Apache Software License, Version 2.0 | androidx/collection/collection/LICENSE.txt | `androidx` |
| `androidx.collection:collection-jvm` | 1.5.0 | mock+unity | The Apache Software License, Version 2.0 | androidx/collection/collection/LICENSE.txt | `androidx` |
| `androidx.collection:collection-ktx` | 1.5.0 | mock+unity | The Apache Software License, Version 2.0 | androidx/collection/collection-ktx/LICENSE.txt | `androidx` |
| `androidx.compose:compose-bom` | 2026.02.01 | mock+unity | The Apache Software License, Version 2.0 | — | `androidx` |
| `androidx.compose.animation:animation` | 1.10.5 | mock+unity | The Apache Software License, Version 2.0 | androidx/compose/animation/animation/LICENSE.txt | `androidx` |
| `androidx.compose.animation:animation-android` | 1.10.5 | mock+unity | The Apache Software License, Version 2.0 | — | `androidx` |
| `androidx.compose.animation:animation-core` | 1.10.5 | mock+unity | The Apache Software License, Version 2.0 | androidx/compose/animation/animation-core/LICENSE.txt | `androidx` |
| `androidx.compose.animation:animation-core-android` | 1.10.5 | mock+unity | The Apache Software License, Version 2.0 | — | `androidx` |
| `androidx.compose.foundation:foundation` | 1.10.5 | mock+unity | The Apache Software License, Version 2.0 | androidx/compose/foundation/foundation/LICENSE.txt | `androidx` |
| `androidx.compose.foundation:foundation-android` | 1.10.5 | mock+unity | The Apache Software License, Version 2.0 | — | `androidx` |
| `androidx.compose.foundation:foundation-layout` | 1.10.5 | mock+unity | The Apache Software License, Version 2.0 | androidx/compose/foundation/foundation-layout/LICENSE.txt | `androidx` |
| `androidx.compose.foundation:foundation-layout-android` | 1.10.5 | mock+unity | The Apache Software License, Version 2.0 | — | `androidx` |
| `androidx.compose.material:material-ripple` | 1.10.4 | mock+unity | The Apache Software License, Version 2.0 | androidx/compose/material/material-ripple/LICENSE.txt | `androidx` |
| `androidx.compose.material:material-ripple-android` | 1.10.4 | mock+unity | The Apache Software License, Version 2.0 | — | `androidx` |
| `androidx.compose.material3:material3` | 1.4.0 | mock+unity | The Apache Software License, Version 2.0 | androidx/compose/material3/material3/LICENSE.txt | `androidx` |
| `androidx.compose.material3:material3-android` | 1.4.0 | mock+unity | The Apache Software License, Version 2.0 | — | `androidx` |
| `androidx.compose.runtime:runtime` | 1.11.2 | mock+unity | The Apache Software License, Version 2.0 | — | `androidx` |
| `androidx.compose.runtime:runtime-android` | 1.11.2 | mock+unity | The Apache Software License, Version 2.0 | — | `androidx` |
| `androidx.compose.runtime:runtime-annotation` | 1.11.2 | mock+unity | The Apache Software License, Version 2.0 | — | `androidx` |
| `androidx.compose.runtime:runtime-annotation-android` | 1.11.2 | mock+unity | The Apache Software License, Version 2.0 | — | `androidx` |
| `androidx.compose.runtime:runtime-retain` | 1.11.2 | mock+unity | The Apache Software License, Version 2.0 | — | `androidx` |
| `androidx.compose.runtime:runtime-retain-android` | 1.11.2 | mock+unity | The Apache Software License, Version 2.0 | — | `androidx` |
| `androidx.compose.runtime:runtime-saveable` | 1.11.2 | mock+unity | The Apache Software License, Version 2.0 | — | `androidx` |
| `androidx.compose.runtime:runtime-saveable-android` | 1.11.2 | mock+unity | The Apache Software License, Version 2.0 | — | `androidx` |
| `androidx.compose.ui:ui` | 1.11.2 | mock+unity | The Apache Software License, Version 2.0 | — | `androidx` |
| `androidx.compose.ui:ui-android` | 1.11.2 | mock+unity | The Apache Software License, Version 2.0 | — | `androidx` |
| `androidx.compose.ui:ui-geometry` | 1.11.2 | mock+unity | The Apache Software License, Version 2.0 | — | `androidx` |
| `androidx.compose.ui:ui-geometry-android` | 1.11.2 | mock+unity | The Apache Software License, Version 2.0 | — | `androidx` |
| `androidx.compose.ui:ui-graphics` | 1.11.2 | mock+unity | The Apache Software License, Version 2.0 | — | `androidx` |
| `androidx.compose.ui:ui-graphics-android` | 1.11.2 | mock+unity | The Apache Software License, Version 2.0 | — | `androidx` |
| `androidx.compose.ui:ui-text` | 1.11.2 | mock+unity | The Apache Software License, Version 2.0 | — | `androidx` |
| `androidx.compose.ui:ui-text-android` | 1.11.2 | mock+unity | The Apache Software License, Version 2.0 | — | `androidx` |
| `androidx.compose.ui:ui-tooling-preview` | 1.11.2 | mock+unity | The Apache Software License, Version 2.0 | — | `androidx` |
| `androidx.compose.ui:ui-tooling-preview-android` | 1.11.2 | mock+unity | The Apache Software License, Version 2.0 | — | `androidx` |
| `androidx.compose.ui:ui-unit` | 1.11.2 | mock+unity | The Apache Software License, Version 2.0 | — | `androidx` |
| `androidx.compose.ui:ui-unit-android` | 1.11.2 | mock+unity | The Apache Software License, Version 2.0 | — | `androidx` |
| `androidx.compose.ui:ui-util` | 1.11.2 | mock+unity | The Apache Software License, Version 2.0 | — | `androidx` |
| `androidx.compose.ui:ui-util-android` | 1.11.2 | mock+unity | The Apache Software License, Version 2.0 | — | `androidx` |
| `androidx.concurrent:concurrent-futures` | 1.1.0 | mock+unity | The Apache Software License, Version 2.0 | — | `androidx` |
| `androidx.core:core` | 1.19.1 | mock+unity | The Apache Software License, Version 2.0 | — | `androidx` |
| `androidx.core:core-ktx` | 1.19.1 | mock+unity | The Apache Software License, Version 2.0 | — | `androidx` |
| `androidx.core:core-splashscreen` | 1.2.0 | mock+unity | The Apache Software License, Version 2.0 | — | `androidx` |
| `androidx.core:core-viewtree` | 1.0.0 | mock+unity | The Apache Software License, Version 2.0 | — | `androidx` |
| `androidx.cursoradapter:cursoradapter` | 1.0.0 | mock+unity | The Apache Software License, Version 2.0 | — | `androidx` |
| `androidx.customview:customview` | 1.0.0 | mock+unity | The Apache Software License, Version 2.0 | — | `androidx` |
| `androidx.customview:customview-poolingcontainer` | 1.0.0 | mock+unity | The Apache Software License, Version 2.0 | — | `androidx` |
| `androidx.datastore:datastore` | 1.2.1 | mock+unity | The Apache Software License, Version 2.0 | androidx/datastore/datastore/LICENSE.txt | `androidx` |
| `androidx.datastore:datastore-android` | 1.2.1 | mock+unity | The Apache Software License, Version 2.0 | — | `androidx` |
| `androidx.datastore:datastore-core` | 1.2.1 | mock+unity | The Apache Software License, Version 2.0 | androidx/datastore/datastore-core/LICENSE.txt | `androidx` |
| `androidx.datastore:datastore-core-android` | 1.2.1 | mock+unity | The Apache Software License, Version 2.0 | — | `androidx` |
| `androidx.datastore:datastore-core-okio` | 1.2.1 | mock+unity | The Apache Software License, Version 2.0 | androidx/datastore/datastore-core-okio/LICENSE.txt | `androidx` |
| `androidx.datastore:datastore-core-okio-jvm` | 1.2.1 | mock+unity | The Apache Software License, Version 2.0 | androidx/datastore/datastore-core-okio/LICENSE.txt | `androidx` |
| `androidx.datastore:datastore-preferences` | 1.2.1 | mock+unity | The Apache Software License, Version 2.0 | androidx/datastore/datastore-preferences/LICENSE.txt | `androidx` |
| `androidx.datastore:datastore-preferences-android` | 1.2.1 | mock+unity | The Apache Software License, Version 2.0 | — | `androidx` |
| `androidx.datastore:datastore-preferences-core` | 1.2.1 | mock+unity | The Apache Software License, Version 2.0 | androidx/datastore/datastore-preferences-core/LICENSE.txt | `androidx` |
| `androidx.datastore:datastore-preferences-core-android` | 1.2.1 | mock+unity | The Apache Software License, Version 2.0 | — | `androidx` |
| `androidx.datastore:datastore-preferences-external-protobuf` | 1.2.1 | mock+unity | BSD-3-Clause | androidx/datastore/datastore-preferences-external-protobuf/LICENSE.txt | `protobuf` (propia, A-22) |
| `androidx.datastore:datastore-preferences-proto` | 1.2.1 | mock+unity | The Apache Software License, Version 2.0 | androidx/datastore/datastore-preferences-proto/LICENSE.txt | `androidx` |
| `androidx.documentfile:documentfile` | 1.0.0 | mock+unity | The Apache Software License, Version 2.0 | — | `androidx` |
| `androidx.drawerlayout:drawerlayout` | 1.0.0 | mock+unity | The Apache Software License, Version 2.0 | — | `androidx` |
| `androidx.dynamicanimation:dynamicanimation` | 1.0.0 | mock+unity | The Apache Software License, Version 2.0 | — | `androidx` |
| `androidx.emoji2:emoji2` | 1.4.0 | mock+unity | The Apache Software License, Version 2.0 | — | `androidx` |
| `androidx.emoji2:emoji2-views-helper` | 1.4.0 | mock+unity | The Apache Software License, Version 2.0 | — | `androidx` |
| `androidx.fragment:fragment` | 1.8.9 | mock+unity | The Apache Software License, Version 2.0 | — | `androidx` |
| `androidx.fragment:fragment-ktx` | 1.8.9 | mock+unity | The Apache Software License, Version 2.0 | — | `androidx` |
| `androidx.graphics:graphics-path` | 1.0.1 | mock+unity | The Apache Software License, Version 2.0 | — | `androidx` |
| `androidx.interpolator:interpolator` | 1.0.0 | mock+unity | The Apache Software License, Version 2.0 | — | `androidx` |
| `androidx.legacy:legacy-support-core-utils` | 1.0.0 | mock+unity | The Apache Software License, Version 2.0 | — | `androidx` |
| `androidx.lifecycle:lifecycle-common` | 2.11.0 | mock+unity | The Apache Software License, Version 2.0 | androidx/lifecycle/lifecycle-common/LICENSE.txt | `androidx` |
| `androidx.lifecycle:lifecycle-common-java8` | 2.11.0 | mock+unity | The Apache Software License, Version 2.0 | androidx/lifecycle/lifecycle-common-java8/LICENSE.txt | `androidx` |
| `androidx.lifecycle:lifecycle-common-jvm` | 2.11.0 | mock+unity | The Apache Software License, Version 2.0 | androidx/lifecycle/lifecycle-common/LICENSE.txt | `androidx` |
| `androidx.lifecycle:lifecycle-livedata` | 2.11.0 | mock+unity | The Apache Software License, Version 2.0 | — | `androidx` |
| `androidx.lifecycle:lifecycle-livedata-core` | 2.11.0 | mock+unity | The Apache Software License, Version 2.0 | — | `androidx` |
| `androidx.lifecycle:lifecycle-livedata-core-ktx` | 2.11.0 | mock+unity | The Apache Software License, Version 2.0 | — | `androidx` |
| `androidx.lifecycle:lifecycle-process` | 2.11.0 | mock+unity | The Apache Software License, Version 2.0 | — | `androidx` |
| `androidx.lifecycle:lifecycle-runtime` | 2.11.0 | mock+unity | The Apache Software License, Version 2.0 | androidx/lifecycle/lifecycle-runtime/LICENSE.txt | `androidx` |
| `androidx.lifecycle:lifecycle-runtime-android` | 2.11.0 | mock+unity | The Apache Software License, Version 2.0 | — | `androidx` |
| `androidx.lifecycle:lifecycle-runtime-compose` | 2.11.0 | mock+unity | The Apache Software License, Version 2.0 | androidx/lifecycle/lifecycle-runtime-compose/LICENSE.txt | `androidx` |
| `androidx.lifecycle:lifecycle-runtime-compose-android` | 2.11.0 | mock+unity | The Apache Software License, Version 2.0 | — | `androidx` |
| `androidx.lifecycle:lifecycle-runtime-ktx` | 2.11.0 | mock+unity | The Apache Software License, Version 2.0 | androidx/lifecycle/lifecycle-runtime-ktx/LICENSE.txt | `androidx` |
| `androidx.lifecycle:lifecycle-runtime-ktx-android` | 2.11.0 | mock+unity | The Apache Software License, Version 2.0 | — | `androidx` |
| `androidx.lifecycle:lifecycle-viewmodel` | 2.11.0 | mock+unity | The Apache Software License, Version 2.0 | — | `androidx` |
| `androidx.lifecycle:lifecycle-viewmodel-android` | 2.11.0 | mock+unity | The Apache Software License, Version 2.0 | — | `androidx` |
| `androidx.lifecycle:lifecycle-viewmodel-compose` | 2.11.0 | mock+unity | The Apache Software License, Version 2.0 | androidx/lifecycle/lifecycle-viewmodel-compose/LICENSE.txt | `androidx` |
| `androidx.lifecycle:lifecycle-viewmodel-compose-android` | 2.11.0 | mock+unity | The Apache Software License, Version 2.0 | — | `androidx` |
| `androidx.lifecycle:lifecycle-viewmodel-ktx` | 2.11.0 | mock+unity | The Apache Software License, Version 2.0 | — | `androidx` |
| `androidx.lifecycle:lifecycle-viewmodel-savedstate` | 2.11.0 | mock+unity | The Apache Software License, Version 2.0 | androidx/lifecycle/lifecycle-viewmodel-savedstate/LICENSE.txt | `androidx` |
| `androidx.lifecycle:lifecycle-viewmodel-savedstate-android` | 2.11.0 | mock+unity | The Apache Software License, Version 2.0 | — | `androidx` |
| `androidx.loader:loader` | 1.0.0 | mock+unity | The Apache Software License, Version 2.0 | — | `androidx` |
| `androidx.localbroadcastmanager:localbroadcastmanager` | 1.0.0 | mock+unity | The Apache Software License, Version 2.0 | — | `androidx` |
| `androidx.navigation:navigation-common` | 2.10.2 | mock+unity | The Apache Software License, Version 2.0 | androidx/navigation/navigation-common/LICENSE.txt | `androidx` |
| `androidx.navigation:navigation-common-android` | 2.10.2 | mock+unity | The Apache Software License, Version 2.0 | — | `androidx` |
| `androidx.navigation:navigation-compose` | 2.10.2 | mock+unity | The Apache Software License, Version 2.0 | androidx/navigation/navigation-compose/LICENSE.txt | `androidx` |
| `androidx.navigation:navigation-compose-android` | 2.10.2 | mock+unity | The Apache Software License, Version 2.0 | — | `androidx` |
| `androidx.navigation:navigation-runtime` | 2.10.2 | mock+unity | The Apache Software License, Version 2.0 | androidx/navigation/navigation-runtime/LICENSE.txt | `androidx` |
| `androidx.navigation:navigation-runtime-android` | 2.10.2 | mock+unity | The Apache Software License, Version 2.0 | — | `androidx` |
| `androidx.navigationevent:navigationevent` | 1.1.2 | mock+unity | The Apache Software License, Version 2.0 | — | `androidx` |
| `androidx.navigationevent:navigationevent-android` | 1.1.2 | mock+unity | The Apache Software License, Version 2.0 | — | `androidx` |
| `androidx.navigationevent:navigationevent-compose` | 1.1.2 | mock+unity | The Apache Software License, Version 2.0 | — | `androidx` |
| `androidx.navigationevent:navigationevent-compose-android` | 1.1.2 | mock+unity | The Apache Software License, Version 2.0 | — | `androidx` |
| `androidx.print:print` | 1.0.0 | mock+unity | The Apache Software License, Version 2.0 | — | `androidx` |
| `androidx.privacysandbox.ads:ads-adservices` | 1.1.0-beta11 | mock+unity | The Apache Software License, Version 2.0 | — | `androidx` |
| `androidx.privacysandbox.ads:ads-adservices-java` | 1.1.0-beta11 | mock+unity | The Apache Software License, Version 2.0 | — | `androidx` |
| `androidx.profileinstaller:profileinstaller` | 1.4.0 | mock+unity | The Apache Software License, Version 2.0 | — | `androidx` |
| `androidx.resourceinspection:resourceinspection-annotation` | 1.0.1 | mock+unity | The Apache Software License, Version 2.0 | — | `androidx` |
| `androidx.room:room-common` | 2.8.5 | mock+unity | The Apache Software License, Version 2.0 | — | `androidx` |
| `androidx.room:room-common-jvm` | 2.8.5 | mock+unity | The Apache Software License, Version 2.0 | androidx/room/room-common/LICENSE.txt | `androidx` |
| `androidx.room:room-runtime` | 2.8.5 | mock+unity | The Apache Software License, Version 2.0 | — | `androidx` |
| `androidx.room:room-runtime-android` | 2.8.5 | mock+unity | The Apache Software License, Version 2.0 | — | `androidx` |
| `androidx.savedstate:savedstate` | 1.5.0 | mock+unity | The Apache Software License, Version 2.0 | androidx/savedstate/savedstate/LICENSE.txt | `androidx` |
| `androidx.savedstate:savedstate-android` | 1.5.0 | mock+unity | The Apache Software License, Version 2.0 | — | `androidx` |
| `androidx.savedstate:savedstate-compose` | 1.5.0 | mock+unity | The Apache Software License, Version 2.0 | androidx/savedstate/savedstate-compose/LICENSE.txt | `androidx` |
| `androidx.savedstate:savedstate-compose-android` | 1.5.0 | mock+unity | The Apache Software License, Version 2.0 | — | `androidx` |
| `androidx.savedstate:savedstate-ktx` | 1.5.0 | mock+unity | The Apache Software License, Version 2.0 | — | `androidx` |
| `androidx.sqlite:sqlite` | 2.6.2 | mock+unity | The Apache Software License, Version 2.0 | — | `androidx` |
| `androidx.sqlite:sqlite-android` | 2.6.2 | mock+unity | The Apache Software License, Version 2.0 | — | `androidx` |
| `androidx.sqlite:sqlite-framework` | 2.6.2 | mock+unity | The Apache Software License, Version 2.0 | — | `androidx` |
| `androidx.sqlite:sqlite-framework-android` | 2.6.2 | mock+unity | The Apache Software License, Version 2.0 | — | `androidx` |
| `androidx.startup:startup-runtime` | 1.1.1 | mock+unity | The Apache Software License, Version 2.0 | — | `androidx` |
| `androidx.tracing:tracing` | 1.2.0 | mock+unity | The Apache Software License, Version 2.0 | — | `androidx` |
| `androidx.transition:transition` | 1.6.0 | mock+unity | The Apache Software License, Version 2.0 | — | `androidx` |
| `androidx.vectordrawable:vectordrawable` | 1.1.0 | mock+unity | The Apache Software License, Version 2.0 | — | `androidx` |
| `androidx.vectordrawable:vectordrawable-animated` | 1.1.0 | mock+unity | The Apache Software License, Version 2.0 | — | `androidx` |
| `androidx.versionedparcelable:versionedparcelable` | 1.1.1 | mock+unity | The Apache Software License, Version 2.0 | — | `androidx` |
| `androidx.viewpager:viewpager` | 1.0.0 | mock+unity | The Apache Software License, Version 2.0 | — | `androidx` |
| `androidx.window:window` | 1.5.0 | mock+unity | The Apache Software License, Version 2.0 | — | `androidx` |
| `androidx.window:window-core` | 1.5.0 | mock+unity | The Apache Software License, Version 2.0 | — | `androidx` |
| `androidx.window:window-core-android` | 1.5.0 | mock+unity | The Apache Software License, Version 2.0 | — | `androidx` |
| `co.touchlab:stately-concurrency` | 2.1.0 | mock+unity | The Apache Software License, Version 2.0 | — | `stately` (propia) |
| `co.touchlab:stately-concurrency-jvm` | 2.1.0 | mock+unity | The Apache Software License, Version 2.0 | — | `stately` (propia) |
| `co.touchlab:stately-concurrent-collections` | 2.1.0 | mock+unity | The Apache Software License, Version 2.0 | — | `stately` (propia) |
| `co.touchlab:stately-concurrent-collections-jvm` | 2.1.0 | mock+unity | The Apache Software License, Version 2.0 | — | `stately` (propia) |
| `co.touchlab:stately-strict` | 2.1.0 | mock+unity | The Apache Software License, Version 2.0 | — | `stately` (propia) |
| `co.touchlab:stately-strict-jvm` | 2.1.0 | mock+unity | The Apache Software License, Version 2.0 | — | `stately` (propia) |
| `com.google.android.datatransport:transport-api` | 3.2.0 | mock+unity | The Apache Software License, Version 2.0 | — | `firebase` |
| `com.google.android.datatransport:transport-backend-cct` | 3.3.0 | mock+unity | The Apache Software License, Version 2.0 | — | `firebase` |
| `com.google.android.datatransport:transport-runtime` | 3.3.0 | mock+unity | The Apache Software License, Version 2.0 | — | `firebase` |
| `com.google.android.gms:play-services-ads-identifier` | 18.0.0 | mock+unity | Android Software Development Kit License | — | `firebase` |
| `com.google.android.gms:play-services-base` | 18.5.0 | mock+unity | Android Software Development Kit License | — | `firebase` |
| `com.google.android.gms:play-services-basement` | 18.9.0 | mock+unity | Android Software Development Kit License | — | `firebase` |
| `com.google.android.gms:play-services-measurement` | 23.2.0 | mock+unity | Android Software Development Kit License | — | `firebase` |
| `com.google.android.gms:play-services-measurement-api` | 23.2.0 | mock+unity | Android Software Development Kit License | — | `firebase` |
| `com.google.android.gms:play-services-measurement-base` | 23.2.0 | mock+unity | Android Software Development Kit License | — | `firebase` |
| `com.google.android.gms:play-services-measurement-impl` | 23.2.0 | mock+unity | Android Software Development Kit License | — | `firebase` |
| `com.google.android.gms:play-services-measurement-sdk` | 23.2.0 | mock+unity | Android Software Development Kit License | — | `firebase` |
| `com.google.android.gms:play-services-measurement-sdk-api` | 23.2.0 | mock+unity | Android Software Development Kit License | — | `firebase` |
| `com.google.android.gms:play-services-stats` | 17.0.2 | mock+unity | Android Software Development Kit License | — | `firebase` |
| `com.google.android.gms:play-services-tasks` | 18.4.0 | mock+unity | Android Software Development Kit License | — | `firebase` |
| `com.google.code.findbugs:jsr305` | 3.0.2 | mock+unity | The Apache Software License, Version 2.0 | — | `annotations` (propia) |
| `com.google.errorprone:error_prone_annotations` | 2.26.0 | mock+unity | Apache 2.0 | — | `annotations` (propia) |
| `com.google.firebase:firebase-abt` | 21.1.1 | mock+unity | The Apache Software License, Version 2.0 | — | `firebase` |
| `com.google.firebase:firebase-analytics` | 23.2.0 | mock+unity | Android Software Development Kit License | — | `firebase` |
| `com.google.firebase:firebase-annotations` | 17.0.0 | mock+unity | The Apache Software License, Version 2.0 | — | `firebase` |
| `com.google.firebase:firebase-bom` | 34.17.0 | mock+unity | The Apache Software License, Version 2.0 | — | `firebase` |
| `com.google.firebase:firebase-common` | 22.2.0 | mock+unity | The Apache Software License, Version 2.0 | — | `firebase` |
| `com.google.firebase:firebase-components` | 19.0.0 | mock+unity | The Apache Software License, Version 2.0 | — | `firebase` |
| `com.google.firebase:firebase-config` | 23.1.0 | mock+unity | The Apache Software License, Version 2.0 | — | `firebase` |
| `com.google.firebase:firebase-config-interop` | 16.0.1 | mock+unity | The Apache Software License, Version 2.0 | — | `firebase` |
| `com.google.firebase:firebase-crashlytics` | 20.1.0 | mock+unity | The Apache Software License, Version 2.0 | — | `firebase` |
| `com.google.firebase:firebase-datatransport` | 19.0.0 | mock+unity | The Apache Software License, Version 2.0 | — | `firebase` |
| `com.google.firebase:firebase-encoders` | 17.0.0 | mock+unity | The Apache Software License, Version 2.0 | — | `firebase` |
| `com.google.firebase:firebase-encoders-json` | 18.0.1 | mock+unity | The Apache Software License, Version 2.0 | — | `firebase` |
| `com.google.firebase:firebase-encoders-proto` | 16.0.0 | mock+unity | The Apache Software License, Version 2.0 | — | `firebase` |
| `com.google.firebase:firebase-installations` | 19.1.2 | mock+unity | The Apache Software License, Version 2.0 | — | `firebase` |
| `com.google.firebase:firebase-installations-interop` | 17.3.0 | mock+unity | The Apache Software License, Version 2.0 | — | `firebase` |
| `com.google.firebase:firebase-measurement-connector` | 20.0.1 | mock+unity | Android Software Development Kit License | — | `firebase` |
| `com.google.firebase:firebase-sessions` | 3.0.7 | mock+unity | The Apache Software License, Version 2.0 | — | `firebase` |
| `com.google.guava:failureaccess` | 1.0.1 | mock+unity | The Apache Software License, Version 2.0 | — | `guava` (propia) |
| `com.google.guava:guava` | 31.1-android | mock+unity | Apache License, Version 2.0 | — | `guava` (propia) |
| `com.google.guava:listenablefuture` | 9999.0-empty-to-avoid-conflict-with-guava | mock+unity | The Apache Software License, Version 2.0 | — | `guava` (propia) |
| `com.google.j2objc:j2objc-annotations` | 1.3 | mock+unity | The Apache Software License, Version 2.0 | — | `annotations` (propia) |
| `com.squareup.okio:okio` | 3.9.1 | mock+unity | The Apache Software License, Version 2.0 | — | `okio` (propia) |
| `com.squareup.okio:okio-jvm` | 3.9.1 | mock+unity | The Apache Software License, Version 2.0 | — | `okio` (propia) |
| `io.insert-koin:koin-android` | 4.2.2 | mock+unity | The Apache Software License, Version 2.0 | — | `koin` |
| `io.insert-koin:koin-androidx-compose` | 4.2.2 | mock+unity | The Apache Software License, Version 2.0 | — | `koin` |
| `io.insert-koin:koin-bom` | 4.2.2 | mock+unity | The Apache Software License, Version 2.0 | — | `koin` |
| `io.insert-koin:koin-compose` | 4.2.2 | mock+unity | The Apache Software License, Version 2.0 | — | `koin` |
| `io.insert-koin:koin-compose-android` | 4.2.2 | mock+unity | The Apache Software License, Version 2.0 | — | `koin` |
| `io.insert-koin:koin-compose-viewmodel` | 4.2.2 | mock+unity | The Apache Software License, Version 2.0 | — | `koin` |
| `io.insert-koin:koin-compose-viewmodel-android` | 4.2.2 | mock+unity | The Apache Software License, Version 2.0 | — | `koin` |
| `io.insert-koin:koin-core` | 4.2.2 | mock+unity | The Apache Software License, Version 2.0 | — | `koin` |
| `io.insert-koin:koin-core-jvm` | 4.2.2 | mock+unity | The Apache Software License, Version 2.0 | — | `koin` |
| `io.insert-koin:koin-core-viewmodel` | 4.2.2 | mock+unity | The Apache Software License, Version 2.0 | — | `koin` |
| `io.insert-koin:koin-core-viewmodel-android` | 4.2.2 | mock+unity | The Apache Software License, Version 2.0 | — | `koin` |
| `javax.inject:javax.inject` | 1 | mock+unity | The Apache Software License, Version 2.0 | — | `javax-inject` (propia) |
| `org.checkerframework:checker-qual` | 3.12.0 | mock+unity | The MIT License | LICENSE.txt | `checker` (propia, A-22) |
| `org.jetbrains:annotations` | 23.0.0 | mock+unity | The Apache Software License, Version 2.0 | — | `kotlin` |
| `org.jetbrains.androidx.lifecycle:lifecycle-common` | 2.11.0-beta01 | mock+unity | The Apache Software License, Version 2.0 | androidx/lifecycle/lifecycle-common/LICENSE.txt | `androidx` |
| `org.jetbrains.androidx.lifecycle:lifecycle-runtime` | 2.9.6 | mock+unity | The Apache Software License, Version 2.0 | — | `androidx` |
| `org.jetbrains.androidx.lifecycle:lifecycle-runtime-compose` | 2.9.6 | mock+unity | The Apache Software License, Version 2.0 | — | `androidx` |
| `org.jetbrains.androidx.lifecycle:lifecycle-viewmodel` | 2.11.0-beta01 | mock+unity | The Apache Software License, Version 2.0 | androidx/lifecycle/lifecycle-viewmodel/LICENSE.txt | `androidx` |
| `org.jetbrains.androidx.lifecycle:lifecycle-viewmodel-compose` | 2.11.0-beta01 | mock+unity | The Apache Software License, Version 2.0 | androidx/lifecycle/lifecycle-viewmodel-compose/LICENSE.txt | `androidx` |
| `org.jetbrains.androidx.lifecycle:lifecycle-viewmodel-savedstate` | 2.11.0-beta01 | mock+unity | The Apache Software License, Version 2.0 | androidx/lifecycle/lifecycle-viewmodel-savedstate/LICENSE.txt | `androidx` |
| `org.jetbrains.androidx.savedstate:savedstate` | 1.3.6 | mock+unity | The Apache Software License, Version 2.0 | — | `androidx` |
| `org.jetbrains.androidx.savedstate:savedstate-compose` | 1.3.6 | mock+unity | The Apache Software License, Version 2.0 | — | `androidx` |
| `org.jetbrains.compose.animation:animation` | 1.10.2 | mock+unity | The Apache Software License, Version 2.0 | — | `androidx` |
| `org.jetbrains.compose.animation:animation-core` | 1.10.2 | mock+unity | The Apache Software License, Version 2.0 | — | `androidx` |
| `org.jetbrains.compose.annotation-internal:annotation` | 1.10.2 | mock+unity | The Apache Software License, Version 2.0 | — | `androidx` |
| `org.jetbrains.compose.collection-internal:collection` | 1.10.2 | mock+unity | The Apache Software License, Version 2.0 | — | `androidx` |
| `org.jetbrains.compose.foundation:foundation` | 1.10.2 | mock+unity | The Apache Software License, Version 2.0 | — | `androidx` |
| `org.jetbrains.compose.foundation:foundation-layout` | 1.10.2 | mock+unity | The Apache Software License, Version 2.0 | — | `androidx` |
| `org.jetbrains.compose.runtime:runtime` | 1.11.0-rc01 | mock+unity | The Apache Software License, Version 2.0 | androidx/compose/runtime/runtime/LICENSE.txt | `androidx` |
| `org.jetbrains.compose.runtime:runtime-saveable` | 1.11.0-rc01 | mock+unity | The Apache Software License, Version 2.0 | androidx/compose/runtime/runtime-saveable/LICENSE.txt | `androidx` |
| `org.jetbrains.compose.ui:ui` | 1.10.2 | mock+unity | The Apache Software License, Version 2.0 | — | `androidx` |
| `org.jetbrains.compose.ui:ui-geometry` | 1.10.2 | mock+unity | The Apache Software License, Version 2.0 | — | `androidx` |
| `org.jetbrains.compose.ui:ui-graphics` | 1.10.2 | mock+unity | The Apache Software License, Version 2.0 | — | `androidx` |
| `org.jetbrains.compose.ui:ui-text` | 1.10.2 | mock+unity | The Apache Software License, Version 2.0 | — | `androidx` |
| `org.jetbrains.compose.ui:ui-unit` | 1.10.2 | mock+unity | The Apache Software License, Version 2.0 | — | `androidx` |
| `org.jetbrains.compose.ui:ui-util` | 1.10.2 | mock+unity | The Apache Software License, Version 2.0 | — | `androidx` |
| `org.jetbrains.kotlin:kotlin-stdlib` | 2.3.20 | mock+unity | Apache-2.0 | — | `kotlin` |
| `org.jetbrains.kotlin:kotlin-stdlib-jdk7` | 1.8.22 | mock+unity | The Apache License, Version 2.0 | — | `kotlin` |
| `org.jetbrains.kotlin:kotlin-stdlib-jdk8` | 1.8.22 | mock+unity | The Apache License, Version 2.0 | — | `kotlin` |
| `org.jetbrains.kotlinx:kotlinx-collections-immutable` | 0.5.2 | mock+unity | Apache-2.0 | — | `collections` |
| `org.jetbrains.kotlinx:kotlinx-collections-immutable-jvm` | 0.5.2 | mock+unity | Apache-2.0 | — | `collections` |
| `org.jetbrains.kotlinx:kotlinx-coroutines-android` | 1.11.0 | mock+unity | Apache-2.0 | — | `coroutines` |
| `org.jetbrains.kotlinx:kotlinx-coroutines-bom` | 1.11.0 | mock+unity | Apache-2.0 | — | `coroutines` |
| `org.jetbrains.kotlinx:kotlinx-coroutines-core` | 1.11.0 | mock+unity | Apache-2.0 | — | `coroutines` |
| `org.jetbrains.kotlinx:kotlinx-coroutines-core-jvm` | 1.11.0 | mock+unity | Apache-2.0 | — | `coroutines` |
| `org.jetbrains.kotlinx:kotlinx-coroutines-play-services` | 1.11.0 | mock+unity | Apache-2.0 | — | `coroutines` |
| `org.jetbrains.kotlinx:kotlinx-serialization-bom` | 1.11.0 | mock+unity | Apache-2.0 | — | `serialization` |
| `org.jetbrains.kotlinx:kotlinx-serialization-core` | 1.11.0 | mock+unity | Apache-2.0 | — | `serialization` |
| `org.jetbrains.kotlinx:kotlinx-serialization-core-jvm` | 1.11.0 | mock+unity | Apache-2.0 | — | `serialization` |
| `org.jetbrains.kotlinx:kotlinx-serialization-json` | 1.11.0 | mock+unity | Apache-2.0 | — | `serialization` |
| `org.jetbrains.kotlinx:kotlinx-serialization-json-jvm` | 1.11.0 | mock+unity | Apache-2.0 | — | `serialization` |
| `org.jspecify:jspecify` | 1.0.0 | mock+unity | The Apache License, Version 2.0 | — | `annotations` (propia) |
| `unityLibrary/libs/unity-classes.jar` | local | unity | (archivo local sin POM) | — | `unity` |

### T127: clasificación de las dependencias

Cada fila de la tabla anterior nombra la entrada de plan §3 que la cubre por sus prefijos o la entrada propia que recibe: `androidx` (`androidx.`, `org.jetbrains.androidx.` y `org.jetbrains.compose.`), `kotlin` (`org.jetbrains.kotlin:kotlin-stdlib` y `org.jetbrains:annotations`), `coroutines`, `serialization`, `collections`, `koin`, `firebase` (`com.google.firebase:`, `com.google.android.gms:` y `com.google.android.datatransport:`) y `unity` (`unityLibrary/libs/unity-classes.jar`); y, como entradas propias, `stately` (Touchlab), `okio` (Square), `guava` (Google), `javax-inject` (JSR-330) y `annotations` (JSR 305, Error Prone, J2ObjC y JSpecify), todas con Apache 2.0; y, por A-22, `protobuf` (BSD-3-Clause) y `checker` (MIT). Dagger no está en el camino de ejecución. `grep -c "| sin entrada |"` da 0.

**Parada (A-21).** Dos filas tienen una licencia que no es Apache 2.0, ni la OFL 1.1, ni las condiciones de un proveedor:

- `androidx.datastore:datastore-preferences-external-protobuf` 1.2.1: BSD-3-Clause (Protocol Buffers, Google), con su `LICENSE.txt` en `META-INF`;
- `org.checkerframework:checker-qual`: The MIT License, con su `LICENSE.txt` en `META-INF` (la trae Guava).

Como pide la T127, la funcionalidad se paró antes de la T65 y volvió a la spec con una aclaración nueva (A-22) que decidiera cómo se listan y qué texto se reproduce. La aclaración es de David, o de quien tenga su delegación; no la tomó esta revisión (modo rápido, 2026-10-23).

**Reanudación (A-22, 2026-10-23, por delegación de David y con su aprobación del 2026-10-24).** Las dos licencias son permisivas y solo exigen su aviso: cada fila recibe su entrada propia, `protobuf` («Protocol Buffers», Google, BSD-3-Clause) y `checker` («Checker Framework qualifiers», The Checker Framework developers, MIT), cada una con su texto completo en la app y solo para su coordenada. El texto es el `LICENSE.txt` de su `META-INF`; el de Protocol Buffers, que no trae la línea de copyright, va precedido de «Copyright 2008 Google Inc. All rights reserved.», de la licencia de Protocol Buffers. Con eso ninguna fila queda en parada y la T65 sigue.

## Fase 23: comprobaciones en el moto g84

Ejecutadas por el agente, por delegación de David, el 2026-10-23 sobre `9c9a3a6`, en el moto g84 (`ZT322JPN6C`, Android 15, navegación de tres botones). Los scripts están en `evidencia/`: `dispositivo.py` (copia de las ayudas de la 004) y `recorrido.py` (Ajustes, la política, «Acerca de», «Licencias», Apache 2.0 y Nunito, y vuelta con Atrás, comprobando con `pidof` que el proceso no cambia).

### T110: la compilación minimizada

`./gradlew :app:assembleMockDevRelease` (R8 activo), alineada con `zipalign -f 4`, firmada con la clave de depuración (`apksigner sign --ks ~/.android/debug.keystore …`) e instalada con `adb install -r` después de `adb logcat -b crash -c`. `python recorrido.py ZT322JPN6C t110`:

```text
pid 15055
ajustes: t110-ajustes.png pid=15055 OK
ajustes-abajo: t110-ajustes-abajo.png pid=15055 OK
politica: t110-politica.png pid=15055 OK
acerca: t110-acerca.png pid=15055 OK
licencias: t110-licencias.png pid=15055 OK
apache: t110-apache.png pid=15055 OK
ofl: t110-ofl.png pid=15055 OK
vuelta: t110-vuelta.png pid=15055 OK
vuelve a Ajustes: sí
```

`adb logcat -b crash -d | grep -c makisimi` da 0. Capturas: [Ajustes](evidencia/t110-ajustes.png), [Ajustes abajo](evidencia/t110-ajustes-abajo.png), [política](evidencia/t110-politica.png), [Acerca de](evidencia/t110-acerca.png), [Licencias](evidencia/t110-licencias.png), [Apache 2.0](evidencia/t110-apache.png), [Nunito (OFL)](evidencia/t110-ofl.png) y [vuelta a Ajustes](evidencia/t110-vuelta.png).

## Fase 23: comprobaciones en los emuladores `maki_x86_64_55in` y `maki_x86_64_api26`

Cada uno se arrancó en frío (`-no-snapshot-load`), de uno en uno, como `emulator-5554`, y se paró al terminar. El emulador `maki_x86_64_55in` ejecuta Android 16 (API 36), con una pantalla de 1080 × 2160 a 440 ppp. El de `maki_x86_64_api26` ejecuta Android 8.0. En este último, `connectedMockDevDebugAndroidTest` no llega a instalar la app: falla con `INSTALL_FAILED_ALREADY_EXISTS` o con un error vacío, y aun así termina con «BUILD SUCCESSFUL». Por eso sus clases se ejecutan con `adb install -r -t` de los dos APK y `adb shell am instrument -w -r -e class com.makisimi.app.<Clase> com.makisimi.app.dev.test/androidx.test.runner.AndroidJUnitRunner`.

### Letra grande en `maki_x86_64_55in` (T34, T35, T95, T96 y T119)

`FontScaleTest` pasa los 20 casos, sin saltadas, entre ellos «alDoscientosLaPantallaAvatarNoDesbordaYNadaPasaBajoElEscenario» (T34), «alCientoTreintaYAlDoscientosAjustesNoCortaElTemaNiPasaBajoLaPildora» y «alCientoTreintaYAlDoscientosAcercaDeLicenciasYLosDocumentosSeLeenEnteros» (T95): [FontScaleTest-maki_x86_64_55in.xml](evidencia/FontScaleTest-maki_x86_64_55in.xml). Se repitió en `dcf6277`, después de `f0979a5` (`MakiOptionRow`) y de `7aedc81`, con el mismo resultado; las tres clases de Android 8.0 también se repitieron en `dcf6277`, en verde.

### Android 8.0: `SystemThemeTest`, `AboutTest` y `LegalDocumentTest` (T57, T87, T89, T96 y T119)

Resultado final: [instrumentadas-maki_x86_64_api26.txt](evidencia/instrumentadas-maki_x86_64_api26.txt). `SystemThemeTest` da 6 pruebas: 4 pasan y 2 se saltan con «simular el teléfono en claro necesita API 31». `AboutTest` da 14: 13 pasan y se salta «conElDialogoDeCopiarAbiertoElCambioDeModoDelTelefonoLoRecoloreaSinCerrarlo», con «simular el modo del teléfono necesita API 31». `LegalDocumentTest` pasa las 5. En el camino aparecieron tres fallos:

- **Error de la app, el aviso de copiar en cola.** «copiarMuestraElAvisoPropioSoloHastaAndroid12» fallaba siempre en `assertOwnNotice("Enlace copiado")` (AboutTest.kt:298), por `ComposeTimeoutException` a los 10 000 ms. El segundo aviso esperaba en la cola de `SnackbarHostState` a que se cerrara «Dirección copiada». Lo arregla `cf77bef`: el aviso nuevo cierra el que se ve.
- **Espera de las pruebas.** Con el emulador cargado, `openSettings()` pulsaba la píldora antes de que la puerta de arranque compusiera el contenido. Fallaban 10 de 14 en `AboutTest` y 1 en `SystemThemeTest`, con «could not find any node that satisfies: (TestTag = 'main_dock_item_Settings')». Lo arregla `afd1106`, que solo añade una espera.
- **Error de la app, las barras tras un cambio de configuración (hallado en la T115).** Con «Oscuro» elegido, cambiar `font_scale` devolvía las dos barras a los iconos oscuros del teléfono: `mLastSystemUiFlags` pasaba de `0x8708` a `0xa718`. La causa está en `enableEdgeToEdge`, que solo registra su oyente de configuración en la primera llamada, con el modo del teléfono. «conOscuroElegidoCambiarLaLetraDelSistemaDejaLosIconosDeLasBarrasClaros» (nueva) falló primero, con «iconos de la barra de estado», y pasa con `77054b2`, el arreglo que otro agente hizo a la vez por el modo noche.

### T115: arranque, barras y avisos de copia en Android 8.0

`test -d core/unity/unityLibrary && test -f app/google-services.json` termina con 0. Capturas, todas con `mockDevDebug`:

- **Arranque en frío con «Oscuro»:** la [grabación](evidencia/t115-arranque-frio-oscuro.mp4) y sus [fotogramas a 4 por segundo](evidencia/t115-arranque-frio-oscuro-fotogramas.png). Tras el splash del teléfono, el primer fotograma de la app ya es oscuro. `am start -W` midió `TotalTime: 1687`.
- **«Sistema» en claro:** [t115-sistema-en-claro.png](evidencia/t115-sistema-en-claro.png).
- **Barras con tres botones:** con «Claro», los iconos son oscuros en las dos barras, también en la de navegación ([t115-barras-claro.png](evidencia/t115-barras-claro.png)); con «Oscuro», son claros ([t115-barras-oscuro.png](evidencia/t115-barras-oscuro.png)).
- **Avisos propios con la letra del sistema al 200 %:** [«Dirección copiada»](evidencia/t115-aviso-direccion-copiada-200.png) y [«Enlace copiado»](evidencia/t115-aviso-enlace-copiado-200.png). Antes y después, `font_scale` vale 1.0.
- **Observación sin arreglo:** al 200 %, la insignia de entorno «dev · simulado · 1.0.0 (1)», que solo sale fuera de prod, tapa parte del título «Acerca de». No es de la 005 y queda para David.

### T116: respaldos sin tienda, sin correo y sin navegador en Android 8.0

Manejadores antes de empezar, según `cmd package query-activities`:

| Intención | Manejadores |
|---|---|
| `ACTION_VIEW` sobre `https://example.com/maki-simi/privacidad` | 2: `com.android.chrome` y `org.chromium.webview_shell` |
| `ACTION_VIEW` sobre `market://details?id=com.makisimi.app` | ninguno (imagen `google_apis`, sin Play Store) |
| `ACTION_SENDTO` sobre `mailto:` | 1: `com.google.android.gm` |

Resultados:

- **«Valorar» sin tienda (RF-018):** intenta `market://` y, al no haber tienda, abre `https://play.google.com/store/apps/details?id=com.makisimi.app`. Lo muestran el registro de `ActivityManager` y la captura de Chrome en la ficha web ([t116-valorar-sin-tienda-ficha-web.png](evidencia/t116-valorar-sin-tienda-ficha-web.png)). La ficha da 404 porque la app aún no está publicada.
- **Sin correo (RF-017):** con `pm disable-user --user 0 com.google.android.gm`, el diálogo dice «No hay ninguna app de correo» y muestra `contacto@example.com`, «Copiar» y «Cerrar» ([t116-sin-correo-dialogo.png](evidencia/t116-sin-correo-dialogo.png)).
- **Sin tienda ni navegador (RF-021):** con Chrome y `webview_shell` también desactivados, «Valorar» muestra «No se pudo abrir la ficha de la app», el enlace, «Copiar» y «Cerrar» ([t116-sin-tienda-ni-navegador-dialogo.png](evidencia/t116-sin-tienda-ni-navegador-dialogo.png)).
- **Sin navegador (RF-016):** «Ver la versión publicada» muestra «No hay ningún navegador», `https://example.com/maki-simi/privacidad`, «Copiar» y «Cerrar» ([t116-sin-navegador-politica-dialogo.png](evidencia/t116-sin-navegador-politica-dialogo.png)).
- **Al terminar:** `pm enable` de los tres, y la misma consulta los muestra de vuelta (final de [instrumentadas-maki_x86_64_api26.txt](evidencia/instrumentadas-maki_x86_64_api26.txt)). `com.google.android.webview` vuelve a quedar desactivado por la lógica de respaldo de WebView, que usa Chrome, como al empezar. No se tocó ninguna app del moto g84.

## Fase 23: comprobaciones en el Samsung S24 Ultra (en lugar de `maki_x86_64_api36`)

Desde el 2026-10-23, a petición de David, el Samsung S24 Ultra (`RFCXB0V6W0M`, SM-S928B, Android 16, API 36, navegación por gestos, 1080 × 2340 a 450 ppp, es decir, 384 × 832 dp) sustituye al emulador `maki_x86_64_api36`. Las ejecutó el agente, por delegación de David. `show_ime_with_hard_keyboard` ya valía 1, `font_scale` 1.0 y el modo noche «no»: no se cambió ningún ajuste del teléfono. Otros agentes compilaban y probaban a la vez en el mismo clon, y una `connectedMockDevDebugAndroidTest` con `ANDROID_SERIAL=RFCXB0V6W0M` se cortó a las 189 pruebas, igual que otra `am instrument` lanzada desde el PC. Por eso la suite se ejecuta con `adb install -r -t` de los dos APK y `am instrument -w -r` lanzado con `nohup` en el propio teléfono, con la salida en `/data/local/tmp`.

### Fallos del primer recorrido y su arreglo

Sobre `9c9a3a6` fallaban 4 de 318 pruebas. Las cuatro venían de la pantalla, más baja y más estrecha que la del moto g84:

- **Error de la app, las marcas de `MakiOptionRow` al 200 %.** «alDoscientosLaPantallaAvatarNoDesbordaYNadaPasaBajoElEscenario» (`FontScaleTest`) fallaba con ««Lucía» se lee entero: … tamaño 27 x 584 … líneas 5». Las marcas «Predeterminado» y «Actual» se quedaban con el ancho de la fila, y el título se partía letra a letra. Lo arregla `f0979a5`: las marcas siguen a la derecha mientras el texto tenga sitio para su palabra más larga y, si no, bajan debajo de él. Escritas antes, «conLaLetraAl200EnUnaFilaEstrechaLasMarcasBajanDebajoDelTextoSinPartirPalabras» (nueva) falló con ««Lucía» se lee en una línea expected:<1> but was:<5>» y pasa con el arreglo. «conLaLetraNormalLasMarcasSiguenAlLadoDelTexto» (nueva) asegura que con la letra normal nada cambia. Las dos están en `MakiComponentsTest`, con una fila de 352 dp.
- **Espera de las pruebas, lo guardado en DataStore.** «desactivarLaVidaEnReposoDeshabilitaLaIntensidad» y «lasMuestrasDelFondoTienenNombreYElegirArenaLaGuarda» (`AvatarSettingsTest`) comprobaban el interruptor y la muestra justo después del toque. Los dos controles enseñan el valor que vuelve del DataStore, que escribe fuera del hilo de la UI y Compose no espera. En el S24 tardó 135 ms, medidos con un registro temporal, y la aserción llegaba antes. Ahora esperan al estado guardado (`7aedc81`). Es una suposición de tiempo de la prueba, no un fallo del emulador ni de la app: las aserciones no cambian.
- **Suposición de pantalla alta.** «laTarjetaAcercaDeEsUnBotonQueAbreAcercaDe» (`SettingsTest`) pulsaba la tarjeta tras `performScrollTo`. Con 832 dp de alto, eso la deja bajo la píldora, y el toque llegaba a ella. Ahora usa `scrollAboveDock`, como las demás (`7aedc81`).

### Suite completa en el S24 (T18, T35, T49, T125, T57, T63, T77, T83, T89, T94 y T96)

Sobre `7aedc81` termina `OK (322 tests)`, sin fallos ni saltadas: en la API 36 ningún `assume` se salta. Por clases, en [instrumentadas-s24-RFCXB0V6W0M.txt](evidencia/instrumentadas-s24-RFCXB0V6W0M.txt). En el mismo commit terminan sin errores `./gradlew test lint detekt`, `./gradlew -p build-logic test`, `check_design_tokens.py`, `check_forbidden_imports.py`, `audit_modules.py` (25 módulos) y `audit_security.py` (337 archivos). `git grep --untracked -n "setApplicationNightMode" -- app/src/main feature core` y `git grep --untracked -n "AnalyticsTracker" -- feature/settings/presentation/src/main` no devuelven nada. `MainActivityMockTest` pasa sin cambios.

- **T44:** «elegirOscuroPintaLaAppEnOscuroEnMenosDeUnSegundoSinRecrearLaActividad» pasa. `adb logcat -d -s SettingsTest` da `I SettingsTest: elegir Oscuro pinta la app en oscuro en 198 ms`, dentro del plazo de 3 000 ms y del de 1 000 ms del moto.
- **T55 y T56:** pasan las 6 de `SystemThemeTest`, entre ellas «conElTelefonoEnClaroYOscuroElegidoLosIconosDeLasBarrasSonClaros», «conClaroElegidoLosIconosDeLasBarrasSonOscuros» y «conOscuroGuardadoElPrimerFotogramaDelContenidoYaEsOscuro».
- **T94:** pasan «volverALaSeccionReabreLicenciasYAtrasVuelveAAcercaDeYAAjustes» y «cadaPantallaDeAjustesMantieneLaPildoraEnAjustes».

La pasada verde del moto g84 (317 de 318, una saltada) es de `9c9a3a6`, anterior a `f0979a5`, `7aedc81`, `cf77bef`, `afd1106` y `77054b2`. Queda volver a pasar en él al menos `MakiComponentsTest`, `AvatarSettingsTest`, `SettingsTest` y `FontScaleTest`, o la suite entera, sobre el `develop` de hoy.

### T108: las pantallas en claro y en oscuro con el motor real

`test -d core/unity/unityLibrary && test -f app/google-services.json` termina con 0. `unityDevDebug` en el moto g84, con los datos borrados; `python recorrido.py ZT322JPN6C t108-claro --tema Claro` y `… t108-oscuro --tema Oscuro` (el tema se elige en la app, en Ajustes), las dos con «vuelve a Ajustes: sí» y el mismo pid en cada paso.

| Pantalla | Claro | Oscuro |
|----------|-------|--------|
| Ajustes | [arriba](evidencia/t108-claro-ajustes.png), [abajo](evidencia/t108-claro-ajustes-abajo.png) | [arriba](evidencia/t108-oscuro-ajustes.png), [abajo](evidencia/t108-oscuro-ajustes-abajo.png) |
| Acerca de | [captura](evidencia/t108-claro-acerca.png) | [captura](evidencia/t108-oscuro-acerca.png) |
| Licencias | [captura](evidencia/t108-claro-licencias.png) | [captura](evidencia/t108-oscuro-licencias.png) |
| Política de privacidad | [captura](evidencia/t108-claro-politica.png) | [captura](evidencia/t108-oscuro-politica.png) |
| Apache License 2.0 | [captura](evidencia/t108-claro-apache.png) | [captura](evidencia/t108-oscuro-apache.png) |
| SIL Open Font License 1.1 (además) | [captura](evidencia/t108-claro-ofl.png) | [captura](evidencia/t108-oscuro-ofl.png) |

Diferencias con `specs/012-identidad-visual/bocetos/Ajustes.dc.html`, para la revisión de David:

1. La tarjeta del boceto «Avatar» (avatar actual con «Cambiar», «Velocidad» y «Encuadre») es en la app una fila «Avatar · Apariencia, brillo y batería» que abre la pantalla de la 004 (A-04, como estaba previsto).
2. «Privacidad» lleva además la explicación de A-15 y el enlace «Política de privacidad», que el boceto no tiene.
3. La tarjeta de la versión dice «Maki Simi 1.0.0 (1)», con el código de versión, donde el boceto dice «Maki Simi 1.0.0»; es pulsable y lleva el chevrón hacia «Acerca de».
4. La etiqueta de entorno («dev · real · 1.0.0 (1)», solo en dev y qa) se superpone al título largo de los documentos («Apache License 2.0», «SIL Open Font License 1.1»), que queda tapado por el final. En prod no hay etiqueta.

La pantalla Avatar de la 004 con la letra del sistema al 200 % (`font_scale` 1.0 antes y después): [encuadre](evidencia/t108-avatar-200-encuadre.png), [vida en reposo, brillo y batería](evidencia/t108-avatar-200-modos.png) y [final con «Restablecer apariencia»](evidencia/t108-avatar-200-final.png). En los 1 080 px del moto g84 los tres chips de «Encuadre» y de «Batería» caben en una línea sin cortarse, así que aquí no bajan de línea; el salto de línea lo enseña `maki_x86_64_55in` (T34). Ningún texto queda cortado y «Restablecer apariencia» sube por encima de la píldora al desplazar.

Al volver la letra al 100 % con la app abierta, las barras pasaban al modo del teléfono aunque el tema elegido fuese «Oscuro» (iconos oscuros sobre fondo oscuro y barra de navegación clara). Pasaba con cualquier cambio de configuración (también con `cmd uimode night no`) y también en `mock`: `enableEdgeToEdge` solo registra su oyente de configuración en la primera llamada, la de `onCreate`, que seguía el modo del teléfono. Lo corrige `77054b2` (`fix(app)`, `SystemBars`), con «conOscuroElegidoCambiarElModoDelTelefonoNoDevuelveLasBarrasAlSistema» en `SystemThemeTest`, en rojo antes («iconos claros en la barra de estado») y en verde después en el moto g84 junto al resto de la clase (6 de 6). Ese commit lleva también «conOscuroElegidoCambiarLaLetraDelSistemaDejaLosIconosDeLasBarrasClaros», que otro agente había escrito en paralelo para el mismo fallo y que pasa con la corrección.

### T109: el tema con una frase en curso y el arranque en frío con «Oscuro»

`python tema-motor.py ZT322JPN6C` con `unityDevDebug` (con la corrección de las barras), el tema en «Sistema» y el teléfono en `Night mode: no` (apuntado antes y comprobado después). Registro completo en [logs/t109.txt](evidencia/logs/t109.txt); grabación de la frase en [t109-frase.mp4](evidencia/t109-frase.mp4).

La frase es «Hola David.» doce veces y «Gracias» (73 señas, con «David» deletreado, unos 43 s). Al pulsar «Traducir» el escenario anuncia «Signando «Hola»»; mientras signa se pasa por Claro, Oscuro y Sistema y se cambia el modo del teléfono a oscuro y a claro. Al volver al traductor, el avatar sigue signando y el escenario llega a «Signando «Gracias»», la última palabra, y después a «Avatar en reposo»: la frase no se corta.

| Paso | Captura | `apr=` de la ventana de Maki Simi |
|------|---------|-----------------------------------|
| frase en curso (Sistema, teléfono claro) | [captura](evidencia/t109-frase-en-curso.png) | `LIGHT_STATUS_BARS LIGHT_NAVIGATION_BARS` |
| Claro | [captura](evidencia/t109-claro.png) | `LIGHT_STATUS_BARS LIGHT_NAVIGATION_BARS` |
| Oscuro | [captura](evidencia/t109-oscuro.png) | (ninguna) |
| Sistema | [captura](evidencia/t109-sistema.png) | `LIGHT_STATUS_BARS LIGHT_NAVIGATION_BARS` |
| Sistema, teléfono en oscuro | [captura](evidencia/t109-telefono-oscuro.png) | (ninguna) |
| Sistema, teléfono en claro | [captura](evidencia/t109-telefono-claro.png) | `LIGHT_STATUS_BARS LIGHT_NAVIGATION_BARS` |
| vuelta al traductor | [captura](evidencia/t109-vuelta-traductor.png) | `LIGHT_STATUS_BARS LIGHT_NAVIGATION_BARS` |
| arranque en frío con Oscuro | [captura](evidencia/t109-frio-oscuro.png) | (ninguna) |

En todos los pasos el extracto dice `isVisible=true` y `Requested non-default-visibility types: captionBar`: en Android 15, `dumpsys` solo lista los tipos que no están en su visibilidad de serie, así que `statusBars` y `navigationBars` siguen visibles (solo la barra de título, que no se usa, está oculta). La línea `vsysui=LIGHT_NAVIGATION_BAR`, el campo antiguo de `systemUiVisibility`, no cambia con el tema; manda `apr=`, que es lo que pinta el sistema, y las capturas lo confirman.

Arranque en frío con «Oscuro» (`am force-stop com.makisimi.app.dev` y `am start`), grabado en [t109-frio-oscuro.mp4](evidencia/t109-frio-oscuro.mp4): el splash sigue al teléfono (verde, en claro), y la primera pantalla de la app, con «Preparando el avatar…», ya es oscura. Al terminar, el tema vuelve a «Sistema» y el teléfono sigue en `Night mode: no`.

### T112, T137, T138 y T139: las otras apps de verdad

`test -d core/unity/unityLibrary && test -f app/google-services.json` termina con 0. `python externas.py ZT322JPN6C` con `unityDevDebug`; registro en [logs/externas.txt](evidencia/logs/externas.txt). Cada acción se pulsa con dos toques seguidos (dos `input tap` en el mismo `adb shell`), grabados, y se cuentan las líneas `START u0` que pide Maki Simi (su uid) hacia otra app y las actividades de destino en la pila. Las redirecciones internas de la otra app (Play Store pasa de `MarketDeepLinkHandlerActivity` a su `MainActivityPrivate`) no cuentan, porque las pide su uid.

| Tarea | Acción | `START u0` desde Maki Simi | Destino en la pila | Resultado | Captura y grabación |
|-------|--------|----------------------------|--------------------|-----------|---------------------|
| T112 | «Enviar sugerencia o reportar un problema» | 1 (`SENDTO`, `mailto:`, Gmail) | 1 `ComposeActivityGmailExternal` | Para: `contacto@example.com`; asunto «Maki Simi 1.0.0 (1) · motorola moto g84 5G · dev · unity»; cuerpo vacío | [captura](evidencia/t112-destino.png), [grabación](evidencia/t112-dos-toques.mp4) |
| T137 | «Valorar» | 1 (`VIEW`, `market://details/...`, Play Store) | 1 `com.android.vending` | «No se encontró el elemento.»: la ficha no existe antes de publicar (A-14) | [captura](evidencia/t137-destino.png), [grabación](evidencia/t137-dos-toques.mp4) |
| T138 | «Compartir» | 1 (`CHOOSER`) | 1 `ChooserActivityLauncher` | el selector muestra el texto; elegido Gmail, el cuerpo es «Maki Simi: traduce a Lengua de Señas Peruana con un avatar» y, en la línea siguiente, `https://play.google.com/store/apps/details?id=com.makisimi.app` | [selector](evidencia/t138-destino.png), [texto en Gmail](evidencia/t138-texto-en-gmail.png), [grabación](evidencia/t138-dos-toques.mp4) |
| T139 | «Ver la versión publicada» (política) | 1 (`VIEW`, `https://example.com/...`, Chrome) | 1 `com.android.chrome` | barra de direcciones `example.com/maki-simi/privacidad` | [captura](evidencia/t139-destino.png), [grabación](evidencia/t139-dos-toques.mp4) |

Android oculta en `START u0` la ruta de `market://`; que la URI es `market://details?id=com.makisimi.app` (el id de la tienda, no el de dev) lo fija `StoreLinkTest` en JVM, y Play Store abre su página de «no encontrado» para ese id. Solo hay un cliente de correo en el moto g84 (`cmd package query-activities -a android.intent.action.SENDTO -d mailto:` devuelve solo Gmail), así que no se probó otro. Cada redacción de Gmail se descarta al terminar («Más opciones», «Descartar»): no queda ningún borrador en la cuenta.

**Redactar, Inicio, icono (plan §8, H-65).** Con la redacción abierta ([captura](evidencia/t112-redactando.png)), Inicio y la intención del icono (`am start` MAIN/LAUNCHER con `0x10200000`, la que manda el lanzador), Maki Simi vuelve a primer plano ([captura](evidencia/t112-tras-icono.png), [grabación](evidencia/t112-inicio-icono.mp4)). La redacción no se pierde: Gmail la abre con `flg=0x10080000` (`NEW_TASK` y `NEW_DOCUMENT`) en su propia tarea, `com.google.android.gm.compose`, así que `singleTask` no la cierra y sigue en Recientes. Lo que plan §8 acepta perder no pasa con Gmail; puede pasar con otro cliente que abra la redacción dentro de la tarea de Maki Simi.

Nota del moto g84: `monkey`, que se usó en una primera pasada para simular el icono, enciende el giro automático al terminar (`accelerometer_rotation` pasa a 1). Los scripts usan `am start` y el registro apunta el giro antes y después (0 y 0).

### T113: volver tras girar en otra app y tras cerrar el proceso

`python volver.py ZT322JPN6C` con `unityDevDebug`; registro en [logs/t113.txt](evidencia/logs/t113.txt).

- **Girar en el navegador.** Desde la política, «Ver la versión publicada» abre Chrome; con el giro automático apagado, `settings put system user_rotation 1` lo pone en apaisado ([captura](evidencia/t113-chrome-apaisado.png), 2400 × 1080), se devuelve a 0 y Atrás vuelve a Maki Simi: en vertical y en la política ([captura](evidencia/t113-vuelta-politica.png)). `pidof com.makisimi.app.dev` da 9289 antes y después. Al abrir el traductor, el escenario no muestra el indicador de carga del motor ([captura](evidencia/t113-vuelta-traductor.png)). Grabación desde antes de girar hasta después de volver: [t113-giro.mp4](evidencia/t113-giro.mp4).
- **Cerrar el proceso.** Con la app en segundo plano, `am kill com.makisimi.app.dev` deja el proceso sin pid y volver por la intención del icono reabre la misma pantalla, con los mismos textos visibles (100 % en las cuatro, también la posición del texto de la política):

| Pantalla | Antes | Después | pid |
|----------|-------|---------|-----|
| Licencias | [captura](evidencia/t113-licencias-antes.png) | [captura](evidencia/t113-licencias-despues.png) | 10075 → sin proceso → 10684 |
| Acerca de | [captura](evidencia/t113-acerca-antes.png) | [captura](evidencia/t113-acerca-despues.png) | 10684 → sin proceso → 11091 |
| Política de privacidad | [captura](evidencia/t113-politica-antes.png) | [captura](evidencia/t113-politica-despues.png) | 11091 → sin proceso → 11449 |
| Apache License 2.0 | [captura](evidencia/t113-apache-antes.png) | [captura](evidencia/t113-apache-despues.png) | 11449 → sin proceso → 12138 |

`accelerometer_rotation` y `user_rotation` dan 0 y 0 antes y después.

### T118: la política y una licencia en modo avión

`python avion.py ZT322JPN6C` ([registro](evidencia/logs/t118.txt)): `airplane_mode_on` da 0 antes, 1 con `cmd connectivity airplane-mode enable` y 0 después de `disable`. En modo avión, la política muestra «Política de privacidad», «Versión del 22 de octubre de 2026» y el primer apartado, «Quién hace Maki Simi» ([captura](evidencia/t118-politica-avion.png)), y «Licencias» abre el texto de Nunito, la SIL Open Font License 1.1 ([captura](evidencia/t118-nunito-avion.png)).

### T117 y T140: la analítica con el motor real

`./analitica.sh ZT322JPN6C` (con `analitica.py` para los pasos en la app) y `unityDevDebug`: `debug.firebase.analytics.app` en `com.makisimi.app.dev`, `log.tag.FA` y `log.tag.FA-SVC` en `VERBOSE`, `logcat -c` y los datos borrados, así que el consentimiento empieza desconocido (el interruptor sale apagado). Salida en [logs/analitica-salida.txt](evidencia/logs/analitica-salida.txt); los volcados de `logcat -d -v time -s FA FA-SVC` en `logs/analitica-sesion-1.txt` a `-3.txt` (cada uno contiene al anterior; el identificador de la instancia va redactado).

Todas las líneas «Logging event» de la sesión:

```text
10-23 15:39:19.797 V/FA-SVC  (17575): Logging event: origin=auto,name=first_open(_f),…
10-23 15:39:19.839 V/FA-SVC  (17575): Logging event: origin=auto,name=session_start(_s),…
10-23 15:40:29.647 V/FA-SVC  (17575): Logging event: origin=app,name=setting_changed,params=Bundle[{setting_value=dark, ga_event_origin(_o)=app, setting=theme}]
10-23 15:40:35.026 V/FA-SVC  (17575): Logging event: origin=app,name=setting_changed,params=Bundle[{setting_value=light, ga_event_origin(_o)=app, setting=theme}]
```

- **T117, conceder.** `Setting app measurement enabled (FE): true` a las 15:39:19.686, al conceder en Ajustes; la marca del guion es 15:39:24.000, después de comprobar el interruptor. Desde que se concede hasta los 60 s sin tocar nada después de la marca solo salen `first_open` y `session_start`, ambos `origin=auto`; ningún `app_opened` ni `setting_changed` (`logs/analitica-t117-60s.txt`, 0 líneas tras la marca). Elegir «Oscuro» y «Claro» deja dos `setting_changed` con `setting=theme` y `setting_value` `dark` y `light` ([captura](evidencia/t117-claro-con-consentimiento.png)). **DebugView (2026-10-23):** David lo comprobó en la consola de Firebase con el moto g84 en modo de depuración (`debug.firebase.analytics.app com.makisimi.app.dev`, `unityDevDebug` de HEAD, consentimiento concedido en Ajustes): el dispositivo aparece con `first_open`, `session_start` y dos `setting_changed` (`theme`, `dark` y después `light`). Logcat del mismo recorrido: `first_open(_f)`, `session_start(_s)`, `setting_changed setting=theme setting_value=dark` y `setting_changed setting=theme setting_value=light`. Sin capturas de la consola: queda su comprobación directa.
- **T140, desactivar.** `Setting app measurement enabled (FE): false` a las 15:40:53.519; marca 15:40:57.000. Después se cambia el tema dos veces (Oscuro y Sistema), se traduce «Hola David», se reproduce «hola» en Catálogo › Saludos, se pasa por Traductor, Catálogo y Ajustes, «Acerca de», «Licencias» y la política, y se esperan 60 s: 0 líneas «Logging event» tras la marca (`logs/analitica-t140-60s.txt`), y Firebase registra cuatro veces `Event not sent since app measurement is disabled`. En toda la sesión hay 0 `screen_view` (D-19). La ejecución sin saltar de «desactivarYReactivarLaAnaliticaCambiaElIdentificadorDeLaInstalacion» (T54), en el moto g84 con `app/google-services.json`: [logs/t54-moto-g84.xml](evidencia/logs/t54-moto-g84.xml), 1 prueba, 0 fallos, 0 saltadas. Al terminar, `debug.firebase.analytics.app` vuelve a `.none.`, `pm clear` borra los datos y Ajustes muestra «Compartir estadísticas de uso» desactivado y «Sistema» marcado ([captura](evidencia/t140-ajustes-tras-borrar.png)).

### T111: las cuatro pantallas con TalkBack

Lo ejecutó el agente, por delegación de David, con `unityDevDebug` y TalkBack 17.1 en el moto g84. Guion: `talkback.py` (y su segunda pasada `talkback.py ZT322JPN6C pistas`), con `teclado_hid.py`.

**Cómo se maneja TalkBack desde adb.** Los toques inyectados con `input` no pasan por la exploración táctil de TalkBack, y el panel táctil no se puede escribir desde `adb shell`. Por eso el guion registra un teclado HID virtual con la herramienta `hid` de Android (`/dev/uhid`, al que llega el grupo `uhid` de `shell`) y recorre cada pantalla con el atajo de TalkBack Alt+→ (siguiente elemento). Las pantallas se abren con toques inyectados, que van directos a la app. Con «Mostrar respuesta hablada» activado (se ve abajo en cada grabación) y el «Modo de diagnóstico» de TalkBack, que deja en logcat cada frase (`SpeechControllerImpl: Speaking fragment text=…`), los registros `logs/t111-*.txt` guardan lo anunciado, en orden y con su hora. El modo de diagnóstico pinta además unos recuadros de depuración en la grabación. Como la navegación es por teclado, TalkBack dice las pistas en su forma de teclado, «Presiona Alt + Enter para …», en lugar de «Presiona dos veces para …», que es la del dedo. La parte de la app, la etiqueta («abrir la tienda»…), es la misma en los dos casos.

| Paso | Lo anunciado (extracto literal) | Registro y grabación |
|------|--------------------------------|----------------------|
| Apartados como encabezados | «Apariencia. Encabezado», «Privacidad. Encabezado», «Acerca de. Encabezado», «Contacto y legal. Encabezado», «Créditos. Encabezado», «Licencias. Encabezado», «Política de privacidad. Encabezado», «Quién hace Maki Simi. Encabezado»… | [ajustes](evidencia/logs/t111-ajustes.txt), [acerca](evidencia/logs/t111-acerca.txt), [licencias](evidencia/logs/t111-licencias.txt), [política](evidencia/logs/t111-politica.txt) |
| El tema, un grupo de tres con la marcada | «Sin seleccionar. Claro. Botón de selección. 1 de 3. En la lista. 3 elementos», «Seleccionado. Oscuro. Botón de selección. 2 de 3», «Sin seleccionar. Sistema. Botón de selección. 3 de 3» | [t111-ajustes.mp4](evidencia/t111-ajustes.mp4) |
| El interruptor con su nombre, su apoyo y su estado | «Desactivado. Compartir estadísticas de uso. Nunca el texto que traduces. Cambiar» | ídem |
| La tarjeta «Acerca de», un solo nodo y botón | «Acerca de. Maki Simi 1.0.0 (1). Catálogo dbc15dc9 · señas pendientes de validar con hablantes de LSP. Botón» | ídem |
| Las filas, un nodo cada una y botones | «Política de privacidad. Botón», «Enviar sugerencia o reportar un problema. Botón», «Valorar. Botón», «Compartir. Botón», «Licencias. Botón» | [t111-acerca.mp4](evidencia/t111-acerca.mp4) |
| Valorar, el correo y compartir con su acción | «Valorar. Botón» y «Presiona Alt + Enter para abrir la tienda»; «Enviar sugerencia o reportar un problema. Botón» y «Presiona Alt + Enter para abrir el correo»; «Compartir. Botón» y «Presiona Alt + Enter para elegir con qué app compartir» | [registro](evidencia/logs/t111-acerca-pistas.txt), [t111-acerca-pistas.mp4](evidencia/t111-acerca-pistas.mp4) |
| «Ver la versión publicada» con su acción | «Ver la versión publicada. Botón» y «Presiona Alt + Enter para abrir el navegador» | [registro](evidencia/logs/t111-politica-final.txt); en el recorrido entero, [t111-politica.mp4](evidencia/t111-politica.mp4) |
| Componentes sin texto en «Licencias», sin papel de botón | «Unity. Unity Technologies · Condiciones de Unity» y «Personajes de Mixamo. Adobe · Condiciones de Adobe Mixamo», sin «Botón»; las que abren su texto, con «Botón» («Kotlin. JetBrains s.r.o. · Apache 2.0. Botón») | [t111-licencias.mp4](evidencia/t111-licencias.mp4) |

En la primera pasada de la política, la pista de «Ver la versión publicada» no sonó, porque TalkBack desplazó la lista para llevar el foco al botón. Más tarde se oyó un «Presiona Alt + Enter para activar», que era de otro elemento, al desconectarse el teclado. La tercera pasada, con la lista ya abajo y 4,5 s por elemento, la oye entera.

Al terminar, TalkBack queda apagado (`enabled_accessibility_services` da `null` y `accessibility_enabled`, 0, como antes). «Mostrar respuesta hablada» y el «Modo de diagnóstico» vuelven a desactivarse en la configuración de TalkBack, y el tema vuelve a «Sistema». Si David quiere oír las pistas con la forma del dedo («Presiona dos veces para…»), basta con repasar con el dedo «Valorar», el correo, compartir y «Ver la versión publicada». Es la única parte que el agente no puede hacer.

### T136 y T114: cierre de las fases del motor real y de las otras apps en el moto g84

- **Suite instrumentada en el moto g84** sobre `257bc0f` (`ANDROID_SERIAL=ZT322JPN6C ./gradlew :app:connectedMockDevDebugAndroidTest`, `BUILD SUCCESSFUL in 10m 46s`): 322 pruebas en 44 clases, 321 en verde y 1 saltada por su `assume` («laTarjetaQueApareceConElTecladoDeLaHojaAbiertoQuedaCentradaEnElEscenarioAlCerrarse», de `StageErrorPopupTest`, porque en el moto la tarjeta centrada baja del teclado). Informe en [logs/suite-moto-g84.xml](evidencia/logs/suite-moto-g84.xml). Entran `SystemThemeTest` con la prueba nueva de las barras, `SettingsTest`, `AboutTest`, `LegalDocumentTest`, `MakiComponentsTest`, `AvatarSettingsTest` y `FontScaleTest`: es la parte del moto g84 de las T18, T34, T35, T44, T49, T55, T56, T57, T63, T77, T83, T87, T89, T94, T95, T96, T119 y T125, que siguen pendientes de los otros dispositivos.
- `./gradlew test lint detekt` sobre `257bc0f`: `BUILD SUCCESSFUL`. `validate.py --feature 005`: 0 errores.
- **Estado del teléfono al terminar, como al empezar:** `cmd uimode night` da `Night mode: no`, `font_scale` 1.0, TalkBack apagado (`enabled_accessibility_services` `null` y `accessibility_enabled` 0, con «Mostrar respuesta hablada» y el «Modo de diagnóstico» otra vez desactivados), `accelerometer_rotation` 0 y `user_rotation` 0, `airplane_mode_on` 0, `debug.firebase.analytics.app` `.none.` y `log.tag.FA` y `log.tag.FA-SVC` vacíos. No se desactivó ninguna app del moto g84 y no queda ningún borrador de Gmail.
- `git status --short` solo muestra archivos de `specs/005-ajustes-y-acerca-de/`. Las capturas, grabaciones y extractos de las T108 a la T113, de la T137 a la T139 y de las T117, T118 y T140 están enlazados en sus apartados.
- La implementación se detiene aquí con esta evidencia hasta el visto bueno de David.

## Fase 23: comprobaciones de cierre

### T141: la página de la política, la guardia del bundle de tienda y el assemble de prod con los marcadores

Ejecutadas por el agente, por delegación de David, el 2026-10-23 sobre `8950fe1`, con A-02 y A-17 todavía en los marcadores de `example.com` (David no ha dado los valores reales).

`python scripts/export_privacy_policy.py` termina con 2 y nombra el correo marcador:

```text
export_privacy_policy: el correo de prod es un marcador (contacto@example.com): da makisimi.prod.contactEmail en gradle.properties o con --contact
exit=2
```

`./gradlew :app:bundleUnityProdRelease` falla en la guardia con el mensaje de plan §5, que nombra las dos propiedades:

```text
> Task :app:verifyProdStoreConfig FAILED

* What went wrong:
Execution failed for task ':app:verifyProdStoreConfig' (registered by plugin 'makisimi.android.application').
> El bundle de tienda de prod necesita makisimi.prod.privacyPolicyUrl y makisimi.prod.contactEmail con valores reales; hoy: makisimi.prod.privacyPolicyUrl es el marcador https://example.com/maki-simi/privacidad; makisimi.prod.contactEmail es el marcador contacto@example.com. Ponlos en gradle.properties o con -P.

BUILD FAILED in 15s
```

`./gradlew :app:assembleMockProdRelease` termina sin errores con los mismos marcadores, sin pasar por `verifyProdStoreConfig` (0 menciones en la salida), y deja `app/build/outputs/apk/mockProd/release/app-mock-prod-release-unsigned.apk`:

```text
BUILD SUCCESSFUL in 55s
496 actionable tasks: 52 executed, 10 from cache, 434 up-to-date
```

### T119: la suite completa y todas las comprobaciones

Ejecutadas por el agente, por delegación de David, el 2026-10-23 sobre `6a41bda` (`develop`, árbol limpio).

**Suites en los dispositivos.** Desde cada pasada verde solo han entrado commits `docs(specs)`: `git diff --stat <commit>..HEAD -- . ':!specs' ':!docs'` no muestra nada desde `7aedc81` (S24 Ultra, `OK (322 tests)`), desde `dcf6277` (`FontScaleTest` en `maki_x86_64_55in` y las tres clases de Android 8.0) ni desde `257bc0f` (moto g84, 321 de 322 y una saltada por su `assume`). Por eso no se repiten y valen las de sus apartados: [S24](#suite-completa-en-el-s24-t18-t35-t49-t125-t57-t63-t77-t83-t89-t94-y-t96), [moto g84](#t136-y-t114-cierre-de-las-fases-del-motor-real-y-de-las-otras-apps-en-el-moto-g84), [letra grande](#letra-grande-en-maki_x86_64_55in-t34-t35-t95-t96-y-t119) y [Android 8.0](#android-80-systemthemetest-abouttest-y-legaldocumenttest-t57-t87-t89-t96-y-t119).

| Comprobación | Resultado |
|---|---|
| `./gradlew test lint detekt` | `BUILD SUCCESSFUL` (al día: sin cambios de código desde la última pasada) |
| `./gradlew -p build-logic test` (y `:convention:test --rerun`) | `BUILD SUCCESSFUL`; 9 pruebas, 0 fallos: `FlavorsBuildTest` 5, `UnityGuardBuildTest` 2 y `RoomPluginBuildTest` 2 |
| `ANDROID_SERIAL=ZT322JPN6C ./gradlew :core:database:connectedDebugAndroidTest` | `BUILD SUCCESSFUL`; 34 pruebas en 3 clases, 0 fallos, 0 saltadas |
| `./gradlew :app:assembleUnityDevDebug` | `BUILD SUCCESSFUL` |
| `python -m unittest discover -s tools/tests` | `Ran 58 tests`, `OK` |
| `python tools/check_versions.py` | 0: «0 versiones fuera de gradle/libs.versions.toml.» |
| `python tools/check_design_tokens.py` | 0 |
| `python tools/check_remote_config.py` | 0 |
| `python tools/check_forbidden_imports.py` | 0 |
| `python tools/check_licenses.py` | 0 |
| `audit_modules.py .` | 0: 25 módulos, 0 errores, 0 avisos |
| `audit_security.py .` | 0: 337 archivos, 0 errores, 0 avisos |
| `git diff --stat f4f5f73..HEAD -- gradle/verification-metadata.xml gradle/libs.versions.toml` | no muestra nada (sin dependencias nuevas, P7) |
| `python .claude/skills/sdd-workflow/scripts/validate.py --feature 005` | 0 errores, 0 avisos |

**Manifiesto fusionado de `mockDevRelease`** (`./gradlew :app:processMockDevReleaseMainManifest`, la comparación que dejó la T10). En la base de la 005 (`f4f5f73`, en un `git worktree` temporal, ya quitado) y en `6a41bda` salen los mismos recuentos: 4 `<uses-permission` (`INTERNET`, `ACCESS_NETWORK_STATE`, `WAKE_LOCK` y `com.makisimi.app.dev.DYNAMIC_RECEIVER_NOT_EXPORTED_PERMISSION`) y 1 `<queries>` (el `VIEW` de `market` de la 001). La 005 solo añade al manifiesto la meta-data de D-19.

**Evidencia enlazada.** Entrada: [T01](#t01-entrada-y-nombres-de-la-004). Identificador de la instalación: [T54](#t54-identificador-de-la-instalación), cuya ejecución sin saltar está en [T140](#t117-y-t140-la-analítica-con-el-motor-real). Dependencias transitivas: [T64](#revisión-de-las-dependencias-transitivas) y [T127](#t127-clasificación-de-las-dependencias). Certificación: [T108](#t108-las-pantallas-en-claro-y-en-oscuro-con-el-motor-real), [T109](#t109-el-tema-con-una-frase-en-curso-y-el-arranque-en-frío-con-oscuro), [T110](#t110-la-compilación-minimizada), [T111](#t111-las-cuatro-pantallas-con-talkback), [T112, T137, T138 y T139](#t112-t137-t138-y-t139-las-otras-apps-de-verdad), [T113](#t113-volver-tras-girar-en-otra-app-y-tras-cerrar-el-proceso), [T114 y T136](#t136-y-t114-cierre-de-las-fases-del-motor-real-y-de-las-otras-apps-en-el-moto-g84), [T115](#t115-arranque-barras-y-avisos-de-copia-en-android-80), [T116](#t116-respaldos-sin-tienda-sin-correo-y-sin-navegador-en-android-80), [T117 y T140](#t117-y-t140-la-analítica-con-el-motor-real), [T118](#t118-la-política-y-una-licencia-en-modo-avión) y [T141](#t141-la-página-de-la-política-la-guardia-del-bundle-de-tienda-y-el-assemble-de-prod-con-los-marcadores). La T117 sigue sin marcar: sus registros de logcat están, pero faltan las capturas de DebugView, que necesitan la consola de Firebase con la cuenta de David.

**Pendientes de David:**

1. **A-02:** la dirección publicada de la política y el correo de contacto de prod (`makisimi.prod.privacyPolicyUrl` y `makisimi.prod.contactEmail`). Hasta entonces el bundle de tienda de prod no se empaqueta (T141), y después falta `python scripts/export_privacy_policy.py --publish`.
2. **A-17:** los nombres y créditos de «Acerca de».
3. **H-99:** la edad del público, 13 años (la decidida por delegación) o 14, por el reglamento de la Ley 29733; la declaración de Play debe coincidir.
4. **Consola de Firebase:** fijar en 2 meses la conservación de los datos de eventos de Analytics (D-19), que el agente no pudo comprobar, y las capturas de DebugView de la T117.
5. **A-04:** revisar las capturas de Ajustes frente al boceto de la 012 y su lista de diferencias ([T108](#t108-las-pantallas-en-claro-y-en-oscuro-con-el-motor-real)).
6. **Para la 010 (T104):** la copia de seguridad de Android trae el consentimiento de la analítica con DataStore; la nota está en `docs/arquitectura.md`.
7. **Decisiones tomadas por delegación, con su aprobación del 2026-10-24:** desglosar la 005 antes de certificar la 004 (T01); la aprobación de la spec, el plan y las tareas, con A-02 reescrita y las aclaraciones A-04 a A-21; A-22, el listado de Protocol Buffers (BSD-3-Clause) y de Checker Framework (MIT) con su texto ([T127](#t127-clasificación-de-las-dependencias)); y la ejecución por el agente de las comprobaciones de la fase 23 (TalkBack incluido, con la navegación por teclado en lugar del dedo).
8. **Observaciones sin arreglo, fuera de la 005:** la insignia de entorno tapa parte de los títulos largos («Acerca de» al 200 %, en la T115; «Apache License 2.0» y «SIL Open Font License 1.1», en la T108). Solo sale en dev y qa.

La implementación se detiene aquí para la certificación.

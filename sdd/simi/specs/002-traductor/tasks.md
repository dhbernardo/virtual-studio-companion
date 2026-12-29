# Tareas 002: Traductor

> **Estado:** Aprobado
> **Plan:** [plan.md](plan.md) · **Especificación:** [spec.md](spec.md)

Convenciones de este desglose: los comandos se ejecutan desde la raíz del repositorio; `./gradlew` es `.\gradlew` en PowerShell. Paquete base `com.makisimi`; las rutas de Kotlin siguen `<módulo>/src/main/kotlin/com/makisimi/<módulo>/` y las pruebas `<módulo>/src/test/kotlin/...`. Cada tarea que añade comportamiento escribe primero su prueba (nombres en español entre comillas invertidas, los de la trazabilidad del plan). Las pruebas instrumentadas corren en el moto g84 y en el emulador `maki_x86_64_api36`; `ANDROID_SERIAL` elige uno. Las tareas de preparación citan la decisión (`D-NN`) o el principio (`PN`) que las motiva.

## Fase 1: Modelos, puertos y adaptadores ampliados

- [x] **T01** Añadir los tipos nuevos de `:core:model` y sus consecuencias en fakes y mapper
  - Requisitos: RF-010, RF-019, RNF-003, D-03, D-13
  - Archivos: `core/model/src/main/kotlin/com/makisimi/core/model/signavatar/EngineTimeouts.kt`, `core/model/src/main/kotlin/com/makisimi/core/model/preferences/PlaybackSpeed.kt`, `core/model/src/main/kotlin/com/makisimi/core/model/preferences/UserPreferencesRepository.kt`, `core/model/src/main/kotlin/com/makisimi/core/model/config/AppConfig.kt`, `core/model/src/main/kotlin/com/makisimi/core/model/analytics/InputSource.kt`, `core/model/src/main/kotlin/com/makisimi/core/model/analytics/AnalyticsEvent.kt`, `core/testing/src/main/kotlin/com/makisimi/core/testing/FakeUserPreferencesRepository.kt`, `core/testing/src/main/kotlin/com/makisimi/core/testing/FakeAnalyticsTracker.kt`, `core/analytics/src/main/kotlin/com/makisimi/core/analytics/AnalyticsEventMapper.kt`, `core/analytics/src/test/kotlin/com/makisimi/core/analytics/AnalyticsEventMapperTest.kt`
  - Hecho cuando: `./gradlew :core:model:compileKotlin :core:testing:compileKotlin :core:analytics:test` pasa con «translation_requested lleva text_length signs y source», `PlaybackSpeed` tiene los seis pasos con `value` y `wire`, `ENGINE_READY_TIMEOUT_MILLIS` vale 15 000, `AppConfig.DEFAULTS.translateMaxChars` vale 300 y `FakeAnalyticsTracker.ALLOWED_PARAMETERS` admite `text_length`, `signs` y `source`; `python .claude/skills/android-architecture/scripts/audit_modules.py .` sigue en 0 errores

- [x] **T02** Compartir el plazo de arranque del motor con el escenario
  - Requisitos: RF-016, D-03
  - Archivos: `feature/stage/domain/src/main/kotlin/com/makisimi/feature/stage/domain/ObserveEngineStatusUseCase.kt`
  - Hecho cuando: `./gradlew :feature:stage:domain:test` pasa sin cambios en sus pruebas y `DEFAULT_TIMEOUT_MILLIS` se define como `ENGINE_READY_TIMEOUT_MILLIS`

- [x] **T03** [P] Guardar velocidad y encuadre en DataStore
  - Requisitos: RF-010, RF-015
  - Archivos: `core/datastore/src/main/kotlin/com/makisimi/core/datastore/DataStoreUserPreferencesRepository.kt`, `core/datastore/src/main/kotlin/com/makisimi/core/datastore/PreferenceCodecs.kt`, `core/datastore/src/test/kotlin/com/makisimi/core/datastore/PreferenceCodecsTest.kt`
  - Hecho cuando: `./gradlew :core:datastore:test` pasa con «la velocidad se guarda y se lee por su texto estable», «una velocidad desconocida vale 1» y «el encuadre se guarda y se lee por su nombre de cable», y las claves nuevas son `playback_speed` y `framing`

- [x] **T04** [P] Añadir la clave remota del límite de caracteres y documentarla
  - Requisitos: RF-004, P9
  - Archivos: `core/remoteconfig/src/main/kotlin/com/makisimi/core/remoteconfig/RemoteConfigKey.kt`, `core/remoteconfig/src/main/kotlin/com/makisimi/core/remoteconfig/AppConfigParser.kt`, `core/remoteconfig/src/main/res/xml/remote_config_defaults.xml`, `core/remoteconfig/src/test/kotlin/com/makisimi/core/remoteconfig/AppConfigParserTest.kt`, `docs/firebase.md`
  - Hecho cuando: `./gradlew :core:remoteconfig:test` pasa con «translate_max_chars inválido usa 300 y registra la clave» y «translate_max_chars fuera de 1 a 5000 usa 300»; `python tools/check_remote_config.py` termina con 0; `docs/firebase.md` lista `translate_max_chars` y el evento `translation_requested` con sus parámetros

## Fase 2: Dominio del traductor

- [x] **T05** Crear el módulo de dominio con el estado de traducción y el reductor de reproducción
  - Requisitos: RF-001, RF-005, RF-006, RF-007, RF-008, RF-017, D-01, D-02
  - Archivos: `settings.gradle.kts`, `feature/translate/domain/build.gradle.kts`, `feature/translate/domain/src/main/kotlin/com/makisimi/feature/translate/domain/TranslationState.kt`, `feature/translate/domain/src/main/kotlin/com/makisimi/feature/translate/domain/TranslationReducer.kt`, `feature/translate/domain/src/test/kotlin/com/makisimi/feature/translate/domain/TranslationReducerTest.kt`
  - Hecho cuando: `./gradlew :feature:translate:domain:test` pasa con «started fija la frase confirmada con las palabras del último análisis», «started de la misma frase conserva palabras y señas aunque el último análisis sea de otro texto», «sync con la frase nueva antes de started enlaza el análisis y started no pierde palabras ni señas», «el análisis que coincide con la frase sin palabras la completa», «span resalta solo el tramo en curso», «un tramo de letra conserva la palabra deletreada», «completed quita el resaltado y conserva la frase», «paused conserva el tramo y resumed continúa», «stopped vuelve al reposo sin tramo y conserva la frase» y «la foto del motor en pausa restaura frase tramo y fase»

- [x] **T06** Clasificar los errores del motor y la disponibilidad en el reductor
  - Requisitos: RF-003, RF-011, RF-013, RF-016
  - Archivos: `feature/translate/domain/src/main/kotlin/com/makisimi/feature/translate/domain/TranslationReducer.kt`, `feature/translate/domain/src/test/kotlin/com/makisimi/feature/translate/domain/TranslationReducerTest.kt`
  - Hecho cuando: `./gradlew :feature:translate:domain:test` pasa además con «NO_SIGNS a Play en reposo avisa sin señas y queda en reposo», «NO_SIGNS a Play con otra frase en curso avisa y la frase continúa», «INVALID_VALUE a SetSpeed durante la frase no cambia la fase ni avisa», «NO_SIGNS a PlaySpan durante la frase avisa y conserva el tramo», «un fallo de Analyze durante la frase no cambia nada», «un error sin orden conocida durante la frase avisa y vuelve al reposo sin tramo», «un error sin orden conocida en reposo no cambia nada», «un fallo antes de listo deja no disponible» y «AvatarChanged y CatalogReceived no cambian nada»

- [x] **T07** Crear ObserveTranslationUseCase con el plazo y el análisis de recuperación
  - Requisitos: RF-016, RF-017, D-02, D-03
  - Archivos: `feature/translate/domain/src/main/kotlin/com/makisimi/feature/translate/domain/ObserveTranslationUseCase.kt`, `feature/translate/domain/src/test/kotlin/com/makisimi/feature/translate/domain/ObserveTranslationUseCaseTest.kt`
  - Hecho cuando: `./gradlew :feature:translate:domain:test` pasa con «con el motor listo la disponibilidad es lista», «sin listo en quince segundos queda no disponible», «el plazo no se dispara si ready ya llegó», «un fallo antes de listo deja no disponible», «arranca con la foto del motor y pide el análisis de la frase en curso después de suscribirse» (con un gateway de prueba que responde `Analyzed` dentro de la propia llamada a `analyze`), «con el estado antes que el evento la frase nueva conserva análisis y señas» y «pide el análisis una sola vez por texto»

- [x] **T08** [P] Crear TextForEngine y TextLimiter
  - Requisitos: RF-002, RF-004, D-10
  - Archivos: `feature/translate/domain/src/main/kotlin/com/makisimi/feature/translate/domain/TextForEngine.kt`, `feature/translate/domain/src/main/kotlin/com/makisimi/feature/translate/domain/TextLimiter.kt`, `feature/translate/domain/src/test/kotlin/com/makisimi/feature/translate/domain/TextForEngineTest.kt`, `feature/translate/domain/src/test/kotlin/com/makisimi/feature/translate/domain/TextLimiterTest.kt`
  - Hecho cuando: `./gradlew :feature:translate:domain:test` pasa con «cambia saltos de línea y tabulaciones por espacios sin cambiar la longitud», «solo espacios tabulaciones y saltos de línea cuenta como blanco», «la puntuación sola no es blanco», «recorta a máximo y dice cuántos quitó» y «no toca un texto dentro del límite»

- [x] **T09** Crear los casos de uso de órdenes al motor
  - Requisitos: RF-001, RF-002, RF-007, RF-008, RF-012, RF-013, RF-014
  - Archivos: `feature/translate/domain/src/main/kotlin/com/makisimi/feature/translate/domain/TranslateTextUseCase.kt`, `feature/translate/domain/src/main/kotlin/com/makisimi/feature/translate/domain/AnalyzeTextUseCase.kt`, `feature/translate/domain/src/main/kotlin/com/makisimi/feature/translate/domain/ControlPlaybackUseCase.kt`, `feature/translate/domain/src/main/kotlin/com/makisimi/feature/translate/domain/PlayWordUseCase.kt`, `feature/translate/domain/src/test/kotlin/com/makisimi/feature/translate/domain/TranslateTextUseCaseTest.kt`, `feature/translate/domain/src/test/kotlin/com/makisimi/feature/translate/domain/AnalyzeTextUseCaseTest.kt`, `feature/translate/domain/src/test/kotlin/com/makisimi/feature/translate/domain/ControlPlaybackUseCaseTest.kt`, `feature/translate/domain/src/test/kotlin/com/makisimi/feature/translate/domain/PlayWordUseCaseTest.kt`
  - Hecho cuando: `./gradlew :feature:translate:domain:test` pasa con «envía el texto normalizado al motor», «rechaza el texto en blanco sin llamar al motor», «pide el análisis del texto normalizado», «cada acción manda su orden», «una palabra con seña o deletreada pide su tramo» y «una palabra ignorada no envía nada»

- [x] **T10** Crear los casos de uso de preferencias y su sincronización con el motor
  - Requisitos: RF-010, RF-011, RF-015, RNF-003, D-04
  - Archivos: `feature/translate/domain/src/main/kotlin/com/makisimi/feature/translate/domain/SetPlaybackSpeedUseCase.kt`, `feature/translate/domain/src/main/kotlin/com/makisimi/feature/translate/domain/SetFramingUseCase.kt`, `feature/translate/domain/src/main/kotlin/com/makisimi/feature/translate/domain/SyncEnginePreferencesUseCase.kt`, `feature/translate/domain/src/test/kotlin/com/makisimi/feature/translate/domain/SetPlaybackSpeedUseCaseTest.kt`, `feature/translate/domain/src/test/kotlin/com/makisimi/feature/translate/domain/SetFramingUseCaseTest.kt`, `feature/translate/domain/src/test/kotlin/com/makisimi/feature/translate/domain/SyncEnginePreferencesUseCaseTest.kt`
  - Hecho cuando: `./gradlew :feature:translate:domain:test` pasa con «guarda el paso elegido», «guarda el encuadre elegido», «aplica la velocidad guardada al motor al arrancar y cada cambio antes de emitirla», «aplica el encuadre guardado al motor», «manda la velocidad aunque el motor esté en pausa», «manda la orden aunque el motor no esté listo», «una velocidad rechazada vuelve a la anterior y registra un error no fatal sin texto» y «el registro del rechazo no lleva texto»

- [x] **T11** [P] Crear el límite remoto, la analítica, el agrupador de casos de uso y el módulo Koin del dominio
  - Requisitos: RF-004, RF-019, RNF-003, D-12, D-17
  - Archivos: `feature/translate/domain/src/main/kotlin/com/makisimi/feature/translate/domain/ObserveTextLimitUseCase.kt`, `feature/translate/domain/src/main/kotlin/com/makisimi/feature/translate/domain/TrackTranslationUseCase.kt`, `feature/translate/domain/src/main/kotlin/com/makisimi/feature/translate/domain/TranslateUseCases.kt`, `feature/translate/domain/src/main/kotlin/com/makisimi/feature/translate/domain/TranslateDomainModule.kt`, `feature/translate/domain/src/test/kotlin/com/makisimi/feature/translate/domain/ObserveTextLimitUseCaseTest.kt`, `feature/translate/domain/src/test/kotlin/com/makisimi/feature/translate/domain/TrackTranslationUseCaseTest.kt`
  - Hecho cuando: `./gradlew :feature:translate:domain:test detekt` pasa con «lee el máximo de la configuración remota», «registra longitud señas y fuente» y «el evento no lleva el texto»; `translateDomainModule` declara `factory { ObserveTranslationUseCase(gateway = get()) }` y `factoryOf` para el resto y para `TranslateUseCases`

## Fase 3: Sistema de diseño

- [x] **T12** [P] Añadir los tokens de resaltado con su contraste
  - Requisitos: RNF-002, P5, D-07
  - Archivos: `core/designsystem/src/main/kotlin/com/makisimi/core/designsystem/theme/Tokens.kt`, `core/designsystem/src/main/kotlin/com/makisimi/core/designsystem/theme/ColorSchemes.kt`, `core/designsystem/src/main/kotlin/com/makisimi/core/designsystem/theme/MakiPalette.kt`, `core/designsystem/src/test/kotlin/com/makisimi/core/designsystem/theme/MakiThemeContrastTest.kt`
  - Hecho cuando: `./gradlew :core:designsystem:test` pasa con los pares `highlight / onHighlight` y `highlightContainer / onHighlightContainer` incluidos en «cada par de color y su on-color cumple 4,5 a 1 en claro y en oscuro»

- [x] **T13** [P] Crear MakiTextField y MakiIconButton
  - Requisitos: RF-004, RF-007, RF-018, P5, D-07
  - Archivos: `core/designsystem/src/main/kotlin/com/makisimi/core/designsystem/components/MakiTextField.kt`, `core/designsystem/src/main/kotlin/com/makisimi/core/designsystem/components/MakiIconButton.kt`
  - Hecho cuando: `./gradlew :core:designsystem:assembleDebug detekt` pasa; cada componente tiene una vista previa `@MakiPreviews` con sus variantes (campo con texto de apoyo, error, deshabilitado y acción de limpiar; botón habilitado y deshabilitado) y `python tools/check_design_tokens.py` sigue en 0

- [x] **T14** [P] Crear MakiChoiceChips, MakiMenuButton y MakiSnackbarHost
  - Requisitos: RF-010, RF-015, RF-003, P5, D-07
  - Archivos: `core/designsystem/src/main/kotlin/com/makisimi/core/designsystem/components/MakiChoiceChips.kt`, `core/designsystem/src/main/kotlin/com/makisimi/core/designsystem/components/MakiMenuButton.kt`, `core/designsystem/src/main/kotlin/com/makisimi/core/designsystem/components/MakiSnackbarHost.kt`
  - Hecho cuando: `./gradlew :core:designsystem:assembleDebug detekt` pasa; los chips declaran `role = RadioButton` y zona táctil de 48 dp, el botón de menú muestra el valor elegido y abre la lista, y cada componente tiene vista previa `@MakiPreviews`; `python tools/check_design_tokens.py` sigue en 0

## Fase 4: Presentación del traductor

- [x] **T15** Crear el módulo de presentación con el contrato MVI y las piezas de la frase
  - Requisitos: RF-005, RF-006, RNF-001, RNF-002, P4, D-08
  - Archivos: `settings.gradle.kts`, `feature/translate/presentation/build.gradle.kts`, `feature/translate/presentation/src/main/kotlin/com/makisimi/feature/translate/presentation/TranslateContract.kt`, `feature/translate/presentation/src/main/kotlin/com/makisimi/feature/translate/presentation/components/PhraseSegments.kt`, `feature/translate/presentation/src/test/kotlin/com/makisimi/feature/translate/presentation/PhraseSegmentsTest.kt`
  - Hecho cuando: `./gradlew :feature:translate:presentation:test` pasa con «la palabra en curso lleva el estilo de resaltado y ninguna otra», «una letra en curso resalta la letra y mantiene la palabra deletreada marcada», «una palabra deletreada de 41 letras resalta cada letra por índice», «cada estilo distingue por color y por otro medio y fija texto y fondo del mismo par» y «los huecos entre palabras conservan espacios y puntuación»

- [x] **T16** Crear TranslateViewModel: texto, límite, traducir y espera del inicio
  - Requisitos: RF-001, RF-002, RF-003, RF-004, RF-016, RF-017, D-09, D-15
  - Archivos: `feature/translate/presentation/src/main/kotlin/com/makisimi/feature/translate/presentation/TranslateViewModel.kt`, `feature/translate/presentation/src/test/kotlin/com/makisimi/feature/translate/presentation/TranslateViewModelTest.kt`
  - Hecho cuando: `./gradlew :feature:translate:presentation:test` pasa con «traducir envía el texto y queda a la espera del inicio», «started muestra la frase confirmada con sus señas previstas», «con el campo en blanco traducir está deshabilitado y no se envía nada», «sin señas muestra el aviso conserva el texto del campo y vuelve a permitir traducir», «pegar más del máximo recorta y avisa con el máximo», «teclear en el límite no avisa», «el contador refleja el texto y el máximo», «un límite menor que el texto marca el contador y deshabilita traducir», «un segundo toque mientras espera el inicio se ignora aunque llegue el análisis», «restaura el texto escrito del estado guardado», «con el motor cargando se escribe pero no se traduce» y «editar el campo no cambia la frase confirmada ni su resaltado»

- [x] **T17** Completar TranslateViewModel: controles, palabras, repetir y avisos
  - Requisitos: RF-007, RF-008, RF-009, RF-012, RF-013, RF-018, D-16
  - Archivos: `feature/translate/presentation/src/main/kotlin/com/makisimi/feature/translate/presentation/TranslateViewModel.kt`, `feature/translate/presentation/src/test/kotlin/com/makisimi/feature/translate/presentation/TranslateViewModelTest.kt`
  - Hecho cuando: `./gradlew :feature:translate:presentation:test` pasa además con «pausar muestra reanudar con el tramo en curso», «detener conserva el texto y habilita repetir», «repetir vuelve a enviar la frase confirmada sin registrar analítica», «sin frase anterior repetir está deshabilitado», «tocar una palabra con seña pide su tramo», «tocar una palabra mientras signa pide su tramo», «tocar una palabra ignorada avisa sin cambiar la reproducción», «limpiar vacía el campo y la vista previa sin tocar la frase ni la reproducción», «un fallo a mitad de frase muestra No se pudo completar la traducción y vuelve al reposo» y «un tramo nuevo cambia solo el tramo en curso del estado»

- [x] **T18** Completar TranslateViewModel: preferencias, vista previa y analítica
  - Requisitos: RF-010, RF-011, RF-014, RF-015, RF-019, RNF-003, D-05, D-12
  - Archivos: `feature/translate/presentation/src/main/kotlin/com/makisimi/feature/translate/presentation/TranslateViewModel.kt`, `feature/translate/presentation/src/test/kotlin/com/makisimi/feature/translate/presentation/TranslateViewModelTest.kt`
  - Hecho cuando: `./gradlew :feature:translate:presentation:test detekt` pasa además con «elegir velocidad la guarda y el control la muestra», «velocidad rechazada no muestra ningún aviso», «elegir torso lo guarda y el control lo muestra», «cambiar la velocidad en pausa la guarda y conserva la pausa», «elegir velocidad con el motor sin listo guarda la preferencia», «la vista previa se pide 600 ms después de dejar de escribir», «no se pide con el motor sin estar listo», «la vista previa muestra palabras señas y duración», «una velocidad nueva repite el análisis de la vista previa», «registra el evento al empezar la frase tras analysis y started sin el texto», «con el estado antes que el evento registra una sola vez» y «ningún evento de analítica contiene el texto escrito»

- [x] **T19** Crear HighlightedPhrase, PreviewPanel y los textos de la sección
  - Requisitos: RF-005, RF-006, RF-012, RF-013, RF-014, RNF-001, RNF-002, D-08
  - Archivos: `feature/translate/presentation/src/main/kotlin/com/makisimi/feature/translate/presentation/components/HighlightedPhrase.kt`, `feature/translate/presentation/src/main/kotlin/com/makisimi/feature/translate/presentation/components/PreviewPanel.kt`, `feature/translate/presentation/src/main/res/values/strings.xml`
  - Hecho cuando: `./gradlew :feature:translate:presentation:assembleDebug detekt` pasa; `HighlightedPhrase` recibe solo texto, palabras y tramo, cada `PhraseWord` es pulsable con `Role.Button`, `minimumInteractiveComponentSize()` y descripción con su clase, y ambos componentes tienen vistas previas `@MakiPreviews` (frase en curso con palabra y letra resaltadas, palabra ignorada, vista previa con leyenda); `python tools/check_design_tokens.py` sigue en 0

- [x] **T20** Crear PlaybackControls, TranslateInput, TranslateScreen, TranslateRoute y el módulo Koin
  - Requisitos: RF-001, RF-004, RF-007, RF-009, RF-010, RF-015, RF-016, RF-018, RNF-001, RNF-002, RNF-004, D-06, D-11, D-14
  - Archivos: `feature/translate/presentation/src/main/kotlin/com/makisimi/feature/translate/presentation/components/PlaybackControls.kt`, `feature/translate/presentation/src/main/kotlin/com/makisimi/feature/translate/presentation/components/TranslateInput.kt`, `feature/translate/presentation/src/main/kotlin/com/makisimi/feature/translate/presentation/TranslateScreen.kt`, `feature/translate/presentation/src/main/kotlin/com/makisimi/feature/translate/presentation/TranslateRoute.kt`, `feature/translate/presentation/src/main/kotlin/com/makisimi/feature/translate/presentation/TranslateModule.kt`, `feature/translate/presentation/src/main/res/values/strings.xml`
  - Hecho cuando: `./gradlew :feature:translate:presentation:assembleDebug detekt` pasa; `TranslateScreen` es pública, sin estado propio, con `TranslateTestTags` y vistas previas de motor cargando, reposo, reproduciendo, en pausa y no disponible; cada subcomposable recibe campos y no el estado entero; `TranslateInput` lleva `imePadding()`; `python tools/check_design_tokens.py` sigue en 0
  - Nota: cerrada con la disposición anterior; el rediseño de A-10 (2026-10-18) la sustituye por T33, que rehace la pantalla

## Fase 5: Integración en la app

- [x] **T21** Cablear la feature en la app: módulos, Koin y navegación
  - Requisitos: RF-001, RF-017, P2, D-09
  - Archivos: `app/build.gradle.kts`, `app/src/main/kotlin/com/makisimi/app/MakiSimiApplication.kt`, `app/src/main/kotlin/com/makisimi/app/navigation/MainNavHost.kt`, `app/src/test/kotlin/com/makisimi/app/KoinGraphTest.kt`
  - Hecho cuando: `./gradlew :app:testMockDevDebugUnitTest` pasa con `KoinGraphTest` (incluido `SavedStateHandle::class` entre los tipos construidos a mano), `./gradlew :app:assembleMockDevDebug :app:assembleUnityDevDebug` pasa y `python .claude/skills/android-architecture/scripts/audit_modules.py .` termina con 0 errores

- [x] **T22** Ajustar el manifiesto y el escenario para el teclado
  - Requisitos: RNF-004, D-11
  - Archivos: `app/src/main/AndroidManifest.xml`, `app/src/main/kotlin/com/makisimi/app/ui/MainScaffold.kt`
  - Hecho cuando: `./gradlew :app:assembleMockDevDebug` pasa, el manifiesto fusionado de `mockDevDebug` declara `android:windowSoftInputMode="adjustResize"` en `MainActivity`, `MainScaffold` no pinta el escenario mientras `WindowInsets.ime` es mayor que cero (D-11 revisada el 2026-10-18: antes bajaba la fracción a 0,25) y `python .claude/skills/android-security/scripts/audit_security.py .` termina con 0 errores
  - Nota: cerrada con la segunda versión de D-11; la tercera (A-10, 2026-10-18) la sustituye por T34

- [x] **T23** [P] Documentar la feature y el seguimiento del motor
  - Requisitos: P10, D-03, D-16
  - Archivos: `docs/arquitectura.md`, `docs/unity.md`
  - Hecho cuando: `docs/arquitectura.md` lista los módulos `translate`, sus módulos Koin, los puertos ampliados, la constante del plazo y los tokens nuevos; `docs/unity.md` anota el seguimiento para Rimaq («`Replay` tras `PlaySpan` repite solo la palabra; la app reenvía la frase con `Play`»); `python .claude/skills/sdd-workflow/scripts/validate.py --feature 002` termina sin errores

## Fase 6: Pruebas instrumentadas, rediseño de la sección (A-10) y cierre

T24 a T26 se cerraron con la disposición anterior y T32 las adapta; el rediseño de A-10 (2026-10-18) añade T29 a T35, que sustituyen a T20 y T22; T27 y T28 cierran la funcionalidad al final.
- [x] **T24** Probar la pantalla con estados fijos en el dispositivo
  - Requisitos: RF-010, RF-013, RF-016, RF-007
  - Archivos: `app/src/androidTest/kotlin/com/makisimi/app/TranslateScreenTest.kt`
  - Hecho cuando: `./gradlew :app:connectedMockDevDebugAndroidTest` pasa con «con el motor cargando se lee El avatar se está preparando y Traducir está deshabilitado», «con el motor no disponible se lee El avatar no está disponible», «la velocidad 0,5 se muestra como 0.5×», «tocar una palabra ignorada emite WordTapped» y «en pausa el control muestra Reanudar»

- [x] **T25** Probar el flujo completo y la vista previa con el motor simulado
  - Requisitos: RF-001, RF-005, RF-012, RF-013, RF-014, RNF-002, RNF-004
  - Archivos: `app/src/androidTest/kotlin/com/makisimi/app/TranslatorFlowTest.kt`, `app/src/androidTest/kotlin/com/makisimi/app/TranslatorPreviewTest.kt`
  - Hecho cuando: `./gradlew :app:connectedMockDevDebugAndroidTest` pasa además con «escribir traducir y ver el texto confirmado con sus señas previstas y el primer tramo resaltado», «al terminar la frase no queda resaltado», «tocar una palabra la vuelve a signar sola y la frase conserva sus marcas», «tocar 你好 muestra Esta palabra no se signa y el avatar sigue igual», «la región viva anuncia la palabra en curso», «el campo y Traducir son visibles tras escribir», «la vista previa marca David como deletreada y resume las señas» y «una palabra de 41 letras se deletrea en la vista previa»

- [x] **T26** Probar los controles, la vuelta desde el catálogo y la fuente grande
  - Requisitos: RF-007, RF-008, RF-009, RF-017, RNF-002
  - Archivos: `app/src/androidTest/kotlin/com/makisimi/app/TranslatorControlsTest.kt`, `app/src/androidTest/kotlin/com/makisimi/app/TranslatorRestoreTest.kt`, `app/src/androidTest/kotlin/com/makisimi/app/FontScaleTest.kt`
  - Hecho cuando: `./gradlew :app:connectedMockDevDebugAndroidTest` pasa además con «pausar muestra Reanudar y reanudar continúa», «detener deja Repetir disponible», «repetir vuelve a signar la frase entera», «al volver del catálogo el texto y la pausa se conservan» y «la frase confirmada se lee completa al 200 %», y ninguna prueba espera «Próximamente» en el destino inicial

- [x] **T29** [P] Añadir los pasos cíclicos de velocidad y encuadre al modelo
  - Requisitos: RF-010, RF-015, D-20
  - Archivos: `core/model/src/main/kotlin/com/makisimi/core/model/preferences/PlaybackSpeed.kt`, `core/model/src/main/kotlin/com/makisimi/core/model/signavatar/SignAvatarModels.kt`, `core/model/src/test/kotlin/com/makisimi/core/model/preferences/PlaybackSpeedTest.kt`, `core/model/src/test/kotlin/com/makisimi/core/model/signavatar/FramingTest.kt`
  - Hecho cuando: `./gradlew :core:model:test detekt` pasa con «next recorre los seis pasos en orden y de 2× vuelve a 0,5×» y «next recorre cuerpo torso y cara y vuelve a cuerpo»

- [x] **T30** [P] Crear MakiFloatingButton y MakiBottomSheet
  - Requisitos: RF-020, RF-021, RNF-002, P5, D-07, D-18, D-19
  - Archivos: `core/designsystem/src/main/kotlin/com/makisimi/core/designsystem/components/MakiFloatingButton.kt`, `core/designsystem/src/main/kotlin/com/makisimi/core/designsystem/components/MakiBottomSheet.kt`
  - Hecho cuando: `./gradlew :core:designsystem:assembleDebug :core:designsystem:test detekt` pasa; `MakiFloatingButton` (sobre `Surface(onClick, enabled)`, no sobre el FAB) tiene las tres variantes (icono, painter, texto) con `contentDescription` obligatoria, zona táctil de 48 dp, la de texto creciendo a lo ancho, fondo `surfaceContainerHigh` con sombra, estado deshabilitado y vista previa; `MakiBottomSheet` envuelve `ModalBottomSheet` con `skipPartiallyExpanded`, colores del tema y contenido con `imePadding()`; `python tools/check_design_tokens.py` sigue en 0

- [x] **T31** Ampliar el contrato y el ViewModel: hoja de escritura, borrador y pasos
  - Requisitos: RF-001, RF-003, RF-010, RF-015, RF-017, RF-020, D-19, D-20
  - Archivos: `feature/translate/presentation/src/main/kotlin/com/makisimi/feature/translate/presentation/TranslateContract.kt`, `feature/translate/presentation/src/main/kotlin/com/makisimi/feature/translate/presentation/TranslateViewModel.kt`, `feature/translate/presentation/src/test/kotlin/com/makisimi/feature/translate/presentation/TranslateViewModelTest.kt`
  - Hecho cuando: `./gradlew :feature:translate:presentation:test detekt` pasa con «al confirmar el inicio se vacía el campo y se cierra la hoja», «un tramo de la frase anterior durante la espera no cierra la hoja ni vacía el campo», «sin señas tras un tramo de la frase anterior la hoja sigue abierta con su texto», «con el estado antes que el evento sync confirma el inicio y cierra la hoja», «sin señas la hoja sigue abierta», «abrir la hoja la deja abierta y cerrarla conserva el borrador», «restaura la hoja abierta del estado guardado», «cerrar la hoja mientras espera y confirmar el inicio vacía el borrador», «detener durante la espera y recibir started después conserva la hoja y no registra», «repetir no toca la hoja», «pulsar velocidad avanza un paso lo guarda y el botón lo muestra», «en 2× pulsar velocidad vuelve a 0,5×», «pulsar encuadre pasa a torso lo guarda y el botón lo muestra» y «en cara pulsar encuadre vuelve a cuerpo»; `TranslateUiState` tiene `composerOpen`; la espera del inicio se libera solo por inicio confirmado (`pendingText` y fase `Playing(span = null)`), aviso, `Unavailable` o «Detener» (D-15 revisada); los intents `SpeedSelected` y `FramingSelected` dejan de existir y aparecen `SpeedStepClicked`, `FramingStepClicked`, `ComposeClicked` y `ComposerDismissed`; las pruebas anteriores que elegían velocidad o encuadre pasan a pulsar el paso

- [x] **T32** Actualizar las pruebas instrumentadas a la nueva disposición
  - Requisitos: RF-001, RF-007, RF-010, RF-013, RF-014, RF-016, RF-017, RF-020, RF-021, RNF-002, RNF-004
  - Archivos: `app/src/androidTest/kotlin/com/makisimi/app/TranslateScreenTest.kt`, `app/src/androidTest/kotlin/com/makisimi/app/TranslatorTestSupport.kt`, `app/src/androidTest/kotlin/com/makisimi/app/TranslatorFlowTest.kt`, `app/src/androidTest/kotlin/com/makisimi/app/TranslatorPreviewTest.kt`, `app/src/androidTest/kotlin/com/makisimi/app/TranslatorControlsTest.kt`, `app/src/androidTest/kotlin/com/makisimi/app/TranslatorRestoreTest.kt`, `app/src/androidTest/kotlin/com/makisimi/app/TranslatorKeyboardTest.kt`, `app/src/androidTest/kotlin/com/makisimi/app/FontScaleTest.kt`
  - Hecho cuando: las pruebas están escritas antes de T33 y compilan con `./gradlew :app:compileMockDevDebugAndroidTestKotlin`; además de las existentes adaptadas (abren la hoja con el lápiz antes de escribir; la región viva se lee por descripción), existen «sin frase no hay franja y el hueco del escenario ocupa la sección», «con frase la franja va encima y los cinco flotantes y el lápiz están presentes», «con el motor cargando los flotantes están deshabilitados», «escribir en la hoja traducir y ver la frase en la franja con el primer tramo resaltado y la hoja cerrada», «sin señas el aviso se ve dentro de la hoja abierta», «un aviso se muestra dentro de la hoja abierta», «los botones de velocidad y encuadre describen Velocidad, 1× y Encuadre, Cuerpo», «la frase se ve en la franja sin desplazar y los flotantes están visibles», «los flotantes siguen visibles al 200 %», «pulsar velocidad pasa de 1× a 1.25×», «pulsar encuadre pasa a torso», «al volver del catálogo el borrador y la pausa se conservan», «el lápiz abre la hoja con el campo enfocado y el teclado y al cerrarla el borrador se conserva» y «con el teclado abierto el campo y Traducir de la hoja siguen visibles»; pasan en el moto g84 y en `maki_x86_64_api36` al cerrar T34

- [x] **T33** Rehacer la pantalla: PhraseStrip, FloatingControls, ComposerSheet y TranslateScreen con el hueco del escenario
  - Requisitos: RF-001, RF-004, RF-007, RF-009, RF-010, RF-015, RF-016, RF-018, RF-020, RF-021, RNF-001, RNF-002, RNF-004, D-06, D-11, D-14, D-18, D-19, D-20
  - Archivos: `feature/translate/presentation/src/main/kotlin/com/makisimi/feature/translate/presentation/components/PhraseStrip.kt`, `feature/translate/presentation/src/main/kotlin/com/makisimi/feature/translate/presentation/components/FloatingControls.kt`, `feature/translate/presentation/src/main/kotlin/com/makisimi/feature/translate/presentation/components/ComposerSheet.kt`, `feature/translate/presentation/src/main/kotlin/com/makisimi/feature/translate/presentation/components/TranslateInput.kt`, `feature/translate/presentation/src/main/kotlin/com/makisimi/feature/translate/presentation/components/PlaybackControls.kt`, `feature/translate/presentation/src/main/kotlin/com/makisimi/feature/translate/presentation/TranslateScreen.kt`, `feature/translate/presentation/src/main/kotlin/com/makisimi/feature/translate/presentation/TranslateRoute.kt`, `feature/translate/presentation/src/main/kotlin/com/makisimi/feature/translate/presentation/TranslateTestTags.kt`, `feature/translate/presentation/src/main/res/values/strings.xml`, `feature/translate/presentation/src/main/res/drawable/ic_translate_framing_full.xml`, `feature/translate/presentation/src/main/res/drawable/ic_translate_framing_torso.xml`, `feature/translate/presentation/src/main/res/drawable/ic_translate_framing_face.xml`
  - Hecho cuando: `./gradlew :feature:translate:presentation:assembleDebug detekt` pasa; `TranslateScreen(state, onIntent, snackbarHostState, stage)` es pública, sin estado propio, con `TranslateTestTags` (sin `PHRASE_SIGNS`; con `COMPOSE` y `COMPOSER`) y vistas previas de motor cargando, reposo, reproduciendo, en pausa, no disponible y hoja abierta; cada subcomposable recibe campos y no el estado entero; `PhraseStrip` no pinta encabezado, contador ni línea de estado y lleva la región viva como `contentDescription`; `FloatingControls` pinta cinco `MakiFloatingButton` a la izquierda y el lápiz abajo a la derecha; `ComposerSheet` lleva `imePadding()`, pide el foco y muestra el teclado al abrirse, contiene campo, vista previa, motivo y «Traducir» y su propio `MakiSnackbarHost` (la pantalla solo compone el de la sección con la hoja cerrada); `PlaybackControls.kt` desaparece; `python tools/check_design_tokens.py` sigue en 0

- [x] **T34** Ajustar la app al traductor con hueco: navegación, escenario y documentación
  - Requisitos: RF-021, RNF-004, D-11, D-18
  - Archivos: `app/src/main/kotlin/com/makisimi/app/ui/MainScaffold.kt`, `app/src/main/kotlin/com/makisimi/app/navigation/MainNavHost.kt`, `app/src/main/kotlin/com/makisimi/app/navigation/Routes.kt`, `docs/arquitectura.md`
  - Hecho cuando: `./gradlew :app:assembleMockDevDebug :app:assembleUnityDevDebug :app:testMockDevDebugUnitTest` pasa, `MainNavHost` llama a `TranslateRoute(stage = { StageRoute(it) })`, `Routes.kt` marca `Translator(showsStage = false)`, `MainScaffold` ya no lee `WindowInsets.ime` (D-11, tercera versión), el manifiesto sigue declarando `adjustResize`, `docs/arquitectura.md` describe el hueco del escenario, `./gradlew :app:connectedMockDevDebugAndroidTest` pasa en el moto g84 y en `maki_x86_64_api36` con las pruebas de T32 y `python .claude/skills/android-security/scripts/audit_security.py .` termina con 0 errores

- [x] **T35** Poner la superficie de Unity bajo la ventana y pintar el fondo del tema desde el escenario
  - Requisitos: RF-021, D-21
  - Archivos: `core/signavatar/src/main/kotlin/com/makisimi/core/signavatar/UnityAvatarView.kt`, `feature/stage/domain/src/main/kotlin/com/makisimi/feature/stage/domain/SetAvatarBackgroundUseCase.kt`, `feature/stage/domain/src/main/kotlin/com/makisimi/feature/stage/domain/StageDomainModule.kt`, `feature/stage/domain/src/test/kotlin/com/makisimi/feature/stage/domain/SetAvatarBackgroundUseCaseTest.kt`, `feature/stage/presentation/src/main/kotlin/com/makisimi/feature/stage/presentation/StageContract.kt`, `feature/stage/presentation/src/main/kotlin/com/makisimi/feature/stage/presentation/StageViewModel.kt`, `feature/stage/presentation/src/main/kotlin/com/makisimi/feature/stage/presentation/StageScreen.kt`, `feature/stage/presentation/src/test/kotlin/com/makisimi/feature/stage/presentation/StageViewModelTest.kt`, `docs/unity.md`
  - Hecho cuando: `./gradlew :feature:stage:domain:test :feature:stage:presentation:test :app:testMockDevDebugUnitTest :app:assembleUnityDevDebug detekt` pasa con «pide al motor el color recibido» y «un fondo nuevo llega al motor»; `UnityAvatarView` ya no llama a `setZOrderOnTop(true)` y pone `setZOrderMediaOverlay(true)` antes de adjuntar; `StageScreen` emite `BackgroundChanged` con el color de fondo del tema en «#RRGGBB» al componerse y al cambiar; `KoinGraphTest` sigue en verde; `docs/unity.md` explica el orden de la superficie y el fondo del tema; la comprobación visual con el motor real queda en T28

- [x] **T27** Ejecutar la suite completa y todas las comprobaciones
  - Requisitos: RF-001, RF-002, RF-003, RF-004, RF-005, RF-006, RF-007, RF-008, RF-009, RF-010, RF-011, RF-012, RF-013, RF-014, RF-015, RF-016, RF-017, RF-018, RF-019, RF-020, RF-021, RNF-003, P1, P2, P3, P5, P6, P7, P8, P9, P10
  - Archivos: —
  - Hecho cuando: `./gradlew test lint detekt`, `./gradlew -p build-logic test`, `./gradlew :app:connectedMockDevDebugAndroidTest` (en el moto g84, en el emulador `maki_x86_64_api36` y en el AVD `maki_x86_64_55in`), `python -m unittest discover -s tools/tests`, `python tools/check_versions.py`, `python tools/check_design_tokens.py`, `python tools/check_remote_config.py`, `python tools/check_forbidden_imports.py`, `python .claude/skills/android-architecture/scripts/audit_modules.py .`, `python .claude/skills/android-security/scripts/audit_security.py .` y `python .claude/skills/sdd-workflow/scripts/validate.py --feature 002` terminan todos con 0, y `gradle/verification-metadata.xml` no cambia (o se regenera con el comando documentado si una dependencia transitiva nueva lo exige)

- [x] **T28** Verificar con el motor real y medir los requisitos no funcionales
  - Requisitos: RF-001, RF-005, RF-006, RF-009, RF-012, RF-020, RF-021, RNF-001, RNF-002, RNF-003, RNF-004
  - Archivos: `specs/002-traductor/evidencia.md`
  - Hecho cuando: `evidencia.md` recoge, con salida de comandos o capturas, que la variante `unityDevDebug` en el moto g84 traduce «Hola, buenos días David» con las palabras marcadas y el tramo resaltado, una frase con tildes, mayúsculas, puntuación y saltos de línea, pausa, detener, repetir tras tocar una palabra (frase entera), velocidad 0,5× y 2× y encuadre torso y cara; la medición de RNF-001 (recomposiciones de `PhraseWord` en el Layout Inspector y tiempo entre el tramo y el fotograma por debajo de 100 ms); RNF-004 con la hoja de escritura abierta y el teclado en los AVD `maki_x86_64_55in` y `Pixel_4_-_API_29_-_10` y en el moto g84 (campo y «Traducir» visibles) y, con la hoja cerrada, la franja y los flotantes sin desplazar; los flotantes visibles sobre la `SurfaceView` del motor real; un recorrido con TalkBack de la frase y los controles (RNF-002); y un filtro de logcat y del modo de depuración de Analytics sin el texto escrito (RNF-003)

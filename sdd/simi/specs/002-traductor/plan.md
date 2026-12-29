# Plan técnico 002: Traductor

> **Estado:** Aprobado
> **Revisión A-10 a A-17 (2026-10-18):** D-06, D-07, D-11, D-14 y D-15 revisadas, D-18 a D-21 nuevas; su auditoría y su aprobación están en la sección 11.
> **Especificación:** [spec.md](spec.md) · **Constitución:** `docs/constitution.md`

<!-- Cómo se construye lo que pide spec.md. Sin código de producción: solo diseño y contratos. -->

## 1. Resumen del enfoque

El traductor sustituye el marcador de la sección «Traductor» por una feature completa con la forma de las de 001: `:feature:translate:domain` (Kotlin puro) y `:feature:translate:presentation` (MVI sobre Compose), cableadas por Koin desde `:app`. El dominio no habla con Unity: usa el puerto `SignAvatarGateway` que ya existe y convierte su estado continuo y sus eventos puntuales en un único `TranslationState` mediante un reductor puro (`TranslationReducer`), de modo que la frase confirmada, el tramo en curso, la pausa, los avisos y la disponibilidad del motor salen de una sola función probada en la JVM. El ViewModel añade lo que solo la pantalla sabe (texto escrito, límite remoto, espera del inicio tras pulsar «Traducir», vista previa con retardo de 600 ms, velocidad y encuadre guardados) y la pantalla pinta el texto confirmado como una fila fluida de palabras pulsables con zona táctil de 48 dp, cada una con su propio resaltado, para que un aviso del motor recomponga solo la palabra afectada. Lo que la feature necesita de otros módulos es pequeño y sigue las reglas de 001: dos preferencias nuevas en `UserPreferencesRepository` (velocidad y encuadre, compartidas con 004), una clave remota (`translate_max_chars`), un evento de analítica sin texto (`translation_requested`), una constante compartida del plazo de arranque del motor y siete componentes nuevos del sistema de diseño (campo de texto, botón de ícono, chips de selección, botón de menú, anfitrión de avisos, botón flotante y hoja inferior) con cuatro tokens de resaltado.

La disposición de la sección (A-10, 2026-10-18) es: franja superior con la frase confirmada, el escenario ocupando el resto con los botones flotantes encima y una hoja inferior para escribir; la pantalla del traductor recibe el escenario como hueco desde `:app` (D-18, D-19, D-20).

## 2. Componentes existentes a reutilizar

| Componente existente | Ubicación | Para qué se usa aquí |
|----------------------|-----------|----------------------|
| `SignAvatarGateway` (`play`, `playSpan`, `pause`, `resume`, `stop`, `analyze`, `setSpeed`, `setFraming`, `state`, `events`) | `core/model/.../signavatar/SignAvatarGateway.kt` | Única vía hacia el motor; las órdenes anteriores a `ready` ya se encolan en ambos adaptadores (caso límite «motor en error: se aplica cuando vuelva a estar listo»). `replay()` no se usa (D-16) |
| `SignAvatarState`, `Playback`, `TextSpan`, `TextAnalysis`, `WordAnalysis`, `WordKind`, `SpanKind`, `SignAvatarEvent`, `SignAvatarError`, `SignAvatarErrorCode` | `core/model/.../signavatar/SignAvatarModels.kt` | Entrada del reductor; los tramos ya son índices `[start, end)` del texto enviado |
| `UnitySignAvatarGateway` + `protocol/` y `SimulatedSignAvatarGateway` + `MockVocabulary` | `core/signavatar/`, `core/signavatar-mock/` | Sin cambios. Ambos emiten `Analyzed` → `Started` → `SpanStarted` × n → `Completed` en `play`, `Started` sin `Analyzed` en `playSpan`, `Paused`/`Resumed`/`Stopped`, y `Failed` con el nombre de la orden en `command` (`Play`, `PlaySpan`, `Analyze`, `SetSpeed`, `SetFraming`, `GetCatalog`, `SetAvatar`…) |
| `ObserveEngineStatusUseCase.DEFAULT_TIMEOUT_MILLIS` | `feature/stage/domain/.../ObserveEngineStatusUseCase.kt` | El plazo de 15 s pasa a una constante de `:core:model` que usan el escenario y el traductor (D-03) |
| `UserPreferencesRepository` / `DataStoreUserPreferencesRepository` / `PreferenceCodecs` | `core/model/.../preferences/`, `core/datastore/` | Se amplían con velocidad y encuadre (A-05) siguiendo el patrón de `theme` |
| `AppConfig`, `AppConfigRepository`, `RemoteConfigKey`, `AppConfigParser`, `remote_config_defaults.xml`, `tools/check_remote_config.py` | `core/model/.../config/`, `core/remoteconfig/` | Clave `translate_max_chars` (A-04) con el mismo mecanismo de valor por defecto, validación y comprobación |
| `AnalyticsEvent`, `AnalyticsTracker`, `AnalyticsEventMapper`, `FakeAnalyticsTracker.ALLOWED_PARAMETERS` | `core/model/.../analytics/`, `core/analytics/`, `core/testing/` | Evento `translation_requested` con la lista cerrada de parámetros (RF-019, RNF-003) |
| `AppLogger` | `core/model/.../logging/AppLogger.kt` | Error no fatal de RF-011 desde `SyncEnginePreferencesUseCase` (nunca desde el ViewModel, P4); sin texto |
| `MakiTheme` (`colors`, `extendedColors`, `spacing`, `sizes`, `typography`, `shapes`), `MakiButton`, `MakiTag`, `MakiStateMessage`, `MakiLoadingIndicator`, `@MakiPreviews`, `MakiThemeContrastTest` | `core/designsystem/` | Toda medida y color (P5); `MakiTag` para la leyenda y el resumen de la vista previa y para el motivo de no disponibilidad dentro de la hoja; el test de contraste cubre los tokens nuevos |
| `ObserveEffects`, `UiTestTags`, `AvatarSurface`/`LocalAvatarSurface` | `core/ui/` | Efectos de un solo uso; el escenario sigue siendo de `:feature:stage`, colocado por `:app` en el hueco `stage` que ofrece la pantalla del traductor (D-18) |
| `StageViewModel` / `ObserveEngineStatusUseCase` | `feature/stage/` | No se reutilizan (P2): el traductor deriva su propia disponibilidad del gateway (D-03). El escenario cambia por su cuenta: pide al motor el fondo del tema (D-21) |
| `UnityAvatarView`, `UnityPlayerHandle.surfaceView` | `core/signavatar/` | La superficie deja de ir por encima de la ventana para que los flotantes y la hoja se pinten encima (D-21) |
| `MainScaffold`, `MainNavHost`, `TranslatorRoute` (ruta tipada), `MainTestTags`, `app/build.gradle.kts`, `AndroidManifest.xml` | `app/` | La ruta ya existe; `MainNavHost` cambia el marcador por `TranslateRoute(stage = { StageRoute(it) })`; `MainScaffold` deja de pintar el escenario (lo pinta el traductor en su hueco, D-18; tras A-18 ninguna sección lo pide y `Routes.kt` ya no tiene `showsStage`, H-07); el manifiesto ya declara `adjustResize` desde T22 y no cambia (la hoja sube con el teclado por su propia ventana, D-11); `app/build.gradle.kts` añade los dos módulos |
| `FakeSignAvatarGateway`, `FakeUserPreferencesRepository`, `FakeAppConfigRepository`, `FakeAnalyticsTracker`, `FakeAppLogger`, `MainDispatcherRule`, `TestDispatcherProvider` | `core/testing/` | Pruebas de dominio y de ViewModel con tiempo virtual; los fakes de preferencias y analítica se amplían |
| `KoinGraphTest`, `MakiSimiApplication.koinModules()` | `app/src/test/`, `app/src/main/` | Los dos módulos Koin nuevos entran en la lista; `KoinGraphTest` añade `SavedStateHandle::class` a los tipos construidos a mano (lo exige `Module.verify()`) |
| Pruebas instrumentadas de `app/src/androidTest` (`createAndroidComposeRule<MainActivity>`, `createComposeRule`, `waitUntil`, etiquetas), `FontScaleTest` | `app/src/androidTest/kotlin/com/makisimi/app/` | Mismo patrón para las pruebas de pantalla y de flujo del traductor con el motor simulado; `FontScaleTest` afirma ahora el lápiz y los flotantes al 200 % y la frase dentro de la franja; `TranslateScreenTest` pasa un hueco vacío como escenario |

## 3. Diseño

```text
maki_simi/
├── settings.gradle.kts                                   (modificado) include :feature:translate:domain y :feature:translate:presentation
├── core/
│   ├── model/src/main/kotlin/com/makisimi/core/model/
│   │   ├── signavatar/EngineTimeouts.kt                  (nuevo) ENGINE_READY_TIMEOUT_MILLIS = 15_000 (D-03)
│   │   ├── preferences/PlaybackSpeed.kt                  (nuevo) enum de los seis pasos de velocidad (A-01) con su valor numérico, su texto estable y `next()` cíclico (A-11, D-20)
│   │   ├── signavatar/SignAvatarModels.kt                (modificado) `Framing.next()` cíclico: Full → Torso → Face → Full (A-11, D-20)
│   │   └── (test) PlaybackSpeedTest, FramingTest           (nuevos) el ciclo completo de cada enum; el plugin jvm.library ya aporta JUnit
│   │   ├── preferences/UserPreferencesRepository.kt      (modificado) playbackSpeed / setPlaybackSpeed, framing / setFraming (A-05)
│   │   ├── config/AppConfig.kt                           (modificado) translateMaxChars = 300 (A-04)
│   │   ├── analytics/InputSource.kt                      (nuevo) Keyboard | Voice | Image (la fuente de RF-019; 006 y 007 la rellenan)
│   │   └── analytics/AnalyticsEvent.kt                   (modificado) TranslationRequested(textLength, signs, source)
│   ├── testing/src/main/kotlin/com/makisimi/core/testing/
│   │   ├── FakeUserPreferencesRepository.kt              (modificado) speedState, framingState
│   │   └── FakeAnalyticsTracker.kt                       (modificado) parámetros permitidos text_length, signs, source; parametersOf del evento nuevo
│   ├── datastore/src/main/kotlin/com/makisimi/core/datastore/
│   │   ├── DataStoreUserPreferencesRepository.kt         (modificado) claves playback_speed y framing
│   │   └── PreferenceCodecs.kt                           (modificado) encode/decode de velocidad («0.5»…«2») y encuadre («full»|«torso»|«face»)
│   ├── remoteconfig/src/main/
│   │   ├── kotlin/.../RemoteConfigKey.kt                 (modificado) TRANSLATE_MAX_CHARS("translate_max_chars", Integer, "300")
│   │   ├── kotlin/.../AppConfigParser.kt                 (modificado) translateMaxChars: entero de 1 a 5000, si no el valor por defecto más error con la clave
│   │   └── res/xml/remote_config_defaults.xml            (modificado) entrada translate_max_chars = 300
│   ├── analytics/src/main/kotlin/.../AnalyticsEventMapper.kt   (modificado) translation_requested → text_length, signs, source
│   └── designsystem/src/
│       ├── main/kotlin/com/makisimi/core/designsystem/theme/
│       │   ├── Tokens.kt                                 (modificado) MakiExtendedColors += highlight, onHighlight, highlightContainer, onHighlightContainer
│       │   ├── ColorSchemes.kt                           (modificado) valores claro y oscuro de los cuatro tokens (paleta Amber/Orange existente)
│       │   └── MakiPalette.kt                            (modificado solo si hace falta un tono nuevo para cumplir AA)
│       ├── main/kotlin/com/makisimi/core/designsystem/components/
│       │   ├── MakiTextField.kt                          (nuevo) campo multilínea con texto de apoyo, estado de error y acción de limpiar
│       │   ├── MakiIconButton.kt                         (nuevo) botón de ícono de 48 dp con contentDescription obligatoria
│       │   ├── MakiChoiceChips.kt                        (nuevo) fila de chips de selección única (MakiChoiceItem(id, label))
│       │   ├── MakiMenuButton.kt                         (nuevo) botón que muestra el valor elegido y abre una lista de MakiChoiceItem
│       │   ├── MakiSnackbarHost.kt                       (nuevo) anfitrión de avisos breves con los colores del tema
│       │   ├── MakiFloatingButton.kt                     (nuevo) botón flotante redondo de 48 dp sobre el avatar, con icono o texto corto, deshabilitable (D-07, D-18)
│       │   └── MakiBottomSheet.kt                        (nuevo) hoja inferior modal con los colores del tema, que sube con el teclado (D-19)
│       └── test/kotlin/.../MakiThemeContrastTest.kt      (modificado) pares highlight / onHighlight y highlightContainer / onHighlightContainer
├── feature/stage/domain/.../ObserveEngineStatusUseCase.kt (modificado) DEFAULT_TIMEOUT_MILLIS = ENGINE_READY_TIMEOUT_MILLIS
├── feature/stage/domain/.../SetAvatarBackgroundUseCase.kt  (nuevo) gateway.setBackgroundColor(hex) (D-21)
├── feature/stage/domain/.../StageDomainModule.kt          (modificado) factoryOf(::SetAvatarBackgroundUseCase)
├── feature/stage/presentation/.../StageContract.kt        (modificado) StageUiIntent.BackgroundChanged(hex) (D-21)
├── feature/stage/presentation/.../StageViewModel.kt       (modificado) recibe SetAvatarBackgroundUseCase y atiende BackgroundChanged
├── feature/stage/presentation/.../StageScreen.kt          (modificado) LaunchedEffect(MakiTheme.colors.background) → BackgroundChanged(«#RRGGBB»)
├── core/signavatar/.../UnityAvatarView.kt                (modificado) setZOrderMediaOverlay(true) antes de adjuntar, en vez de setZOrderOnTop(true) (D-21)
├── feature/translate/
│   ├── domain/
│   │   ├── build.gradle.kts                              (nuevo) makisimi.jvm.library; :core:model, :core:common, koin-core; :core:testing en pruebas
│   │   ├── src/main/kotlin/com/makisimi/feature/translate/domain/
│   │   │   ├── TranslationState.kt                       EngineAvailability, PlaybackPhase, Phrase, TranslationState, TranslationNotice, TranslationUpdate
│   │   │   ├── TranslationReducer.kt                     función pura: fromEngine(SignAvatarState), reduce(state, SignAvatarEvent), sync(state, SignAvatarState)
│   │   │   ├── ObserveTranslationUseCase.kt              Flow<TranslationUpdate>: se suscribe, emite la foto inicial, plazo de arranque, Analyze de recuperación
│   │   │   ├── TextForEngine.kt                          normaliza saltos de línea y tabulaciones a espacios (misma longitud) y detecta texto en blanco
│   │   │   ├── TextLimiter.kt                            recorta al máximo y dice cuántos caracteres quitó (RF-004)
│   │   │   ├── TranslateTextUseCase.kt                   normaliza, rechaza el texto en blanco y pide play (también para «Repetir», D-16)
│   │   │   ├── AnalyzeTextUseCase.kt                     normaliza y pide analyze (vista previa)
│   │   │   ├── ControlPlaybackUseCase.kt                 PlaybackAction: Pause | Resume | Stop
│   │   │   ├── PlayWordUseCase.kt                        palabra ignorada → NotSignable; si no, playSpan(start, end)
│   │   │   ├── SetPlaybackSpeedUseCase.kt                guarda la preferencia (la aplica SyncEnginePreferencesUseCase)
│   │   │   ├── SetFramingUseCase.kt                      guarda la preferencia
│   │   │   ├── SyncEnginePreferencesUseCase.kt           observa velocidad y encuadre, los manda al motor antes de emitirlos; ante SetSpeed rechazado
│   │   │   │                                               vuelve a la última aceptada y registra el error (RF-011)
│   │   │   ├── ObserveTextLimitUseCase.kt                Flow<Int> desde AppConfig.translateMaxChars
│   │   │   ├── TrackTranslationUseCase.kt                AnalyticsEvent.TranslationRequested(longitud, señas, fuente)
│   │   │   ├── TranslateUseCases.kt                      agrupa los diez casos de uso que recibe el ViewModel (D-17)
│   │   │   └── TranslateDomainModule.kt                  translateDomainModule: factory { ObserveTranslationUseCase(gateway = get()) } (parámetro por defecto,
│   │   │                                                   como stageDomainModule), factoryOf para el resto y para TranslateUseCases
│   │   └── src/test/kotlin/com/makisimi/feature/translate/domain/   TranslationReducerTest, ObserveTranslationUseCaseTest, TextForEngineTest, TextLimiterTest,
│   │                                                                 TranslateTextUseCaseTest, AnalyzeTextUseCaseTest, PlayWordUseCaseTest, ControlPlaybackUseCaseTest,
│   │                                                                 SyncEnginePreferencesUseCaseTest, SetPlaybackSpeedUseCaseTest, SetFramingUseCaseTest,
│   │                                                                 ObserveTextLimitUseCaseTest, TrackTranslationUseCaseTest
│   └── presentation/
│       ├── build.gradle.kts                              (nuevo) makisimi.android.feature; :feature:translate:domain
│       ├── src/main/kotlin/com/makisimi/feature/translate/presentation/
│       │   ├── TranslateContract.kt                      TranslateUiState (con derivados), PhraseUi/PlaybackUi/WordUi/SpanUi/PreviewUi, TranslateUiIntent,
│       │   │                                               TranslateUiEffect, TranslateNotice
│       │   ├── TranslateViewModel.kt                     onIntent única entrada; texto en SavedStateHandle; espera del inicio; debounce 600 ms; proyección
│       │   ├── TranslateRoute.kt                         koinViewModel, collectAsStateWithLifecycle, ObserveEffects → snackbar
│       │   ├── TranslateScreen.kt                        pública y sin estado propio; recibe el escenario como hueco `stage`; TranslateTestTags; vistas previas por estado
│       │   ├── components/HighlightedPhrase.kt           FlowRow de piezas: palabras pulsables de 48 dp con su resaltado y huecos de puntuación (D-08)
│       │   ├── components/PhraseSegments.kt              función pura: (texto, palabras, tramo) → piezas con su estilo semántico (probada en JVM)
│       │   ├── components/PreviewPanel.kt                palabras marcadas, leyenda y resumen «n señas · t s» (dentro de la hoja, A-14)
│       │   ├── components/PhraseStrip.kt                 franja superior: HighlightedPhrase hasta tres líneas (después se desplaza) con la región viva sin texto
│       │   │                                               visible (RF-021, RNF-002, D-18)
│       │   ├── components/FloatingControls.kt            columna izquierda de MakiFloatingButton: pausar/reanudar, detener, repetir, velocidad («1×», cíclica) y
│       │   │                                               encuadre (icono, cíclico) (D-06, D-20); lápiz abajo a la derecha que abre la hoja (RF-020)
│       │   ├── components/ComposerSheet.kt               MakiBottomSheet con TranslateInput, PreviewPanel, motivo de no disponibilidad y «Traducir» (D-19)
│       │   ├── components/TranslateInput.kt              MakiTextField con contador, limpiar y «Traducir»
│       │   └── TranslateModule.kt                        translateModule: viewModelOf(::TranslateViewModel)
│       ├── src/main/res/values/strings.xml               todos los textos de la sección (avisos, controles, leyenda, accesibilidad)
│       ├── src/main/res/drawable/                        ic_translate_pause, ic_translate_stop, ic_translate_framing_full, ic_translate_framing_torso, ic_translate_framing_face (A-15)
│       └── src/test/kotlin/com/makisimi/feature/translate/presentation/   TranslateViewModelTest, PhraseSegmentsTest
├── app/
│   ├── build.gradle.kts                                  (modificado) implementation de :feature:translate:domain y :presentation
│   └── src/
│       ├── main/AndroidManifest.xml                      (modificado en T22, sin cambios en la revisión) MainActivity con android:windowSoftInputMode="adjustResize" (D-11)
│       ├── main/kotlin/com/makisimi/app/
│       │   ├── MakiSimiApplication.kt                    (modificado) koinModules += translateDomainModule, translateModule
│       │   ├── navigation/MainNavHost.kt                 (modificado) composable<TranslatorRoute> { TranslateRoute(stage = { StageRoute(it) }) } (D-18)
│       │   ├── navigation/Routes.kt                      (modificado) sin showsStage: el traductor pinta el escenario en su hueco (D-18, A-18, H-07)
│       │   └── ui/MainScaffold.kt                        (modificado) ya no pinta el escenario ni mira el teclado: solo NavHost, barra e insignia (D-11, D-18, H-07)
│       ├── test/kotlin/com/makisimi/app/KoinGraphTest.kt (modificado) SavedStateHandle::class entre los tipos construidos a mano
│       └── androidTest/kotlin/com/makisimi/app/          (modificados en la revisión) TranslateScreenTest, TranslatorFlowTest, TranslatorPreviewTest, TranslatorControlsTest,
│                                                           TranslatorRestoreTest, TranslatorKeyboardTest, FontScaleTest y TranslatorTestSupport: sin PHRASE_SIGNS; la región viva se
│                                                           lee con hasContentDescription sobre CURRENT_WORD; typeAndTranslate abre la hoja con COMPOSE antes de escribir;
│                                                           isKeyboardVisible lee los insets de la ventana que contiene el campo (la de la hoja); se omite si el dispositivo
│                                                           no muestra teclado en pantalla (lo cubre T28 a mano)
├── docs/arquitectura.md                                  (modificado) módulos translate, Koin, puertos ampliados, constante del plazo, tokens nuevos
└── docs/firebase.md                                      (modificado) clave translate_max_chars y evento translation_requested
```

Responsabilidades y relaciones:

- **Reductor (`TranslationReducer`, dominio).** Función pura con tres entradas:
  - `fromEngine(engine)`: `availability = Ready` si `engine.ready`, si no `Loading`; si `engine.playback` lleva texto, `phrase = Phrase(text, words = null, signs = null)` y `phase = Playing(span)` o `Paused(span)`; si no, `Idle`.
  - `sync(state, engine)`: pone `availability = Ready` cuando `engine.ready` (nunca vuelve a `Loading`); ajusta solo `phase` y su tramo según `engine.playback`; si el motor informa un texto distinto del de `state.phrase`, crea `Phrase(text, words = lastAnalysis?.takeIf { it.text == text }?.words, signs = lastAnalysis?.takeIf { it.text == text }?.signs)` (el gateway Unity actualiza `state` antes de emitir el evento `Started`, así que con el motor real la frase nueva nace aquí y el evento la completa). Nunca modifica `words` ni `signs` de una frase que ya los tiene, ni `lastAnalysis`.
  - `reduce(state, event)` devuelve `TranslationUpdate(state, notice?)`: `Ready` → `availability = Ready`. `Analyzed(a)` → `lastAnalysis = a` y, si `phrase.text == a.text` y la frase no tiene palabras, `phrase = phrase.copy(words = a.words, signs = phrase.signs ?: a.signs)` (D-02). `Started(text, signs)` → si `phrase.text == text`, `phrase = phrase.copy(words = phrase.words ?: lastAnalysis?.takeIf { it.text == text }?.words, signs = phrase.signs ?: signs)` (un `PlaySpan`, un reenvío de la misma frase o la frase que `sync` creó un instante antes no pierden nada); si es otra frase, `phrase = Phrase(text, lastAnalysis?.takeIf { it.text == text }?.words, signs)`; en ambos casos `phase = Playing(span = null)`. `SpanStarted(span)` → solo cambia el tramo de la fase (`Playing(span)`; si estaba `Paused`, `Paused(span)`; si estaba `Idle`, `Playing(span)`). `Completed` y `Stopped` → `Idle` conservando la frase. `Paused` → `Paused(span)` si estaba `Playing`; `Resumed` → `Playing(span)` si estaba `Paused`. `Failed(error)` se clasifica **primero por `command`** y solo las órdenes de reproducción tocan la fase: `Play`, `PlayAppend` o `Replay` con `NoSigns` → aviso `NoSigns`, fase sin cambios (el motor conserva lo que estuviera en curso, A-09); con cualquier otro código → aviso `PlaybackFailed`, fase sin cambios; `PlaySpan` con `NoSigns` → aviso `WordNotSignable`, fase sin cambios; `PlaySpan` con otro código → `PlaybackFailed`, fase sin cambios; un `command` vacío o que no es ninguna orden del puerto mientras la fase es `Playing` o `Paused` → aviso `PlaybackFailed` e `Idle` sin tramo (caso límite «error a mitad de la frase»), y con la fase `Idle` → sin cambio y sin aviso; `Analyze`, `SetSpeed`, `SetFraming`, `SetAvatar`, `GetCatalog` y el resto de órdenes → sin cambio y sin aviso (los trata quien las envió). Mientras `availability == Loading`, cualquier `Failed` deja `availability = Unavailable(error)`. `AvatarChanged` y `CatalogReceived` → sin cambio y sin aviso (si el motor pasó a reposo al cambiar de avatar, lo corrige `sync`).
- **`ObserveTranslationUseCase`.** `channelFlow` que **primero** se suscribe a `gateway.events` y a `gateway.state` y después emite la foto inicial `fromEngine(gateway.state.value)`; así una respuesta síncrona del motor simulado a una orden propia no se pierde. Cada evento pasa por `reduce` y cada cambio de estado del motor por `sync` (para no perder una transición que llegue solo por `status`). Siempre que el estado tenga una frase sin palabras cuyo texto no se haya pedido ya, llama a `gateway.analyze(text)` (recuperación tras volver de otra sección, tras un `status` o tras un `Started` sin análisis coincidente, D-02). Un plazo de `ENGINE_READY_TIMEOUT_MILLIS` arranca si la foto inicial no está lista y se cancela al llegar `Ready`; si vence, `availability = Unavailable(null)` (D-03). Emite `TranslationUpdate`; el ViewModel traduce `state` a `TranslateUiState` y `notice` a un efecto.
- **Órdenes.** `TranslateTextUseCase(text)` normaliza con `TextForEngine` (saltos de línea, retornos y tabulaciones → espacio, misma longitud, D-10), devuelve `TranslateRequest.Rejected` si queda en blanco y, si no, llama a `gateway.play(normalized)` y devuelve `TranslateRequest.Sent(normalized)`. «Repetir» reutiliza `TranslateTextUseCase(phrase.text)` en lugar de `replay()` (D-16). `AnalyzeTextUseCase` hace lo mismo con `analyze`. `ControlPlaybackUseCase(PlaybackAction)` reparte `pause`/`resume`/`stop`. `PlayWordUseCase(word: WordAnalysis)` devuelve `PlayWordResult.NotSignable` si `word.kind == Ignored` (RF-013) y, si no, pide `gateway.playSpan(word.start, word.end)` (RF-012, A-03: el motor sustituye lo que estuviera en curso).
- **Preferencias (D-04).** `SetPlaybackSpeedUseCase` y `SetFramingUseCase` solo persisten. `SyncEnginePreferencesUseCase` combina `playbackSpeed` y `framing` del repositorio, manda al motor cada valor nuevo (`distinctUntilChanged` por campo) **antes** de emitir `TranslatorPreferences(speed, framing)`, recuerda la última velocidad enviada sin rechazo y observa `gateway.events`: ante `Failed(InvalidValue, command = "SetSpeed")` vuelve a guardar la última aceptada y registra `logger.error("SyncEnginePreferencesUseCase", "setSpeed")` (RF-011, sin aviso al usuario). Así los valores guardados se aplican al arrancar (RF-010 «recordarla entre sesiones», RF-015), cada cambio llega al motor por una sola vía también cuando 004 los edite, y el ViewModel no conoce ningún puerto (P4).
- **Límite (RF-004).** `ObserveTextLimitUseCase` expone `AppConfig.translateMaxChars`. `TextLimiter.limit(text, max)` devuelve el texto recortado y cuántos caracteres quitó; el ViewModel la aplica a cada `TextChanged` y emite el aviso `Trimmed(max)` cuando hubo que recortar y el texto nuevo añadía más de un carácter de golpe respecto al anterior (un pegado, aunque sobrara un solo carácter); teclear en el límite recorta sin avisar. Si el límite remoto baja por debajo del texto ya escrito (caso límite), no se recorta: `isOverLimit` pinta el contador en rojo y deshabilita «Traducir».
- **ViewModel.** `TranslateViewModel(savedStateHandle: SavedStateHandle, useCases: TranslateUseCases)` (D-17). El texto escrito vive en `savedStateHandle["field_text"]` y se refleja en el estado (RF-017, D-09). Un flujo del texto con `debounce(600)` (`@OptIn(FlowPreview::class)`) dispara `analyzeText` solo con el motor listo y texto no en blanco (RF-014, A-02, D-05); cuando `SyncEnginePreferencesUseCase` emite una velocidad nueva y hay vista previa visible, se repite el análisis para que la duración estimada sea la de la velocidad ya enviada al motor. **Espera del inicio (D-15):** `TranslateClicked` con `canTranslate` pone `awaitingStart = true`, guarda `pendingSource` (`Keyboard` en 002) y llama a `translateText`; `ReplayClicked` con `canReplay` hace lo mismo con `phrase.text` y `pendingSource = null`. La bandera es del ViewModel (no del dominio) y va con `pendingText` (el texto normalizado que devolvió `TranslateRequest.Sent`, o la frase en «Repetir»); se libera por **inicio confirmado**, `state.phrase?.text == pendingText && state.phase == Playing(span = null)` (con `Play` ambos motores producen exactamente eso con el texto nuevo, por el evento `Started` o, en Unity, por `sync` un instante antes), por un aviso `NoSigns`/`PlaybackFailed`, porque la disponibilidad pasa a `Unavailable` o porque el usuario pulsa «Detener»; mientras tanto `canTranslate` y `canReplay` son falsos (caso límite «doble toque»). Un `Analyzed` intermedio no la toca, y tampoco un `SpanStarted` de la frase anterior que siga signando (A-09): por eso la condición mira el texto y el tramo nulo y no «cualquier cambio de fase». Si la espera se abrió con `pendingSource != null`, `trackTranslation(textLength, signs, source)` se llama una sola vez por petición en cuanto la frase nueva tiene `signs` conocidas (en el mismo `Started` o, si `sync` creó la frase antes de que llegara el análisis, al completarse); un «Repetir» no registra (RF-019, D-12). `pendingSource` se descarta cuando la espera se libera por un aviso, por `Unavailable` o por «Detener» (la frase pedida no empezó); si se libera por inicio confirmado, el registro se hace en el primer estado con `phrase.signs != null`, aunque el texto coincida con la frase anterior. `ClearClicked` vacía el campo y la vista previa sin tocar frase ni reproducción (RF-018). **Hoja de escritura (D-19):** `composerOpen` vive en `savedStateHandle["composer_open"]` y se refleja en el estado; `ComposeClicked` la abre y `ComposerDismissed` la cierra sin tocar el texto (borrador, A-13, RF-020). `TranslateClicked` deja además la marca `closeComposerOnStart`; cuando la espera se libera por inicio confirmado, el ViewModel vacía `fieldText` y `preview`, pone `composerOpen = false` y quita la marca (A-12, RF-001); si se libera por un aviso, por `Unavailable` o por «Detener», solo quita la marca y la hoja sigue abierta con su texto (RF-003). La marca sobrevive a un `ComposerDismissed` intermedio: si el motor confirma después, el borrador se vacía igualmente (caso límite). «Repetir» no toca la hoja. **Pasos (D-20):** `SpeedStepClicked` llama a `setPlaybackSpeed(speed.next())` y `FramingStepClicked` a `setFraming(framing.next())`; el valor nuevo llega al estado por `SyncEnginePreferencesUseCase` como hasta ahora (RF-010, RF-015, A-11). `WordTapped(index)` toma `phrase.words[index]` y llama a `playWord`, que puede devolver `NotSignable` → aviso. La vista previa se calcula cuando `lastAnalysis.text == TextForEngine.normalize(fieldText)` y la pantalla solo la pinta dentro de la hoja (A-14). Los avisos viajan como `TranslateUiEffect.ShowNotice(TranslateNotice)` (D-14).
- **Pantalla (D-18).** `TranslateScreen(state, onIntent, snackbarHostState, stage)` es pública (la prueban `TranslateScreenTest` y las vistas previas) y sin estado propio; **cada subcomposable recibe campos concretos del estado (tipos estables), nunca `state` entero**, para que un tramo nuevo recomponga solo `HighlightedPhrase` (RNF-001). Es una columna con dos partes: arriba, solo cuando hay frase confirmada, `PhraseStrip` (RF-021): `HighlightedPhrase` sobre el fondo de la app, sin encabezado ni contador de señas, con `heightIn(max = MakiTheme.sizes.touchTarget * 3)` (cada fila de palabras mide al menos la zona táctil, y al 200 % la línea de bodyLarge mide lo mismo) y `verticalScroll` para las frases más largas; su raíz lleva `liveRegion = Polite` y una `contentDescription` que dice «Signando «buenos»», «Deletreando «a» de «David»», «En pausa» o «Avatar en reposo» (etiqueta `CURRENT_WORD`, RNF-002) sin pintar texto. Debajo, con `weight(1f)`, un `Box` que primero llama al hueco `stage(Modifier.fillMaxSize())` (lo rellena `:app` con `StageRoute`) y encima coloca `FloatingControls`: a la izquierda, centrada en vertical, una columna de `MakiFloatingButton` con pausar/reanudar (icono de pausa o `PlayArrow`, etiquetas `PAUSE_RESUME`), detener (`STOP`), repetir (`REPLAY`), velocidad (texto `translate_speed_label` = «%1$s×» con `PlaybackSpeed.wire`, etiqueta `SPEED`, descripción «Velocidad, 1×») y encuadre (icono `ic_translate_framing_full|torso|face`, etiqueta `FRAMING`, descripción «Encuadre, torso»); abajo a la derecha el lápiz (`Icons.Filled.Edit`, etiqueta `COMPOSE`, descripción «Escribir»), que emite `ComposeClicked`; 006 y 007 apilarán los suyos encima (A-16). Los flotantes de reproducción, velocidad y encuadre se deshabilitan según `canPause`/`canResume`, `canStop`, `canReplay` e `isReady` (RF-016); el lápiz siempre está habilitado (se puede escribir con el motor cargando). Cuando `state.composerOpen` es cierto, `ComposerSheet` muestra un `MakiBottomSheet` (`onDismissRequest` → `ComposerDismissed`) con `TranslateInput` (campo `FIELD` con contador, `CLEAR`, y el botón `TRANSLATE`), bajo él `PreviewPanel` si hay `preview` (RF-014) y, si el motor no está listo, el `MakiTag` `ENGINE_STATUS` con «El avatar se está preparando» o «El avatar no está disponible» (RF-016); al abrirse pide el foco del campo y muestra el teclado (`FocusRequester` + `LaunchedEffect` tras el primer fotograma y `SoftwareKeyboardController.show()`), y su contenido lleva `imePadding()` para que el teclado nunca tape el campo ni «Traducir» (RNF-004, D-11). Como la hoja es una ventana aparte, contiene su propio `MakiSnackbarHost` con el mismo `SnackbarHostState`: la pantalla compone el anfitrión dentro de la hoja mientras `composerOpen` es cierto y en el `Box` de la sección cuando está cerrada, así los avisos de RF-003 y RF-004 se ven donde está el usuario (D-14). `HighlightedPhrase` recibe `text`, `words: ImmutableList<WordUi>` y `currentSpan: SpanUi?`; `PhraseSegments` (pura) parte el texto confirmado en piezas: una por palabra del análisis (índices `[start, end)`) y una por cada hueco entre palabras (espacios y puntuación, no pulsables). Cada palabra es un composable `PhraseWord(segment, onClick)` dentro de un `FlowRow`, con `Modifier.clickable(role = Role.Button)` para **toda** palabra (también las ignoradas, que `PlayWordUseCase` resuelve con el aviso de RF-013), `Modifier.minimumInteractiveComponentSize()` (zona táctil mínima de 48 × 48 dp también para «a» o «y», P5) y una `contentDescription` «buenos, con seña» / «David, se deletrea» / «你好, se ignora». Estilos semánticos de `PhraseSegments`: palabra con seña en `onSurface`; deletreada con subrayado y `secondaryContainer`/`onSecondaryContainer`; ignorada en `onSurfaceVariant` cursiva; palabra en curso con fondo `highlightContainer`, texto `onHighlightContainer` y negrita; letra en curso con fondo `highlight`, texto `onHighlight` y negrita sobre ese rango dentro de su palabra deletreada, que conserva su subrayado (siempre color y fondo juntos, los pares que prueba `MakiThemeContrastTest`; RNF-002: color más otro medio). Una palabra de más de 40 letras ocupa su pieza y `softWrap` la parte dentro de la pieza sin afectar al resaltado por índices. La leyenda de la vista previa usa `MakiTag` (Info «Con seña», Neutral «Deletreada», Warning «Ignorada») y el resumen «8 señas · 4 s».
- **Sistema de diseño (D-07).** `MakiTextField` (multilínea, `supportingText` para el contador, `isError`, acción de limpiar con descripción), `MakiIconButton` (48 dp, `contentDescription` obligatoria, `enabled`), `MakiSnackbarHost`, `MakiFloatingButton` (`Surface(onClick, enabled)` circular de `touchTarget` × `touchTarget` con `shadowElevation`, fondo `surfaceContainerHigh` y tres variantes: `ImageVector`, `Painter` y texto; la de texto crece a lo ancho con `defaultMinSize` y `labelLarge` con `maxLines = 1`, para que «1.25×» quepa al 200 %; deshabilitado, el contenedor baja su alfa y el contenido pasa a `onSurfaceVariant` sin sombra, con la constante de alfa definida en `core/designsystem`, y `TranslateScreenTest` lo afirma con `assertIsNotEnabled`) y `MakiBottomSheet` (`ModalBottomSheet` con `skipPartiallyExpanded`, colores del tema y contenido con `imePadding()`). `MakiChoiceChips` y `MakiMenuButton` nacieron para la disposición anterior y quedan en el sistema para 004 y 005; el traductor ya no los usa. Las pantallas no importan componentes de Material que el sistema ya tenga; `Scaffold`, `Text`, `Icon`, `FlowRow` y disposición sí.
- **`:app`.** `MainNavHost` llama a `TranslateRoute(stage = { modifier -> StageRoute(modifier) })` en `TranslatorRoute`: `:app` sigue siendo quien junta las dos features (P2) y el traductor no conoce `:feature:stage`. `MainScaffold` ya no pinta el escenario ni mira el teclado (D-18; tras A-18 ninguna sección lo pedía y `bd1aa7d` retiró `showsStage` y la fracción de altura, H-07); `app/build.gradle.kts` añade los dos módulos; `MakiSimiApplication.koinModules()` añade `translateDomainModule` y `translateModule`; `KoinGraphTest` añade `SavedStateHandle::class` a los tipos que `verify()` no puede resolver; el manifiesto conserva `android:windowSoftInputMode="adjustResize"` en `MainActivity` (lo usa la ventana principal; la hoja no lo necesita, D-11). `FontScaleTest` cambia su aserción del destino inicial («Próximamente») por el campo del traductor.
- **Escenario y superficie (D-21).** Para que los flotantes y la hoja se vean sobre el avatar real, `UnityAvatarView` deja la `SurfaceView` en el orden normal (`setZOrderMediaOverlay(true)`, llamado antes de `addView`; formato `TRANSLUCENT` como hasta ahora): la ventana abre un hueco y Compose pinta encima lo que va después. Como bajo la ventana no hay fondo de la app, el escenario pide al motor que pinte el suyo con el color de fondo del tema: `StageScreen` observa `MakiTheme.colors.background` y, en un `LaunchedEffect` del color, emite `StageUiIntent.BackgroundChanged(hex)` («#RRGGBB»); `StageViewModel` llama a `SetAvatarBackgroundUseCase(hex)` → `gateway.setBackgroundColor(hex)` (encolada si el motor aún no está listo). Con el tema claro u oscuro, el color sale de la misma paleta que pinta el `Scaffold`, así que detrás del avatar se sigue viendo «el fondo de la app» (001 RF-016). El avatar simulado ya pinta `state.background`, que pasa de transparente al mismo color: sin cambio visible. Hasta que llega «listo» el hueco no tiene nada pintado (negro) y, tras el primer fotograma, muestra el fondo propio del motor hasta que este procesa la orden encolada: por eso `StageScreen` cubre la superficie con un velo del color de fondo del tema mientras el estado no es `Ready` y lo desvanece entonces (001 A-12, T43; detectado por David tras el cierre).
- **Privacidad (RNF-003).** El texto solo va al gateway. Los errores no fatales se registran con `logger.error(component, operation)` sin causa cuando el mensaje del motor podría citar el texto; el evento de analítica lleva longitud, señas y fuente; `SavedStateHandle` queda en el dispositivo. `FakeAnalyticsTracker` falla si aparece un parámetro fuera de la lista.

## 4. Trazabilidad

| Requisito | Componentes que lo implementan | Prueba que lo demuestra |
|-----------|--------------------------------|-------------------------|
| RF-001 | `TranslateTextUseCase`, `TranslationReducer` (`Started` → frase confirmada y `Playing`), `TranslateViewModel` (espera del inicio; al confirmarse el inicio vacía el campo y cierra la hoja, A-12), `PhraseStrip`/`HighlightedPhrase` | `TranslateTextUseCaseTest`: «envía el texto normalizado al motor»; `TranslationReducerTest`: «started fija la frase confirmada con las palabras del último análisis», «sync con la frase nueva antes de started enlaza el análisis y started no pierde palabras ni señas»; `TranslateViewModelTest`: «traducir envía el texto y queda a la espera del inicio», «started muestra la frase confirmada con sus señas previstas», «al confirmar el inicio se vacía el campo y se cierra la hoja», «un tramo de la frase anterior durante la espera no cierra la hoja ni vacía el campo», «con el estado antes que el evento sync confirma el inicio y cierra la hoja», «la espera se abre antes de enviar la orden y un motor que confirma en la misma llamada cierra la hoja»; `TranslatorFlowTest` (dispositivo): «escribir en la hoja traducir y ver la frase en la franja con el primer tramo resaltado y la hoja cerrada» |
| RF-002 | `TranslateUiState.canTranslate`, `TextForEngine.isBlank`, `TranslateTextUseCase` | `TranslateViewModelTest`: «con el campo en blanco traducir está deshabilitado y no se envía nada»; `TextForEngineTest`: «solo espacios tabulaciones y saltos de línea cuenta como blanco», «la puntuación sola no es blanco»; `TranslateTextUseCaseTest`: «rechaza el texto en blanco sin llamar al motor» |
| RF-003 | `TranslationReducer` (`Failed(NoSigns, Play)` → aviso `NoSigns`, fase sin cambios, A-09), `TranslateViewModel` (conserva el campo, libera la espera), `TranslateScreen` (snackbar) | `TranslationReducerTest`: «NO_SIGNS a Play en reposo avisa sin señas y queda en reposo» (escenario de la spec), «NO_SIGNS a Play con otra frase en curso avisa y la frase continúa» (A-09); `TranslateViewModelTest`: «sin señas muestra el aviso conserva el texto del campo y vuelve a permitir traducir», «sin señas la hoja sigue abierta», «sin señas tras un tramo de la frase anterior la hoja sigue abierta con su texto»; `TranslatorFlowTest`: «sin señas el aviso se ve dentro de la hoja abierta» |
| RF-004 | `ObserveTextLimitUseCase`, `TextLimiter`, `TranslateViewModel`, `TranslateInput` (contador, `isError`) | `TextLimiterTest`: «recorta a máximo y dice cuántos quitó», «no toca un texto dentro del límite»; `ObserveTextLimitUseCaseTest`: «lee el máximo de la configuración remota»; `TranslateViewModelTest`: «pegar más del máximo recorta y avisa con el máximo», «teclear en el límite no avisa», «el contador refleja el texto y el máximo»; `AppConfigParserTest`: «translate_max_chars inválido usa 300 y registra la clave»; `TranslateScreenTest`: «un aviso se muestra dentro de la hoja abierta» |
| RF-005 | `TranslationReducer` (`SpanStarted`, `Completed`), `PhraseSegments`, `HighlightedPhrase` | `TranslationReducerTest`: «span resalta solo el tramo en curso», «completed quita el resaltado y conserva la frase»; `PhraseSegmentsTest`: «la palabra en curso lleva el estilo de resaltado y ninguna otra»; `TranslatorFlowTest`: «al terminar la frase no queda resaltado» |
| RF-006 | `TranslationReducer` (tramo `Letter`), `PhraseSegments` (letra dentro de palabra deletreada) | `PhraseSegmentsTest`: «una letra en curso resalta la letra y mantiene la palabra deletreada marcada»; `TranslationReducerTest`: «un tramo de letra conserva la palabra deletreada» |
| RF-007 | `ControlPlaybackUseCase(Pause/Resume)`, `TranslationReducer` (`Paused` conserva tramo, `Resumed`), `FloatingControls` (botón «Reanudar») | `ControlPlaybackUseCaseTest`: «cada acción manda su orden»; `TranslationReducerTest`: «paused conserva el tramo y resumed continúa»; `TranslateViewModelTest`: «pausar muestra reanudar con el tramo en curso»; `TranslatorControlsTest` (dispositivo): «pausar muestra Reanudar y reanudar continúa» |
| RF-008 | `ControlPlaybackUseCase(Stop)`, `TranslationReducer` (`Stopped` → `Idle` con frase), `TranslateUiState.canReplay` | `TranslationReducerTest`: «stopped vuelve al reposo sin tramo y conserva la frase»; `TranslateViewModelTest`: «detener conserva el texto y habilita repetir»; `TranslatorControlsTest`: «detener deja Repetir disponible» |
| RF-009 | `TranslateViewModel.ReplayClicked` → `TranslateTextUseCase(phrase.text)` (D-16), `TranslateUiState.canReplay` | `TranslateViewModelTest`: «repetir vuelve a enviar la frase confirmada sin registrar analítica», «sin frase anterior repetir está deshabilitado»; `TranslatorControlsTest`: «repetir vuelve a signar la frase entera» |
| RF-010 | `PlaybackSpeed` (`next()`), `SetPlaybackSpeedUseCase`, `SyncEnginePreferencesUseCase`, `PreferenceCodecs`, `MakiFloatingButton` de texto, `translate_speed_label` | `SetPlaybackSpeedUseCaseTest`: «guarda el paso elegido»; `SyncEnginePreferencesUseCaseTest`: «aplica la velocidad guardada al motor al arrancar y cada cambio antes de emitirla»; `PreferenceCodecsTest`: «la velocidad se guarda y se lee por su texto estable»; `PlaybackSpeedTest`: «next recorre los seis pasos en orden y de 2× vuelve a 0,5×»; `TranslateViewModelTest`: «pulsar velocidad avanza un paso lo guarda y el botón lo muestra», «en 2× pulsar velocidad vuelve a 0,5×»; `TranslateScreenTest`: «la velocidad 0,5 se muestra como 0.5×»; `TranslatorControlsTest`: «pulsar velocidad pasa de 1× a 1.25×» |
| RF-011 | `SyncEnginePreferencesUseCase` (`Failed(InvalidValue, SetSpeed)` → vuelve a la última aceptada y `logger.error`), `TranslationReducer` (ignora `SetSpeed`) | `SyncEnginePreferencesUseCaseTest`: «una velocidad rechazada vuelve a la anterior y registra un error no fatal sin texto»; `TranslationReducerTest`: «INVALID_VALUE a SetSpeed durante la frase no cambia la fase ni avisa»; `TranslateViewModelTest`: «velocidad rechazada no muestra ningún aviso» |
| RF-012 | `PlayWordUseCase`, `HighlightedPhrase` (`PhraseWord` pulsable), `TranslateViewModel.WordTapped`, `TranslationReducer` (`Started` de la misma frase conserva palabras) | `PlayWordUseCaseTest`: «una palabra con seña o deletreada pide su tramo»; `TranslateViewModelTest`: «tocar una palabra con seña pide su tramo»; `TranslationReducerTest`: «started de la misma frase conserva palabras y señas aunque el último análisis sea de otro texto»; `TranslatorFlowTest`: «tocar una palabra la vuelve a signar sola y la frase conserva sus marcas»; desde 012 A-13 (A-21), mientras se repite la palabra las demás conservan el aspecto de la frase terminada: `TranslateViewModelTest`: «al repetir buenos sola las demás palabras conservan el aspecto de la frase terminada», «tocar una palabra mientras suena la frase deja las demás con el aspecto de la frase terminada», «si el motor rechaza la palabra tocada la frase en curso conserva su avance», «si el motor rechaza otra palabra tocada durante la repetición sigue marcada la primera», «repetir tras tocar una palabra vuelve a marcar el avance de la frase entera»; `TranslatorFlowTest`: «mientras se repite una palabra las de después no quedan pendientes» |
| RF-013 | `PlayWordUseCase` (`NotSignable`), `HighlightedPhrase` (las ignoradas también son pulsables), `TranslationReducer` (`Failed(NoSigns, PlaySpan)`), aviso «Esta palabra no se signa» | `PlayWordUseCaseTest`: «una palabra ignorada no envía nada»; `TranslateViewModelTest`: «tocar una palabra ignorada avisa sin cambiar la reproducción»; `TranslateScreenTest`: «tocar una palabra ignorada emite WordTapped»; `TranslatorFlowTest`: «tocar 你好 muestra Esta palabra no se signa y el avatar sigue igual» (A-08) |
| RF-014 | `AnalyzeTextUseCase`, `TranslateViewModel` (`debounce(600)`, solo con motor listo), `TranslationReducer` (`lastAnalysis`), `PreviewPanel` dentro de `ComposerSheet` | `AnalyzeTextUseCaseTest`: «pide el análisis del texto normalizado»; `TranslateViewModelTest`: «la vista previa se pide 600 ms después de dejar de escribir», «no se pide con el motor sin estar listo», «la vista previa muestra palabras señas y duración», «una velocidad nueva repite el análisis de la vista previa»; `TranslatorPreviewTest` (dispositivo): «la vista previa marca David como deletreada y resume las señas» (dentro de la hoja) |
| RF-015 | `Framing.next()`, `SetFramingUseCase`, `SyncEnginePreferencesUseCase`, `PreferenceCodecs`, `MakiFloatingButton` con `ic_translate_framing_*` | `SetFramingUseCaseTest`: «guarda el encuadre elegido»; `SyncEnginePreferencesUseCaseTest`: «aplica el encuadre guardado al motor» (revisada por la 004, D-01: pasa a `SyncEngineSettingsUseCaseTest` y aquí queda «no manda el encuadre al motor y lo emite»); `FramingTest`: «next recorre cuerpo torso y cara y vuelve a cuerpo»; `TranslateViewModelTest`: «pulsar encuadre pasa a torso lo guarda y el botón lo muestra», «en cara pulsar encuadre vuelve a cuerpo»; `TranslatorControlsTest`: «pulsar encuadre pasa a torso» |
| RF-016 | `EngineAvailability`, `ObserveTranslationUseCase` (plazo y `Failed` antes de listo), `TranslateUiState.isReady`, `ComposerSheet` (etiqueta `ENGINE_STATUS`), `FloatingControls` deshabilitados | `ObserveTranslationUseCaseTest`: «sin listo en quince segundos queda no disponible», «un fallo antes de listo deja no disponible», «con el motor listo la disponibilidad es lista», «el plazo no se dispara si ready ya llegó»; `TranslateViewModelTest`: «con el motor cargando se escribe pero no se traduce»; `TranslateScreenTest`: «con el motor cargando se lee El avatar se está preparando y Traducir está deshabilitado» (con la hoja abierta), «con el motor cargando los flotantes están deshabilitados» |
| RF-017 | `SavedStateHandle` (`field_text`, `composer_open`) en `TranslateViewModel`, `TranslationReducer.fromEngine` y `sync`, `ObserveTranslationUseCase` (Analyze de recuperación), ViewModel en el alcance de la entrada de navegación | `ObserveTranslationUseCaseTest`: «arranca con la foto del motor y pide el análisis de la frase en curso después de suscribirse» (con un gateway que responde en la misma llamada), «con el estado antes que el evento la frase nueva conserva análisis y señas» (el fake hace `updateState` antes de `emit(Started)`); `TranslationReducerTest`: «la foto del motor en pausa restaura frase tramo y fase»; `TranslateViewModelTest`: «restaura el texto escrito del estado guardado», «restaura la hoja abierta del estado guardado»; `TranslatorRestoreTest` (dispositivo): «al volver del catálogo el borrador y la pausa se conservan» |
| RF-018 | `TranslateViewModel.ClearClicked` | `TranslateViewModelTest`: «limpiar vacía el campo y la vista previa sin tocar la frase ni la reproducción» |
| RF-020 | `TranslateUiState.composerOpen`, `TranslateViewModel` (`ComposeClicked`, `ComposerDismissed`, borrador en `SavedStateHandle`), `ComposerSheet`/`MakiBottomSheet` (foco inicial y teclado), botón `COMPOSE` de `FloatingControls` | `TranslateViewModelTest`: «abrir la hoja la deja abierta y cerrarla conserva el borrador», «restaura la hoja abierta del estado guardado»; `TranslatorKeyboardTest` (dispositivo): «el lápiz abre la hoja con el campo enfocado y el teclado y al cerrarla el borrador se conserva» |
| RF-021 | `TranslateScreen` (columna: `PhraseStrip` y `Box` con el hueco `stage`, `FloatingControls` y el lápiz), `MainNavHost` (pasa `StageRoute`), `Routes.kt` y `MainScaffold` (sin escenario propio tras A-18), `UnityAvatarView` (orden normal de la superficie) y `StageScreen`/`SetAvatarBackgroundUseCase` (fondo del tema, D-21) | `TranslateScreenTest`: «sin frase no hay franja y el hueco del escenario ocupa la sección», «con frase la franja va encima y los cinco flotantes y el lápiz están presentes»; `TranslatorFlowTest`: «la frase se ve en la franja sin desplazar y los flotantes están visibles»; `FontScaleTest`: «la frase confirmada se lee completa al 200 %»; `SetAvatarBackgroundUseCaseTest`: «pide al motor el color recibido»; `StageViewModelTest`: «un fondo nuevo llega al motor»; con `unityDevDebug` en el moto g84 (T28): flotantes y hoja visibles sobre el avatar real y fondo del tema en claro y oscuro |
| RF-019 | `AnalyticsEvent.TranslationRequested`, `InputSource`, `TrackTranslationUseCase`, `AnalyticsEventMapper`, `TranslateViewModel` (al confirmarse el inicio, por `Started` o por `sync`) | `TrackTranslationUseCaseTest`: «registra longitud señas y fuente»; `TranslateViewModelTest`: «registra el evento al empezar la frase tras analysis y started sin el texto», «con el estado antes que el evento registra una sola vez»; `AnalyticsEventMapperTest`: «translation_requested lleva text_length signs y source»; `FakeAnalyticsTracker` falla ante cualquier otro parámetro |
| RNF-001 | `HighlightedPhrase` con `PhraseWord` de entradas estables; subcomposables que reciben campos; `TranslateUiState` cambia solo el tramo en cada aviso | `TranslateViewModelTest`: «un tramo nuevo cambia solo el tramo en curso del estado»; medición en la certificación (marca de tiempo del evento frente al fotograma y contador de recomposiciones del Layout Inspector: solo la palabra que entra y la que sale) |
| RNF-002 | `PhraseSegments` (color más subrayado, negrita o cursiva, siempre con su color de texto), región viva sin texto visible en `PhraseStrip` (etiqueta `CURRENT_WORD`), `contentDescription` con nombre y valor en cada `MakiFloatingButton` y en cada palabra, desplazamiento vertical dentro de la franja | `PhraseSegmentsTest`: «cada estilo distingue por color y por otro medio y fija texto y fondo del mismo par»; `TranslatorFlowTest`: «la región viva anuncia la palabra en curso» (por su descripción); `TranslateScreenTest`: «los botones de velocidad y encuadre describen Velocidad, 1× y Encuadre, Cuerpo»; `FontScaleTest` (modificado): «la frase confirmada se lee completa al 200 %», «los flotantes siguen visibles al 200 %» |
| RNF-003 | `TextForEngine`, `TrackTranslationUseCase` (sin texto), `logger.error` sin causa en `SyncEnginePreferencesUseCase`, `FakeAnalyticsTracker.ALLOWED_PARAMETERS` | `TrackTranslationUseCaseTest`: «el evento no lleva el texto»; `SyncEnginePreferencesUseCaseTest`: «el registro del rechazo no lleva texto»; `TranslateViewModelTest`: «ningún evento de analítica contiene el texto escrito» |
| RNF-004 | `ComposerSheet` con `imePadding()` y foco inicial, manifiesto con `adjustResize`; con la hoja cerrada la franja mide como mucho tres líneas y el resto es escenario con los flotantes encima | Comprobación manual en la certificación con la hoja abierta y el teclado en el AVD `maki_x86_64_55in` (5,46 pulgadas, Android 16), en el AVD `Pixel_4_-_API_29_-_10` (Android 10, donde la ventana de la hoja usa `ADJUST_RESIZE`) y en el moto g84; `TranslatorKeyboardTest`: «con el teclado abierto el campo y Traducir de la hoja siguen visibles»; `TranslatorFlowTest`: «la frase se ve en la franja sin desplazar y los flotantes están visibles» |

Casos límite de la spec, con su diseño y su prueba:

| Caso límite | Diseño | Prueba |
|-------------|--------|--------|
| Doble toque en «Traducir» | Espera del inicio en el ViewModel (D-15) | `TranslateViewModelTest`: «un segundo toque mientras espera el inicio se ignora aunque llegue el análisis», «un tramo de la frase anterior durante la espera no cierra la hoja ni vacía el campo» |
| Saltos de línea o tabulaciones | `TextForEngine` (D-10) | `TextForEngineTest`: «cambia saltos de línea y tabulaciones por espacios sin cambiar la longitud»; `TranslateTextUseCaseTest`: «envía el texto normalizado al motor» |
| Solo emojis o puntuación | RF-003 | `TranslationReducerTest`: «NO_SIGNS a Play en reposo avisa sin señas y queda en reposo» |
| Palabra de más de 40 letras | Pieza propia en `HighlightedPhrase` con `softWrap`; resaltado por índices | `PhraseSegmentsTest`: «una palabra deletreada de 41 letras resalta cada letra por índice»; `TranslatorPreviewTest`: «una palabra de 41 letras se deletrea en la vista previa» |
| Cambio de velocidad en pausa | El motor la aplica al reanudar; la app solo la manda | `TranslateViewModelTest`: «cambiar la velocidad en pausa la guarda y conserva la pausa»; `SyncEnginePreferencesUseCaseTest`: «manda la velocidad aunque el motor esté en pausa» |
| Error a mitad de la frase | `Failed` con `command` vacío o desconocido en `Playing`/`Paused` → `PlaybackFailed` e `Idle` | `TranslationReducerTest`: «un error sin orden conocida durante la frase avisa y vuelve al reposo sin tramo»; `TranslateViewModelTest`: «un fallo a mitad de frase muestra No se pudo completar la traducción y vuelve al reposo» |
| Tocar una palabra durante la reproducción | `playSpan` sustituye (RF-012) | `TranslateViewModelTest`: «tocar una palabra mientras signa pide su tramo»; `TranslationReducerTest`: «started de la misma frase conserva palabras y señas aunque el último análisis sea de otro texto» |
| Editar el campo mientras signa | La frase confirmada es independiente del campo | `TranslateViewModelTest`: «editar el campo no cambia la frase confirmada ni su resaltado» |
| Encuadre o velocidad con el motor en error | Se guarda la preferencia; el gateway encola la orden hasta `ready` | `TranslateViewModelTest`: «elegir velocidad con el motor sin listo guarda la preferencia»; `SyncEnginePreferencesUseCaseTest`: «manda la orden aunque el motor no esté listo» (el fake la registra; el encolado es del adaptador y ya está probado en 001) |
| Límite remoto menor que el texto | `isOverLimit` | `TranslateViewModelTest`: «un límite menor que el texto marca el contador y deshabilita traducir» |
| Velocidad en 2× o encuadre en cara | `next()` cíclico en los dos enums (D-20) | `PlaybackSpeedTest` y `FramingTest` (ciclo completo); `TranslateViewModelTest`: «en 2× pulsar velocidad vuelve a 0,5×», «en cara pulsar encuadre vuelve a cuerpo» |
| Sin señas con la hoja abierta | La espera se libera por aviso: ni se vacía ni se cierra (D-19) | `TranslateViewModelTest`: «sin señas la hoja sigue abierta» |
| Cerrar la hoja durante la espera del inicio | `closeComposerOnStart` sobrevive al cierre; al confirmar el inicio se vacía el borrador | `TranslateViewModelTest`: «cerrar la hoja mientras espera y confirmar el inicio vacía el borrador» |
| «Detener» durante la espera y `Started` tardío | «Detener» descarta la marca, `pendingText` y `pendingSource`; el `Started` posterior no cierra ni registra | `TranslateViewModelTest`: «detener durante la espera y recibir started después conserva la hoja y no registra» |
| Rotación con la hoja abierta | `composer_open` en `SavedStateHandle` | `TranslateViewModelTest`: «restaura la hoja abierta del estado guardado» |
| Frase de más de tres líneas | `PhraseStrip` con `heightIn(max = touchTarget * 3)` y `verticalScroll` | `FontScaleTest`: «la frase confirmada se lee completa al 200 %» (cada palabra con `performScrollTo()` dentro de la franja), «los flotantes siguen visibles al 200 %» |

## 5. Contratos

```kotlin
// :core:model (añadidos)
public const val ENGINE_READY_TIMEOUT_MILLIS: Long = 15_000L
public enum class PlaybackSpeed(public val value: Float, public val wire: String) {
    Half(0.5f, "0.5"), ThreeQuarters(0.75f, "0.75"), Normal(1f, "1"), OneAndQuarter(1.25f, "1.25"), OneAndHalf(1.5f, "1.5"), Twice(2f, "2");
    public fun next(): PlaybackSpeed   // el siguiente paso; Twice → Half (A-11, D-20)
}
public enum class Framing { Full, Torso, Face; public fun next(): Framing }   // Face → Full (A-11, D-20)
public enum class InputSource { Keyboard, Voice, Image }
public interface UserPreferencesRepository {   // además de theme y analyticsConsent
    public val playbackSpeed: Flow<PlaybackSpeed>;  public suspend fun setPlaybackSpeed(speed: PlaybackSpeed)
    public val framing: Flow<Framing>;              public suspend fun setFraming(framing: Framing)
}
public data class AppConfig(/* … */ val translateMaxChars: Int = 300)
public sealed interface AnalyticsEvent { /* AppOpened */
    public data class TranslationRequested(val textLength: Int, val signs: Int, val source: InputSource) : AnalyticsEvent
}

// :feature:translate:domain
public sealed interface EngineAvailability { Loading; Ready; Unavailable(val error: SignAvatarError?) }
public sealed interface PlaybackPhase { Idle; Playing(val span: TextSpan?); Paused(val span: TextSpan?) }
public data class Phrase(val text: String, val words: List<WordAnalysis>?, val signs: Int?)
public data class TranslationState(
    val availability: EngineAvailability = EngineAvailability.Loading,
    val phrase: Phrase? = null,
    val phase: PlaybackPhase = PlaybackPhase.Idle,
    val lastAnalysis: TextAnalysis? = null,
)
public sealed interface TranslationNotice { NoSigns; PlaybackFailed; WordNotSignable }
public data class TranslationUpdate(val state: TranslationState, val notice: TranslationNotice? = null)
public object TranslationReducer {
    public fun fromEngine(engine: SignAvatarState): TranslationState
    public fun sync(state: TranslationState, engine: SignAvatarState): TranslationState
    public fun reduce(state: TranslationState, event: SignAvatarEvent): TranslationUpdate
}
public class ObserveTranslationUseCase(gateway: SignAvatarGateway, timeoutMillis: Long = ENGINE_READY_TIMEOUT_MILLIS) {
    public operator fun invoke(): Flow<TranslationUpdate>
}
public object TextForEngine { public fun normalize(text: String): String; public fun isBlank(text: String): Boolean }
public object TextLimiter { public data class Limited(val text: String, val removed: Int); public fun limit(text: String, maxChars: Int): Limited }
public sealed interface TranslateRequest { Sent(val text: String); Rejected }
public class TranslateTextUseCase(gateway) { public operator fun invoke(text: String): TranslateRequest }
public class AnalyzeTextUseCase(gateway)  { public operator fun invoke(text: String): Boolean }   // false si estaba en blanco
public enum class PlaybackAction { Pause, Resume, Stop }
public class ControlPlaybackUseCase(gateway) { public operator fun invoke(action: PlaybackAction) }
public sealed interface PlayWordResult { Sent; NotSignable }
public class PlayWordUseCase(gateway) { public operator fun invoke(word: WordAnalysis): PlayWordResult }
public class SetPlaybackSpeedUseCase(preferences) { public suspend operator fun invoke(speed: PlaybackSpeed) }
public class SetFramingUseCase(preferences)       { public suspend operator fun invoke(framing: Framing) }
public data class TranslatorPreferences(val speed: PlaybackSpeed, val framing: Framing)
public class SyncEnginePreferencesUseCase(preferences, gateway, logger: AppLogger) { public operator fun invoke(): Flow<TranslatorPreferences> }
public class ObserveTextLimitUseCase(config: AppConfigRepository) { public operator fun invoke(): Flow<Int> }
public class TrackTranslationUseCase(analytics: AnalyticsTracker) { public operator fun invoke(textLength: Int, signs: Int, source: InputSource) }
public data class TranslateUseCases(
    val observeTranslation: ObserveTranslationUseCase, val translateText: TranslateTextUseCase, val analyzeText: AnalyzeTextUseCase,
    val controlPlayback: ControlPlaybackUseCase, val playWord: PlayWordUseCase, val setPlaybackSpeed: SetPlaybackSpeedUseCase,
    val setFraming: SetFramingUseCase, val syncEnginePreferences: SyncEnginePreferencesUseCase, val observeTextLimit: ObserveTextLimitUseCase,
    val trackTranslation: TrackTranslationUseCase,
)
public val translateDomainModule: Module   // factory { ObserveTranslationUseCase(gateway = get()) }; factoryOf para el resto y para TranslateUseCases

// :feature:translate:presentation (contrato MVI)
@Immutable public data class TranslateUiState(
    val fieldText: String = "",
    val maxChars: Int = AppConfig.DEFAULTS.translateMaxChars,
    val availability: AvailabilityUi = AvailabilityUi.Loading,     // Loading | Ready | Unavailable
    val phrase: PhraseUi? = null,                                   // la frase confirmada, con su reproducción
    val awaitingStart: Boolean = false,                             // entre «Traducir»/«Repetir» y el started o el aviso
    val preview: PreviewUi? = null,                                 // words: ImmutableList<WordUi>, signs, durationSeconds
    val speed: PlaybackSpeed = PlaybackSpeed.Normal,
    val framing: Framing = Framing.Full,
    val composerOpen: Boolean = false,                              // la hoja de escritura está abierta (RF-020, D-19)
) {
    val charCount: Int get() = fieldText.length
    val isOverLimit: Boolean get() = charCount > maxChars
    val isReady: Boolean get() = availability == AvailabilityUi.Ready
    val playback: PlaybackUi get() = phrase?.playback ?: PlaybackUi.Idle
    val canTranslate: Boolean get() = isReady && !TextForEngine.isBlank(fieldText) && !isOverLimit && !awaitingStart
    val canPause: Boolean get() = isReady && playback is PlaybackUi.Playing
    val canResume: Boolean get() = isReady && playback is PlaybackUi.Paused
    val canStop: Boolean get() = isReady && (playback != PlaybackUi.Idle || awaitingStart)
    val canReplay: Boolean get() = isReady && phrase != null && !awaitingStart
    val canClear: Boolean get() = fieldText.isNotEmpty()
}
@Immutable public sealed interface AvailabilityUi { Loading; Ready; Unavailable }
@Immutable public data class PhraseUi(val text: String, val words: ImmutableList<WordUi>, val signs: Int?, val playback: PlaybackUi)
@Immutable public sealed interface PlaybackUi { Idle; Playing(val currentSpan: SpanUi?); Paused(val currentSpan: SpanUi?) }
@Immutable public data class WordUi(val index: Int, val start: Int, val end: Int, val kind: WordKind, val text: String)
@Immutable public data class SpanUi(val start: Int, val end: Int, val kind: SpanKind, val word: String?)
@Immutable public data class PreviewUi(val words: ImmutableList<WordUi>, val signs: Int, val durationSeconds: Float)
public sealed interface TranslateUiIntent {
    TextChanged(val text: String); TranslateClicked; PauseClicked; ResumeClicked; StopClicked; ReplayClicked; ClearClicked
    SpeedStepClicked; FramingStepClicked; WordTapped(val index: Int); ComposeClicked; ComposerDismissed
}
public sealed interface TranslateNotice { NoSigns; Trimmed(val maxChars: Int); WordNotSignable; PlaybackFailed }
public sealed interface TranslateUiEffect { ShowNotice(val notice: TranslateNotice) }
public class TranslateViewModel(savedStateHandle: SavedStateHandle, useCases: TranslateUseCases) : ViewModel() {
    public val uiState: StateFlow<TranslateUiState>;  public val effects: Flow<TranslateUiEffect>;  public fun onIntent(intent: TranslateUiIntent)
}
@Composable public fun TranslateRoute(stage: @Composable (Modifier) -> Unit, modifier: Modifier = Modifier, viewModel: TranslateViewModel = koinViewModel())
@Composable public fun TranslateScreen(state: TranslateUiState, onIntent: (TranslateUiIntent) -> Unit, snackbarHostState: SnackbarHostState,
    stage: @Composable (Modifier) -> Unit, modifier: Modifier = Modifier)
public object TranslateTestTags { ROOT, FIELD, TRANSLATE, CLEAR, PHRASE, PREVIEW, PAUSE_RESUME, STOP, REPLAY, SPEED, FRAMING, ENGINE_STATUS, CURRENT_WORD, COMPOSE, COMPOSER; fun word(index: Int) }
public val translateModule: Module   // viewModelOf(::TranslateViewModel)

// :feature:stage (D-21)
public class SetAvatarBackgroundUseCase(gateway: SignAvatarGateway) { public operator fun invoke(hex: String) }
public sealed interface StageUiIntent { RetryClicked; BackgroundChanged(val hex: String) }
public class StageViewModel(observeEngineStatus: ObserveEngineStatusUseCase, setAvatarBackground: SetAvatarBackgroundUseCase, appInfo: AppInfo)

// :core:designsystem (añadidos)
@Composable public fun MakiTextField(value: String, onValueChange: (String) -> Unit, modifier: Modifier = Modifier, placeholder: String? = null,
    supportingText: String? = null, isError: Boolean = false, enabled: Boolean = true, minLines: Int = 1, maxLines: Int = 4,
    onClear: (() -> Unit)? = null, clearContentDescription: String? = null)
@Composable public fun MakiIconButton(icon: ImageVector, contentDescription: String, onClick: () -> Unit, modifier: Modifier = Modifier, enabled: Boolean = true)
@Immutable public data class MakiChoiceItem(val id: String, val label: String)
@Composable public fun MakiChoiceChips(items: List<MakiChoiceItem>, selectedId: String, onSelect: (String) -> Unit, modifier: Modifier = Modifier, enabled: Boolean = true)
@Composable public fun MakiMenuButton(text: String, contentDescription: String, items: List<MakiChoiceItem>, selectedId: String, onSelect: (String) -> Unit,
    modifier: Modifier = Modifier, enabled: Boolean = true)
@Composable public fun MakiSnackbarHost(hostState: SnackbarHostState, modifier: Modifier = Modifier)
@Composable public fun MakiFloatingButton(icon: ImageVector, contentDescription: String, onClick: () -> Unit, modifier: Modifier = Modifier, enabled: Boolean = true)
@Composable public fun MakiFloatingButton(painter: Painter, contentDescription: String, onClick: () -> Unit, modifier: Modifier = Modifier, enabled: Boolean = true)
@Composable public fun MakiFloatingButton(text: String, contentDescription: String, onClick: () -> Unit, modifier: Modifier = Modifier, enabled: Boolean = true)
// MakiFloatingButton: Surface(onClick, enabled) circular de touchTarget con shadowElevation; la variante de texto crece a lo ancho (defaultMinSize)
@Composable public fun MakiBottomSheet(onDismissRequest: () -> Unit, modifier: Modifier = Modifier, content: @Composable ColumnScope.() -> Unit)
public data class MakiExtendedColors(/* … */ val highlight: Color, val onHighlight: Color, val highlightContainer: Color, val onHighlightContainer: Color)
```

Eventos del motor que consume el reductor (todos existentes en `SignAvatarEvent`): `Ready`, `Analyzed`, `Started`, `SpanStarted`, `Completed`, `Paused`, `Resumed`, `Stopped`, `Failed`. Órdenes que emite la feature: `play`, `playSpan`, `pause`, `resume`, `stop`, `analyze`, `setSpeed`, `setFraming`, todas ya en el puerto; `replay` no se usa (D-16).

## 6. Modelo de datos

- **Preferencias (DataStore `user_preferences.preferences_pb`, sin migración):** `playback_speed` (texto estable `PlaybackSpeed.wire`: `0.5`, `0.75`, `1`, `1.25`, `1.5`, `2`; ausente o desconocido → `1`) y `framing` (`full` | `torso` | `face`; ausente o desconocido → `full`). Las lee y escribe `DataStoreUserPreferencesRepository`; 004 reutiliza las mismas claves.
- **Configuración remota:** `translate_max_chars`, entero, por defecto `300`, válido de 1 a 5000; fuera de eso o no numérico → valor por defecto más error no fatal con la clave (mismo trato que `min_version_code`). Entra en `RemoteConfigKey`, en `remote_config_defaults.xml` y en `docs/firebase.md`.
- **Analítica:** evento `translation_requested` con `text_length` (entero), `signs` (entero) y `source` (`keyboard` | `voice` | `image`). Lista cerrada en `AnalyticsEventMapper` y en `FakeAnalyticsTracker.ALLOWED_PARAMETERS`; nunca el texto.
- **Estado guardado:** `SavedStateHandle["field_text"]: String` (el borrador de la hoja, A-13) y `SavedStateHandle["composer_open"]: Boolean` (la hoja abierta) en el ViewModel del traductor (sobreviven a la muerte del proceso; el resto se reconstruye del motor y de las preferencias).
- Sin Room ni archivos nuevos: la frase confirmada no se persiste (A-06).

## 7. Decisiones

### D-01: Un reductor puro en el dominio en lugar de lógica en el ViewModel

- **Elegido:** `TranslationReducer` (función pura sobre `SignAvatarEvent` y `SignAvatarState`) y `ObserveTranslationUseCase` que lo alimenta; el ViewModel solo traduce a tipos de interfaz y añade lo que es propio de la pantalla (texto escrito, límite, espera del inicio, retardo de la vista previa).
- **Descartado:** reducir los eventos dentro del ViewModel, como hace `StageViewModel` con su único estado. Aquí hay nueve eventos, tres avisos y una fase con varias transiciones: en el ViewModel sería difícil de probar y de reutilizar (la consola, 011, querrá la misma lectura del motor).
- **Motivo:** P1 y P4: la regla de negocio se prueba en la JVM sin Android; el contrato MVI queda delgado.

### D-02: La frase confirmada es la que devuelve el motor y sus palabras vienen del análisis con el mismo texto

- **Elegido:** `Started(text, signs)` fija el texto confirmado (RF-001 lo exige así); las palabras salen del último `Analyzed` cuyo `text` coincida (el motor manda `analysis` justo antes de `started` en `Play`, api-android.md §2) y se conservan cuando llega un `Started` de la misma frase (`PlaySpan`, que no emite análisis). Siempre que la frase no tenga palabras (vuelta de otra sección, `status` del motor real, un `Started` sin análisis coincidente), `ObserveTranslationUseCase` pide `analyze(text)` una vez por texto y el reductor las completa al llegar.
- **Descartado:** partir el texto en la app para pintarlo. Duplicaría el analizador del motor y divergiría (lematizador, formas ambiguas); la API avisa de que la app no tiene que volver a partir el texto.
- **Motivo:** una sola fuente de verdad para qué palabra tiene seña; el resaltado por índices `[start, end)` funciona aunque las palabras falten un instante.

### D-03: El traductor deriva la disponibilidad del motor del gateway, sin reutilizar `:feature:stage`

- **Elegido:** `EngineAvailability` en el dominio del traductor, calculada de `gateway.state.ready`, de un `Failed` anterior a `ready` y de un plazo `ENGINE_READY_TIMEOUT_MILLIS` (constante nueva de `:core:model` junto al puerto, que `ObserveEngineStatusUseCase` pasa a usar también) que se cancela al llegar `Ready` y nunca se dispara con el motor listo.
- **Descartado:** depender de `ObserveEngineStatusUseCase` de `:feature:stage` (P2 lo prohíbe) o moverlo a un módulo compartido nuevo. Un módulo de «dominio compartido» no existe en la arquitectura y crearlo por treinta líneas no se justifica todavía; compartir la constante evita que los dos plazos diverjan.
- **Motivo:** P2 sin inflar la arquitectura; el escenario sigue siendo quien explica y reintenta el error, el traductor solo deshabilita e indica el motivo (RF-016).

### D-04: Las preferencias llegan al motor por una sola vía y el rechazo se resuelve en el dominio

> **Revisada por la 009 (D-04, 2026-10-24):** «Despacio» de la práctica manda `SetSpeed(0.5)` directamente al motor antes de `Play` y devuelve la velocidad guardada al terminar la seña lenta, antes de cualquier otra orden y al salir de la sección (`RestoreSpeedUseCase`), sin escribir la preferencia: la vía única sigue mandando la velocidad solo cuando la preferencia cambia, así que no interfiere, y si la restauración se perdiera (muerte del proceso en plena seña lenta), el siguiente arranque vuelve a mandar la guardada. La spec de la 002 no cambia.

- **Elegido:** `SetPlaybackSpeedUseCase` y `SetFramingUseCase` solo persisten; `SyncEnginePreferencesUseCase` observa el repositorio, manda al motor cada valor nuevo antes de emitirlo y, ante `Failed(InvalidValue, "SetSpeed")`, vuelve a guardar la última velocidad aceptada y registra el error no fatal (RF-011). Así el valor guardado se aplica al arrancar (RF-010, RF-015), un cambio hecho desde 004 llega igual, la orden espera en la cola del gateway si el motor no está listo (caso límite) y el ViewModel no necesita `AppLogger` (P4).
- **Descartado:** mandar la orden desde el caso de uso de cambio y además al arrancar (dos caminos y una orden duplicada por cambio); o que el ViewModel recordara la velocidad anterior y registrara el error (depende de un puerto).
- **Motivo:** una vía única es más fácil de probar y evita estados divergentes entre control, preferencia y motor.

> **Revisada por la 004 (D-01, 2026-10-22):** el encuadre sale de esta vía. `SyncEnginePreferencesUseCase` sigue combinando velocidad y encuadre y emitiendo `TranslatorPreferences` para el control rápido, y sigue mandando la velocidad antes de emitirla con su regla del rechazo; el encuadre que guarda `SetFramingUseCase` lo lleva al motor la vía de la app, `SyncEngineSettingsUseCase` (`:feature:avatar:domain`), lanzada al arrancar Koin, de modo que llega aunque el traductor no exista en el proceso. Queda un hueco de la velocidad: con el proceso restaurado fuera del traductor (catálogo o Ajustes), nadie la manda hasta que se abre el traductor, y el motor signa a 1× entretanto (plan de la 004, §8); la 004 no toca la velocidad.

### D-05: Vista previa automática con `debounce(600)` en el ViewModel

- **Elegido:** un `MutableStateFlow` del texto, `debounce(600)` (`@OptIn(FlowPreview::class)`, sigue siendo API de vista previa en corrutinas 1.11), filtrado por motor listo y texto no en blanco, que llama a `AnalyzeTextUseCase`; se repite cuando `SyncEnginePreferencesUseCase` emite una velocidad nueva (ya enviada al motor, que procesa las órdenes en orden) y hay vista previa visible, porque la duración estimada depende de la velocidad.
- **Descartado:** analizar en cada pulsación (una orden por tecla al motor Unity), un botón «Analizar» (A-02 lo descarta) o repetir el análisis en el propio `SpeedStepClicked` (podría llegar al motor antes que la velocidad).
- **Motivo:** A-02; el retardo es una regla de interacción, no de negocio, y el tiempo virtual de `runTest` lo prueba.

### D-06: El encuadre es un botón flotante cíclico del traductor, no del escenario

- **Elegido:** un `MakiFloatingButton` con el icono del encuadre actual en la columna izquierda de `FloatingControls`; cada pulsación pasa al siguiente (`Framing.next()`, D-20). Revisada el 2026-10-18 (A-10, A-11, A-15): antes era `MakiChoiceChips` en una fila bajo el escenario.
- **Descartado:** dibujarlo dentro de `StageScreen`. Obligaría a `:feature:stage` a conocer preferencias y órdenes que no son suyas, y el catálogo (003) tendría el control sin pedirlo. También una lista desplegable: David pidió botones flotantes de un toque.
- **Motivo:** RF-015 pide un «encuadre rápido» accesible mientras se traduce; el botón flota sobre el avatar dentro de la pantalla del traductor y respeta P2.

### D-07: Siete componentes nuevos y cuatro tokens en el sistema de diseño

- **Elegido:** `MakiTextField`, `MakiIconButton`, `MakiChoiceChips`, `MakiMenuButton`, `MakiSnackbarHost`, `MakiFloatingButton` y `MakiBottomSheet` (estos dos desde A-10; `MakiChoiceChips` y `MakiMenuButton` quedan en el sistema para 004 y 005 aunque el traductor ya no los use) y los tokens `highlight`, `onHighlight`, `highlightContainer`, `onHighlightContainer` (ámbar/naranja de la paleta existente, con AA comprobado por `MakiThemeContrastTest`); cada estilo de `PhraseSegments` fija a la vez fondo y color de texto del mismo par.
- **Descartado:** usar `OutlinedTextField`, `IconButton`, `FilterChip`, `DropdownMenu`, `SnackbarHost`, `FloatingActionButton` y `ModalBottomSheet` de Material directamente en la pantalla (regla 9 del skill de diseño) o resaltar con `primaryContainer` (se confunde con el estado «reproduciendo» de la silueta simulada).
- **Motivo:** P5: ningún valor visual fuera del sistema; los componentes nacen aquí porque 003, 005 y 009 los necesitarán también.

### D-08: La frase confirmada es una fila fluida de palabras pulsables de 48 dp

- **Elegido:** `PhraseSegments` (pura) parte el texto confirmado en palabras (por los índices del análisis) y huecos; `HighlightedPhrase` las coloca en un `FlowRow`: cada palabra es un `PhraseWord` pulsable (`Role.Button`, zona táctil mínima de 48 × 48 dp con `minimumInteractiveComponentSize`, descripción con su clase), también las ignoradas; los huecos son texto plano. El resaltado de palabra es el estilo de la pieza y el de letra un `SpanStyle` sobre el rango dentro de la pieza. Solo cambia la pieza que entra y la que sale en cada tramo (RNF-001).
- **Descartado:** una sola `AnnotatedString` con `LinkAnnotation.Clickable` por palabra (la zona táctil sería la caja del glifo, muy por debajo de los 48 dp que exige P5, y un enlace por palabra ignorada no tendría sentido semántico) o `ClickableText` (obsoleto).
- **Motivo:** P5 sin excepciones, fidelidad a los índices del motor, una palabra larga se parte dentro de su pieza sin romper el resaltado y el lector de pantalla recorre la frase palabra a palabra con su clase.

### D-09: El texto escrito sobrevive en `SavedStateHandle` y el ViewModel vive con la entrada de navegación

- **Elegido:** `savedStateHandle["field_text"]`; `TranslateRoute` obtiene el ViewModel con `koinViewModel()` en el alcance de la `NavBackStackEntry`, que `MainScaffold` conserva al cambiar de sección (`saveState`/`restoreState`; Traductor es el destino inicial y nunca sale de la pila). Lo demás se reconstruye del motor (D-02) y de las preferencias. `MainActivity` no se recrea al girar, así que la rotación de RF-017 no depende de este estado.
- **Descartado:** guardar la frase confirmada y el análisis en `SavedStateHandle` (tamaño y duplicidad con el motor) o un ViewModel de alcance Activity (viviría aunque el usuario nunca abra el traductor).
- **Motivo:** RF-017 con el mínimo estado propio; tras la muerte del proceso el motor arranca en reposo, así que solo el texto importa.

> **Revisada por la 006 (D-08, 2026-10-23):** el texto dictado no pasa por `changeText`, pero usa su mismo techo (`maxOf(maxChars, draft.length)`), y los parciales nunca se guardan en `field_text`; el resultado final sí, con la marca `field_dictated`.

### D-10: El texto se normaliza para el motor conservando la longitud

- **Elegido:** `TextForEngine.normalize` cambia `\n`, `\r` y `\t` por un espacio y no toca nada más; el campo conserva el original y el texto confirmado es el que devuelve el motor.
- **Descartado:** colapsar espacios o recortar extremos (los índices de los tramos dejarían de coincidir con el texto confirmado).
- **Motivo:** caso límite «saltos de línea o tabulaciones» y la regla de la API: los tramos indexan el texto tal como se envió.

### D-11: El teclado solo convive con la hoja de escritura; la ventana usa `adjustResize`

- **Elegido:** el teclado solo se abre dentro de la hoja de escritura (D-19). `ModalBottomSheet` vive en su propia ventana, que fija `SOFT_INPUT_ADJUST_RESIZE` por debajo de Android 11 y, desde Android 11, `ADJUST_NOTHING` con insets de borde a borde, y envuelve la hoja en `imePadding()`; el contenido de `MakiBottomSheet` añade el suyo (redundante e inocuo: los insets se consumen una vez). Así el campo, la vista previa y «Traducir» suben con el teclado y el avatar queda detrás del velo. `MainActivity` conserva el `android:windowSoftInputMode="adjustResize"` que añadió T22 (sirve a la ventana principal); ni `MainScaffold` ni `TranslateScreen` miran ya `WindowInsets.ime`. Tercera versión de esta decisión (2026-10-18, A-10).
- **Descartado:** ocultar el escenario y los controles mientras el teclado está abierto (segunda versión): funcionaba, pero al cerrarse el teclado el escenario al 45 % más los controles y el campo dejaban 58 dp para la frase en 5,5 pulgadas (una fila necesita 84) y la frase se veía cortada; la primera versión, encoger el escenario al 25 %, no dejaba sitio ni a la vista previa.
- **Motivo:** RNF-004 en un teléfono de 5,5 pulgadas en vertical desde minSdk 26; con la hoja el teclado nunca compite con el avatar ni con la frase.

### D-12: El evento de analítica se registra al empezar la frase que el usuario pidió traducir

- **Elegido:** `TrackTranslationUseCase(textLength, signs, source)` una sola vez por petición, en cuanto la frase que el usuario pidió traducir tiene `signs` conocidas (en el mismo `Started` o, cuando `sync` crea la frase antes de que llegue el análisis con el gateway Unity, al completarse) y `pendingSource` no es nulo; la fuente se guarda al pulsar «Traducir» (`Keyboard` en 002; 006 y 007 pasan la suya). «Repetir» y tocar una palabra no registran.
- **Descartado:** registrar al pulsar «Traducir» (todavía no se conocen las señas previstas) o al terminar (no se registraría una frase detenida).
- **Motivo:** RF-019 pide longitud, señas y fuente; las tres se conocen cuando la frase nueva tiene análisis y `started`, y el orden en que llegan depende del motor (eventos antes que estado en el simulado, estado antes que eventos en Unity), así que se registra por conocimiento de `signs` y no por un evento concreto.

> **Revisada por la 006 (D-09, 2026-10-23):** la fuente de `translation_requested` deja de ser siempre `keyboard`: es `voice` si el borrador recibió un dictado (`field_dictated`).

### D-13: Velocidad tipada en `:core:model`

- **Elegido:** `PlaybackSpeed` enum con los seis pasos de A-01, su valor numérico y su texto estable (`wire`); la preferencia se guarda por `wire`, el control lo muestra con «×» y el motor recibe `value`.
- **Descartado:** un `Float` en la preferencia (admitiría valores fuera de los pasos y haría falta validarlos en tres sitios).
- **Motivo:** A-01 define pasos; 004 comparte la preferencia (A-05) y necesita el mismo tipo.

### D-14: Los avisos son tipos y viajan como efectos

- **Elegido:** `TranslateNotice` (`NoSigns`, `Trimmed(max)`, `WordNotSignable`, `PlaybackFailed`) en `TranslateUiEffect.ShowNotice`; la Route lo traduce con `stringResource` y lo muestra en `MakiSnackbarHost`, que vive dentro de la hoja de escritura mientras está abierta (es otra ventana, D-19) y en la sección cuando está cerrada.
- **Descartado:** un `message: String?` en el estado (texto literal en el ViewModel y aviso que reaparece al rotar).
- **Motivo:** P4 y regla 7 del skill MVI; son avisos de una sola vez.

### D-15: «Traducir» queda en espera en el ViewModel hasta que el motor confirma el inicio

- **Elegido:** `awaitingStart` en `TranslateUiState`, propiedad del ViewModel, junto con `pendingText`: se activa al pulsar «Traducir» o «Repetir» y se libera por inicio confirmado (`phrase.text == pendingText` y fase `Playing(span = null)`, lo que ambos motores producen al aceptar `Play`), por un aviso `NoSigns`/`PlaybackFailed`, cuando la disponibilidad pasa a `Unavailable` o al pulsar «Detener» (disponible también durante la espera, aunque el avatar esté en reposo; `stop` en reposo es inocuo en ambos motores); `canTranslate` y `canReplay` son falsos mientras tanto. Ni el `Analyzed` previo a `started` ni un tramo de la frase anterior que siga signando la liberan (revisado el 2026-10-18 con D-19: antes bastaba cualquier cambio de fase, y un tramo de la frase anterior habría cerrado la hoja y vaciado el borrador antes de saber si el motor aceptaba el texto); «Detener» garantiza que nunca queda bloqueada sin salida: con la hoja abierta el flotante queda bajo el velo, así que la salida es cerrar la hoja (`ComposerDismissed`, borrador conservado) y pulsar «Detener»; si el motor ya había aceptado `Play` y su `Started` llega después de «Detener», la frase entra en la franja y se detiene, la hoja y el borrador se conservan y no se registra analítica (la marca y `pendingSource` ya se descartaron).
- **Descartado:** una fase `AwaitingStart` en el dominio (ningún evento del motor la produce, así que el reductor no puede ser su dueño) o un temporizador fijo.
- **Motivo:** caso límite «doble toque»; el motor responde en el siguiente fotograma, así que la espera es imperceptible salvo que algo falle. Detalle de implementación que importa: la espera (`awaitingStart`, `pendingText`, marca de cierre) se abre **antes** de llamar a `translateText`, porque el motor simulado responde dentro de la misma llamada (con `Main.immediate` los eventos y el estado llegan en línea) y la confirmación debe encontrarla abierta; si la orden se rechaza (texto en blanco) se cierra en el acto.

> **Revisada por la 006 (D-04, 2026-10-23):** la espera del inicio, la fuente y su registro salen del ViewModel a `PendingTranslation` sin cambiar su comportamiento, y «Dictar» está deshabilitado mientras se espera el inicio.

### D-16: «Repetir» vuelve a enviar la frase confirmada con `Play`

- **Elegido:** `ReplayClicked` llama a `TranslateTextUseCase(phrase.text)`; el motor emite de nuevo `analysis` y `started`, con lo que la frase recupera sus palabras.
- **Descartado:** `gateway.replay()`. En el motor Unity `Replay` vuelve a programar los últimos tramos reproducidos, y tras tocar una palabra (`PlaySpan`) esos tramos son solo los de la palabra: repetiría la palabra y no «la última frase confirmada» que pide RF-009; además `Replay` no emite `analysis`. Se abre una incidencia en Rimaq para que `Replay` recupere la frase entera, sin que la app dependa de ello.
- **Motivo:** RF-009 se cumple con los dos motores con el mismo código; el coste es un análisis repetido que el motor hace en un fotograma.

### D-17: Los casos de uso llegan al ViewModel agrupados en `TranslateUseCases`

- **Elegido:** `data class TranslateUseCases` con los diez casos de uso, provista por Koin con `factoryOf`; el ViewModel recibe `(SavedStateHandle, TranslateUseCases)`. `LongParameterList` exime las data classes (`ignoreDataClasses = true` por defecto, que `detekt.yml` no cambia), así que la agrupación no traslada el aviso.
- **Descartado:** once parámetros en el constructor (supera `LongParameterList.constructorThreshold = 8` de detekt) o un `@Suppress`.
- **Motivo:** mantiene P4 (el ViewModel solo conoce casos de uso) y la configuración de detekt sin excepciones.

### D-18: El traductor recibe el escenario como hueco y lo rodea con la franja y los flotantes

> **Revisada por la 003 (D-01, 2026-10-19):** el hueco sigue siendo un parámetro del traductor, pero ya no pinta el
> escenario: publica su rectángulo (`AvatarSlot`) y un único anfitrión en `:app` coloca el escenario; los flotantes, el
> lápiz y los avisos pasan a `Popup` medidos con su contenido. Véase A-19 de la spec 002 y el plan de la 003.

- **Elegido:** `TranslateScreen(…, stage: @Composable (Modifier) -> Unit)`: la pantalla es una columna con `PhraseStrip` arriba (solo con frase) y un `Box` con `weight(1f)` que pinta el hueco y, encima, `FloatingControls`. `:app` rellena el hueco con `StageRoute` desde `MainNavHost`; `MainScaffold` no pinta ningún escenario (tras A-18 y H-07 no queda `showsStage`). La franja mide como mucho tres líneas y se desplaza dentro; el avatar se queda con todo lo demás (A-10, RF-021).
- **Descartado:** que `MainScaffold` siga siendo dueño del escenario y el traductor pinte sus flotantes «por encima» desde fuera (no hay forma limpia de superponer una sección sobre otra en el `Scaffold`); que `:feature:translate` dependa de `:feature:stage` (P2); superponer la frase al avatar con un velo (taparía la cara con el encuadre «cara»).
- **Motivo:** P2 (las features no se conocen; `:app` las junta), el avatar ocupa la mayor parte de la pantalla como pidió David y la frase nunca compite con él. Cambiar de sección sigue desmontando y volviendo a montar `AvatarSurface`, como ya pasaba con los ajustes (001, `RotationTest`). Consecuencia comprobada en T28 (A-18): con el motor real, pasar la superficie de Unity del hueco del traductor (toda la sección) al anfitrión del catálogo de 001 (45 %) y volver la dejaba pintada solo en la mitad superior hasta el siguiente pausa/reanuda, así que el marcador del catálogo dejó de mostrar el escenario y `MainScaffold` perdió `showsStage` y la fracción de altura (`f36846d`, `bd1aa7d`): hoy ninguna sección pide el escenario y la superficie tiene un solo anfitrión; 003 colocará el escenario del catálogo con el mismo hueco (y mismo tamaño) y repetirá la comprobación Traductor ↔ Catálogo con `unityDevDebug`.

### D-19: El texto se escribe en una hoja inferior que se cierra cuando el motor confirma el inicio

- **Elegido:** `MakiBottomSheet` (envoltorio de `ModalBottomSheet` de Material 3 con `skipPartiallyExpanded`, colores del tema y contenido con `imePadding()`; `ModalBottomSheet` sigue marcado `@ExperimentalMaterial3Api` en Material 3 1.4.0, así que el `@OptIn` queda encapsulado en el componente, como el de `FlowRow`) que abre el lápiz (`ComposeClicked`) y cierra el usuario (`ComposerDismissed`, conserva el borrador) o el ViewModel al liberarse la espera del inicio por inicio confirmado (vacía el campo y la vista previa, A-12; D-15). Su estado `composerOpen` vive en el ViewModel (`SavedStateHandle`), no en `rememberModalBottomSheetState`, para sobrevivir a la rotación y para que el cierre lo decida la lógica. Dentro van `TranslateInput`, `PreviewPanel` y el motivo de no disponibilidad; al abrirse, el campo pide el foco y el teclado.
- **Descartado:** cerrar y vaciar al pulsar «Traducir» (perdería el texto cuando el motor responde sin señas, RF-003); un campo siempre visible sobre el avatar (David pidió que la pantalla fuera el avatar); descartar el borrador al cerrar (A-13).
- **Motivo:** RF-020, A-12, A-13 y A-14; la espera del inicio (D-15) ya distingue «confirmado» de «rechazado», así que el cierre no añade estados al dominio.

> **Revisada por la 006 (D-07, D-10 y D-12, 2026-10-23):** `composerOpen` pasa a `composer: ComposerVisibility`, que dice qué pide el campo de la hoja abierta (con el lápiz, foco y teclado; con el «Dictar» flotante, nada; tras un resultado, el foco sin teclado una vez), y cerrar la hoja durante la escucha la cancela.

### D-20: Velocidad y encuadre avanzan por pasos cíclicos definidos en los enums

- **Elegido:** `PlaybackSpeed.next()` y `Framing.next()` en `:core:model` (`entries[(ordinal + 1) % entries.size]`); el ViewModel llama a `setPlaybackSpeed(speed.next())` y `setFraming(framing.next())` y el valor vuelve por `SyncEnginePreferencesUseCase` (D-04). El botón de velocidad muestra «%1$s×» con `wire`; el de encuadre, un icono por valor con su nombre en la descripción (A-15).
- **Descartado:** calcular el siguiente paso en la pantalla (regla de negocio fuera del dominio, P4); casos de uso nuevos `StepSpeedUseCase`/`StepFramingUseCase` (añaden clases para una línea; los casos de uso de guardar ya existen).
- **Motivo:** A-11; el orden de los pasos es el del enum y vuelve al primero, probado en el ViewModel («en 2× pulsar velocidad vuelve a 0,5×», «en cara pulsar encuadre vuelve a cuerpo»).

### D-21: La superficie de Unity va bajo la ventana y el motor pinta el fondo del tema

> **Revisada por la 003 (D-02, 2026-10-19):** la superficie vuelve encima de la ventana con fondo transparente para que
> en el catálogo se vea la lista detrás del avatar sin fotogramas negros; el escenario deja de mandar el color del tema.
> Véase A-19 de la spec 002 y el plan de la 003.

- **Elegido:** `UnityAvatarView` sustituye `setZOrderOnTop(true)` por `setZOrderMediaOverlay(true)` (antes de adjuntar la vista): la `SurfaceView` queda bajo la ventana, que abre un hueco, y los flotantes, la hoja y cualquier otro composable pintado después quedan encima, como los controles de un reproductor de vídeo. Como por el hueco no se ve el fondo de la app, `StageScreen` pide al motor `setBackgroundColor` con el color de fondo del tema (`MakiTheme.colors.background` en «#RRGGBB») al componerse y en cada cambio de tema, a través de `StageUiIntent.BackgroundChanged` → `StageViewModel` → `SetAvatarBackgroundUseCase`. El resultado visible de 001 RF-016 se mantiene: detrás del avatar está el fondo de la app, no un gris.
- **Descartado:** mantener la superficie por encima de la ventana y sacar los flotantes a una ventana `Popup` y la hoja a su diálogo (dos ventanas más, foco y accesibilidad por capas, posición que persigue al anclaje); encoger la superficie para dejar márgenes a los botones (el avatar perdería un tercio del ancho); `TextureView` (Unity no lo ofrece).
- **Motivo:** A-17; es el patrón estándar de Android para superponer controles a una `SurfaceView`, no añade dependencias y el único coste es que el escenario conozca el color de fondo del tema, cosa que ya pinta. Se verifica con `unityDevDebug` en el moto g84 (T28) en claro y en oscuro.

## 8. Riesgos

| Riesgo | Impacto | Mitigación |
|--------|---------|------------|
| El motor real devuelve en `started.text` un texto distinto del enviado o del `analysis` (recortes, normalización propia) | La frase confirmada queda sin palabras marcadas o los índices no coinciden; además el inicio confirmado de D-15 (`phrase.text == pendingText`) no llegaría, la hoja no se cerraría y «Traducir» quedaría deshabilitado hasta «Detener» | El reductor empareja análisis y frase por texto exacto; si no hay pareja, `ObserveTranslationUseCase` pide `analyze(text)` (D-02); se verifica con el APK `unityDevDebug` en el dispositivo durante la certificación con frases con tildes, mayúsculas, saltos de línea y puntuación, comprobando que la hoja se cierra (T28); el contrato (`api-android.md`) garantiza que `started.text` es el texto enviado y `TextForEngine` ya normaliza antes de enviar; si aun así el motor devolviera otro texto, el criterio de D-15 aceptaría también `Playing(span = null)` con un `phrase.text` distinto del de la frase anterior |
| `Started` sin `analysis` (`PlaySpan` en ambos motores), con el análisis de otro texto (la vista previa cambió `lastAnalysis`) o precedido por el cambio de estado del gateway Unity (actualiza `state` antes de emitir, así que `sync` crea la frase antes que el evento) | La frase perdería palabras y enlaces, `signs` pasaría a ser el del tramo o quedaría nulo, y RF-019 no se registraría con el motor real | `sync` crea la frase ya enlazada con el análisis del mismo texto; la rama «misma frase» de `Started` completa `words` y `signs` sin borrarlos; análisis de recuperación para cualquier frase sin palabras; el registro de analítica se hace al conocerse `signs`; pruebas «started de la misma frase conserva palabras y señas aunque el último análisis sea de otro texto», «sync con la frase nueva antes de started enlaza el análisis y started no pierde palabras ni señas» y `ObserveTranslationUseCaseTest` con el fake cambiando el estado antes de emitir |
| `Replay` del motor Unity repite solo la última palabra tocada | RF-009 incumplido con el motor real | «Repetir» reenvía la frase con `Play` (D-16); incidencia en Rimaq; comprobación con `unityDevDebug` |
| Errores de otras órdenes (`GetCatalog` desde 003, `SetAvatar` o `SetBrightness` desde 004) mientras el traductor reproduce | Un aviso «No se pudo completar la traducción» falso y el resaltado perdido | Clasificación de `Failed` primero por `command`: solo las órdenes de reproducción y los errores sin orden conocida tocan la fase o avisan; pruebas del reductor por orden |
| La respuesta síncrona del motor simulado a `analyze` llega antes de que el caso de uso recoja eventos | Se pierde el análisis de recuperación | `ObserveTranslationUseCase` se suscribe antes de enviar cualquier orden; prueba con un gateway que responde en la misma llamada |
| La velocidad guardada se aplica antes de `ready` y el motor la rechaza al vaciar la cola | Control y preferencia desalineados | Los pasos están dentro de 0.5-2.0 por construcción (D-13); si aun así llega `InvalidValue`, `SyncEnginePreferencesUseCase` vuelve a la última aceptada y registra (RF-011) |
| Teclado abierto en pantallas pequeñas y en Android 10 o anteriores | El campo, la vista previa o «Traducir» de la hoja quedan tapados (RNF-004) | La ventana de `ModalBottomSheet` trae su propio `ADJUST_RESIZE`/insets e `imePadding()`, y la hoja abre expandida (`skipPartiallyExpanded`, D-11, D-19); comprobación con la hoja abierta en los AVD `maki_x86_64_55in` (Android 16) y `Pixel_4_-_API_29_-_10` (Android 10) y en el moto g84 |
| La superficie de Unity bajo la ventana muestra negro donde el motor es transparente, o el color pedido no coincide con el fondo del tema | Fondo oscuro o de otro tono detrás del avatar con el motor real | El escenario manda `setBackgroundColor` con el color exacto de `MakiTheme.colors.background` al componerse y en cada cambio de tema (D-21); comprobación con `unityDevDebug` en claro y oscuro en T28; si Unity ignorase el color, `UnityAvatarView` volvería a `setZOrderOnTop(true)` y los flotantes pasarían a una ventana `Popup` (alternativa descartada en D-21) |
| Cambio de anfitrión Traductor ↔ Catálogo con el motor real (la `SurfaceView` reparentada entre tamaños distintos) | Superficie a medio pintar al volver al traductor | **Ocurrió en T28** (mitad inferior negra hasta el siguiente pausa/reanuda): el marcador del catálogo deja de pedir el escenario (A-18; `MainScaffold` ya no lo pinta, H-07), con lo que hay un solo anfitrión; `TranslatorRestoreTest` cubre el simulado y T28 el motor real; 003 hereda la regla de un único tamaño de hueco |
| Etiquetas del avatar simulado (motor, glosa, «En reposo», «×1.0», «Encuadre») bajo los flotantes | Solapes al crecer la fuente y una falsa «línea de estado» | Se aceptan como la cara del motor simulado (solo flavor `mock`); las pruebas seleccionan por etiqueta y descripción, nunca por el texto «Signando» del simulado; si estorban, `:core:ui` alinea su columna a `BottomStart` con margen de `touchTarget` |
| `ModalBottomSheet` cierra sola la hoja (gesto, atrás) sin pasar por el ViewModel | Estado `composerOpen` desalineado y hoja que reaparece al rotar | `onDismissRequest` emite `ComposerDismissed` y la hoja solo existe mientras `composerOpen` es cierto; prueba «cerrar la hoja conserva el borrador» y `TranslatorKeyboardTest` |
| Recomposición de toda la sección en cada tramo | Resaltado por encima de 100 ms y batería (RNF-001) | Subcomposables que reciben campos estables, `PhraseWord` por palabra, `ImmutableList`; el estado solo cambia el tramo; medición en la certificación |
| TalkBack anuncia cada letra deletreada y resulta ruidoso | Peor accesibilidad | La región viva anuncia la palabra al empezar y «Deletreando «a» de «David»» solo cuando cambia la letra; se prueba con TalkBack en la certificación y se ajusta la cadencia si hace falta |
| El límite remoto baja por debajo del texto escrito | Texto recortado sin avisar | No se recorta lo ya escrito: contador en rojo y «Traducir» deshabilitado (caso límite) |
| El análisis de la vista previa y el que precede a `Play` se confunden | Vista previa de otro texto | Ambos se guardan como `lastAnalysis` y la pantalla solo muestra la vista previa cuando `lastAnalysis.text` coincide con el texto normalizado del campo |
| `Module.verify()` de `KoinGraphTest` no resuelve `SavedStateHandle` | La prueba del grafo falla | `SavedStateHandle::class` entre los tipos construidos a mano (koin-test 4.2 solo exime `String`, `Int`, `Long` y `Double`) |
| Las pruebas instrumentadas dependen del ritmo del simulador (0,5 s por seña a 1×) | Pruebas frágiles | Velocidad 0,5× o frases largas, y `waitUntil` sobre la etiqueta del tramo o la región viva, nunca esperas fijas |
| `FlowRow`, `ModalBottomSheet` e `imePadding` exigen versiones recientes de Compose | Compilación o comportamiento distinto al previsto | El BOM 2026.02.01 trae Compose UI y Foundation 1.10 y Material 3 1.4.0: `FlowRow` e `imePadding` son estables y `ModalBottomSheet` sigue siendo experimental (el `@OptIn` queda en `MakiBottomSheet`, D-19); la primera tarea del sistema de diseño lo confirma compilando |

## 9. Estrategia de pruebas

- **Unitarias (JVM, `./gradlew :core:model:test :feature:translate:domain:test :feature:translate:presentation:test :core:datastore:test :core:remoteconfig:test :core:analytics:test :core:designsystem:test :feature:stage:domain:test :feature:stage:presentation:test`):** `PlaybackSpeedTest` y `FramingTest` (ciclo completo de `next()`, D-20), `SetAvatarBackgroundUseCaseTest` y `StageViewModelTest` («un fondo nuevo llega al motor», D-21), `TranslationReducerTest` (una prueba por transición, por orden de `Failed` y por aviso, incluidas las fotos `fromEngine` en reposo, reproduciendo y en pausa, y `sync` que crea la frase antes de `started` con el orden del gateway Unity sin perder análisis ni señas), `ObserveTranslationUseCaseTest` (tiempo virtual: plazo, plazo cancelado por `ready`, fallo antes de listo, análisis de recuperación tras suscribirse, una sola petición por texto, estado antes que evento), los casos de uso con `FakeSignAvatarGateway`, `FakeUserPreferencesRepository`, `FakeAppConfigRepository`, `FakeAnalyticsTracker` y `FakeAppLogger`; `TextForEngineTest`, `TextLimiterTest`, `PhraseSegmentsTest`; `TranslateViewModelTest` con `MainDispatcherRule`, `SavedStateHandle` y `runTest` (retardo de 600 ms, espera del inicio con `Analyzed` → `Started`, doble toque, recorte, avisos como efectos con Turbine, privacidad); `PreferenceCodecsTest` y `AppConfigParserTest` ampliadas; `AnalyticsEventMapperTest`; `MakiThemeContrastTest` con los tokens nuevos; `KoinGraphTest` con `SavedStateHandle::class` (verifica los módulos nuevos); `ObserveEngineStatusUseCaseTest` sigue en verde con la constante compartida.
- **Integración:** `./gradlew test` completo (los módulos ampliados de 001 siguen en verde), `python tools/check_remote_config.py` (clave nueva), `python tools/check_design_tokens.py` (ningún literal en la feature), `python tools/check_forbidden_imports.py`, `audit_modules.py` (las dos features nuevas respetan las fronteras), `audit_security.py` (el manifiesto cambió en T22), y `./gradlew lint detekt` (sin `LongParameterList` gracias a D-17).
- **Instrumentadas (`./gradlew :app:connectedMockDevDebugAndroidTest`, en el moto g84 y en el emulador x86_64 `maki_x86_64_api36`):** `TranslateScreenTest` (estados fijos con `createComposeRule`: motor cargando y no disponible, velocidad «0.5×», palabra ignorada pulsable que emite `WordTapped`, «Reanudar» en pausa), `TranslatorFlowTest` (abrir la hoja, escribir, traducir, frase en la franja con el primer tramo resaltado y la hoja cerrada, fin sin resaltado, tocar una palabra con seña y una ignorada «你好», región viva por descripción, franja y flotantes visibles sin desplazar), `TranslatorPreviewTest` (vista previa dentro de la hoja con «David» deletreada, resumen, palabra de 41 letras), `TranslatorControlsTest` (pausar/reanudar, detener, repetir la frase entera, velocidad y encuadre por pasos; a 0,5× o con frases largas), `TranslatorRestoreTest` (ir al catálogo y volver durante una pausa con un borrador), `TranslatorKeyboardTest` (el lápiz abre la hoja con el teclado; campo y «Traducir» visibles; cerrar conserva el borrador), `FontScaleTest` (modificado: frase completa al 200 % dentro de la franja). Todas con el motor simulado y `waitUntil` sobre etiquetas (`TranslateTestTags`) y descripciones.
- **De extremo a extremo / manual (certificación):** APK `unityDevDebug` en el moto g84: frases con tildes, mayúsculas, puntuación y saltos de línea; pausa, detener, repetir tras tocar una palabra (D-16), velocidad 0,5× y 2×, encuadre torso y cara; vuelta de segundo plano durante una frase; RNF-001 con el Layout Inspector (recomposiciones de `PhraseWord` frente a la pantalla) y marcas de tiempo; RNF-004 en los AVD `maki_x86_64_55in` (5,46 pulgadas) y `Pixel_4_-_API_29_-_10` (Android 10) con la hoja de escritura abierta y el teclado; flotantes y hoja visibles sobre el avatar real y fondo del tema en claro y oscuro (D-21); TalkBack recorriendo la frase y los controles (RNF-002); comprobación de que ningún registro de logcat ni evento de depuración de Analytics contiene el texto (RNF-003).

## 10. Cumplimiento de la constitución

| Principio | Cómo lo cumple este plan |
|-----------|--------------------------|
| P1 | `:feature:translate:domain` aplica `makisimi.jvm.library`; los tipos nuevos (`PlaybackSpeed`, `InputSource`, `ENGINE_READY_TIMEOUT_MILLIS`) y los cambios de puertos están en `:core:model`; el reductor y los casos de uso solo ven puertos y modelos; `audit_modules.py` en «Antes de terminar» |
| P2 | La feature depende de su `domain`, `:core:model`, `:core:common`, `:core:designsystem` y `:core:ui`; no toca `:feature:stage` (D-03, D-06, D-18: `:app` le pasa el escenario como hueco) ni adaptadores; `:feature:stage` gana `SetAvatarBackgroundUseCase` y `BackgroundChanged` para D-21, siempre a través del puerto; `:core:signavatar` solo cambia el orden de su superficie; `:app` registra la ruta y los módulos Koin |
| P3 | Ningún tipo de Unity: todo pasa por `SignAvatarGateway`; el flavor `mock` ejecuta las pruebas instrumentadas; `check_forbidden_imports.py` |
| P4 | `TranslateContract` con estado inmutable y derivados, intents nombrados por la acción del usuario, efectos solo para avisos de una vez (D-14); `onIntent` única entrada; el ViewModel recibe `SavedStateHandle` y `TranslateUseCases` (solo casos de uso, D-17; ningún puerto, D-04); Route y Screen separadas; vistas previas por estado |
| P5 | Siete componentes `Maki*` nuevos y tokens `highlight*` (D-07); textos en `strings.xml`; palabras pulsables con zona táctil mínima de 48 × 48 dp y `role = Button` (D-08); cada estilo fija texto y fondo del mismo par de contraste; `check_design_tokens.py`; `MakiThemeContrastTest` ampliado |
| P6 | Los fallos del motor son `SignAvatarEvent.Failed` reducidos a avisos tipados según su orden; `TranslateRequest.Rejected`, `PlayWordResult.NotSignable`; `AppLogger.error` solo para lo no esperado (RF-011) y desde un caso de uso; sin excepciones de control |
| P7 | Sin versiones nuevas ni dependencias fuera del catálogo; los módulos nuevos solo declaran `namespace` y dependencias; `verification-metadata.xml` no cambia salvo que una dependencia transitiva nueva lo exija (se regenera con el comando documentado) |
| P8 | Ni el texto ni su contenido salen del dispositivo salvo al motor local (RNF-003); evento con longitud, señas y fuente; registros sin causa cuando el mensaje del motor podría citar el texto; ningún permiso nuevo (`adjustResize` no es un permiso); `audit_security.py` tras tocar el manifiesto |
| P9 | `translate_max_chars` con valor por defecto local, validación y `check_remote_config.py`; nada de configuración en el código de la feature |
| P10 | Spec 002 aprobada (con A-07, A-08 y A-09) antes de este plan; tareas y pruebas antes del código; gancho `commit-msg`; `validate.py --feature 002` |

## 11. Auditoría de consistencia

### Auditoría de la revisión (A-10 a A-17, RF-020, RF-021, D-06/D-07/D-11/D-14/D-15 revisadas, D-18 a D-21)

**Resultado:** APROBADA
**Fecha:** 2026-10-18

Primera ronda con un agente independiente (solo constitución, spec, plan y código; sin `tasks.md` ni conversación):
RECHAZADA con tres mayores y nueve menores: los avisos quedaban detrás de la ventana de la hoja (H-01, ahora D-14 y
§3 «Pantalla»), la liberación «por transición» de D-15 cerraba la hoja ante un tramo de la frase anterior (H-02, ahora
«inicio confirmado» en D-15 y D-19) y la cabecera presentaba la revisión como aprobada (H-03); los menores corrigen
D-11 (`ModalBottomSheet` trae su propio `ADJUST_RESIZE`), D-07 (`MakiFloatingButton` sobre `Surface`, no sobre el FAB),
la fórmula de la franja, las pruebas de `next()`, la trazabilidad de D-21, las pruebas instrumentadas modificadas, los
dos anfitriones del escenario, las etiquetas del simulado y restos de la disposición anterior. Segunda ronda, con otro
agente independiente: los doce hallazgos RESUELTOS con evidencia y veredicto APROBADA CON CORRECCIONES MENORES
(N-01 a N-05: impacto de un `started.text` distinto en §8, D-14 y D-15 en la cabecera, restos de «por transición»,
«Detener» como salida con la hoja abierta y la carrera con un `Started` tardío, y el aspecto deshabilitado de
`MakiFloatingButton`), aplicadas en este texto.

**Aprobación de la revisión:** David Bernardo aprobó la spec enmendada el 2026-10-18 y pidió seguir de corrido (plan,
tareas, auditoría e implementación); el resultado de la auditoría se le presenta con la certificación.

### Auditoría del plan original (RF-001 a RF-019, D-01 a D-17)



<!-- La rellena la auditoría (puerta 2). El plan no se aprueba sin «APROBADA». -->

**Resultado:** APROBADA
**Fecha:** 2026-10-18

Tres rondas con agentes independientes que solo recibieron constitución, spec, plan y código (sin `tasks.md` ni la
conversación). Primera ronda, dos auditores en paralelo: RECHAZADA (2 bloqueantes: palabras ignoradas no pulsables, P4
por `AppLogger` en el ViewModel; 12 mayores y 18 menores, entre ellos la espera del inicio, `Started` sin análisis en
`Replay`/`PlaySpan`, la clasificación de `Failed`, `adjustResize`, `KoinGraphTest`, el `Replay` de Unity y los 48 dp).
Segunda ronda sobre la revisión: RECHAZADA (1 bloqueante: el orden estado→evento del gateway Unity perdía palabras y
señas y RF-019; 2 mayores: RF-003 resuelto en el plan en vez de en la spec, letra en curso solo por color; 9 menores).
Tercera ronda de cierre: APROBADA con tres menores de redacción, corregidos en este mismo texto. Las aclaraciones
A-07, A-08 y A-09 de la spec salieron de estas rondas y las aprobó David.

| Comprobación | Resultado | Observaciones |
|--------------|-----------|---------------|
| Cada requisito de spec.md tiene diseño y prueba | Cumple | RF-001 a RF-019 y RNF-001 a RNF-004 con fila en §4; los escenarios Gherkin tienen prueba que afirma su «Entonces» |
| Nada del plan excede el alcance de spec.md | Cumple | Nada de §7 de la spec; `InputSource.Voice/Image` lo exige RF-019; los componentes `Maki*` los usa esta pantalla |
| Ningún principio de la constitución se incumple | Cumple | P4 (ningún puerto en el ViewModel, D-04 y D-17) y P5 (48 × 48 dp en palabras pulsables, D-08) corregidos en las rondas; tabla de §10 |
| El stack usado está autorizado | Cumple | Sin versiones ni dependencias nuevas; `FlowRow`, `WindowInsets.ime`, `imePadding`, `DropdownMenu`, `FilterChip`, `SnackbarHost`, `debounce` (`@FlowPreview`) existen en el catálogo |
| Se reutiliza lo existente; no hay abstracciones duplicadas | Cumple | Gateway, fakes, preferencias, Remote Config, analítica, `MakiTag`, `ObserveEffects`, patrón de pruebas instrumentadas; la disponibilidad del motor se deriva en el traductor por P2 (D-03) con la constante compartida en `:core:model` |
| Cada caso límite y cada RNF tiene respuesta | Cumple | Tabla de casos límite en §4 con prueba por caso; RNF-001 a RNF-004 con diseño, prueba y comprobación manual donde hace falta |

# Plan técnico 010: Primer arranque

> **Estado:** Aprobado
> **Aprobado:** 2026-10-24, por delegación de David Bernardo, con su aprobación del 2026-10-24 (David pidió ese día generar los planes y las tareas sin detenerse y decidir con la mejor alternativa).
> **Especificación:** [spec.md](spec.md) · **Constitución:** `docs/constitution.md` (1.2.0)
> **Orden de implementación:** la hoja de ruta (constitución §5) implementa la 007, la 008 y la 009 antes que esta. La página «cómo se usa» nombra la entrada por imagen, así que la T01 comprueba que la 007 está implementada antes de empezar; si no lo está, la tarea se para (A-07).
> **Decisiones tomadas en el plan:** A-04 a A-17 de la spec, añadidas el 2026-10-24 por la misma delegación; RF-007 se redactó de nuevo porque la app no gira (A-11).

## 1. Resumen del enfoque

La introducción es una pantalla más de la puerta de entrada (`:feature:launch`), no una feature nueva: la puerta ya decide al arrancar qué se compone primero y ya aplica el consentimiento. Una preferencia nueva, `onboarding_completed`, dice si la introducción se completó; el adaptador de DataStore la lee como **pendiente**, **completada** o **heredada** (una instalación anterior a la 010 con preferencias escritas por el usuario, o una copia de seguridad restaurada), y `ResolveStartupUseCase` convierte lo heredado en completado una sola vez. Con la introducción pendiente, `MainScaffold` arranca el gráfico de navegación en el destino `OnboardingRoute`, sin píldora, con el escenario del avatar cargando debajo en su hueco mínimo (nada la retrasa, RNF-003); al terminar, navega al traductor. La pantalla es MVI: tres páginas en un `HorizontalPager` con indicador anunciado, «Siguiente» y «Saltar», y la página de analítica con «Aceptar» y «Ahora no», que escribe el consentimiento con el mismo puerto que Ajustes y marca la introducción como completada. La misma pantalla, en modo **repaso**, se abre desde la fila «Ver introducción» de «Acerca de», sin la página de analítica, y vuelve con `popBackStack()`. La página actual vive en el ViewModel: sobrevive a una recreación de la Activity y empieza de cero si muere el proceso (RF-007). Los textos, de menos de 60 palabras por página, los cuenta una prueba JVM (RF-008); las ilustraciones son vectores dibujados con los colores del tema en `:core:designsystem`, así que tienen versión clara y oscura sin mapas de bits.

## 2. Componentes existentes a reutilizar

| Componente existente | Ubicación | Para qué se usa aquí |
|----------------------|-----------|----------------------|
| `LaunchViewModel`, `LaunchUiState` (`Gate`, `holdsSplash`), `LaunchContent`, `LaunchRoute` | `feature/launch/presentation/` | La puerta gana `Gate.Onboarding`; el splash espera igual al fondo y al tema; `MainActivity` sigue leyendo `holdsSplash` (004 D-06, 005 D-09) |
| `ResolveStartupUseCase`, `StartupGate` | `feature/launch/domain/` | Deciden también si la introducción está pendiente, después de la actualización obligatoria |
| `ApplyAnalyticsConsentUseCase` | `feature/launch/domain/` | Ya enciende la recogida solo con el consentimiento concedido y la apaga con desconocido o denegado (001): «Aceptar» y «Ahora no» solo escriben la preferencia (RF-003, RF-004, RF-005) |
| La regla de `app_opened` de `LaunchViewModel` | `feature/launch/presentation/LaunchViewModel.kt` | Solo se registra si la analítica estaba activa al arrancar (001, su requisito 20; 005 D-11): aceptar en la introducción no registra la apertura de esa sesión (A-16) |
| `UserPreferencesRepository`, `AnalyticsConsent`, `PreferenceWriteFailure`, `AppResult` | `core/model/`, `core/common/` | El puerto gana la preferencia de la introducción; `setAnalyticsConsent` ya devuelve su resultado (005 D-10) |
| `DataStoreUserPreferencesRepository`, `PreferenceCodecs`, `writeWithResult` | `core/datastore/` | La clave `onboarding_completed`, su codec y la regla de lo heredado |
| `FakeUserPreferencesRepository`, `FakeAppConfigRepository`, `FakeSpeechRecognitionGateway`, `FakeAnalyticsTracker`, `MainDispatcherRule` | `core/testing/` | Las pruebas JVM del dominio, del ViewModel y de la cadena del consentimiento |
| `AppConfigRepository` (`AppConfig.voiceInputEnabled`, `imageInputEnabled`), `SpeechRecognitionGateway.isAvailable()` | `core/model/`, adaptadores | La página «cómo se usa» omite la voz o la imagen apagadas (caso límite, A-07); la regla de la voz es la de «Dictar» (006 D-13) |
| `CheckVoiceInputUseCase` (006) | `feature/settings/domain/` | Modelo de la regla; no se importa (P2): la puerta tiene su propio caso de uso, como la 006 hizo con Ajustes (006 H-46) |
| `SettingsGraph`, `navigateInSettings`, `onlyIfCurrent`, `AboutAppRoute`, `AboutAppScreen`, `AboutContract`, `AboutViewModel` | `app/navigation/`, `feature/settings/presentation/about/` | La fila «Ver introducción» y la navegación al repaso dentro de Ajustes (005 D-02) |
| `MainScaffold`, `MainNavHost`, `rememberDockVisible`, `MainSection` | `app/ui/`, `app/navigation/` | El destino inicial según la puerta, la píldora oculta durante la introducción y el repaso |
| `AvatarHost` y `AvatarFrameState` | `app/ui/AvatarHost.kt`, `core/ui/avatar/` | Sin sección que publique, el escenario queda en `strokeThin` y la superficie sigue viva: el motor carga mientras se lee la introducción (003 D-01, RNF-003) |
| `EngineBindings.engineHost(...).onCreate`, `GatewayEngineAvailabilityMonitor`, `EngineSettingsStarter`, `CatalogSyncStarter` (`createdAtStart`) | `app/` | El motor, su disponibilidad, sus ajustes y el catálogo arrancan con el proceso y la Activity, no con una pantalla (RNF-003) |
| `MakiTheme`, `MakiButton` (`Primary`, `Secondary`, `Text`), `MakiAnnouncer`, `MakiSnackbarHost`, `MakiNavigationRow`, `MakiIcons.Ui`, `@MakiPreviews`, `sizes.illustration`, `sizes.touchTarget` | `core/designsystem/` | Botones, anuncio del indicador, aviso de guardado, la fila de «Acerca de», los iconos; el sistema de diseño gana dos componentes (D-07) |
| `HorizontalPager`, `rememberPagerState`, `BackHandler` | Compose Foundation y Activity Compose, ya en el classpath de `makisimi.android.feature` (`bundle compose` y `activity-compose`) | Las páginas deslizables y Atrás; `SignCatalogRoute` ya usa `BackHandler` |
| `ObserveEffects`, `koinViewModel { parametersOf(...) }` | `core/ui/`, Koin | Efectos de un solo uso; el modo de la pantalla llega por parámetro, como `LegalDocumentId` (005 D-03) |
| `SettingsTestSupport` (`launchApp`, `PortOverrides`, `relaunch`, `resetSettings`, `SystemFontScale`), `SpeechGatewayRule`, `GraphReplacements`, `openAbout`, `scrollAboveDock` | `app/src/androidTest/` | Las instrumentadas de la introducción sustituyen las preferencias y la configuración, y las existentes marcan la introducción como completada antes de lanzar la Activity (D-10) |
| `KoinGraphTest`, `ConsentChainTest` | `app/src/test/` | El grafo con el ViewModel nuevo y su parámetro; el modelo de la prueba de la cadena del consentimiento desde la introducción |
| `legal_privacy_policy.xml`, `scripts/export_privacy_policy.py`, `tools/check_licenses.py` | `feature/settings/presentation/src/main/res/values/`, `scripts/`, `tools/` | El apartado 9 de la política nombra la marca de la introducción, con fecha nueva (005 D-04, 006 D-16) |
| `scripts/sync_*`, `tools/check_design_tokens.py`, `tools/check_forbidden_imports.py`, `audit_modules.py` | `tools/`, `.claude/skills/` | Comprobaciones de P5, P1 y P2 en cada tarea |

## 3. Diseño

```text
core/model/src/main/kotlin/com/makisimi/core/model/preferences/
├── OnboardingStatus.kt                         (nuevo) Pending | Completed | Inherited
└── UserPreferencesRepository.kt                (modificado) onboarding, setOnboardingCompleted()
core/datastore/src/main/kotlin/com/makisimi/core/datastore/
├── DataStoreUserPreferencesRepository.kt       (modificado) clave onboarding_completed; USER_WRITTEN_KEYS
└── PreferenceCodecs.kt                         (modificado) decodeOnboarding(completed, hasUserPreferences)
core/testing/src/main/kotlin/com/makisimi/core/testing/
└── FakeUserPreferencesRepository.kt            (modificado) onboardingState, initialOnboarding (Completed por defecto)
core/designsystem/src/main/kotlin/com/makisimi/core/designsystem/
├── components/MakiPageIndicator.kt             (nuevo) puntos con el actual, anunciado «Página n de m»
├── components/MakiIllustration.kt              (nuevo) MakiIllustrationKind { Translate, Inputs, Validation }, Canvas con los papeles del tema
└── theme/Tokens.kt                             (modificado) sizes.illustrationLarge
feature/launch/domain/src/main/kotlin/com/makisimi/feature/launch/domain/
├── StartupGate.kt                              (modificado) + Onboarding
├── ResolveStartupUseCase.kt                    (modificado) lee preferences.onboarding; Inherited → Ready y marca completada
├── IntroductionInputs.kt                       (nuevo) data class (voice, image)
├── ResolveIntroductionInputsUseCase.kt         (nuevo) banderas y servicio de voz
├── AnalyticsDecision.kt                        (nuevo) Accepted | Declined; OnboardingCompletion { Completed, ConsentNotSaved }
├── CompleteOnboardingUseCase.kt                (nuevo) consentimiento y marca, en ese orden
└── LaunchDomainModule.kt                       (modificado) factoryOf de los dos nuevos
feature/launch/presentation/src/main/kotlin/com/makisimi/feature/launch/presentation/
├── LaunchContract.kt                           (modificado) Gate.Onboarding; holdsSplash espera fondo y tema también con ella
├── LaunchViewModel.kt                          (modificado) StartupGate.Onboarding → Gate.Onboarding
├── LaunchContent.kt                            (modificado) Onboarding compone el contenido como Ready
├── LaunchModule.kt                             (modificado) viewModelOf(::OnboardingViewModel)
└── onboarding/
    ├── OnboardingMode.kt                       (nuevo) FirstRun | Review
    ├── OnboardingContract.kt                   (nuevo) OnboardingUiState, OnboardingPage, OnboardingUiIntent, OnboardingUiEffect
    ├── OnboardingViewModel.kt                  (nuevo) página, entradas ofrecidas, decisión; recibe el modo con parametersOf
    ├── OnboardingRoute.kt                      (nuevo) recoge estado y efectos; BackHandler; anuncia la página
    ├── OnboardingScreen.kt                     (nuevo) sin estado: pager de tres páginas o la página de analítica, botones
    ├── OnboardingPageContent.kt                (nuevo) ilustración, título y texto de una página, desplazable
    ├── IntroductionTexts.kt                    (nuevo) qué recurso lleva la página «cómo se usa» según IntroductionInputs
    └── OnboardingTestTags.kt                   (nuevo)
feature/launch/presentation/src/main/res/values/strings.xml  (modificado) onboarding_*
feature/launch/presentation/src/test/.../onboarding/
├── OnboardingViewModelTest.kt                  (nueva)
└── OnboardingWordCountTest.kt                  (nueva) cuenta las palabras de strings.xml (RF-008)
feature/launch/domain/build.gradle.kts           (sin cambios: el puerto de voz está en :core:model)
feature/settings/presentation/src/main/kotlin/com/makisimi/feature/settings/presentation/about/
├── AboutContract.kt                            (modificado) IntroductionClicked, OpenIntroduction
├── AboutViewModel.kt                           (modificado)
├── AboutAppRoute.kt                            (modificado) onOpenIntroduction
└── AboutAppScreen.kt                           (modificado) fila «Ver introducción», primera de «Más»
feature/settings/presentation/src/main/res/values/
├── strings.xml                                 (modificado) about_introduction
└── legal_privacy_policy.xml                    (modificado) apartado 9 y las dos fechas
app/src/main/kotlin/com/makisimi/app/
├── MainActivity.kt                             (modificado) MainScaffold(firstRun = gate == Onboarding)
├── navigation/Routes.kt                        (modificado) OnboardingRoute (raíz) e IntroductionRoute (en SettingsGraph)
├── navigation/MainNavHost.kt                   (modificado) startDestination, los dos destinos, onOpenIntroduction de «Acerca de»
├── navigation/NavigationActions.kt             (modificado) finishOnboarding(): al traductor sacando OnboardingRoute
└── ui/MainScaffold.kt                          (modificado) firstRun; píldora oculta en los dos destinos de la introducción
app/src/test/kotlin/com/makisimi/app/
├── KoinGraphTest.kt                            (modificado) OnboardingMode en handBuilt
└── OnboardingConsentChainTest.kt               (nueva)
app/src/androidTest/kotlin/com/makisimi/app/
├── OnboardingTest.kt                           (nueva)
├── OnboardingTestSupport.kt                    (nueva) FirstRunRule y onboardingPending(...)
├── SettingsTestSupport.kt                      (modificado) resetSettings() y launchApp marcan la introducción completada
└── (las que lanzan MainActivity)               (modificado) FirstRunRule donde no pasan por launchApp ni resetSettings
docs/arquitectura.md, docs/diseno.md, docs/firebase.md, AGENTS.md   (modificados)
```

**La preferencia y lo heredado (D-02).** `UserPreferencesRepository.onboarding: Flow<OnboardingStatus>` y `setOnboardingCompleted(): AppResult<Unit, PreferenceWriteFailure>`. El adaptador lee la clave booleana `onboarding_completed`: presente, `Completed` o `Pending` por su valor; ausente, `Inherited` si el archivo tiene alguna clave que solo escribe una acción del usuario (`theme`, `analytics_consent`, `playback_speed`, `framing`, `avatar_header_expanded`, `avatar_id`, `scene_background`, `voice_auto_translate`) y `Pending` si no. Las claves que la vía de los ajustes del motor puede escribir sola al arrancar (`brightness`, `idle_motion_enabled`, `idle_motion_intensity`, `performance_mode`, por un rechazo del motor; 004 D-03) no cuentan, para que una instalación nueva no se lea como heredada por una carrera con el arranque.

**La puerta (D-01).** `ResolveStartupUseCase` activa la configuración pendiente y devuelve, en este orden: `UpdateRequired` si la versión mínima es mayor que la instalada (la actualización gana a la introducción, que no tendría sentido en una app bloqueada); `Onboarding` si la preferencia está `Pending`; `Ready` en los demás casos, y con `Inherited` llama a `setOnboardingCompleted()` antes de devolver, sin mirar el resultado (una escritura fallida la registra el adaptador y el siguiente arranque lo vuelve a intentar). `LaunchUiState.Gate` gana `Onboarding`; `holdsSplash` es verdadero mientras la puerta se comprueba y, con `Ready` **o** `Onboarding`, hasta leer el fondo y el tema, porque la introducción se compone dentro del contenido y debe ver `LocalSceneBackground` como cualquier sección. `LaunchContent` compone el contenido con `Onboarding` igual que con `Ready`.

**El destino inicial (D-03).** `MainActivity` pasa a `MainScaffold(firstRun = state.gate == Gate.Onboarding)`; `MainScaffold` lo fija una vez con `remember` y `MainNavHost` arranca en `OnboardingRoute` o en `TranslatorRoute()`. `OnboardingRoute` es un destino raíz, fuera de las secciones y sin argumentos; `IntroductionRoute` es un destino de `SettingsGraph`, también sin argumentos (005 D-03). Los dos componen `OnboardingRoute(mode, onFinished)` de la feature: el primero con `FirstRun` y `onFinished = navController.finishOnboarding()` (navega a `TranslatorRoute()` con `popUpTo<OnboardingRoute> { inclusive = true }`); el segundo con `Review` y `onFinished = onlyIfCurrent(entry) { popBackStack() }`. Mientras el destino actual es uno de los dos, `MainScaffold` no compone la píldora (`dockVisible && !inOnboarding`), así que la introducción ocupa toda la pantalla; la insignia de entorno sigue, porque solo existe fuera de producción. Ninguna sección publica un `AvatarSlot`, así que el escenario queda en su hueco de `strokeThin` y el motor carga debajo (RNF-003). Si el proceso muere con la introducción abierta, el gráfico se restaura en `OnboardingRoute` y la puerta vuelve a decir `Onboarding`: la pantalla empieza en la página 1 porque su ViewModel es nuevo (RF-007).

**La pantalla (D-04, D-05).** `OnboardingUiState(mode, page: OnboardingPage, inputs: IntroductionInputs?, saving: Boolean)`. `OnboardingPage` es `Intro(index: Int)` con `index` de 0 a 2, o `Analytics`. Intents: `NextClicked`, `SkipClicked`, `BackPressed`, `PageSettled(index)` (el pager terminó un deslizamiento), `AnalyticsAccepted`, `AnalyticsDeclined`. Efectos: `Finished` y `SaveFailed`. Reglas del ViewModel, puras y probadas en la JVM:

- `NextClicked` en `Intro(0)` y `Intro(1)` avanza una página; en `Intro(2)` pasa a `Analytics` en `FirstRun` y emite `Finished` en `Review`.
- `SkipClicked` pasa a `Analytics` en `FirstRun` (A-01) y emite `Finished` en `Review`.
- `BackPressed` en `Intro(n > 0)` retrocede; en `Analytics` vuelve a `Intro(2)` (caso límite); en `Intro(0)` no hace nada: la Route no activa el `BackHandler` ahí, así que Atrás cierra la app en `FirstRun` o vuelve a «Acerca de» en `Review` (A-08).
- `PageSettled(index)` fija `Intro(index)`; el ViewModel es la fuente de verdad del pager y la Route lo sincroniza en los dos sentidos (`LaunchedEffect(page)` → `animateScrollToPage`; `snapshotFlow { settledPage }` → `PageSettled`).
- `AnalyticsAccepted` y `AnalyticsDeclined` llaman a `CompleteOnboardingUseCase` con `saving = true` mientras dura; `Completed` emite `Finished`; `ConsentNotSaved` emite `SaveFailed` y se queda en `Analytics` con `saving = false` (A-09). Un segundo toque mientras `saving` se ignora.
- `inputs` llega de `ResolveIntroductionInputsUseCase` al crearse; hasta entonces es nulo y la página «cómo se usa» muestra la variante solo de teclado, que es verdadera en cualquier caso. Cambia como mucho una vez.

`OnboardingScreen` es sin estado y previsualizable: en `Intro`, `HorizontalPager` con las tres páginas (`userScrollEnabled = true`), debajo `MakiPageIndicator` y la fila de botones («Saltar» como `Text` a la izquierda; «Siguiente» como `Primary` a la derecha, que en la página 3 del repaso dice «Listo»). En `Analytics`, la página con su ilustración, el título, el texto y los dos botones de igual peso, `Secondary` ambos, en un `FlowRow` que los baja de línea con la letra grande (RNF-001; 005 D-14). Cada página es una `Column` desplazable (`verticalScroll`) con la ilustración arriba en `sizes.illustrationLarge`, el título en `headlineLarge` y el texto en `bodyLarge`, así que al 200 % nada se recorta: el texto se desplaza. Las ilustraciones son decorativas (`contentDescription = null`, RF-008). La Route anuncia «Página n de 3» con `MakiAnnouncer` cada vez que cambia la página, y la de analítica anuncia su título; el indicador lleva la misma descripción (RNF-001).

**La entrada desde Ajustes (D-06).** «Acerca de» gana la fila «Ver introducción» como primera de «Más» (A-06): `AboutUiIntent.IntroductionClicked` → `AboutUiEffect.OpenIntroduction` → `onOpenIntroduction`, que `:app` ejecuta con `onlyIfCurrent(entry) { navigateInSettings(IntroductionRoute) }`. El repaso no registra ni escribe nada.

**Los textos (D-08).** `strings.xml` de la puerta: `onboarding_page1_title`, `onboarding_page1_body`, `onboarding_page2_title_write`, `_write_voice`, `_write_image`, `_write_voice_image` (los títulos «Escribe», «Escribe o dicta», «Escribe o fotografía», «Escribe, dicta o fotografía»), `onboarding_page2_body`, `onboarding_page3_title`, `onboarding_page3_body`, `onboarding_analytics_title`, `onboarding_analytics_body`, `onboarding_next`, `onboarding_done`, `onboarding_skip`, `onboarding_accept`, `onboarding_decline`, `onboarding_page_announcement` («Página %1$d de %2$d»), `onboarding_save_failed`. `IntroductionTexts.page2Title(inputs)` elige el título por `IntroductionInputs`. El texto de analítica dice qué se envía y qué no, coherente con `settings_analytics_explanation` y la política, y termina con «Puedes cambiarlo cuando quieras en Ajustes › Privacidad» (RF-004, A-10). `OnboardingWordCountTest` lee `src/main/res/values/strings.xml` del módulo y comprueba que cada página (título más texto, con cada variante del título de la página 2) tiene 60 palabras o menos (RF-008).

**Analítica (D-09).** Nada nuevo se registra: ni al ver las páginas, ni al decidir (005 A-10), ni al repasar. Con la introducción abierta el consentimiento sigue `Unknown` y `ApplyAnalyticsConsentUseCase` mantiene la recogida apagada (RF-005). Aceptar escribe `Granted` y la recogida se enciende desde el siguiente evento; `app_opened` no se registra en esa sesión, porque la app arrancó sin analítica (001; A-16).

**Pruebas instrumentadas (D-10).** Las pruebas que lanzan `MainActivity` deben encontrar la introducción completada, porque en un emulador recién instalado DataStore está vacío y la puerta mostraría la introducción. `resetSettings()` y `launchApp(...)` escriben `onboarding_completed = true` en el repositorio del grafo antes de lanzar la Activity; las clases que no pasan por ninguno de los dos llevan `FirstRunRule(completed = true)` (orden 0, como `SpeechGatewayRule`). Las pruebas de la introducción sustituyen las preferencias con `FakeUserPreferencesRepository(initialOnboarding = Pending)` a través de `launchApp`, para no escribir en el DataStore real del teléfono.

## 4. Trazabilidad

| Requisito | Componentes que lo implementan | Prueba que lo demuestra |
|-----------|--------------------------------|-------------------------|
| RF-001 | `OnboardingStatus`, `DataStoreUserPreferencesRepository` (`onboarding_completed`, lo heredado), `ResolveStartupUseCase`, `StartupGate.Onboarding`, `LaunchUiState.Gate.Onboarding`, `MainScaffold(firstRun)`, `finishOnboarding()` | `DataStoreUserPreferencesRepositoryTest`: «sin la clave y sin preferencias del usuario la introducción está pendiente», «sin la clave y con el tema guardado la introducción es heredada», «sin la clave y solo con el brillo guardado sigue pendiente», «la clave guardada manda»; `ResolveStartupUseCaseTest`: «con la introducción pendiente la puerta es Onboarding», «heredada da Ready y la marca completada una vez»; `OnboardingTest` (instrumentada): «laPrimeraAperturaMuestraLaIntroduccionSinPildora», «conLaIntroduccionCompletadaSeAbreElTraductor» |
| RF-002 | `OnboardingScreen`, `OnboardingPageContent`, `MakiPageIndicator`, `MakiIllustration`, `OnboardingViewModel` (`NextClicked`, `PageSettled`), `strings.xml` | `OnboardingViewModelTest`: «Siguiente avanza de la página 1 a la 3 y después a la analítica»; `OnboardingTest`: «siguienteDosVecesLlegaALaTerceraPaginaConElIndicadorEn3De3», «deslizarCambiaDePaginaYElIndicadorLaSigue» |
| RF-003 | `OnboardingViewModel` (`SkipClicked`, `AnalyticsAccepted`), `CompleteOnboardingUseCase`, `AnalyticsDecision`, `ApplyAnalyticsConsentUseCase` (001) | `CompleteOnboardingUseCaseTest`: «aceptar guarda el consentimiento concedido y la marca»; `OnboardingViewModelTest`: «Saltar lleva a la analítica», «en la analítica Siguiente no existe y Saltar no hace nada»; `OnboardingConsentChainTest`: «aceptar en la introducción enciende la recogida»; `OnboardingTest`: «aceptarGuardaElConsentimientoYAbreElTraductor» |
| RF-004 | `CompleteOnboardingUseCase` (`Declined`), `onboarding_analytics_body` (la frase de Ajustes) | `CompleteOnboardingUseCaseTest`: «ahora no guarda el consentimiento denegado y la marca»; `OnboardingConsentChainTest`: «ahora no deja la recogida apagada y no registra nada»; `OnboardingTest`: «ahoraNoAbreElTraductorConLaAnaliticaApagada» (y Ajustes muestra el interruptor desactivado) |
| RF-005 | `ApplyAnalyticsConsentUseCase` (001), `OnboardingViewModel` (no recibe el rastreador), `LaunchViewModel` | `OnboardingConsentChainTest`: «recorrer las páginas no enciende la recogida ni registra eventos»; `OnboardingViewModelTest`: el constructor no admite `AnalyticsTracker` (garantía de estructura); `LaunchViewModelTest`: «con la introducción pendiente no se registra la apertura» |
| RF-006 | `AboutAppScreen` (fila «Ver introducción»), `AboutViewModel`, `IntroductionRoute`, `OnboardingMode.Review`, `OnboardingViewModel` | `AboutViewModelTest`: «Ver introducción emite OpenIntroduction»; `OnboardingViewModelTest`: «en repaso Siguiente en la tercera página y Saltar terminan sin pasar por la analítica»; `OnboardingTest`: «verIntroduccionDesdeAcercaDeRecorreTresPaginasYVuelveSinPreguntar» |
| RF-007 | `OnboardingViewModel` (la página en su estado, no en `SavedStateHandle`), `MainNavHost` (destino restaurado) | `OnboardingViewModelTest`: «la página vive en el ViewModel y un ViewModel nuevo empieza en la primera»; `OnboardingTest`: «recrearLaActivityConservaLaPagina» (`ActivityScenario.recreate()` en repaso) y «relanzarLaAppConLaIntroduccionPendienteEmpiezaEnLaPrimeraPagina» (`relaunch()`) |
| RF-008 | `strings.xml`, `OnboardingPageContent` (`contentDescription = null`), botones con texto | `OnboardingWordCountTest`: «ninguna página de la introducción supera las 60 palabras» (cada variante del título de la página 2); `OnboardingTest`: «lasIlustracionesNoTienenDescripcionYLosBotonesTienenNombre»; medida manual: completar en menos de 30 s (§9) |
| RNF-001 | `HorizontalPager` y botones, `MakiAnnouncer` («Página n de 3»), `MakiPageIndicator` con descripción, `Column` desplazable, `FlowRow` de los dos botones | `OnboardingTest`: «elIndicadorAnunciaLaPagina», `FontScaleTest`: «laIntroduccionSeLeeEnteraAl200PorCiento» |
| RNF-002 | Ningún botón preseleccionado; dos botones `Secondary`; el interruptor de Ajustes (005) | `OnboardingTest`: «losDosBotonesDeLaAnaliticaTienenElMismoEstilo» (ninguno `Primary`); `SettingsTest` de la 005 ya cubre revocarlo |
| RNF-003 | `EngineBindings.engineHost.onCreate` en `MainActivity.onCreate`, los `createdAtStart`, `AvatarHost` en `strokeThin` sin sección | `OnboardingTest`: «elMotorLlegaAListoMientrasLaIntroduccionEstaAbierta» (el `SignAvatarGateway` simulado pasa a `ready` con la introducción en pantalla); `KoinGraphTest` ya comprueba los `createdAtStart` |
| Caso límite: bandera de voz o imagen apagada | `ResolveIntroductionInputsUseCase`, `IntroductionTexts` | `ResolveIntroductionInputsUseCaseTest`: «con la bandera de voz apagada o sin servicio no se ofrece la voz», «con la bandera de imagen apagada no se ofrece la imagen»; `OnboardingTest`: «conLaVozApagadaLaPaginaDeUsoNoNombraElDictado» |
| Caso límite: actualización desde una versión sin introducción | Lo heredado (D-02) | `DataStoreUserPreferencesRepositoryTest` y `ResolveStartupUseCaseTest` (arriba); manual: instalar la versión anterior, elegir el tema, actualizar (§9) |
| Caso límite: Atrás en la primera página y en la de analítica | `BackHandler` de la Route, `BackPressed` | `OnboardingViewModelTest`: «Atrás en la analítica vuelve a la tercera página», «Atrás en la primera página no cambia nada»; `OnboardingTest`: «atrasEnLaAnaliticaVuelveALaTerceraPagina», «atrasEnLaPrimeraPaginaDelRepasoVuelveAAcercaDe» |
| Caso límite: modo oscuro | `MakiIllustration` con los papeles del tema | `MakiComponentsTest`: «laIlustracionCambiaDeColoresConElTema»; capturas claras y oscuras (§9) |

## 5. Contratos

```text
// :core:model — preferences
enum class OnboardingStatus { Pending, Completed, Inherited }

interface UserPreferencesRepository {
    // … lo existente …
    /** Si la introducción se completó (spec 010, RF-001). Inherited: instalación anterior a la 010 o copia restaurada (A-05). */
    val onboarding: Flow<OnboardingStatus>
    /** No lanza: el adaptador registra la IOException y devuelve Failure(Storage) (004 D-18, 005 D-10). */
    suspend fun setOnboardingCompleted(): AppResult<Unit, PreferenceWriteFailure>
}

// :core:datastore (internal)
object PreferenceCodecs {
    fun decodeOnboarding(completed: Boolean?, hasUserPreferences: Boolean): OnboardingStatus
    // completed == true → Completed; false → Pending; null → Inherited si hasUserPreferences, si no Pending
}
// DataStoreUserPreferencesRepository: ONBOARDING_COMPLETED = booleanPreferencesKey("onboarding_completed")
// USER_WRITTEN_KEYS = { THEME, ANALYTICS_CONSENT, PLAYBACK_SPEED, FRAMING, AVATAR_HEADER_EXPANDED, AVATAR_ID, SCENE_BACKGROUND, VOICE_AUTO_TRANSLATE }

// :core:testing
class FakeUserPreferencesRepository(…, initialOnboarding: OnboardingStatus = OnboardingStatus.Completed) {
    val onboardingState: MutableStateFlow<OnboardingStatus>
    // setOnboardingCompleted() pasa por writeWithResult: respeta failWrites y holdWrites y cuenta en writeCount
}

// :feature:launch:domain
sealed interface StartupGate { Ready; UpdateRequired; Onboarding }

class ResolveStartupUseCase(config: AppConfigRepository, appInfo: AppInfo, preferences: UserPreferencesRepository) {
    suspend operator fun invoke(): StartupGate
    // UpdateRequired > Onboarding > Ready; con Inherited escribe setOnboardingCompleted() y devuelve Ready
}

data class IntroductionInputs(val voice: Boolean, val image: Boolean) { companion object { val KEYBOARD_ONLY } }

class ResolveIntroductionInputsUseCase(config: AppConfigRepository, speech: SpeechRecognitionGateway) {
    suspend operator fun invoke(): IntroductionInputs
    // voice = config.first().voiceInputEnabled && speech.isAvailable(); image = config.first().imageInputEnabled
}

enum class AnalyticsDecision { Accepted, Declined }
enum class OnboardingCompletion { Completed, ConsentNotSaved }

class CompleteOnboardingUseCase(preferences: UserPreferencesRepository) {
    suspend operator fun invoke(decision: AnalyticsDecision): OnboardingCompletion
    // setAnalyticsConsent(Granted | Denied): Failure → ConsentNotSaved sin tocar la marca
    // Success → setOnboardingCompleted() (su resultado no cambia la respuesta) → Completed
}

// :feature:launch:presentation — onboarding
enum class OnboardingMode { FirstRun, Review }

@Immutable sealed interface OnboardingPage {
    data class Intro(val index: Int) : OnboardingPage   // 0..2
    data object Analytics : OnboardingPage
}

@Immutable data class OnboardingUiState(
    val mode: OnboardingMode,
    val page: OnboardingPage = OnboardingPage.Intro(0),
    val inputs: IntroductionInputs? = null,
    val saving: Boolean = false,
) {
    val introPageCount: Int get() = 3
    val isLastIntroPage: Boolean
    val nextLabelIsDone: Boolean   // Review && Intro(2)
}

sealed interface OnboardingUiIntent {
    NextClicked; SkipClicked; BackPressed; data class PageSettled(val index: Int); AnalyticsAccepted; AnalyticsDeclined
}

sealed interface OnboardingUiEffect { Finished; SaveFailed }

class OnboardingViewModel(
    mode: OnboardingMode,                                // koinViewModel { parametersOf(mode) }
    resolveInputs: ResolveIntroductionInputsUseCase,
    completeOnboarding: CompleteOnboardingUseCase,
) : ViewModel() { val uiState: StateFlow<OnboardingUiState>; val effects: Flow<OnboardingUiEffect>; fun onIntent(intent) }

@Composable fun OnboardingRoute(mode: OnboardingMode, onFinished: () -> Unit, modifier: Modifier = Modifier,
                                viewModel: OnboardingViewModel = koinViewModel { parametersOf(mode) })
@Composable fun OnboardingScreen(state: OnboardingUiState, onIntent: (OnboardingUiIntent) -> Unit,
                                 snackbarHostState: SnackbarHostState, modifier: Modifier = Modifier)

object OnboardingTestTags { SCREEN, PAGER, INDICATOR, NEXT, SKIP, ANALYTICS, ACCEPT, DECLINE, fun page(index: Int) }

internal object IntroductionTexts { @StringRes fun page2Title(inputs: IntroductionInputs?): Int }

// :feature:launch:presentation — puerta
LaunchUiState.Gate { Checking; Ready; UpdateRequired; Onboarding }
holdsSplash = gate == Checking || (gate in (Ready, Onboarding) && (sceneBackground == null || preference == null))

// :feature:settings:presentation — about
AboutUiIntent.IntroductionClicked; AboutUiEffect.OpenIntroduction
@Composable fun AboutAppRoute(onBack, onOpenPrivacyPolicy, onOpenLicenses, onOpenIntroduction: () -> Unit, …)

// :core:designsystem
@Composable fun MakiPageIndicator(count: Int, selected: Int, contentDescription: String, modifier: Modifier = Modifier)
enum class MakiIllustrationKind { Translate, Inputs, Validation, Analytics }   // Analytics, desde A-22
@Composable fun MakiIllustration(kind: MakiIllustrationKind, modifier: Modifier = Modifier)   // decorativa, sin semántica
MakiSizes.illustrationLarge: Dp = 200.dp

// :app — navegación
@Serializable data object OnboardingRoute        // raíz, primer arranque
@Serializable data object IntroductionRoute      // dentro de SettingsGraph, repaso
fun MainScaffold(firstRun: Boolean, modifier: Modifier = Modifier)
fun MainNavHost(navController: NavHostController, startDestination: Any, modifier: Modifier = Modifier)
internal fun NavHostController.finishOnboarding()   // navigate(TranslatorRoute()) { popUpTo<OnboardingRoute> { inclusive = true } }

// :app — pruebas instrumentadas
class FirstRunRule(completed: Boolean = true) : ExternalResource   // escribe onboarding_completed en el repositorio del grafo
fun PortOverrides.onboardingPending(...): PortOverrides           // FakeUserPreferencesRepository(initialOnboarding = Pending)
```

Mensajes de la Route a partir de efectos: `SaveFailed` → `onboarding_save_failed` («No se pudo guardar tu elección. Inténtalo de nuevo») en el `MakiSnackbarHost` de la pantalla.

## 6. Modelo de datos

| Dato | Dónde | Clave | Tipo | Valores | Sin valor |
|------|-------|-------|------|---------|-----------|
| Introducción completada | DataStore `user_preferences.preferences_pb` | `onboarding_completed` | booleano | `true` completada, `false` pendiente (no se escribe hoy; se admite) | `Inherited` si hay alguna clave de `USER_WRITTEN_KEYS`; si no, `Pending` |

El archivo sigue entrando en la copia de seguridad (`data_extraction_rules.xml`, `backup_rules.xml`): la marca viaja con el consentimiento, así que una copia restaurada no vuelve a mostrar la introducción (A-05). Sin migraciones: una clave nueva en Preferences DataStore no cambia el esquema. Room no cambia.

## 7. Decisiones

### D-01: La introducción vive en `:feature:launch`, como una pantalla más de la puerta de entrada (A-04)

- **Elegido:** `:feature:launch:domain` gana la preferencia en la puerta y los dos casos de uso de la introducción; `:feature:launch:presentation`, el paquete `onboarding/` con contrato, ViewModel, Route y Screen. `LaunchViewModel` no cambia de forma: solo traduce `StartupGate.Onboarding`.
- **Descartado:** un módulo `:feature:onboarding:domain` y `:presentation`. Dos módulos de Gradle para una pantalla cuya única regla de negocio (cuándo se muestra) ya es de la puerta, y que necesitaría duplicar la lectura de la preferencia en los dos dominios.
- **Motivo:** la puerta decide qué se compone primero y ya aplica el consentimiento: la introducción es parte de ese arranque. P2 se respeta igual: Ajustes no importa la puerta; emite un efecto y `:app` navega.

### D-02: La preferencia tiene tres lecturas y lo heredado se infiere de las claves que solo escribe el usuario (A-05)

- **Elegido:** `onboarding_completed` presente manda; ausente, `Inherited` si el archivo tiene alguna clave de `USER_WRITTEN_KEYS`, `Pending` si no. La puerta convierte `Inherited` en completada con una escritura, una sola vez.
- **Descartado:** (a) «cualquier clave presente»: la vía de los ajustes del motor puede escribir el brillo, la vida en reposo o el modo al arrancar si el motor los rechaza (004 D-03), y una instalación nueva se leería como heredada por una carrera; (b) un contador de versión de la app en DataStore: no existe hoy, así que no distinguiría a los usuarios anteriores; (c) preguntar la analítica a los usuarios heredados con consentimiento desconocido: la spec dice que no se muestra (caso límite); pueden activarla en Ajustes, y se anota como riesgo para David.
- **Motivo:** cumple el caso límite «actualización desde una versión sin introducción» sin tocar las versiones ya publicadas y sin tratar a una copia restaurada como un usuario nuevo: la copia trae el consentimiento (005 §8) y ahora también la marca.

### D-03: La introducción es un destino raíz del gráfico, con la píldora oculta; el repaso, un destino de `SettingsGraph` (A-13)

- **Elegido:** `OnboardingRoute` como destino inicial cuando la puerta dice `Onboarding`, y `IntroductionRoute` dentro de Ajustes; los dos sin argumentos; la píldora no se compone mientras uno de ellos es el destino actual. Al terminar, `finishOnboarding()` navega al traductor sacando la introducción de la pila.
- **Descartado:** (a) componer la introducción en `LaunchContent` en lugar de `MainScaffold`: `AvatarHost` no se compondría y el motor Unity no tendría superficie donde arrancar (003 D-01, 002 A-18), contra RNF-003; (b) una capa encima de `MainScaffold`: la superficie de Unity va encima de la ventana (003 D-02) y la taparía, y un `Popup` a pantalla completa para toda la introducción complica el foco, Atrás y las pruebas; (c) una sola ruta con argumento `review`: 005 D-03 evita argumentos en las rutas de Ajustes para que R8 no tenga nada que romper, y dos objetos cuestan lo mismo.
- **Motivo:** el escenario queda en su hueco de `strokeThin` con la superficie viva, la navegación es la de siempre y la restauración tras la muerte del proceso la hace `NavHost`.

> **Ajuste en la implementación (T22, 2026-10-24, por delegación de David, con su aprobación del 2026-10-24):** el destino raíz de `:app` se llama `FirstRunRoute`, no `OnboardingRoute`, porque `MainNavHost` importa también el composable `OnboardingRoute` de la feature y los dos nombres chocarían en el mismo archivo (como `TranslatorRoute` frente a `TranslateRoute`). `IntroductionRoute` y `finishOnboarding()` (`popUpTo<FirstRunRoute> { inclusive = true }`) no cambian. `MainScaffold` recibe `firstRun` como parámetro con valor por defecto `false`, para que las instrumentadas que lo componen a mano sigan igual.

### D-04: La página actual vive en el ViewModel, no en `SavedStateHandle` (A-11)

- **Elegido:** `OnboardingUiState.page` en el `StateFlow` del ViewModel. Una recreación de la Activity conserva el ViewModel; la muerte del proceso lo crea de nuevo en la página 1.
- **Descartado:** `SavedStateHandle`: sobrevive a la muerte del proceso y restauraría la página 2, que es justo lo que RF-007 no quiere.
- **Motivo:** RF-007 pide las dos cosas a la vez y solo esta combinación las da. La app no gira (constitución §2) y `MainActivity` no se recrea con los cambios de configuración (`configChanges`), así que la recreación es rara, pero `ActivityScenario.recreate()` la prueba.

### D-05: Una pantalla, dos modos; el ViewModel manda sobre el pager (A-08)

- **Elegido:** `OnboardingMode` llega por `parametersOf` y decide qué hacen «Siguiente» en la tercera página y «Saltar»: analítica en `FirstRun`, `Finished` en `Review`. El pager sigue al estado y le devuelve la página asentada.
- **Descartado:** dos pantallas (introducción y repaso) o un `rememberPagerState` como única fuente de verdad: duplicaría páginas y textos, o dejaría la página fuera del ViewModel, contra P4 y RF-007.
- **Motivo:** una regla por intent, probada en la JVM; el modo es un dato, como `LegalDocumentId` (005 D-03).

> **Enmienda (2026-10-24, decidido por David Bernardo, spec A-21):** el `HorizontalPager` lleva `withoutCollectionInfo()`, un modificador privado de `OnboardingScreen.kt` que deja vacía la `CollectionInfo` que el pager escribe en su nodo (la semántica del modificador exterior se aplica después). TalkBack deja de decir «En un carrusel horizontal» y «1 de 4 elementos», y la posición solo la da el indicador, «Página n de 3». El desplazamiento y las acciones `PageLeft` y `PageRight` se quedan. Lo prueba `OnboardingTest` «elCarruselNoSeAnunciaComoListaYSoloElIndicadorDaLaPagina», en los nodos de Compose y en el árbol de accesibilidad de Android. Descartado: contar 4 páginas en el indicador (la de la analítica no es una página del carrusel) y cambiar el pager por un contenido animado con arrastre propio (pierde el arrastre que sigue al dedo y las acciones del lector).

### D-06: «Ver introducción» es la primera fila de «Más» en «Acerca de» (A-06)

- **Elegido:** una `MakiNavigationRow` sin `onClickLabel` (se queda en la app), delante de «Política de privacidad». `:app` navega con `navigateInSettings(IntroductionRoute)`.
- **Descartado:** (a) una tarjeta nueva en Ajustes: cambia el boceto de cuatro tarjetas que David aprobó en la 012 y sería una tarjeta para una sola fila; (b) una fila en la tarjeta «Acerca de» de Ajustes: la tarjeta es un botón de un solo nodo (005 D-14) y dos acciones la romperían.
- **Motivo:** «Acerca de» es donde la app se explica, es una pantalla de la sección Ajustes (005 A-04) y RF-006 solo pide que se llegue «desde Ajustes». La enmienda de 005 A-04 viaja en el commit del código (P10).

### D-07: El sistema de diseño gana el indicador de páginas, la ilustración vectorial y un tamaño (A-12)

- **Elegido:** `MakiPageIndicator` (puntos en `extendedShapes.pill`, el actual en `primary` y los demás en `outline`, con la descripción que recibe) y `MakiIllustration` (tres dibujos con `Canvas` y los papeles `primary`, `primaryContainer`, `accent` y `onSurface`, sin semántica), más `sizes.illustrationLarge` (200 dp).
- **Descartado:** (a) dibujar en la feature: `ImageVector.Builder` y `Canvas` exigen `.dp` y colores, prohibidos fuera de `core/designsystem/` (P5); (b) mapas de bits o drawables XML por tema: `docs/diseno.md` los excluye y pesan más; (c) `HorizontalPagerIndicator` de Accompanist: librería fuera del stack (P7).
- **Motivo:** versión clara y oscura sin duplicar recursos, contraste de los papeles ya medido, y los dos componentes se prueban en `MakiComponentsTest` como los de la 004 y la 005.

> **Enmienda (2026-10-24, decidido por David Bernardo, spec A-22):** `MakiIllustration` gana un cuarto dibujo, `Analytics`: tres barras crecientes en `primary` sobre una línea de base en `onSurface`, delante del círculo de `primaryContainer`, y un escudo de `accent` con una marca de verificación en `onSurface`. La página de la analítica lo usa y la 3 conserva la mano (`Validation`). «laIlustracionCambiaDeColoresConElTema» recorre los cuatro en claro y en oscuro, con su tamaño en píxeles, y comprueba que ningún dibujo repite a otro.

### D-08: Textos propios de menos de 60 palabras, contados por una prueba; el título de «cómo se usa» tiene cuatro variantes (A-07, A-10)

- **Elegido:** los recursos de §3 y `OnboardingWordCountTest`, que lee el `strings.xml` del módulo y cuenta título más texto por página, con cada variante de la página 2. La página de analítica lleva un texto propio, coherente con `settings_analytics_explanation`, y dice que se cambia en Ajustes › Privacidad; no enlaza la política ni avisa después de «Ahora no».
- **Descartado:** (a) reutilizar `settings_analytics_explanation` (unas 70 palabras, supera RF-008); (b) un enlace a la política desde la introducción: `PrivacyPolicyRoute` es un destino de `SettingsGraph` y abrirlo desde la introducción mostraría la píldora de Ajustes y dejaría la pila en un estado raro; (c) una comprobación en `tools/`: la prueba JVM corre con `./gradlew test`, que ya está en cada tarea.
- **Motivo:** RF-008 es verificable con un comando; la voz se ofrece con la misma regla que «Dictar» (bandera y servicio, 006 D-13), porque decir «dicta» en un teléfono sin servicio sería falso; la imagen, por su bandera, y la T01 comprueba que la 007 existe.

> **Ajuste en la implementación (T14, 2026-10-24, por delegación de David, con su aprobación del 2026-10-24):** `IntroductionTexts.howToUseTitle(inputs)` devuelve un `HowToUseTitle` puro (`Write`, `WriteVoice`, `WriteImage`, `WriteVoiceImage`) y `howToUseTitleRes`, en `OnboardingPageContent.kt`, lo traduce al recurso de `strings.xml`: así la regla se prueba en la JVM sin la clase `R` y la pantalla sigue leyendo los mismos cuatro recursos.

> **Enmienda (2026-10-24, decidido por David Bernardo, spec A-20):** `onboarding_analytics_body` enumera las funciones que se envían, con la lista de Ajustes › Privacidad (005 A-25); con el título, 59 palabras.

### D-09: Los fallos de escritura: el consentimiento detiene, la marca no (A-09)

- **Elegido:** si `setAnalyticsConsent` falla, la pantalla se queda en la página de analítica con `SaveFailed` y el usuario puede repetir; si falla `setOnboardingCompleted`, se entra igual (la introducción puede volver a salir en el siguiente arranque) y el adaptador registra el error.
- **Descartado:** entrar con el consentimiento sin guardar: la recogida quedaría apagada sin que el usuario lo sepa, cuando acaba de aceptar; o bloquear por la marca: dejaría al usuario fuera de la app por un fallo de disco que no afecta a nada más.
- **Motivo:** P6 (fallos como valores) y P8: la decisión de analítica es la que importa guardar.

### D-10: Las instrumentadas marcan la introducción completada antes de lanzar la Activity, y las de la introducción usan un fake

- **Elegido:** `resetSettings()` y `launchApp` escriben `onboarding_completed = true`; `FirstRunRule` para las clases que no pasan por ellos; una comprobación en el cierre busca toda clase que lance `MainActivity` sin ninguno de los tres (como 006 T130 con `SpeechGatewayRule`). `OnboardingTest` sustituye las preferencias con `FakeUserPreferencesRepository(initialOnboarding = Pending)`.
- **Descartado:** limpiar DataStore en cada prueba de la introducción (`pm clear` mata el proceso de la prueba) o depender del orden de las clases.
- **Motivo:** en un emulador recién instalado DataStore está vacío y, sin esto, toda la suite vería la introducción; el fake evita escribir en el teléfono de David.

### D-11: El fake arranca como «completada» (A-05)

- **Elegido:** `initialOnboarding = Completed` por defecto en `FakeUserPreferencesRepository`.
- **Descartado:** `Pending` por defecto, más fiel a una instalación nueva: cambiaría la puerta de todas las pruebas existentes de `LaunchViewModelTest` y de las instrumentadas con fake.
- **Motivo:** las pruebas de la introducción fijan `Pending` a propósito; las demás no deben enterarse de la 010.

## 8. Riesgos

| Riesgo | Impacto | Mitigación |
|--------|---------|------------|
| Una instalación nueva se lee como heredada porque algo escribió una preferencia antes de que la puerta la leyera | La introducción no sale y el consentimiento queda desconocido sin preguntar | `USER_WRITTEN_KEYS` excluye lo que la vía del motor escribe sola (D-02); prueba «sin la clave y solo con el brillo guardado sigue pendiente»; la prueba manual de instalación limpia en el moto g84 (§9). Si la 007, la 008 o la 009 añaden una preferencia que algo escriba al arrancar, la T01 revisa la lista |
| Un usuario heredado con consentimiento desconocido nunca ve la pregunta de analítica | Menos datos de uso de los usuarios anteriores | Es lo que dice la spec (caso límite); pueden activarla en «Privacidad». Se deja a David como pregunta abierta en el informe (D-02) |
| La 007 no está implementada cuando empieza la 010 y la página promete «fotografía» | Texto falso para el usuario | T01 comprueba que la 007 está implementada y se para si no (A-07) |
| El pager y el ViewModel se pisan: un deslizamiento llega mientras `animateScrollToPage` corre | Página que salta o indicador desfasado | La Route solo manda `PageSettled` con `settledPage` y solo anima cuando el estado difiere del pager; `OnboardingTest` «deslizarCambiaDePaginaYElIndicadorLaSigue» |
| Las pruebas existentes ven la introducción en un emulador limpio | Toda la suite instrumentada en rojo | D-10 y la comprobación de cierre (T32) |
| Con la letra al 200 % la ilustración y el texto no caben | Texto recortado (RNF-001) | Cada página es una `Column` desplazable; `FontScaleTest` «laIntroduccionSeLeeEnteraAl200PorCiento» |
| TalkBack lee el pager entero y no la página | Confusión al navegar con el lector | `MakiAnnouncer` anuncia «Página n de 3» en cada cambio; comprobación manual con TalkBack (§9) |
| La escritura del consentimiento falla con el disco lleno | El usuario cree que aceptó | `SaveFailed` y la pantalla se queda (D-09); `OnboardingViewModelTest` «si el consentimiento no se guarda avisa y se queda en la analítica» |
| `holdsSplash` no espera al fondo con `Onboarding` y la primera composición de la introducción no ve `LocalSceneBackground` | Fotograma con el fondo equivocado | `holdsSplash` trata `Onboarding` como `Ready` (D-01); `LaunchViewModelTest` y `LaunchContentTest` lo cubren |
| El repaso queda en la pila si el proceso muere en `IntroductionRoute` | Al volver se ve la introducción en página 1 dentro de Ajustes | Aceptado: Atrás vuelve a «Acerca de» y nada se escribe (A-08) |

## 9. Estrategia de pruebas

- **Unitarias (JVM, `./gradlew test`):** `PreferenceCodecsTest` y `DataStoreUserPreferencesRepositoryTest` (las cuatro lecturas de D-02 y la escritura con fallo), `FakesTest` (el fake respeta `failWrites`), `ResolveStartupUseCaseTest` (orden de la puerta y la escritura de lo heredado), `ResolveIntroductionInputsUseCaseTest`, `CompleteOnboardingUseCaseTest`, `LaunchViewModelTest` (la puerta `Onboarding` retiene el splash y no registra la apertura), `OnboardingViewModelTest` (cada intent en los dos modos, el aviso de guardado, la página en el ViewModel), `OnboardingWordCountTest` (RF-008), `AboutViewModelTest` (la fila nueva), `KoinGraphTest` (el ViewModel con su parámetro), `OnboardingConsentChainTest` (de integración, como `ConsentChainTest`: ViewModel, `CompleteOnboardingUseCase` y `ApplyAnalyticsConsentUseCase` reales sobre fakes; nada se registra antes de decidir).
- **Instrumentadas (`./gradlew :app:connectedMockDevDebugAndroidTest`, moto g84 y `maki_x86_64_55in`):** `OnboardingTest` (D-10; los casos de §4), `FontScaleTest` (la introducción al 200 %), `MakiComponentsTest` (indicador e ilustración, también en oscuro), `SettingsNavigationTest` o `AboutTest` (la fila y la vuelta), las existentes con `FirstRunRule` donde haga falta.
- **De extremo a extremo:** no hay otra capa que recorrer; los escenarios Gherkin se reparten entre las instrumentadas de `OnboardingTest` (RF-001 a RF-007) y la JVM de RF-008.
- **Manual, en el moto g84, con la evidencia en `evidencia.md`:** (1) `adb shell pm clear com.makisimi.app.dev` e instalación limpia: la introducción sale y, tras «Aceptar», el traductor; cerrar y abrir: no vuelve a salir; (2) instalar la versión anterior a la 010 desde `develop` antes de la 010, elegir «Oscuro», instalar la 010: no sale la introducción y «Privacidad» sigue desactivado; (3) modo avión en la instalación limpia (P9); (4) letra al 200 % y TalkBack: los anuncios «Página n de 3» y los nombres de los botones; (5) cronometrar la introducción completa: menos de 30 s (RF-008); (6) con `unityDevDebug` y DebugView: ninguna línea «Logging event» hasta «Aceptar» (RF-005); (7) capturas claras y oscuras de las cuatro páginas para David.

## 10. Cumplimiento de la constitución

| Principio | Cómo lo cumple este plan |
|-----------|--------------------------|
| P1 | `OnboardingStatus` y la preferencia están en el puerto de `:core:model`; `ResolveStartupUseCase`, `ResolveIntroductionInputsUseCase` y `CompleteOnboardingUseCase` son Kotlin puro en `:feature:launch:domain` y solo hablan con puertos; DataStore, el pager y Compose quedan en los adaptadores y la presentación |
| P2 | Ajustes no conoce la puerta: «Ver introducción» emite `OpenIntroduction` y `:app` navega. La regla de la voz se repite en la puerta en lugar de importar `CheckVoiceInputUseCase` (006 H-46). `audit_modules.py` en la T30 |
| P3 | Ningún `com.unity3d` nuevo. La introducción es un destino del gráfico, así que `AvatarHost` y la superficie siguen compuestos y el motor carga debajo; el flavor `mock` ejecuta todas las instrumentadas y «elMotorLlegaAListoMientrasLaIntroduccionEstaAbierta» lo comprueba con el simulado |
| P4 | `OnboardingUiState` inmutable con `OnboardingPage` sellado, `OnboardingUiIntent` y `OnboardingUiEffect` sellados, `onIntent` única entrada, el ViewModel recibe dos casos de uso y el modo como valor; Route y Screen separadas, vistas previas por página y por modo; los mensajes son tipos (`SaveFailed`) |
| P5 | Botones, indicador, ilustración, anuncio y filas son `Maki*`; los colores y tamaños nuevos están en `:core:designsystem`; textos en `strings.xml`; botones con nombre y 48 dp; `check_design_tokens.py` en cada tarea |
| P6 | Las dos escrituras devuelven `AppResult`; `OnboardingCompletion` es un valor; ninguna excepción cruza el adaptador; lo inesperado va a `AppLogger` sin datos |
| P7 | Sin dependencias ni versiones nuevas: `HorizontalPager` viene con Foundation (`bundle compose`) y `BackHandler` con `activity-compose`, ya en el plugin de features. `check_versions.py` no cambia |
| P8 | La analítica sigue apagada hasta «Aceptar» y nada se registra en la introducción ni al decidir; la decisión es explícita y sin valor preseleccionado; la política nombra la marca nueva. Sin permisos ni componentes nuevos. Las rutas nuevas no llevan argumentos |
| P9 | La página «cómo se usa» lee `feature_voice_input` y `feature_image_input` de `AppConfigRepository`, con sus valores por defecto locales; la introducción funciona sin red (prueba manual en modo avión). Sin claves nuevas de Remote Config |
| P10 | La spec gana A-04 a A-17 y RF-007 cambia antes del plan, por delegación; la enmienda de 005 A-04 va en el commit del código de la fila (T26); las tareas van con la prueba primero y en `develop` con `test lint detekt` en verde; Conventional Commits con `feat(model)`, `feat(datastore)`, `feat(launch)`, `feat(designsystem)`, `feat(settings)`, `feat(app)`, `test(app)` y `docs(specs)` |

## 11. Auditoría de consistencia

**Resultado:** APROBADA
**Fecha:** 2026-10-24 (por delegación de David Bernardo, con su aprobación del 2026-10-24)

Hecha releyendo la constitución 1.2.0, la spec con A-04 a A-17 y este plan, como revisor que busca motivos para rechazar. Hallazgos y resolución, todos incorporados antes de aprobar:

| Hallazgo | Clase | Resolución |
|----------|-------|------------|
| H-01 `holdsSplash` del primer borrador soltaba el splash con `Onboarding` sin esperar al fondo: la introducción no vería `LocalSceneBackground` (004 D-06) | Bloqueante | `Onboarding` se trata como `Ready` en `holdsSplash` y en `LaunchContent` (D-01, §3, §5) |
| H-02 El primer borrador guardaba la página en `SavedStateHandle`: RF-007 pide empezar de cero tras la muerte del proceso | Bloqueante | D-04: la página vive en el ViewModel; prueba con `relaunch()` |
| H-03 Inferir lo heredado de «cualquier clave» chocaba con las escrituras del motor al arrancar (004 D-03) | Bloqueante | `USER_WRITTEN_KEYS` (D-02) y la prueba del brillo |
| H-04 La página de analítica reutilizaba `settings_analytics_explanation`, que supera las 60 palabras de RF-008 | Bloqueante | Texto propio y `OnboardingWordCountTest` (D-08) |
| H-05 Componer la introducción en `LaunchContent` dejaba al motor sin superficie (RNF-003, 003 D-01) | Bloqueante | D-03: destino raíz del gráfico con la píldora oculta |
| H-06 La spec decía «rotación» en una app solo vertical | Menor | RF-007 reescrito (A-11), en el mismo cambio que este plan |
| H-07 Las instrumentadas existentes verían la introducción en un emulador limpio | Bloqueante | D-10, `FirstRunRule` y la comprobación de cierre (T32) |
| H-08 «Fotografía» en la página de uso con la 007 sin implementar | Bloqueante | Orden de la hoja de ruta y la T01 como puerta (A-07) |
| H-09 Reutilizar `SetAnalyticsSharingUseCase` de Ajustes rompía P2 | Bloqueante | `CompleteOnboardingUseCase` propio sobre el puerto (D-01) |
| H-10 El fallo de la marca bloqueaba la entrada a la app | Menor | D-09: la marca no detiene; el consentimiento sí |
| H-11 Atrás sin definir en las páginas 2 y 3 ni en el repaso | Menor | A-08 y D-05 |
| H-12 El fake con `Pending` por defecto cambiaba las pruebas existentes | Menor | D-11 |
| H-13 La política no nombraba la marca nueva (P8, 005 D-19) | Menor | Apartado 9 y fechas (T27) |
| H-14 RNF-003 se afirmaba sin prueba | Menor | «elMotorLlegaAListoMientrasLaIntroduccionEstaAbierta» (§4) |
| H-15 Dos botones de «igual peso» sin decir su estilo | Menor | Ambos `Secondary` en `FlowRow` (§3), prueba de estilo en `OnboardingTest` |
| H-16 El plan citaba requisitos de la 001 con su identificador, que `validate.py` tomaría por requisitos de la 010 | Menor | Se nombran por su número en prosa |

| Comprobación | Resultado | Observaciones |
|--------------|-----------|---------------|
| Cada requisito de spec.md tiene diseño y prueba | Sí | §4: RF-001 a RF-008, los tres RNF y los cinco casos límite |
| Nada del plan excede el alcance de spec.md | Sí | Sin elección de avatar, permisos, tutorial ni cuenta (§7 de la spec). La fila de «Acerca de» es la entrada que RF-006 pide; el componente del indicador y la ilustración son medios, no funciones |
| Ningún principio de la constitución se incumple | Sí | §10; P2 con el caso de uso propio de la voz; P5 con los componentes en el sistema de diseño |
| El stack usado está autorizado | Sí | Compose Foundation, Activity Compose, Koin, DataStore; nada nuevo |
| Se reutiliza lo existente; no hay abstracciones duplicadas | Sí | §2; la única repetición es la regla de la voz, exigida por P2 (006 H-46) |
| Cada caso límite y cada RNF tiene respuesta | Sí | §4 y §8; el repaso tras la muerte del proceso se acepta (A-08) |
| Coherencia interna | Sí | Los nombres de §3, §4 y §5 coinciden; cada prueba de §4 aparece en §9 y en una tarea |
| Fidelidad al contexto | Sí | Tres páginas y la de analítica, una sola vez, repaso desde Ajustes, sin permisos (spec §1) |

## 12. Cambios propuestos a la spec

### 12.1 Aplicados a la spec (2026-10-24, por delegación)

- A-04 a A-17 en la tabla de aclaraciones, con las decisiones de §7.
- RF-007 redactado como recreación de la Activity, no rotación (A-11).
- Cabecera con el estado y la fecha de aprobación.

### 12.2 Enmiendas a otras specs, en el commit del código (P10)

- **005 A-04:** «Acerca de» gana la fila «Ver introducción» como primera de «Más» (T26).
- **005 §3 / política:** el apartado 9 nombra la marca de la introducción (T27).
- **Planes revisados:** 001 (`ResolveStartupUseCase`, `StartupGate`, `LaunchUiState`), 004 D-06 (`holdsSplash`), 005 D-02, D-03 y D-18 (el destino `IntroductionRoute` y la fila), 012 D-09 (la píldora oculta en la introducción): una línea «Revisada por la 010» bajo cada uno (T02).

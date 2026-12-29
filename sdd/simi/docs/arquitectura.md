# Arquitectura de Maki Simi

Cómo está organizado el código y por qué. Las leyes están en [constitution.md](constitution.md); el flujo de trabajo,
en `.claude/skills/sdd-workflow/SKILL.md`; cada funcionalidad tiene su carpeta en `specs/`. Este documento describe lo
que existe tras las funcionalidades 001 (cimientos), 002 (traductor), 003 (catálogo), 012 (identidad visual), 004
(avatar y apariencia), 005 (ajustes y acerca de), 006 (entrada por voz) y 007 (entrada por imagen), y se actualiza con
cada funcionalidad que añada módulos.

## En una frase

Multimódulo con **puertos y adaptadores**: el dominio (`:core:model`, `:feature:*:domain`) es Kotlin puro y define
los puertos; los adaptadores (`:core:signavatar`, `:core:signavatar-mock`, `:core:datastore`, `:core:analytics`,
`:core:remoteconfig`) los implementan; la presentación (`:feature:*:presentation`) es **MVI** sobre Compose; `:app`
es la raíz de composición que junta todo con **Koin** según el flavor.

## Módulos

| Módulo | Tipo | Qué contiene |
|--------|------|--------------|
| `:app` | aplicación | `MakiSimiApplication` (arranca Koin), `MainActivity`, `appModule`, `engineAvailabilityModule` y `GatewayEngineAvailabilityMonitor` (003, D-12 revisada), `EngineSettingsStarter`, `AppNotices` y `AppNoticeHost` (004, D-01 y D-11), `EngineHost`, `EngineBindings` por flavor, `MainScaffold`, navegación tipada, manifiesto y recursos por entorno |
| `:core:model` | Kotlin puro | Entidades y **todos los puertos**: `SignAvatarGateway`, `EngineAvailabilityMonitor` (con `EngineAvailability`), `UserPreferencesRepository` (tema, consentimiento, velocidad y encuadre), `AnalyticsTracker`, `AppLogger`, `AppConfigRepository`; `AppInfo`, `FirebaseAvailability`, `RemoteConfigPolicy`, `PlaybackSpeed`, `InputSource`, `ENGINE_READY_TIMEOUT_MILLIS` |
| `:core:common` | Kotlin puro | `AppResult`, `DispatcherProvider`, `APP_SCOPE_QUALIFIER` |
| `:core:testing` | Kotlin puro | Fakes de los puertos (`Fake*`), `TestDispatcherProvider`, `MainDispatcherRule`; solo en `testImplementation` |
| `:core:designsystem` | Compose | La identidad de la 012 ([diseno.md](diseno.md)): `MakiTheme` con la paleta por papeles en claro y en oscuro (`MakiPalette` privada, `MakiExtendedColors` con `accent`, `accentText`, `success`, `warning` y `highlight`), las familias de categoría (`MakiCategoryPalette`), Nunito, los cuatro radios con la esquina protagonista (`MakiHeroCorner`), `MakiSpacing`, `MakiSizes`, las sombras de los bocetos (`MakiShadows`), `MakiAlpha`; los iconos de trazo (`MakiIcons`, sin iconos de Material); componentes `Maki*` (botón, botón de icono y flotante, campo de texto, chip, tarjeta, tarjeta de categoría, píldora del menú, escena del avatar, insignia del logo, etiqueta, indicador de carga, mensaje de estado, chips de selección, botón de menú, hoja inferior, anfitrión de avisos; de la 004, deslizador, fila con interruptor, fila de opción, muestras de color, diálogo de confirmación y fila de navegación), los colores de escena (`MakiSceneColors`, 004 D-05), `@MakiPreviews` |
| `:core:ui` | Compose | `ObserveEffects`, `LocalAvatarSurface` / `AvatarSurface`, `SimulatedAvatarSurface`, `AvatarSlot` / `AvatarFrameState` / `LocalAvatarFrameState` (el hueco que publica su rectángulo al anfitrión único, 003), `LocalSceneBackground` y `MakiSceneColors.forBackground` (el color de escena guardado, 004 D-05), `EnvironmentBadge`, textos compartidos |
| `:core:signavatar` | adaptador (Android) | Motor Unity: `protocol/` (órdenes, eventos JSON, reductor; sin Unity), `UnitySignAvatarGateway`, `SignAvatarReceiver` (paquete fijo `com.makisimi.app`), `UnityPlayerHolder`, `UnityAvatarView`, `unityEngineModule`. Único módulo que importa `com.unity3d` |
| `:core:signavatar-mock` | adaptador (Kotlin puro) | `SimulatedSignAvatarGateway`, `MockVocabulary`, `mockEngineModule` |
| `:core:datastore` | adaptador | `DataStoreUserPreferencesRepository`, `PreferenceCodecs`, `datastoreModule` |
| `:core:analytics` | adaptador | `FirebaseAnalyticsTracker` / `NoOpAnalyticsTracker`, `CrashlyticsAppLogger` / `LogcatAppLogger`, `AnalyticsEventMapper`, `analyticsModule` |
| `:core:speech` | adaptador (Android) | El reconocimiento de voz del sistema (006, D-02): `SystemSpeechRecognitionGateway` sobre `SpeechRecognizer`, `RecognitionListenerBridge`, `ActiveRecognition`, `RecognizerIntents` y `SpeechErrorCodes`; su manifiesto pide `RECORD_AUDIO`, declara el micrófono no obligatorio y consulta `android.speech.RecognitionService`; `speechModule`. Único módulo que importa `android.speech`, igual en los dos motores |
| `:core:ocr` | adaptador (Android) | El reconocimiento de texto en imágenes (007, D-02, D-03): `MlKitTextRecognitionGateway` sobre ML Kit Text Recognition con el modelo latino empaquetado, `ImageLoader` (la imagen reducida a 2048 px de lado mayor y orientada por su EXIF) y `CacheCaptureGateway` (la foto temporal en `cacheDir/ocr`, entregada por el `FileProvider` `<applicationId>.ocr`); su manifiesto declara el proveedor no exportado y consulta `android.media.action.IMAGE_CAPTURE`; `ocrModule`. Único módulo que conoce ML Kit, igual en los dos motores |
| `:core:remoteconfig` | adaptador | `RemoteConfigKey`, `AppConfigParser`, `FirebaseAppConfigRepository` / `DefaultsAppConfigRepository`, `remote_config_defaults.xml`, `remoteConfigModule` |
| `:core:database` | adaptador (Room) | `MakiDatabase` (versión 5, esquemas exportados en `schemas/`; `MIGRATION_1_2` y `MIGRATION_2_3` vacían el catálogo para que la siembra rehaga `normalized` con `SearchNormalizer.searchText`: la glosa y cada palabra separadas por `SearchNormalizer.ENTRY_SEPARATOR` y el guion bajo como espacio; `MIGRATION_3_4` crea las tablas de Guardado; `MIGRATION_4_5` crea `practice_progress`, 009), entidades y `CatalogDao` del catálogo, `CatalogJson` y `BundledCatalog` (el `assets/catalog.json` copiado del repositorio Unity por `scripts/sync_catalog.py`), `RoomSignCatalogRepository`, `databaseModule` (003); de la 008, `HistoryEntryEntity` y `FavoriteSignEntity` (`SavedEntities.kt`), `HistoryDao`, `FavoriteSignsDao`, `RoomTranslationHistoryRepository` y `RoomFavoriteSignsRepository`; de la 009, `PracticeProgressEntity`, `PracticeProgressDao` (con `addAll` transaccional) y `RoomPracticeProgressRepository` |
| `:core:unity` | externo | El módulo `unityLibrary` exportado por Unity; fuera de git, solo se incluye si está sincronizado ([unity.md](unity.md)) |
| `:feature:launch:domain` / `:presentation` | feature | Puerta de entrada: tema, consentimiento, configuración remota, actualización obligatoria y el fondo de escena guardado (`ObserveSceneBackgroundUseCase`, `LaunchContent`; 004, D-06); y la introducción del primer arranque (010, D-01): `StartupGate.Onboarding`, `ResolveIntroductionInputsUseCase`, `CompleteOnboardingUseCase` y el paquete `onboarding/` (`OnboardingMode`, contrato, `OnboardingViewModel`, `OnboardingRoute`, `OnboardingScreen`, `IntroductionTexts`) |
| `:feature:stage:domain` / `:presentation` | feature | Escenario del avatar: cargando, listo, error con reintento |
| `:feature:translate:domain` / `:presentation` | feature | Traductor (002): `TranslationReducer` y `ObserveTranslationUseCase` leen el motor; casos de uso de órdenes, preferencias, límite remoto y analítica agrupados en `TranslateUseCases`; `TranslateViewModel`, `TranslateRoute`, `TranslateScreen` recibe el escenario como hueco y lo rodea con la franja de la frase (`PhraseStrip`, piezas pulsables de `HighlightedPhrase`), los botones flotantes (`FloatingControls`) y la hoja de escritura (`ComposerSheet`, con la vista previa) |
| `:feature:catalog:domain` / `:presentation` | feature | Catálogo (003): casos de uso de lectura (`ObserveCategories`, `ObserveCategorySigns`, `ObserveSign`, `ObserveCatalogVersion`, `SearchSigns`), de reproducción (`PrepareSignPlayback` y `PrepareCategoryPlayback` puros, `PlayText`, `StopPlayback`, `CatalogPlaybackReducer` y `ObserveCatalogPlayback`), de la cabecera (`ObserveAvatarHeader`, `SetAvatarHeader`, `ApplyCatalogFraming`), `ObserveEngineAvailability`, `TrackCatalog` y `SyncCatalogUseCase`, agrupados en `CatalogUseCases`; `CatalogViewModel`, `SignCatalogRoute`, `CatalogScreen` (categorías, señas de una categoría, detalle y búsqueda) y `AvatarHeader` (cabecera colapsable con el avatar, la franja con el estado del motor o la seña en curso y «n de m», «Detener» y el botón de plegar, y `HeaderMetrics` puro para la geometría) |
| `:feature:avatar:domain` | feature (Kotlin puro) | Avatar y apariencia (004): la vía única de los ajustes del motor (`EngineSettingsReducer` puro e `internal`, `SyncEngineSettingsUseCase` con `AVATAR_CHANGE_TIMEOUT_MILLIS` y `EngineSettingsNotice`), `AppearancePreviewChannel` (los pasos de los deslizadores hacia la vía), `TrackEffectiveAvatarUseCase` (propiedad `avatar_id`) y los casos de uso de la pantalla agrupados en `AvatarSettingsUseCases`: `ObserveAvatarChoices`, `ObserveAppearance`, `UpdateAppearance`, `PreviewAppearance`, `ResetAppearance`, `ObserveEngineReady`, `ObservePlaybackActive` y `TrackAppearance`; `avatarDomainModule` |
| `:feature:settings:domain` | feature (Kotlin puro) | Ajustes y «Acerca de» (005): `ObserveThemePreference`, `SelectTheme` (guarda solo si cambia y registra `setting_changed` solo si quedó guardado), `ObserveAnalyticsSharing`, `SetAnalyticsSharing` (sin rastreador), `ObserveStoredCatalogVersion`, agrupados en `SettingsUseCases`; `GetContactDetailUseCase` (el detalle técnico del asunto) y `OpenExternalUseCase` (`ExternalAction`, `ExternalResult`, `MissingApp` y la cadena tienda → ficha web); `settingsDomainModule` |
| `:feature:settings:presentation` | feature | Las pantallas de Ajustes (005): `settings/` (`SettingsViewModel`, `AppSettingsRoute`, `AppSettingsScreen` y las tarjetas «Apariencia», «Avatar», «Voz» (006), «Privacidad» y «Acerca de»), `about/` («Acerca de» con sus versiones, sus filas y sus créditos), `document/` (una pantalla para la política y los textos de las licencias: `LegalDocumentId`, `LegalBlocks`, `LegalDocumentContent`), `external/` (`ExternalActionsHandler` con la guardia de 2 s, `CopyDialog` y `CopyKind`), los recursos legales (`legal_privacy_policy.xml`, `legal_licenses.xml`) y `SettingsTestTags`; `settingsModule`. «Licencias» espera a la aclaración de A-21 (T127) |
| `:feature:saved:domain` | feature (Kotlin puro) | Guardado (008): `HistoryGrouper` y `SavedSearch` puros, `ObserveHistory`, `ObserveFavoritePhrases`, `ObserveFavoriteSigns`, `DeleteHistoryEntries`, `ClearHistory`, `SetPhraseFavorite`, `RemoveFavoriteSign` y `TrackSaved`, agrupados en `SavedUseCases`; `savedDomainModule` |
| `:feature:saved:presentation` | feature | La sección Guardado (008): `SavedContract`, `SavedViewModel` (pestaña y consulta en `SavedStateHandle`, borrado diferido con `PendingDeletions`), `SavedRoute`, `SavedScreen` (las tres pestañas con `MakiTabRow`, la búsqueda y las listas), `components/` (`HistoryList`, `HistoryRow`, `FavoriteSignRow`, `SavedEmptyState`, `DeleteSheet`), `SavedTestTags`; `savedModule` |
| `:feature:practice:domain` | feature (Kotlin puro) | Práctica (009): la sesión como reductor puro (`PracticeSession`, `PracticeSessionReducer`, `Distractors`), `ObservePracticeCategories`, `LoadPracticePool`, `PlaySign` (normal o despacio), `RestoreSpeed`, `SignPlaybackReducer` y `ObserveSignPlayback`, `SaveSessionProgress`, `TrackPractice` y `ObserveEngineAvailability`, agrupados en `PracticeUseCases`; `practiceDomainModule` |
| `:feature:practice:presentation` | feature | La sección Práctica (009): `PracticeContract`, `PracticeSavedState` (la sesión entera serializada en `SavedStateHandle`), `PracticeViewModel`, `PracticeSectionRoute`, `PracticeScreen`, `components/` (`CategoryList`, `QuestionView` con el hueco del avatar y `EnginePausedOverlay`, `SummaryView`, `PracticeDialogs`), `PracticeTestTags`; `practiceModule` |
| `:feature:avatar:presentation` | feature | Pantalla Avatar (004): `AvatarSettingsContract`, `AvatarSettingsViewModel` (borradores de los deslizadores y sueltas aún sin escribir), `AvatarSettingsRoute`, `AvatarSettingsScreen` (barra, `AvatarSlot` fijo arriba y columna desplazable debajo, D-09), `components/` (lista de avatares, controles de la apariencia, restablecer), `SceneBackgroundLabels`; `avatarSettingsModule`. Es un destino del grafo anidado `SettingsGraph` (D-08) |

Las funcionalidades siguientes (ajustes, voz, imagen, historial, práctica, primer arranque, consola) añaden `:feature:<x>:domain` y `:feature:<x>:presentation`, y adaptadores como `:core:speech` u `:core:ocr`,
siempre con la misma forma.

## Reglas de dependencia

| Módulo | Puede depender de | Nunca de |
|--------|-------------------|----------|
| `:app` | todo | nadie depende de `:app` |
| `:feature:<x>:presentation` | `:feature:<x>:domain`, `:core:model`, `:core:common`, `:core:designsystem`, `:core:ui` | otra feature, adaptadores |
| `:feature:<x>:domain` | `:core:model`, `:core:common` | Android, Compose, adaptadores, otra feature |
| adaptadores | `:core:model`, `:core:common` | features, `:core:designsystem`, `:core:ui`, otro adaptador |
| `:core:ui` | `:core:designsystem`, `:core:model`, `:core:common` | features, adaptadores |
| `:core:designsystem` | solo Compose | `:core:model`, features |

Las vigila `python .claude/skills/android-architecture/scripts/audit_modules.py .`. Dos consecuencias prácticas: una
feature no navega a otra (lo hace `:app` con callbacks o rutas), y una pantalla nunca ve Unity ni Firebase: pide un
caso de uso, y Koin entrega la implementación que `:app` eligió.

## Puertos y adaptadores

| Puerto (`:core:model`) | Adaptador real | Adaptador sin servicio | Quién decide |
|------------------------|----------------|------------------------|--------------|
| `SignAvatarGateway` | `UnitySignAvatarGateway` (flavor `unity`) | `SimulatedSignAvatarGateway` (flavor `mock`) | `EngineBindings.engineModule` del flavor |
| `EngineAvailabilityMonitor` | `GatewayEngineAvailabilityMonitor` (`:app`, sobre el `SignAvatarGateway` del flavor) | — | `engineAvailabilityModule` (`createdAtStart`) |
| `UserPreferencesRepository` | `DataStoreUserPreferencesRepository` | — | `datastoreModule` |
| `SignCatalogRepository` | `RoomSignCatalogRepository` (sembrado desde `assets/catalog.json`) | — | `databaseModule` |
| `AnalyticsTracker` | `FirebaseAnalyticsTracker` | `NoOpAnalyticsTracker` | `analyticsModule` con `FirebaseAvailability` |
| `AppLogger` | `CrashlyticsAppLogger` (+ logcat) | `LogcatAppLogger` | `analyticsModule` con `FirebaseAvailability` |
| `AppConfigRepository` | `FirebaseAppConfigRepository` | `DefaultsAppConfigRepository` | `remoteConfigModule` con `FirebaseAvailability` |
| `SpeechRecognitionGateway` | `SystemSpeechRecognitionGateway` (`:core:speech`, el servicio de reconocimiento del teléfono; sin servicio, `isAvailable()` da falso y no se ofrece «Dictar») | — | `speechModule` |
| `TextRecognitionGateway` | `MlKitTextRecognitionGateway` (`:core:ocr`, ML Kit con el modelo latino dentro del APK; nunca lanza, devuelve `AppResult` con `RecognitionFailure`) | — | `ocrModule` |
| `PhotoCaptureGateway` | `CacheCaptureGateway` (`:core:ocr`, la foto temporal en `cacheDir/ocr` y si hay app de cámara) | — | `ocrModule` |
| `ExternalAppLauncher` | `IntentExternalAppLauncher` (`:app`: sigue la Activity reanudada con `ActivityLifecycleCallbacks` y lanza los intents con ella) | — | `appModule` (`createdAtStart`, un solo enlace del puerto) |
| `TranslationHistoryRepository` | `RoomTranslationHistoryRepository` (`:core:database`, tabla `history_entries`; 008) | — | `databaseModule` |
| `FavoriteSignsRepository` | `RoomFavoriteSignsRepository` (`:core:database`, tabla `favorite_signs` con `LEFT JOIN` al catálogo; 008) | — | `databaseModule` |
| `PracticeProgressRepository` | `RoomPracticeProgressRepository` (`:core:database`, tabla `practice_progress`, una fila por categoría; 009) | — | `databaseModule` |

Convenciones: los puertos se nombran por rol, los adaptadores por tecnología, son `internal` y salen por el módulo
Koin de su módulo. Los fallos esperables son valores (`AppResult`, `SignAvatarEvent.Failed`,
`ConfigFetchFailure`), nunca excepciones; lo inesperado va a `AppLogger.error(component, operation, cause)` sin
contenido del usuario.

## Koin

Un módulo por adaptador o feature; `MakiSimiApplication.koinModules()` los junta y `KoinGraphTest` verifica el grafo
de cada flavor con `Module.verify()`.

```text
appModule            AppInfo (BuildConfig), DispatcherProvider, CoroutineScope named("appScope"), RemoteConfigPolicy, FirebaseAvailability
engineModule         mockEngineModule | unityEngineModule (gateway createdAtStart, UnityPlayerFactory, UnityPlayerHolder)
engineAvailabilityModule  EngineAvailabilityMonitor (createdAtStart, en el scope de la app; aparte para que una prueba lo sustituya con el motor)
datastoreModule      DataStore<Preferences>, UserPreferencesRepository
analyticsModule      AnalyticsTracker, AppLogger
remoteConfigModule   AppConfigRepository
launchDomainModule   factoryOf de los seis casos de uso de arranque;  launchModule  viewModelOf(::LaunchViewModel)
stageDomainModule    ObserveEngineStatusUseCase;  stageModule   viewModelOf(::StageViewModel)
translateDomainModule  ObserveTranslationUseCase (factory a mano por su plazo por defecto), factoryOf de los demás casos de uso y de
                       TranslateUseCases;  translateModule  viewModelOf(::TranslateViewModel) (recibe SavedStateHandle y TranslateUseCases)
avatarDomainModule   singleOf(::AppearancePreviewChannel), factoryOf de los casos de uso y de AvatarSettingsUseCases (ninguno con
                     parámetros por defecto; AvatarDomainModuleTest resuelve cada pieza);  avatarSettingsModule  viewModelOf(::AvatarSettingsViewModel)
appModule (004)      AppNotices (single) y EngineSettingsStarter (createdAtStart, en el scope de la app)
appModule (005)      PublisherConfig (BuildConfig), DeviceModel (Build.MANUFACTURER y Build.MODEL), ExternalAppLauncher (createdAtStart)
settingsDomainModule factoryOf de los casos de uso de Ajustes, de SettingsUseCases, GetContactDetailUseCase y OpenExternalUseCase
settingsModule       viewModelOf de SettingsViewModel, AboutViewModel y LegalDocumentViewModel (este recibe su LegalDocumentId con
                     parametersOf desde LegalDocumentRoute)
speechModule (006)   SpeechRecognitionGateway (single, con el Context de la app, DispatcherProvider y AppLogger)
ocrModule (007)      TextRecognitionGateway y PhotoCaptureGateway (singles, con el Context de la app, DispatcherProvider y AppLogger)
translateDomainModule (007)  factoryOf de CheckImageInputUseCase, CheckCameraUseCase, PrepareCaptureUseCase, DiscardCaptureUseCase,
                     RecognizeImageUseCase e ImageInputUseCases
translateDomainModule (006)  MicrophoneDenialMemory (single), DictateUseCase (factory a mano por su reloj, TimeSource.Monotonic),
                     factoryOf de los demás casos de uso de la voz y de DictationUseCases
settingsDomainModule (006)  CheckVoiceInputUseCase, ObserveVoiceAutoTranslateUseCase y SetVoiceAutoTranslateUseCase, en SettingsUseCases
launchDomainModule (010)  factoryOf de ResolveIntroductionInputsUseCase y CompleteOnboardingUseCase;  launchModule  viewModelOf(::OnboardingViewModel)
                     (recibe su OnboardingMode con parametersOf desde OnboardingRoute)
databaseModule (008)  HistoryDao, FavoriteSignsDao, TranslationHistoryRepository, FavoriteSignsRepository
savedDomainModule (008)  ObserveHistoryUseCase y SetPhraseFavoriteUseCase a mano (reloj System::currentTimeMillis y zona ZoneId::systemDefault),
                     factoryOf de los demás casos de uso y de SavedUseCases;  savedModule  viewModelOf(::SavedViewModel)
translateDomainModule (008)  RecordTranslationUseCase, ReplayHistoryEntryUseCase y TogglePhraseFavoriteUseCase a mano (reloj),
                     factoryOf de ObservePhraseFavoriteUseCase y de HistoryUseCases
catalogDomainModule (008)  ObserveFavoriteSignIdsUseCase y ToggleSignFavoriteUseCase (reloj a mano), dentro de CatalogUseCases
databaseModule (009)  PracticeProgressDao y PracticeProgressRepository
practiceDomainModule (009)  factoryOf de los ocho casos de uso y de PracticeUseCases;  practiceModule  viewModel { PracticeViewModel(get(), get()) }
                     (a mano: el azar, Random.Default, es un parámetro por defecto que no entra en el grafo)
```

Casos de uso con `operator fun invoke`, sin estado, `factory`. ViewModels con `viewModelOf`; cuando un ViewModel necesita
más de ocho casos de uso se le pasan agrupados en una `data class` (`TranslateUseCases`, 002 D-17). Nada de Hilt ni
Dagger. `KoinGraphTest` exime `SavedStateHandle` porque lo entrega Koin al crear cada ViewModel.

## MVI en las pantallas

Cada feature de presentación tiene un contrato (`XUiState` inmutable con valores derivados, `XUiIntent` sellado,
`XUiEffect` sellado para lo que ocurre una sola vez), un `XViewModel` con `uiState: StateFlow` y `effects: Flow`,
una `XRoute` (la única que conoce el ViewModel, recoge el estado con el ciclo de vida y los efectos con
`ObserveEffects`) y una `XScreen` sin estado propio, previsualizable con `@MakiPreviews`. Los textos están en
`strings.xml`; los valores visuales salen de `MakiTheme` (`python tools/check_design_tokens.py` lo comprueba). Cada
subcomposable recibe campos concretos del estado (tipos estables), no el estado entero, para que un cambio pequeño
recomponga solo su parte (002, RNF-001). Los avisos de una sola vez son tipos que la Route traduce a texto y muestra en
`MakiSnackbarHost`.

## Ajustes

La sección Ajustes es el grafo anidado `SettingsGraph` de `:app` (004 D-08, 005 D-02). Su destino inicial es
`SettingsRoute` (`AppSettingsRoute`) y dentro viven `AvatarRoute` (004), `AboutRoute`, `PrivacyPolicyRoute` y, cuando
la aclaración de A-21 lo permita, `LicensesRoute`, `ApacheLicenseRoute` y `OflLicenseRoute`; los tres documentos
componen `LegalDocumentRoute` con su `LegalDocumentId`. Ninguna ruta lleva argumentos, así que R8 no tiene nada que
romper (D-03). Como todos están dentro del grafo, la píldora sigue marcando Ajustes y volver a la sección la reabre
donde estaba.

- **Navegar dentro de Ajustes.** Cada Route emite efectos que traduce a callbacks; `:app` los ejecuta con
  `navController.onlyIfCurrent(entry) { navController.navigateInSettings(<ruta>) }`, y el Atrás de cada pantalla con
  `onlyIfCurrent(entry) { popBackStack() }`. `onlyIfCurrent` solo actúa si la entrada que emite es la actual, así que el
  segundo toque de un doble toque o un segundo Atrás no hacen nada, y un toque en la pantalla que entra, aunque su
  fundido de 700 ms siga, sí navega; `navigateInSettings` añade `launchSingleTop` (D-02, H-74).
- **Lo que sale de la app** pasa por el puerto `ExternalAppLauncher` con peticiones tipadas (`ViewUri`, `ComposeEmail`,
  `ShareText`) y tres resultados (`Opened`, `NoApp`, `Failed`). El adaptador vive en `:app` porque necesita una
  Activity; la cadena de respaldos es del dominio (`OpenExternalUseCase`), y la guardia de 2 s y el diálogo de copiar, de
  `ExternalActionsHandler` (D-05, D-07).
- **Añadir un apartado a Ajustes** (D-18). `AppSettingsScreen` compone las tarjetas en el orden de A-04: «Apariencia»,
  «Avatar», «Voz», «Privacidad» y «Acerca de». La 006 añadió «Voz» (`settings/components/VoiceCard.kt`) así: la
  preferencia `voiceAutoTranslate` en `UserPreferencesRepository`, tres casos de uso (comprobar si la voz se ofrece,
  observar y fijar la opción) como campos nuevos de `SettingsUseCases`, sin cambiar el constructor de
  `SettingsViewModel`, y el campo `voiceAutoTranslate` de `SettingsPreferencesUi.Loaded`, nulo cuando la voz no se
  ofrece (sin servicio o con `feature_voice_input` apagada), que es cuando la tarjeta no se compone; vuelve a
  comprobarse al volver a Ajustes. La 009 no toca Ajustes (su RF-001: con la bandera apagada no aparece «ni en la
  navegación ni en Ajustes», y no hay nada que configurar); la 010 añade su entrada en el sitio que fija A-04, con su
  bandera si la tiene, sin reordenar las cuatro tarjetas. Una pantalla nueva dentro de la sección es un destino más de
  `SettingsGraph`, con su Route y su callback de Atrás.
- **Pruebas instrumentadas** (`SettingsTestSupport`, D-20). `launchApp(PortOverrides(...))` guarda la instancia
  original de cada puerto que sustituye (preferencias, catálogo, lanzador), carga los fakes con `loadKoinModules` antes
  de lanzar la Activity, y `restore()`, en `@After`, cierra la Activity y vuelve a declarar los originales, sin crear
  otro DataStore ni otra base de datos. Solo se sustituyen puertos cuyos dependientes son `factory`, `viewModel` o
  `single` creados al arrancar; lo comprueba `KoinGraphTest`. `resetSettings()`, en `@Before` y en `@After` de toda clase
  que toque el tema, el consentimiento o el modo del teléfono, deja el tema en Sistema, el consentimiento desconocido y el
  modo noche de la app en `MODE_NIGHT_AUTO`; el teléfono en claro o en oscuro se simula con
  `UiModeManager.setApplicationNightMode`, desde la API 31. `ClipboardGuard` guarda el portapapeles con la ventana de la
  app ya con el foco (desde Android 10 solo lo lee la app con el foco, y desde Android 12 el sistema avisa al leerlo) y
  lo restaura, o lo vacía, en `@After` antes de cerrar la Activity. `SystemFontScale` pone el `font_scale` real del
  sistema para los diálogos y los `Popup`, que son ventanas propias, y lo restaura.
- **«Ver introducción» (010, D-06).** Es la primera fila de «Contacto y legal» en «Acerca de» (`AboutUiIntent.IntroductionClicked`
  → `AboutUiEffect.OpenIntroduction` → `navigateInSettings(IntroductionRoute)`): abre el repaso de la introducción, sin la
  página de analítica, dentro de la sección; Atrás o «Listo» vuelven a «Acerca de» con `popBackStack()`.
- **La copia de seguridad trae el consentimiento y la marca de la introducción (010, D-02).** DataStore entra en la
  copia de seguridad de Android (`data_extraction_rules.xml`), así que restaurarla en otro teléfono trae el
  consentimiento y `onboarding_completed`: es el mismo usuario, no ve la introducción y manda el consentimiento
  restaurado (plan 005, §8; spec 010, A-05).

## Guardado

La sección Guardado (008) tiene tres pestañas, Historial, Frases favoritas y Señas favoritas (A-04), y es el cuarto ítem
de la píldora, entre Catálogo y Ajustes (A-10); Práctica (009) va entre Guardado y Ajustes solo con su bandera.

- **Dos puertos** en `:core:model` (`saved/`): `TranslationHistoryRepository` (una entrada por frase, texto único
  carácter a carácter, y la estrella como `favoritedAt` de la propia entrada; D-01) y `FavoriteSignsRepository` (una
  instantánea de la seña, sin clave ajena al catálogo, que el adaptador declara `available` con un `LEFT JOIN` a
  `signs`; D-05, RF-010). Los instantes (`at`) los pone el dominio, con el reloj inyectado (D-08). `MakiDatabase` pasa a
  la versión 4 con `MIGRATION_3_4`, que crea `history_entries` y `favorite_signs`; `HistoryDao.record` actualiza la fecha
  de una frase repetida o la inserta, y recorta las no favoritas a `HISTORY_LIMIT` (200) en la misma transacción. La base
  `maki.db` queda excluida de las copias de seguridad de forma explícita (`backup_rules.xml`,
  `data_extraction_rules.xml`, vigilados por `BackupRulesTest`; D-11).
- **El traductor guarda y repite.** `TranslateViewModel` guarda cada frase cuando el motor confirma su inicio con
  fuente conocida (`PendingTranslation.startedSource`; «Repetir» y una palabra tocada no tienen fuente y no tocan el
  historial, A-07). Una frase de Guardado llega por la ruta como identificador (`TranslatorRoute.replayEntryId` y
  `replayId`, nuevo en cada navegación, D-03): el traductor la lee (`ReplayHistoryEntryUseCase.load`), la pone en el
  campo con su fuente original, la pide si el motor está listo y la sube al principio al confirmarse el inicio
  (`touch`). La estrella de la franja observa y conmuta la favorita de la frase confirmada (`HistoryUseCases`).
- **El catálogo marca y reproduce.** Las filas y el detalle llevan la estrella (`SignStar`, con `favoriteIds`
  observados); `ToggleSignFavoriteUseCase` guarda la instantánea (glosa, categoría y su nombre). «Reproducir» una seña
  favorita desde Guardado navega a `CatalogRoute(playSignId, playId)` y `CatalogViewModel.OpenAndPlay` abre el detalle
  desde las categorías y reproduce la seña en cuanto está cargada, una vez por `playId` (D-04): Guardado no compone el
  avatar.
- **Borrar es diferido** (D-06): deslizar una fila de derecha a izquierda (umbral al 40 % del ancho), o «Borrar» en su
  hoja (pulsación larga o el menú de la fila, y la acción personalizada «Borrar» para TalkBack, A-09), la oculta con
  `PendingDeletions` y arma un plazo de 5 s con «Deshacer» en un aviso indefinido que se cierra cuando no quedan
  entradas ocultas; al vencer, al salir de la sección (`Left`) o antes de «Borrar historial» se borra de verdad.
- **La búsqueda** filtra en memoria con `SavedSearch` desde dos caracteres, con el normalizador del catálogo y la ñ
  asimétrica («bano» encuentra «baño»; «uña» no encuentra «una»; D-07). `HistoryGrouper` agrupa por día con el reloj y
  la zona inyectados («Hoy», «Ayer», la fecha); `Entered` (`ON_START`) reagrupa por si cambió el día.
- **Analítica sin texto:** `history_replay` sin parámetros y `favorite_changed` con `item_type`, `state` y, solo para
  señas, `sign_id` (D-10).
- **Pruebas instrumentadas:** `launchApp(PortOverrides(history = …, favoriteSigns = …))` fija los dos puertos con los
  fakes; `SavedTestSupport` siembra tres frases de hoy y dos de ayer y dos señas favoritas (una retirada).

## La práctica

La sección Práctica (009) está detrás de la bandera remota `feature_practice` (apagada por defecto, P9): su ruta se
registra siempre y solo su ítem de la píldora depende de la bandera (`MainSection.Practice` con `requiresFlag`;
`MainScaffold` filtra con `AppConfigRepository.config`, que cambia solo al arrancar; D-06). No tiene entrada en Ajustes.

- **La sesión es un reductor puro** (`PracticeSessionReducer`, D-01): `start` congela las señas jugables del alcance
  (las que tienen una palabra que el motor signa, `EngineWord.of`, que la 009 mudó a `:core:model` para que el catálogo y
  la práctica la compartan, D-02) y crea la pregunta 1; `answer` puntúa (10 por acierto, racha y mejor racha) e ignora
  una segunda respuesta; `next` elige la seña siguiente entre las no preguntadas. Los distractores salen por niveles
  (`Distractors`, D-03): la misma categoría sin palabras en común, cualquier categoría (la `reserve` de la sesión), y,
  solo si ni así hay tres, las que comparten palabra. El azar entra por `Random`: el ViewModel pasa `Random.Default`
  y las pruebas una semilla.
- **El avatar** se maneja como en el catálogo: el ViewModel publica el texto enviado antes de `play` (el simulado
  contesta dentro de la llamada) y `ObserveSignPlaybackUseCase` pliega `Started`, `Completed`, `Stopped` y `Failed`
  (D-08). «Despacio» manda `SetSpeed(0.5)` directamente al motor antes de `Play` y la velocidad guardada vuelve al
  terminar la seña lenta, antes de cualquier otra orden y al salir de la sección (`RestoreSpeedUseCase`, D-04): la
  preferencia no se toca, así que la vía del traductor no interfiere. Con `NotReady`, o con el motor caído durante la
  pregunta, la sesión se pausa con «Reintentar» y «Salir» (D-09).
- **El progreso** es una tabla `practice_progress` por categoría (`MakiDatabase` versión 5, `MIGRATION_4_5`), detrás de
  `PracticeProgressRepository`; «Todas» no guarda fila: `ObservePracticeCategoriesUseCase` suma las de todas las
  categorías (D-05, A-05), y `SaveSessionProgressUseCase` manda un delta por categoría tocada en una transacción.
- **La sesión sobrevive a la recreación** de la Activity y del proceso porque `PracticeSavedState` la serializa entera
  en `SavedStateHandle` (kotlinx.serialization) tras cada cambio; un ViewModel nuevo sigue en la misma pregunta sin
  volver a mandar la seña (RF-010, D-07). Cambiar de sección no descarta la sesión; Atrás pide confirmación y confirmar
  descarta sin guardar (RF-008, A-06).
- **Analítica sin la seña:** `practice_answered` con `category_id` y `correct`, y `practice_finished` con
  `category_id` (`all` en «Todas»), `correct_count` y `points` (D-10).
- **Pruebas instrumentadas:** `launchPractice(flag, catalog, progress)` fija la bandera, el catálogo de
  `PracticeFixtures` (palabras del vocabulario simulado) y un progreso falso con `PortOverrides`; la recreación se
  provoca con `ActivityScenario.recreate()` y con el `font_scale` (D-11).

## La voz

El dictado del traductor (006) usa el reconocimiento de voz del sistema; la app no graba ni guarda audio (P8).

- **El puerto y el adaptador.** `SpeechRecognitionGateway` (`:core:model`) dice si hay servicio, si la app tiene
  `RECORD_AUDIO` y escucha con un `Flow<SpeechEvent>` (`Ready`, `Partial`, `Final`, `Failed` con su `SpeechFailure`)
  que termina con el final o el fallo; cancelar la recogida cierra la escucha. `SystemSpeechRecognitionGateway`
  (`:core:speech`) lo implementa sobre `SpeechRecognizer` y lo expone `speechModule`. Las pruebas
  usan `FakeSpeechRecognitionGateway` (`:core:testing`), y las instrumentadas lo fijan siempre (`launchApp` o
  `SpeechGatewayRule`, D-18).
- **El dominio.** `DictationUseCases` agrupa `CheckVoiceInputUseCase` (servicio y bandera `feature_voice_input`),
  `CheckMicrophoneUseCase`, `AnswerMicrophonePermissionUseCase`, `DictateUseCase` (el idioma `es-PE` con un respaldo a
  `es`, los plazos, el reintento del micrófono ocupado y `voice_input_finished`, sin el texto),
  `ObserveVoiceAutoTranslateUseCase` y `OpenAppSettingsUseCase`; el texto del campo lo forma `DictationText`.
- **`MicrophoneDenialMemory`.** Lo que el proceso sabe de las negativas del permiso, para distinguir la denegación
  definitiva. Es el primer `single` con estado de un dominio (`translateDomainModule`): dura lo que el proceso, no lo
  que el ViewModel, y solo vive en memoria (H-82). Solo la tocan los tres casos de uso del permiso.
- **La presentación.** `DictationController` (`voice/`, `internal`) lleva el dictado en el `viewModelScope` del
  traductor: el permiso y sus diálogos, «Preparando…» en el acto, la espera de TalkBack, la escucha, los parciales sobre
  el borrador y el final, que deja en el campo o traduce según la opción. `TranslateViewModel` solo le pasa las
  intenciones y recoge sus resultados; la Route pide el permiso al sistema, manda `ScreenStarted` y `ScreenStopped`, y
  anuncia «Dictado terminado». `DictationBar` y `VoiceDialogs` son la barra de la hoja y los dos diálogos.
- **Ajustes.** La tarjeta «Voz» (ver «Ajustes») fija «Traducir al terminar de dictar», que el traductor lee al terminar
  cada dictado.

## La imagen

La entrada por imagen del traductor (007) usa la cámara y el selector de fotos del sistema y reconoce el texto en el
propio teléfono; la imagen no sale del dispositivo (P8, RNF-001) y no se pide ningún permiso (A-01).

- **Los puertos y el adaptador.** `TextRecognitionGateway` (`:core:model`) reconoce una `ImageRef` (el `content://`
  como texto, P1) y devuelve `AppResult<RecognizedText, RecognitionFailure>` (`CannotOpen` o `Unexpected`);
  `PhotoCaptureGateway` dice si hay app de cámara, crea el destino de una foto en la caché privada y lo descarta.
  `:core:ocr` los implementa (`MlKitTextRecognitionGateway` con `ImageLoader`, y `CacheCaptureGateway`) y los expone
  `ocrModule`. Las pruebas usan `FakeTextRecognitionGateway` y `FakePhotoCaptureGateway` (`:core:testing`); las
  instrumentadas los fijan con `PortOverrides.textRecognition` y `photoCapture`, y `FakeSystemDialogs` contesta la
  cámara y el selector sin abrirlos (D-13).
- **El dominio.** `ImageInputUseCases` agrupa `CheckImageInputUseCase` (la bandera `feature_image_input`),
  `CheckCameraUseCase`, `PrepareCaptureUseCase`, `DiscardCaptureUseCase`, `RecognizeImageUseCase` (plazo de 10 s,
  `recognizeTimeout` en el registro y un único `image_input_finished`, también `cancelled`) y
  `ObserveVoiceAutoTranslateUseCase`, la misma opción que la voz (A-03). `LineSelection` es la regla pura de la hoja de
  selección: las líneas con su marca y su texto, `composed` y `count`.
- **La presentación.** `ImageInputController` (`image/`, `internal`) lleva la máquina en el `viewModelScope` del
  traductor: «Imagen» abre la hoja de origen (`ImageSourceSheet`), «Tomar foto» pide el destino y manda `LaunchCamera`,
  «Elegir de la galería» manda `LaunchGallery`, la respuesta del sistema reconoce o vuelve a reposo, y el final abre la
  hoja de selección (`ImageTextSheet`: «Reconociendo…», las líneas con `MakiCheckbox` y campo editable, el contador y
  «Traducir», o el aviso con «Repetir foto» y «Elegir otra»). `TranslateViewModel` pone el texto elegido en el campo
  con la fuente imagen (`field_source`, que sustituye a `field_dictated`, 006 D-09 revisada) y, con «Traducir al
  terminar» activa y el motor listo, lo traduce. La Route lanza `TakePicture` y `PickVisualMedia` con
  `rememberImageLaunchers`, recuerda en `rememberSaveable` el `Uri` de la captura en vuelo (sobrevive a la muerte del
  proceso con la cámara abierta) y anuncia «n líneas reconocidas». `TranslateScreen` compone a lo sumo una hoja: la de
  origen, la de selección o la de escritura (D-04).
- **La foto temporal.** Vive en `cacheDir/ocr/` (fuera de las copias de seguridad, que solo incluyen `datastore/`),
  se barre al crear la siguiente y se borra al traducir, al cerrar la selección o al cancelar (RF-009). Nunca entra en
  la galería.

## El motor del avatar

- El contrato con Unity es la API v2 (`docs/android/api-android.md` del repositorio Rimaq): órdenes con
  `UnitySendMessage("SignAvatar", método, argumento)` y eventos JSON por `SignAvatarReceiver.onEvent(json)`.
- `core/signavatar/protocol/` codifica, interpreta y reduce sin tocar Unity: se prueba en la JVM. El gateway encola
  las órdenes hasta `ready`, convierte cada evento en `SignAvatarState` (continuo) y `SignAvatarEvent` (puntual), y
  registra un evento ilegible solo por su tipo.
- `requestStatus()` del gateway Unity es la única orden que sale sin esperar a `ready` (así «Reintentar» recupera un
  `ready` perdido con `status{ready:true}`); por eso el gateway descarta todo `NOT_READY` cuya orden sea `GetStatus`,
  también después de `ready`. Una funcionalidad que necesite ver ese error (la consola, 011) tendrá que cambiar este
  contrato.
- `UnityPlayerHolder` es el único `UnityPlayer` del proceso; `MainActivity` no se recrea ante cambios de configuración
  y lo destruye solo al terminar (`EngineHost.onDestroy(isFinishing)`).
- Las pantallas dibujan el avatar con `AvatarSurface()`; `:app` rellena `LocalAvatarSurface` con `UnityAvatarView`
  o con `SimulatedAvatarSurface`, que es también el valor por defecto para vistas previas y pruebas.
- El motor simulado reproduce la misma secuencia de eventos (análisis, inicio, un tramo por seña o letra, fin), los
  mismos códigos de error y una cola, con un vocabulario mínimo.
- El traductor (002) lee el motor con un reductor puro (`TranslationReducer`): `fromEngine` toma la foto inicial,
  `sync` sigue el estado continuo y `reduce` cada evento. El gateway Unity actualiza el estado **antes** de emitir el
  evento, el simulado al revés; el reductor funciona con los dos órdenes. Los errores se clasifican por `command`: solo
  las órdenes de reproducción avisan al usuario. `ENGINE_READY_TIMEOUT_MILLIS` (15 s) es el plazo de arranque que
  comparten el escenario y el traductor. «Repetir» reenvía la frase con `Play` porque el `Replay` de Unity repite solo
  los últimos tramos reproducidos (una palabra tocada, por ejemplo); ver [unity.md](unity.md).
- **Un único anfitrión del avatar** (003, D-01): `MainScaffold` compone `AvatarHost` una sola vez debajo de
  `MainNavHost`. El anfitrión mide `StageRoute` con el rectángulo que la sección activa publica con `AvatarSlot`
  (`:core:ui`; `AvatarFrameState` guarda los huecos vivos por orden de entrada: manda el último que entró aunque el saliente siga publicando, el dueño retira el suyo al salir y, si mandaba, vuelve el anterior vivo)
  y lo anima entre secciones con `MakiMotion.medium`, o lo sigue sin animar mientras la cabecera del catálogo se
  pliega (`animate = false`: aplica en su `layout` el rectángulo que la cabecera publica como `frameOverride`, en el
  mismo fotograma). Sin sección que publique (Ajustes) lo deja en `strokeThin`, nunca en 0 dp, para que la superficie de Unity
  siga viva. Pasar la superficie entre anfitriones de distinto tamaño la dejaba a medio pintar (002, A-18): por eso
  nadie más la compone. Las pantallas no conocen `:feature:stage`: el traductor recibe el hueco (`TranslateRoute(stage
  = …)`, un `AvatarSlot`) y el catálogo lo lleva dentro de su cabecera.
- **La superficie encima y los `Popup`** (003, D-02; revisa 002 D-18 y D-21): la `SurfaceView` de Unity va encima de
  la ventana con formato translúcido y el escenario pide `SetBackgroundTransparent`, así que detrás del avatar se ve
  el fondo de la sección y no hay fotogramas negros al cambiar de sección. Todo lo que debe verse o pulsarse sobre el
  avatar va en `Popup` no enfocables medidos con su contenido (un `Popup` recibe todos los toques de su rectángulo):
  el indicador y el error del escenario, los flotantes, el lápiz y los avisos del traductor, los avisos del catálogo y
  la insignia de entorno. La hoja de escritura es un `ComponentDialog` y queda encima de todos ellos. Ver
  [unity.md](unity.md).
- **La escena y la píldora** (012, D-07, D-09, D-12): cada sección publica con su `AvatarSlot`, junto con el
  rectángulo, la escena que va detrás del avatar (`MakiScene`: la forma turquesa del traductor, la tarjeta de la familia
  en la cabecera del catálogo, que se redondea hasta el círculo de la cara al plegarse), y `StageScreen` la pinta bajo la
  superficie transparente, así que ninguna sección pinta nada opaco en el hueco. `MainScaffold` no tiene barra
  inferior: `MakiDock` flota abajo y centrada; el `DockLayout` de `MainScaffold` la mide antes que el contenido
  (`SubcomposeLayout`) y provee `LocalDockInset`; las listas terminan con `sectionBottomPadding()`, la zona del
  traductor (escenario y sus `Popup`) termina encima de la píldora, y esta se oculta mientras el teclado de la búsqueda
  está abierto conservando su margen.
  Ver [diseno.md](diseno.md).
- **La cabecera del avatar en el catálogo** (003, RF-014 a RF-016, A-16, D-07): `AvatarHeader` es un contenedor con
  la vista actual como contenido y nada se superpone a ninguna fila. Expandida, el avatar ocupa a todo el ancho el
  40 % del alto del área (encuadre de torso) y la franja va debajo; compacta, solo queda la franja (`MakiSizes.avatarStrip`,
  que crece con la letra grande) con la cara en un círculo de `avatarBubble` a su inicio. La lista la pliega por
  desplazamiento anidado: subir la pliega antes de mover la lista, bajar con la lista en su principio la despliega, un
  lanzamiento no despliega y al soltar se pega al estado más cercano (`HeaderMetrics.settle`). Solo un dedo en
  pantalla, o el lanzamiento que le sigue, la mueve: los desplazamientos de TalkBack y de semántica también llegan por
  desplazamiento anidado y nunca se pegarían, así que con TalkBack se usa el botón. El ViewModel guarda el estado de la
  lista en DataStore (`AvatarHeaderState`, clave `avatar_header_expanded`) y muestra otro aparte: el detalle y un
  motor caído la fuerzan expandida sin escribirlo; reproducir la expande y buscar la compacta. Cada cambio pide su
  encuadre (`ApplyCatalogFramingUseCase`: torso o cara) antes de cualquier orden y sin tocar la preferencia del
  traductor; al salir del catálogo se restaura la guardada. El teclado no encoge el área en ninguna versión (edge to
  edge): las listas terminan con su relleno.
- **Disponibilidad del motor desde el arranque** (003, D-12 revisada): `GatewayEngineAvailabilityMonitor` implementa en
  `:app` el puerto `EngineAvailabilityMonitor` y Koin lo crea al arrancar (`createdAtStart`, en el scope de la app).
  Desde ese instante escucha el gateway (los eventos no se repiten a quien llega tarde, así que se suscribe dentro del
  propio constructor) y guarda un estado: `Loading` hasta el primero de: listo, un `Failed` antes de listo o
  `ENGINE_READY_TIMEOUT_MILLIS` contado desde el arranque; tras `Unavailable` vuelve a `Ready` si el motor llega a estar
  listo («Reintentar» del escenario) y, una vez listo, no vuelve atrás. Lo leen las pantallas que no son el escenario,
  hoy el catálogo (`ObserveEngineAvailabilityUseCase`), y por eso una sección abierta después de un fallo o del plazo lo
  ve en el acto. El escenario y el traductor siguen con su plazo propio al suscribirse (el escenario, además, lo
  reinicia con «Reintentar»). Una prueba instrumentada que sustituye el motor con `loadKoinModules` y abre el catálogo
  carga también un monitor nuevo sobre su fake (`CatalogEngineStatesTest`) y restaura `engineAvailabilityModule` al
  terminar: el de la app se creó al arrancar el proceso y sigue al simulado.
- **Sincronización del catálogo** (003, D-06 y D-10): `CatalogSyncStarter` (Koin, `createdAtStart`) lanza
  `SyncCatalogUseCase` en el ámbito de la app al arrancar, sin depender de ninguna pantalla: siembra Room desde
  `assets/catalog.json` si está vacío y, cuando el motor avisa listo con un `catalogVersion` distinto del guardado, le
  pide `GetCatalog` con un plazo de 10 s, espera a que no esté reproduciendo y reemplaza el catálogo entero en una
  transacción. Ante un plazo agotado, un fallo, un catálogo vacío o un error al escribir conserva el anterior y
  registra `catalog`/`sync`; el simulado contesta `NotReady` («motor sin catálogo incluido») y no registra nada. El
  archivo empaquetado lo trae `scripts/sync_catalog.py`, que comprueba que su versión está en el módulo Unity
  sincronizado (ver [unity.md](unity.md)).
- **La vía única de los ajustes del motor** (004, D-01 a D-04; revisa 002 D-04): `EngineSettingsStarter` (`:app`,
  `createdAtStart`) lanza en el ámbito de la app `SyncEngineSettingsUseCase` y `TrackEffectiveAvatarUseCase`, sin
  depender de ninguna pantalla, así que el motor recibe el avatar, el encuadre y la apariencia aunque el proceso se
  restaure en Ajustes. La vía tiene dos piezas, como el traductor y el catálogo: **el reductor**,
  `EngineSettingsReducer`, puro e `internal`, con `reduce(estado, entrada)` y todas las reglas (qué orden sale, qué se
  escribe, qué se registra y qué se avisa), probado con tablas en la JVM; y **el caso de uso**, que convierte en
  entradas tipadas de una sola cola las cinco preferencias que el motor aplica y no son la velocidad (`avatarId`,
  `framing`, `idleMotion`, `brightness` y `performanceMode`), los pasos de la vista previa, `gateway.state`, los
  eventos `AvatarChanged` y `Failed` y el vencimiento del plazo de `SetAvatar` (`AVATAR_CHANGE_TIMEOUT_MILLIS`), y
  ejecuta cada resultado en `dispatchers.main`: las órdenes en su orden y después escrituras, registros y avisos.
  Empieza a recoger `gateway.events` (`CoroutineStart.UNDISPATCHED`) antes de su primera orden, porque el simulado
  contesta dentro de la propia llamada. Con la primera lectura pide, en el orden de RF-009, `SetAvatar` (solo si hay
  uno guardado), `SetFraming`, `SetIdleMotion`, `SetBrightness` y `SetFrameRates`: si el motor aún carga, quedan en la
  cola del adaptador y salen una vez al pasar a listo; después, solo lo que cambia. Las respuestas a `SetAvatar` se
  atribuyen en orden de envío y a lo sumo una está en vuelo (D-02). El avatar nulo es el predeterminado del motor; si
  una versión del motor retira el guardado, la vía guarda nulo y emite `EngineSettingsNotice.AvatarRetired` (RF-003).
  Un rechazo del brillo, la vida en reposo o las tasas guarda el valor de fábrica y lo envía una vez, sin reintentar
  (D-03). La velocidad no entra: la sigue mandando el traductor (`SyncEnginePreferencesUseCase`), que ya no manda el
  encuadre.
- **El canal de la vista previa** (004, D-04): `AppearancePreviewChannel` es un `single` del dominio con un `Channel` y
  un solo consumidor, la vía. Mientras se arrastra un deslizador, `PreviewAppearanceUseCase` deja cada paso
  (`BrightnessStep`, `IdleIntensityStep`) solo si el motor está listo, y la vía lo envía si difiere de lo último
  enviado; al soltar, la pantalla guarda con `UpdateAppearanceUseCase` y, cuando la escritura termina, manda
  `Released(control)`: la vía descarta la vista previa y relee el guardado con `first()`. Así cada orden tiene un solo
  emisor. La Route manda `DraftAbandoned` al salir de la composición, el único caso en que el gesto termina sin aviso.
- **Orden de llegada de las órdenes retenidas** (004, D-17; revisa 003 D-12): una orden pedida mientras el adaptador
  aún tiene órdenes retenidas sale detrás de ellas, también si se pide desde un colector del paso a listo.
  `UnitySignAvatarGateway.send` entrega directamente solo con el motor listo y la cola vacía;
  `SimulatedSignAvatarGateway.whenReady`, igual. Los dos publican listo antes de vaciar la cola, así que el encuadre
  que el catálogo repite al ver listo sale el último, detrás del encuadre del arranque de la vía. Lo dice el KDoc de
  `SignAvatarGateway` y lo prueban `UnitySignAvatarGatewayTest` y `SimulatedSignAvatarGatewayTest`.
- **Avisos de la app** (004, D-11): `AppNotices` (`single`, un `Channel` con búfer: cada aviso se entrega una vez)
  recibe lo que emite la vía a través del starter; `AppNoticeHost`, en el contenido de `MainScaffold`, lo muestra en
  cualquier sección (la regla está en [diseno.md](diseno.md)).
- **El estado del motor gana brillo, vida en reposo y tasas** (004, D-13): solo el simulado los rellena, para que su
  superficie los muestre; con el motor real el efecto se certifica con capturas.

## Arranque

`MainActivity` mantiene el splash hasta que `LaunchViewModel` resuelve la puerta: activa la configuración remota
descargada en el arranque anterior, compara `min_version_code` con la versión instalada y lee si la introducción está
pendiente (010). `LaunchRoute` aplica
`MakiTheme` con el tema efectivo (preferencia guardada o modo del dispositivo) y muestra el contenido o la pantalla
de actualización obligatoria. La puerta lee también el fondo de escena guardado (004, D-06):
`holdsSplash = gate == Checking || (gate.composesContent && (sceneBackground == null || preference == null))` es la única
fuente de verdad, con la que `MainActivity` retiene el splash y `LaunchContent`, sin estado, no compone el contenido
hasta tenerlo; entonces provee `LocalSceneBackground`, así que la primera composición de cualquier sección ya ve el
color guardado. En paralelo se pide la configuración remota para el siguiente arranque, se aplica el consentimiento de
analítica (apagada hasta que el usuario acepte) y se registra `app_opened` una sola vez.

- **La introducción del primer arranque** (010, D-01 a D-05, D-10). `UserPreferencesRepository.onboarding` lee
  `onboarding_completed` como `Pending`, `Completed` o `Inherited` (`OnboardingStatus`): sin la clave, es heredada si el
  archivo tiene alguna clave de `USER_WRITTEN_KEYS` (las que solo escribe el usuario: tema, consentimiento, velocidad,
  encuadre, cabecera, avatar, fondo y «Traducir al terminar de dictar»; no el brillo, la vida en reposo ni el modo, que
  la vía del motor puede escribir sola al arrancar), y pendiente si no. `ResolveStartupUseCase` decide en este orden:
  `UpdateRequired`, `Onboarding` (pendiente) y `Ready` (con `Inherited`, escribe la marca una vez). Con `Onboarding`,
  `MainActivity` pasa `MainScaffold(firstRun = true)`, que arranca el gráfico en `FirstRunRoute` (destino raíz, fijado
  una vez con `remember`) y no compone la píldora mientras el destino es `FirstRunRoute` o `IntroductionRoute`; el
  escenario sigue debajo en `strokeThin` y el motor carga en paralelo (RNF-003). `OnboardingRoute(mode, onFinished)` de
  la puerta compone la pantalla en los dos modos (`FirstRun` con la página de analítica; `Review` sin ella); la página
  vive en `OnboardingViewModel`, no en `SavedStateHandle`, así que una recreación la conserva y la muerte del proceso
  empieza de cero (RF-007). `CompleteOnboardingUseCase` guarda el consentimiento y después la marca;
  `ApplyAnalyticsConsentUseCase` enciende la recogida al ver `Granted`, y nada se registra durante la introducción
  (`app_opened` espera al siguiente arranque, A-16). `finishOnboarding()` navega al traductor sacando `FirstRunRoute`
  de la pila. Las instrumentadas dan la introducción por completada antes de lanzar la Activity (`resetSettings()`,
  `launchApp` con las preferencias reales, o `FirstRunRule` en las clases con su propia regla); `OnboardingTest` usa
  `PortOverrides().onboardingPending()` con un fake pendiente. Un primer arranque limpio en el teléfono:
  `adb shell pm clear com.makisimi.app.dev`.

## Build

- **JDK**: 17 o superior, el que lance Gradle (`JAVA_HOME`, `org.gradle.java.home` del usuario o el JBR de Android
  Studio); Gradle compila a bytecode 17 sin toolchains de Kotlin ni de Java (D-11). Android Studio puede generar
  `gradle/gradle-daemon-jvm.properties` (criterio del demonio JVM con descarga por Foojay): está en `.gitignore` y no
  se versiona (certificación 001, H-01).
- **Plugins de convención** en `build-logic` (`makisimi.android.application|library|library.compose|feature`,
  `makisimi.jvm.library`, `makisimi.android.room`): SDKs, JVM 17, API explícita en librerías, flavors, R8 y, en las
  librerías con Room, KSP, el compilador y la exportación del esquema a `schemas/`. Un módulo solo declara `namespace`
  y dependencias.
- **Catálogo único** `gradle/libs.versions.toml`; `python tools/check_versions.py` falla ante una versión escrita en
  otro sitio.
- **Flavors** `engine` (`mock`, `unity`) × `environment` (`dev`, `qa`, `prod`): applicationId con sufijo `.dev` /
  `.qa`, `BuildConfig.ENGINE`, `ENVIRONMENT` y `REMOTE_CONFIG_MIN_FETCH_SECONDS`, `app_name`, color e insignia del
  ícono por entorno. `./gradlew makisimiVariants` lista las 12 variantes.
- **Sin el módulo Unity** las variantes `unity*` desaparecen y pedir una explica cómo traerlo
  (`python scripts/sync_unity.py <carpeta-de-exportación>`). **Sin `app/google-services.json`** no se aplican los
  plugins de Firebase y la app usa adaptadores nulos ([firebase.md](firebase.md)).
- **Verificación de dependencias** (P7): `gradle/verification-metadata.xml` guarda el SHA-256 de cada artefacto y
  Gradle rechaza cualquier dependencia que no coincida. Al cambiar una versión del catálogo o añadir una librería se
  regenera con el JSON de Firebase presente y el módulo Unity sincronizado, para que cubra todas las variantes:

  ```bash
  ./gradlew --write-verification-metadata sha256 :app:assembleMockDevDebug :app:assembleUnityDevDebug :app:assembleMockDevDebugAndroidTest :core:database:assembleDebugAndroidTest :core:ocr:assembleDebugAndroidTest test lint detekt
  ```

  Se revisa el diff del archivo (solo deben aparecer los artefactos nuevos) y se commitea junto con el cambio del catálogo.
- **Licencias de terceros al añadir una dependencia** (spec 005, RF-008, RNF-004, A-13 y A-21; plan 005, §3 y D-13).
  «Licencias» es una lista escrita a mano en `ThirdPartyNotices.kt`, y cada entrada cubre unos prefijos `grupo:artefacto`.
  Al añadir una dependencia de ejecución, o al subir una versión que traiga transitivas nuevas, se revisan una vez:
  1. Se listan los componentes de `mockProdReleaseRuntimeClasspath` y de `unityProdReleaseRuntimeClasspath` con
     `./gradlew :app:dependencies --configuration <la configuración>` (no la salida por defecto, que mezcla las de
     compilación y prueba) y se pasan las dos salidas a `specs/005-ajustes-y-acerca-de/evidencia/transitivas.py`, que
     busca cada coordenada en la caché de Gradle, saca la licencia de su POM (o de sus POM padres) y lista los
     `META-INF/NOTICE*` y `META-INF/LICENSE*` de su JAR o del `classes.jar` de su AAR.
  2. Un componente con el autor y la licencia de una entrada se apunta en sus prefijos; uno que no, recibe su entrada
     propia.
  3. Un aviso `NOTICE` se reproduce como primeros bloques del documento de su licencia, con un encabezado que nombra el
     componente, igual que la OFL lleva el aviso de Nunito.
  4. Una licencia distinta de Apache 2.0, de la OFL 1.1, de las condiciones de un proveedor o de las dos de A-22 (la
     BSD-3-Clause de Protocol Buffers y la MIT de Checker Framework, solo para sus coordenadas) para la funcionalidad:
     se vuelve a la spec con una aclaración nueva, porque `LegalDocumentId` solo prevé esas.

  Se cubren sin entrada propia (revisión de la 005, T127): `org.jetbrains.androidx.*` y `org.jetbrains.compose.*`, en
  «AndroidX y Jetpack Compose», porque son la versión multiplataforma de JetBrains del mismo código de AOSP, con la
  misma licencia Apache 2.0 y el aviso de copyright de The Android Open Source Project; y `org.jetbrains:annotations`,
  en «Kotlin», porque es de JetBrains, con Apache 2.0, y la trae la biblioteca estándar. Reciben entrada propia porque
  su autor no es el de ninguna entrada: Stately (Touchlab, la trae Koin), Okio (Square, la trae DataStore), Guava
  (Google, la traen Firebase y AndroidX), `javax.inject` (JSR-330, la trae Firebase) y las anotaciones de Java
  (JSR 305, Error Prone, J2ObjC y JSpecify). La misma revisión encontró dos licencias no previstas:
  `androidx.datastore:datastore-preferences-external-protobuf` (BSD-3-Clause, el Protocol Buffers que DataStore
  incluye) y `org.checkerframework:checker-qual` (MIT, la trae Guava). La aclaración A-22 les da entrada propia, cada
  una con su texto completo y su aviso de copyright.

## Comprobaciones

| Comando | Qué vigila |
|---------|------------|
| `./gradlew test` | Pruebas JVM de todos los módulos |
| `./gradlew lint detekt` | Lint de Android y análisis estático con formato |
| `./gradlew -p build-logic test` | Pruebas de build con TestKit: 12 variantes y guardia de Unity |
| `python .claude/skills/android-architecture/scripts/audit_modules.py .` | Fronteras entre módulos |
| `python .claude/skills/android-security/scripts/audit_security.py .` | Manifiesto, red, R8, registros |
| `python tools/check_design_tokens.py` | Literales visuales y formas de Compose fuera del sistema de diseño (P5) |
| `python tools/check_forbidden_imports.py` | `com.unity3d` fuera de `core/signavatar/`, `android.util.Log` fuera de `LogcatAppLogger` |
| `python tools/check_remote_config.py` | Claves y valores por defecto de Remote Config coherentes (P9) |
| `python tools/check_versions.py` | Versiones fuera del catálogo (P7) |
| `python tools/check_licenses.py` | Formato de los recursos legales: escapes, primeros caracteres, fecha legible igual a la ISO y la OFL de las pruebas igual a `NUNITO-OFL.txt` (005, D-04); y que cada librería de ejecución del catálogo de versiones empieza por un prefijo de `coveredCoordinates` en `ThirdPartyNotices.kt`, sin contar plugins, BOM ni las de compilar o probar (005, RNF-004) |
| `python scripts/export_privacy_policy.py` | Forma la página de la política con el correo de prod y escribe la referencia de las pruebas del teléfono; termina con 2 mientras el correo sea un marcador. Con `--publish`, al publicar un bundle de tienda, guarda `docs/privacidad/<fecha>.html` y rehace el índice (005, D-04); con `--markdown <archivo>`, escribe la versión vigente en Markdown para el gist donde se publica, `docs/privacidad/politica-de-privacidad.md` (005, A-26) |
| `python -m unittest discover -s tools/tests` | Pruebas de los scripts anteriores |
| `.githooks/commit-msg` (`python scripts/install_hooks.py`) | Conventional Commits (P10) |

## Añadir una funcionalidad

1. Especificación aprobada en `specs/NNN-nombre/` (spec, plan, tareas).
2. Tipos y puertos nuevos en `:core:model`; fakes en `:core:testing`.
3. Casos de uso y pruebas en `:feature:<x>:domain`.
4. Contrato MVI, ViewModel, Route, Screen, `strings.xml` y pruebas en `:feature:<x>:presentation`.
5. Adaptador en su `:core:*` con su módulo Koin; `:app` lo añade a `koinModules()` y registra la ruta.
6. `KoinGraphTest`, las comprobaciones de la tabla anterior y, si hay interfaz nueva, vistas previas y pruebas instrumentadas.

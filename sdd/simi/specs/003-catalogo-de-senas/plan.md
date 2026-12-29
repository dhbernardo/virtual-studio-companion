# Plan técnico 003: Catálogo de señas

> **Estado:** Aprobado
> **Enmienda:** 2026-10-20, A-16 y A-17 de la especificación: la ventana flotante pasa a ser una cabecera colapsable (D-07 y D-12 reescritas; §1 a §10 al día; «ventana» solo queda en §11 y en los «Descartado») y la app es solo vertical. Cuarta versión tras las tres auditorías del 2026-10-20 (E-01 a E-39, sección 11).
> **Especificación:** [spec.md](spec.md) · **Constitución:** `docs/constitution.md`
> **Prueba de viabilidad:** [spike/avatar-flotante.md](spike/avatar-flotante.md) (2026-10-19) ·
> **Revisiones tras las auditorías (2026-10-19):** primera ronda H-01 a H-17, segunda H-18 a H-30, tercera H-31 a H-45, cuarta H-46 a H-55, quinta H-56 a H-67, sexta H-68 a H-79 (sección 11)
> **Revisada tras la certificación del 2026-10-22** (quinta versión; decidido por delegación de David, con su aprobación del 2026-10-24): D-04 (la búsqueda sigue a la versión del catálogo y casa dentro de una sola entrada; `MakiDatabase` pasa a la versión 2, §6), D-08 (nota de `restoreState`), D-09 (salida del detalle de una seña retirada y «atrás» sin destinos que ya no existen) y D-12 (la disponibilidad del motor se cuenta desde el arranque de la app); §2 a §6, §8, §9 y §11 al día; aclaraciones A-20 a A-24 de la especificación; tareas T42 a T49
> **Revisada tras la segunda ronda de la certificación del 2026-10-22** (sexta versión; decidido por delegación de David, con su aprobación del 2026-10-24): D-04 (el guion bajo vale un espacio en la búsqueda; `MakiDatabase` pasa a la versión 3, §6; A-26), D-05 (cada seña se envía con la palabra que el motor signa, `EngineWord`; A-25), D-09 (la retirada de una seña se confirma con una lectura nueva; A-27); la duración del detalle se redondea la mitad hacia arriba desde su decimal (A-28); las palabras con guion bajo se muestran con espacio en la fila y en el detalle, como el título (A-29); §3 a §6, §8, §9 y §11 al día; tareas de la fase 8
> **Revisada tras la tercera ronda de la certificación del 2026-10-22** (séptima versión; decidido por delegación de David, con su aprobación del 2026-10-24): D-04 (el mínimo de 2 caracteres se cuenta en la consulta que se busca, A-30, y el evento de búsqueda de RF-013 solo se registra con una consulta que busca, A-33); el aviso sin resultados dice solo lo que sabe el catálogo (RF-006, A-31); `PackagedCatalogPlaybackTest` falla si dos señas comparten una palabra o un id (§8); las palabras con guion bajo que no activan su seña en el motor quedan como limitación conocida (A-32, §8); la salvedad histórica de P10 (H-20, §10); §3, §4, §5, §8, §9, §10 y §11 al día; tareas de la fase 9
> **Revisada tras la cuarta ronda de la certificación del 2026-10-22** (octava versión; decidido por delegación de David, con su aprobación del 2026-10-24): D-04 (el evento de búsqueda de RF-013 registra cada consulta asentada que busca, también la misma de antes cuando entre medias se asentó otra, A-34); §3, §4 y §11 al día; tareas de la fase 10
> **Revisada tras la certificación (2026-10-22, H-34)** (novena versión; hallazgo H-34 de la certificación del 2026-10-22, no el H-34 de la tercera ronda de las auditorías del 2026-10-19, «la ventana consume los toques», §11; decidido por delegación de David, con su aprobación del 2026-10-24): sin cambio de diseño ni de código (solo el comentario KDoc de `UnityBackBridge`), §2, §3, §4, §9, §10 y §11 describen todo lo que la 003 construyó en `:core:signavatar` (`UnityBackBridge`, `RefitOnResize`, `UnitySignAvatarGateway.refitFraming` y la firma de `UnityAvatarView`), `EngineBindings.kt` del flavor `unity` y lo que cambió en `docs/unity.md`, y qué lo prueba: ni `WindowUnityBackBridge` ni `UnityAvatarView` (el listener de reencuadre y el `checkNotNull`) tienen prueba automática, y se comprueban a mano con `unityDevDebug` en el moto g84 (§3, §4, §9); tarea T65

## 1. Resumen del enfoque

El catálogo vive en Room (`:core:database`, nuevo) detrás del puerto `SignCatalogRepository`: se siembra desde
`assets/catalog.json` (copiado del repositorio Unity por `scripts/sync_catalog.py`) y se reemplaza entero cuando el
motor avisa una versión distinta y entrega el catálogo. Dos módulos nuevos, `:feature:catalog:domain` (casos de uso
puros: listar, buscar con normalización, reproducir una seña o una categoría, seguir qué seña suena, conocer la
disponibilidad del motor, sincronizar, recordar la cabecera y su encuadre) y `:feature:catalog:presentation` (un
`CatalogViewModel` MVI con cuatro vistas: categorías, señas de una categoría, detalle y búsqueda, más la cabecera
colapsable del avatar, A-16). El avatar pasa a tener **un único anfitrión** en `:app`: cada sección publica el rectángulo
donde lo quiere (`AvatarSlot`, en `:core:ui`) y `AvatarHost`, compuesto bajo el gráfico de navegación, coloca el
escenario allí con una animación corta en los cambios de sección; la superficie de Unity vuelve **encima** de la
ventana con fondo transparente, así que lo que la sección pinte tras el rectángulo se ve; en el catálogo el avatar es la
cabecera de la lista y no se superpone a ninguna fila (A-16).
Todo lo que deba verse y pulsarse por encima de los píxeles del avatar va en un `Popup` **medido con su contenido** y
colocado respecto al hueco (un `Popup` recibe todos los toques de su rectángulo): los flotantes, el lápiz y los avisos del
traductor, y el indicador de carga y el error con «Reintentar» del escenario. «Usar en el traductor» y
«Traducir “texto”» navegan por `:app` a `TranslatorRoute(appendText, appendId)`, que abre la hoja con el texto.

## 2. Componentes existentes a reutilizar

| Componente existente | Ubicación | Para qué se usa aquí |
|----------------------|-----------|----------------------|
| `SignAvatarGateway` (`state: StateFlow`, `events`, `play`, `stop`, `setFraming`, `requestCatalog`, `setBackgroundTransparent`), `SignAvatarEvent` (`Started`, `SpanStarted`, `Completed`, `Stopped`, `Failed`, `CatalogReceived`), `TextSpan` (`start`, `end`), `SignAvatarError.command`, `SignCatalog`, `SignCategory`, `CatalogSign`, `Framing`, `ENGINE_READY_TIMEOUT_MILLIS` | `core/model/.../signavatar/` | Reproducir señas y categorías (RF-003, RF-008), disponibilidad del motor (RF-004), encuadre por tamaño (A-12), recibir el catálogo (RF-009); los modelos del catálogo son los que guarda Room |
| `CatalogChunkAssembler`, `SignAvatarEventJson.parseCatalog()` | `core/signavatar/protocol/` | El motor real ya entrega `CatalogReceived` entero aunque llegue en trozos (caso límite «varios trozos»; con 82 KB llegarán); el DTO del archivo empaquetado sigue el mismo contrato |
| `SimulatedSignAvatarGateway` (`catalogVersion = "mock"`, `GetCatalog` → `Failed(NotReady)`, eventos emitidos dentro de la propia llamada a `play`), `MockVocabulary` | `core/signavatar-mock/` | Las instrumentadas corren con el motor simulado: las señas del catálogo real se deletrean (cada letra un `span`), lo que basta para resaltar filas y contar «n de m» por rangos; su `NotReady` a `GetCatalog` es «motor sin catálogo incluido», no un error |
| `ObserveEngineStatusUseCase` (plazo y `Failed` antes de `ready`) y `EngineAvailability` de 002 (patrón) | `feature/stage/domain/`, `feature/translate/domain/` | `ObserveEngineAvailabilityUseCase` del catálogo repitió el patrón; desde la revisión de D-12 lee `EngineAvailabilityMonitor` |
| `UserPreferencesRepository` (`framing`) + `DataStoreUserPreferencesRepository`, `PreferenceCodecs` | `core/model/.../preferences/`, `core/datastore/` | Guardar el estado de la cabecera (RF-016, A-16) como una preferencia más; leer el encuadre guardado para restaurarlo al salir (A-12) |
| `AnalyticsTracker`, `AnalyticsEvent`, `AnalyticsEventMapper`, `FakeAnalyticsTracker.ALLOWED_PARAMETERS` | `core/model/.../analytics/`, `core/analytics/`, `core/testing/` | Eventos de RF-013 con identificadores, nunca texto |
| `AppLogger.error(component, operation)` | `core/model/`, `core/analytics/` | Error no fatal al fallar la sincronización (RF-010) sin contenido |
| `AppResult`, `DispatcherProvider`, `APP_SCOPE_QUALIFIER` | `core/common/`, `app/di/AppModule.kt` | Fallos de Room como valores (P6); búsqueda y base fuera del hilo principal; la sincronización vive en el ámbito de la app |
| `StageRoute`/`StageScreen`/`StageViewModel` (indicador de carga, error con «Reintentar»), `SetAvatarBackgroundUseCase` | `feature/stage/` | El escenario que coloca `AvatarHost`; su indicador y su error pasan a un `Popup`; el caso de uso del fondo pasa a pedir transparente |
| `TranslateRoute`, `TranslateViewModel` (`SavedStateHandle`, `composerOpen`, `field_text`, `changeText` con límite), `ComposerSheet`, `FloatingControls`, `MakiSnackbarHost` del traductor | `feature/translate/presentation/` | RF-012 y RF-006 añaden texto al borrador y abren la hoja; flotantes, lápiz y avisos se envuelven en un `Popup` |
| `UnityAvatarView`, `UnityPlayerHolder`, `UnitySignAvatarGateway` | `core/signavatar/` | Orden de la superficie (vuelve encima, como en 001); `UnityPlayerHolder` instala `UnityBackBridge` para que «Atrás» llegue a la app con el motor real (`5227dfc`); `UnityAvatarView` recibe el `SignAvatarGateway` y, al cambiar de tamaño, pide `UnitySignAvatarGateway.refitFraming()` con la cadencia de `RefitOnResize` (`024abca`, `4f90767`, §8) |
| `AvatarSurface`, `LocalAvatarSurface`, `SimulatedAvatarSurface` (pinta `state.background`, transparente desde D-02), `UiTestTags` | `core/ui/avatar/`, `core/ui/UiTestTags.kt` | `AvatarSlot` se añade al lado; el escenario sigue pintando `AvatarSurface` |
| `MakiTextField`, `MakiTag`, `MakiIconButton`, `MakiFloatingButton`, `MakiStateMessage`, `MakiLoadingIndicator`, `MakiSnackbarHost`, tokens de `MakiTheme` (`MakiSizes.strokeThin`, `touchTarget`) | `core/designsystem/` | Búsqueda, palabras de una seña, estado del motor (`MakiTag`, como `ENGINE_STATUS` en 002), botones de la franja de la cabecera, estados vacíos y de carga; tokens nuevos `MakiMotion`, `MakiSizes.avatarBubble` y `MakiSizes.avatarStrip` |
| `FakeSignAvatarGateway`, `FakeUserPreferencesRepository`, `FakeAnalyticsTracker`, `FakeAppLogger`, `MainDispatcherRule`, `TestDispatcherProvider` | `core/testing/` | Pruebas JVM del dominio y del ViewModel (se añade `FakeSignCatalogRepository`; `TestDispatcherProvider` admite dispatchers distintos para `main`, `io` y `default`) |
| `MainNavHost`, `Routes.kt`, `MainScaffold` (`navigateToSection` con `launchSingleTop`), `MakiSimiApplication.koinModules()`, `KoinGraphTest` | `app/` | Rutas del catálogo y del traductor con argumento, anfitrión del avatar, módulos Koin nuevos |
| `scripts/sync_unity.py` y `tools/tests/test_sync_unity.py` | `scripts/`, `tools/tests/` | Patrón del script `sync_catalog.py` y de su prueba; `sync_unity.py` avisa cuando el catálogo empaquetado no es el del módulo |
| Plugins `makisimi.android.library`, `makisimi.android.feature`, `makisimi.jvm.library`; pruebas TestKit `FlavorsBuildTest`, `UnityGuardBuildTest`, `TestKitProject` | `build-logic/convention/` | Los tres módulos nuevos; se añade `makisimi.android.room` con su prueba `RoomPluginBuildTest` |

## 3. Diseño

```text
gradle/libs.versions.toml                                   (modificado) [versions] room, ksp (constitución §3), androidxTestRunner; [libraries] room-runtime, room-compiler, room-testing, room-gradlePlugin, ksp-gradlePlugin, androidx-test-runner; [plugins] ksp, room, makisimi-android-room
gradle/verification-metadata.xml                            (regenerado) artefactos de Room, KSP y de la prueba instrumentada de :core:database (D-11)
settings.gradle.kts                                         (modificado) :core:database, :feature:catalog:domain, :feature:catalog:presentation
build-logic/convention/build.gradle.kts                     (modificado) plugins de KSP y de Room en el classpath; registro de makisimi.android.room
build-logic/convention/src/main/kotlin/
├── AndroidRoomConventionPlugin.kt                           (nuevo) aplica com.google.devtools.ksp y androidx.room, room { schemaDirectory("$projectDir/schemas") }, implementation(room-runtime), ksp(room-compiler), androidTestImplementation(room-testing)
└── AndroidLibraryConventionPlugin.kt                        (modificado) testInstrumentationRunner AndroidJUnitRunner (D-11)
build-logic/convention/src/test/kotlin/.../RoomPluginBuildTest.kt (nuevo) TestKit: el plugin aplica KSP y Room y genera el esquema; plantilla de librería en src/test/resources/testkit/
docs/arquitectura.md                                         (modificado) módulos nuevos, anfitrión único; el comando de verification-metadata.xml incluye :core:database:assembleDebugAndroidTest
docs/unity.md                                                (modificado) la superficie vuelve encima; el escenario pide fondo transparente (7ce3f84), y Unity pinta la cara sin negro en el rectángulo de 56 dp de la cabecera compacta (32c26d2); el reencuadre al cambiar de tamaño (refitFraming, 024abca; su cadencia de 100 ms y 300 ms, RefitOnResize, 4f90767); la sección «El catálogo de señas» (el catálogo dentro del motor y sync_catalog.py), la fila de «Atrás» con el motor real (UnityBackBridge) y el seguimiento de la orientación (40f2271; desde A-17, nada que cambiar en la exportación, ba32758)
scripts/sync_catalog.py                                     (nuevo) copia docs/android/catalog.json del repo Unity a core/database/src/main/assets/ y falla si «"version":"<v>"» con «"apiVersion"» cerca no aparece en el módulo sincronizado (RF-011, A-03, D-10)
scripts/sync_unity.py                                       (modificado) tras sincronizar avisa si el catálogo empaquetado no es el del módulo («ejecuta sync_catalog.py»)
tools/tests/test_sync_catalog.py, test_sync_unity.py        (nuevo / modificado)
core/common/src/main/kotlin/com/makisimi/core/common/text/SearchNormalizer.kt (nuevo) normalize (minúsculas, sin tilde ni diéresis, conserva ñ) y sortKey (ñ tras n) (D-04); desde la revisión de D-04, searchText(entries) y ENTRY_SEPARATOR, y desde la segunda ronda de la certificación (A-26), searchQuery(query) y el guion bajo como espacio en las dos; src/test/.../SearchNormalizerTest.kt (nuevo)
core/model/src/main/kotlin/com/makisimi/core/model/
├── catalog/SignCatalogRepository.kt                         (nuevo) puerto (§5)
├── catalog/CatalogTypes.kt                                  (nuevo) CategorySummary, SignDetail, SignHit, PlayOrigin, CatalogWriteFailure
├── preferences/AvatarHeaderState.kt                         (nuevo) AvatarHeaderState { Expanded, Compact } y su encuadre (A-12, A-16); sustituye a AvatarWindowPlacement, que se retira
├── preferences/UserPreferencesRepository.kt                 (modificado) avatarHeader, setAvatarHeader
├── analytics/AnalyticsEvent.kt                              (modificado) SignPlayed, CategoryPlayed, CatalogSearched
├── signavatar/EngineTimeouts.kt                             (modificado) CATALOG_TIMEOUT_MILLIS (D-06)
└── signavatar/EngineAvailability.kt                         (nuevo en la revisión de D-12) EngineAvailability { Loading, Ready, Unavailable } y el puerto EngineAvailabilityMonitor; sustituye a CatalogEngineAvailability
core/model/src/test/.../AvatarHeaderStateTest.kt             (nuevo) encuadre por estado, valor por defecto
core/database/                                               (nuevo módulo: makisimi.android.library + makisimi.android.room; sin reglas de R8 propias, Room trae las suyas)
├── build.gradle.kts                                         (implementation: :core:model, :core:common, kotlinx-serialization-json, koin-android; androidTestImplementation: androidx.test.runner, androidx.test.ext.junit, kotlinx-coroutines-test, :core:testing)
├── schemas/com.makisimi.core.database.MakiDatabase/1.json, 2.json, 3.json (2.json desde la revisión de D-04 y 3.json desde la del guion bajo, A-26; §6)
├── src/main/assets/catalog.json                             (copiado por sync_catalog.py; se versiona)
├── src/main/kotlin/com/makisimi/core/database/
│   ├── MakiDatabase.kt                                      RoomDatabase (versión 2 desde la revisión de D-04 y 3 desde la del guion bajo, A-26, exportSchema; MIGRATION_1_2 y MIGRATION_2_3, que comparten CatalogRebuildMigration, §6): CategoryEntity, SignEntity, CatalogMetaEntity
│   ├── CatalogDao.kt                                        consultas (LIKE con ESCAPE para %, _ y la propia barra); replaceAll en @Transaction
│   ├── CatalogEntities.kt                                   entidades y mapeadores a los modelos de :core:model
│   ├── CatalogJson.kt                                       DTO @Serializable del archivo empaquetado (Json { ignoreUnknownKeys = true }) y su mapeo a SignCatalog (D-03)
│   ├── BundledCatalog.kt                                    lee assets/catalog.json con DispatcherProvider.io
│   ├── RoomSignCatalogRepository.kt                         internal, implementa SignCatalogRepository; normaliza y escapa la consulta (desde A-26, SearchNormalizer.searchQuery); captura SQLiteException (consultas) e IOException (archivo), relanza CancellationException, registra con AppLogger y devuelve vacío o version nula (P6)
│   └── DatabaseModule.kt                                    databaseModule: MakiDatabase, CatalogDao, SignCatalogRepository
├── src/test/.../CatalogJsonTest.kt                          (nuevo) JVM: el archivo real se parsea a 20 categorías y 859 señas con su versión; ignora «signs» de la raíz; CatalogEntitiesTest.kt (nuevo en la revisión de D-04) la columna normalized no cruza entradas; InMemoryCatalogDao.kt y RoomSignCatalogRepositorySearchTest.kt (nuevos en la segunda ronda de la certificación, A-26) la búsqueda del adaptador en la JVM sobre el catálogo empaquetado, con un DAO que responde como LIKE … ESCAPE
└── src/androidTest/.../RoomSignCatalogRepositoryTest.kt     (nuevo) base en memoria: siembra, listas y orden con ñ, búsqueda con y sin tildes y con «_», reemplazo, versión (D-11); MakiDatabaseMigrationTest.kt (nuevo en la revisión de D-04) la migración de 1 a 2 y, desde A-26, la de 2 a 3 con MigrationTestHelper
core/datastore/src/main/.../DataStoreUserPreferencesRepository.kt, PreferenceCodecs.kt (modificado) avatar_header_expanded (las claves avatar_window_* se retiran en T40); src/test/.../DataStoreUserPreferencesRepositoryTest.kt (nuevo) el estado sobrevive al reabrir el archivo
core/datastore/src/test/.../PreferenceCodecsTest.kt          (modificado)
core/analytics/src/main/.../AnalyticsEventMapper.kt          (modificado) sign_played, category_played, catalog_searched
core/analytics/src/test/.../AnalyticsEventMapperTest.kt      (modificado)
core/testing/src/main/.../FakeSignCatalogRepository.kt       (nuevo; desde la revisión de D-04 busca con SearchNormalizer.searchText y, desde A-26, con searchQuery); FakeEngineAvailabilityMonitor.kt (nuevo en la revisión de D-12); FakeUserPreferencesRepository.kt (modificado: avatarHeader); FakeAnalyticsTracker.kt (modificado: when exhaustivo y ALLOWED_PARAMETERS con sign_id, category_id, origin, query_length); TestDispatcherProvider.kt (modificado: constructor con main, io y default distintos)
core/designsystem/src/main/.../theme/Tokens.kt, MakiTheme.kt (modificado) MakiMotion(short, medium) en milisegundos; MakiSizes.avatarBubble (56 dp) y MakiSizes.avatarStrip (64 dp, la franja de la cabecera) (D-01, D-07)
core/ui/src/main/kotlin/com/makisimi/core/ui/avatar/
├── AvatarFrame.kt                                           (nuevo) AvatarFrameState (frame: MutableState<AvatarFrame?> con el dueño que lo publica, animate: MutableState<Boolean>), LocalAvatarFrameState con valor inerte por defecto, AvatarSlot(modifier, animate) sin semántica (D-01; el consumeTouches de la ventana se retira en T40; frameOverride para que la cabecera publique el rectángulo del gesto)
└── SimulatedAvatarSurface.kt                                (modificado) sin altura mínima: el anfitrión fija el tamaño (cara compacta y rectángulo mínimo)
core/ui/src/main/kotlin/com/makisimi/core/ui/UiTestTags.kt  (modificado) AVATAR_SLOT
core/signavatar/src/main/.../UnityAvatarView.kt              (modificado; 7ce3f84, 024abca y 4f90767) setZOrderOnTop(true), formato translúcido (D-02); recibe gateway: SignAvatarGateway (firma pública UnityAvatarView(holder, gateway, modifier), 024abca) y falla en el acto con checkNotNull si no es UnitySignAvatarGateway (4f90767); al cambiar de tamaño pide refitFraming() con la cadencia de RefitOnResize (RF-014 y RF-016, A-12, §8). Prueba: ninguna automática (las instrumentadas corren con el flavor mock, que no incluye :core:signavatar); RefitOnResizeTest y UnitySignAvatarGatewayTest prueban la cadencia y el reenvío, no el listener de layout que llama a RefitOnResize.onLayout, el checkNotNull ni setZOrderOnTop; se comprueba a mano con unityDevDebug en el moto g84 (evidencia.md: el reencuadre en la segunda revisión de la fase 6, fase6-11 a fase6-15; la superficie encima, en la fase 1; §9)
core/signavatar/src/main/.../UnityBackBridge.kt              (nuevo, 5227dfc) callback de «Atrás» con PRIORITY_OVERLAY por Activity, que instala UnityPlayerHolder.create y retira onDestroy: el reproductor de Unity registra el suyo con prioridad 1 y, con el motor real, ni el BackHandler del catálogo ni el teclado recibían «Atrás» (hallado en la T30 con el motor real en el moto g84, al volver de Familia a las categorías y al cerrar el teclado; evidencia.md, «Problemas encontrados y corregidos» de la fase 5); cierra el teclado si está abierto o delega en onBackPressed, y así vuelven «atrás» entre las vistas del catálogo (BackHandler → BackClicked, D-09; la vuelta del detalle a la lista de RF-016) y el cierre del teclado con «Atrás» (RF-015, caso límite «teclado de búsqueda»); solo en API 33 y superiores, donde existe ese despachador; por debajo (minSdk 26) el puente no hace nada y «Atrás» con el motor real no está comprobado: la vista del reproductor tiene el foco y recibe la tecla en onKeyDown/onKeyUp (UnityPlayer.injectEvent), y el motor real solo ha corrido en el moto g84 (Android 15; unityLibrary solo trae arm64-v8a). Prueba: UnityPlayerHolderTest con FakeUnityBackBridge, que solo comprueba que el holder instala y retira el puente; WindowUnityBackBridge (el callback con PRIORITY_OVERLAY, el cierre del teclado y onBackPressed) no tiene prueba automática, porque las instrumentadas corren con el flavor mock, y se comprueba a mano con unityDevDebug en el moto g84 (evidencia.md: en la T30, de Familia a las categorías y el cierre del teclado abierto; en la revisión de H-34, la vuelta del detalle a la lista; §9)
core/signavatar/src/main/.../RefitOnResize.kt                (nuevo, 4f90767) reencuadra en el acto, como mucho cada 100 ms y otra vez 300 ms tras el último cambio de tamaño. Prueba: RefitOnResizeTest
core/signavatar/src/main/.../UnityPlayerHolder.kt            (modificado, 5227dfc) recibe backBridges: UnityBackBridgeFactory (por defecto WindowUnityBackBridgeFactory), instala un UnityBackBridge por Activity en create, retirando el de la Activity anterior, y lo retira en onDestroy aunque el reproductor siga vivo
core/signavatar/src/main/.../UnityEngineModule.kt            (modificado, 5227dfc) registra single<UnityBackBridgeFactory> { WindowUnityBackBridgeFactory } y lo pasa a UnityPlayerHolder(factory, backBridges); no instala nada
core/signavatar/src/main/.../UnitySignAvatarGateway.kt       (modificado, 024abca) refitFraming reenvía el último encuadre pedido. Prueba: UnitySignAvatarGatewayTest
core/signavatar/src/test/.../UnityPlayerHolderTest.kt        (modificado, 5227dfc) JVM: el holder instala y retira un puente de «Atrás» por Activity, con FakeUnityBackBridge.kt (nuevo, 5227dfc) en lugar de WindowUnityBackBridge; UnitySignAvatarGatewayTest.kt (modificado, 024abca) refitFraming con y sin motor listo y sin encuadre pedido; RefitOnResizeTest.kt (nuevo, 4f90767) la cadencia del reencuadre con reloj y programación inyectados
feature/stage/domain/.../SetAvatarBackgroundUseCase.kt + test (modificado) pide fondo transparente, sin argumento (D-02)
feature/stage/presentation/.../StageScreen.kt, StageContract.kt, StageViewModel.kt + StageViewModelTest.kt (modificado) sin velo (001 A-13); raíz transparente y sin pointer input, con testTag y la región viva de estado; solo al cargar o fallar, un Popup no enfocable medido con su contenido (indicador, o tarjeta de error con «Reintentar») centrado en el rectángulo; con un rectángulo menor que la tarjeta (cara compacta) no se muestra indicador (D-01); BackgroundChanged(hex) → BackgroundRequested
feature/translate/presentation/src/main/.../
├── TranslateScreen.kt                                       (modificado) tres Popup medidos con su contenido y colocados respecto al hueco con un PopupPositionProvider acotado a la ventana (desde 012, solo a lo ancho y por arriba; controles en CenterStart, lápiz en BottomEnd, MakiSnackbarHost en BottomCenter), siempre compuestos; el anfitrión de avisos conserva la condición de hoja cerrada; parámetro inPopup (falso en vistas previas) (D-02)
├── components/FloatingControls.kt                           (modificado) partido en PlaybackControlsColumn y ComposeButton, sin fillMaxSize: son el contenido de los dos Popup
├── TranslateRoute.kt                                        (modificado) appendText y appendId → intent TextAppended una vez por appendId
└── TranslateContract.kt, TranslateViewModel.kt              (modificado) TranslateUiIntent.TextAppended(text, id): añade con espacio pasando por TextLimiter (aviso Trimmed si recorta), abre la hoja, no traduce; último id consumido en SavedStateHandle (RF-012, RF-006; 002 A-20 en el commit que lo implemente)
feature/translate/presentation/src/test/.../TranslateViewModelTest.kt (modificado)
feature/catalog/domain/                                      (nuevo módulo, makisimi.jvm.library)
└── src/main/kotlin/com/makisimi/feature/catalog/domain/
    ├── ObserveCategoriesUseCase.kt, ObserveCategorySignsUseCase.kt, ObserveSignUseCase.kt
    ├── SearchSignsUseCase.kt                                 menos de 2 caracteres → Idle (desde la tercera ronda de la certificación, contados en SearchNormalizer.searchQuery, A-30; la regla es SearchSignsUseCase.searches, que también usa la analítica, A-33); agrupa SignHit por categoría en orden oficial (sin debounce, D-04); cada grupo conserva el orden del repositorio, por glosa
    ├── ObserveCatalogVersionUseCase.kt                       Flow<String?>: carga hasta que el catálogo tiene versión (RF-001, P4)
    ├── ObserveEngineAvailabilityUseCase.kt                   expone EngineAvailabilityMonitor (RF-004, D-12 revisada; CatalogEngineAvailability.kt se borra)
    ├── PrepareSignPlaybackUseCase.kt, PrepareCategoryPlaybackUseCase.kt   puros: la palabra de EngineWord, o el texto de esas palabras y CategoryQueue con rangos → PlaybackIntent (null sin palabras) (D-05; hasta la segunda ronda de la certificación, la primera palabra tal cual)
    ├── EngineWord.kt                                         interno, desde la segunda ronda de la certificación (A-25): la palabra que el motor signa como la seña, la primera que no parte y con la tilde con la que la signa (copia de SpanishLemmatizer y SignTextParser de Rimaq)
    ├── PlayTextUseCase.kt                                    envía el texto preparado al motor; NotReady si no está listo (se llama después de publicar el intent)
    ├── CatalogPlaybackReducer.kt                             eventos started/span/completed/stopped/error(Play) → CatalogPlayback (qué seña suena por rango, «n de m»)
    ├── ObserveCatalogPlaybackUseCase.kt, StopPlaybackUseCase.kt
    ├── ApplyCatalogFramingUseCase.kt                         encuadre pedido → setFraming; sin encuadre → el guardado (A-12); el ViewModel le pasa el del estado de la cabecera (expandida torso, compacta cara; A-16)
    ├── SyncCatalogUseCase.kt                                 siembra, compara versiones al quedar listo, pide con plazo (órdenes en dispatchers.main), espera al reposo del motor y aplica; error no fatal (RF-009, RF-010, D-06)
    ├── ObserveAvatarHeaderUseCase.kt, SetAvatarHeaderUseCase.kt
    ├── TrackCatalogUseCase.kt, CatalogUseCases.kt, CatalogDomainModule.kt
└── src/test/...                                              una clase por caso de uso y por reductor (§9); PackagedCatalogPlaybackTest.kt (nuevo en la segunda ronda de la certificación) recorre el catálogo empaquetado con las reglas del motor (A-25) y, desde la tercera, comprueba que ninguna palabra ni id lo comparten dos señas (el índice del motor se queda con la última, SignLibrary.Register)
feature/catalog/presentation/                                (nuevo módulo, makisimi.android.feature)
└── src/main/kotlin/com/makisimi/feature/catalog/presentation/
    ├── CatalogContract.kt                                    CatalogUiState (view, loading, categorías, señas, detalle, búsqueda, reproducción, cabecera, motor), CatalogUiIntent (con Entered y Left), CatalogUiEffect
    ├── CatalogViewModel.kt                                   onIntent única entrada; vista y consulta en SavedStateHandle; búsqueda con mapLatest; CatalogSearched tras asentarse la consulta y solo si SearchSignsUseCase.searches (A-33), con los repetidos quitados antes de filtrar, así que la misma búsqueda vuelve a contar tras otra consulta asentada (A-34); publica el intent de reproducción antes de la orden y pliega los eventos con el reductor
    ├── SignCatalogRoute.kt                                   koinViewModel; BackHandler → BackClicked; observador de ciclo de vida → Entered/Left; onUseInTranslator(text) hacia :app (el nombre evita chocar con la ruta CatalogRoute de :app)
    ├── CatalogScreen.kt                                      pública y sin estado; columna con búsqueda y, debajo, AvatarHeader como cabecera de la vista actual (desplazamiento anidado)
    ├── CatalogUiMapping.kt                                   CategorySummary → CategoryUi; CatalogSign → SignRowUi (título = glosa con «_» → espacio y, desde la segunda ronda de la certificación (A-29), también las palabras de la fila y del detalle; hasta tres palabras y «+n», canPlay); oneDecimal, la duración con coma decimal y, desde la segunda ronda de la certificación (A-28), redondeada la mitad hacia arriba desde el decimal que trae el catálogo
    ├── HeaderMetrics.kt                                      función pura, tamaños en píxeles desde los tokens: alto del avatar expandido (40 % del área), rectángulo del avatar para cada progreso (del ancho completo al círculo de la cara) y estado más cercano al soltar (D-07)
    ├── components/CategoryList.kt, SignList.kt, SignRow.kt, SignDetail.kt, SearchBar.kt, SearchResults.kt (las listas reciben el NestedScrollConnection de la cabecera y relleno inferior de WindowInsets.ime), EngineStatusTag.kt (dentro de la franja)
    ├── components/AvatarHeader.kt                            cabecera con dos estados: expandida (AvatarSlot a todo el ancho con el 40 % del alto, encuadre de torso) y compacta (la cara en un círculo de MakiSizes.avatarBubble dentro de la franja); la franja, debajo del avatar o como toda la cabecera, lleva el estado del motor o la seña en curso, «n de m» (PlaybackProgressLabel), «Detener» y el botón de plegar; NestedScrollConnection que consume el desplazamiento de la lista para plegar y desplegar, publica animate = false mientras sigue el gesto o anima su pliegue y al soltar se pega al estado más cercano (RF-014 a RF-016)
    ├── CatalogTestTags.kt, CatalogModule.kt, res/values/strings.xml
    └── src/test/...CatalogViewModelTest.kt, CatalogUiMappingTest.kt, HeaderMetricsTest.kt
app/src/main/kotlin/com/makisimi/app/
├── navigation/Routes.kt                                     (modificado) TranslatorRoute(appendText: String? = null, appendId: Long? = null) data class serializable
├── navigation/MainNavHost.kt                                (modificado) CatalogRoute → SignCatalogRoute(onUseInTranslator), que navega a TranslatorRoute(appendText, appendId) con navigateToTranslator (las opciones de navigateToSection sin restoreState, D-08); TranslatorRoute lee appendText y appendId; hueco del traductor = AvatarSlot
├── ui/MainScaffold.kt                                       (modificado) provee LocalAvatarFrameState; AvatarHost compuesto antes del NavHost (debajo); EnvironmentBadge en un Popup no enfocable, compuesto solo fuera de producción, para seguir visible sobre el avatar (001 RF-011)
├── ui/AvatarHost.kt                                         (nuevo; modificado en T35, E-22) coloca StageRoute, con clipToBounds, en el rectángulo publicado: Animatable<Rect> con animateTo con MakiMotion.medium cuando animate es verdadero; con animate = false aplica en su layout el rectángulo publicado sin esperar a la corrutina del Animatable y lo sincroniza con snapTo para que la siguiente animación no arranque de un valor viejo; rectángulo de MakiSizes.strokeThin en una esquina cuando ninguna sección publica (D-01)
├── catalog/CatalogSyncStarter.kt                            (nuevo) single(createdAtStart) que lanza SyncCatalogUseCase() en el ámbito de la app
├── engine/GatewayEngineAvailabilityMonitor.kt               (nuevo en la revisión de D-12) internal, implementa EngineAvailabilityMonitor sobre gateway.events y state desde su constructor
├── MakiSimiApplication.kt, di/AppModule.kt                  (modificado) databaseModule, catalogDomainModule, catalogModule, CatalogSyncStarter; desde la revisión de D-12, engineAvailabilityModule (createdAtStart)
app/src/unity/kotlin/com/makisimi/app/engine/EngineBindings.kt (modificado, 024abca) avatarSurface pasa koinInject<SignAvatarGateway>() a UnityAvatarView (solo el flavor unity)
app/src/test/.../KoinGraphTest.kt                            (modificado); engine/GatewayEngineAvailabilityMonitorTest.kt (nuevo en la revisión de D-12)
app/src/androidTest/.../CatalogScreenTest.kt, CatalogFlowTest.kt, CatalogEngineStatesTest.kt, AvatarHeaderTest.kt, TranslatorAppendTest.kt, StageErrorPopupTest.kt (nuevo; los dos de estados del motor cargan FakeSignAvatarGateway con loadKoinModules antes de lanzar la Activity); StageScreenTest.kt, MainActivityMockTest.kt (modificado: sin velo, el indicador desaparece, insignia en su Popup); TranslateScreenTest.kt, TranslatorControlsTest.kt, TranslatorFlowTest.kt (modificado: flotantes en Popup, buscados en cualquier ventana y medidos como su contenido)
specs/002-traductor/plan.md                                  (modificado) D-18 y D-21 con la nota «revisada por 003 D-01/D-02»; specs/002-traductor/spec.md A-20 (entrada por argumento) en el commit que la implemente
```

**Cómo se relacionan.** `MainScaffold` pinta primero `AvatarHost` y después `MainNavHost`. Cada sección que quiere el
avatar coloca un `AvatarSlot` (un `Box` transparente sin semántica que publica sus límites en `AvatarFrameState`);
`AvatarHost` lee ese rectángulo y mide `StageRoute` con él (animado solo en los cambios de sección; dentro del
catálogo la cabecera anima ella misma sus cambios de estado y el anfitrión la sigue sin animar, D-07). Los píxeles del
avatar van en la superficie de Unity, encima de la ventana y con fondo transparente: por el rectángulo se ve el avatar
y, detrás, lo que la sección pinte. Como el anfitrión está debajo de la sección, los toques y la accesibilidad de la
sección no cambian. En el catálogo el avatar es la cabecera de la lista (A-16): el `AvatarSlot` ocupa el área del
avatar expandido o el círculo de la cara de la franja compacta, la franja de controles va debajo y la lista empieza
donde acaba la cabecera, así que nada de la sección se superpone al avatar y el catálogo no necesita `Popup` propios
(solo el anfitrión de avisos, que mide cero sin aviso). Ninguna sección pinta fondo opaco dentro de su hueco (el fondo
lo pone el `Scaffold`), porque en el flavor `mock` el avatar simulado se dibuja detrás de la sección. Lo que deba verse
y pulsarse por encima de los píxeles del avatar va en `Popup` no enfocables **medidos con su contenido** y colocados
respecto al rectángulo con un `PopupPositionProvider` (un `Popup` recibe todos los toques de su rectángulo, así que
nunca se mide con el hueco entero): la columna de flotantes, el lápiz y el anfitrión de avisos del traductor, y el
indicador de carga o la tarjeta de error con «Reintentar» del escenario, solo mientras duran. La raíz de `StageScreen`
queda transparente y sin `pointerInput`, con su `testTag` y su región viva: en el traductor y en la cabecera expandida
del catálogo nada la tapa, así que es ella la que anuncia el estado del motor y la franja lo repite como texto; en la
cabecera compacta la cara tapa el escenario y es `EngineStatusTag`, en la franja, la región viva del motivo (revisión de
la fase 6), también cuando el motivo cambia con la cara tapándolo aunque el mismo cambio expanda la cabecera (el motor
cae con la cabecera compacta: el escenario vuelve a la vista sin anunciarse; segunda revisión de la fase 6). El título de la seña en curso y «n de m» son una región viva de la franja en los dos estados (RNF-005). La insignia de entorno va en otro `Popup` medido con su contenido. El catálogo publica como rectángulo
el área del avatar de la cabecera expandida o el círculo de la cara compacta; el traductor, su hueco de siempre; cuando
ninguna sección publica (Ajustes), `AvatarHost` deja un rectángulo de `MakiSizes.strokeThin` en una esquina para que
la superficie siga viva.

`CatalogViewModel` combina `ObserveCategoriesUseCase`/`ObserveCategorySignsUseCase`/`ObserveSignUseCase`,
`SearchSignsUseCase` (con `mapLatest` sobre la consulta y la versión del catálogo: cada cambio cancela la consulta
anterior y un catálogo nuevo repite la búsqueda abierta; mínimo de 2 caracteres), `ObserveEngineAvailabilityUseCase`
(el estado de `EngineAvailabilityMonitor`, contado desde el arranque de la app; D-12 revisada), `ObserveCatalogPlaybackUseCase` (recibe el intent de reproducción,
que el ViewModel publica **antes** de enviar la orden porque el motor simulado responde dentro de la misma llamada, y
reduce los eventos del motor en «qué seña suena» y «n de m»), `ObserveAvatarHeaderUseCase` y
`ObserveCatalogVersionUseCase` (carga hasta la siembra). Sus intents disparan `PrepareSignPlaybackUseCase` y
`PrepareCategoryPlaybackUseCase` (puros, devuelven el intent) y, tras publicarlo, `PlayTextUseCase`; además
`StopPlaybackUseCase`, `SetAvatarHeaderUseCase`, `ApplyCatalogFramingUseCase` (en `Entered`, en cada cambio de estado
de la cabecera, lo inicie un intent o el `HeaderSettled` del gesto, y en `Left`, con `viewModelScope`) y
`TrackCatalogUseCase`. El ViewModel es el dueño del estado de la
cabecera: `HeaderToggled` y `HeaderSettled(expanded, request)` lo cambian, `PlaySignClicked`/`PlayAllClicked` la expanden
antes de reproducir, `SearchFocused` la compacta, abrir un detalle la expande y `BackClicked` desde el detalle recupera
el estado que tenía la lista (D-07). `SyncCatalogUseCase` no depende de ninguna pantalla: `CatalogSyncStarter` (en
`:app`) lo lanza en el ámbito de la app al arrancar, y es la única vía de siembra.

## 4. Trazabilidad

| Requisito | Componentes que lo implementan | Prueba que lo demuestra |
|-----------|--------------------------------|-------------------------|
| RF-001 | `SyncCatalogUseCase` (siembra al arrancar), `RoomSignCatalogRepository.observeCategories` en orden oficial, `ObserveCategoriesUseCase`, `ObserveCatalogVersionUseCase` → `CatalogUiState.loading` mientras la versión es nula, `CategoryList` | `RoomSignCatalogRepositoryTest`: «una base vacía se siembra con el catálogo empaquetado y lista 20 categorías en orden»; `ObserveCategoriesUseCaseTest`: «lista las categorías en orden oficial» (desde la segunda ronda de la certificación, H-19, con un repositorio local de la prueba que no las ordena); `SyncCatalogUseCaseTest`: «siembra antes de mirar al motor»; `CatalogViewModelTest`: «sin versión muestra carga, no una lista vacía»; `CatalogEngineStatesTest` (`FakeSignAvatarGateway` sin `ready`): «las categorías se ven con el motor aún cargando» |
| RF-002 | `observeSigns(categoryId)` por `sort_key` (ñ tras n), `ObserveCategorySignsUseCase`, `CatalogUiMapping` (hasta tres palabras y «+n»), `SignList`/`SignRow` | `RoomSignCatalogRepositoryTest`: «Familia lista 22 señas por glosa», «ñ ordena después de n y antes de o»; `CatalogUiMappingTest`: «cuatro palabras muestran tres y +1»; `CatalogScreenTest`: «una categoría muestra glosa, palabras y reproducir» (textos reales: `mama`, A-14) |
| RF-003 | `PrepareSignPlaybackUseCase` (la palabra de `EngineWord`, A-25 → `Single(id, texto)`), `CatalogViewModel` (publica el intent y después llama a `PlayTextUseCase`; con `NotReady` vuelve el intent a `None` y avisa `CatalogNotice.EngineNotReady`), `CatalogPlaybackReducer` (`Sign(id)` hasta `Completed`), `AvatarHeader` expandida con la fila resaltada y el título de la seña en la franja (`PlaybackUi.Sign(signId, title)`) | `PrepareSignPlaybackUseCaseTest`: «prepara la primera palabra» y, desde A-25, «las palabras que el motor deletrea sin tilde se envían con tilde», «como se envía como cómo para que el motor no lo lleve a comer», «la tilde no depende de las mayúsculas, que el motor ignora», «solo cambia la palabra entera, no la que la contiene», «una primera palabra que el motor parte cede el turno a la primera palabra entera», «si el motor parte todas las palabras se envía la primera», «la palabra elegida también se envía con tilde»; `PackagedCatalogPlaybackTest`: «cada seña del catálogo empaquetado envía una palabra que el motor signa como esa seña» (con `frente_cuerpo` como única limitación conocida) y, desde la tercera ronda de la certificación, «ninguna palabra ni id del catálogo empaquetado activa dos señas distintas»; `PlayTextUseCaseTest`: «envía el texto con el motor listo»; `CatalogPlaybackReducerTest`: «started marca la seña y completed la libera»; `CatalogViewModelTest`: «el inicio que llega en la misma llamada que la orden resalta la fila»; `CatalogFlowTest`: «reproducir mama resalta la fila y la libera al terminar»; manual con `unityDevDebug`: «Reproducir» en `el`, `tu`, `si`, `que`, `como` y `te` signa la seña (A-25) |
| RF-004 | `EngineAvailabilityMonitor` de la app desde el arranque (`GatewayEngineAvailabilityMonitor`, D-12 revisada) expuesto por `ObserveEngineAvailabilityUseCase` (`Ready`, `Loading`, `Unavailable`), `CatalogUiState.engine`, `EngineStatusTag` dentro de la franja de la cabecera («El avatar se está preparando» / «El avatar no está disponible»), `PlayTextUseCase` → `NotReady`, botones deshabilitados; con `Unavailable` la cabecera se expande para que quepa «Reintentar» (D-07) | `GatewayEngineAvailabilityMonitorTest`: «el plazo de quince segundos cuenta desde el arranque y no desde la suscripción», «un fallo antes de que nadie observe no se pierde», «tras no disponible vuelve a lista si el motor llega a estar listo», «listo no vuelve atrás ni con el plazo ni con un fallo posterior»; `ObserveEngineAvailabilityUseCaseTest`: «abierto tras un fallo o el plazo de arranque el catálogo ve no disponible en el acto»; `KoinGraphTest`: «la disponibilidad del motor se crea al arrancar la app»; `CatalogViewModelTest`: «cargando y no disponible muestran su motivo y no envían nada», «un fallo del motor expande la cabecera», «un fallo del motor antes de abrir el catálogo se ve en el acto»; `CatalogScreenTest`: «con el motor cargando los botones de reproducir están deshabilitados y se lee el motivo»; `CatalogEngineStatesTest`: «con el motor cargando y la cabecera compacta la franja dice El avatar se está preparando» |
| RF-005 | `SearchNormalizer` (`:core:common`), columna `normalized` (`SearchNormalizer.searchText`: cada entrada por separado, A-24, con el guion bajo como espacio, A-26), `CatalogDao.search` (`LIKE … ESCAPE`), `RoomSignCatalogRepository.search(query)` busca `SearchNormalizer.searchQuery(query)` (normalizada, con el guion bajo como espacio y sin espacios en los extremos, A-26), la escapa dentro (`%`, `_` y `\`) y captura los fallos de lectura, `MIGRATION_1_2` y `MIGRATION_2_3` (§6), `SearchSignsUseCase` (cuenta el mínimo de 2 caracteres en `SearchNormalizer.searchQuery`, A-30, y agrupa por categoría), `CatalogViewModel` con `mapLatest` sin espera sobre la consulta y la versión del catálogo, `SearchBar`/`SearchResults` | `SearchNormalizerTest`: «MAMÁ y mama normalizan igual y uña conserva la ñ», «ningún texto normalizado contiene el separador de entradas», «searchText une las entradas normalizadas y una consulta no cruza de una a otra», «searchText lee el guion bajo de una entrada como un espacio sin unir dos entradas», «searchQuery normaliza la consulta con el guion bajo como espacio y sin espacios en los extremos»; `CatalogEntitiesTest`: «en el catálogo empaquetado una consulta con espacio no cruza de una entrada a otra», «una glosa o una palabra de varias palabras se encuentra entera y no se cruza con la siguiente»; `RoomSignCatalogRepositoryTest`: «buscar mama devuelve mama bajo Familia en menos de 200 ms sobre 859 señas», «un guion bajo escrito cuenta como un espacio y no actúa como comodín» (desde A-26; antes, «buscar mi_ no actúa como comodín»), «el título que se ve encuentra su seña aunque el catálogo lo escriba con guion bajo», «una barra invertida no rompe la consulta», «con la tabla borrada la búsqueda devuelve vacío y registra» (`DROP TABLE signs` con la base abierta), «una consulta con espacio no cruza de una entrada a otra en el catálogo empaquetado», «una glosa o una palabra de varias palabras se encuentra entera y no se cruza con la siguiente»; `MakiDatabaseMigrationTest`: «la migración de 1 a 2 vacía el catálogo con la columna vieja», «tras migrar la siembra rehace el catálogo y no sé ya no encuentra senos», «la migración de 2 a 3 vacía el catálogo con el guion bajo en la columna», «tras migrar de 2 a 3 la siembra rehace el catálogo y frente cuerpo encuentra su seña»; `RoomSignCatalogRepositorySearchTest` (JVM, sobre el catálogo empaquetado, A-26): «el título que se ve encuentra su seña aunque el catálogo lo escriba con guion bajo», «un guion bajo escrito cuenta como un espacio y nunca como comodín», «con espacio o con guion bajo una consulta sigue sin cruzar de una entrada a otra»; `FakesTest`: «el fake del catálogo busca como el adaptador y una consulta no cruza de una entrada a otra», «el fake del catálogo encuentra el título que se ve aunque el catálogo lo escriba con guion bajo»; `SearchSignsUseCaseTest`: «un carácter no busca», «el mínimo cuenta la consulta que se busca con el guion bajo como espacio» (A-30), «agrupa por categoría en orden oficial» (con una sola consulta al repositorio de la propia prueba; desde la segunda ronda de la certificación, H-19, un repositorio local de la prueba que devuelve los aciertos desordenados, porque `FakeSignCatalogRepository` ya ordena como Room); `CatalogViewModelTest`: «cada cambio de consulta cancela la anterior», «un catálogo nuevo repite la búsqueda abierta», «borrar la búsqueda vacía la consulta y vuelve a las categorías», «atrás desde la búsqueda vacía la consulta y vuelve a las categorías»; `CatalogFlowTest` mide desde la pulsación |
| RF-006 | `SearchSignsUseCase` → `SearchResult.Empty(query)`, `SearchResults` (mensaje y acción; desde la tercera ronda de la certificación, `catalog_search_empty` dice «No hay una seña llamada “texto” en el catálogo», sin prometer el deletreo, A-31), `CatalogUiEffect.UseInTranslator(text)` → `:app` navega a `TranslatorRoute(appendText, appendId)`; el texto se añade al borrador que hubiera (D-08) | `SearchSignsUseCaseTest`: «sin coincidencias devuelve Empty con el texto»; `CatalogScreenTest`: «sin resultados muestra la lupa, el mensaje y el botón principal» (con el literal del aviso, A-31); `CatalogViewModelTest`: «Traducir texto emite el efecto»; `TranslatorAppendTest`: «el traductor abre la hoja con el texto» |
| RF-007 | `observeSign(signId)` con su categoría (nota), `ObserveSignUseCase`, `SignDetail` (duración a 1× con coma decimal y, desde A-28, redondeada la mitad hacia arriba desde su decimal con `BigDecimal`; `oneDecimal` en `CatalogUiMapping`), «Reproducir», «Usar en el traductor» | `RoomSignCatalogRepositoryTest`: «mucho trae sus seis palabras, 0,8 s y la nota de su categoría»; `CatalogUiMappingTest`: «la duración lleva coma decimal aunque el sistema esté en inglés o en español de Perú», «la duración con dos decimales redondea la mitad hacia arriba como se lee en el catálogo» (A-28: 0,55 → «0,6», 0,65 → «0,7», 0,75 → «0,8», 1,55 → «1,6»); `CatalogScreenTest`: «el detalle muestra glosa, categoría, palabras, duración, nota y las dos acciones» (con el literal «0,8 s»), «con el sistema en inglés la duración sigue con coma decimal» |
| RF-008 | `PrepareCategoryPlaybackUseCase` (texto de las palabras de `EngineWord`, A-25, y `CategoryQueue` con el texto y los rangos), `PlayTextUseCase`, `CatalogPlaybackReducer` (rango del `span` → posición; `Started` de otro texto → reposo en silencio), `PlaybackProgressLabel` en la franja de la cabecera («n de m»), `StopPlaybackUseCase` | `PrepareCategoryPlaybackUseCaseTest`: «doce señas producen un texto de doce palabras y doce rangos», «la cola envía cada seña con la palabra que el motor signa y su rango la cubre» (A-25); `PackagedCatalogPlaybackTest`: «reproducir todo envía en cada categoría palabras que el motor signa como sus señas»; `CatalogPlaybackReducerTest`: «un span dentro del tercer rango dice 3 de 12», «cuatro letras del mismo rango siguen en la misma seña», «stopped vacía la cola», «un span fuera de todo rango no mueve la posición», «un started de otro texto vacía la cola», «un Failed de SetSpeed no toca la reproducción»; `CatalogFlowTest`: «Reproducir todo muestra n de m y Detener vuelve al reposo» |
| RF-009 | `SyncCatalogUseCase` (al quedar listo con `catalogVersion` no nula y distinta de `repository.version`, `requestCatalog` y `replace` del primer `CatalogReceived`), `CatalogSyncStarter`; «Acerca de» es de 005 y leerá la versión a través de un caso de uso sobre `SignCatalogRepository.version` (en 003 no hay pantalla) | `SyncCatalogUseCaseTest`: «con versión distinta pide el catálogo y lo reemplaza al recibirlo», «con la misma versión no pide nada», «sin versión en ready no pide nada», «mientras llega sigue el anterior», «si la siembra falla pide el catálogo al motor»; `RoomSignCatalogRepositoryTest`: «replace cambia versión y contenido en una transacción» |
| RF-010 | `SyncCatalogUseCase`: `Failed` con `command == "GetCatalog"` distinto de `NotReady`, catálogo sin categorías, fallo de `replace` o `CATALOG_TIMEOUT_MILLIS` sin respuesta → `logger.error("catalog", "sync")`, conserva el anterior, no reintenta hasta el siguiente arranque; `NotReady` a `GetCatalog` es «sin catálogo incluido» y no registra | `SyncCatalogUseCaseTest`: «un catálogo sin categorías registra un error no fatal y conserva el anterior», «sin respuesta en el plazo registra y no reintenta», «NotReady a GetCatalog no registra», «la respuesta que llega dentro de la propia llamada a requestCatalog cuenta» (con `StandardTestDispatcher`, falla sin `onSubscription`), «un Failed de otra orden no cuenta», «la orden no sale hasta que corre el dispatcher main» (`TestDispatcherProvider` con dispatchers distintos); `FakeAppLogger` sin texto |
| RF-011 | `core/database/src/main/assets/catalog.json`, `BundledCatalog`, `CatalogJson`, `scripts/sync_catalog.py` (copia y comprueba la versión en `core/unity/unityLibrary/src/main/assets/bin/Data`), aviso de `sync_unity.py` | `CatalogJsonTest`: «el archivo empaquetado se parsea a 20 categorías y 859 señas con su versión»; `test_sync_catalog.py`: «copia cuando la versión está en el módulo», «falla con código 2 si no está», «avisa por encima de 300 KB»; `test_sync_unity.py`: «avisa si el catálogo empaquetado no es el del módulo»; `SyncCatalogUseCaseTest`: «con la versión empaquetada igual a la del motor no sincroniza» |
| RF-012 | `SignDetail` «Usar en el traductor» → `CatalogUiEffect.UseInTranslator(text)` con la palabra que prepara `PrepareSignPlaybackUseCase`, la misma que envía «Reproducir» (A-25; antes, la primera palabra tal cual), `MainNavHost` → `TranslatorRoute(appendText, appendId)`, `TranslateViewModel` intent `TextAppended` (espacio, hoja abierta, sin traducir, id consumido una vez) | `CatalogViewModelTest`: «usar en el traductor emite la primera palabra», «usar en el traductor emite la palabra con la tilde con la que el motor la signa» (A-25); `TranslateViewModelTest`: «texto añadido se suma al borrador con espacio y abre la hoja sin traducir», «la misma navegación no se aplica dos veces», «dos navegaciones con la misma palabra la añaden dos veces», «un texto añadido que supera el límite se recorta y avisa»; `TranslatorAppendTest` en dispositivo |
| RF-013 | `TrackCatalogUseCase(CatalogEvent)`, `AnalyticsEvent.SignPlayed(signId, categoryId, origin)` con origen `list` o `detail` (A-21), `CategoryPlayed(categoryId)` (el origen «todo» es el propio evento), `CatalogSearched(queryLength)`, `AnalyticsEventMapper` | `TrackCatalogUseCaseTest`: «registra sign_id, category_id y origen», «la búsqueda registra solo la longitud»; `AnalyticsEventMapperTest`: «los eventos del catálogo no llevan texto» y, desde la segunda ronda de la certificación (H-22), «el origen de sign_played es detail desde el detalle y list desde una fila», con los literales; `CatalogViewModelTest`: «reproducir desde el detalle y desde los resultados registra su origen» y, desde la tercera ronda de la certificación, «una consulta que no llega a buscar no registra la búsqueda» (A-33: `CatalogSearched` solo si `SearchSignsUseCase.searches`, la regla del mínimo de A-30) y, desde la cuarta ronda, «la misma búsqueda se registra otra vez si entre medias se asentó otra consulta» (A-34); `CatalogScreenTest`: «reproducir en el detalle lleva el origen detail», «reproducir un resultado de la búsqueda lleva el origen list»; `FakeAnalyticsTracker` con los parámetros permitidos |
| RF-014 | `AvatarHeader` (dos estados, `NestedScrollConnection`, botón de plegar y la cara como botón con la misma etiqueta; `HeaderMetrics` puro con los tamaños en píxeles desde `MakiSizes.avatarStrip` y `avatarBubble`: avatar expandido al 40 % del área, rectángulo intermedio del ancho completo al círculo, estado más cercano al soltar), franja con el estado o el título de la seña en curso, «n de m» (`PlaybackProgressLabel`) y «Detener»; `AvatarHost`, `ApplyCatalogFramingUseCase` (expandida → torso, compacta → cara), `SetAvatarBackgroundUseCase` (transparente), `UnityAvatarView` encima; `UnityAvatarView` → `UnitySignAvatarGateway.refitFraming()` con la cadencia de `RefitOnResize`, para que el torso de la cabecera expandida y la cara de la compacta lleguen con el aspecto del rectángulo nuevo (A-12, §8) | `AvatarHeaderStateTest`: «expandida pide torso y compacta la cara»; `MakiTokensTest`: «avatarStrip mide 64 dp», «avatarBubble mide 56 dp»; `HeaderMetricsTest`: «el avatar expandido mide el 40 % del área», «a medio camino se pega al estado más cercano», «el rectángulo intermedio va del ancho completo al círculo de la cara», «la franja compacta mide avatarStrip» (`headerHeight(0)`); `AvatarFrameTest`: «con frameOverride el hueco publica ese rectángulo con su clave»; `CatalogViewModelTest`: «plegar y desplegar piden su encuadre al terminar de pegarse»; `AvatarHeaderTest`: «desplazar la lista pliega la cabecera y volver al principio la despliega», «el botón alterna y TalkBack lo anuncia como Ocultar o Mostrar avatar», «tocar la cara alterna la cabecera», «la superficie simulada queda dentro del rectángulo de la cabecera en los dos estados», «el círculo de la cara mide avatarBubble y deja ver la superficie simulada»; `UnitySignAvatarGatewayTest`: «reajustar el encuadre reenvía el último pedido»; `RefitOnResizeTest`: «un cambio de tamaño reencuadra en el acto y otra vez al asentarse»; la llamada desde `UnityAvatarView` no tiene prueba automática: manual con `unityDevDebug` en el moto g84 (torso expandida y cara compacta; `evidencia.md`, segunda revisión de la fase 6, `fase6-12` y `fase6-13`); manual en el moto g84: lista bajo la cabecera y cara en la franja (certificación) (Revisada por la 012: la franja mide al menos `avatarStrip` y crece con la letra grande, A-19; lo construyen las tareas de `HeaderMetrics` y `AvatarHeader` de la 012 y lo prueban su `HeaderMetricsTest` y su `FontScaleTest`) |
| RF-015 | `PlaySignClicked`/`PlayAllClicked` expanden la cabecera antes de reproducir y al terminar no la cambian; `SearchFocused` (al enfocar el campo y cuando el teclado se hace visible con el campo enfocado) la compacta y cerrar el teclado no la expande; `HeaderSettled` llega al terminar la animación de pegado | `CatalogViewModelTest`: «reproducir con la cabecera compacta la expande antes de enviar la palabra», «reproducir compacta pide torso antes de la palabra», «reproducir todo con la cabecera compacta la expande», «al terminar una seña sigue expandida», «enfocar la búsqueda la compacta»; `AvatarHeaderTest`: «reproducir con la cabecera compacta la expande y resalta la fila», «enfocar la búsqueda la compacta y cerrar el teclado no la expande», «reproducir durante el gesto cancela el gesto y expande», «una orden igual mientras se expande no reinicia la animación» |
| RF-016 | `AvatarHeaderState` en DataStore (`ObserveAvatarHeaderUseCase`/`SetAvatarHeaderUseCase`, por defecto expandida), el ViewModel guarda solo el estado de la lista y el detalle fuerza expandida sin escribirlo, `BackClicked` recupera el estado de la lista, `CatalogUiState.header` nulo hasta la primera emisión, `AvatarHost` con `Animatable<Rect>` (`animateTo` con `MakiMotion.medium` solo en los cambios de sección; con `animate = false` aplica en su `layout` el rectángulo publicado y `snapTo` solo sincroniza) y un solo `StageRoute` para toda la app; `Left` restaura el encuadre guardado; `UnityAvatarView` pide `UnitySignAvatarGateway.refitFraming()` al cambiar de tamaño con la cadencia de `RefitOnResize` (§8); `UnityBackBridge` (`PRIORITY_OVERLAY`, instalado por `UnityPlayerHolder.create`): con el motor real, «Atrás» llega al `BackHandler` del catálogo y `BackClicked` vuelve del detalle a la lista (D-09), y antes cierra el teclado si está abierto | `PreferenceCodecsTest`: «la cabecera se guarda como expandida o no y sin valor vale expandida»; `DataStoreUserPreferencesRepositoryTest` (nueva, JVM con un archivo temporal): «el estado de la cabecera se guarda y se lee», «el estado de la cabecera sobrevive al reabrir»; `CatalogViewModelTest`: «el estado guardado es el inicial sin pasar por expandida», «el botón guarda la preferencia y pide su encuadre», «abrir el detalle la expande y volver recupera el estado de la lista», «el detalle no escribe la preferencia», «escribir en la búsqueda desde el detalle no vuelve a expandir la cabecera», «salir del detalle escribiendo no guarda el expandido que forzó el detalle», «volver del detalle con la búsqueda enfocada la deja compacta», «volver del detalle con el motor caído no compacta la cabecera», «salir restaura el encuadre guardado»; `UnitySignAvatarGatewayTest`: «reajustar el encuadre reenvía el último pedido»; `RefitOnResizeTest`: «una ráfaga de cambios reencuadra como mucho una vez por fotograma del motor y una vez al final»; la llamada desde `UnityAvatarView` (listener de layout y `checkNotNull`) no tiene prueba automática: manual con `unityDevDebug` en el moto g84 (cuerpo entero en el traductor, torso expandida, cara compacta y cuerpo entero al volver al traductor; `evidencia.md`, segunda revisión de la fase 6, `fase6-11` a `fase6-15`); `UnityPlayerHolderTest`: «instala un puente de atras por Activity y retira el anterior», «al destruirse la Activity retira el puente aunque el reproductor siga vivo» (solo el ciclo de instalar y retirar, con `FakeUnityBackBridge`); `WindowUnityBackBridge` no tiene prueba automática (las instrumentadas corren con el flavor `mock`): manual con `unityDevDebug` en el moto g84, «Atrás» vuelve del detalle a la lista y de Familia a las categorías y cierra el teclado abierto de la búsqueda (`evidencia.md`, T30 y revisión de H-34); `AvatarHeaderTest`: «el estado sobrevive a ir al traductor y volver», «el detalle abre expandida y volver recupera el estado»; `ConfigurationChangeTest`/`MainActivityMockTest` (un solo escenario); manual: grabación de las transiciones sin negro (RNF-006) |
| RNF-001 | `LazyColumn` con `key = sign.id`, `SignRowUi` inmutable, consulta en `DispatcherProvider.io` sobre 859 filas (tamaño, no índice), sin espera antes de consultar | `RoomSignCatalogRepositoryTest` mide la búsqueda (< 200 ms); `CatalogFlowTest`: «Verbos se desplaza hasta el final» y «mama aparece en menos de 200 ms desde la pulsación»; `AvatarHeaderTest`: «Verbos se pliega con el alto de la cabecera monótono fotograma a fotograma», «el anfitrión sigue a la cabecera fotograma a fotograma hasta el final del gesto»; informe del compilador de Compose sobre `SignRow` (estable) en la certificación |
| RNF-002 | `SignRow`: `contentDescription` «Reproducir seña X»; fila en curso con `highlightContainer`, el botón de acento y un punto anunciado «Reproduciendo» (A-22) | `CatalogScreenTest`: «la fila en curso tiene fondo naranja claro, el punto Reproduciendo y el botón Accent, y las demás el botón Tonal» (012 T38) |
| RNF-003 | `assets/catalog.json` (82 KB; el APK lo comprime) y `sync_catalog.py` avisa por encima de 300 KB | `test_sync_catalog.py`: «avisa por encima de 300 KB»; tamaño medido en la certificación |
| RNF-004 | `CatalogSearched(queryLength)`; ningún `logger` recibe la consulta; el texto de RF-006 viaja solo por la navegación en proceso | `TrackCatalogUseCaseTest`; revisión de `AnalyticsEventMapper` y de las llamadas a `AppLogger` en la certificación |
| RNF-005 | Botón de la cabecera con `contentDescription` «Ocultar avatar» u «Mostrar avatar»; la cara compacta es un botón con la misma etiqueta y un solo nodo; la franja anuncia la seña en curso y «n de m» como región viva; el motivo del motor lo anuncia el escenario con la cabecera expandida y la franja con la compacta, donde la cara tapa el escenario; los desplazamientos de TalkBack y de semántica sí llegan por desplazamiento anidado, pero la cabecera solo sigue un dedo en pantalla o el lanzamiento que lo sigue, así que con TalkBack se cambia con el botón (D-07); ningún botón de reproducir queda bajo el avatar porque la lista empieza donde acaba la cabecera | `AvatarHeaderTest`: «el botón alterna y TalkBack lo anuncia como Ocultar o Mostrar avatar», «tocar la cara alterna la cabecera», «desplazar sin dedo como TalkBack no mueve la cabecera», «la franja expone el título de la seña y n de m como texto»; `CatalogEngineStatesTest`: «al entrar con el motor cargando se ve Preparando el avatar en la cabecera y el motivo en la franja» (expandida, sin región viva en la franja), «con el motor cargando y la cabecera compacta la franja dice El avatar se está preparando» (con región viva) y «si el motor cae con la cabecera compacta la franja anuncia el motivo»; `CatalogFlowTest`: «la primera y la última fila se pulsan con la cabecera expandida»; en el moto g84 (T39), el orden de ventanas y los textos y la región viva de la franja con `dumpsys` y `uiautomator`; la escucha real con TalkBack queda para la certificación |
| RNF-006 | `AvatarHost` anima el rectángulo solo en los cambios de sección; la cabecera anima los suyos (`MakiMotion.medium`) y el anfitrión aplica en su `layout` el rectángulo publicado (`snapTo` solo sincroniza); superficie encima y fondo transparente (sin hueco negro) | Grabación a 15 fotogramas por segundo en el moto g84 (procedimiento del spike) sin negro en la zona del avatar: traductor ↔ catálogo y expandida ↔ compacta por botón, por desplazamiento y soltando a medias (certificación) |
| Caso límite: seña sin palabras | `PrepareSignPlaybackUseCase` devuelve `null`, `SignRowUi.canPlay = false` | `PrepareSignPlaybackUseCaseTest`; `CatalogUiMappingTest`: «sin palabras no se puede reproducir»; `CatalogScreenTest`: «una seña sin palabras tiene el botón deshabilitado» |
| Caso límite: glosas con guion bajo | `CatalogUiMapping`: título = glosa con «_» → espacio, y lo mismo en las palabras de la fila y del detalle (A-29), que en el motor no activan su seña (limitación conocida, A-32, §8); se reproduce la palabra de `EngineWord`, la primera sin separadores (A-25; `frente_cuerpo` no tiene ninguna, §8); la búsqueda encuentra el título que se ve, con el guion bajo como espacio (A-26) | `CatalogUiMappingTest`: «mi_posesivo se muestra como mis» (la glosa real) y «frente_cuerpo se muestra como frente cuerpo», «las palabras con guion bajo se muestran con espacio en la fila y en el detalle» (A-29); `PrepareSignPlaybackUseCaseTest`: «mi_posesivo prepara mis», «una primera palabra que el motor parte cede el turno a la primera palabra entera», «si el motor parte todas las palabras se envía la primera»; `RoomSignCatalogRepositorySearchTest` y `RoomSignCatalogRepositoryTest`: «el título que se ve encuentra su seña aunque el catálogo lo escriba con guion bajo» |
| Caso límite: señas numéricas | la primera palabra del catálogo («10» o «diez») va al motor tal cual | `PrepareSignPlaybackUseCaseTest`: «la seña 10 prepara su primera palabra» |
| Caso límite: categoría vacía | `CategorySummary.signCount = 0` → «(0)» y sin «Reproducir todo» | `CatalogScreenTest`: «una categoría vacía no ofrece Reproducir todo» (Revisada por la 012: en la cuadrícula la tarjeta dice «0 señas», A-18; lo prueba el `CatalogScreenTest` de la T37 de la 012) |
| Caso límite: cambio de versión mientras suena una categoría | `SyncCatalogUseCase` guarda el catálogo recibido y espera a que `state.playback` deje de ser `Playing` (reposo o pausa) antes de `replace`; `CategoryQueue` guarda sus propias señas, texto y rangos | `SyncCatalogUseCaseTest`: «un catálogo recibido durante la cola se aplica al terminar», «un reemplazo no manda stop» (`FakeSignAvatarGateway`); `CatalogViewModelTest`: «la categoría abierta que desaparece vuelve a la lista» |
| Caso límite: un catálogo nuevo retira la seña abierta (A-23) | `CatalogViewModel` combina `observeSign(id)` con `ObserveCatalogVersionUseCase`: versión no nula y seña nula, confirmada con una lectura nueva de la seña (A-27), sale del detalle como «atrás» (también un detalle restaurado; con la versión nula espera a la siembra); la búsqueda se repite con cada versión nueva; `playSign` solo reproduce una seña a la vista (lista, detalle o resultados); «atrás» desde el detalle no vuelve a una categoría retirada ni a una búsqueda sin consulta (D-09) | `CatalogViewModelTest`: «la seña abierta que desaparece vuelve a su categoría», «la seña abierta que desaparece con su categoría vuelve a las categorías», «un detalle guardado de una seña que ya no existe vuelve a su categoría», «sin catálogo guardado el detalle restaurado espera a la siembra», «un catálogo nuevo repite la búsqueda abierta», «una seña retirada ya no se reproduce», «atrás desde un detalle de la búsqueda vuelve a los resultados», «atrás desde un detalle tras borrar la búsqueda vuelve a las categorías», «el detalle restaurado no sale si la versión de la siembra llega antes que su seña», «el detalle restaurado sale si la siembra no trae su seña aunque su consulta llegue tarde» (A-27, con un repositorio de la prueba que, como Room, repite la consulta de la seña aparte de la versión) |
| Caso límite: búsqueda con tildes y mayúsculas | `SearchNormalizer` en columna y consulta | `SearchNormalizerTest`; `RoomSignCatalogRepositoryTest`: «MAMÁ y mama devuelven lo mismo» |
| Caso límite: búsqueda de un carácter | `SearchSignsUseCase` → `Idle` sin consultar, con los caracteres contados en `SearchNormalizer.searchQuery`: el guion bajo vale un espacio y los extremos no cuentan (A-30) | `SearchSignsUseCaseTest`: «un carácter no busca», «el mínimo cuenta la consulta que se busca con el guion bajo como espacio» |
| Caso límite: Detener desde el traductor | `Stop` llega al mismo motor; `CatalogPlaybackReducer` recibe `Stopped` y vacía la cola; si el traductor envía otra frase, su `Started` de otro texto también la vacía | `CatalogPlaybackReducerTest`: «stopped vacía la cola», «un started de otro texto vacía la cola» |
| 001 RF-003 en el traductor con la superficie encima | La tarjeta de error del escenario va en un `Popup` medido con su contenido, centrada y acotada a la ventana; los `Popup` de los flotantes miden solo sus botones (`PlaybackControlsColumn`, `ComposeButton`), así que «Reintentar» queda alcanzable (desde 012 A-10, sus botones más el margen de su sombra, que la columna limita al margen del hueco) | `StageErrorPopupTest` (`:app`, `FakeSignAvatarGateway` cargado con `loadKoinModules` que emite `Failed` antes de `ready`): «Reintentar en el traductor responde con el toque inyectado por el sistema y registra requestStatus»; `TranslateScreenTest`: «cada Popup mide como su contenido»; manual con `unityDevDebug` en la primera fase |
| Caso límite: catálogo en varios trozos | `CatalogChunkAssembler` (ya existe) entrega `CatalogReceived` entero | `UnitySignAvatarGatewayTest` existente; `SyncCatalogUseCaseTest` solo ve el evento completo |
| Caso límite: lista corta y gesto a medias | `NestedScrollConnection` consume el pre-scroll aunque la lista no pueda desplazarse; al soltar o al terminar un lanzamiento, `HeaderMetrics.settle(progress)` elige el estado más cercano y la cabecera anima hasta él antes de mandar `HeaderSettled` | `HeaderMetricsTest`: «a medio camino se pega al estado más cercano»; `AvatarHeaderTest`: «una lista que cabe pliega y despliega la cabecera» (Saludos: Colores no cabe en el moto g84), «soltar a medias pega al estado más cercano y el encuadre no cambia hasta pegarse» |
| Caso límite: teclado de búsqueda | El área del catálogo no cambia con el teclado en ninguna versión (edge to edge: `adjustResize` no encoge la ventana; en API 29 comprobado en T39); `SearchFocused` compacta la cabecera (la franja sigue visible) y las listas añaden `WindowInsets.ime` como relleno inferior para que su final siga alcanzable mientras se escribe; con el motor real, «Atrás» cierra el teclado gracias a `UnityBackBridge` (fila RF-016) | `CatalogViewModelTest`: «enfocar la búsqueda la compacta»; `AvatarHeaderTest`: «enfocar la búsqueda la compacta y cerrar el teclado no la expande»; `CatalogFlowTest`: «con el teclado abierto la última fila de los resultados se pulsa»; «Atrás» con el motor real cierra el teclado: sin prueba automática, manual con `unityDevDebug` en el moto g84 (fila RF-016) |
| Caso límite: motor sin listo al entrar | `StageScreen` muestra el indicador de carga en su `Popup` centrado en el rectángulo del avatar expandido (001 RF-002); compacta, la franja dice «El avatar se está preparando»; con `Unavailable` la cabecera se expande para que quepa «Reintentar»; desde la revisión de D-12, un fallo o el plazo vencido antes de entrar se ven en el acto | `CatalogEngineStatesTest` (`:app`, `FakeSignAvatarGateway` cargado con `loadKoinModules` antes de lanzar la Activity, y desde la revisión de D-12 un `GatewayEngineAvailabilityMonitor` nuevo sobre él): «al entrar con el motor cargando se ve Preparando el avatar en la cabecera y el motivo en la franja», «con el motor cargando y la cabecera compacta la franja dice El avatar se está preparando», «si el motor cae antes de abrir el catálogo al entrar se ve no disponible y la cabecera se expande»; `CatalogViewModelTest`: «un fallo del motor expande la cabecera», «volver del detalle con el motor caído no compacta la cabecera», «un fallo del motor antes de abrir el catálogo se ve en el acto» |

## 5. Contratos

```kotlin
// :core:common — normalización compartida por adaptador y dominio (D-04)
public object SearchNormalizer {
    public fun normalize(text: String): String   // minúsculas, sin U+0301/U+0308, conserva ñ
    public fun sortKey(text: String): String     // normalize y ñ → «n{» para que ordene tras n y antes de o
    // revisión de D-04 (2026-10-22): la columna normalized de cada seña
    public const val ENTRY_SEPARATOR: Char       // U+0301, que normalize quita siempre: ninguna consulta normalizada lo contiene
    public fun searchText(entries: List<String>): String   // cada entrada normalizada, con '_' como espacio (A-26), unidas por ENTRY_SEPARATOR
    // segunda ronda de la certificación (2026-10-22, A-26): la consulta, como la columna
    public fun searchQuery(query: String): String          // normalize, '_' como espacio y sin espacios en los extremos; vacía si no queda texto
}

// :core:model — puerto del catálogo (D-03)
public interface SignCatalogRepository {
    public val version: Flow<String?>                                   // null hasta sembrar o si la lectura falla (registra)
    public fun observeCategories(): Flow<List<CategorySummary>>         // orden oficial; los Flow llevan catch: registran y emiten vacío (P6)
    public fun observeSigns(categoryId: String): Flow<List<CatalogSign>> // por sort_key
    public fun observeSign(signId: String): Flow<SignDetail?>         // cada suscripción empieza leyendo lo guardado: first() es una lectura nueva (A-27)
    public suspend fun search(query: String): List<SignHit>             // normaliza y escapa dentro; vacía si la consulta queda vacía o si la lectura falla (registra con AppLogger)
    public suspend fun replace(catalog: SignCatalog): AppResult<Unit, CatalogWriteFailure>   // transacción
    public suspend fun seedIfEmpty(): AppResult<Unit, CatalogWriteFailure>                   // desde el empaquetado
}
public data class CategorySummary(val id: String, val name: String, val order: Int, val note: String, val signCount: Int)
public data class SignDetail(val sign: CatalogSign, val category: CategorySummary)
public data class SignHit(val sign: CatalogSign, val categoryId: String, val categoryName: String, val categoryOrder: Int)
public enum class PlayOrigin { List, Detail }   // «todo» es CategoryPlayed
public sealed interface CatalogWriteFailure { Unreadable, Storage }

// :core:model — estado de la cabecera del avatar (RF-016, A-12, A-16)
public enum class AvatarHeaderState { Expanded, Compact }
public val AvatarHeaderState.framing: Framing   /* Expanded → Torso; Compact → Face */
// UserPreferencesRepository (añadido)
public val avatarHeader: Flow<AvatarHeaderState>   // por defecto Expanded
public suspend fun setAvatarHeader(state: AvatarHeaderState)

// :core:model — analítica (RF-013) y plazo (RF-010)
public data class SignPlayed(val signId: String, val categoryId: String, val origin: PlayOrigin) : AnalyticsEvent
public data class CategoryPlayed(val categoryId: String) : AnalyticsEvent
public data class CatalogSearched(val queryLength: Int) : AnalyticsEvent
// adaptador: sign_played(sign_id, category_id, origin), category_played(category_id), catalog_searched(query_length)
public const val CATALOG_TIMEOUT_MILLIS: Long = 10_000L

// :core:model — disponibilidad del motor desde el arranque de la app (D-12 revisada; sustituye a CatalogEngineAvailability)
public enum class EngineAvailability { Loading, Ready, Unavailable }
public interface EngineAvailabilityMonitor { public val availability: StateFlow<EngineAvailability> }
// lo implementa GatewayEngineAvailabilityMonitor (internal, :app), que Koin crea al arrancar (engineAvailabilityModule, createdAtStart)

// :feature:catalog:domain (todos con operator fun invoke)
public class ObserveCategoriesUseCase(repo)      { public operator fun invoke(): Flow<List<CategorySummary>> }
public class ObserveCategorySignsUseCase(repo)   { public operator fun invoke(categoryId: String): Flow<List<CatalogSign>> }
public class ObserveSignUseCase(repo)            { public operator fun invoke(signId: String): Flow<SignDetail?> }
public class SearchSignsUseCase(repo)            { public suspend operator fun invoke(query: String): SearchResult
    public companion object { public const val MIN_QUERY_LENGTH: Int = 2; public fun searches(query: String): Boolean } }  // A-30, A-33
public class ObserveCatalogVersionUseCase(repo)  { public operator fun invoke(): Flow<String?> }
public sealed interface SearchResult {
    public data object Idle : SearchResult                                  // menos de 2 caracteres en SearchNormalizer.searchQuery (A-30)
    public data class Found(val groups: List<SearchGroup>) : SearchResult   // por categoría, en orden oficial
    public data class Empty(val query: String) : SearchResult
}
public data class SearchGroup(val categoryId: String, val categoryName: String, val signs: List<CatalogSign>)
public class ObserveEngineAvailabilityUseCase(monitor: EngineAvailabilityMonitor) { public operator fun invoke(): Flow<EngineAvailability> }   // el estado del monitor de la app (D-12 revisada)
public class PrepareSignPlaybackUseCase        { public operator fun invoke(sign: CatalogSign): PlaybackIntent.Single? }      // la palabra de EngineWord (A-25); null sin palabras
public class PrepareCategoryPlaybackUseCase    { public operator fun invoke(signs: List<CatalogSign>): PlaybackIntent.Queue? } // las palabras de EngineWord unidas por espacio y sus rangos; null sin palabras
internal object EngineWord { fun of(sign: CatalogSign): String? }   // A-25: la primera palabra que el motor no parte (la primera si las parte todas), con la tilde con la que la signa; null sin palabras
public class PlayTextUseCase(gateway) {
    public operator fun invoke(text: String): PlayRequest                // el ViewModel publica el intent ANTES de llamarlo; con NotReady lo vuelve a None
}
public sealed interface PlayRequest { public data object Sent : PlayRequest; public data object NotReady : PlayRequest }
public data class QueueEntry(val signId: String, val start: Int, val end: Int)   // rango de caracteres en el texto enviado
public data class CategoryQueue(val text: String, val entries: List<QueueEntry>)
public sealed interface PlaybackIntent { None; Single(signId, text); Queue(queue) }   // lo publica el ViewModel ANTES de la orden; lo construyen los Prepare*
public object CatalogPlaybackReducer {
    public fun reduce(current: CatalogPlayback, event: SignAvatarEvent, intent: PlaybackIntent): CatalogPlayback
    // Started: si su texto no es el del intent → Idle (en silencio); SpanStarted: posición = índice del rango que contiene span.start (+1), fuera de rango sin cambio;
    // Completed/Stopped → Idle; Failed solo si command == "Play" → Idle
}
public sealed interface CatalogPlayback {
    public data object Idle : CatalogPlayback
    public data class Sign(val signId: String) : CatalogPlayback
    public data class Category(val queue: CategoryQueue, val position: Int) : CatalogPlayback   // «position de entries.size»
}
public class ObserveCatalogPlaybackUseCase(gateway) {
    public operator fun invoke(intent: Flow<PlaybackIntent>): Flow<CatalogPlayback>   // pliega events con el reductor y el último intent
}
public class StopPlaybackUseCase(gateway)        { public operator fun invoke() }
public class ApplyCatalogFramingUseCase(gateway, prefs) {
    public suspend operator fun invoke(framing: Framing?)   // el encuadre pedido; null → el guardado (A-12); el ViewModel pasa AvatarHeaderState.framing (A-16)
}
public class SyncCatalogUseCase(gateway, repo, logger, dispatchers) {
    public suspend operator fun invoke()   // seedIfEmpty (fallo → error no fatal); luego, por cada ready con catalogVersion no nula y distinta de version:
    // gateway.events.onSubscription { withContext(dispatchers.main) { gateway.requestCatalog() } } (la suscripción queda registrada antes de la orden, también entre hilos),
    // plazo CATALOG_TIMEOUT_MILLIS, espera a que state.playback no sea Playing y replace del CatalogReceived
}
public class ObserveAvatarHeaderUseCase(prefs)   { public operator fun invoke(): Flow<AvatarHeaderState> }
public class SetAvatarHeaderUseCase(prefs)       { public suspend operator fun invoke(state: AvatarHeaderState) }
public class TrackCatalogUseCase(tracker)        { public operator fun invoke(event: CatalogEvent) }
public sealed interface CatalogEvent {
    public data class SignPlayed(val signId: String, val categoryId: String, val origin: PlayOrigin) : CatalogEvent
    public data class CategoryPlayed(val categoryId: String) : CatalogEvent
    public data class Searched(val queryLength: Int) : CatalogEvent
}
public data class CatalogUseCases(observeCategories, observeCategorySigns, observeSign, observeCatalogVersion, searchSigns,
    observeEngineAvailability, prepareSignPlayback, prepareCategoryPlayback, playText, observeCatalogPlayback, stopPlayback,
    applyCatalogFraming, observeAvatarHeader, setAvatarHeader, trackCatalog)   // más de ocho casos de uso: agrupados (docs/arquitectura.md)

// :feature:catalog:presentation — contrato MVI (P4)
public data class CatalogUiState(
    val view: CatalogView = CatalogView.Categories,            // Categories | Category(id) | Detail(signId) | Search
    val loading: Boolean,                                       // hasta que el catálogo tiene versión
    val categories: ImmutableList<CategoryUi>,
    val signs: ImmutableList<SignRowUi>,                        // de la categoría abierta
    val detail: SignDetailUi?,
    val query: String, val search: SearchUi,                    // Idle | Found(groups) | Empty(query)
    val playback: PlaybackUi,                                   // Idle | Sign(signId, title) | Category(signId, position, total)
    val header: AvatarHeaderUi?,                                // expanded y request (crece con cada orden del ViewModel); nulo hasta la primera emisión
    val engine: EngineUi,                                       // Ready | Loading | Unavailable
)
public sealed interface CatalogUiIntent { Entered, Left, CategoryClicked(id), SignClicked(id), BackClicked, QueryChanged(text), ClearSearch,
    PlaySignClicked(id, origin), PlayAllClicked, StopClicked, UseInTranslatorClicked(signId), TranslateQueryClicked,
    HeaderToggled, HeaderSettled(expanded, request), SearchFocused }
public sealed interface CatalogUiEffect { ShowNotice(notice: CatalogNotice), UseInTranslator(text) }
// La franja de la cabecera pinta el estado del motor (EngineStatusTag) o el título de la seña en curso y «n de m» (PlaybackUi.Category) con PlaybackProgressLabel
public enum class CatalogNotice { EngineNotReady }   // PlayTextUseCase devolvió NotReady con un botón aún habilitado
// El pliegue progresivo vive en la pantalla (NestedScrollConnection); al soltar o terminar un lanzamiento la cabecera anima hasta el estado más cercano y
// solo entonces envía HeaderSettled(expanded, request), con la orden que obedecía: si es de una orden anterior se descarta y, si coincide con el estado,
// el ViewModel no escribe ni pide encuadre. PlaySignClicked, PlayAllClicked, SearchFocused, HeaderToggled, abrir un detalle, volver de él y Unavailable son
// órdenes del ViewModel: llevan un request nuevo aunque no cambien el estado, la cabecera obedece cada una, cancela el gesto en curso y cualquier pegado, y no
// avisa al llegar. El ViewModel guarda listHeader (persistido) y header (mostrado): en el detalle header es expandida, el botón puede plegarla, y nada de eso
// se escribe en la preferencia; salir del detalle escribiendo en la búsqueda conserva lo mostrado y lo guarda como estado de la lista.
// La Route emite Entered/Left desde un observador de ciclo de vida; el ViewModel llama a los casos de uso.
public object HeaderMetrics {   // función pura, sin Compose; los tamaños llegan en píxeles desde los tokens (P5): MakiSizes.avatarStrip (64 dp) y avatarBubble (56 dp)
    public fun expandedHeight(areaHeight: Float): Float                                          // 40 % del área del catálogo (A-16)
    public fun headerHeight(progress: Float, areaHeight: Float, stripPx: Float): Float            // alto de la cabecera: avatar expandido más franja en 1; solo la franja (stripPx) en 0
    public fun avatarRect(progress: Float, area: Rect, stripPx: Float, bubblePx: Float): Rect   // 1 → todo el ancho con expandedHeight; 0 → círculo de bubblePx al inicio de la franja; entre medias, interpolación
    public fun settle(progress: Float): AvatarHeaderState                                        // menos de 0,5 → Compact; si no, Expanded
}
// «Área del catálogo»: bajo la barra de búsqueda y sobre la barra inferior. El teclado no la reduce en ninguna versión (edge to edge; en API 29
// comprobado en T39) y solo añade relleno a las listas; la franja queda siempre por encima del teclado.
// Revisada por la 012 (D-12, 2026-10-20): desde el bloque 3 de la 012 (su T27) no hay barra inferior; el área del catálogo llega hasta el borde inferior del contenido,
// la píldora del menú flota encima y las listas terminan con sectionBottomPadding().
// :feature:catalog:presentation — ViewModel
public class CatalogViewModel(savedStateHandle: SavedStateHandle, useCases: CatalogUseCases) : ViewModel()

// :core:ui — un solo avatar (D-01)
public data class AvatarFrame(val owner: Any, val rect: Rect)   // quién publica y dónde (coordenadas de ventana)
// Revisada por la 012 (D-07, 2026-10-20): AvatarFrame, AvatarFrameState.publish y AvatarSlot ganan scene: MakiScene? = null, que se publica junto con el rectángulo.
public class AvatarFrameState {
    public val frame: MutableState<AvatarFrame?>   // null = ninguna sección publica; manda el último hueco que entró (register), y al salir vuelve el anterior vivo
    public val animate: MutableState<Boolean>      // falso mientras la cabecera del catálogo sigue el gesto o anima su pliegue; el anfitrión solo anima los cambios de sección
}
public val LocalAvatarFrameState: ProvidableCompositionLocal<AvatarFrameState>   // valor por defecto inerte (pruebas y vistas previas)
@Composable public fun AvatarSlot(modifier: Modifier, animate: Boolean = true, frameOverride: Rect? = null)
// Box transparente sin semántica que publica sus límites con su propia clave; con frameOverride publica ese rectángulo (coordenadas de ventana) en lugar
// de sus límites, con la misma clave, así clear() sigue borrándolo (el consumeTouches de la ventana se retira en T40: la cabecera no es un obstáculo);
// la cabecera pasa a su AvatarSlot, en onPreScroll y antes del layout, HeaderMetrics.avatarRect(progress) como frameOverride, y AvatarHost, con animate = false,
// lo aplica directamente en su layout (la corrutina del Animatable corre después del fotograma; snapTo solo sincroniza para la siguiente animación), de modo que se miden en el mismo fotograma (§8)

// :feature:stage — cambio de contrato (001)
public data object BackgroundRequested : StageUiIntent   // sustituye a BackgroundChanged(hex): el fondo es siempre transparente

// :app — rutas
@Serializable data class TranslatorRoute(val appendText: String? = null, val appendId: Long? = null)
// :app navega al traductor desde CatalogUiEffect.UseInTranslator con navigateToTranslator: popUpTo(start) { saveState } y
// launchSingleTop, como navigateToSection, pero sin restoreState (D-08): la única entrada del traductor recibe los argumentos nuevos
// :feature:translate — entrada nueva (002 A-20)
public fun TranslateRoute(stage: @Composable (Modifier) -> Unit, appendText: String? = null, appendId: Long? = null, ...)
public data class TextAppended(val text: String, val id: Long) : TranslateUiIntent  // id nuevo → añade con espacio, abre la hoja, no traduce; id ya consumido → nada

// scripts/sync_catalog.py
// uso: python scripts/sync_catalog.py <repo-unity> [--module core/unity/unityLibrary] [--dest core/database/src/main/assets/catalog.json]
// 0: copiado y «"version":"<v>"» seguido en menos de 80 caracteres por «"apiVersion"» en algún archivo de assets/bin/Data (sin jniLibs);
// 2: falta el archivo o la versión no está (no copia); aviso si > 300 KB; nota: una exportación con assets comprimidos daría 2
```

## 6. Modelo de datos

Room `MakiDatabase`, versión 3, esquema exportado a `core/database/schemas/` por el plugin de Room:

| Tabla | Columnas | Restricciones e índices |
|-------|----------|-------------------------|
| `catalog_meta` | `id INTEGER PK` (siempre 1), `version TEXT`, `replaced_at INTEGER` | una sola fila |
| `categories` | `id TEXT PK`, `name TEXT`, `sort_order INTEGER`, `note TEXT` | índice por `sort_order` |
| `signs` | `id TEXT PK`, `category_id TEXT` (FK a `categories`, `ON DELETE CASCADE`), `gloss TEXT`, `words TEXT` (JSON de la lista), `duration_seconds REAL`, `sort_key TEXT` (`SearchNormalizer.sortKey(gloss)`), `normalized TEXT` (`SearchNormalizer.searchText`: la glosa y cada palabra normalizadas, con el guion bajo como espacio desde la versión 3, separadas por `ENTRY_SEPARATOR`) | índices por `category_id` y `sort_key`; `normalized` se recorre entero (`LIKE '%q%' ESCAPE '\'` con `%`, `_` y `\` escapados; 859 filas) |

`replace(catalog)` corre en una `@Transaction`: borra `signs` y `categories`, inserta las nuevas y escribe
`catalog_meta`; un fallo de SQLite vuelve como `CatalogWriteFailure.Storage`. `seedIfEmpty()` hace lo mismo con el
catálogo empaquetado si `catalog_meta` no tiene fila; un archivo ilegible vuelve como `Unreadable`. El DTO del archivo
ignora las claves que no usa (`language`, `signs` de la raíz). La versión 2 tiene el mismo esquema que la 1 y cambia el
formato de `normalized` (D-04, revisión del 2026-10-22): `MIGRATION_1_2` vacía `signs`, `categories` y `catalog_meta`,
y la siembra del arranque rehace el catálogo desde el archivo empaquetado, como en una instalación nueva; si el motor
trae otra versión, RF-009 la aplica después. La versión 3 (revisión de D-04 por el guion bajo, 2026-10-22, A-26) tampoco cambia el esquema: `normalized` escribe el `_` de cada entrada como espacio y `MIGRATION_2_3` vacía el catálogo igual que `MIGRATION_1_2`; las dos comparten `CatalogRebuildMigration`. `1.json`, `2.json` y `3.json` se versionan y `MigrationTestHelper` los lee de los
assets de `androidTest`. DataStore añade una clave con valor por defecto (`avatar_header_expanded` = `true`) que guarda solo el estado de la lista
(el detalle fuerza expandida sin escribirlo); las tres claves de la ventana de la primera versión (`avatar_window_*`) se
retiran del código en T40 y, si quedaron escritas, se ignoran.

## 7. Decisiones

### D-01: Un único anfitrión del avatar, bajo el gráfico de navegación (revisa D-18 de la 002)

- **Elegido:** `AvatarHost` en `:app` compone una sola vez `StageRoute`, antes del `NavHost` (debajo), y lo mide con el
  rectángulo que publica la sección activa mediante `AvatarSlot` (`:core:ui`), movido con un `Animatable<Rect>`
  (`Rect.VectorConverter`): `animateTo` con `MakiMotion.medium` (250 ms) solo cuando `animate` es verdadero (cambios
  de sección); mientras la cabecera del catálogo sigue el gesto o anima su pliegue (`animate = false`), el anfitrión
  aplica el rectángulo publicado directamente en su `layout`, en el mismo fotograma, y sincroniza el `Animatable` con
  `snapTo` solo para que la siguiente animación no arranque de un valor viejo. Sin sección que publique, deja un rectángulo de
  `MakiSizes.strokeThin` en una esquina. La raíz del escenario es transparente y sin `pointerInput`; su indicador de
  carga y su error con «Reintentar» van, solo mientras duran, en un `Popup` no enfocable medido con su contenido y
  centrado en el rectángulo, de modo que se ven y se pulsan por encima de la sección y de los píxeles del avatar sin
  interceptar los toques del resto del rectángulo; cuando el rectángulo no tiene sitio para la tarjeta (cara de la franja compacta)
  no se muestra indicador. La región viva de estado sigue en la raíz: ni en el traductor ni con la cabecera del catálogo
  expandida la tapa nada, así que es ella la que anuncia el estado y la franja lo repite como texto; con la cabecera
  compacta la cara la tapa y la región viva del motivo es la de la franja (revisión de la fase 6), que conserva la
  región viva para el cambio que llega con la cara tapando el escenario aunque ese mismo cambio la expanda (el motor
  cae compacta; segunda revisión de la fase 6). `AvatarHost` recorta con `clipToBounds` y ninguna sección pinta fondo
  opaco dentro de su hueco: en el flavor `mock` el avatar simulado se dibuja detrás de la sección (y las filas que
  queden encima se dibujan sobre él; solo el motor real dibuja encima de todo). La insignia de entorno de
  `MainScaffold` va en otro `Popup` medido con su contenido (001 RF-011).
- **Descartado:** que cada sección adjunte la superficie (D-18): al volver a un anfitrión mayor Unity sigue pintando al
  tamaño anterior (50 a 92 % negro en el spike; ni pausa/reanuda ni un relayout lo curan de forma fiable). El anfitrión
  encima de la sección: la vista de Unity (`AndroidView`) se queda con los toques y oculta a TalkBack todo lo que hay
  debajo de su rectángulo, con lo que la burbuja no se podría restaurar y la lista no recibiría toques bajo la ventana.
  Una ventana `Popup` propia para el avatar: no se anima con la sección ni deja ver la lista detrás. Un `Popup` del
  escenario medido con el rectángulo entero: interceptaría los toques de la burbuja y de todo lo que hay debajo.
- **Motivo:** la prueba de viabilidad midió exactamente esta configuración (anfitrión debajo, superficie encima) sin
  negro; los cambios de tamaño en el sitio funcionan siempre y el avatar sigue signando al cambiar de sección (A-06).
  `AvatarSlot` no lleva semántica; la raíz del escenario queda bajo la sección y no oculta nada, y su estado se
  anuncia desde el `Popup`. Los huecos publican con su propia clave y solo el dueño borra la suya: durante el fundido
  del `NavHost` conviven dos huecos y el que entra manda sin que el saliente deje el rectángulo mínimo por un
  fotograma.

> **Revisada por la 012 (D-07, 2026-10-20):** `AvatarFrame`, `AvatarFrameState.publish` y `AvatarSlot` ganan `scene: MakiScene?`, un tipo del sistema de diseño; `AvatarHost` la pasa a `StageRoute` y el escenario pinta la escena detrás de la superficie. La regla no cambia: ninguna sección pinta nada opaco dentro del hueco. `AvatarSlot` vuelve a publicar cuando cambia la escena aunque no se mueva.

### D-02: La superficie de Unity vuelve encima de la ventana con fondo transparente (revisa D-21 de la 002)

- **Elegido:** `UnityAvatarView` adjunta con `setZOrderOnTop(true)` y formato translúcido; `SetAvatarBackgroundUseCase`
  pide `setBackgroundTransparent()` una vez; el velo de carga de 001 A-12 se retira; los flotantes, el lápiz y el
  anfitrión de avisos del traductor (tres `Popup` colocados en `CenterStart`, `BottomEnd` y `BottomCenter` del hueco;
  `FloatingControls` se parte en `PlaybackControlsColumn` y `ComposeButton`, sin `fillMaxSize`), el indicador o el
  error del escenario, y la insignia de entorno, van en `Popup` no enfocables medidos con su contenido (nunca con el
  hueco entero, porque un `Popup` recibe todos los toques de su rectángulo), colocados con un `PopupPositionProvider`
  relativo al hueco y acotado a la ventana (desde 012, solo a lo ancho y por arriba: la parte visible encoge con el
  teclado de la hoja y el `Popup` no se recoloca al cerrarse), y compuestos siempre (para que no parpadeen; el anfitrión de avisos mide
  cero sin aviso y conserva la condición de hoja cerrada para no duplicar el aviso de la hoja); la hoja modal de 002 es un `ComponentDialog`, una ventana de aplicación, y queda encima de
  cualquier `Popup`; la franja de la cabecera del catálogo queda fuera del rectángulo del avatar; las vistas
  previas de `TranslateScreen` y `StageScreen` pintan sin `Popup` (`inPopup = false`).
- **Descartado:** superficie debajo con la lista recortada o «fantasma»: no deja ver la lista detrás y muestra una
  franja negra de unos 200 ms en cada transición (spike, `transicion-debajo.png`). Dos modos según la sección: el orden
  se fija al crear la superficie y con D-01 se crea una sola vez. Una columna fuera del rectángulo para los flotantes:
  queda como alternativa si TalkBack confunde el orden de ventanas (§8).
- **Motivo:** cumple RF-014 (lista detrás) y RNF-006 (sin negro) con lo que ya funcionaba en 001. Un `Popup` recibe
  los toques en su rectángulo, no roba el foco al campo de la hoja y TalkBack lo explora como otra ventana.

> **Revisada por la 012 (D-12, 2026-10-20):** sin barra inferior, la píldora del menú flota en el andamio. Para que ni la superficie, encima de la ventana, ni los `Popup` del traductor la tapen, el `Box` de `TranslateScreen` que contiene el escenario y sus tres `Popup` (columna de flotantes, lápiz y avisos) lleva un relleno inferior de `LocalDockInset`: todo termina encima de la píldora. El anfitrión de avisos del catálogo sube el mismo margen. En el catálogo la cabecera está arriba y no coincide con la píldora.

### D-03: Catálogo en Room, sembrado desde un archivo empaquetado

- **Elegido:** módulo `:core:database` con Room (constitución §3: «Room para catálogo, historial, favoritos y
  progreso») y el archivo `assets/catalog.json` copiado del repositorio Unity. `CatalogJson` es un DTO
  `@Serializable` del mismo contrato que el evento `catalog`; se prueba con el archivo real. Siembra y reemplazo
  devuelven `AppResult` (P6).
- **Descartado:** leer el JSON a memoria en cada arranque sin Room (no deja sitio a historial y favoritos y repite el
  parseo); reutilizar `SignAvatarEventJson` de `:core:signavatar` (solo existe en el flavor `unity`, y un adaptador no
  depende de otro); una base prehecha con `createFromAsset` (el hash de identidad de Room la hace frágil).
- **Motivo:** la base es la única fuente para las pantallas (RF-001 sin motor ni red), el reemplazo es una transacción
  (RF-009) y la búsqueda se apoya en una columna normalizada (RF-005).

### D-04: Búsqueda por columna normalizada, sin espera

- **Elegido:** `SearchNormalizer` en `:core:common` (JVM puro, `java.text.Normalizer`): minúsculas, sin tilde ni
  diéresis, conservando la ñ, y `sortKey` con la ñ tras la n; `normalized` = glosa y palabras normalizadas; el
  adaptador normaliza y escapa la consulta (`%`, `_`) y usa `LIKE … ESCAPE`; el ViewModel consulta con `mapLatest` en
  cada cambio de la consulta y de la versión del catálogo (sin `debounce`): un catálogo nuevo repite la búsqueda abierta
  y las señas retiradas salen de los resultados; mínimo de 2 caracteres; agrupación por categoría en el dominio. El
  evento `CatalogSearched` sí espera a que la consulta se asiente.
- **Descartado:** FTS de SQLite (más tablas y migraciones para 859 filas); búsqueda en memoria sobre la lista completa
  (duplica el estado fuera de Room); NFD sin marcas a secas (convierte «uña» en «una»); `Collator` en el adaptador
  (ordenaría en memoria lo que Room ya ordena); `debounce` antes de consultar (hace inalcanzable el escenario de RF-005).
- **Motivo:** 859 filas responden en milisegundos y la normalización cumple el caso límite de tildes y mayúsculas.

> **Revisada tras la certificación (2026-10-22, búsqueda por entradas; A-24):** con la glosa y las palabras unidas por un espacio, `LIKE '%q%'` casaba a caballo de dos entradas (catálogo `dbc15dc9`: «no sé» encontraba `senos` por `seno seno`, «lo sé» `facil` por `sencillo sencilla` y «la escuela» `colegio`), contra RF-005. Ahora `normalized` = `SearchNormalizer.searchText(glosa + palabras)`: cada entrada normalizada y unidas por `SearchNormalizer.ENTRY_SEPARATOR`, la tilde combinante U+0301 que `normalize` quita siempre; ninguna consulta normalizada la contiene y `_`, escapado, no la sustituye, así que la consulta tiene que estar dentro de la glosa o de una sola palabra. `FakeSignCatalogRepository` busca con el mismo `searchText`. Las instalaciones existentes pasan a la versión 2 de la base (§6). Descartado: una tabla de entradas con `EXISTS` (más esquema y una migración con código para lo mismo) y un separador de control con una guarda en la consulta (dos sitios que mantener a la par en el adaptador y en el fake). Decidido por delegación de David, con su aprobación del 2026-10-24.

> **Revisada tras la segunda ronda de la certificación (2026-10-22, guion bajo; hallazgo H-17 de la certificación; A-26):** la lista y el detalle muestran la glosa con `displayTitle` (`_` → espacio), pero `normalized` conservaba el `_` y el adaptador lo escapaba en la consulta, así que «frente cuerpo» o «pasta dental» no encontraban nada y la pantalla anunciaba el deletreo. Ahora `SearchNormalizer.searchText` lee el `_` de cada entrada como un espacio y `SearchNormalizer.searchQuery(query)` (normaliza, `_` → espacio y recorta) da la consulta que buscan `RoomSignCatalogRepository` y `FakeSignCatalogRepository`; el separador de entradas no cambia, así que una consulta sigue sin cruzar de una entrada a otra (A-24), y el escape de `%`, `_` y `\` se mantiene. `normalize` y `sortKey` no cambian (el orden de las listas es el mismo). Las instalaciones existentes pasan a la versión 3 de la base (§6). Queda una diferencia menor: el mínimo de 2 caracteres de `SearchSignsUseCase` cuenta el guion bajo, así que «_a» busca «a» mientras « a» no busca (corregida tras la tercera ronda, nota siguiente, A-30). Descartado: dejar el `_` de la consulta como literal (con la columna sin `_` nunca encontraría nada, ni siquiera `frente_cuerpo` escrito tal cual) y cambiar `normalize` (movería `sort_key` sin necesidad). Decidido por delegación de David, con su aprobación del 2026-10-24.

> **Revisada tras la tercera ronda de la certificación (2026-10-22, mínimo de la búsqueda; A-30):** `SearchSignsUseCase` contaba el mínimo de 2 caracteres en `query.trim()`, que conserva el guion bajo, y el repositorio buscaba después `SearchNormalizer.searchQuery`, que lo lee como un espacio: «m_» y «_a» buscaban una letra, y «__» llegaba al repositorio, que no encontraba nada, y la pantalla anunciaba un deletreo que el motor no hace (toma el `_` como separador). Ahora el mínimo se cuenta en `SearchNormalizer.searchQuery(query)`, el mismo texto que busca el repositorio (`:feature:catalog:domain` ya dependía de `:core:common`): «m_», «_a» y «__» quedan en reposo como «m », y «_ma» busca «ma». El repositorio sigue recibiendo lo escrito sin espacios en los extremos y lo normaliza él, y `SearchResult.Empty` lleva ese texto. Descartado: pasar al repositorio la consulta ya normalizada (el aviso de RF-006 y «Traducir “texto”» mostrarían el texto normalizado y no lo escrito). Al revisar el arreglo, el evento `CatalogSearched` (RF-013) seguía filtrando por `query.trim().length`, así que «m_», «__» y « m _ » registraban una búsqueda que no hubo: la regla pasa a `SearchSignsUseCase.searches(query)`, que usan el caso de uso y el `CatalogViewModel`, y el evento sigue llevando la longitud de lo escrito sin espacios en los extremos (A-33). Decidido por delegación de David, con su aprobación del 2026-10-24.

> **Revisada tras la cuarta ronda de la certificación (2026-10-22, búsqueda repetida; A-34):** el evento `CatalogSearched` quitaba los repetidos (`distinctUntilChanged`) después del filtro de `SearchSignsUseCase.searches`, así que comparaba cada búsqueda con la última registrada y no con la consulta asentada anterior: «mama», la X y otra vez «mama» registraban una sola búsqueda aunque se buscó dos veces. Ahora los repetidos se quitan después del `debounce` y antes del filtro: cada consulta asentada que busca se registra, también la misma de antes tras la vacía o tras una que no busca, y solo dos asentadas seguidas iguales sin los espacios de los extremos («mama» y «mama ») cuentan una. Descartado: no quitar repetidos (una consulta que se vuelve a asentar igual, como al añadir un espacio al final, contaría dos veces sin que el usuario cambiara de búsqueda). Decidido por delegación de David, con su aprobación del 2026-10-24.

### D-05: «Reproducir todo» es un solo `Play` con rangos de caracteres por seña

> **Revisada por la 009 (D-02, 2026-10-24):** `EngineWord`, la regla de la palabra que se manda al motor por cada seña (A-02, H-16), vive desde la 009 en `:core:model` (`com.makisimi.core.model.catalog.EngineWord`, `public`), con `EngineWordTest` junto a ella; `PrepareSignPlaybackUseCase` y `PrepareCategoryPlaybackUseCase` la importan de allí y `PackagedCatalogPlaybackTest` sigue en el catálogo. Sin cambio de comportamiento; la spec de la 003 no cambia.

- **Elegido:** `PrepareCategoryPlaybackUseCase` (puro) construye el texto con las primeras palabras unidas por espacio
  y la `CategoryQueue` con el rango de caracteres de cada seña; el ViewModel publica ese intent y solo después llama a
  `PlayTextUseCase`, que envía la orden (el motor simulado emite `Started` dentro de la propia llamada);
  `CatalogPlaybackReducer` resuelve cada `SpanStarted` por el rango que contiene `span.start` (letras deletreadas,
  palabras partidas por el motor o ignoradas caen en su seña), vacía la cola en silencio ante un `Started` de otro
  texto (otra sección tomó el motor) y vuelve al reposo con `Completed`, `Stopped` o un `Failed` de `Play`. «Detener»
  es `stop()`. Una seña suelta sigue el mismo camino con `PrepareSignPlaybackUseCase`.
- **Descartado:** mapear por índice de palabra o por `span.index` (el motor numera señas y letras, no palabras, y parte
  palabras como `frente_cuerpo`); `PlayAppend` seña a seña al recibir `completed` (más eventos, huecos y estado frágil);
  recalcular rangos sobre el texto de un `Started` ajeno (resaltaría filas con los tramos de otra frase); un aviso al
  usuario cuando la cola se vacía por un `Started` ajeno (con el motor real un `Started` tardío de la seña anterior lo
  dispararía sin motivo); un caso de uso que envíe y devuelva la cola a la vez (el intent llegaría tarde con el
  simulado); una orden nueva del motor (fuera del contrato).
- **Motivo:** el motor ya resalta por rangos y la cola de 130 señas de Verbos cabe en un texto de 1 006 caracteres
  (A-04); sin cambios en Unity.

> **Revisada tras la segunda ronda de la certificación (2026-10-22, hallazgo H-16 de la certificación; A-25):** con el motor real, 7 de las 859 señas del catálogo `dbc15dc9` no se signaban: el lematizador del motor deletrea sin tilde «el», «tu», «si», «que» y «te» (`SpelledWithoutAccent`) y lleva «como» a «comer» (`LemmaBeforeHomograph`), y su analizador parte `frente_cuerpo` por el guion bajo. El texto ya no se construye con la primera palabra tal cual: `PrepareSignPlaybackUseCase` y `PrepareCategoryPlaybackUseCase` toman de cada seña la palabra de `EngineWord` (interno de `:feature:catalog:domain`), la primera que el motor no parte (sin espacios, signos de puntuación ni símbolos, guion bajo incluido; si las parte todas, la primera) y, si es una de las que el motor deletrea o lleva a otro lema sin tilde (el, tu, si, mas, se, te, de, aun, que, como, sin distinguir mayúsculas), con la tilde con la que la signa («él», «tú», «sí», «más», «sé», «té», «dé», «aún», «qué», «cómo»), que el motor indexa sin tilde y lleva a la seña de esa glosa. Los rangos de la cola cubren esas palabras, y «Usar en el traductor» añade al borrador la misma palabra que «Reproducir» (RF-012). Con `dbc15dc9` cambia lo que se envía en 6 señas (`el`, `tu`, `si`, `que`, `como` y `te`); `frente_cuerpo` sigue sin alcanzarse (§8). `EngineWord` copia las reglas de `SpanishLemmatizer.cs` y `SignTextParser.cs` de Rimaq, y `PackagedCatalogPlaybackTest` recorre las 859 señas con una copia de esas reglas, para «Reproducir» y para «Reproducir todo». El traductor no cambia: envía el texto del usuario tal cual. Descartado: elegir otra palabra de la seña que el motor sí resuelva (`el`, `si`, `que` y `frente_cuerpo` no la tienen). Decidido por delegación de David, con su aprobación del 2026-10-24.

### D-06: Sincronización en el ámbito de la app, con plazo y sin reintentos en caliente

- **Elegido:** `SyncCatalogUseCase()` siembra (error no fatal si falla), observa `state` del motor (`StateFlow`: un
  `ready` anterior a la siembra también cuenta) y, con `ready`, `catalogVersion` no nula y distinta de
  `repository.version` (incluido `version == null` si la siembra falló), pide el catálogo (las órdenes al motor salen
  con `withContext(dispatchers.main)`, porque los dos gateways se usan desde el hilo principal) y, recibido el primer
  `CatalogReceived` (la orden se envía desde `events.onSubscription`, de modo que la suscripción está registrada antes
  de la orden también entre hilos, porque el simulado responde dentro de la propia llamada), espera a que
  `state.playback` deje de ser `Playing` (reposo o pausa: una frase pausada en el
  traductor no debe bloquear el reemplazo toda la sesión; la cola guarda sus datos y la franja no lee Room) antes de
  `replace` (caso límite: la cola termina con el catálogo viejo); sin respuesta en `CATALOG_TIMEOUT_MILLIS`, con `Failed` de `GetCatalog` distinto de `NotReady`,
  con catálogo sin categorías o con fallo de `replace`, registra `logger.error("catalog", "sync")` y no vuelve a
  intentarlo hasta el siguiente arranque. `NotReady` a `GetCatalog` es «motor sin catálogo incluido» (el simulado) y no
  registra. `CatalogSyncStarter` (`:app`, `single(createdAtStart = true)`) lo lanza en el `CoroutineScope` de la app.
- **Descartado:** sincronizar desde el ViewModel del catálogo (dependería de abrir la sección); reintentar con espera
  (RF-010 pide reintentar en el siguiente arranque); sembrar desde `observeCategories` (dos vías de siembra).
- **Motivo:** RF-009 debe ocurrir aunque el usuario no entre al catálogo, y el ámbito de la app ya existe (001).

### D-07: La cabecera del avatar es estado del ViewModel y una preferencia (enmienda A-16)

- **Elegido:** `AvatarHeaderState` (`Expanded`, `Compact`) en DataStore (`avatar_header_expanded`), que guarda solo el
  estado de la lista. El ViewModel tiene dos valores: `listHeader`, el persistido, y `header`, el mostrado; el detalle
  fuerza `header` a expandida sin escribirlo (el botón puede plegarla allí y tampoco se escribe); enfocar la búsqueda,
  también en el detalle, la compacta y lo guarda como estado de la lista, porque la búsqueda es de la lista (RF-015); y
  salir del detalle, con `BackClicked` o escribiendo en la búsqueda, vuelve a `listHeader`, o a expandida si el motor
  está caído, de modo que el expandido que fuerza el detalle nunca pasa a la lista (segunda revisión de la fase 6: con
  el campo aún enfocado no llega otro `SearchFocused`, y conservar lo mostrado guardaba ese expandido). Cada orden del
  ViewModel a la cabecera lleva un número (`AvatarHeaderUi.request`) que crece aunque no cambie el estado: la cabecera
  obedece cada una, cancela el gesto en curso y cualquier pegado, y no avisa al llegar; si ya anima hacia ese estado,
  sigue con la misma animación sin empezarla de nuevo (dos `SearchFocused` seguidos, al enfocar y al aparecer el
  teclado); `HeaderSettled` lleva la orden
  sobre la que se pegó el gesto y el ViewModel descarta la de una orden anterior (revisión de la fase 6). `CatalogUiState.header` es nulo hasta la primera emisión de la preferencia, para
  que una cabecera guardada compacta no pase por expandida ni el motor reciba torso y luego cara.
  `AvatarHeader` ocupa a todo el ancho el 40 % del alto del área del catálogo (`HeaderMetrics`, función pura con los
  tamaños en píxeles desde `MakiSizes.avatarStrip` y `avatarBubble`) más la franja, o solo la franja con la cara en un
  círculo de `avatarBubble`; el `AvatarSlot` va dentro del área del avatar o del círculo y la franja debajo, nunca
  sobre él, y la franja no pinta fondo opaco bajo el círculo (en `mock` el avatar simulado se dibuja detrás de la
  sección). **Quién anima:** dentro del catálogo anima siempre la cabecera (gesto, pegado, botón, reproducir, buscar,
  detalle, fallo del motor) con `MakiMotion.medium`, publicando `animate = false` mientras sigue el dedo o
  `isRunning`; el anfitrión anima solo los cambios de sección. **Gesto:** el desplazamiento de la lista llega por
  `NestedScrollConnection`: `onPreScroll` consume el desplazamiento hacia arriba hasta plegar la cabecera y, con la
  lista en el principio, el desplazamiento hacia abajo la despliega; en `onPreScroll` la cabecera publica ya el
  rectángulo de `HeaderMetrics.avatarRect(progress)` (antes del layout del fotograma) para que el anfitrión se mida
  con ella; `onPreFling` deja pasar la velocidad a la lista (un lanzamiento que llega al principio no despliega) y
  `onPostFling`, como soltar, pega al estado más cercano (`HeaderMetrics.settle`) con una sola animación; al terminar
  esa animación la cabecera manda `HeaderSettled(expanded, request)`, y solo entonces el ViewModel guarda y pide el encuadre
  (D-12); un `HeaderSettled` igual al estado no escribe ni pide nada. El botón de la franja y la cara (un botón con la
  misma etiqueta) mandan `HeaderToggled`. **Reglas del ViewModel:** `PlaySignClicked`/`PlayAllClicked` expanden antes
  de enviar la palabra; `SearchFocused` (al enfocar el campo y cuando el teclado se hace visible con el campo
  enfocado) compacta y cerrar el teclado no expande; abrir un detalle expande; `Unavailable` expande para que quepa
  «Reintentar» (el `Popup` del escenario necesita `MakiSizes.illustration`, más que el círculo); al terminar la
  reproducción no cambia. **Quién persiste y pide el encuadre:** los cambios que inicia el ViewModel aplican el
  estado y piden el encuadre en el propio intent, antes de cualquier orden al motor (reproducir compacta pide torso y
  después envía la palabra); escriben `listHeader` cuando los inicia el usuario (botón, cara, reproducir, buscar) y no
  cuando los fuerza la app (detalle, fallo del motor); en el detalle solo escribe buscar; el `HeaderSettled` que llega al terminar de obedecer coincide
  con el estado y es no-op. Solo el gesto escribe y pide el encuadre en su `HeaderSettled`. Cuando el ViewModel
  cambia el estado a mitad de un gesto, la cabecera obedece y cancela el gesto; también cuando empieza una
  reproducción con la cabecera a medio plegar, porque entonces el estado del ViewModel (expandida) no cambia. El encuadre solo cambia al llegar a
  un estado (expandida torso, compacta cara). **Teclado:** el área
  del catálogo no cambia con el teclado (edge to edge: tampoco en API 26 a 29, donde `adjustResize` no encoge la
  ventana de una app que dibuja tras las barras; comprobado en API 29 en T39) y las listas y los resultados añaden
  `WindowInsets.ime` como relleno inferior para que su final siga alcanzable mientras se escribe; la franja, compacta
  al enfocar la búsqueda, queda por encima del teclado. **Accesibilidad:** los desplazamientos de TalkBack y los
  de semántica sí llegan por desplazamiento anidado (Compose 1.10 los despacha como entrada del usuario y sin
  lanzamiento al final, así que nunca se pegarían a un estado), pero la cabecera solo sigue un desplazamiento con un
  dedo en pantalla o el lanzamiento que lo sigue (lo observa un `pointerInput` sin consumir nada); con TalkBack la
  cabecera se cambia con el botón (corregido en T38).
- **Descartado:** la ventana flotante de la primera versión (intrusiva: tapaba filas y necesitaba asa, esquinas,
  tamaños, burbuja, margen en la lista y seis acciones de accesibilidad; T30); alturas intermedias en reposo (el
  encuadre del motor es discreto y un avatar a medias no se lee); un `BottomSheetScaffold` con la lista como hoja
  (favorece mirar al avatar frente a navegar el catálogo, que es el uso principal); que el anfitrión anime los cambios
  de estado (la franja y la lista saltarían al instante y la superficie, encima y sin recorte, taparía la franja
  250 ms); persistir el estado forzado del detalle (salir de la app desde un detalle perdería el estado compacto de la
  lista); un valor inicial expandido antes de leer la preferencia.
- **Motivo:** A-16 y A-17; es el patrón de cabecera colapsable de Material, sin superposición: el catálogo deja de
  necesitar `Popup`, `WindowBounds` y el margen de la lista, y TalkBack solo necesita un botón. Hallazgos H-03 y
  H-08 a H-14, H-19, H-22 y H-23 de las auditorías del 2026-10-20.

> **Revisada por la 012 (D-07, D-12, 2026-10-20):** la cabecera publica una escena `Panel` con la esquina inferior izquierda pequeña, que se convierte en el círculo de la cara con el progreso y cuyo tinte va del contenedor de la familia de la categoría al turquesa claro. La franja se compone de una celda transparente para el círculo y una tarjeta cuyo borde calcula `HeaderMetrics` a partir de `avatarRect(progress)`; su alto es el mayor entre `avatarStrip` y su contenido, y el botón de plegar es tonal. La franja mide al menos `avatarStrip` y crece con la letra grande (A-19), hasta el alto intrínseco de su contenido con la celda compacta; para ello `avatarRect` gana el ancho de esa celda (`cellPx`, por omisión el alto de la franja), que no crece con la letra (012 D-07, revisión de su fase 7). El botón de plegar puede usar ya en la T35 `MakiIcons.Ui.chevronUp` y `chevronDown`, y «Detener», `MakiIcons.Ui.stop`, que la 012 dibuja en su bloque 1 (sus T08 y T09). Desde el bloque 3 de la 012 (su T27) no hay barra inferior: el área del catálogo (sobre la que se calcula el 40 %) llega hasta el borde inferior del contenido, la píldora flota encima y las listas terminan con `sectionBottomPadding()`. Lo hacen tareas de la 012 después de la T41 de la 003.

### D-08: Texto hacia el traductor por la ruta tipada, con identificador de navegación

- **Elegido:** `TranslatorRoute(appendText, appendId)`; `appendId` es un número nuevo por navegación; `MainNavHost` lo
  pasa a `TranslateRoute`, que emite `TextAppended(text, id)`; el ViewModel guarda el último id consumido en
  `SavedStateHandle`, añade con espacio al borrador que hubiera (RF-012 y también RF-006: con «Hola» en el borrador,
  «Traducir “xilófono”» deja «Hola xilófono») pasando por `TextLimiter` como `changeText` (recorta a
  `translate_max_chars` y avisa `Trimmed`), abre la hoja y no traduce. `launchSingleTop` conserva el ViewModel, así
  que dos «Usar en el traductor» seguidos con la misma palabra la añaden dos veces y una recreación no la repite.
- **Descartado:** un puerto compartido «borrador pendiente» en `:core:model` (estado global para un solo caso); que el
  catálogo conozca el traductor (P2); deduplicar por texto (perdería la segunda adición legítima); sustituir el
  borrador (RF-012 pide añadir al final).
- **Motivo:** `:app` ya resuelve la navegación entre features; el texto viaja en proceso y no se registra (RNF-004).
- **Nota (revisión de hallazgos, 2026-10-22):** `navigateToTranslator` no usa `restoreState`, a propósito, aunque
  `navigateToSection` sí. Cada cambio de sección deja la clave del traductor en el mapa de estados guardados de
  `NavController`; con `restoreState` la navegación toma la rama de restauración e ignora los argumentos nuevos, y el
  texto no llegaría al borrador (hallazgo de T27, commit `5ad1933`). `popUpTo(start) { saveState = true }` y
  `launchSingleTop` sí se mantienen: el traductor es el destino inicial y su única entrada conserva el ViewModel.

### D-09: Vistas del catálogo como estado, no como rutas

- **Elegido:** `CatalogUiState.view` (categorías, categoría, detalle, búsqueda) en el ViewModel con la vista y la consulta
  en `SavedStateHandle`; `BackHandler` en la Route manda `BackClicked`. «Usar en el traductor» solo en el detalle
  (RF-007); las filas llevan reproducir (RF-002). Desde la revisión tras la certificación (2026-10-22, A-23): «atrás»
  desde el detalle vuelve a `from` salvo que ya no exista: una categoría que el catálogo no tiene o una búsqueda cuya
  consulta se borró con la X llevan a las categorías. Si un catálogo nuevo retira la seña del detalle abierto o
  restaurado (versión no nula y seña nula), la pantalla sale del detalle como con «atrás»; con la versión nula espera a
  la siembra. Solo se reproduce una seña que está a la vista (lista, detalle o resultados).
- **Descartado:** un `NavHost` anidado dentro de la feature (rutas que `:app` no ve, estado de la ventana repartido).
- **Motivo:** P4 (una entrada, un estado) y la cabecera del avatar debe sobrevivir a todas las vistas.

> **Revisada tras la segunda ronda de la certificación (2026-10-22, hallazgo H-18 de la certificación; A-27):** «versión no nula y seña nula» no basta para dar la seña por retirada: con Room, `catalog_meta` y `signs` se invalidan por separado y sus consultas se repiten sin orden fijo tras la transacción, así que la versión de la siembra podía llegar antes que la seña y sacar al detalle restaurado a su categoría. Ahora una seña nula junto a una versión no nula se confirma con una lectura nueva (`observeSign(id).first()`), que empieza después de ver la versión y ve el catálogo entero que la trajo, porque Room confirma la transacción antes de avisar; solo si también es nula se sale del detalle. `SignCatalogRepository.observeSign` documenta que cada suscripción empieza leyendo lo guardado, como hacen el adaptador de Room y el fake. Descartado: esperar a «la emisión de la seña posterior a la versión» (ninguna emisión dice a qué versión corresponde) y un método nuevo en el puerto para leer una seña (haría lo mismo que `first()`). Decidido por delegación de David, con su aprobación del 2026-10-24.

### D-10: `sync_catalog.py` comprueba la versión contra el módulo sincronizado

- **Elegido:** el script copia `docs/android/catalog.json` del repositorio Unity y busca en los archivos de
  `core/unity/unityLibrary/src/main/assets/bin/Data` (sin `jniLibs`) el fragmento `"version":"<v>"` seguido, en menos
  de 80 caracteres, de `"apiVersion"`: el catálogo va como `TextAsset` en claro con `language` entre ambos (comprobado
  hoy con `dbc15dc9`). Si no está, falla con código 2 y no copia; avisa si el archivo supera 300 KB. `sync_unity.py`
  avisa al terminar si el catálogo empaquetado no coincide con el módulo recién sincronizado.
- **Descartado:** fiarse de la versión del repositorio Unity (el módulo puede ser de otro commit); comparar con la
  versión que el motor anuncia en ejecución (haría falta un dispositivo).
- **Motivo:** RF-011 pide que la primera versión mostrada coincida con la del módulo. Una exportación con assets
  comprimidos daría un falso negativo: se documenta en el script.

### D-11: Pruebas instrumentadas en el adaptador Room

- **Elegido:** `AndroidLibraryConventionPlugin` fija `testInstrumentationRunner`; `RoomSignCatalogRepositoryTest` corre
  con una base en memoria desde `:core:database` (`./gradlew :core:database:connectedDebugAndroidTest`) con
  `androidx.test:runner` (donde vive `AndroidJUnitRunner`; en `:app` llega por Espresso), `androidx.test.ext.junit` y
  `kotlinx-coroutines-test`; el comando de `verification-metadata.xml` de
  `docs/arquitectura.md` incluye `:core:database:assembleDebugAndroidTest`.
- **Descartado:** probar el repositorio desde `:app` (las clases del adaptador son `internal`); Robolectric (fuera del
  stack).
- **Motivo:** la consulta, la siembra y el reemplazo son lo que puede fallar en Room y se prueban contra SQLite real.

### D-12: Disponibilidad del motor y encuadre como casos de uso propios

- **Elegido:** `ObserveEngineAvailabilityUseCase` (patrón de 002 D-03, con el mismo plazo) alimenta
  `CatalogUiState.engine` y una etiqueta persistente; `ApplyCatalogFramingUseCase` envía `setFraming` con el encuadre que le pasa el
  ViewModel (`AvatarHeaderState.framing`: expandida → torso, compacta → cara; A-16) sin tocar la preferencia, y sin
  encuadre envía el guardado; el ViewModel lo invoca en `Entered`, en cada cambio de estado de la cabecera (en el propio intent cuando lo inicia él, y en
  `HeaderSettled` cuando lo inicia el gesto; un `HeaderSettled` que coincide con el estado no lo invoca) y en `Left` (intents que la
  Route emite desde un observador de ciclo de vida), en `viewModelScope`.
- **Descartado:** que el ViewModel lea `SignAvatarGateway` (P4); que la Route llame al caso de uso (P4); reutilizar
  `SyncEnginePreferencesUseCase` de 002 (P2 y además reaplicaría la preferencia).
- **Motivo:** RF-004 pide el motivo visible en los dos estados y A-12, adaptada por A-16, fija el encuadre por estado.

> **Revisada el 2026-10-22 (hallazgo de la certificación: el plazo del catálogo empezaba al abrirlo y un `Failed` anterior se perdía):** la disponibilidad deja de calcularse en el caso de uso. El puerto `EngineAvailabilityMonitor` (`:core:model`, con `EngineAvailability { Loading, Ready, Unavailable }`, que sustituye a `CatalogEngineAvailability`) lo implementa `GatewayEngineAvailabilityMonitor` en `:app`, que Koin crea al arrancar (`engineAvailabilityModule`, `createdAtStart`, en el ámbito de la app, como `CatalogSyncStarter`). Se suscribe a `gateway.events` dentro de su constructor, porque los eventos no se repiten a quien llega tarde, y guarda un estado: `Loading` hasta el primero de: listo, un `Failed` antes de listo o `ENGINE_READY_TIMEOUT_MILLIS` contado desde el arranque; tras `Unavailable` vuelve a `Ready` si el motor llega a estar listo («Reintentar» del escenario), y una vez listo no vuelve atrás. `ObserveEngineAvailabilityUseCase(monitor)` solo expone ese estado: abierto después de un fallo o del plazo, el catálogo dice «El avatar no está disponible» en el acto y su cabecera compacta entra expandida, sin guardarlo, para que quepa la tarjeta de error del escenario. Antes, la franja decía «El avatar se está preparando» hasta 15 s junto a esa tarjeta. El reloj empieza al arrancar Koin y el del escenario en su primera composición: la diferencia es el arranque de la Activity. El escenario y el traductor no cambian. Pruebas: `GatewayEngineAvailabilityMonitorTest` (`:app`, JVM), `ObserveEngineAvailabilityUseCaseTest`, `CatalogViewModelTest` «un fallo del motor antes de abrir el catálogo se ve en el acto», `KoinGraphTest` «la disponibilidad del motor se crea al arrancar la app» y `CatalogEngineStatesTest` «si el motor cae antes de abrir el catálogo al entrar se ve no disponible y la cabecera se expande», que carga un monitor nuevo sobre su fake. La 004 (su D-16) puede reutilizar este monitor en lugar de uno propio. Decidido por delegación de David, con su aprobación del 2026-10-24.

> **Revisada por la 004 (D-17, 2026-10-22):** `CatalogViewModel` vuelve a invocar `ApplyCatalogFramingUseCase` con el encuadre de la cabecera cuando la disponibilidad pasa a `Ready` con la sección a la vista y la cabecera conocida, porque desde la 004 la vía de la app (`SyncEngineSettingsUseCase`) pide el encuadre guardado al arrancar y, con el motor cargando, el adaptador lo retiene. El repetido sale el último porque los dos adaptadores entregan en orden de llegada lo que retienen, también lo que se pide durante la publicación de listo. Lo prueban `CatalogViewModelTest` («al pasar el motor a listo vuelve a pedir el encuadre de la cabecera» y «fuera del catálogo el paso a listo no pide encuadre») y las pruebas de orden de llegada de los adaptadores. La spec de la 003 no cambia.

## 8. Riesgos

| Riesgo | Impacto | Mitigación |
|--------|---------|------------|
| Con la superficie encima, una mano del avatar tapa un botón de la franja, un aviso, el error del escenario o la insignia de entorno | Botón, aviso, «Reintentar» o insignia ocultos un instante | La franja de la cabecera queda fuera del rectángulo del avatar; flotantes, lápiz, avisos, indicador, error e insignia en `Popup` medidos con su contenido; `TranslatorControlsTest`, `MainActivityMockTest` (insignia en su `Popup`) y `AvatarHeaderTest` los comprueban durante la reproducción |
| Un `Popup` intercepta los toques de todo su rectángulo y las pruebas de Compose no lo notan (`performClick` inyecta en la ventana del nodo) | «Reintentar» que no responde al dedo | Ningún `Popup` se mide con el hueco; la prueba de «Reintentar» inyecta el toque por el sistema (`GeneralClickAction` de Espresso), y la primera fase lo comprobó con `unityDevDebug` |
| El desplazamiento anidado se traga el gesto, un lanzamiento despliega la cabecera o esta tiembla al soltar | Pliegue a saltos, lista que no se mueve o cabecera que se abre sola | `onPreScroll` solo consume lo que la cabecera puede absorber y el resto va a la lista; `onPreFling` no despliega; `onPostFling` y soltar pegan con una sola animación al estado más cercano; `AvatarHeaderTest` («soltar a medias…») y grabación a 15 fotogramas por segundo en la certificación |
| La superficie de Unity cambia de tamaño en cada fotograma del gesto, el anfitrión lee el rectángulo un fotograma tarde y la superficie (encima y sin recorte) tapa la franja mientras se pliega | Tirones, negro o franja tapada durante el gesto; el spike y T30 solo midieron animaciones de 250 ms y arrastres a tamaño fijo | La cabecera pasa a su `AvatarSlot` el rectángulo de `HeaderMetrics.avatarRect(progress)` como `frameOverride` en `onPreScroll`, antes del layout, y `AvatarHost`, con `animate = false`, lo aplica directamente en su `layout` (la corrutina del `Animatable` corre después del fotograma; `snapTo` solo sincroniza para la siguiente animación), de modo que anfitrión y cabecera se miden en el mismo fotograma; T39 graba el pliegue por desplazamiento fotograma a fotograma. Plan B si tiembla o tapa: durante el gesto el avatar conserva el rectángulo expandido y solo la lista avanza; al cruzar el umbral la cabecera se pliega con una sola animación |
| Cambiar el alto de la cabecera cada fotograma remide la `LazyColumn` entera | Saltos al plegar sobre Verbos (130 filas) | Filas con `key` y tamaño fijo; RNF-001 se mide plegando Verbos, no solo desplazándola; si salta, plan B anterior |
| Con el teclado abierto el final de las listas queda bajo el teclado | Última fila o último resultado inalcanzables mientras se escribe | Relleno inferior `WindowInsets.ime` en las listas; `CatalogFlowTest`: «con el teclado abierto la última fila de los resultados se pulsa» |
| `SyncCatalogUseCase` corre en el ámbito de la app (`dispatchers.default`) y los gateways solo admiten órdenes desde el hilo principal | Cola de órdenes corrompida o `NotReady` espurio | Las órdenes salen con `withContext(dispatchers.main)` (D-06); prueba «la orden no sale hasta que corre el dispatcher main» con `TestDispatcherProvider` |
| Durante el fundido del `NavHost` conviven dos huecos y el saliente borra el rectángulo tras publicar el entrante | Salto al rectángulo mínimo en la transición que mide RNF-006 | `AvatarFrameState` guarda los huecos vivos por orden de entrada: manda el último que entró aunque el saliente siga publicando (su cabecera puede estar animando), solo el dueño borra su rectángulo y, si era el que mandaba, vuelve el anterior vivo (revisión de la fase 6; `AvatarFrameStateTest`); `AvatarHeaderTest` cambia de sección y vuelve sin saltos; grabación en la certificación |
| El motor coloca la cámara con el aspecto del visor que tiene al recibir `SetFraming` (`AvatarFraming.Frame` de Rimaq) y no reencuadra al cambiar de tamaño | Un encuadre pedido con el rectángulo del traductor queda mal en la cabecera del catálogo (se ve el cuerpo entero en pequeño) y el restaurado al salir queda cortado en el traductor (T39 lo vio con el motor real) | `UnityAvatarView` pide al gateway `refitFraming()` mientras la superficie cambia de tamaño, como mucho una vez por fotograma del motor en reposo (100 ms), y otra vez 300 ms después del último cambio (`RefitOnResize`, segunda revisión de la fase 6): el adaptador reenvía el último encuadre pedido (`UnitySignAvatarGatewayTest`: «reajustar el encuadre reenvía el último pedido»; `RefitOnResizeTest`: «un cambio de tamaño reencuadra en el acto y otra vez al asentarse», «una ráfaga de cambios reencuadra como mucho una vez por fotograma del motor y una vez al final», «un layout del mismo tamaño no reencuadra»); `UnityAvatarView` falla en el acto si el gateway no es el del motor real; se propone a Rimaq reencuadrar al cambiar el aspecto. Queda un tirón en los cambios de sección (el encuadre nuevo llega antes de que el rectángulo se mueva, `evidencia.md`), por medir en la T53 de la 012 |
| En el flavor `mock` el avatar simulado queda detrás de la sección | Si algo de la sección pintara sobre el rectángulo taparía la silueta simulada | Ninguna sección pinta fondo opaco dentro de su hueco (D-01); `clipToBounds` en el anfitrión; con la cabecera nada se superpone; `AvatarHeaderTest` comprueba que `UiTestTags.AVATAR_SURFACE` queda dentro del rectángulo de la cabecera en los dos estados |
| El `Popup` de los flotantes queda por encima de la hoja modal si se desmonta y vuelve a montar | Botones sobre la hoja | Los `Popup` se componen siempre mientras la pantalla exista; `TranslatorFlowTest` abre la hoja y comprueba que los flotantes no responden encima |
| TalkBack lee los `Popup` como otras ventanas y el orden confunde | Lectura desordenada | Comprobación manual con TalkBack en la certificación; si confunde, columna fuera del rectángulo (alternativa del spike) |
| Animar el rectángulo hace que Unity reciba muchos cambios de tamaño seguidos | Fotogramas perdidos durante 250 ms | Probado en el spike sin negro ni errores; `MakiMotion.medium` es un solo valor; RNF-006 se mide con grabación |
| Un rectángulo muy pequeño (cara de la franja compacta, `strokeThin` sin sección) hace que Unity destruya o recree la superficie | Vuelve el problema de readjuntar | Nunca 0 dp; comprobación con `unityDevDebug` al plegar y en Ajustes en la primera fase; si falla, mínimo mayor y la cara compacta pasa a imagen estática |
| Room y KSP entran por primera vez con AGP 9.4 y Kotlin 2.2.10 | La compilación no arranca | Versiones de la constitución en el catálogo; `verification-metadata.xml` regenerado con el procedimiento de `docs/arquitectura.md` ampliado; `RoomPluginBuildTest` en la primera fase |
| La siembra inicial (859 filas) tarda en un teléfono lento | Carga visible al abrir el catálogo | Transacción única en `io`; `loading` hasta la primera versión; medido en el moto g84 (objetivo < 300 ms) |
| El lematizador del motor deletrea o lleva a otro lema una palabra del catálogo sin tilde (`SpelledWithoutAccent`: el, tu, si, mas, se, te, de, aun, que; `LemmaBeforeHomograph`: como → comer; `SpanishLemmatizer.cs` de Rimaq; contrato l. 99) | Con el motor real, «Reproducir» deletreaba `el`, `tu`, `si`, `que` (Preguntas y pronombres) y `te` (Comida) y signaba «comer» con `como`, mientras la fila decía «Reproduciendo», y «Usar en el traductor» llevaba al borrador la misma palabra sin tilde (hallazgo H-16 de la certificación) | `EngineWord` envía la forma con tilde («él», «tú», «sí», «qué», «té», «cómo»…), que el motor indexa sin tilde y lleva a su seña; la usan «Reproducir», «Reproducir todo» y «Usar en el traductor» (D-05, A-25). `PackagedCatalogPlaybackTest` recorre las 859 señas con una copia de las reglas del motor: si el motor las cambia, se actualizan `EngineWord` y esa copia. Seguimiento en Rimaq: avisar a la app si cambian `SpelledWithoutAccent`, `LemmaBeforeHomograph` o los separadores, que el catálogo traiga las glosas con tilde (A-14) y que el generador avise de toda glosa que su lematizador no lleve a su seña. El reductor sigue el rango (no la glosa) y la certificación compara `span.gloss` con las glosas con `unityDevDebug` |
| El motor parte palabras con guion bajo (`frente_cuerpo`) o recorta el texto de «Reproducir todo» | Una seña cuyas palabras llevan todas separadores no se signa como tal (`frente_cuerpo` signa `delante` y después `cuerpo`); posición desplazada; y las otras 17 palabras con guion bajo del catálogo `dbc15dc9` (`pasta_dental` en `dentifrico`, `hablar_decir` en `decir`, `cara_rostro` en `rostro`…), que la fila y el detalle muestran con espacio como palabras que activan su seña (A-29), no la activan en el traductor, escritas con espacio o con guion bajo: «pasta dental» se deletrea y «hablar decir» deletrea «hablar» y signa decir (tercera ronda de la certificación, A-32) | `EngineWord` elige la primera palabra sin separadores; si no hay ninguna (`frente_cuerpo`, la única en `dbc15dc9`) envía la primera y el motor signa sus partes: limitación conocida en `PackagedCatalogPlaybackTest` (A-25), con seguimiento en Rimaq (una glosa sin separadores que no choque con otra seña, o que su analizador no parta un tramo con guion bajo que exista entero en el catálogo). Las 17 palabras con guion bajo de otras señas se siguen mostrando, porque son las palabras del catálogo (RF-007): sus señas se reproducen con otra palabra (A-25) y la limitación queda aceptada por delegación de David, con su aprobación del 2026-10-24 (A-32), con el mismo seguimiento, que debe cubrir también la palabra escrita con espacio, o que el catálogo deje de traerlas como palabras. Los rangos por caracteres (D-05) absorben la partición; si `started.text` no es el enviado, la cola se vacía en silencio; seguimiento también para «10» en Saludos |
| Un catálogo nuevo da la misma palabra o el mismo id a dos señas | El índice del motor (`SignLibrary.Register` de Rimaq: `_signs[key] = sign`) se queda sin avisar con la última seña que carga: «Reproducir» en la otra la signaría mientras su fila dice «Reproduciendo», el síntoma de H-16, y la copia de las reglas de `PackagedCatalogPlaybackTest`, que solo mira las palabras de la propia seña, no lo veía (tercera ronda de la certificación). `dbc15dc9` no comparte ninguna clave | `PackagedCatalogPlaybackTest`: «ninguna palabra ni id del catálogo empaquetado activa dos señas distintas» falla con la clave y las señas que la comparten en cuanto `sync_catalog.py` copia un catálogo así; no modela cuál gana, porque el motor no carga sus archivos en el orden del catálogo. Seguimiento en Rimaq: que su generador avise de las glosas repetidas |
| Glosas y palabras sin tildes en el catálogo actual (A-14) | Textos sin tilde en la interfaz | Se muestran tal cual; búsqueda normalizada; seguimiento en Rimaq; las pruebas usan los textos reales |
| El catálogo del motor difiere del empaquetado en categorías (más o menos) | Vistas con datos viejos hasta aplicar | `replace` es transacción y los `Flow` de Room reemiten; la categoría abierta que desaparece vuelve a la lista, la seña abierta que desaparece sale del detalle a su categoría (o a la lista), la búsqueda abierta se repite con la versión nueva y una seña retirada no se reproduce (A-23) |
| El texto de «Traducir “texto”» queda en el argumento de navegación | Texto en la pila de navegación guardada | Solo en memoria del proceso y `SavedStateHandle` (como `field_text` en 002); nunca a registros ni analítica |
| La cabecera expandida deja poca lista en un teléfono bajo (5,5 pulgadas) | Pocas filas visibles sin plegar | La primera vez entra expandida pero el primer desplazamiento la pliega; `HeaderMetrics` usa el 40 % del área real del catálogo, no de la pantalla; comprobación en el AVD de 5,5 pulgadas |
| Android rechaza o pinta mal una ventana `Popup` de 0 × 0 (anfitrión de avisos sin aviso) | Aviso invisible o excepción | Comprobación en la primera fase; si falla, ese `Popup` se compone solo mientras hay un aviso |

## 9. Estrategia de pruebas

- **Unitarias (JVM, `./gradlew test`):** `:core:common` (`SearchNormalizerTest`), `:core:model`
  (`AvatarHeaderStateTest`), `:core:datastore` (`PreferenceCodecsTest`, `DataStoreUserPreferencesRepositoryTest`),
  `:core:designsystem` (`MakiTokensTest`: «avatarStrip mide 64 dp», «avatarBubble mide 56 dp»), `:feature:catalog:domain` (una
  clase por caso de uso y por reductor, `AvatarHeaderUseCasesTest` para los dos de la cabecera, con
  `FakeSignCatalogRepository`, `FakeSignAvatarGateway`, `FakeUserPreferencesRepository`, `FakeAnalyticsTracker`,
  `FakeAppLogger` y `TestDispatcherProvider` con dispatchers distintos; `SyncCatalogUseCaseTest` con tiempo virtual para el plazo y la espera al reposo, y con el hilo de las órdenes; `PrepareSignPlaybackUseCaseTest`, `PrepareCategoryPlaybackUseCaseTest`, `PackagedCatalogPlaybackTest` (desde la segunda ronda de la certificación, el catálogo empaquetado con las reglas del motor, A-25, y desde la tercera, sin palabras ni id compartidos por dos señas), `PlayTextUseCaseTest`, `ObserveCatalogVersionUseCaseTest`, `ObserveEngineAvailabilityUseCaseTest`, `SearchSignsUseCaseTest` y `ObserveCategoriesUseCaseTest` (desde la segunda ronda de la certificación, H-19, comprueban el orden con un repositorio local de la prueba que no ordena, porque `FakeSignCatalogRepository` ordena como Room), `CatalogPlaybackReducerTest`, `ApplyCatalogFramingUseCaseTest`, `TrackCatalogUseCaseTest`),
  `:feature:catalog:presentation` (`CatalogViewModelTest` con `MainDispatcherRule`: vistas, carga, búsqueda con
  cancelación y repetida con un catálogo nuevo, salida del detalle de una seña retirada, «atrás» y la X de la búsqueda,
  motor, reproducción con el intent antes de la orden y «n de m», cabecera, encuadre en `Entered`/`Left`,
  efectos; `CatalogUiMappingTest`; `HeaderMetricsTest`), `:core:database` (`CatalogJsonTest` con el archivo real y,
  desde la revisión de D-04, `CatalogEntitiesTest` y, desde A-26, `RoomSignCatalogRepositorySearchTest`), `:core:testing` (`FakesTest`),
  `:core:datastore` (`PreferenceCodecsTest`), `:core:analytics` (`AnalyticsEventMapperTest`), `:core:signavatar` (`UnityPlayerHolderTest` con `FakeUnityBackBridge`, que solo instala y retira el puente: `WindowUnityBackBridge` no tiene prueba automática y va en la lista manual de abajo; `RefitOnResizeTest` con reloj y programación inyectados, `UnitySignAvatarGatewayTest` con `refitFraming` y la reunión de trozos; la llamada desde `UnityAvatarView` no tiene prueba automática y también va en la lista manual), `:feature:stage`
  (`SetAvatarBackgroundUseCaseTest`, `StageViewModelTest` con `BackgroundRequested`), `:feature:translate:presentation`
  (`TextAppended`), `:app` (`KoinGraphTest` y, desde la revisión de D-12, `GatewayEngineAvailabilityMonitorTest` con
  tiempo virtual), `build-logic` (`RoomPluginBuildTest`) y
  `python -m unittest discover -s tools/tests` (`test_sync_catalog.py`, `test_sync_unity.py`).
- **Integración (dispositivo, motor simulado):** `./gradlew :core:database:connectedDebugAndroidTest`
  (`RoomSignCatalogRepositoryTest` y, desde la revisión de D-04, `MakiDatabaseMigrationTest`) y `./gradlew :app:connectedMockDevDebugAndroidTest` (`CatalogScreenTest` con
  estados fijos y `LocalAvatarFrameState` por defecto, `CatalogFlowTest` con el motor simulado y su retraso,
  `AvatarHeaderTest`, `TranslatorAppendTest`, y los existentes adaptados: flotantes en `Popup`, escenario sin velo e
  indicador en `Popup`; `CatalogEngineStatesTest` y `StageErrorPopupTest` nuevos, que sustituyen el gateway por
  `FakeSignAvatarGateway` con `loadKoinModules(allowOverride = true)` antes de lanzar la Activity
  (`createEmptyComposeRule` y `ActivityScenario.launch` en la propia prueba), porque el simulado está listo antes de que
  la Activity pinte; `ConfigurationChangeTest` y `MainActivityMockTest`
  siguen demostrando un solo escenario y la insignia en su `Popup`; la reunión de trozos la demuestra `UnitySignAvatarGatewayTest`, entre las unitarias). Los toques sobre «Reintentar» se inyectan por el sistema con Espresso
  (`onView(isRoot()).perform(GeneralClickAction(Tap.SINGLE, coordenadas de pantalla del nodo, Press.FINGER, …))`),
  porque `performClick` no atraviesa el orden de ventanas.
- **De extremo a extremo / manual (primera fase y certificación):** `unityDevDebug` en el moto g84: la lista bajo la
  cabecera expandida y la cara en la franja compacta, pliegue y despliegue con el dedo y con el botón, rectángulo mínimo
  en Ajustes, deletreo legible en la cabecera expandida, «Reproducir todo» de Colores con «n de m» en la franja (y
  comparación de `span.gloss` con las glosas; desde A-25, «Reproducir» en `el`, `tu`, `si`, `que`, `como` y `te` llega como un `span` de seña con su glosa), sincronización con una versión distinta (motor con catálogo nuevo),
  grabación de las transiciones a 15 fotogramas por segundo sin negro (RNF-006: traductor ↔ catálogo y expandida ↔
  compacta), TalkBack con el botón de la cabecera y el orden de ventanas de los `Popup` (RNF-005), teclado abierto con
  la cabecera compacta, «Atrás» con el motor real (`WindowUnityBackBridge`, solo en Android 15, en el moto g84; por debajo de API 33, sin comprobar; sin prueba automática: cierra el teclado
  abierto, vuelve del detalle a la lista y de una categoría a las categorías), el reencuadre al cambiar de tamaño con el motor real (`UnityAvatarView`, sin prueba automática: el encuadre pedido en el traductor, en la cabecera expandida y en la compacta, y al volver; `evidencia.md`, segunda revisión de la fase 6, `fase6-11` a `fase6-15`), tamaño del archivo empaquetado (RNF-003) y `sync_catalog.py` con y sin la versión en el módulo.
  Sin apaisado (A-17).

## 10. Cumplimiento de la constitución

| Principio | Cómo lo cumple este plan |
|-----------|--------------------------|
| P1 | `:feature:catalog:domain` es `makisimi.jvm.library`; `SignCatalogRepository`, los tipos del catálogo, `AvatarHeaderState`, el plazo y los eventos nuevos viven en `:core:model`; `SearchNormalizer` en `:core:common` (solo JDK); Room, DataStore y Compose quedan en adaptadores y presentación |
| P2 | El catálogo no conoce al traductor ni a los adaptadores: «Usar en el traductor» es un efecto que `:app` convierte en navegación; `AvatarSlot` y `AvatarFrameState` están en `:core:ui`; el patrón de disponibilidad del motor se repitió en el dominio del catálogo en vez de importarlo de 002 y, desde la revisión de D-12, es un puerto de `:core:model` (`EngineAvailabilityMonitor`) que implementa `:app`; `audit_modules.py` y `check_forbidden_imports.py` en cada tarea |
| P3 | Solo `SignAvatarGateway`; el archivo empaquetado se lee en `:core:database`; las instrumentadas corren con el flavor `mock`; en `:core:signavatar` cambian el orden de la superficie (D-02), el callback de «Atrás» por encima del de Unity (`UnityBackBridge`, `5227dfc`) y el reajuste del encuadre al cambiar el visor (`UnitySignAvatarGateway.refitFraming` y el parámetro `gateway` de `UnityAvatarView`, `024abca`; su cadencia, `RefitOnResize`, y el `checkNotNull`, `4f90767`), sin tocar el contrato del motor; la regla de recursos de `407934f` es de la 012 (enmienda 1.1.1). Esta fila se completó por el hallazgo H-34 de la certificación del 2026-10-22 (no el H-34 de la tercera ronda de las auditorías del 2026-10-19, «la ventana consume los toques», §11): antes decía que el único cambio era el orden de la superficie |
| P4 | `CatalogContract` con estado inmutable (`ImmutableList`), `onIntent` única entrada (incluidos `Entered` y `Left`), efectos de un solo uso; el ViewModel solo recibe casos de uso (la versión del catálogo por `ObserveCatalogVersionUseCase`) y `SavedStateHandle`; la Route no llama a casos de uso; `CatalogScreen` pública y sin estado |
| P5 | Componentes `Maki*` existentes; tokens nuevos `MakiMotion`, `MakiSizes.avatarBubble` y `MakiSizes.avatarStrip`; `strokeThin` para el rectángulo mínimo; sin literales en features ni en `:app`; `check_design_tokens.py` |
| P6 | `PlayRequest`, `PlaybackIntent`, `SearchResult`, `CatalogPlayback` y `EngineAvailability` son valores; `seedIfEmpty`/`replace` devuelven `AppResult`; `search` y los `Flow` del repositorio capturan `SQLiteException` e `IOException` (nunca `Exception` a secas; `CancellationException` se relanza), los registran y devuelven vacío o versión nula; los fallos del motor llegan como `SignAvatarEvent.Failed` y se reducen por orden; la sincronización falla como `AppLogger.error` sin excepción |
| P7 | `room`, `ksp` y `androidx-test-runner` entran en `gradle/libs.versions.toml` (las dos primeras con las versiones de la constitución), con sus alias de plugin; `makisimi.android.room` concentra la configuración; `check_versions.py` |
| P8 | Analítica con identificadores y longitudes (RF-013, RNF-004); el texto buscado no sale del proceso; sin permisos nuevos ni reglas de R8 propias (Room trae las suyas); `audit_security.py` |
| P9 | Sin configuración nueva; el límite de 300 KB es una comprobación del script, no un valor en tiempo de ejecución |
| P10 | Spec 003 aprobada (A-05 a A-11) antes de este plan y A-12 a A-15 con la frase de órdenes y eventos aprobadas y commiteadas junto con este plan; A-16 y A-17 (enmienda del 2026-10-20, constitución 1.1.0) aprobadas antes de la segunda versión de D-07 y D-12; D-01 y D-02 anotados en 002 (A-19) y 001 (A-13); A-20 de 002 viaja con el código que la implemente; las aclaraciones A-20 a A-24 de la 003 y las revisiones de D-04, D-08, D-09 y D-12 tras la certificación del 2026-10-22, por delegación de David y con su aprobación del 2026-10-24 (tareas T42 a T49); tras la segunda ronda de la certificación, igual, A-25 (nota de D-05), A-26 (nota de D-04 y versión 3 de la base), A-27 (nota de D-09), A-28 y A-29 (tareas de la fase 8); tras la tercera, igual, A-30 y A-33 (nota de D-04), A-31 y A-32 (tareas de la fase 9). Salvedad (hallazgo H-20 de la segunda ronda): en los arreglos de la primera ronda, A-23 y A-24 llegaron en `96201e6`, un commit solo de documentación, después de su código (`74667a2` y `fe5aa25`); se acepta como historia por delegación de David, con su aprobación del 2026-10-24, porque corregirlo exigiría reescribir `develop`. Desde los arreglos de la segunda ronda (fase 8), y también en los de la tercera (fase 9), cada cambio de la especificación viaja en el mismo commit que su código; tareas con prueba primero; Conventional Commits |

## 11. Auditoría de consistencia

<!-- La rellena la auditoría (puerta 2). El plan no se aprueba sin «APROBADA». -->

**Resultado:** APROBADA (con menores; la enmienda A-16/A-17 del 2026-10-20 se auditó en tres rondas más, E-01 a E-39, incorporadas)
**Fecha:** 2026-10-20 (primera aprobación, 2026-10-19)

**Primera ronda (2026-10-19): RECHAZADA.** Cinco bloqueantes y doce menores, incorporados: H-01 encuadre por tamaño y
burbuja (A-12, A-13, D-12), H-02 disponibilidad del motor como caso de uso (D-12), H-03 sin `debounce` (D-04), H-04
indicador y error del escenario visibles (resuelto al final con `Popup`, D-01), H-05 rangos de caracteres (D-05), H-06
plazo y filtro de `Failed` (D-06), H-07 `SearchNormalizer` en `:core:common` con ñ (D-04), H-08 `appendId` y A-20
(D-08), H-09 contratos de reproducción y ventana (§5), H-10 siembra única, carga y `AppResult` (D-03, D-06), H-11
build (§3), H-12 árbol y pruebas (§3), H-13 `Popup` siempre compuesto y avisos dentro (D-02, §8), H-14 límites y
rectángulo mínimo (D-07), H-15 comprobación del script (D-10), H-16 datos sin tildes (A-14, §8), H-17 `invoke` y
alcance (§5, D-09).

**Segunda ronda (2026-10-19): RECHAZADA.** Un bloqueante y doce menores, incorporados: H-18 burbuja sin toque ni
accesibilidad con el anfitrión encima → anfitrión debajo e indicador y error del escenario en `Popup` (D-01, D-07);
H-19 toques bajo el rectángulo (D-01, §8); H-20 error bajo los píxeles del avatar (`Popup`, D-01); H-21 `Started` de
otro texto y `Failed` solo de `Play` (D-05); H-22 intent antes de la orden (§3, D-05); H-23 `Entered`/`Left` como
intents (D-12); H-24 quién anima (D-01, D-07); H-25 `sortKey` con ñ y `ESCAPE` (D-04, §6); H-26 tokens `avatarBubble`
y `strokeThin` (§3, P5); H-27 `RoomPluginBuildTest`, `StageViewModel` y dependencias de `:core:database`, `WindowBounds`
en JVM (§3); H-28 «Acerca de» por 005, RF-006 añade al borrador, frase de órdenes de la spec (§4, D-08); H-29 patrón del
script y `catalogVersion` nula (D-06, D-10); H-30 aprobación y commit de A-12 a A-14 antes de aprobar el plan.

**Tercera ronda (2026-10-19): RECHAZADA.** Dos bloqueantes y trece menores, incorporados: H-31 `ObserveCatalogVersionUseCase`
(P4); H-32 preparación pura del intent y envío aparte (`Prepare*` + `PlayTextUseCase`, D-05); H-33 región viva del escenario
dentro del `Popup` (D-01); H-34 la ventana consume los toques (D-07); H-35 sin aviso al vaciar la cola (D-05, §8); H-36
órdenes de sincronización en `main` (D-06, §8); H-37 fallos de lectura capturados (§5, P6); H-38 esperar al reposo antes de
`replace` (D-06, §4); H-39 dueño del rectángulo (§5, D-01, §8); H-40 sin fondo opaco en el hueco, `clipToBounds` y
`SimulatedAvatarSurface` sin altura mínima (D-01, §3, §8); H-41 `stopped` en la frase de eventos de la spec; H-42 hoja como
`ComponentDialog`, `TranslatorFlowTest` y `Popup` medido con el ancla (D-02, §3); H-43 escape de la barra (§6); H-44 burbuja
con indicador sin etiqueta y restauración ante fallo (D-07, §4); H-45 insignia de entorno en `Popup` (§3, D-01, §8).

**Cuarta ronda (2026-10-19): RECHAZADA.** Un bloqueante y nueve menores, incorporados: H-46 `Popup` medidos con su
contenido y colocados con `PopupPositionProvider`, sin indicador sobre la burbuja, toques inyectados por el sistema en las
pruebas (D-01, D-02, D-07, §3, §4, §8, §9); H-47 `TestDispatcherProvider` con dispatchers distintos (§2, §3, §4); H-48
`parseCatalog`, ruta de `UiTestTags`, `Found` (§2, §3, §5); H-49 `PlayRequest`, `CatalogEvent` y `CatalogNotice`
declarados (§5, §4); H-50 `SQLiteException`/`IOException` nombradas y `version` nula (§3, §5, P6); H-51 burbuja abajo a la
derecha y restauración a lo guardado (D-07, §3, §4); H-52 pausa como reposo para el reemplazo (D-06, §4, §5); H-53 filas
sobre la silueta simulada (D-01, §8); H-54 pruebas nombradas en §9; H-55 `TextAppended` pasa por `TextLimiter` (D-08, §3,
§4).

**Quinta ronda (2026-10-19): RECHAZADA.** Un bloqueante y once menores, incorporados: H-56 la ventana se reduce en
proporción cuando no cabe (A-15 en la spec; D-07, §5 `WindowBounds`, §4, §8); H-57 `FloatingControls` partido y sin
`fillMaxSize`, `PopupPositionProvider` acotado (§3, D-02, §4); H-58 suscripción a `events` antes de `requestCatalog` (D-06,
§5, §4); H-59 región viva en la raíz y `EngineStatusTag` en el catálogo (§4 RNF-005); H-60 anfitrión de avisos con la
condición de hoja cerrada y `Popup` de 0 × 0 en §8 (D-02); H-61 `PlayOrigin { List, Detail }` (§5, §4); H-62
`SignCatalogRoute` y opciones de navegación del efecto (§3, §5); H-63 `Animatable<Rect>` con `snapTo` (§3, D-01); H-64
dependencias de `:core:database`, `CatalogUseCases` y `BackgroundRequested` (§3, §5); H-65 nombre de la prueba unificado
(§4, §8); H-66 `GeneralClickAction` y `StageErrorPopupTest` (§4, §8, §9); H-67 `EnvironmentBadgeTest` sin cambios y la
insignia comprobada en `MainActivityMockTest` (§3, §9).

**Sexta ronda (2026-10-19): APROBADA con menores**, incorporados: H-68 `Animatable<Rect>` en D-01 y §4; H-69
`MainActivityMockTest` para la insignia y `Popup` solo fuera de producción (§3, §8); H-70 la superficie simulada se
comprueba en `AvatarWindowTest` (§8); H-71 `androidx.test:runner` en el catálogo y en `:core:database` (§3, D-11, P7);
H-72 estados del motor con `FakeSignAvatarGateway` cargado antes de lanzar la Activity (`CatalogEngineStatesTest`,
`StageErrorPopupTest`; §3, §4, §9); H-73 prueba «con la tabla borrada» (§4); H-74 `events.onSubscription` (D-06, §5, §4);
H-75 área menor que la burbuja (§5, D-07, §4); H-76 `CatalogEngineAvailability` (§3, §5); H-77 P10 con A-05 a A-15;
H-78 `PlaybackProgressLabel` («n de m», §3, §4, §5); H-79 asa de `MakiSizes.touchTarget` (§3, D-07).

**Enmienda A-16/A-17 (2026-10-20), puerta 2 de nuevo; hallazgos E-nn para no chocar con los H-nn del día 19.** Primera ronda:
RECHAZADA, cinco mayores y doce menores, incorporados: E-01 «Hecho cuando» incumplibles entre tareas (fase 6 reordenada:
añadir, cambiar, retirar); E-02 secciones vivas que describían la ventana (reescritas); E-03 quién anima (la cabecera; el
anfitrión solo los cambios de sección); E-04 64 dp a mano (`MakiSizes.avatarStrip`); E-05 redimensionado continuo de la
superficie durante el gesto (mitigación y plan B en §8, `HeaderMetrics.avatarRect`); E-06 a E-17 cobertura con nombre,
franja con el título de la seña, `Unavailable` expande, la preferencia guarda solo el estado de la lista, `header` nulo hasta
la primera emisión, `HeaderSettled` no-op, teclado con edge to edge, lanzamientos, accesibilidad, archivos de las tareas,
T38 y la nota de fase. Segunda ronda: RECHAZADA, dos mayores y nueve menores, incorporados: E-18 T34 compilable (tres
archivos más y recuento 15 → 17 → 15); E-19 quién persiste y pide el encuadre (D-07, D-12, §3, dos pruebas); E-20 a E-28
`androidTest` entre tareas, archivos de T36 y T39, el anfitrión aplica el rectángulo en su `layout`, matiz de API 30 y AVD de
API 29, el fallo del motor en el caso límite de la spec, redacción de §3, §9 y §10, pruebas con nombre y `avatarBubble`.
Tercera ronda: APROBADA CON MENORES, incorporados: E-29 compilación de `androidTest` en T36; E-30 `frameOverride` en
`AvatarSlot`; E-31 `snapTo` solo sincroniza; E-32 `headerHeight`; E-33 sin anillo en la cara compacta; E-34 y E-36 nombres
de prueba medibles; E-35 esta sección; E-37 seña en curso al volver al traductor; E-38 grep con `*.kts`; E-39 T37 partida.

**Revisión tras la certificación (2026-10-22; decidida por delegación de David, con su aprobación del 2026-10-24).** Hallazgos
corregidos con prueba primero: detalle en blanco con una seña retirada y «atrás» a una búsqueda vacía tras borrarla
desde el detalle (D-09, A-23); búsqueda que no seguía al catálogo y seña retirada reproducible (D-04, A-23); pruebas
de `ClearSearch` y de «atrás» desde la búsqueda (P4); aserción siempre cierta en `SearchSignsUseCaseTest`; búsqueda a
caballo de dos entradas de una seña (D-04, A-24; base en la versión 2, §6); plazo del motor contado desde la apertura
del catálogo y `Failed` anterior perdido (D-12); duración con punto decimal con el sistema en inglés (RF-007); esperas
de `CatalogFlowTest` que no esperaban al fin de la reproducción y última seña de Verbos sin comprobar (RF-003, RF-008,
RNF-001); «Acerca de», origen de `sign_played` y fila en curso (A-20 a A-22) y `restoreState` (nota de D-08). Tareas
T42 a T49.

**Revisión tras la segunda ronda de la certificación (2026-10-22; decidida por delegación de David, con su aprobación del 2026-10-24).** Hallazgos corregidos con prueba primero: siete señas que el motor real no signaba por enviarse su primera palabra tal cual, que también llegaba así al borrador desde «Usar en el traductor» (H-16; D-05, A-25; `frente_cuerpo` queda como limitación conocida, con seguimiento en Rimaq, §8); título que se ve de las glosas y palabras con guion bajo que la búsqueda no encontraba (H-17; D-04, A-26; base en la versión 3, §6); palabras con guion bajo que la fila y el detalle mostraban tal cual junto al título ya con espacio (visto en la comprobación de la T56; A-29); detalle restaurado que salía a su categoría si la versión de la siembra se veía antes que su seña (H-18; D-09, A-27); duraciones de dos decimales redondeadas sobre el número binario (H-04; RF-007, A-28); pruebas del orden de `SearchSignsUseCase` y `ObserveCategoriesUseCase` que seguían en verde sin su orden (H-19; §4 y §9); orígenes `detail` y `list` de `sign_played` sin ninguna prueba que los distinguiera (H-22; RF-013, A-21; §4). Tareas de la fase 8.

**Revisión tras la tercera ronda de la certificación (2026-10-22; decidida por delegación de David, con su aprobación del 2026-10-24).** Corregidos con prueba primero: el mínimo de 2 caracteres de la búsqueda, contado antes de leer el guion bajo como un espacio («m_» buscaba una letra y «__» anunciaba un deletreo; D-04, A-30), y el evento de búsqueda de RF-013, que lo seguía contando así y registraba esas consultas que no buscan (A-33); una palabra o un id compartido por dos señas, que el índice del motor resuelve a favor de la última sin que `PackagedCatalogPlaybackTest` lo viera (§8). Cambiado: el aviso sin resultados ya no promete que el avatar deletreará el texto (RF-006, A-31). Documentado: A-29 en la cabecera, en §3, en la fila P10 y en el párrafo anterior. Aceptado por delegación de David, con su aprobación del 2026-10-24: (a) la búsqueda del catálogo no copia el lematizador del motor ni busca por id, así que «quiero» o «manana» no encuentran nada aunque el traductor los signe (querer, mañana); el aviso ya no promete nada que la búsqueda no sepa (A-31); (b) las 17 palabras con guion bajo que, además de la de `frente_cuerpo`, la fila y el detalle muestran con espacio no activan su seña en el motor (A-32, §8, seguimiento en Rimaq); (c) H-20 de la segunda ronda, A-23 y A-24 commiteadas después de su código, como historia que no se reescribe (P10, §10). Tareas de la fase 9.

**Revisión tras la cuarta ronda de la certificación (2026-10-22; decidida por delegación de David, con su aprobación del 2026-10-24).** Corregido con prueba primero: el evento de búsqueda de RF-013 quitaba los repetidos después de filtrar las consultas que buscan, así que la misma búsqueda escrita otra vez tras borrar la consulta no se registraba (D-04, A-34). Documentado: la tabla de abajo cuenta los catorce casos límite de §6 de la spec, no doce, y las aclaraciones A-01 a A-34, no A-01 a A-17. Tareas de la fase 10.

**Revisión tras la certificación (2026-10-22, H-34; decidida por delegación de David, con su aprobación del 2026-10-24).** Documentado, sin cambiar el diseño ni el código (salvo el texto de un comentario): el hallazgo H-34 de la certificación del 2026-10-22 (no el H-34 de la tercera ronda de esta auditoría, la ventana que consumía los toques) señaló que el plan no describía todo lo construido en `:core:signavatar`. Tras una primera corrección (`UnityBackBridge`, `RefitOnResize` y `refitFraming` en §2, §3, §10 y §11, y dos nombres de prueba de §4), una nueva verificación independiente encontró diez huecos más, corregidos aquí: la fila de §2 nombra `UnitySignAvatarGateway` y el reencuadre; el árbol de §3 lleva la firma pública nueva de `UnityAvatarView` (recibe `gateway: SignAvatarGateway` y falla si no es el del motor real), `EngineBindings.kt` del flavor `unity`, lo que hacen de verdad `UnityPlayerHolder` (instala y retira el puente) y `UnityEngineModule` (solo registra la fábrica) y los cuatro archivos de prueba; `UnityBackBridge` ya no cita RF-006, que es «Sin resultados» y que la T30 no probó (lo citaba por error el mensaje de `5227dfc`), sino lo que hace posible (D-09, RF-015, RF-016), y se traza en la fila RF-016 de §4 con las dos pruebas de `UnityPlayerHolderTest` que instalan y retiran el puente, junto al reencuadre que esa fila ya probaba; la fila P3 de la tabla de abajo nombra `RefitOnResize` y `UnityEngineModule` y atribuye `signavatar_keep.xml` (`407934f`) a la 012; las dos filas P3 llaman al hallazgo por su fecha para no confundirlo con el H-34 de la tercera ronda; §9 cuenta `:core:signavatar` entre las pruebas unitarias y saca de las de dispositivo `UnitySignAvatarGatewayTest`, que corre en la JVM. Una verificación independiente posterior encontró seis huecos más, corregidos también: el árbol de §3, las filas RF-016 y «teclado de búsqueda» de §4 y §9 daban a entender que `UnityPlayerHolderTest` probaba el puente de «Atrás», pero con `FakeUnityBackBridge` solo prueba que el holder lo instala y lo retira; `WindowUnityBackBridge` (el callback con `PRIORITY_OVERLAY`, el cierre del teclado y `onBackPressed`) no tiene prueba automática, porque las instrumentadas corren con el flavor `mock`, y ahora consta como comprobación manual con `unityDevDebug` en el moto g84 (`evidencia.md`: la T30 y la revisión de H-34); la fila P3 de la tabla de §10 atribuía `RefitOnResize` a `024abca`, y ahora atribuye a ese commit `refitFraming` y el parámetro `gateway` de `UnityAvatarView`, y a `4f90767` `RefitOnResize` y el `checkNotNull`; la cabecera y la fila P3 de §10 sitúan el otro H-34 en la tercera ronda de las auditorías del 2026-10-19; el árbol de §3 describe todo lo que la 003 cambió en `docs/unity.md`; la cabecera lleva su número de versión; y el KDoc de `UnityBackBridge` cita D-09, RF-015 y RF-016 en lugar de RF-006. Otra verificación independiente halló que la sección «Revisión de H-34» de `evidencia.md`, que citan el árbol de §3, la fila RF-016 de §4 y este párrafo, y sus archivos `evidencia/h34-*` no estaban en git; ahora lo están (el guion `h34-atras-motor-real.py` y las capturas del detalle, de la vuelta a la lista y del teclado abierto y cerrado, todas enlazadas desde esa sección), y es la única evidencia manual de la vuelta del detalle a la lista con el motor real, porque la T30 solo recoge la de Familia a las categorías y el cierre del teclado. La última verificación independiente encontró dos huecos más, corregidos también: en esa sección solo el guion era un enlace, y las cuatro capturas iban citadas como texto (las dos del teclado, sin el prefijo `evidencia/`), y ahora las cinco son enlaces `[nombre](evidencia/nombre)` como en el resto de `evidencia.md`; y el KDoc de `UnityBackBridge` decía que el fallo se halló en la certificación, cuando apareció en la pasada de la T30 con el motor real (2026-10-19, «Problemas encontrados y corregidos» de la fase 5 en `evidencia.md`), como ya dice el árbol de §3. Una verificación independiente más encontró tres huecos, corregidos también: el árbol de §3 y el KDoc de `UnityBackBridge` situaban el hallazgo «al probar RF-006», que la T30 no probó, y ahora dicen dónde apareció, al volver de Familia a las categorías y al cerrar el teclado; `UnityAvatarView` (el listener de layout que llama a `RefitOnResize`, el `checkNotNull` y `setZOrderOnTop`) no tiene prueba automática, porque las instrumentadas corren con el flavor `mock`, y ahora lo dicen la cabecera, el árbol de §3, la fila RF-016 de §4 y §9, con la comprobación manual de la segunda revisión de la fase 6 de `evidencia.md` (`fase6-11` a `fase6-15`); y el reencuadre sirve también a RF-014 y A-12, como dice el KDoc de `refitFraming`, así que el árbol de §3 lo cita y la fila RF-014 de §4 lo traza con «reajustar el encuadre reenvía el último pedido» y «un cambio de tamaño reencuadra en el acto y otra vez al asentarse». La última reverificación pidió decir lo que no se ha comprobado: por debajo de API 33 el puente no hace nada y «Atrás» con el motor real queda sin comprobar (el motor real solo ha corrido en el moto g84, Android 15); el árbol de §3, la lista manual de §9 y el KDoc de `UnityBackBridge` lo dicen. Tarea T65.

| Comprobación | Resultado | Observaciones |
|--------------|-----------|---------------|
| Cada requisito de spec.md tiene diseño y prueba | Sí | RF-001 a RF-016 con componentes y pruebas nombradas en §4; `validate.py --feature 003` sin errores ni avisos. Las cifras de los escenarios (20 categorías, Alfabeto 29, Verbos 130, Familia 22, Comida 75, Colores 12, `mucho` 0,8 s con seis palabras, `sign_id` «mama» en «family») coinciden con el catálogo `dbc15dc9`; las pruebas usan los textos reales (A-14). «Acerca de» (RF-009) queda para 005 a través de `SignCatalogRepository.version`; «n de m» lo pinta `PlaybackProgressLabel`; RF-014 a RF-016 reescritos por A-16 el 2026-10-20 |
| Nada del plan excede el alcance de spec.md | Sí | Todo lo nuevo responde a un RF, un RNF, un caso límite o una aclaración (A-01 a A-34). Los cambios en 001 (velo, insignia en `Popup`), 002 (`TranslatorRoute` con argumentos, `TextAppended`, flotantes en `Popup`, D-18/D-21 revisadas) están anotados en 001 A-13 y 002 A-19, y 002 A-20 viaja con el código que lo implemente. Ningún elemento de «Fuera de alcance» |
| Ningún principio de la constitución se incumple | Sí, con una salvedad histórica en P10 | P1: dominio del catálogo y `SearchNormalizer` en módulos JVM; puertos y tipos en `:core:model`. P2: el catálogo no conoce al traductor ni a adaptadores; `AvatarSlot`/`AvatarFrameState` en `:core:ui`; `CatalogEngineAvailability` propio. P3: en `:core:signavatar` cambian `UnityAvatarView` (orden de la superficie y reencuadre al cambiar de tamaño con `RefitOnResize`, nuevo), `UnityPlayerHolder` y `UnityEngineModule` con `UnityBackBridge` (nuevo; «Atrás» por encima del callback de Unity) y `UnitySignAvatarGateway.refitFraming`, sin tocar el contrato del motor; `signavatar_keep.xml` (`407934f`) es de la 012 (completado por el hallazgo H-34 de la certificación del 2026-10-22); el flavor `mock` compila y se prueba sin Unity. P4: contrato MVI con `onIntent` única entrada, `Entered`/`Left` como intents, ViewModel solo con `CatalogUseCases` y `SavedStateHandle`. P5: tokens `MakiMotion`, `avatarBubble`, `avatarStrip`, `strokeThin`. P6: `AppResult`, valores sellados, `SQLiteException`/`IOException` nombradas. P7: `room`, `ksp` y `androidx-test-runner` en el catálogo; `verification-metadata.xml` regenerado. P8: analítica con identificadores y longitudes; sin permisos ni reglas de R8 propias. P9: sin configuración nueva. P10: spec aprobada; A-12 a A-15 y la frase de órdenes y eventos se commitean con la aprobación conjunta; A-23 y A-24 llegaron después de su código (H-20), aceptado como historia por delegación de David, con su aprobación del 2026-10-24 (§10) |
| El stack usado está autorizado | Sí | Room 2.8 + KSP (constitución §3), kotlinx.serialization para el DTO empaquetado, Preferences DataStore, Compose (`Popup`, `PopupPositionProvider`, `Animatable<Rect>`), Navigation con rutas tipadas y argumentos nulos, Koin, Espresso (`GeneralClickAction`, ya presente en `:app`), Compose UI Test, TestKit, `androidx.test:runner`, `java.text.Normalizer` (JDK). Sin Hilt, Retrofit, SharedPreferences ni Robolectric |
| Se reutiliza lo existente; no hay abstracciones duplicadas | Sí | §2 verificado contra el código: `SignAvatarGateway`/eventos/modelos del catálogo, `CatalogChunkAssembler`, `SimulatedSignAvatarGateway` (eventos dentro de `play`, `NotReady` a `GetCatalog`, versión «mock»), `UserPreferencesRepository`/`PreferenceCodecs`, `AnalyticsEventMapper`/`FakeAnalyticsTracker.ALLOWED_PARAMETERS`, `AppLogger.error`, `AppResult`/`DispatcherProvider`/`APP_SCOPE_QUALIFIER`, `StageRoute`/`SetAvatarBackgroundUseCase`, `TranslateViewModel` (`field_text`, `composer_open`, `changeText`/`TextLimiter`), `MakiSnackbarHost`, `MakiLoadingIndicator` (región viva), `MakiTag`, `navigateToSection`, `sync_unity.py`, plugins de convención y TestKit. Duplicaciones justificadas como decisión: `ObserveEngineAvailabilityUseCase` (P2, como 002 D-03), `CatalogJson` frente a `SignAvatarEventJson.parseCatalog` (D-03) |
| Cada caso límite y cada RNF tiene respuesta | Sí | Los catorce casos límite de la spec (§6) y RNF-001 a RNF-006 tienen fila en §4 con diseño y prueba o procedimiento manual (grabación a 15 fps, TalkBack, tamaño del archivo); el teclado y la lista corta quedan resueltos en D-07 y `HeaderMetrics`, y el apaisado sale del alcance (A-17). Riesgos de §8 con mitigación accionable, incluido el orden de ventanas de los `Popup` sobre la superficie de Unity y el `Popup` 0×0, comprobados en la primera fase con `unityDevDebug` |

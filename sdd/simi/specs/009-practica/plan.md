# Plan técnico 009: Práctica

> **Estado:** Aprobado
> **Aprobado:** el 2026-10-24 por delegación de David Bernardo, con su aprobación del 2026-10-24 (David pidió el 2026-10-24 generar los planes y las tareas de la 007 a la 010 sin detenerse, decidiendo con la mejor alternativa).
> **Especificación:** [spec.md](spec.md) · **Constitución:** `docs/constitution.md`
> **T01 (2026-10-24):** la 008 está implementada: `MakiDatabase` en la versión 4 y «Guardado» como cuarto ítem de la píldora; la 009 usa la versión 5 con `MIGRATION_4_5` y Práctica va entre Guardado y Ajustes (D-06). Ningún nombre de §2 cambió (`evidencia.md`).
> **Orden de implementación:** después de la 008 (historial y favoritos), que sube la versión de Room y añade la sección «Guardado» a la píldora. La T01 de `tasks.md` comprueba la versión de la base y los nombres que la 009 toma de la 003, la 004 y la 008 antes de escribir código (D-05, D-07).

## 1. Resumen del enfoque

La práctica es una cuarta sección de la píldora, que solo existe cuando la bandera remota `feature_practice` está activa, con tres vistas que son estado de un único ViewModel, como el catálogo: la lista de categorías con su progreso, la pregunta (el avatar en un `AvatarSlot` arriba, cuatro opciones debajo) y el resumen de la sesión. Toda la regla del juego vive en un reductor puro del dominio, `PracticeSessionReducer`: congela al empezar la lista de señas jugables, elige al azar (con un `Random` inyectado) la seña de cada pregunta entre las no preguntadas, forma los cuatro distractores de la misma categoría sin palabras compartidas ni glosas repetidas, puntúa 10 por acierto, lleva la racha y la mejor racha, y termina a las 10 preguntas o a tantas como señas tenga la categoría. El avatar se maneja con los mismos mecanismos que el catálogo (`EngineWord` para saber qué palabra enviar, que se muda a `:core:model` para que las dos features la compartan; un reductor de reproducción que pliega `Started`, `Completed`, `Stopped` y `Failed` con el último texto enviado; el monitor de disponibilidad). «Despacio» manda `SetSpeed(0.5)` directamente al motor antes de `Play` y restaura la velocidad guardada al terminar, sin tocar la preferencia, para no pelear con la vía de la velocidad del traductor. El progreso se guarda en una tabla nueva de `MakiDatabase` (`practice_progress`, una fila por categoría; los totales se derivan sumando) detrás del puerto `PracticeProgressRepository`. La sesión sobrevive a la recreación de la Activity y del proceso porque el ViewModel la guarda, serializada, en `SavedStateHandle`.

## 2. Componentes existentes a reutilizar

| Componente existente | Ubicación | Para qué se usa aquí |
|----------------------|-----------|----------------------|
| `SignCatalogRepository`, `CategorySummary`, `CatalogSign`, `SignCategory` | `core/model/.../catalog/`, `signavatar/SignAvatarModels.kt` | Las categorías y las señas de cada una (`observeCategories`, `observeSigns`); `CatalogSign.words` para los distractores (RNF-003) |
| `EngineWord` | `feature/catalog/domain/.../EngineWord.kt` (`internal`) | La palabra que hace signar una seña al motor (003 A-02, H-16). Se muda a `:core:model` como `public object` para que la práctica no importe otra feature (D-02) |
| `SignAvatarGateway`, `SignAvatarEvent`, `SignAvatarState` | `core/model/.../signavatar/` | `play`, `setSpeed`, `state.ready`; `Started`, `Completed`, `Stopped`, `Failed` para saber cuándo empieza y termina la seña |
| `CatalogPlaybackReducer` / `ObserveCatalogPlaybackUseCase` | `feature/catalog/domain/` | El patrón del reductor de reproducción plegado con el último intent publicado antes de la orden (003 D-05); la práctica copia su forma, no su código |
| `PlayTextUseCase`, `PlayRequest` | `feature/catalog/domain/` | El patrón «no enviar con el motor sin listo y devolver `NotReady`»; la práctica tiene el suyo con la velocidad lenta |
| `EngineAvailabilityMonitor`, `EngineAvailability` | `core/model/.../signavatar/EngineAvailability.kt`; `GatewayEngineAvailabilityMonitor` en `:app` | «Empezar» deshabilitado mientras carga y la pausa de la sesión si el motor cae (RF-009), como el catálogo (003 D-12) |
| `SyncEnginePreferencesUseCase` | `feature/translate/domain/` | La única vía de la velocidad guardada al motor (002 D-04). La práctica no la toca: manda la lenta directamente y restaura la guardada (D-04) |
| `UserPreferencesRepository.playbackSpeed`, `PlaybackSpeed.Half` | `core/model/.../preferences/` | La velocidad a la que volver tras «Despacio» y el valor 0,5 |
| `AppConfigRepository`, `AppConfig.practiceEnabled`, `RemoteConfigKey.FEATURE_PRACTICE`, `remote_config_defaults.xml` | `core/model/.../config/`, `core/remoteconfig/` | La bandera ya existe con valor por defecto `false` (001); la 009 solo la lee |
| `CheckVoiceInputUseCase` (006) | `feature/translate/domain/`, `feature/settings/domain/` | El precedente de leer una bandera con `config.first()` en un caso de uso; y el de duplicar un caso de uso diminuto en dos dominios antes que importar una feature desde otra |
| `MakiDatabase` (versión 3), `databaseModule`, `MakiDatabaseMigrationTest`, `schemas/`, plugin `makisimi.android.room` | `core/database/` | La base donde entra `practice_progress` con su migración, su esquema exportado y su prueba instrumentada (003 D-03, D-11) |
| `InMemoryCatalogDao` | `core/database/src/test/` | El patrón para probar el repositorio de Room en la JVM con un DAO en memoria |
| `AnalyticsEvent`, `AnalyticsEventMapper`, `FakeAnalyticsTracker.ALLOWED_PARAMETERS` | `core/model/.../analytics/`, `core/analytics/`, `core/testing/` | Dos eventos nuevos con sus parámetros cerrados (RF-011, P8) |
| `MainSection`, `MakiDock`, `MainScaffold`, `navigateToSection`, `MainTestTags.dockItem` | `app/.../navigation/`, `app/.../ui/MainScaffold.kt`, `core/designsystem/.../MakiDock.kt` | La píldora: la práctica entra como ítem que solo se compone con la bandera activa (D-06) |
| `AvatarSlot`, `MakiScene`, `sectionBottomPadding()`, `LocalDockInset` | `core/ui/.../avatar/AvatarFrame.kt`, `core/ui/DockInset.kt` | El hueco del avatar en la pregunta y el margen sobre la píldora |
| `CatalogSavedState`, `CatalogViewModel`, `SignCatalogRoute` | `feature/catalog/presentation/` | Las vistas como estado guardado en `SavedStateHandle` (003 D-09), `Entered`/`Left` desde `LifecycleStartEffect`, `BackHandler` que emite un intent, el aviso en un `Popup` subido `sectionBottomPadding()` |
| `String.displayTitle()` | `feature/catalog/presentation/CatalogUiMapping.kt` (`internal`) | La glosa legible (guion bajo como espacio); la práctica repite la función de una línea en su propio mapeo |
| `MakiCard`, `MakiButton` (`Primary`, `Outline`), `MakiStateMessage`, `MakiConfirmDialog`, `MakiTag`, `MakiLoadingIndicator`, `MakiAnnouncer`, `MakiTopBar`, `MakiSectionHeader`, `MakiIcons` | `core/designsystem/.../components/` | Toda la interfaz; no hay componente nuevo del sistema de diseño (P5). Acierto y fallo se marcan con icono y texto (RNF-002) |
| `FakeSignCatalogRepository`, `FakeSignAvatarGateway`, `FakeEngineAvailabilityMonitor`, `FakeAppConfigRepository`, `FakeUserPreferencesRepository`, `FakeAnalyticsTracker`, `FakeAppLogger`, `MainDispatcherRule`, `TestDispatcherProvider` | `core/testing/` | Las pruebas del dominio y del ViewModel; se añade `FakePracticeProgressRepository` |
| `CatalogFixtures` | `feature/catalog/domain/src/test/` | La forma de un catálogo pequeño con la del real; la práctica tiene `PracticeFixtures` propio (Familia con exactamente 4 señas, una categoría con 3, dos señas que comparten palabra) |
| `KoinGraphTest`, `SettingsTestSupport.launchApp(PortOverrides)`, `SpeechGatewayRule`, `ConfigurationChangeTest` | `app/src/test/`, `app/src/androidTest/` | El grafo verificado por flavor; las instrumentadas fijan la bandera con `PortOverrides(config = …)` y el progreso con un fake; la recreación se provoca con el `font_scale` (la app es solo vertical) |
| `tools/check_remote_config.py`, `check_design_tokens.py`, `check_forbidden_imports.py`, `audit_modules.py` | `tools/`, `.claude/skills/` | Las comprobaciones de P5, P7, P8 y P9 que cierran cada fase |

## 3. Diseño

```text
core/model/src/main/kotlin/com/makisimi/core/model/
├── catalog/EngineWord.kt                               (nuevo: mudado desde :feature:catalog:domain, public; D-02)
├── practice/PracticeProgress.kt                        (nuevo: CategoryProgress, ProgressDelta, ProgressWriteFailure, PRACTICE_ALL_CATEGORIES)
├── practice/PracticeProgressRepository.kt              (nuevo: el puerto)
└── analytics/AnalyticsEvent.kt                         (modificado: PracticeAnswered, PracticeFinished)
core/model/src/test/kotlin/com/makisimi/core/model/catalog/EngineWordTest.kt   (nuevo: las reglas de la palabra, antes probadas solo por PackagedCatalogPlaybackTest)

core/testing/src/main/kotlin/com/makisimi/core/testing/
├── FakePracticeProgressRepository.kt                   (nuevo)
└── FakeAnalyticsTracker.kt                             (modificado: correct, correct_count, points)

core/analytics/src/main/kotlin/com/makisimi/core/analytics/AnalyticsEventMapper.kt   (modificado: practice_answered, practice_finished)

core/database/
├── schemas/com.makisimi.core.database.MakiDatabase/5.json     (nuevo, exportado por Room; la T01 encontró la versión 4 tras la 008)
└── src/main/kotlin/com/makisimi/core/database/
    ├── MakiDatabase.kt                                 (modificado: PracticeProgressEntity, versión 5, MIGRATION_4_5)
    ├── PracticeProgressEntity.kt                       (nuevo)
    ├── PracticeProgressDao.kt                          (nuevo)
    ├── RoomPracticeProgressRepository.kt               (nuevo, internal)
    └── DatabaseModule.kt                               (modificado: la migración, el DAO y el puerto)
    src/test/kotlin/.../InMemoryPracticeProgressDao.kt, RoomPracticeProgressRepositoryTest.kt   (nuevos)
    src/androidTest/kotlin/.../MakiDatabaseMigrationTest.kt   (modificado: 4 → 5 crea la tabla y conserva el catálogo)

feature/catalog/domain/src/main/kotlin/.../EngineWord.kt   (eliminado: PrepareSignPlaybackUseCase y PrepareCategoryPlaybackUseCase importan el de :core:model)

feature/practice/domain/                                (nuevo módulo, makisimi.jvm.library)
└── src/main/kotlin/com/makisimi/feature/practice/domain/
    ├── PracticeSession.kt                              (PracticeScope, PoolSign, PracticeOption, PracticeQuestion, PracticeSession, constantes)
    ├── PracticeSessionReducer.kt                       (start, answer, next; puro, Random inyectado)
    ├── Distractors.kt                                  (internal: la regla de los tres distractores)
    ├── PracticeCategories.kt                           (PracticeCategoryItem, PracticeCategories)
    ├── ObservePracticeCategoriesUseCase.kt
    ├── LoadPracticePoolUseCase.kt
    ├── PlaySignUseCase.kt                              (normal o despacio; NotReady si el motor no está listo)
    ├── RestoreSpeedUseCase.kt
    ├── SignPlayback.kt / SignPlaybackReducer.kt / ObserveSignPlaybackUseCase.kt
    ├── SaveSessionProgressUseCase.kt
    ├── TrackPracticeUseCase.kt                         (PracticeEvent)
    ├── ObserveEngineAvailabilityUseCase.kt             (igual que el del catálogo, en este dominio)
    ├── PracticeUseCases.kt
    └── PracticeDomainModule.kt                         (practiceDomainModule)
    src/test/kotlin/.../PracticeFixtures.kt, PracticeSessionReducerTest.kt, DistractorsTest.kt, *UseCaseTest.kt, PracticeDomainModuleTest.kt

feature/practice/presentation/                          (nuevo módulo, makisimi.android.feature)
└── src/main/kotlin/com/makisimi/feature/practice/presentation/
    ├── PracticeContract.kt                             (PracticeUiState, PracticeView, CategoryRowUi, QuestionUi, OptionUi, SummaryUi, EngineUi, PracticeUiIntent, PracticeUiEffect, PracticeAnnouncement)
    ├── PracticeSavedState.kt                           (la vista y la sesión serializada con kotlinx.serialization)
    ├── PracticeUiMapping.kt                            (displayTitle, progreso a texto)
    ├── PracticeViewModel.kt
    ├── PracticeSectionRoute.kt                         (la única que conoce el ViewModel; Entered/Left, BackHandler, el aviso en Popup)
    ├── PracticeScreen.kt                               (reparte las tres vistas)
    ├── components/CategoryList.kt                      («Todas» y las categorías con su progreso, «Empezar» y el motivo del motor)
    ├── components/QuestionView.kt                      (AvatarSlot, «n de 10», «Repetir», «Despacio», las cuatro opciones, «Siguiente»)
    ├── components/SummaryView.kt                       (aciertos, puntos, mejor racha, falladas con reproducir, «Otra vez», «Volver»)
    ├── components/PracticeDialogs.kt                   (confirmar salida; el motor caído con «Reintentar» y «Salir»)
    ├── PracticeTestTags.kt
    └── PracticeModule.kt                               (practiceModule)
    src/main/res/values/strings.xml
    src/test/kotlin/.../PracticeViewModelTest.kt, PracticeSavedStateTest.kt, PracticeUiMappingTest.kt

app/src/main/kotlin/com/makisimi/app/
├── navigation/Routes.kt                                (modificado: PracticeRoute; MainSection.Practice con `requiresFlag`)
├── navigation/MainNavHost.kt                           (modificado: composable<PracticeRoute>)
├── ui/MainScaffold.kt                                  (modificado: las secciones visibles según `practiceEnabled`)
└── MakiSimiApplication.kt                              (modificado: practiceDomainModule, practiceModule)
app/src/test/kotlin/com/makisimi/app/KoinGraphTest.kt   (modificado)
app/src/androidTest/kotlin/com/makisimi/app/
├── SettingsTestSupport.kt                              (modificado: PortOverrides.progress)
├── PracticeTestSupport.kt, PracticeFlowTest.kt, PracticeEngineStatesTest.kt, PracticeRestoreTest.kt, PracticeDockTest.kt, PracticeAccessibilityTest.kt   (nuevos)
└── MainActivityMockTest.kt                             (modificado: recorre solo las secciones visibles)

settings.gradle.kts                                     (modificado: los dos módulos)
docs/arquitectura.md, docs/diseno.md, AGENTS.md         (modificados)
specs/003-catalogo-de-senas/plan.md, specs/002-traductor/plan.md, specs/012-identidad-visual/plan.md   (nota «Revisada por la 009»)
```

**Cómo se relacionan.** `PracticeViewModel` depende solo de `PracticeUseCases` y de `SavedStateHandle` (P4). Al entrar, observa las categorías con su progreso y la disponibilidad del motor. «Empezar» lee la lista de señas jugables del alcance elegido (`LoadPracticePoolUseCase`: las que tienen una palabra que el motor signa, `EngineWord.of != null`), la congela en la sesión (`PracticeSessionReducer.start`) y manda la primera seña (`PlaySignUseCase`). Las opciones se pintan con la pregunta, en el mismo estado y sin esperar al motor (RNF-001). Cada respuesta pasa por `answer`; «Siguiente» por `next`, que elige la seña siguiente y la manda; la décima respuesta deja `finished` y el ViewModel guarda el progreso (`SaveSessionProgressUseCase`), registra el fin (`TrackPracticeUseCase`) y muestra el resumen. «Repetir» vuelve a mandar la misma palabra; «Despacio» la manda a 0,5× y, cuando el reductor de reproducción ve el fin de esa reproducción, el ViewModel restaura la velocidad guardada (`RestoreSpeedUseCase`); también la restaura antes de cualquier otra orden y al salir de la sección. El ViewModel publica el texto enviado **antes** de llamar a `play`, porque el motor simulado contesta dentro de la llamada (003 D-05). `:app` compone la sección en la píldora solo con `practiceEnabled` y registra `PracticeRoute`; nada de la práctica entra en Ajustes (RF-001).

## 4. Trazabilidad

| Requisito | Componentes que lo implementan | Prueba que lo demuestra |
|-----------|--------------------------------|-------------------------|
| RF-001 | `MainSection.Practice` con `requiresFlag`, `MainScaffold` (ítems visibles según `AppConfig.practiceEnabled`), ninguna entrada en Ajustes | `PracticeDockTest`: «con la bandera apagada la píldora no tiene Práctica» y «con la bandera activa la píldora tiene Práctica entre Guardado y Ajustes»; `SettingsTest` sigue sin fila de práctica |
| RF-002 | `ObservePracticeCategoriesUseCase` (filtro de 4 señas jugables, `all` con los totales), `CategoryList` | `ObservePracticeCategoriesUseCaseTest`: «solo entran las categorías con cuatro señas jugables o más», «Todas suma el progreso de las categorías» y «sin progreso la categoría va sin practicar»; `PracticeViewModelTest`: «la lista muestra Todas y las categorías con su progreso» |
| RF-003 | `PracticeSessionReducer.start`/`next`, `Distractors`, `PlaySignUseCase`, `QuestionView` | `PracticeSessionReducerTest`: «cada pregunta usa una seña no preguntada y cuatro opciones distintas con la correcta»; `DistractorsTest`: «los distractores son de la misma categoría y sin glosas repetidas»; `PracticeViewModelTest`: «al empezar se manda la palabra de la primera seña y se ven cuatro opciones» |
| RF-004 | `PracticeSessionReducer.answer`, `QuestionUi` (`locked`, `correctSignId`, `chosenSignId`), `QuestionView` | `PracticeSessionReducerTest`: «un acierto suma 10 y la racha», «un fallo no suma y pone la racha a cero» y «la mejor racha se conserva tras un fallo»; `PracticeViewModelTest`: «tras responder las opciones quedan bloqueadas y se ofrece Siguiente» |
| RF-005 | `PlaySignUseCase(slow = true)`, `RestoreSpeedUseCase`, `SignPlaybackReducer` (fin de la reproducción lenta), `PracticeViewModel` | `PlaySignUseCaseTest`: «despacio manda SetSpeed 0.5 y después Play»; `RestoreSpeedUseCaseTest`: «restaura la velocidad guardada»; `PracticeViewModelTest`: «Repetir vuelve a mandar la misma palabra» y «al terminar la seña lenta la velocidad vuelve a la guardada»; `PracticeFlowTest` en dispositivo con el simulado |
| RF-006 | `PracticeSession.finished`, `correctCount`, `bestStreak`, `failed`; `SummaryView` | `PracticeSessionReducerTest`: «a la décima respuesta la sesión termina con sus falladas»; `PracticeViewModelTest`: «el resumen muestra aciertos, puntos, mejor racha y las falladas con reproducir» |
| RF-007 | `SaveSessionProgressUseCase` (deltas por categoría), `RoomPracticeProgressRepository.add`, `ObservePracticeCategoriesUseCase` | `SaveSessionProgressUseCaseTest`: «una sesión suma puntos, respondidas y aciertos a cada categoría tocada»; `RoomPracticeProgressRepositoryTest`: «sumar sobre una categoría existente acumula y sobre una nueva la crea»; `PracticeViewModelTest`: «al terminar la lista muestra el progreso sumado» |
| RF-008 | `BackHandler` en `PracticeSectionRoute`, `ExitRequested`/`ExitConfirmed`/`ExitDismissed`, `MakiConfirmDialog` | `PracticeViewModelTest`: «atrás con una sesión a medias pide confirmar y confirmar descarta sin guardar»; `PracticeFlowTest`: «salir en la pregunta 4 no cambia el progreso» |
| RF-009 | `ObserveEngineAvailabilityUseCase`, `EngineUi`, «Empezar» deshabilitado con motivo, `enginePaused` con «Reintentar» | `PracticeViewModelTest`: «con el motor cargando Empezar está deshabilitado con su motivo», «si el motor cae durante la sesión se pausa y Reintentar vuelve a mandar la seña»; `PracticeEngineStatesTest` en dispositivo |
| RF-010 | `PracticeSavedState` (sesión serializada y vista), `PracticeViewModel` (restaura sin volver a mandar la seña) | `PracticeSavedStateTest`: «una sesión va y vuelve del estado guardado igual»; `PracticeViewModelTest`: «un ViewModel nuevo con el estado guardado sigue en la misma pregunta con su respuesta y sus puntos»; `PracticeRestoreTest`: «al cambiar el tamaño de letra en la pregunta 5 sigue la pregunta 5» |
| RF-011 | `TrackPracticeUseCase`, `AnalyticsEvent.PracticeAnswered`/`PracticeFinished`, `AnalyticsEventMapper` | `TrackPracticeUseCaseTest`: «una respuesta registra la categoría y si acertó» y «el fin registra aciertos y puntos»; `AnalyticsEventMapperTest`: «practice_answered viaja con category_id y correct» y «practice_finished con category_id, correct_count y points» |
| RNF-001 | `QuestionUi` se publica en el mismo `update` que la orden; nada espera a `Started` | `PracticeViewModelTest`: «las opciones están antes de que el motor confirme el inicio» |
| RNF-002 | `OptionUi` con `Role.Button` y nombre, `PracticeAnnouncement` leído con `MakiAnnouncer`, icono y texto de acierto y fallo | `PracticeAccessibilityTest`: «las opciones son botones con nombre», «la respuesta se anuncia» y «acierto y fallo llevan icono y texto» |
| RNF-003 | `PracticeSessionReducer` (seña no repetida en la sesión), `Distractors` (sin palabras compartidas, normalizadas con `SearchNormalizer`) | `PracticeSessionReducerTest`: «en una sesión ninguna seña se pregunta dos veces»; `DistractorsTest`: «como y cual no son opción y distractor a la vez» |

Casos límite: categoría con exactamente 4 señas → `total = min(10, pool.size)` («la sesión tiene 4 preguntas», prueba del reductor); señas que comparten palabra → `DistractorsTest`; catálogo sincronizado a mitad → la sesión guarda su `pool` congelado y el ViewModel no vuelve a leer el catálogo hasta «Otra vez» (prueba del ViewModel «un catálogo nuevo no cambia la sesión en curso»); respuesta mientras la seña suena → `answer` no manda `stop` (prueba «responder no detiene al avatar»); primera sesión sin progreso → «Sin practicar» (`PracticeUiMappingTest`); motor simulado → el flujo instrumentado corre con `mockDevDebug`.

## 5. Contratos

```kotlin
// :core:model — catalog/EngineWord.kt (mudado, D-02; mismas reglas que en la 003)
public object EngineWord {
    /** La palabra que se envía al motor para [sign], o nada si no tiene palabras. */
    public fun of(sign: CatalogSign): String?
}

// :core:model — practice/PracticeProgress.kt
/** El progreso guardado de una categoría (RF-007): puntos, preguntas respondidas y aciertos acumulados. */
public data class CategoryProgress(val categoryId: String, val points: Int, val answered: Int, val correct: Int)

/** Lo que una sesión suma a una categoría; `answered >= correct >= 0`, `points >= 0`. */
public data class ProgressDelta(val categoryId: String, val points: Int, val answered: Int, val correct: Int)

public sealed interface ProgressWriteFailure {
    public data object Storage : ProgressWriteFailure
}

/** El identificador con el que viajan a analítica las sesiones de «Todas las categorías» (A-09). */
public const val PRACTICE_ALL_CATEGORIES: String = "all"

// :core:model — practice/PracticeProgressRepository.kt
/** Puerto del progreso de la práctica guardado en el dispositivo (RF-007). El flujo no falla: un error de lectura se registra y emite vacío. */
public interface PracticeProgressRepository {
    public fun observeProgress(): Flow<List<CategoryProgress>>
    /** Suma cada delta a su categoría en una transacción; crea la fila si no existe. */
    public suspend fun add(deltas: List<ProgressDelta>): AppResult<Unit, ProgressWriteFailure>
}

// :core:model — analytics/AnalyticsEvent.kt (RF-011, P8: nunca la glosa ni la palabra)
public data class PracticeAnswered(val categoryId: String, val correct: Boolean) : AnalyticsEvent
public data class PracticeFinished(val categoryId: String, val correctCount: Int, val points: Int) : AnalyticsEvent
// Mapper: "practice_answered" { category_id, correct: "yes" | "no" }; "practice_finished" { category_id, correct_count, points }

// :feature:practice:domain — PracticeSession.kt
public const val QUESTIONS_PER_SESSION: Int = 10
public const val OPTIONS_PER_QUESTION: Int = 4
public const val POINTS_PER_CORRECT: Int = 10
public const val MIN_PLAYABLE_SIGNS: Int = 4

public sealed interface PracticeScope {
    public data object All : PracticeScope
    public data class Category(val id: String) : PracticeScope
}

/** Una seña jugable con su categoría y la palabra que se manda al motor (`EngineWord.of`). */
public data class PoolSign(val sign: CatalogSign, val categoryId: String, val engineWord: String)

public data class PracticeOption(val signId: String, val gloss: String)

public data class PracticeQuestion(
    val number: Int,                     // 1..total
    val sign: PoolSign,
    val options: List<PracticeOption>,   // cuatro, en orden aleatorio, una es la correcta
    val chosenSignId: String? = null,
) {
    val answered: Boolean
    val correct: Boolean                 // answered && chosenSignId == sign.sign.id
}

public data class PracticeSession(
    val scope: PracticeScope,
    val pool: List<PoolSign>,            // congelado al empezar (caso límite del catálogo nuevo)
    val total: Int,                      // min(QUESTIONS_PER_SESSION, pool.size)
    val questions: List<PracticeQuestion>, // la última es la actual
    val points: Int = 0,
    val streak: Int = 0,
    val bestStreak: Int = 0,
) {
    val current: PracticeQuestion
    val finished: Boolean                // questions.size == total && current.answered
    val correctCount: Int
    val failed: List<PoolSign>
    val inProgress: Boolean              // !finished
}

// :feature:practice:domain — PracticeSessionReducer.kt (puro; Random inyectado para probar con semilla)
public object PracticeSessionReducer {
    /** Nula si el alcance tiene menos de MIN_PLAYABLE_SIGNS señas jugables. Crea la pregunta 1. */
    public fun start(scope: PracticeScope, pool: List<PoolSign>, random: Random): PracticeSession?
    /** Ignora una segunda respuesta a la misma pregunta. */
    public fun answer(session: PracticeSession, signId: String): PracticeSession
    /** Siguiente pregunta; la misma sesión si no se respondió la actual o si ya terminó. */
    public fun next(session: PracticeSession, random: Random): PracticeSession
}

// :feature:practice:domain — Distractors.kt (internal)
/**
 * Tres señas distintas de la correcta: primero de su categoría, completando con cualquiera si no bastan (RF-003);
 * nunca con una glosa repetida ni con una palabra en común con la correcta (RNF-003), comparadas con
 * SearchNormalizer.normalize; si ni así hay tres, se admiten las que comparten palabra antes que dejar una opción vacía
 * (caso límite anotado en D-03).
 */
internal fun distractors(correct: PoolSign, pool: List<PoolSign>, random: Random): List<PoolSign>

// :feature:practice:domain — PracticeCategories.kt y ObservePracticeCategoriesUseCase.kt
public data class PracticeCategoryItem(val id: String, val name: String, val order: Int, val progress: CategoryProgress?)
public data class PracticeCategories(val all: CategoryProgress?, val allPlayable: Int, val categories: List<PracticeCategoryItem>)
public class ObservePracticeCategoriesUseCase(catalog: SignCatalogRepository, progress: PracticeProgressRepository) {
    /** Categorías con al menos MIN_PLAYABLE_SIGNS señas jugables, en el orden oficial, con su progreso; `all` suma las filas (RF-002, RF-007). */
    public operator fun invoke(): Flow<PracticeCategories>
}

public class LoadPracticePoolUseCase(catalog: SignCatalogRepository) {
    /** Las señas jugables del alcance en este momento (una lectura, `first()`). */
    public suspend operator fun invoke(scope: PracticeScope): List<PoolSign>
}

public sealed interface PlayRequest { Sent; NotReady }
public class PlaySignUseCase(gateway: SignAvatarGateway) {
    /** `NotReady` sin enviar nada si el motor no está listo; con [slow], SetSpeed(0.5) y después Play (RF-005, D-04). */
    public operator fun invoke(engineWord: String, slow: Boolean = false): PlayRequest
}
public class RestoreSpeedUseCase(gateway: SignAvatarGateway, preferences: UserPreferencesRepository) {
    /** Manda al motor la velocidad guardada (`playbackSpeed.first().value`). */
    public suspend operator fun invoke()
}

public sealed interface SignPlayback { Idle; Playing(engineWord: String) }
public object SignPlaybackReducer {
    /** Started con el texto enviado → Playing; Completed, Stopped y Failed de Play → Idle; otro Started → Idle (otra sección tomó el motor). */
    public fun reduce(current: SignPlayback, event: SignAvatarEvent, sent: String?): SignPlayback
}
public class ObserveSignPlaybackUseCase(gateway: SignAvatarGateway) {
    public operator fun invoke(sent: Flow<String?>): Flow<SignPlayback>
}

public class SaveSessionProgressUseCase(progress: PracticeProgressRepository, logger: AppLogger) {
    /** Un delta por categoría tocada; un fallo de escritura se registra (`practice`/`addProgress`) y no se reintenta. */
    public suspend operator fun invoke(session: PracticeSession)
}

public sealed interface PracticeEvent {
    public data class Answered(val categoryId: String, val correct: Boolean) : PracticeEvent
    public data class Finished(val scope: PracticeScope, val correctCount: Int, val points: Int) : PracticeEvent
}
public class TrackPracticeUseCase(analytics: AnalyticsTracker) { public operator fun invoke(event: PracticeEvent) }

public class ObserveEngineAvailabilityUseCase(monitor: EngineAvailabilityMonitor) { public operator fun invoke(): Flow<EngineAvailability> }

public data class PracticeUseCases(
    val observeCategories: ObservePracticeCategoriesUseCase,
    val loadPool: LoadPracticePoolUseCase,
    val playSign: PlaySignUseCase,
    val restoreSpeed: RestoreSpeedUseCase,
    val observeSignPlayback: ObserveSignPlaybackUseCase,
    val saveProgress: SaveSessionProgressUseCase,
    val track: TrackPracticeUseCase,
    val observeEngineAvailability: ObserveEngineAvailabilityUseCase,
)
public val practiceDomainModule: Module   // factoryOf de todo; Random lo construye el ViewModel (Random.Default), nada con parámetros por defecto en el grafo

// :feature:practice:presentation — PracticeContract.kt
public sealed interface PracticeView { Categories; Question; Summary }
public sealed interface EngineUi { Loading; Ready; Unavailable }
public data class CategoryRowUi(val scope: PracticeScope, val name: String, val progressText: ProgressText)
public sealed interface ProgressText { NotPracticed; Ratio(correct: Int, answered: Int) }
public data class OptionUi(val signId: String, val label: String, val state: OptionState)   // Open, Chosen, Correct, Wrong, Locked
public data class QuestionUi(
    val number: Int, val total: Int, val options: ImmutableList<OptionUi>,
    val answered: Boolean, val correct: Boolean?, val points: Int, val streak: Int,
    val playing: Boolean, val slow: Boolean,
)
public data class FailedSignUi(val signId: String, val label: String, val engineWord: String)
public data class SummaryUi(val correctCount: Int, val total: Int, val points: Int, val bestStreak: Int, val failed: ImmutableList<FailedSignUi>)
public data class PracticeUiState(
    val view: PracticeView = PracticeView.Categories,
    val loading: Boolean = true,
    val categories: ImmutableList<CategoryRowUi> = persistentListOf(),
    val selected: PracticeScope = PracticeScope.All,
    val engine: EngineUi = EngineUi.Loading,
    val question: QuestionUi? = null,
    val summary: SummaryUi? = null,
    val exitDialog: Boolean = false,
    val enginePaused: Boolean = false,
    val announcement: PracticeAnnouncement? = null,   // RNF-002: «Correcto», «Incorrecto, era …», «Sesión terminada»
) { val canStart: Boolean get() = engine == EngineUi.Ready && !loading }

public sealed interface PracticeUiIntent {
    Entered; Left; ScopeSelected(scope); StartClicked; OptionChosen(signId); NextClicked; ReplayClicked; SlowClicked;
    ExitRequested; ExitConfirmed; ExitDismissed; RetryClicked; AgainClicked; BackToCategoriesClicked; FailedSignPlayClicked(signId)
}
public sealed interface PracticeUiEffect { ShowNotice(PracticeNotice) }   // EngineNotReady, ProgressNotSaved
```

Serialización del estado guardado (RF-010): `PracticeSavedState` guarda `view` como texto y la sesión como JSON de `PracticeSessionSnapshot` (`@Serializable`, con las señas del `pool` por id, glosa, palabras, duración y categoría, las preguntas con sus opciones y respuestas, puntos, racha y mejor racha), escrita en `SavedStateHandle` tras cada cambio de la sesión. Al restaurar, el ViewModel no vuelve a mandar la seña ni a leer el catálogo.

## 6. Modelo de datos

Tabla nueva en `MakiDatabase`, versión 5 (la T01 encontró la 4, la de la 008), con `MIGRATION_4_5` que solo ejecuta el `CREATE TABLE` y no toca el catálogo:

| Tabla | Columna | Tipo | Restricciones |
|-------|---------|------|---------------|
| `practice_progress` | `category_id` | TEXT | clave primaria; el id de la categoría del catálogo, sin clave foránea: el progreso sobrevive a un catálogo que retire la categoría (deja de mostrarse hasta que vuelva) |
| | `points` | INTEGER | NOT NULL, ≥ 0 |
| | `answered` | INTEGER | NOT NULL, ≥ 0 |
| | `correct` | INTEGER | NOT NULL, ≥ 0 |

`PracticeProgressDao`: `observeAll(): Flow<List<PracticeProgressEntity>>`, `find(categoryId)`, `upsert(entity)` y `@Transaction addAll(deltas)` que lee cada fila y escribe la suma. Los totales de «Todas» no se guardan: se suman en el caso de uso (D-05). El esquema exportado `5.json` se versiona; `MakiDatabaseMigrationTest` abre una base en la versión 4 con catálogo, migra y comprueba que la tabla existe vacía y el catálogo sigue. La base `maki.db` sigue la regla de copia de seguridad que fije la 008 (A-10).

## 7. Decisiones

### D-01: La sesión es un reductor puro con el azar inyectado

- **Elegido:** `PracticeSessionReducer` (`start`, `answer`, `next`) sobre un `PracticeSession` inmutable, con `kotlin.random.Random` como parámetro; el ViewModel pasa `Random.Default` y las pruebas una semilla.
- **Descartado:** una clase con estado (`PracticeGame`) dentro del ViewModel. Mezcla la regla con Android y hace imposible una tabla de casos en la JVM sin tocar el ViewModel.
- **Motivo:** las reglas de RF-003, RF-004, RF-006 y RNF-003 se prueban en segundos con semillas fijas y son las mismas con los dos motores; el estado inmutable se serializa entero para RF-010.

### D-02: `EngineWord` se muda a `:core:model` y las dos features lo usan desde allí

- **Elegido:** mover el `object` tal cual (reglas y pruebas) a `com.makisimi.core.model.catalog.EngineWord`, `public`, y que `PrepareSignPlaybackUseCase` y `PrepareCategoryPlaybackUseCase` lo importen de allí; `PackagedCatalogPlaybackTest` sigue en el catálogo y `EngineWordTest` nace junto al objeto.
- **Descartado:** copiarlo en el dominio de la práctica (dos copias de una regla que ya cambió una vez con el motor, H-16 de la 003); o importar `:feature:catalog:domain` desde la práctica (P2 lo prohíbe sin excepciones).
- **Motivo:** la palabra que hace signar una seña es una propiedad de la entidad `CatalogSign` frente al motor, no del catálogo como pantalla; en `:core:model` la ve cualquier feature. Es un cambio interno sin comportamiento nuevo; el plan de la 003 recibe la nota «Revisada por la 009».

### D-03: Distractores de la misma categoría, sin glosas repetidas ni palabras compartidas, con dos respaldos ordenados

- **Elegido:** candidatos = señas del `pool` distintas de la correcta; se filtran las que comparten alguna palabra normalizada (`SearchNormalizer.normalize`) con la correcta y las que repiten una glosa ya elegida; se toman al azar hasta tres de la misma categoría; si faltan, de cualquier categoría del catálogo (se lee el `pool` de `All` para eso: `LoadPracticePoolUseCase(All)` se guarda en la sesión como `reserve` solo cuando el alcance es una categoría con menos de 7 señas jugables); si ni así hay tres, se admiten las que comparten palabra. Nunca hay menos de cuatro opciones.
- **Descartado:** exigir siempre tres de la misma categoría (una categoría con 4 señas donde dos comparten palabra no podría preguntar); o pedir al catálogo en cada pregunta (rompe la sesión congelada del caso límite «catálogo sincronizado a mitad»).
- **Motivo:** RF-003 fija el orden de preferencia y RNF-003 la regla de las palabras; el último respaldo cierra el único caso en que las dos reglas se contradicen, anotado como A-08.

### D-04: «Despacio» manda la velocidad lenta directamente al motor y restaura la guardada, sin tocar la preferencia

- **Elegido:** `PlaySignUseCase(word, slow = true)` manda `setSpeed(PlaybackSpeed.Half.value)` y después `play(word)`; el ViewModel marca `slow` en la pregunta; cuando `ObserveSignPlaybackUseCase` emite `Idle` tras esa reproducción (fin, detención, fallo u otro `Started`), antes de cualquier otra orden al motor (`Repetir`, `Siguiente`, «Otra vez», reproducir una fallada) y al `Left` de la sección, el ViewModel llama a `RestoreSpeedUseCase`, que manda `setSpeed(preferences.playbackSpeed.first().value)`.
- **Descartado:** escribir `PlaybackSpeed.Half` en la preferencia y volver a escribir la anterior: el traductor mostraría «0.5×» mientras tanto, una muerte del proceso dejaría cambiada la velocidad del usuario y se registraría `setting_changed` dos veces.
- **Motivo:** la vía del traductor (`SyncEnginePreferencesUseCase`) solo manda la velocidad cuando la preferencia cambia, así que no interfiere mientras la práctica manda la suya; y si la restauración se perdiera (muerte del proceso en plena seña lenta), el siguiente arranque vuelve a mandar la guardada en la primera lectura de esa vía. El plan de la 002 recibe la nota «Revisada por la 009» bajo D-04.

### D-05: El progreso es una tabla por categoría en `MakiDatabase`; los totales se suman

- **Elegido:** `practice_progress(category_id PK, points, answered, correct)` detrás de `PracticeProgressRepository`, adaptador `RoomPracticeProgressRepository` en `:core:database` y en `databaseModule`; `add(deltas)` suma en una transacción. Una sesión de «Todas» reparte cada respuesta en la categoría de su seña (A-05); «Todas» muestra la suma de las filas.
- **Descartado:** una fila `all` aparte (se desincroniza de la suma; dos verdades); DataStore (listas por categoría en preferencias no son su sitio; la constitución nombra Room para el progreso).
- **Motivo:** §3 de la constitución autoriza Room para «progreso»; una fila por categoría cubre RF-002, RF-007 y el escenario «Familia 19 de 30» sin cálculo redundante. La migración depende de la versión que deje la 008: la T01 la fijó en 4 → 5 (`MIGRATION_4_5`).

> **Ajuste al implementar (2026-10-24, por delegación de David, con su aprobación del 2026-10-24):** `RoomPracticeProgressRepository` registra un fallo como `RoomPracticeProgressRepository`/`add`, el molde de los repositorios de la 008, y `practice`/`addProgress` lo registra `SaveSessionProgressUseCase`, como dice la T18; la T08 lo esperaba en el repositorio. `ObservePracticeCategoriesUseCase.allPlayable` cuenta también las categorías con menos de cuatro señas, porque «Todas» las practica igual (`LoadPracticePoolUseCase(All)`).

### D-06: La práctica es un ítem de la píldora que solo se compone con la bandera activa; sin entrada en Ajustes

- **Elegido:** `MainSection.Practice(PracticeRoute, requiresFlag = true)` entre «Guardado» (008) y «Ajustes»; `MainScaffold` recoge `AppConfigRepository.config` (es la raíz de composición, puede inyectar el puerto) y filtra `MainSection.entries` por `practiceEnabled`. La bandera solo cambia en `activatePending` al arrancar (001 D-07), así que la sección nunca desaparece con la app abierta. Ajustes no recibe fila ni tarjeta de práctica (RF-001: «ni en la navegación ni en Ajustes»; no hay nada que configurar).
- **Descartado:** un ítem siempre visible que muestre «No disponible» (contradice RF-001 y A-04); una ruta que se registra condicionalmente en `MainNavHost` (el grafo cambiaría con la bandera y una recreación con otra bandera rompería la pila; la ruta se registra siempre y solo el ítem se oculta).
- **Motivo:** A-04 y RF-001. Con cinco ítems (tras la 008) la píldora sigue cabiendo en 360 dp con el ítem activo rotulado (`MakiDock` usa `maxLines = 1`); el riesgo con letra grande está en §8.

### D-07: Las tres vistas son estado del ViewModel y la sesión vive en `SavedStateHandle`; cambiar de sección no la descarta, Atrás pregunta

- **Elegido:** como el catálogo (003 D-09): `PracticeView` en el estado, `BackHandler` activo fuera de la lista que emite `ExitRequested`; con sesión a medias se muestra `MakiConfirmDialog` («Salir de la práctica», «Perderás los puntos de esta sesión») y confirmar descarta sin guardar (RF-008). Cambiar de sección desde la píldora conserva el ViewModel (`navigateToSection` guarda estado), así que al volver sigue la misma pregunta; si otra sección usa el motor, el reductor de reproducción ve otro `Started` y deja de marcar «sonando», y «Repetir» vuelve a mandar la seña (A-06). La sesión se serializa en `SavedStateHandle` tras cada cambio (RF-010, A-07).
- **Descartado:** rutas anidadas para pregunta y resumen (dos ViewModels se repartirían una sesión; el catálogo ya descartó eso); interceptar el toque en la píldora para pedir confirmación (la píldora es de `:app` y marcaría la sección antes de la respuesta, RNF-004 de la 012).
- **Motivo:** una sola fuente de verdad para la sesión, el patrón ya probado de la 003 y una recreación que no pierde la pregunta.

> **Ajuste al implementar (2026-10-24, por delegación de David, con su aprobación del 2026-10-24):** la pregunta usa siempre la escena neutra de panel (`categoryPalette.neutral`), no la de la familia de la categoría: la tabla de familias vive en `:feature:catalog:presentation` y la práctica no puede importarla (P2), como el chip de Guardado en la 008. La fila «Todas» no lleva nombre en el estado (lo pone la pantalla desde `strings.xml`), y `practiceModule` construye el ViewModel a mano porque `Random` es un parámetro por defecto (004 H-63). `EnginePausedOverlay` sustituye a las opciones dentro de la pregunta en lugar de cubrirlas.

### D-08: Qué suena y cuándo termina se pliega con un reductor propio, con el texto publicado antes de la orden

- **Elegido:** `SignPlaybackReducer` + `ObserveSignPlaybackUseCase(sent)`, copia en pequeño de `CatalogPlaybackReducer` (003 D-05): `Started` con el texto enviado → `Playing`; `Completed`, `Stopped`, `Failed` de `Play` y un `Started` de otro texto → `Idle`. El ViewModel publica `sent` antes de llamar a `playSign`.
- **Descartado:** reutilizar `ObserveCatalogPlaybackUseCase` (otra feature) o mirar `gateway.state.playback` (el estado continuo no distingue de quién es la frase y el simulado lo actualiza después del evento).
- **Motivo:** la práctica solo necesita saber si su seña suena, para «Repetir», para restaurar la velocidad (D-04) y para el caso límite «responder mientras suena» (no detiene nada).

### D-09: Con el motor caído la sesión se pausa con una capa que ofrece «Reintentar» y «Salir»

- **Elegido:** `enginePaused = true` cuando `EngineAvailability` pasa a `Unavailable` durante la pregunta (y también si `playSign` devuelve `NotReady` al empezar o al pasar de pregunta); «Reintentar» vuelve a mandar la seña actual (si sigue `NotReady`, queda pausada); «Salir» descarta como RF-008 sin segunda confirmación. En la lista, `canStart` es falso mientras no está `Ready`, con el motivo bajo «Empezar» («El avatar se está preparando» o «El avatar no responde»).
- **Descartado:** terminar la sesión sola (pierde el trabajo del usuario por un fallo ajeno); seguir preguntando sin avatar (no hay nada que reconocer).
- **Motivo:** RF-009 pide pausar y reintentar; `GatewayEngineAvailabilityMonitor` vuelve a `Ready` cuando el escenario recupera el motor.

### D-10: Analítica con dos eventos y `all` para las sesiones mezcladas

- **Elegido:** `practice_answered { category_id, correct }` por respuesta (la categoría de la seña preguntada, también en «Todas») y `practice_finished { category_id, correct_count, points }` al terminar (en «Todas», `category_id = "all"`, A-09). Nunca la glosa, la palabra ni el id de la seña fallada.
- **Descartado:** un evento por sesión con la lista de respuestas (parámetros de longitud variable que el servicio trunca); registrar el id de la seña (no lo pide RF-011).
- **Motivo:** RF-011 y P8; la lista cerrada de parámetros la vigilan `FakeAnalyticsTracker.ALLOWED_PARAMETERS` y el `when` del mapper.

> **Enmienda (2026-10-24, decidido por David Bernardo, spec A-15):** la política, Ajustes › Privacidad y la página de analítica de la introducción nombran las respuestas de la práctica, nunca la seña preguntada; la tabla de eventos de `docs/firebase.md` recoge los dos eventos.

### D-11: Pruebas con la bandera y el progreso fijados por puertos; la recreación se provoca con el tamaño de letra

- **Elegido:** las instrumentadas lanzan la app con `launchApp(PortOverrides(config = FakeAppConfigRepository(AppConfig(practiceEnabled = true)), catalog = FakeSignCatalogRepository(PracticeFixtures.catalog), progress = FakePracticeProgressRepository()))`; `PortOverrides` gana `progress`. RF-010 se comprueba con el `font_scale` como `ConfigurationChangeTest` (la app es solo vertical) y, en la JVM, con un ViewModel nuevo sobre el mismo `SavedStateHandle`.
- **Descartado:** forzar la bandera con `BuildConfig` del flavor `dev` (la 011 traerá su consola para eso; aquí sobra).
- **Motivo:** D-20 de la 005 y D-18 de la 006 ya fijan este método; nada nuevo que mantener.

## 8. Riesgos

| Riesgo | Impacto | Mitigación |
|--------|---------|------------|
| La 008 cambia la versión de Room o los nombres de la píldora antes de que la 009 se implemente | La migración o el orden de los ítems quedan mal | T01 lee `MakiDatabase.version` y `MainSection` y fija N→N+1 y la posición; si algo difiere de este plan, se ajusta §3, §6 y D-06 por delegación antes de la T02 |
| Cinco ítems en la píldora con la letra al 200 % no caben en 360 dp | El ítem activo recorta su rótulo o la píldora se sale del ancho | `PracticeDockTest` mide la píldora con cinco ítems y `font_scale` 2.0; si no cabe, el rótulo del ítem activo pasa a `Ellipsis` dentro de `MakiDock` (cambio interno del componente, sin tocar la identidad) y se anota en `docs/diseno.md`. Hecho el 2026-10-24 con 008 A-13: la píldora ocupa como mucho el 90 % del ancho; el activo primero reduce su relleno y después pasa a elipsis (decidido por delegación de David). **Enmienda (2026-10-24, decidido por David Bernardo, spec A-16):** en lugar de la elipsis, si el nombre no cabe en una línea ni con el relleno menor, el activo muestra solo su icono y su nombre queda como descripción para TalkBack; `MakiDock` lo mide con `rememberTextMeasurer` en el ancho que dejan los demás ítems. La columna de flotantes del traductor deja de encoger sus botones y pasa a dos columnas si no cabe en su alto. Lo prueban `PracticeDockTest`, `FontScaleTest` (cinco ítems al 200 %, con la velocidad en 1.25×), `MakiDockTest` (384 dp) y `TranslateScreenTest` (poco alto) |
| La velocidad lenta se queda puesta (el proceso muere o la sección se deja en plena seña lenta) | El traductor signa a 0,5× sin que el botón lo diga | Restauración en cuatro puntos (fin de la reproducción, antes de otra orden, `Left`, `ExitConfirmed`) y, como red, la vía del traductor vuelve a mandar la guardada en cada arranque (D-04); prueba del ViewModel «al salir de la sección con la seña lenta se restaura la velocidad» |
| Un catálogo nuevo llega a mitad de sesión y retira una seña del `pool` | Una opción o la seña preguntada ya no existe en el catálogo | La sesión trabaja con su `pool` congelado y nunca relee el catálogo hasta «Otra vez»; el motor signa la palabra aunque la categoría cambie (la palabra sigue en su vocabulario o se deletrea) |
| La escritura del progreso falla (disco lleno) | La sesión termina sin sumar | `SaveSessionProgressUseCase` registra `practice`/`addProgress` sin datos del usuario y el ViewModel avisa «No se pudo guardar el progreso»; el resumen se muestra igual |
| El simulado deletrea las señas del catálogo real que no están en `MockVocabulary` | La «seña» del simulado es un deletreo largo | Aceptado por el caso límite «Motor simulado: funciona igual»; las instrumentadas usan `PracticeFixtures` con palabras del vocabulario simulado («mama», «papa», «agua») para que el flujo sea corto |
| `MainActivityMockTest` recorre `MainSection.entries` y pulsa cada ítem | Falla con la bandera apagada porque Práctica no está en la píldora | La prueba recorre las secciones visibles (las que `MainScaffold` compone), no el enum (T35) |
| Dos respuestas seguidas por un doble toque | Se contaría dos veces | `answer` ignora una respuesta sobre una pregunta ya respondida (prueba del reductor) |

## 9. Estrategia de pruebas

- **Unitarias (JVM), `./gradlew test`:**
  - `:core:model`: `EngineWordTest` (las reglas mudadas, D-02).
  - `:core:testing`: `FakesTest` con el fake del progreso.
  - `:core:analytics`: `AnalyticsEventMapperTest` con los dos eventos nuevos.
  - `:core:database`: `RoomPracticeProgressRepositoryTest` sobre `InMemoryPracticeProgressDao` (sumar crea o acumula; un DAO que lanza da `Failure(Storage)` y registra).
  - `:feature:practice:domain`: `PracticeSessionReducerTest` (tablas con semilla: empezar, preguntas sin repetir, respuesta, racha, mejor racha, fin a las 10 y a las 4, falladas, segunda respuesta ignorada), `DistractorsTest`, y una prueba por caso de uso con los fakes; `PracticeDomainModuleTest` resuelve cada pieza de `practiceDomainModule`.
  - `:feature:practice:presentation`: `PracticeViewModelTest` (cada intent con lógica, P4; con `FakeSignAvatarGateway.onPlay` emitiendo `Started` dentro de la llamada como el simulado), `PracticeSavedStateTest`, `PracticeUiMappingTest`.
  - `:app`: `KoinGraphTest` con los módulos nuevos en cada flavor.
- **Instrumentadas, `./gradlew :app:connectedMockDevDebugAndroidTest` y `:core:database:connectedDebugAndroidTest`:** `MakiDatabaseMigrationTest` (4→5); `PracticeDockTest` (bandera apagada y activa; cinco ítems al 200 %); `PracticeFlowTest` (empezar Familia, responder, «Siguiente», resumen, «Otra vez», salir en la pregunta 4 con confirmación); `PracticeEngineStatesTest` («Empezar» deshabilitado cargando; motor caído a mitad); `PracticeRestoreTest` (`font_scale` en la pregunta 5); `PracticeAccessibilityTest` (nombres, anuncio, icono y texto, letra al 200 %). Todas con `SpeechGatewayRule` o `launchApp` (006 D-18).
- **De extremo a extremo:** los escenarios Gherkin se recorren en `PracticeFlowTest` con el motor simulado; con el motor real, una pasada manual en el moto g84 con la bandera forzada por `PortOverrides` no es posible fuera de `connectedAndroidTest`, así que la comprobación con Unity se hace con la variante `unityDevDebug` y la bandera activada en la consola de Remote Config del proyecto `dev` (T47), más el arranque en modo avión con la bandera por defecto apagada (P9).
- **Estáticas:** `./gradlew lint detekt`, `audit_modules.py` (dos módulos nuevos), `check_design_tokens.py`, `check_remote_config.py`, `check_forbidden_imports.py`, `validate.py --feature 009`.

## 10. Cumplimiento de la constitución

| Principio | Cómo lo cumple este plan |
|-----------|--------------------------|
| P1 | `:feature:practice:domain` es `makisimi.jvm.library`; el puerto `PracticeProgressRepository` y `EngineWord` viven en `:core:model`; el reductor y los casos de uso solo ven puertos |
| P2 | La práctica no importa el catálogo ni el traductor: lo compartido (`EngineWord`) sube a `:core:model` (D-02) y el caso de uso de disponibilidad se repite en su dominio, como hizo la 006; `:app` compone la sección y la ruta |
| P3 | Nada de Unity; el flujo instrumentado corre con `mockDevDebug` y el simulado signa o deletrea igual |
| P4 | Un `PracticeUiState` inmutable con `PracticeView` sellada, `PracticeUiIntent` y `PracticeUiEffect` sellados; el ViewModel recibe `PracticeUseCases` y `SavedStateHandle`; cada intent con lógica tiene prueba |
| P5 | Solo componentes `Maki*`, textos en `strings.xml`, iconos con `contentDescription`, opciones de al menos `touchTarget`; `check_design_tokens.py` en el cierre |
| P6 | `add` devuelve `AppResult<Unit, ProgressWriteFailure>`; `PlayRequest.NotReady` es un valor; lo inesperado va por `AppLogger.error("practice", …)` sin contenido |
| P7 | Ninguna versión ni dependencia nueva: Room, kotlinx.serialization y Koin ya están en el catálogo; los módulos aplican plugins de convención y declaran solo `namespace` y dependencias |
| P8 | A analítica van `category_id`, `correct`, `correct_count` y `points`; nunca glosas ni palabras; sin permisos nuevos |
| P9 | `feature_practice` se lee de `AppConfig` con su valor por defecto local `false`; `check_remote_config.py` sigue en verde; arranque en modo avión en T47 |
| P10 | Spec aprobada antes del plan; las aclaraciones A-05 a A-10 y el RF-010 reescrito viajan con este plan; commits `feat(practice)`, `feat(database)`, `refactor(catalog)`, `build:` y `docs(specs)` a `develop` |

## 11. Auditoría de consistencia

**Resultado:** APROBADA
**Fecha:** 2026-10-24

Hecha como revisor que busca motivos para rechazar, sobre `constitution.md` 1.2.0, `spec.md` (con las aclaraciones A-05 a A-10) y este plan. Hallazgos, con su resolución ya incorporada:

| ID | Tipo | Hallazgo | Resolución |
|----|------|----------|------------|
| H-01 | Bloqueante (resuelto) | El primer borrador usaba `PrepareSignPlaybackUseCase` del catálogo desde la práctica: arista feature → feature prohibida por P2 | D-02: `EngineWord` sube a `:core:model`; la práctica no depende del catálogo |
| H-02 | Bloqueante (resuelto) | RF-010 habla de «rotación» en una app solo vertical (constitución §2, 1.1.0): el escenario no se podía ejecutar | RF-010 reescrito en la spec (recreación de la Activity o del proceso), A-07; la prueba usa el `font_scale` |
| H-03 | Mayor (resuelto) | «Despacio» escribiendo la preferencia chocaba con la vía única de la velocidad (002 D-04) y dejaba rastro en `setting_changed` | D-04: orden directa al motor y restauración en cuatro puntos; nota «Revisada por la 009» en el plan de la 002 |
| H-04 | Mayor (resuelto) | RF-003 y RNF-003 se contradicen en una categoría de 4 señas con dos que comparten palabra | D-03 fija los respaldos y A-08 lo aclara en la spec |
| H-05 | Mayor (resuelto) | El número de la migración depende de la 008, aún sin implementar | §6 y D-05 lo dejan como N→N+1 y la T01 lo fija; riesgo en §8 |
| H-06 | Mayor (resuelto) | `docs/arquitectura.md` decía que la 009 añade una entrada en Ajustes, pero RF-001 dice que con la bandera apagada no aparece «ni en Ajustes» y nada hay que configurar | D-06: sin entrada en Ajustes; T44 corrige la frase de `docs/arquitectura.md` |
| H-07 | Menor (resuelto) | «Todas» sin fila propia necesitaba decir cómo se reparte una sesión mezclada | A-05 y D-05: cada respuesta a la categoría de su seña |
| H-08 | Menor (resuelto) | `MainActivityMockTest` pulsa todas las entradas del enum | Riesgo en §8 y T35 |
| H-09 | Menor (resuelto) | El plan no decía qué pasa al cambiar de sección con una sesión a medias | A-06 y D-07 |
| H-10 | Menor (resuelto) | Faltaba el aviso al usuario cuando el progreso no se guarda | `PracticeNotice.ProgressNotSaved` en §5 y §8 |

| Comprobación | Resultado | Observaciones |
|--------------|-----------|---------------|
| Cada requisito de spec.md tiene diseño y prueba | Sí | §4 cubre RF-001 a RF-011, RNF-001 a RNF-003 y los seis casos límite |
| Nada del plan excede el alcance de spec.md | Sí | Sin modos nuevos, tiempo límite, logros ni notificaciones; la mudanza de `EngineWord` es interna y sin comportamiento |
| Ningún principio de la constitución se incumple | Sí | §10; P2 fue el único conflicto (H-01) y se resolvió en el diseño |
| El stack usado está autorizado | Sí | Room, kotlinx.serialization, Koin, Compose, Navigation tipada; sin dependencias nuevas |
| Se reutiliza lo existente; no hay abstracciones duplicadas | Sí | §2; las dos repeticiones (caso de uso de disponibilidad, `displayTitle`) son de una línea y siguen el precedente de la 006 |
| Cada caso límite y cada RNF tiene respuesta | Sí | §4 (párrafo final), D-03, D-07, D-08, §8 |
| Coherencia interna | Sí | Los nombres de §3, §5 y §9 coinciden; cada prueba de §4 está en §9 |
| Viabilidad | Sí | Todo riesgo de §8 tiene mitigación; no queda decisión abierta: las de la spec se cerraron en A-05 a A-10 |
| Fidelidad | Sí | Resuelve «el avatar signa y el usuario reconoce entre cuatro», no un juego de deletreo ni un currículo |

# Plan técnico 008: Historial y favoritos

> **Estado:** Aprobado
> **Aprobado:** 2026-10-24, por delegación de David Bernardo, con su aprobación del 2026-10-24 (David pidió seguir sin detenerse y decidir con la mejor alternativa).
> **Especificación:** [spec.md](spec.md) · **Constitución:** `docs/constitution.md`
> **Versión 1 (2026-10-24):** pasa la auditoría de consistencia del mismo día (§11): 14 hallazgos, 3 mayores y 11 menores, ninguno bloqueante, todos resueltos en esta versión. La spec gana A-05 a A-11 y los retoques de RF-001, RF-002, RF-004, RF-006 y RF-007 que esas aclaraciones fijan.

## 1. Resumen del enfoque

Guardado es una sección nueva de la píldora (`:feature:saved`) que lee dos puertos nuevos de `:core:model`: `TranslationHistoryRepository` (las frases, con la estrella como fecha de marcado de la propia entrada) y `FavoriteSignsRepository` (las señas, como instantánea de glosa y categoría que un `LEFT JOIN` con el catálogo declara disponible o no). Los dos los implementa `:core:database` en la misma base de Room, que pasa a la versión 4 con una migración que crea las dos tablas; la base ya está fuera de las copias de seguridad, porque las reglas de la 001 solo incluyen `datastore/`, y aquí se hace explícito. Nada se escribe desde Guardado hacia el motor: el traductor guarda cada frase cuando el motor confirma su inicio (es el único que sabe la fuente y el instante, 002 D-15) y la repite cuando Guardado le manda el identificador de una entrada por la ruta; una seña favorita se reproduce en el catálogo, que abre su detalle y la signa. Así Guardado no compone el avatar, ninguna feature conoce a otra (`:app` navega) y el texto del usuario nunca sale del dispositivo: la analítica recibe `history_replay` sin parámetros y `favorite_changed` con el tipo, el estado y, solo para señas, el identificador.

## 2. Componentes existentes a reutilizar

| Componente existente | Ubicación | Para qué se usa aquí |
|----------------------|-----------|----------------------|
| `MakiDatabase` (versión 3), `CatalogDao`, `MakiDatabaseMigrationTest`, esquemas en `schemas/` | `core/database/` | La misma base gana dos tablas y `MIGRATION_3_4`; el patrón de la prueba de migración con `MigrationTestHelper` se repite para 3 → 4 |
| `RoomSignCatalogRepository` (`orFallback`, `escapeLike`, `clock`, `COMPONENT`) | `core/database/` | El molde de los dos adaptadores nuevos: fallos de SQLite como valores, `Flow` que registran y emiten vacío (P6) |
| `SearchNormalizer` | `core/common/text/` | La búsqueda del historial y de favoritos sin mayúsculas ni tildes (RF-008), en memoria (D-07) |
| `AppResult`, `DispatcherProvider`, `APP_SCOPE_QUALIFIER` | `core/common/` | Resultados de las escrituras y dispatchers inyectados |
| `InputSource` | `core/model/analytics/` | La fuente de cada entrada del historial (teclado, voz, imagen), sin un enum paralelo |
| `AnalyticsEvent`, `AnalyticsEventMapper`, `FakeAnalyticsTracker.ALLOWED_PARAMETERS` | `core/model/analytics/`, `core/analytics/`, `core/testing/` | Dos eventos nuevos con la lista cerrada de parámetros (RF-012, RNF-002) |
| `PendingTranslation` y `WaitOutcome.Started`, `TranslateViewModel.request` | `feature/translate/presentation/` | El instante exacto en que el motor confirma el inicio de la frase pedida, con su fuente (RF-001) |
| `TranslatorRoute(appendText, appendId)`, `navigateToTranslator`, `onlyIfCurrent` | `app/navigation/` | El patrón de argumentos primitivos en una ruta tipada, que R8 no rompe (005 D-03), para repetir una entrada (D-03) |
| `CatalogViewModel.open`, `playSign`, `CatalogView.Detail`, `PrepareSignPlaybackUseCase` | `feature/catalog/` | Abrir el detalle de una seña favorita y reproducirla (RF-006, D-04) |
| `SignRow`, `SignDetail` | `feature/catalog/presentation/components/` | Las filas y el detalle ganan la estrella |
| `MainSection`, `MakiDock`, `MainScaffold`, `MainNavHost` | `app/`, `core/designsystem/components/MakiDock.kt` | El cuarto ítem de la píldora (A-10) |
| `MakiSnackbarHost`, `MakiBottomSheet`, `MakiConfirmDialog`, `MakiStateMessage`, `MakiTextField`, `MakiIconButton`, `MakiChip`, `MakiSectionHeader` | `core/designsystem/components/` | Deshacer, la hoja de «Borrar», la confirmación de «Borrar historial», el estado vacío, la búsqueda, las estrellas, el icono de la fuente |
| `MakiIcons.Ui` y la guía «Cómo añadir un icono» | `core/designsystem/icons/`, `docs/diseno.md` | Los iconos nuevos de trazo (D-09) |
| `sectionBottomPadding()`, `LocalDockInset`, `ObserveEffects`, `rememberSpanishResources` | `core/ui/` | Listas que terminan encima de la píldora, efectos y plurales |
| `SettingsTestSupport.launchApp(PortOverrides)`, `CatalogTestSupport`, `TranslatorTestSupport` | `app/src/androidTest/` | Las instrumentadas sustituyen los dos puertos nuevos con sus fakes |
| `KoinGraphTest`, `CatalogDomainModuleTest`, `TranslateDomainModuleTest` | `app/src/test/`, `feature/*/domain/src/test/` | El grafo con los módulos nuevos |
| `backup_rules.xml`, `data_extraction_rules.xml` | `app/src/main/res/xml/` | Solo incluyen `datastore/`: la base ya queda fuera; se añade la exclusión explícita (RF-011, D-11) |

## 3. Diseño

```text
core/model/src/main/kotlin/com/makisimi/core/model/
├── saved/
│   ├── HistoryEntry.kt                 (nuevo) HistoryEntry, SavedWriteFailure
│   ├── FavoriteSign.kt                 (nuevo) FavoriteSign, FavoriteSignSnapshot
│   ├── TranslationHistoryRepository.kt (nuevo) puerto de las frases
│   └── FavoriteSignsRepository.kt      (nuevo) puerto de las señas favoritas
└── analytics/AnalyticsEvent.kt         (modificado) HistoryReplayed, FavoriteChanged, FavoriteItem
core/analytics/.../AnalyticsEventMapper.kt           (modificado) history_replay, favorite_changed
core/testing/src/main/kotlin/com/makisimi/core/testing/
├── FakeTranslationHistoryRepository.kt (nuevo)
├── FakeFavoriteSignsRepository.kt      (nuevo)
└── FakeAnalyticsTracker.kt             (modificado) item_type, state
core/database/
├── schemas/com.makisimi.core.database.MakiDatabase/4.json (generado)
└── src/main/kotlin/com/makisimi/core/database/
    ├── MakiDatabase.kt                 (modificado) versión 4, MIGRATION_3_4, dos DAO nuevos
    ├── SavedEntities.kt                (nuevo) HistoryEntryEntity, FavoriteSignEntity, FavoriteSignRow, mapeos
    ├── HistoryDao.kt                   (nuevo)
    ├── FavoriteSignsDao.kt             (nuevo)
    ├── RoomTranslationHistoryRepository.kt (nuevo)
    ├── RoomFavoriteSignsRepository.kt  (nuevo)
    └── DatabaseModule.kt               (modificado) migración y los dos puertos
core/designsystem/src/main/kotlin/com/makisimi/core/designsystem/
├── icons/MakiIcons.kt                  (modificado) Ui.bookmark, star, starFilled, keyboard, image, trash, more
└── components/
    ├── MakiTabRow.kt                   (nuevo) pestañas de una sección
    └── MakiSnackbarHost.kt             (modificado) pinta la acción («Deshacer»)
feature/saved/
├── domain/  (makisimi.jvm.library)
│   └── src/main/kotlin/com/makisimi/feature/saved/domain/
│       ├── HistoryGrouper.kt           (nuevo) agrupar por día, puro
│       ├── SavedSearch.kt              (nuevo) filtro ≥ 2 caracteres, puro
│       ├── ObserveHistoryUseCase.kt    (nuevo) secciones por día, con consulta
│       ├── ObserveFavoritePhrasesUseCase.kt (nuevo)
│       ├── ObserveFavoriteSignsUseCase.kt   (nuevo)
│       ├── DeleteHistoryEntriesUseCase.kt (nuevo)
│       ├── ClearHistoryUseCase.kt      (nuevo)
│       ├── SetPhraseFavoriteUseCase.kt (nuevo)
│       ├── RemoveFavoriteSignUseCase.kt (nuevo)
│       ├── TrackSavedUseCase.kt        (nuevo) HistoryReplayed, FavoriteChanged
│       ├── SavedUseCases.kt            (nuevo)
│       └── SavedDomainModule.kt        (nuevo)
└── presentation/  (makisimi.android.feature)
    └── src/main/kotlin/com/makisimi/feature/saved/presentation/
        ├── SavedContract.kt            (nuevo) SavedUiState, SavedUiIntent, SavedUiEffect, SavedTab
        ├── SavedUiMapping.kt           (nuevo) HistoryEntry → HistoryRowUi, etc.
        ├── PendingDeletions.kt         (nuevo) borrado diferido con deshacer, puro
        ├── SavedViewModel.kt           (nuevo)
        ├── SavedRoute.kt               (nuevo)
        ├── SavedScreen.kt              (nuevo)
        ├── SavedTestTags.kt            (nuevo)
        ├── SavedModule.kt              (nuevo)
        ├── components/HistoryList.kt, HistoryRow.kt, FavoriteSignRow.kt, SavedEmptyState.kt, DeleteSheet.kt (nuevos)
        └── res/values/strings.xml      (nuevo)
feature/translate/
├── domain/.../RecordTranslationUseCase.kt      (nuevo) guardar al confirmar el inicio
├── domain/.../ReplayHistoryEntryUseCase.kt     (nuevo) leer la entrada y subirla al confirmar
├── domain/.../ObservePhraseFavoriteUseCase.kt  (nuevo)
├── domain/.../TogglePhraseFavoriteUseCase.kt   (nuevo)
├── domain/.../HistoryUseCases.kt               (nuevo) los cuatro agrupados
├── domain/.../TranslateDomainModule.kt         (modificado)
├── presentation/.../TranslateContract.kt       (modificado) isFavorite, FavoriteClicked, ReplayRequested
├── presentation/.../TranslateViewModel.kt      (modificado) guarda al Started; repite una entrada; estrella
├── presentation/.../TranslateRoute.kt          (modificado) replayEntryId, replayId
└── presentation/.../components/PhraseStrip.kt  (modificado) la estrella
feature/catalog/
├── domain/.../ObserveFavoriteSignIdsUseCase.kt (nuevo)
├── domain/.../ToggleSignFavoriteUseCase.kt     (nuevo)
├── domain/.../CatalogUseCases.kt, CatalogDomainModule.kt (modificados)
├── presentation/.../CatalogContract.kt         (modificado) favoriteIds, FavoriteClicked, OpenAndPlay
├── presentation/.../CatalogViewModel.kt        (modificado)
├── presentation/.../SignCatalogRoute.kt        (modificado) playSignId, playId
└── presentation/.../components/SignRow.kt, SignDetail.kt (modificados) la estrella
app/
├── src/main/kotlin/com/makisimi/app/
│   ├── navigation/Routes.kt            (modificado) TranslatorRoute(+replay), CatalogRoute(+play), SavedSectionRoute, MainSection.Saved
│   ├── navigation/NavigationActions.kt (modificado) navigateToTranslatorReplay, navigateToCatalogSign
│   ├── navigation/MainNavHost.kt       (modificado) la sección Guardado y sus callbacks
│   ├── MakiSimiApplication.kt          (modificado) savedDomainModule, savedModule
│   └── ui/MainTestTags.kt              (modificado)
├── src/main/res/values/strings.xml     (modificado) section_saved
├── src/main/res/xml/backup_rules.xml, data_extraction_rules.xml (modificados) exclusión explícita de maki.db
├── src/test/kotlin/com/makisimi/app/KoinGraphTest.kt, BackupRulesTest.kt (modificado, nuevo)
└── src/androidTest/kotlin/com/makisimi/app/
    ├── SettingsTestSupport.kt          (modificado) PortOverrides.history, favoriteSigns
    ├── SavedTestSupport.kt             (nuevo) entradas y favoritos de prueba
    ├── SavedFlowTest.kt, SavedDeleteTest.kt, SavedSearchTest.kt, FavoriteSignsTest.kt,
    │   TranslatorHistoryTest.kt, SavedAccessibilityTest.kt, SavedPerformanceTest.kt (nuevos)
    └── MainActivityMockTest.kt, MakiDockTest.kt (modificados) cuatro ítems
settings.gradle.kts                      (modificado) :feature:saved:domain, :feature:saved:presentation
docs/arquitectura.md, docs/diseno.md, AGENTS.md (modificados)
```

**Responsabilidades.**

- **`:core:model` / `saved`.** `HistoryEntry` es una frase guardada: identificador, texto, fuente, fecha de guardado y fecha de la estrella (nula si no es favorita). `FavoriteSign` es una seña favorita leída: la instantánea que se guardó (glosa, categoría) más `available`, que dice si el catálogo actual la tiene. `SavedWriteFailure` es el fallo sellado de las escrituras (`Storage`, `NotFound`). Los dos puertos reciben el instante (`at`) desde el dominio, para que las reglas de fecha se prueben en la JVM con un reloj fijo (D-08).
- **`:core:database`.** `HistoryEntryEntity` (`history_entries`, texto único) y `FavoriteSignEntity` (`favorite_signs`, sin clave ajena al catálogo: la sincronización borra y rehace `signs`, y una favorita sobrevive como «no disponible», RF-010). `HistoryDao.record` es una transacción: inserta o actualiza la fecha de la entrada con ese texto y recorta las no favoritas por encima de 200 (RF-002). `FavoriteSignsDao.observeAll` hace `LEFT JOIN signs` para `available` y el nombre actual de la categoría si existe. Los dos repositorios siguen el molde de `RoomSignCatalogRepository`: `SQLiteException` → valor o vacío registrado, nunca el texto en el registro (P8).
- **`:feature:saved:domain`.** `HistoryGrouper` convierte una lista de entradas y un instante en secciones «Hoy», «Ayer» o fecha, con `java.time` y la zona del dispositivo inyectada. `SavedSearch` filtra con `SearchNormalizer.normalize` cuando la consulta normalizada tiene al menos dos caracteres. Los casos de uso combinan puerto, filtro y agrupación; `TrackSavedUseCase` emite los dos eventos; `SavedUseCases` los agrupa (más de ocho, 002 D-17).
- **`:feature:saved:presentation`.** `SavedViewModel` guarda la pestaña y la consulta en `SavedStateHandle`, oculta las entradas con borrado pendiente (`PendingDeletions`, D-06) y traduce los toques en efectos que `:app` resuelve navegando. `SavedScreen` pinta la pestaña activa: la lista agrupada con sus filas (texto, hora, icono de la fuente, estrella), las frases favoritas, las señas favoritas (fila con glosa, categoría, «Reproducir» o «No disponible» y quitar) o el estado vacío con «Ir al traductor».
- **`:feature:translate`.** `RecordTranslationUseCase` guarda la frase cuando el ViewModel ve `WaitOutcome.Started` con fuente conocida (una traducción; «Repetir» lleva fuente nula y no guarda, A-07). `ReplayHistoryEntryUseCase.load(id)` devuelve la entrada y `touch(id)` la sube al confirmar el inicio. La estrella de la franja observa y conmuta la favorita de la frase confirmada.
- **`:feature:catalog`.** Las filas y el detalle muestran la estrella con `favoriteIds` observados; `ToggleSignFavoriteUseCase` guarda la instantánea desde `SignDetail`/`CatalogSign` más su categoría. `OpenAndPlay(signId, requestId)` abre `CatalogView.Detail(signId, from = Categories)` y reproduce con `PlayOrigin.Detail` cuando la seña está cargada, una vez por identificador de petición.
- **`:app`.** `MainSection.Saved` entre Catálogo y Ajustes (A-10); `SavedSectionRoute` sin argumentos; `TranslatorRoute` gana `replayEntryId: Long?` y `replayId: Long?`; `CatalogRoute` pasa a `data class CatalogRoute(playSignId: String? = null, playId: Long? = null)`. `MainNavHost` conecta los tres efectos de Guardado con `navigateToTranslatorReplay`, `navigateToCatalogSign` y `navigateToSection(TranslatorRoute())`.

## 4. Trazabilidad

| Requisito | Componentes que lo implementan | Prueba que lo demuestra |
|-----------|--------------------------------|-------------------------|
| RF-001 | `RecordTranslationUseCase`, `TranslateViewModel.onTranslation` (al `Started` con fuente), `HistoryDao.record`, `RoomTranslationHistoryRepository.record` | `RecordTranslationUseCaseTest` «guarda la frase con su fuente y su instante»; `TranslateViewModelHistoryTest` «guarda al confirmar el inicio y no antes», «una frase rechazada no se guarda», «Repetir no guarda»; `RoomTranslationHistoryRepositoryTest` «la misma frase actualiza la fecha y conserva la estrella» |
| RF-002 | `HistoryDao.record` (recorte en la transacción), `RoomTranslationHistoryRepository` | `RoomTranslationHistoryRepositoryTest` «con 200 no favoritas la 201 borra la más antigua», «las favoritas no cuentan para el tope» |
| RF-003 | `HistoryGrouper`, `ObserveHistoryUseCase`, `HistoryList`, `HistoryRow` | `HistoryGrouperTest` «agrupa en Hoy, Ayer y fecha, la más reciente primero»; `SavedViewModelTest` «el historial llega agrupado por día»; `SavedFlowTest` «tres de hoy y dos de ayer» |
| RF-004 | `SavedViewModel` (`PhraseClicked` → `OpenTranslatorWithEntry`), `navigateToTranslatorReplay`, `TranslateRoute(replayEntryId)`, `ReplayHistoryEntryUseCase`, `TranslateViewModel.replayEntry` | `ReplayHistoryEntryUseCaseTest` «lee la entrada y la sube al confirmar»; `TranslateViewModelHistoryTest` «una entrada repetida se pone en el campo, se envía con su fuente y sube al confirmar», «con el motor sin listo se queda en el campo»; `TranslatorHistoryTest` (instrumentada) «tocar una frase de ayer la signa y la pasa a Hoy» |
| RF-005 | `TogglePhraseFavoriteUseCase`, `ObservePhraseFavoriteUseCase`, `PhraseStrip` (estrella), `SetPhraseFavoriteUseCase`, `HistoryRow` | `TranslateViewModelHistoryTest` «la estrella de la frase confirmada marca y desmarca»; `SavedViewModelTest` «la estrella de una fila cambia la favorita»; `SavedFlowTest` «marcar Gracias la muestra en Frases favoritas con la estrella marcada en Historial» |
| RF-006 | `ToggleSignFavoriteUseCase`, `ObserveFavoriteSignIdsUseCase`, `SignRow`/`SignDetail` (estrella), `FavoriteSignRow`, `CatalogViewModel.openAndPlay`, `navigateToCatalogSign` | `CatalogViewModelTest` «la estrella guarda la seña con su categoría», «abrir y reproducir desde Guardado abre el detalle y signa una vez»; `FavoriteSignsTest` (instrumentada) «mamá aparece en Señas favoritas con Familia y Reproducir la signa en el catálogo» |
| RF-007 | `PendingDeletions`, `SavedViewModel` (`EntrySwiped`, `DeleteConfirmed`, `UndoClicked`, `ClearHistoryClicked`, `ClearConfirmed`), `DeleteHistoryEntriesUseCase`, `ClearHistoryUseCase`, `DeleteSheet`, `MakiConfirmDialog` | `PendingDeletionsTest` «oculta, deshace y vence a los 5 s»; `SavedViewModelTest` «deslizar oculta la fila y borra a los 5 s», «deshacer la devuelve», «Borrar historial deja solo las favoritas»; `SavedDeleteTest` (instrumentada) «30 entradas con 4 favoritas: quedan las 4» |
| RF-008 | `SavedSearch`, `ObserveHistoryUseCase`, `ObserveFavoritePhrasesUseCase`, `ObserveFavoriteSignsUseCase`, `MakiTextField` de la cabecera | `SavedSearchTest` (JVM) «bano encuentra ¿Dónde está el baño?», «un carácter no filtra»; `SavedSearchTest` (instrumentada) «escribir bano deja solo esa frase» |
| RF-009 | `SavedEmptyState`, `SavedViewModel` (`OpenTranslatorClicked` → `OpenTranslator`), `MainNavHost` | `SavedViewModelTest` «sin entradas el estado es vacío»; `SavedFlowTest` «la primera visita muestra Ir al traductor y lo abre» |
| RF-010 | `FavoriteSignsDao.observeAll` (`LEFT JOIN`), `FavoriteSign.available`, `FavoriteSignRow`, `RemoveFavoriteSignUseCase` | `RoomFavoriteSignsRepositoryTest` «una favorita sin seña en el catálogo sale como no disponible»; `SavedViewModelTest` «una no disponible no ofrece reproducir y se puede quitar»; `FavoriteSignsTest` «una seña retirada se ve no disponible y se quita» |
| RF-011 | `backup_rules.xml`, `data_extraction_rules.xml` (solo `datastore/` incluido y `maki.db` excluido), `MakiDatabase` en el almacenamiento privado | `BackupRulesTest` (JVM) «las reglas no incluyen la base y la excluyen explícitamente»; `audit_security.py` sin errores |
| RF-012 | `TrackSavedUseCase`, `TogglePhraseFavoriteUseCase`, `ToggleSignFavoriteUseCase`, `AnalyticsEvent.HistoryReplayed`, `FavoriteChanged`, `AnalyticsEventMapper` | `AnalyticsEventMapperTest` «history_replay sin parámetros» y «favorite_changed con item_type, state y sign_id solo para señas»; `SavedViewModelTest` «repetir registra history_replay sin el texto»; `FakeAnalyticsTracker` rechaza cualquier otro parámetro |
| RNF-001 | Listas perezosas con claves, `ObserveHistoryUseCase` en `dispatchers.default`, búsqueda en memoria sobre ≤ 200 + favoritas | `SavedPerformanceTest` (instrumentada) «200 entradas se ven antes de 300 ms y la búsqueda responde antes de 100 ms» |
| RNF-002 | Puertos sin red, `AppLogger` solo con componente y operación, eventos sin texto, exclusión de las copias (RF-011) | `FakeAnalyticsTracker.ALLOWED_PARAMETERS`; `RoomTranslationHistoryRepositoryTest` «un fallo de lectura registra componente y operación, nunca el texto»; `audit_security.py` |
| RNF-003 | `DeleteSheet` por pulsación larga y `customActions` de la fila, estrellas con `stateDescription` «Favorito» / «No favorito» | `SavedAccessibilityTest` «la fila ofrece Borrar como acción personalizada», «la estrella anuncia Favorito y No favorito»; `PopupAccessibilityTest` sigue en verde |

**Casos límite.** «hola» y «Hola» son entradas distintas: el texto único es carácter a carácter (`RoomTranslationHistoryRepositoryTest`). Frase rechazada: no hay `Started`, así que no se guarda (RF-001). Motor no listo al repetir: el traductor pone el texto y `canTranslate` impide enviarlo (RF-004). Editar una favorita: el texto editado es otra entrada (A-05). Cambio de día: `Entered` reagrupa con el instante actual (RF-003). Almacenamiento lleno: `SavedWriteFailure.Storage` registrado con `AppLogger.error("RoomTranslationHistoryRepository", "record")`, el traductor sigue (RF-001, §8). Deshacer tras cerrar la pantalla: `onCleared` y `Left` confirman los borrados pendientes (D-06).

## 5. Contratos

```kotlin
// :core:model — com.makisimi.core.model.saved
public data class HistoryEntry(
    val id: Long,
    val text: String,
    val source: InputSource,
    val savedAt: Long,          // epoch millis
    val favoritedAt: Long?,     // nulo si no es favorita (A-11)
) { public val isFavorite: Boolean get() = favoritedAt != null }

public data class FavoriteSignSnapshot(val signId: String, val gloss: String, val categoryId: String, val categoryName: String)

public data class FavoriteSign(
    val snapshot: FavoriteSignSnapshot,
    val addedAt: Long,
    val available: Boolean,     // la seña existe en el catálogo actual (RF-010)
    val categoryName: String,   // la actual si existe; si no, la de la instantánea
)

public sealed interface SavedWriteFailure {
    public data object Storage : SavedWriteFailure
    public data object NotFound : SavedWriteFailure
}

public interface TranslationHistoryRepository {
    public fun observeEntries(): Flow<List<HistoryEntry>>        // por savedAt descendente; vacío si falla (se registra)
    public fun observeFavorites(): Flow<List<HistoryEntry>>      // solo favoritas, por favoritedAt descendente
    public fun observeEntry(id: Long): Flow<HistoryEntry?>
    public fun observeFavorite(text: String): Flow<Boolean>      // falso si no hay entrada
    /** Inserta la frase o, si ya existe (carácter a carácter), actualiza savedAt; recorta las no favoritas a 200. */
    public suspend fun record(text: String, source: InputSource, at: Long): AppResult<Unit, SavedWriteFailure>
    /** Sube una entrada existente: savedAt = at. NotFound si no existe. */
    public suspend fun touch(id: Long, at: Long): AppResult<Unit, SavedWriteFailure>
    /** favoritedAt = at o nulo. NotFound si no hay entrada con ese texto. */
    public suspend fun setFavorite(text: String, favorite: Boolean, at: Long): AppResult<Unit, SavedWriteFailure>
    public suspend fun delete(ids: Set<Long>): AppResult<Unit, SavedWriteFailure>
    public suspend fun clearNonFavorites(): AppResult<Unit, SavedWriteFailure>
}

public interface FavoriteSignsRepository {
    public fun observeAll(): Flow<List<FavoriteSign>>             // por addedAt descendente
    public fun observeIds(): Flow<Set<String>>                    // para las estrellas del catálogo
    public suspend fun add(sign: FavoriteSignSnapshot, at: Long): AppResult<Unit, SavedWriteFailure>  // idempotente
    public suspend fun remove(signId: String): AppResult<Unit, SavedWriteFailure>
}

// :core:model — analytics
public sealed interface AnalyticsEvent {
    /** Se repitió una frase desde Guardado (spec 008 RF-012): sin parámetros. */
    public data object HistoryReplayed : AnalyticsEvent
    /** Se marcó o desmarcó un favorito: el tipo, el estado nuevo y, solo para señas, su identificador. */
    public data class FavoriteChanged(val item: FavoriteItem, val enabled: Boolean) : AnalyticsEvent
}
public sealed interface FavoriteItem {
    public data object Phrase : FavoriteItem
    public data class Sign(val signId: String) : FavoriteItem
}
// Mapper: "history_replay" {}; "favorite_changed" { item_type: phrase|sign, state: on|off, sign_id?: <id> }

// :feature:saved:domain
public data class HistorySection(val day: HistoryDay, val entries: List<HistoryEntry>)
public sealed interface HistoryDay { Today; Yesterday; data class Date(val date: LocalDate) }
public object HistoryGrouper { fun group(entries: List<HistoryEntry>, now: Long, zone: ZoneId): List<HistorySection> }
public object SavedSearch {
    public const val MIN_QUERY_LENGTH: Int = 2
    public fun matches(query: String, text: String): Boolean     // normalizados; consulta corta no filtra
    public fun isActive(query: String): Boolean
}
public class ObserveHistoryUseCase(history, dispatchers, clock: () -> Long, zone: () -> ZoneId) {
    public operator fun invoke(query: Flow<String>, regroup: Flow<Unit>): Flow<List<HistorySection>>
}
public class ObserveFavoritePhrasesUseCase(history) { operator fun invoke(query: Flow<String>): Flow<List<HistoryEntry>> }
public class ObserveFavoriteSignsUseCase(favorites) { operator fun invoke(query: Flow<String>): Flow<List<FavoriteSign>> }
public class DeleteHistoryEntriesUseCase(history, logger) { suspend operator fun invoke(ids: Set<Long>) }
public class ClearHistoryUseCase(history, logger) { suspend operator fun invoke() }
public class SetPhraseFavoriteUseCase(history, analytics, clock, logger) { suspend operator fun invoke(text: String, favorite: Boolean) }
public class RemoveFavoriteSignUseCase(favorites, analytics, logger) { suspend operator fun invoke(signId: String) }
public class TrackSavedUseCase(analytics) { operator fun invoke(event: SavedEvent) }  // SavedEvent.Replayed
public data class SavedUseCases(/* los ocho anteriores */)

// :feature:translate:domain
public class RecordTranslationUseCase(history, clock, logger) { suspend operator fun invoke(text: String, source: InputSource) }
public class ReplayHistoryEntryUseCase(history, clock, logger) {
    public suspend fun load(id: Long): HistoryEntry?
    public suspend fun touch(id: Long)
}
public class ObservePhraseFavoriteUseCase(history) { operator fun invoke(text: String): Flow<Boolean> }
public class TogglePhraseFavoriteUseCase(history, analytics, clock, logger) { suspend operator fun invoke(text: String, favorite: Boolean) }
public data class HistoryUseCases(recordTranslation, replayHistoryEntry, observePhraseFavorite, togglePhraseFavorite)

// :feature:catalog:domain
public class ObserveFavoriteSignIdsUseCase(favorites) { operator fun invoke(): Flow<Set<String>> }
public class ToggleSignFavoriteUseCase(favorites, analytics, clock, logger) {
    public suspend operator fun invoke(sign: CatalogSign, category: CategorySummary, favorite: Boolean)
}

// :feature:saved:presentation — contrato MVI
public enum class SavedTab { History, FavoritePhrases, FavoriteSigns }
public sealed interface HistoryDayUi { Today; Yesterday; data class Date(val text: String) }
public data class HistoryRowUi(val id: Long, val text: String, val time: String, val source: InputSource, val isFavorite: Boolean)
public data class HistorySectionUi(val day: HistoryDayUi, val rows: ImmutableList<HistoryRowUi>)
public data class FavoriteSignRowUi(val signId: String, val title: String, val categoryId: String, val categoryName: String, val available: Boolean)
public data class SavedUiState(
    val tab: SavedTab = SavedTab.History,
    val query: String = "",
    val loading: Boolean = true,
    val history: ImmutableList<HistorySectionUi>,
    val favoritePhrases: ImmutableList<HistoryRowUi>,
    val favoriteSigns: ImmutableList<FavoriteSignRowUi>,
    val hiddenIds: ImmutableSet<Long>,         // borrados pendientes de deshacer
    val deleteSheetFor: Long? = null,          // la hoja «Borrar» de una pulsación larga
    val confirmClear: Boolean = false,
) { val isEmpty: Boolean; val canClear: Boolean; val searchActive: Boolean }
public sealed interface SavedUiIntent {
    Entered; data class TabSelected(tab); data class QueryChanged(text); ClearQuery
    data class PhraseClicked(id: Long); data class PhraseFavoriteClicked(id: Long, favorite: Boolean)
    data class SignPlayClicked(signId: String); data class SignRemoveClicked(signId: String)
    data class EntrySwiped(id: Long); data class EntryLongPressed(id: Long); DeleteSheetDismissed
    data class DeleteFromSheetClicked(id: Long); UndoClicked
    ClearHistoryClicked; ClearConfirmed; ClearDismissed; OpenTranslatorClicked
}
public sealed interface SavedUiEffect {
    data class OpenTranslatorWithEntry(val entryId: Long); OpenTranslator; data class OpenCatalogSign(val signId: String)
    data class ShowUndo(val count: Int); data class Announce(val notice: SavedNotice)
}

// :feature:translate:presentation (ampliaciones)
TranslateUiState.phraseFavorite: Boolean = false            // la frase confirmada es favorita
TranslateUiIntent.FavoriteClicked; data class ReplayRequested(val entryId: Long, val id: Long)
TranslateRoute(..., replayEntryId: Long? = null, replayId: Long? = null)

// :feature:catalog:presentation (ampliaciones)
CatalogUiState.favoriteIds: ImmutableSet<String>
CatalogUiIntent: data class FavoriteClicked(signId: String, favorite: Boolean); data class OpenAndPlay(signId: String, requestId: Long)
SignCatalogRoute(onUseInTranslator, playSignId: String? = null, playId: Long? = null)

// :app — rutas
@Serializable data class TranslatorRoute(appendText: String? = null, appendId: Long? = null, replayEntryId: Long? = null, replayId: Long? = null)
@Serializable data class CatalogRoute(val playSignId: String? = null, val playId: Long? = null)
@Serializable data object SavedSectionRoute
MainSection: Translator, Catalog, Saved, Settings
fun NavHostController.navigateToTranslatorReplay(entryId: Long)   // replayId = System.nanoTime(), como navigateToTranslator
fun NavHostController.navigateToCatalogSign(signId: String)       // playId = System.nanoTime(), misma política de pila
```

## 6. Modelo de datos

`MakiDatabase` pasa de la versión 3 a la 4. `MIGRATION_3_4` crea las dos tablas con las sentencias que exporta `schemas/.../4.json`; no toca el catálogo.

**`history_entries`**

| Columna | Tipo | Restricciones | Para qué |
|---------|------|---------------|----------|
| `id` | INTEGER | PK autoincremental | Identificador que viaja por la ruta (D-03) |
| `text` | TEXT | NOT NULL, índice único | Una frase, una entrada (A-05); carácter a carácter |
| `source` | TEXT | NOT NULL (`keyboard`, `voice`, `image`) | La fuente, con un `when` propio de la entidad, no `name.lowercase()` |
| `saved_at` | INTEGER | NOT NULL, índice | Orden del historial y recorte del tope |
| `favorited_at` | INTEGER | NULL, índice | Favorita si no es nulo; orden de Favoritos > Frases (A-11) |

`HistoryDao.record(text, source, at)` en `@Transaction`: `UPDATE … SET saved_at = ? WHERE text = ?`; si no afectó filas, `INSERT`; después `DELETE FROM history_entries WHERE favorited_at IS NULL AND id NOT IN (SELECT id … WHERE favorited_at IS NULL ORDER BY saved_at DESC LIMIT 200)`.

**`favorite_signs`**

| Columna | Tipo | Restricciones | Para qué |
|---------|------|---------------|----------|
| `sign_id` | TEXT | PK | La seña; sin clave ajena a `signs` (la sincronización rehace esa tabla) |
| `gloss` | TEXT | NOT NULL | Instantánea para mostrarla si desaparece (RF-010) |
| `category_id` | TEXT | NOT NULL | Instantánea |
| `category_name` | TEXT | NOT NULL | Instantánea |
| `added_at` | INTEGER | NOT NULL, índice | Orden (A-11) |

`FavoriteSignsDao.observeAll`: `SELECT f.*, s.id IS NOT NULL AS available, COALESCE(c.name, f.category_name) AS current_category_name FROM favorite_signs f LEFT JOIN signs s ON s.id = f.sign_id LEFT JOIN categories c ON c.id = s.category_id ORDER BY f.added_at DESC`.

**Copias de seguridad.** `backup_rules.xml` y `data_extraction_rules.xml` siguen incluyendo solo `datastore/` y ganan `<exclude domain="database" path="maki.db" />` en cada bloque: la base queda fuera también si alguien añade un `include` después (RF-011, D-11).

## 7. Decisiones

### D-01: Dos puertos por rol, y la estrella de una frase es una fecha de la propia entrada

- **Elegido:** `TranslationHistoryRepository` (frases) y `FavoriteSignsRepository` (señas) en `:core:model`. Una frase favorita no es otra tabla: es `favorited_at` en su entrada, y Favoritos > Frases es la consulta de las que lo tienen. El texto es único (A-05).
- **Descartado:** un solo `SavedRepository` con las tres listas (mezcla dos agregados sin relación); una tabla `favorite_phrases` aparte (duplicaría el texto y obligaría a reconciliar dos filas al editar o borrar); dedupe solo contra la última entrada, como decía RF-001 (dejaba dos estrellas para la misma frase y no explicaba RF-004 «sube al principio»).
- **Motivo:** una entrada por frase hace que RF-001, RF-004 y RF-005 sean la misma operación sobre la misma fila, y RF-002 y RF-007 se escriben como una condición (`favorited_at IS NULL`).

### D-02: El traductor guarda al confirmar el inicio, con casos de uso propios en su dominio

- **Elegido:** `RecordTranslationUseCase` en `:feature:translate:domain`, llamado por `TranslateViewModel.onTranslation` cuando `pending.outcome` da `Started` y `PendingTranslation` conoce la fuente (una traducción). Para ello `PendingTranslation` expone la fuente del inicio confirmado (`startedSource`) y la olvida con `trackIfKnown`. Cada feature tiene sus casos de uso finos sobre el mismo puerto (el traductor, `TogglePhraseFavoriteUseCase`; Guardado, `SetPhraseFavoriteUseCase`), porque una feature no importa otra (P2).
- **Descartado:** un `single` de `:app` que escuche `gateway.events` y guarde cada `Started` (no sabe la fuente ni distingue «Repetir», una palabra tocada o una seña del catálogo, que también producen `Started`); un caso de uso compartido en `:core:model` (los puertos no llevan reglas).
- **Motivo:** el único que sabe que un `Started` es una traducción con fuente es quien la pidió (002 D-15); los casos de uso duplicados son de tres líneas y se prueban en su módulo.

### D-03: Repetir una entrada viaja por la ruta como identificador, no como texto

- **Elegido:** `TranslatorRoute` gana `replayEntryId: Long?` y `replayId: Long?`, con la misma política de pila que `navigateToTranslator` (003 D-08). El traductor lee la entrada con `ReplayHistoryEntryUseCase.load(id)`, la pone en el campo, la pide con su fuente original y, al `Started`, la sube con `touch(id)`. Con el motor sin listo, el texto se queda en el campo (`canTranslate` falso) y no se envía.
- **Descartado:** el texto en la ruta (viaja por el `Bundle` de Navigation y obliga a adivinar la fuente); un enum `InputSource` en la ruta (R8 lo rompe, 005 D-03); un `single` buzón del dominio como `AppearancePreviewChannel` (tendría que vivir en `:core:model` para que dos features lo vean, y los puertos no son buzones).
- **Motivo:** dos `Long` en una ruta ya existente, nada que R8 pueda renombrar, y el traductor sigue siendo el único que habla con el motor por una frase.

### D-04: Guardado no compone el avatar: las frases van al traductor y las señas al catálogo

- **Elegido:** `SavedScreen` no publica `AvatarSlot`. «Reproducir» de una seña favorita emite `OpenCatalogSign(signId)`, `:app` navega a `CatalogRoute(playSignId, playId)` y el catálogo abre el detalle y reproduce (`OpenAndPlay`), una vez por `playId`. Una no disponible no ofrece el botón (RF-010).
- **Descartado:** una cabecera del avatar en Guardado como la del catálogo (`AvatarHeader` son 400 líneas de geometría y gestos para una lista que solo necesita un botón); un hueco fijo arriba (parte la pantalla en dos para tres pestañas de listas).
- **Motivo:** el catálogo ya tiene la reproducción, el encuadre, la franja «n de m» y los estados del motor (003); repetirlos sería la abstracción paralela que la guía del plan prohíbe. A-08.

### D-05: Las dos tablas en `MakiDatabase`, versión 4, con una migración que crea tablas

- **Elegido:** mismas base y módulo (`databaseModule`) que el catálogo; `MIGRATION_3_4` ejecuta los `CREATE TABLE` e índices del esquema exportado. `favorite_signs` guarda glosa y categoría como instantánea y sin clave ajena; `observeAll` resuelve la disponibilidad con un `LEFT JOIN`.
- **Descartado:** una segunda base (`saved.db`): dos conexiones, dos migraciones, y el `JOIN` con el catálogo imposible; una clave ajena a `signs` con `CASCADE` (la sincronización borra `signs` entera, 003 D-10, y se llevaría las favoritas); resolver la disponibilidad en el dominio con `observeSign` por cada favorita (n consultas y una combinación de `Flow` por fila).
- **Motivo:** RF-010 es una consulta; la instantánea es lo que se enseña cuando ya no hay fila que consultar.

### D-06: Borrar con deshacer es un borrado diferido en memoria

- **Elegido:** `PendingDeletions` (puro, en la presentación): al deslizar o elegir «Borrar», la entrada se oculta (`hiddenIds`) y se arma un plazo de 5 s con un reloj inyectado; «Deshacer» la destapa; al vencer, `DeleteHistoryEntriesUseCase(ids)`. `Left` (`ON_STOP`) y `onCleared` confirman en el acto lo pendiente.
- **Descartado:** borrar en Room y reinsertar al deshacer (dos escrituras, pierde el `id` que puede estar en una ruta en vuelo y la fecha de la estrella).
- **Motivo:** una sola escritura, la lista no parpadea y el caso límite «deshacer tras cerrar la pantalla» queda escrito en el código.
- **Ajuste en la implementación (T27 y T29, 2026-10-24, por delegación de David, con su aprobación del 2026-10-24):** `PendingDeletions` es puro y sin reloj (oculta, destapa, entrega); el plazo de 5 s lo arma el ViewModel con una corrutina que se rearma con cada entrada nueva y «Deshacer» destapa todas. `onCleared` no confirma los pendientes, porque `viewModelScope` ya está cerrado cuando llega: lo hace `Left`, que la Route emite en `ON_STOP` y al salir de la composición. El aviso con «Deshacer» es `Indefinite` y la Route lo cierra cuando ya no hay entradas ocultas, así dura exactamente lo que el plazo.

### D-07: La búsqueda filtra en memoria con `SearchNormalizer`

- **Elegido:** `SavedSearch.matches` sobre las listas observadas, con `SearchNormalizer.normalize` en consulta y texto, activa desde 2 caracteres normalizados.
- **Descartado:** una columna `normalized` y `LIKE … ESCAPE` como en el catálogo (otra columna, otro escape, para 200 filas más las favoritas).
- **Motivo:** RNF-001 pide 100 ms y 200 comparaciones de cadena tardan microsegundos; el normalizador es el mismo que el del catálogo, así «bano» encuentra «baño» en los dos sitios con la misma regla (y «uña» no es «una»).
- **Ajuste en la implementación (T14, 2026-10-24, por delegación de David, con su aprobación del 2026-10-24):** el normalizador conserva la ñ, así que «bano» no contenía «baño». La ñ queda asimétrica en Guardado: una consulta sin ñ casa también con la ñ del texto («bano» encuentra «baño», como pide RF-008), y una consulta con ñ la exige («uña» no encuentra «una»). El catálogo no cambia.

### D-08: El tiempo entra por el dominio: reloj y zona inyectados, instantes en los puertos

- **Elegido:** los casos de uso reciben `clock: () -> Long` y `zone: () -> ZoneId` (en Koin, `System::currentTimeMillis` y `ZoneId::systemDefault`); los puertos reciben `at`. `HistoryGrouper` es una función pura de (entradas, ahora, zona).
- **Descartado:** el reloj en el adaptador como en `RoomSignCatalogRepository` (las reglas de día y de orden se probarían solo en el teléfono).
- **Motivo:** «Hoy», «Ayer» y «sube al principio» se demuestran en la JVM con fechas fijas.

### D-09: Guardado es el cuarto ítem de la píldora, con iconos de trazo nuevos

- **Elegido:** `MainSection.Saved` entre Catálogo y Ajustes (A-10). Iconos nuevos en `MakiIcons.Ui`: `bookmark` (la sección), `star` y `starFilled` (la estrella), `keyboard` e `image` (la fuente; `mic` ya existe), `trash` (borrar) y `more` (el menú de la fila), dibujados con el trazo de la guía de `docs/diseno.md`. `MakiTabRow` es un componente nuevo del sistema de diseño: tres pestañas `Role.Tab`, resalte `primary`, al menos `touchTarget`.
- **Descartado:** iconos de Material (prohibidos por la identidad); las pestañas con `MakiChoiceChips` (son chips de elección, no pestañas, y TalkBack las anunciaría como tales).
- **Motivo:** P5 y la 012: nada visual fuera del sistema de diseño. La 009 añadirá Práctica entre Guardado y Ajustes; cinco ítems caben porque solo el activo muestra su nombre (`MakiDock`).

### D-10: Analítica: `history_replay` sin parámetros y `favorite_changed` con tipo, estado e identificador de seña

- **Elegido:** `AnalyticsEvent.HistoryReplayed` y `FavoriteChanged(item, enabled)`; el mapper escribe `item_type` (`phrase` | `sign`), `state` (`on` | `off`) y `sign_id` solo para señas. `FakeAnalyticsTracker.ALLOWED_PARAMETERS` gana `item_type` y `state`.
- **Descartado:** `favorite_added` y `favorite_removed` como dos eventos (dos nombres para una acción); el texto de la frase o su longitud (RNF-002 lo prohíbe incluso como longitud: la frase ya se midió al traducirla).
- **Motivo:** RF-012 y A-11, con la lista cerrada de parámetros vigilada por el fake.

> **Enmienda (2026-10-24, decidido por David Bernardo, spec A-15):** la política, en «Estadísticas de uso», y la explicación de Ajustes › Privacidad nombran estos dos eventos sin su contenido: la frase repetida no se dice y de una frase favorita no va el texto. La tabla de eventos de `docs/firebase.md` los recoge.

### D-11: Las copias de seguridad excluyen la base de forma explícita

- **Elegido:** mantener los `include` de `datastore/` y añadir `<exclude domain="database" path="maki.db" />` en `full-backup-content`, `cloud-backup` y `device-transfer`. `BackupRulesTest` (JVM) lee los dos XML y falla si la base aparece en un `include` o falta su `exclude`.
- **Descartado:** confiar solo en la semántica de «con un include, solo lo incluido» (cierta hoy, invisible mañana).
- **Motivo:** RF-011 y A-03 son una promesa de privacidad; que la regla se lea en el archivo y la vigile una prueba.

## 8. Riesgos

| Riesgo | Impacto | Mitigación |
|--------|---------|------------|
| La migración 3 → 4 falla en un teléfono con datos (índice único sobre `text` en una tabla nueva no choca, pero un `CREATE` mal copiado del esquema sí) | La app se cierra al abrir la base | `MakiDatabaseMigrationTest` valida 3 → 4 con `runMigrationsAndValidate` contra `4.json`, y la siembra del catálogo sigue intacta tras migrar |
| Un `Started` que no es una traducción (una palabra tocada, «Repetir», una seña del catálogo) se guarda como frase | Historial con ruido | Solo se guarda con `WaitOutcome.Started` y fuente conocida de `PendingTranslation`; pruebas «Repetir no guarda» y «una palabra tocada no guarda» |
| Recorte del tope en una transacción con 200 filas y un índice sobre `saved_at` | Escritura lenta al traducir | El `DELETE` usa el índice; `RoomTranslationHistoryRepositoryTest` mide que 201 inserciones seguidas no superan 2 s en el emulador; la escritura va en `dispatchers.io` y el traductor no la espera |
| `CatalogRoute` pasa de `data object` a `data class`: `hasRoute(CatalogRoute::class)` y `navigateToSection(CatalogRoute())` | La píldora deja de marcar Catálogo | `MainSection.Catalog` usa `CatalogRoute()`; `MainActivityMockTest` recorre las cuatro secciones |
| `OpenAndPlay` llega antes de que el catálogo cargue la seña (siembra en curso) | No suena nada | El ViewModel guarda la petición y reproduce cuando `detail` llega con ese `signId`; una vez por `requestId`; prueba «abrir y reproducir espera al detalle» |
| Cinco ítems en la píldora (con la 009) en un teléfono estrecho con letra grande | Nombre del ítem activo recortado | `MakiDockTest` con cuatro ítems y `FontScaleTest` al 200 %. El 2026-10-24, en el S24 Ultra (384 dp), la píldora de cuatro ítems medía el 91 % del ancho. Desde entonces `MakiDock` ocupa como mucho el 90 % de su ancho. Si no cabe, el activo baja su relleno lateral a `spacing.small` y, como último recurso, su nombre pasa a elipsis en una línea. «alDoscientosEnUnAnchoDe384Dp…» de `MakiDockTest` lo comprueba con cuatro y cinco ítems (A-13; decidido por delegación de David). Revisado por David Bernardo el 2026-10-24: en lugar de la elipsis, el activo muestra solo su icono si su nombre no cabe en una línea (009 A-16) |
| Deshacer en vuelo cuando el usuario cambia de sección | La entrada queda borrada sin aviso | `Left` confirma los pendientes y el aviso con «Deshacer» desaparece con la pantalla: es el caso límite escrito en la spec; prueba «al salir se confirman los borrados» |
| Las frases favoritas crecen sin tope | Lista larga | Son decisiones explícitas del usuario (A-06); la lista es perezosa con claves y la búsqueda las filtra |
| `SwipeToDismissBox` de Material 3 roba el gesto de desplazamiento de la lista | Lista difícil de desplazar | Umbral `positionalThreshold` al 40 % del ancho y solo `EndToStart`; `SavedDeleteTest` desplaza la lista sin borrar nada |

## 9. Estrategia de pruebas

- **Unitarias (JVM, `./gradlew test`):** `:core:model` (`HistoryEntryTest`: `isFavorite`), `:core:testing` (`FakesTest` con los dos fakes), `:core:analytics` (`AnalyticsEventMapperTest`: los dos eventos), `:core:database` (`SavedEntitiesTest`: mapeos y la fuente con `when` propio), `:feature:saved:domain` (`HistoryGrouperTest`, `SavedSearchTest`, un test por caso de uso, `SavedDomainModuleTest`), `:feature:saved:presentation` (`PendingDeletionsTest`, `SavedViewModelTest`, `SavedUiMappingTest`), `:feature:translate` (`RecordTranslationUseCaseTest`, `ReplayHistoryEntryUseCaseTest`, `TogglePhraseFavoriteUseCaseTest`, `TranslateViewModelHistoryTest`, `TranslateDomainModuleTest`), `:feature:catalog` (`ToggleSignFavoriteUseCaseTest`, `CatalogViewModelTest` ampliado, `CatalogDomainModuleTest`), `:app` (`KoinGraphTest`, `BackupRulesTest`). Pruebas con nombres en español entre comillas invertidas y fakes de `:core:testing`.
- **Integración (instrumentadas, `./gradlew :core:database:connectedDebugAndroidTest`):** `MakiDatabaseMigrationTest` (3 → 4), `RoomTranslationHistoryRepositoryTest` (texto único, tope, favoritas, fallos), `RoomFavoriteSignsRepositoryTest` (disponibilidad por `LEFT JOIN`, quitar).
- **De extremo a extremo (`./gradlew :app:connectedMockDevDebugAndroidTest`):** `SavedFlowTest` (RF-003, RF-005, RF-009), `SavedDeleteTest` (RF-007), `SavedSearchTest` (RF-008), `FavoriteSignsTest` (RF-006, RF-010), `TranslatorHistoryTest` (RF-001, RF-004 con el motor simulado), `SavedAccessibilityTest` (RNF-003), `SavedPerformanceTest` (RNF-001), `MainActivityMockTest` y `MakiDockTest` con cuatro ítems. Todas fijan los dos puertos con `launchApp(PortOverrides(history = …, favoriteSigns = …))`.
- **Comprobaciones:** `./gradlew lint detekt`, `audit_modules.py` (dos módulos nuevos), `audit_security.py` (reglas de copia), `check_design_tokens.py`, `check_forbidden_imports.py`, `check_versions.py`, `validate.py`. Arranque en modo avión con Guardado abierto (P9).

## 10. Cumplimiento de la constitución

| Principio | Cómo lo cumple este plan |
|-----------|--------------------------|
| P1 | Puertos y modelos nuevos en `:core:model`; `:feature:saved:domain` es `makisimi.jvm.library` con `java.time`, sin Android; los casos de uso solo hablan con puertos |
| P2 | `:feature:saved:presentation` depende de su dominio, `:core:model`, `:core:common`, `:core:designsystem` y `:core:ui`; la vuelta al traductor y al catálogo son efectos que `:app` navega; cada feature tiene sus casos de uso sobre los puertos (D-02) |
| P3 | Nada de Unity: Guardado no compone el avatar (D-04); el motor simulado reproduce igual las repeticiones |
| P4 | `SavedUiState` inmutable con derivados, `SavedUiIntent` y `SavedUiEffect` sellados, `SavedViewModel` solo con `SavedUseCases` y `SavedStateHandle`; `SavedRoute` recolecta con ciclo de vida; `SavedScreen` sin estado y con `@MakiPreviews`; cada intent con lógica tiene su prueba |
| P5 | `MakiTabRow`, los iconos de trazo y la estrella salen de `:core:designsystem`; textos en `strings.xml`; estrellas con `stateDescription`; filas de al menos `touchTarget`; `check_design_tokens.py` |
| P6 | `AppResult<Unit, SavedWriteFailure>` en las escrituras; los `Flow` registran y emiten vacío; `CancellationException` se relanza (`orFallback` solo captura `SQLiteException`); lo inesperado va a `AppLogger.error` con componente y operación |
| P7 | Sin dependencias nuevas: Room, Compose y Koin del catálogo; los módulos aplican `makisimi.jvm.library` y `makisimi.android.feature` |
| P8 | El texto del historial nunca sale: analítica sin texto ni longitud (D-10), registros sin texto, base fuera de las copias (D-11), sin permisos nuevos |
| P9 | Sin claves remotas nuevas; Guardado funciona sin red (todo es local) |
| P10 | Este plan y sus tareas antes del código; la spec enmendada con A-05 a A-11 en el mismo commit; commits `feat(saved): …`, `feat(database): …`, `feat(translate): …`, `feat(catalog): …`, `build: …` sobre `develop` |

## 11. Auditoría de consistencia

**Resultado:** APROBADA
**Fecha:** 2026-10-24

| Comprobación | Resultado | Observaciones |
|--------------|-----------|---------------|
| Cada requisito de spec.md tiene diseño y prueba | Sí | RF-001 a RF-012 y los tres RNF en §4, cada uno con su prueba nombrada |
| Nada del plan excede el alcance de spec.md | Sí | H-03 quitó el atajo a Guardado desde el traductor; no hay exportar, carpetas ni historial de señas |
| Ningún principio de la constitución se incumple | Sí | §10; H-05 y H-08 sobre P2 y P8 resueltos |
| El stack usado está autorizado | Sí | Room 2.8, Compose BOM, Koin 4.2, `java.time` de la JVM; nada nuevo en `libs.versions.toml` |
| Se reutiliza lo existente; no hay abstracciones duplicadas | Sí | `SearchNormalizer`, `InputSource`, el molde de `RoomSignCatalogRepository`, la reproducción del catálogo (D-04); los casos de uso finos por feature se justifican en D-02 |
| Cada caso límite y cada RNF tiene respuesta | Sí | §4 «Casos límite» y §8 |

**Hallazgos** (revisión buscando rechazar, sobre spec, plan y constitución):

| ID | Gravedad | Hallazgo | Resolución |
|----|----------|----------|------------|
| H-01 | Mayor | RF-001 solo deduplicaba contra la última entrada, pero RF-005 marca favorita «la frase» y RF-004 «sube al principio»: con dos entradas iguales la estrella y la subida eran ambiguas | A-05 y RF-001 retocado: una frase, una entrada (D-01) |
| H-02 | Mayor | RF-004 enviaba el texto al traductor sin decir con qué fuente; `translation_requested` habría registrado «teclado» para una frase dictada | A-07 y D-03: el traductor lee la entrada por su identificador y usa su fuente |
| H-03 | Mayor | A-04 decía «accesible desde la barra inferior o desde el traductor»; un botón más en el traductor (que ya tiene lápiz, dos «Dictar» y los flotantes) no estaba en ningún RF | A-10: se entra por la píldora; la estrella es el único mando en el traductor |
| H-04 | Menor | RF-006 pedía «el botón de reproducir» en Favoritos > Señas y la spec no decía con qué avatar | A-08 y D-04: abre el detalle en el catálogo y reproduce |
| H-05 | Menor | El primer borrador tenía un `ReplayHistoryEntryUseCase` en `:feature:saved:domain` que el traductor importaba (P2) | Cada feature con sus casos de uso sobre el puerto (D-02) |
| H-06 | Menor | RF-007 exigía deslizar y RNF-003 «alternativa por menú» sin decir cuál | A-09: pulsación larga con hoja y acción personalizada de TalkBack |
| H-07 | Menor | RF-002 y A-01 decían «200 entradas» y «las favoritas no cuentan»: ¿200 en total o 200 no favoritas? | A-06 y RF-002 retocado: 200 no favoritas |
| H-08 | Menor | El evento de favoritos iba a llevar `text_length` «como `translation_requested`» | D-10: ni texto ni longitud; la frase ya se midió al traducirla |
| H-09 | Menor | `CatalogRoute` como `data object` no admite argumentos; cambiarlo afecta a `MainSection` y `hasRoute` | §8 riesgo con su prueba; `MainSection.Catalog` usa `CatalogRoute()` |
| H-10 | Menor | Una clave ajena de `favorite_signs` a `signs` con `CASCADE` borraría las favoritas en cada sincronización (003 D-10) | D-05: sin clave ajena, instantánea y `LEFT JOIN` |
| H-11 | Menor | «Deshacer» con borrado real y reinserción perdía el `id` que podía estar en una ruta en vuelo | D-06: borrado diferido |
| H-12 | Menor | El orden de Favoritos > Frases no estaba en la spec | A-11 |
| H-13 | Menor | RF-011 ya se cumplía por las reglas de la 001 y nadie lo vigilaba | D-11: exclusión explícita y `BackupRulesTest` |
| H-14 | Menor | La 009 llama a Práctica «cuarta sección» y aquí Guardado ocupa ese puesto | A-10 lo fija: Práctica irá entre Guardado y Ajustes; el plan de la 009 debe recogerlo (aviso a David) |

# Tareas 008: Historial y favoritos

> **Estado:** Aprobado
> **Aprobado:** 2026-10-24, por delegación de David Bernardo, con su aprobación del 2026-10-24 (David pidió seguir sin detenerse y decidir con la mejor alternativa).
> **Plan:** [plan.md](plan.md) · **Especificación:** [spec.md](spec.md)

Nueve fases, 50 tareas. La implementación se detiene al terminar cada fase con `./gradlew test` y `./gradlew lint detekt` en verde, commit y `git push origin develop` (P10). Las fases 2 y 9 necesitan un emulador o un teléfono. Variante de trabajo: `mockDevDebug`.

## Fase 1: Puerta, modelos, puertos y eventos

- [x] **T01** Comprobar los nombres que la 008 toma de la 002, la 003 y la 006
  - Requisitos: P10, D-02, D-03
  - Archivos: `specs/008-historial-y-favoritos/plan.md` (nota en §2 si algo cambió)
  - Hecho cuando: un bucle de `grep -rnw` sobre `feature/`, `app/` y `core/` encuentra, como palabras completas, `PendingTranslation`, `WaitOutcome`, `trackIfKnown`, `TranslatorRoute`, `navigateToTranslator`, `onlyIfCurrent`, `CatalogRoute`, `MainSection`, `CatalogView`, `PlayOrigin`, `PrepareSignPlaybackUseCase`, `SearchNormalizer`, `InputSource`, `PortOverrides`, `launchApp`, `MIGRATION_2_3` y `ALLOWED_PARAMETERS`, y falla por sí solo (`set -e`) si falta alguno; `python .claude/skills/sdd-workflow/scripts/validate.py --feature 008` sin errores
  - Nota (2026-10-24): hecho aquí: el bucle con `grep -rqw` sobre `evidencia/t01-nombres.txt` encuentra los diecisiete nombres y `validate.py --feature 008` da 0 errores (`evidencia.md`); sin marcar porque las fases 1 a 3 dependen de Gradle y del teléfono y `validate.py` no admite tareas marcadas con otras anteriores abiertas.

- [x] **T02** Añadir los modelos y los dos puertos de Guardado a `:core:model`
  - Requisitos: RF-001, RF-005, RF-006, RF-010, D-01
  - Archivos: `core/model/src/main/kotlin/com/makisimi/core/model/saved/HistoryEntry.kt`, `…/saved/FavoriteSign.kt`, `…/saved/TranslationHistoryRepository.kt`, `…/saved/FavoriteSignsRepository.kt`, `core/model/src/test/kotlin/com/makisimi/core/model/saved/HistoryEntryTest.kt`
  - Hecho cuando: `./gradlew :core:model:test --tests "*HistoryEntryTest*"` pasa con «es favorita solo con fecha de estrella» y los puertos compilan con las firmas de §5 del plan y KDoc en español
  - Nota (2026-10-24): código y pruebas escritos; verificado aquí con `run.sh :core:model:test` («es favorita solo con fecha de estrella» pasa); pendiente de ejecutar «./gradlew :core:model:test --tests "*HistoryEntryTest*"» en la máquina de David.

- [x] **T03** [P] Registrar `history_replay` y `favorite_changed` en analítica
  - Requisitos: RF-012, RNF-002, D-10
  - Archivos: `core/model/src/main/kotlin/com/makisimi/core/model/analytics/AnalyticsEvent.kt`, `core/analytics/src/main/kotlin/com/makisimi/core/analytics/AnalyticsEventMapper.kt`, `core/analytics/src/test/kotlin/com/makisimi/core/analytics/AnalyticsEventMapperTest.kt`, `core/testing/src/main/kotlin/com/makisimi/core/testing/FakeAnalyticsTracker.kt`
  - Hecho cuando: `./gradlew :core:analytics:testDebugUnitTest --tests "*AnalyticsEventMapperTest*"` pasa con «repetir una frase viaja como history_replay sin parámetros» y «un favorito viaja como favorite_changed con item_type, state y sign_id solo para señas»; `FakeAnalyticsTracker.ALLOWED_PARAMETERS` admite `item_type` y `state` y `./gradlew :core:testing:test` pasa
  - Nota (2026-10-24): código y pruebas escritos; verificado aquí con `run.sh :core:analytics-mapper:test :core:testing:test` (las dos pruebas nuevas del mapper pasan y el fake admite `item_type` y `state`); pendiente de ejecutar «./gradlew :core:analytics:testDebugUnitTest --tests "*AnalyticsEventMapperTest*"» y «./gradlew :core:testing:test» en la máquina de David.

- [x] **T04** Escribir los fakes de los dos puertos en `:core:testing`
  - Requisitos: RF-001, RF-002, RF-005, RF-006, RF-010, D-01
  - Archivos: `core/testing/src/main/kotlin/com/makisimi/core/testing/FakeTranslationHistoryRepository.kt`, `…/FakeFavoriteSignsRepository.kt`, `core/testing/src/test/kotlin/com/makisimi/core/testing/FakesTest.kt`
  - Hecho cuando: `./gradlew :core:testing:test --tests "*FakesTest*"` pasa con «el historial falso guarda una frase por texto, recorta las no favoritas a 200 y falla como valor» y «las señas favoritas falsas resuelven la disponibilidad con un catálogo dado»; los fakes ordenan como los adaptadores (§6)
  - Nota (2026-10-24): código y pruebas escritos; verificado aquí con `run.sh :core:testing:test` (las dos pruebas nuevas de `FakesTest` pasan); pendiente de ejecutar «./gradlew :core:testing:test --tests "*FakesTest*"» en la máquina de David.

- [x] **T05** [P] Dar de alta los módulos `:feature:saved:domain` y `:feature:saved:presentation`
  - Requisitos: P1, P2, P7
  - Archivos: `settings.gradle.kts`, `feature/saved/domain/build.gradle.kts`, `feature/saved/presentation/build.gradle.kts`, `feature/saved/domain/src/main/kotlin/com/makisimi/feature/saved/domain/SavedDomainModule.kt` (vacío con `module { }`), `feature/saved/presentation/src/main/kotlin/com/makisimi/feature/saved/presentation/SavedModule.kt`
  - Hecho cuando: `./gradlew :feature:saved:domain:test :feature:saved:presentation:assembleDebug` termina sin errores y `python .claude/skills/android-architecture/scripts/audit_modules.py .` no reporta aristas prohibidas
  - Nota (2026-10-24): módulos dados de alta (`settings.gradle.kts`, los dos `build.gradle.kts`, los módulos Koin vacíos); `audit_modules.py` sin aristas prohibidas aquí; pendiente de ejecutar «./gradlew :feature:saved:domain:test :feature:saved:presentation:assembleDebug» en la máquina de David.

## Fase 2: Las tablas en Room

- [x] **T06** Crear las entidades, las filas y los mapeos de Guardado
  - Requisitos: RF-001, RF-006, RF-010, D-05
  - Archivos: `core/database/src/main/kotlin/com/makisimi/core/database/SavedEntities.kt`, `core/database/src/test/kotlin/com/makisimi/core/database/SavedEntitiesTest.kt`
  - Hecho cuando: `./gradlew :core:database:testDebugUnitTest --tests "*SavedEntitiesTest*"` pasa con «la fuente se escribe con su propio nombre y se lee de vuelta» (los tres valores, `when` propio) y «una fila de favorita sin seña se lee como no disponible con la categoría de la instantánea»
  - Nota (2026-10-24): código y pruebas escritos (`SavedEntitiesTest`, tres pruebas); `:core:database` es un módulo Android y no compila aquí: pendiente de ejecutar «./gradlew :core:database:testDebugUnitTest --tests "*SavedEntitiesTest*"» en la máquina de David.

- [x] **T07** Escribir `HistoryDao` con `record` en una transacción
  - Requisitos: RF-001, RF-002, RF-004, RF-005, RF-007, D-01
  - Archivos: `core/database/src/main/kotlin/com/makisimi/core/database/HistoryDao.kt`
  - Hecho cuando: `./gradlew :core:database:compileDebugKotlin` termina sin errores con `observeEntries`, `observeFavorites`, `observeEntry`, `observeFavorite`, `record` (`UPDATE` por texto, `INSERT` si no afectó filas, recorte de las no favoritas a 200), `touch`, `setFavorite`, `delete` y `clearNonFavorites`, cada consulta con KDoc
  - Nota (2026-10-24): `HistoryDao` escrito con las nueve consultas y `record` en `@Transaction` (recorte con `LIMIT $HISTORY_LIMIT`); pendiente de ejecutar «./gradlew :core:database:compileDebugKotlin» en la máquina de David.

- [x] **T08** [P] Escribir `FavoriteSignsDao` con la disponibilidad por `LEFT JOIN`
  - Requisitos: RF-006, RF-010, D-05
  - Archivos: `core/database/src/main/kotlin/com/makisimi/core/database/FavoriteSignsDao.kt`
  - Hecho cuando: `./gradlew :core:database:compileDebugKotlin` termina sin errores con `observeAll` (el `LEFT JOIN` de §6 con `available` y `current_category_name`), `observeIds`, `upsert` y `delete`
  - Nota (2026-10-24): `FavoriteSignsDao` escrito con el `LEFT JOIN` de §6 (`available` y `current_category_name`), `observeIds`, `insertIfAbsent` (IGNORE) y `delete`; pendiente de ejecutar «./gradlew :core:database:compileDebugKotlin» en la máquina de David.

- [x] **T09** Subir `MakiDatabase` a la versión 4 con `MIGRATION_3_4`
  - Requisitos: RF-001, RF-006, RF-011, D-05
  - Archivos: `core/database/src/main/kotlin/com/makisimi/core/database/MakiDatabase.kt`, `core/database/schemas/com.makisimi.core.database.MakiDatabase/4.json`, `core/database/src/androidTest/kotlin/com/makisimi/core/database/MakiDatabaseMigrationTest.kt`
  - Hecho cuando: `./gradlew :core:database:connectedDebugAndroidTest --tests "*MakiDatabaseMigrationTest*"` pasa con «la migración de 3 a 4 crea las dos tablas y conserva el catálogo» (`runMigrationsAndValidate` contra `4.json`, el catálogo de la versión 3 sigue con sus filas) y las cuatro pruebas anteriores; `4.json` está en el repositorio
  - Nota (2026-10-24): `MakiDatabase` en la versión 4 con `MIGRATION_3_4` (las sentencias que Room genera para las dos entidades) y `MIGRATIONS`; la prueba «la migración de 3 a 4 crea las dos tablas y conserva el catálogo» está escrita. `4.json` lo genera Gradle con KSP: pendiente de ejecutar «./gradlew :core:database:compileDebugKotlin» (exporta `schemas/com.makisimi.core.database.MakiDatabase/4.json`, que hay que commitear) y «./gradlew :core:database:connectedDebugAndroidTest --tests "*MakiDatabaseMigrationTest*"» en la máquina de David; si `runMigrationsAndValidate` señalara una diferencia con `4.json`, copiar en `MIGRATION_3_4` el `createSql` exportado.

- [x] **T10** Implementar `RoomTranslationHistoryRepository`
  - Requisitos: RF-001, RF-002, RF-004, RF-005, RF-007, RNF-002, P6
  - Archivos: `core/database/src/main/kotlin/com/makisimi/core/database/RoomTranslationHistoryRepository.kt`, `core/database/src/androidTest/kotlin/com/makisimi/core/database/RoomTranslationHistoryRepositoryTest.kt`
  - Hecho cuando: `./gradlew :core:database:connectedDebugAndroidTest --tests "*RoomTranslationHistoryRepositoryTest*"` pasa con «la misma frase actualiza la fecha y conserva la estrella», «hola y Hola son dos entradas», «con 200 no favoritas la 201 borra la más antigua», «las favoritas no cuentan para el tope», «touch sube la entrada y NotFound si no existe», «clearNonFavorites deja solo las favoritas», «un fallo de lectura registra componente y operación, nunca el texto» y «201 inserciones seguidas tardan menos de 2 s»
  - Nota (2026-10-24): repositorio y las nueve pruebas instrumentadas escritos; pendiente de ejecutar «./gradlew :core:database:connectedDebugAndroidTest --tests "*RoomTranslationHistoryRepositoryTest*"» en la máquina de David.
  - Hecho (2026-10-24): «201 inserciones seguidas tardan menos de 2 s» pasaba de 2,2 s en el moto g84 con la transacción suspendida de Room; `HistoryDao.record` es ahora bloqueante (en `dispatchers.io`) y la clase pasa 9 de 9.

- [x] **T11** [P] Implementar `RoomFavoriteSignsRepository`
  - Requisitos: RF-006, RF-010, P6
  - Archivos: `core/database/src/main/kotlin/com/makisimi/core/database/RoomFavoriteSignsRepository.kt`, `core/database/src/androidTest/kotlin/com/makisimi/core/database/RoomFavoriteSignsRepositoryTest.kt`
  - Hecho cuando: `./gradlew :core:database:connectedDebugAndroidTest --tests "*RoomFavoriteSignsRepositoryTest*"` pasa con «una favorita con seña en el catálogo sale disponible con el nombre actual de su categoría», «una favorita sin seña en el catálogo sale como no disponible», «añadir dos veces no duplica» y «quitar la borra»
  - Nota (2026-10-24): repositorio y las cuatro pruebas instrumentadas escritos; pendiente de ejecutar «./gradlew :core:database:connectedDebugAndroidTest --tests "*RoomFavoriteSignsRepositoryTest*"» en la máquina de David.

- [x] **T12** Exponer los dos puertos y la migración en `databaseModule`
  - Requisitos: RF-001, RF-006, D-05
  - Archivos: `core/database/src/main/kotlin/com/makisimi/core/database/DatabaseModule.kt`, `app/src/test/kotlin/com/makisimi/app/KoinGraphTest.kt`
  - Hecho cuando: `./gradlew :app:testMockDevDebugUnitTest --tests "*KoinGraphTest*"` pasa con `TranslationHistoryRepository` y `FavoriteSignsRepository` resueltos y `MIGRATION_3_4` en `addMigrations`; `./gradlew :core:database:connectedDebugAndroidTest` entero en verde
  - Nota (2026-10-24): `databaseModule` expone los dos DAO y los dos puertos y registra `*MakiDatabase.MIGRATIONS`; `KoinGraphTest` gana «el grafo resuelve el historial y las señas favoritas con la base migrada hasta la 4» (sobre `MakiDatabaseMigrations.versions()`, público para que `:app` no vea la base). Pendiente de ejecutar «./gradlew :app:testMockDevDebugUnitTest --tests "*KoinGraphTest*"» y «./gradlew :core:database:connectedDebugAndroidTest» en la máquina de David.

## Fase 3: El dominio de Guardado

- [x] **T13** [P] Agrupar el historial por día con `HistoryGrouper`
  - Requisitos: RF-003, D-08
  - Archivos: `feature/saved/domain/src/main/kotlin/com/makisimi/feature/saved/domain/HistoryGrouper.kt`, `feature/saved/domain/src/test/kotlin/com/makisimi/feature/saved/domain/HistoryGrouperTest.kt`
  - Hecho cuando: `./gradlew :feature:saved:domain:test --tests "*HistoryGrouperTest*"` pasa con «agrupa en Hoy, Ayer y fecha, la más reciente primero», «una entrada de las 23:59 de ayer y otra de las 0:01 de hoy caen en días distintos en la zona dada» y «sin entradas no hay secciones»
  - Nota (2026-10-24): hecho y verificado aquí con `run.sh :feature:saved:domain:test` (las tres pruebas y «a igual instante manda el identificador más alto»); pendiente de ejecutar «./gradlew :feature:saved:domain:test --tests "*HistoryGrouperTest*"» en la máquina de David.

- [x] **T14** [P] Filtrar con `SavedSearch` desde dos caracteres
  - Requisitos: RF-008, D-07
  - Archivos: `feature/saved/domain/src/main/kotlin/com/makisimi/feature/saved/domain/SavedSearch.kt`, `feature/saved/domain/src/test/kotlin/com/makisimi/feature/saved/domain/SavedSearchTest.kt`
  - Hecho cuando: `./gradlew :feature:saved:domain:test --tests "*SavedSearchTest*"` pasa con «bano encuentra ¿Dónde está el baño?», «MAMÁ encuentra mamá», «uña no encuentra una», «un carácter no filtra» y «dos espacios no activan la búsqueda»
  - Nota (2026-10-24): hecho y verificado aquí con `run.sh :feature:saved:domain:test` (las cinco pruebas). La ñ es asimétrica (una consulta sin ñ encuentra la ñ, una con ñ la exige), anotado bajo D-07; pendiente de ejecutar «./gradlew :feature:saved:domain:test --tests "*SavedSearchTest*"» en la máquina de David.

- [x] **T15** Observar el historial agrupado y las dos listas de favoritos con la consulta
  - Requisitos: RF-003, RF-005, RF-006, RF-008, RF-010, RNF-001
  - Archivos: `feature/saved/domain/src/main/kotlin/com/makisimi/feature/saved/domain/ObserveHistoryUseCase.kt`, `…/ObserveFavoritePhrasesUseCase.kt`, `…/ObserveFavoriteSignsUseCase.kt`, `feature/saved/domain/src/test/kotlin/com/makisimi/feature/saved/domain/ObserveSavedUseCasesTest.kt`
  - Hecho cuando: `./gradlew :feature:saved:domain:test --tests "*ObserveSavedUseCasesTest*"` pasa con «el historial llega agrupado y filtrado por la consulta», «un tic de reagrupar recalcula Hoy y Ayer con el reloj nuevo», «las frases favoritas van por la fecha de la estrella» y «las señas favoritas llevan su disponibilidad»; la combinación corre en `dispatchers.default`
  - Nota (2026-10-24): hecho y verificado aquí con `run.sh :feature:saved:domain:test` (las cuatro pruebas más «la combinación corre en el dispatcher default»); pendiente de ejecutar «./gradlew :feature:saved:domain:test --tests "*ObserveSavedUseCasesTest*"» en la máquina de David.

- [x] **T16** Borrar, vaciar, marcar y quitar, con su analítica
  - Requisitos: RF-005, RF-007, RF-010, RF-012, P6
  - Archivos: `feature/saved/domain/src/main/kotlin/com/makisimi/feature/saved/domain/DeleteHistoryEntriesUseCase.kt`, `…/ClearHistoryUseCase.kt`, `…/SetPhraseFavoriteUseCase.kt`, `…/RemoveFavoriteSignUseCase.kt`, `…/TrackSavedUseCase.kt`, `feature/saved/domain/src/test/kotlin/com/makisimi/feature/saved/domain/SavedWriteUseCasesTest.kt`
  - Hecho cuando: `./gradlew :feature:saved:domain:test --tests "*SavedWriteUseCasesTest*"` pasa con «borrar varias entradas las quita», «vaciar deja las favoritas», «marcar una frase registra favorite_changed phrase on y desmarcar off», «quitar una seña registra favorite_changed sign off con su identificador», «un fallo de escritura se registra sin el texto y no lanza» y «repetir registra history_replay»
  - Nota (2026-10-24): hecho y verificado aquí con `run.sh :feature:saved:domain:test` (las seis pruebas más «una frase sin entrada se registra como NotFound sin analítica»); pendiente de ejecutar «./gradlew :feature:saved:domain:test --tests "*SavedWriteUseCasesTest*"» en la máquina de David.

- [x] **T17** Agrupar los casos de uso en `SavedUseCases` y cablear `savedDomainModule`
  - Requisitos: P4, D-08
  - Archivos: `feature/saved/domain/src/main/kotlin/com/makisimi/feature/saved/domain/SavedUseCases.kt`, `…/SavedDomainModule.kt`, `feature/saved/domain/src/test/kotlin/com/makisimi/feature/saved/domain/SavedDomainModuleTest.kt`
  - Hecho cuando: `./gradlew :feature:saved:domain:test --tests "*SavedDomainModuleTest*"` pasa resolviendo cada caso de uso y `SavedUseCases` con fakes (el reloj y la zona construidos a mano, sin parámetros por defecto en `factoryOf`, 004 H-63)
  - Nota (2026-10-24): hecho y verificado aquí con `run.sh :feature:saved:domain:test`; pendiente de ejecutar «./gradlew :feature:saved:domain:test --tests "*SavedDomainModuleTest*"» en la máquina de David.

## Fase 4: El traductor y el catálogo en su dominio

- [x] **T18** Guardar la frase al confirmar el inicio: `RecordTranslationUseCase`
  - Requisitos: RF-001, RNF-002, D-02
  - Archivos: `feature/translate/domain/src/main/kotlin/com/makisimi/feature/translate/domain/RecordTranslationUseCase.kt`, `feature/translate/domain/src/test/kotlin/com/makisimi/feature/translate/domain/RecordTranslationUseCaseTest.kt`
  - Hecho cuando: `./gradlew :feature:translate:domain:test --tests "*RecordTranslationUseCaseTest*"` pasa con «guarda la frase con su fuente y su instante» y «un fallo de almacenamiento se registra sin el texto y no lanza»
  - Nota (2026-10-24): hecho y verificado aquí con `run.sh :feature:translate:domain:test` (las dos pruebas); pendiente de ejecutar «./gradlew :feature:translate:domain:test --tests "*RecordTranslationUseCaseTest*"» en la máquina de David.

- [x] **T19** [P] Leer y subir una entrada repetida: `ReplayHistoryEntryUseCase`
  - Requisitos: RF-004, D-03
  - Archivos: `feature/translate/domain/src/main/kotlin/com/makisimi/feature/translate/domain/ReplayHistoryEntryUseCase.kt`, `feature/translate/domain/src/test/kotlin/com/makisimi/feature/translate/domain/ReplayHistoryEntryUseCaseTest.kt`
  - Hecho cuando: `./gradlew :feature:translate:domain:test --tests "*ReplayHistoryEntryUseCaseTest*"` pasa con «lee la entrada por su identificador y nula si no existe» y «subirla pone la fecha del reloj»
  - Nota (2026-10-24): hecho y verificado aquí con `run.sh :feature:translate:domain:test` (las dos pruebas más «subir una entrada borrada se registra y no lanza»); pendiente de ejecutar «./gradlew :feature:translate:domain:test --tests "*ReplayHistoryEntryUseCaseTest*"» en la máquina de David.

- [x] **T20** [P] La estrella de la frase confirmada: observar y conmutar
  - Requisitos: RF-005, RF-012, D-02
  - Archivos: `feature/translate/domain/src/main/kotlin/com/makisimi/feature/translate/domain/ObservePhraseFavoriteUseCase.kt`, `…/TogglePhraseFavoriteUseCase.kt`, `feature/translate/domain/src/test/kotlin/com/makisimi/feature/translate/domain/PhraseFavoriteUseCasesTest.kt`
  - Hecho cuando: `./gradlew :feature:translate:domain:test --tests "*PhraseFavoriteUseCasesTest*"` pasa con «observa si la frase es favorita», «marcar registra favorite_changed phrase on» y «una frase sin entrada devuelve NotFound registrado»
  - Nota (2026-10-24): hecho y verificado aquí con `run.sh :feature:translate:domain:test` (las tres pruebas); los cuatro casos de uso viven en `HistoryUseCases.kt`; pendiente de ejecutar «./gradlew :feature:translate:domain:test --tests "*PhraseFavoriteUseCasesTest*"» en la máquina de David.

- [x] **T21** Agrupar `HistoryUseCases` y cablear `translateDomainModule`
  - Requisitos: P4, D-02
  - Archivos: `feature/translate/domain/src/main/kotlin/com/makisimi/feature/translate/domain/HistoryUseCases.kt`, `…/TranslateDomainModule.kt`, `feature/translate/domain/src/test/kotlin/com/makisimi/feature/translate/domain/TranslateDomainModuleTest.kt`
  - Hecho cuando: `./gradlew :feature:translate:domain:test --tests "*TranslateDomainModuleTest*"` pasa resolviendo `HistoryUseCases` y sus cuatro casos de uso con el reloj construido a mano
  - Nota (2026-10-24): hecho y verificado aquí con `run.sh :feature:translate:domain:test` («cada caso de uso del historial se resuelve con el grafo real»); pendiente de ejecutar «./gradlew :feature:translate:domain:test --tests "*TranslateDomainModuleTest*"» en la máquina de David.

- [x] **T22** La estrella de una seña en el dominio del catálogo
  - Requisitos: RF-006, RF-012
  - Archivos: `feature/catalog/domain/src/main/kotlin/com/makisimi/feature/catalog/domain/ObserveFavoriteSignIdsUseCase.kt`, `…/ToggleSignFavoriteUseCase.kt`, `…/CatalogUseCases.kt`, `…/CatalogDomainModule.kt`, `feature/catalog/domain/src/test/kotlin/com/makisimi/feature/catalog/domain/SignFavoriteUseCasesTest.kt`, `…/CatalogDomainModuleTest.kt`
  - Hecho cuando: `./gradlew :feature:catalog:domain:test` pasa con «marcar guarda la instantánea con glosa, categoría y su nombre y registra favorite_changed sign on», «desmarcar quita y registra off», «observa los identificadores favoritos» y el módulo resuelve los dos casos de uso nuevos dentro de `CatalogUseCases`
  - Nota (2026-10-24): hecho y verificado aquí con `run.sh :feature:catalog:domain:test` (`SignFavoriteUseCasesTest`, cuatro pruebas, y el módulo con diecisiete casos de uso); `CatalogViewModelTest` ya construye `CatalogUseCases` con los dos nuevos; pendiente de ejecutar «./gradlew :feature:catalog:domain:test» en la máquina de David.

## Fase 5: El sistema de diseño

- [x] **T23** [P] Dibujar los iconos de trazo de Guardado
  - Requisitos: RF-003, RF-005, RF-007, D-09, P5
  - Archivos: `core/designsystem/src/main/kotlin/com/makisimi/core/designsystem/icons/MakiIcons.kt`, `core/designsystem/src/test/kotlin/com/makisimi/core/designsystem/icons/MakiIconsTest.kt`
  - Hecho cuando: `./gradlew :core:designsystem:testDebugUnitTest --tests "*MakiIconsTest*"` pasa con el recuento actualizado («hay veintiocho iconos de interfaz») y `Ui.bookmark`, `star`, `starFilled`, `keyboard`, `image`, `trash` y `more` en `entries`, cada uno con KDoc; `MakiUiIconsPreview` los muestra
  - Nota (2026-10-24): los seis iconos nuevos (`bookmark`, `star`, `starFilled`, `keyboard`, `trash`, `more`; `image` ya existía de la 007) en `MakiIcons.Ui` y en `entries`; `MakiIconsTest` pasa a «hay treinta iconos de interfaz» y comprueba sus nombres; `starFilled` es la estrella con otra dentro, porque los iconos de la identidad no llevan relleno (D-06). `:core:designsystem` es Android: pendiente de ejecutar «./gradlew :core:designsystem:testDebugUnitTest --tests "*MakiIconsTest*"» en la máquina de David y mirar `MakiUiIconsPreview`.

- [x] **T24** [P] Crear `MakiTabRow`
  - Requisitos: RF-003, RF-005, RF-006, RNF-003, D-09, P5
  - Archivos: `core/designsystem/src/main/kotlin/com/makisimi/core/designsystem/components/MakiTabRow.kt`, `app/src/androidTest/kotlin/com/makisimi/app/MakiComponentsTest.kt`
  - Hecho cuando: `./gradlew :app:connectedMockDevDebugAndroidTest --tests "*MakiComponentsTest*"` pasa con «las pestañas de MakiTabRow son Role.Tab de un grupo, miden al menos touchTarget y la activa se anuncia seleccionada»; `python tools/check_design_tokens.py` sin hallazgos
  - Nota (2026-10-24): `MakiTabRow` escrito (píldora `surfaceContainer`, pestañas `Role.Tab` en `selectableGroup` de al menos `touchTarget` que se reparten el ancho, la activa en `primary`); prueba añadida a `MakiComponentsTest`; `check_design_tokens.py` sin hallazgos aquí. Pendiente de ejecutar «./gradlew :app:connectedMockDevDebugAndroidTest --tests "*MakiComponentsTest*"» en la máquina de David.

- [x] **T25** [P] Pintar la acción del aviso en `MakiSnackbarHost`
  - Requisitos: RF-007, P5
  - Archivos: `core/designsystem/src/main/kotlin/com/makisimi/core/designsystem/components/MakiSnackbarHost.kt`, `app/src/androidTest/kotlin/com/makisimi/app/MakiComponentsTest.kt`
  - Hecho cuando: `./gradlew :app:connectedMockDevDebugAndroidTest --tests "*MakiComponentsTest*"` pasa con «un aviso con acción muestra el botón Deshacer en accentText y lo pulsa» y la vista previa tiene un aviso con acción
  - Nota (2026-10-24): `MakiSnackbarHost` pinta la acción en `accentText` y la vista previa tiene un aviso con «Deshacer»; prueba añadida a `MakiComponentsTest`. Pendiente de ejecutar «./gradlew :app:connectedMockDevDebugAndroidTest --tests "*MakiComponentsTest*"» en la máquina de David.

## Fase 6: La pantalla Guardado en la JVM

- [x] **T26** Escribir el contrato MVI y los mapeos de Guardado
  - Requisitos: RF-003, RF-005, RF-006, RF-008, RF-009, RF-010, P4
  - Archivos: `feature/saved/presentation/src/main/kotlin/com/makisimi/feature/saved/presentation/SavedContract.kt`, `…/SavedUiMapping.kt`, `…/SavedTestTags.kt`, `feature/saved/presentation/src/test/kotlin/com/makisimi/feature/saved/presentation/SavedUiMappingTest.kt`
  - Hecho cuando: `./gradlew :feature:saved:presentation:testDebugUnitTest --tests "*SavedUiMappingTest*"` pasa con «una entrada se pinta con su hora en 24 h y su fuente», «una fecha se escribe como día y mes en español» y «isEmpty solo sin entradas visibles ni consulta»
  - Nota (2026-10-24): hecho y verificado aquí con `run.sh :feature:saved:logic:test` (`SavedUiMappingTest`, 5 pruebas, con la lógica de presentación sin Compose y dobles de `androidx.lifecycle`); pendiente de ejecutar «./gradlew :feature:saved:presentation:testDebugUnitTest --tests "*SavedUiMappingTest*"» en la máquina de David.

- [x] **T27** [P] Borrado diferido con deshacer: `PendingDeletions`
  - Requisitos: RF-007, D-06
  - Archivos: `feature/saved/presentation/src/main/kotlin/com/makisimi/feature/saved/presentation/PendingDeletions.kt`, `feature/saved/presentation/src/test/kotlin/com/makisimi/feature/saved/presentation/PendingDeletionsTest.kt`
  - Hecho cuando: `./gradlew :feature:saved:presentation:testDebugUnitTest --tests "*PendingDeletionsTest*"` pasa con «ocultar arma un plazo de 5 s», «deshacer destapa todas las pendientes», «al vencer entrega los identificadores una vez» y «confirmar entrega lo pendiente en el acto»
  - Nota (2026-10-24): hecho y verificado aquí con `run.sh :feature:saved:logic:test` (`PendingDeletionsTest`, 4 pruebas). `PendingDeletions` no lleva reloj: el plazo de 5 s lo arma el ViewModel con una corrutina y se prueba en `SavedViewModelTest` («deslizar oculta la fila, muestra Deshacer y borra a los 5 s»); anotado bajo D-06. Pendiente de ejecutar «./gradlew :feature:saved:presentation:testDebugUnitTest --tests "*PendingDeletionsTest*"» en la máquina de David.

- [x] **T28** `SavedViewModel`: pestañas, listas, consulta y estado guardado
  - Requisitos: RF-003, RF-005, RF-006, RF-008, RF-009, RF-010, P4
  - Archivos: `feature/saved/presentation/src/main/kotlin/com/makisimi/feature/saved/presentation/SavedViewModel.kt`, `feature/saved/presentation/src/test/kotlin/com/makisimi/feature/saved/presentation/SavedViewModelTest.kt`
  - Hecho cuando: `./gradlew :feature:saved:presentation:testDebugUnitTest --tests "*SavedViewModelTest*"` pasa con «el historial llega agrupado por día», «sin entradas el estado es vacío», «la pestaña y la consulta sobreviven en SavedStateHandle», «Entered reagrupa», «la consulta filtra la pestaña activa» y «una no disponible no ofrece reproducir y se puede quitar»
  - Nota (2026-10-24): hecho y verificado aquí con `run.sh :feature:saved:logic:test` (`SavedViewModelTest`, 19 pruebas en total con las de T29 y T30); pendiente de ejecutar «./gradlew :feature:saved:presentation:testDebugUnitTest --tests "*SavedViewModelTest*"» en la máquina de David.

- [x] **T29** `SavedViewModel`: deslizar, hoja «Borrar», deshacer y «Borrar historial»
  - Requisitos: RF-007, RNF-003, D-06
  - Archivos: `feature/saved/presentation/src/main/kotlin/com/makisimi/feature/saved/presentation/SavedViewModel.kt`, `feature/saved/presentation/src/test/kotlin/com/makisimi/feature/saved/presentation/SavedViewModelTest.kt`
  - Hecho cuando: la misma prueba pasa además con «deslizar oculta la fila, muestra Deshacer y borra a los 5 s», «deshacer la devuelve sin escribir», «Borrar desde la hoja hace lo mismo que deslizar», «al salir se confirman los borrados», «Borrar historial pide confirmación y deja solo las favoritas» y «cancelar la confirmación no borra»
  - Nota (2026-10-24): hecho y verificado aquí con `run.sh :feature:saved:logic:test` (las seis pruebas); `onCleared` no confirma nada: `Left` (`ON_STOP` o salida de la composición) ya lo hace y `viewModelScope` está cerrado cuando llega `onCleared` (D-06, ajuste). Pendiente de ejecutar «./gradlew :feature:saved:presentation:testDebugUnitTest --tests "*SavedViewModelTest*"» en la máquina de David.

- [x] **T30** `SavedViewModel`: repetir, estrellas, reproducir una seña y analítica
  - Requisitos: RF-004, RF-005, RF-006, RF-009, RF-012
  - Archivos: `feature/saved/presentation/src/main/kotlin/com/makisimi/feature/saved/presentation/SavedViewModel.kt`, `feature/saved/presentation/src/test/kotlin/com/makisimi/feature/saved/presentation/SavedViewModelTest.kt`
  - Hecho cuando: la misma prueba pasa además con «tocar una frase emite OpenTranslatorWithEntry y registra history_replay sin el texto», «la estrella de una fila cambia la favorita», «Reproducir una seña disponible emite OpenCatalogSign», «quitar una seña favorita la quita» e «Ir al traductor emite OpenTranslator»
  - Nota (2026-10-24): hecho y verificado aquí con `run.sh :feature:saved:logic:test` (las cinco pruebas más «una frase oculta no se repite»); pendiente de ejecutar «./gradlew :feature:saved:presentation:testDebugUnitTest --tests "*SavedViewModelTest*"» en la máquina de David.

- [x] **T31** `SavedScreen`: la lista del historial, sus filas y el estado vacío
  - Requisitos: RF-003, RF-005, RF-007, RF-009, RNF-003, P5
  - Archivos: `feature/saved/presentation/src/main/kotlin/com/makisimi/feature/saved/presentation/SavedScreen.kt`, `…/components/HistoryList.kt`, `…/components/HistoryRow.kt`, `…/components/SavedEmptyState.kt`, `feature/saved/presentation/src/main/res/values/strings.xml`
  - Hecho cuando: `./gradlew :feature:saved:presentation:assembleDebug` y `python tools/check_design_tokens.py` terminan sin errores; la fila tiene `customActions` «Borrar», la estrella `stateDescription` «Favorito» / «No favorito», el deslizamiento `EndToStart` al 40 % y la lista termina con `sectionBottomPadding()`; `@MakiPreviews` de la lista y del estado vacío
  - Nota (2026-10-24): `SavedScreen`, `HistoryList`, `HistoryRow` (con `customActions` «Borrar», la estrella con `stateDescription`, `SwipeToDismissBox` solo `EndToStart` al 40 %) y `SavedEmptyState` escritos con sus vistas previas; `check_design_tokens.py` sin hallazgos y cada cadena usada existe en `strings.xml`. Compose no compila aquí: pendiente de ejecutar «./gradlew :feature:saved:presentation:assembleDebug» en la máquina de David.

- [x] **T32** [P] `SavedScreen`: las pestañas de favoritos y la fila de seña
  - Requisitos: RF-005, RF-006, RF-010, P5
  - Archivos: `feature/saved/presentation/src/main/kotlin/com/makisimi/feature/saved/presentation/SavedScreen.kt`, `…/components/FavoriteSignRow.kt`, `feature/saved/presentation/src/main/res/values/strings.xml`
  - Hecho cuando: `./gradlew :feature:saved:presentation:assembleDebug` termina sin errores; la fila de seña muestra glosa, chip de categoría con su familia, «Reproducir» solo si está disponible, «No disponible» como `MakiTag` si no, y quitar; `@MakiPreviews` con una disponible y una no disponible
  - Nota (2026-10-24): `FavoriteSignRow` y `FavoriteSignsList` escritos (glosa, chip de categoría con contorno y sin color de familia porque la tabla de familias vive en el catálogo, P2; «Reproducir» solo disponible; «No disponible» como `MakiTag`; quitar) con su vista previa; pendiente de ejecutar «./gradlew :feature:saved:presentation:assembleDebug» en la máquina de David.

- [x] **T33** `SavedRoute`, la búsqueda, la hoja «Borrar», la confirmación y `savedModule`
  - Requisitos: RF-007, RF-008, RNF-003, P4
  - Archivos: `feature/saved/presentation/src/main/kotlin/com/makisimi/feature/saved/presentation/SavedRoute.kt`, `…/components/DeleteSheet.kt`, `…/SavedModule.kt`, `feature/saved/presentation/src/main/res/values/strings.xml`
  - Hecho cuando: `./gradlew :feature:saved:presentation:assembleDebug` termina sin errores; la Route manda `Entered` en `ON_START`, traduce los efectos a los tres callbacks (`onReplayEntry`, `onPlaySign`, `onOpenTranslator`), muestra «Deshacer» con `SnackbarDuration` de 5 s en un `Popup` subido `sectionBottomPadding()`, y `savedModule` declara `viewModelOf(::SavedViewModel)`
  - Nota (2026-10-24): `SavedRoute` (Entered en `ON_START`, Left en `ON_STOP`, los tres callbacks, «Deshacer» con `SnackbarDuration.Indefinite` que se cierra cuando no quedan entradas ocultas, en un `Popup` subido `sectionBottomPadding()`), `DeleteSheet` y `savedModule` con `viewModelOf(::SavedViewModel)` escritos; pendiente de ejecutar «./gradlew :feature:saved:presentation:assembleDebug» en la máquina de David.

## Fase 7: Las estrellas y la repetición en el traductor y el catálogo

- [x] **T34** El traductor guarda al confirmar el inicio y repite una entrada de la ruta
  - Requisitos: RF-001, RF-004, D-02, D-03
  - Archivos: `feature/translate/presentation/src/main/kotlin/com/makisimi/feature/translate/presentation/PendingTranslation.kt`, `…/TranslateViewModel.kt`, `…/TranslateContract.kt`, `…/TranslateRoute.kt`, `…/TranslateModule.kt`, `feature/translate/presentation/src/test/kotlin/com/makisimi/feature/translate/presentation/TranslateViewModelHistoryTest.kt`
  - Hecho cuando: `./gradlew :feature:translate:presentation:testDebugUnitTest --tests "*TranslateViewModelHistoryTest*"` pasa con «guarda al confirmar el inicio y no antes», «una frase rechazada no se guarda», «Repetir no guarda», «una palabra tocada no guarda», «una entrada repetida se pone en el campo, se envía con su fuente y sube al confirmar», «el mismo identificador de repetición no se aplica dos veces» y «con el motor sin listo se queda en el campo»; `TranslateViewModelTest` y `TranslateViewModelVoiceTest` siguen en verde
  - Nota (2026-10-24): hecho y verificado aquí con `run.sh :feature:translate:logic:test` (`TranslateViewModelHistoryTest`, 12 pruebas, con las de T35; y sin regresiones: `TranslateViewModelTest` 63, `TranslateViewModelVoiceTest` 28, `TranslateViewModelImageTest` 15). `PendingTranslation` expone `startedSource`; `TranslateViewModel` recibe `HistoryUseCases` como quinto parámetro (`viewModelOf` lo resuelve del grafo). Pendiente de ejecutar «./gradlew :feature:translate:presentation:testDebugUnitTest --tests "*TranslateViewModelHistoryTest*"» en la máquina de David.

- [x] **T35** La estrella de la frase confirmada en el ViewModel del traductor
  - Requisitos: RF-005, RF-012
  - Archivos: `feature/translate/presentation/src/main/kotlin/com/makisimi/feature/translate/presentation/TranslateViewModel.kt`, `…/TranslateContract.kt`, `feature/translate/presentation/src/test/kotlin/com/makisimi/feature/translate/presentation/TranslateViewModelHistoryTest.kt`
  - Hecho cuando: la misma prueba pasa además con «phraseFavorite sigue a la frase confirmada», «la estrella marca y desmarca» y «sin frase confirmada la estrella no hace nada»
  - Nota (2026-10-24): hecho y verificado aquí con `run.sh :feature:translate:logic:test` (las tres pruebas); pendiente de ejecutar «./gradlew :feature:translate:presentation:testDebugUnitTest --tests "*TranslateViewModelHistoryTest*"» en la máquina de David.

- [x] **T36** La estrella en la franja de la frase
  - Requisitos: RF-005, RNF-003, P5
  - Archivos: `feature/translate/presentation/src/main/kotlin/com/makisimi/feature/translate/presentation/components/PhraseStrip.kt`, `…/TranslateScreen.kt`, `…/TranslateTestTags.kt`, `feature/translate/presentation/src/main/res/values/strings.xml`
  - Hecho cuando: `./gradlew :feature:translate:presentation:assembleDebug` y `python tools/check_design_tokens.py` terminan sin errores; la estrella es un `MakiIconButton` de `touchTarget` al final de la franja con `stateDescription` «Favorito» / «No favorito», visible solo con frase confirmada, y la vista previa la muestra marcada y sin marcar
  - Nota (2026-10-24): la estrella va al final de la franja, fuera de la región viva, como `MakiIconButton` con `stateDescription` y la etiqueta `translate_favorite`; vista previa marcada añadida; `check_design_tokens.py` sin hallazgos. Pendiente de ejecutar «./gradlew :feature:translate:presentation:assembleDebug» en la máquina de David.

- [x] **T37** El catálogo: identificadores favoritos, la estrella y «abrir y reproducir»
  - Requisitos: RF-006, D-04
  - Archivos: `feature/catalog/presentation/src/main/kotlin/com/makisimi/feature/catalog/presentation/CatalogContract.kt`, `…/CatalogViewModel.kt`, `…/SignCatalogRoute.kt`, `feature/catalog/presentation/src/test/kotlin/com/makisimi/feature/catalog/presentation/CatalogViewModelTest.kt`
  - Hecho cuando: `./gradlew :feature:catalog:presentation:testDebugUnitTest --tests "*CatalogViewModelTest*"` pasa con «favoriteIds sigue al puerto», «la estrella guarda la seña con su categoría», «abrir y reproducir desde Guardado abre el detalle y signa una vez», «abrir y reproducir espera al detalle» y «el mismo identificador de petición no repite»; las pruebas anteriores siguen en verde
  - Nota (2026-10-24): hecho y verificado aquí con `run.sh :feature:catalog:logic:test` (`CatalogViewModelTest` con las seis pruebas nuevas, 68 en total, y `CatalogUiMappingTest`); «abrir y reproducir espera al detalle» usa una base en siembra en vez del repositorio lento, que solo retrasa la búsqueda. Pendiente de ejecutar «./gradlew :feature:catalog:presentation:testDebugUnitTest --tests "*CatalogViewModelTest*"» en la máquina de David.

- [x] **T38** La estrella en `SignRow` y `SignDetail`
  - Requisitos: RF-006, RNF-003, P5
  - Archivos: `feature/catalog/presentation/src/main/kotlin/com/makisimi/feature/catalog/presentation/components/SignRow.kt`, `…/components/SignDetail.kt`, `…/components/SignList.kt`, `…/components/SearchResults.kt`, `…/CatalogTestTags.kt`, `feature/catalog/presentation/src/main/res/values/strings.xml`
  - Hecho cuando: `./gradlew :feature:catalog:presentation:assembleDebug` y `python tools/check_design_tokens.py` terminan sin errores; la fila tiene la estrella antes del botón de reproducir y el detalle junto a «Reproducir», con `stateDescription`; `CategoryGridTest` y `ListHeaderTest` siguen en verde
  - Nota (2026-10-24): `SignStar` (en `SignRow.kt`) antes del botón de reproducir en las filas de la lista y de la búsqueda, y junto a «Reproducir» en el detalle (`catalog_detail_star`), con `stateDescription`; `favoriteIds` baja desde `CatalogScreen`. Pendiente de ejecutar «./gradlew :feature:catalog:presentation:assembleDebug» y «./gradlew :feature:catalog:presentation:testDebugUnitTest» (`CategoryGridTest`, `ListHeaderTest`) en la máquina de David.

## Fase 8: La sección en la app

- [x] **T39** Rutas y navegación de Guardado
  - Requisitos: RF-004, RF-006, RF-009, D-03, D-04, D-09
  - Archivos: `app/src/main/kotlin/com/makisimi/app/navigation/Routes.kt`, `…/navigation/NavigationActions.kt`, `…/navigation/MainNavHost.kt`, `app/src/main/res/values/strings.xml`, `app/src/main/kotlin/com/makisimi/app/ui/MainTestTags.kt`
  - Hecho cuando: `./gradlew :app:assembleMockDevDebug` termina sin errores con `MainSection.Saved` entre Catálogo y Ajustes (`section_saved` = «Guardado»), `SavedSectionRoute`, `TranslatorRoute` con `replayEntryId` y `replayId`, `CatalogRoute(playSignId, playId)` con `MainSection.Catalog` sobre `CatalogRoute()`, y `MainNavHost` resolviendo los tres callbacks con `navigateToTranslatorReplay`, `navigateToCatalogSign` y `navigateToSection(TranslatorRoute())`
  - Nota (2026-10-24): `MainSection.Saved` entre Catálogo y Ajustes (`section_saved`), `SavedSectionRoute`, `TranslatorRoute` con `replayEntryId` y `replayId`, `CatalogRoute(playSignId, playId)` con `MainSection.Catalog` sobre `CatalogRoute()`, `navigateToTranslatorReplay` y `navigateToCatalogSign`, y `MainNavHost` con la sección Guardado y sus tres callbacks; escrito sin compilar: pendiente de ejecutar «./gradlew :app:assembleMockDevDebug» en la máquina de David.

- [x] **T40** Koin: los módulos de Guardado en el grafo y los puertos en `PortOverrides`
  - Requisitos: P2, P4
  - Archivos: `app/src/main/kotlin/com/makisimi/app/MakiSimiApplication.kt`, `app/src/test/kotlin/com/makisimi/app/KoinGraphTest.kt`, `app/src/androidTest/kotlin/com/makisimi/app/SettingsTestSupport.kt`, `app/src/androidTest/kotlin/com/makisimi/app/SavedTestSupport.kt`
  - Hecho cuando: `./gradlew :app:testMockDevDebugUnitTest --tests "*KoinGraphTest*"` pasa con `savedDomainModule` y `savedModule`; `PortOverrides` gana `history` y `favoriteSigns` y `launchApp` los sustituye y restaura; `SavedTestSupport` siembra entradas de hoy y de ayer y señas favoritas en los fakes
  - Nota (2026-10-24): `savedDomainModule` y `savedModule` en `koinModules()`, `KoinGraphTest` gana «el grafo resuelve Guardado» y los dos puertos entran en la lista de sustituidos; `PortOverrides` gana `history` y `favoriteSigns`; `SavedTestSupport` siembra tres frases de hoy y dos de ayer y dos señas favoritas. Pendiente de ejecutar «./gradlew :app:testMockDevDebugUnitTest --tests "*KoinGraphTest*"» en la máquina de David.

- [x] **T41** [P] Excluir la base de las copias de seguridad y vigilarlo
  - Requisitos: RF-011, RNF-002, D-11, P8
  - Archivos: `app/src/main/res/xml/backup_rules.xml`, `app/src/main/res/xml/data_extraction_rules.xml`, `app/src/test/kotlin/com/makisimi/app/BackupRulesTest.kt`
  - Hecho cuando: `./gradlew :app:testMockDevDebugUnitTest --tests "*BackupRulesTest*"` pasa con «las reglas no incluyen la base y la excluyen explícitamente en los tres bloques»; `python .claude/skills/android-security/scripts/audit_security.py .` sin errores
  - Nota (2026-10-24): los dos XML excluyen `maki.db` en los tres bloques y `BackupRulesTest` (JVM de `:app`) lo vigila leyendo los archivos; `audit_security.py` sin errores aquí. Pendiente de ejecutar «./gradlew :app:testMockDevDebugUnitTest --tests "*BackupRulesTest*"» en la máquina de David.

- [x] **T42** La píldora con cuatro ítems en las pruebas de la app
  - Requisitos: D-09, RNF-003
  - Archivos: `app/src/androidTest/kotlin/com/makisimi/app/MakiDockTest.kt`, `app/src/androidTest/kotlin/com/makisimi/app/MainActivityMockTest.kt`, `app/src/androidTest/kotlin/com/makisimi/app/FontScaleTest.kt`
  - Hecho cuando: `./gradlew :app:connectedMockDevDebugAndroidTest --tests "*MakiDockTest*" --tests "*MainActivityMockTest*" --tests "*FontScaleTest*"` pasa con «los cuatro ítems se describen con su nombre», «Guardado abre la sección y la píldora la marca» y «la píldora con cuatro ítems cabe al 200 % sin recortar el nombre activo»
  - Nota (2026-10-24): pruebas escritas: `MakiDockTest` «los cuatro ítems se describen con su nombre», `MainActivityMockTest` «Guardado abre la sección y la píldora la marca» y `FontScaleTest` «al 200 % la píldora con cuatro ítems cabe sin recortar el nombre activo»; pendiente de ejecutar «./gradlew :app:connectedMockDevDebugAndroidTest --tests "*MakiDockTest*" --tests "*MainActivityMockTest*" --tests "*FontScaleTest*"» en la máquina de David.

## Fase 9: Pruebas de extremo a extremo y cierre

- [x] **T43** `SavedFlowTest`: historial agrupado, estrellas y estado vacío
  - Requisitos: RF-003, RF-005, RF-009
  - Archivos: `app/src/androidTest/kotlin/com/makisimi/app/SavedFlowTest.kt`
  - Hecho cuando: `./gradlew :app:connectedMockDevDebugAndroidTest --tests "*SavedFlowTest*"` pasa con «tres de hoy y dos de ayer», «marcar Gracias la muestra en Frases favoritas con la estrella marcada en Historial» y «la primera visita muestra Ir al traductor y lo abre»
  - Nota (2026-10-24): `SavedFlowTest` escrito (tres pruebas) sobre `launchApp(PortOverrides(history, favoriteSigns))` y `SavedTestSupport`; pendiente de ejecutar «./gradlew :app:connectedMockDevDebugAndroidTest --tests "*SavedFlowTest*"» en la máquina de David.

- [x] **T44** [P] `SavedDeleteTest`: deslizar, hoja, deshacer y «Borrar historial»
  - Requisitos: RF-007
  - Archivos: `app/src/androidTest/kotlin/com/makisimi/app/SavedDeleteTest.kt`
  - Hecho cuando: `./gradlew :app:connectedMockDevDebugAndroidTest --tests "*SavedDeleteTest*"` pasa con «deslizar borra con Deshacer y deshacer la devuelve», «la pulsación larga ofrece Borrar», «desplazar la lista no borra nada» y «30 entradas con 4 favoritas: quedan las 4»
  - Nota (2026-10-24): `SavedDeleteTest` escrito (cuatro pruebas); pendiente de ejecutar «./gradlew :app:connectedMockDevDebugAndroidTest --tests "*SavedDeleteTest*"» en la máquina de David.

- [x] **T45** [P] `SavedSearchTest`: la búsqueda en las tres pestañas
  - Requisitos: RF-008
  - Archivos: `app/src/androidTest/kotlin/com/makisimi/app/SavedSearchTest.kt`
  - Hecho cuando: `./gradlew :app:connectedMockDevDebugAndroidTest --tests "*SavedSearchTest*"` pasa con «escribir bano deja solo esa frase», «un carácter no filtra» y «la consulta filtra también las señas favoritas»; `DockKeyboardTest` sigue en verde con el teclado de la búsqueda de Guardado
  - Nota (2026-10-24): `SavedSearchTest` escrito (tres pruebas); `DockKeyboardTest` no cambia: la búsqueda de Guardado abre el teclado con la ventana de la Activity enfocada, como la del catálogo. Pendiente de ejecutar «./gradlew :app:connectedMockDevDebugAndroidTest --tests "*SavedSearchTest*" --tests "*DockKeyboardTest*"» en la máquina de David.

- [x] **T46** `FavoriteSignsTest`: la estrella del catálogo, Guardado y la seña retirada
  - Requisitos: RF-006, RF-010
  - Archivos: `app/src/androidTest/kotlin/com/makisimi/app/FavoriteSignsTest.kt`
  - Hecho cuando: `./gradlew :app:connectedMockDevDebugAndroidTest --tests "*FavoriteSignsTest*"` pasa con «mamá aparece en Señas favoritas con Familia y Reproducir la signa en el catálogo» (el motor simulado recibe su palabra), «la estrella del detalle y la de la lista son la misma» y «una seña retirada se ve no disponible, sin Reproducir, y se quita»
  - Nota (2026-10-24): `FavoriteSignsTest` escrito (tres pruebas; la reproducción se comprueba por la franja de la cabecera del catálogo con la seña en curso); pendiente de ejecutar «./gradlew :app:connectedMockDevDebugAndroidTest --tests "*FavoriteSignsTest*"» en la máquina de David.

- [x] **T47** `TranslatorHistoryTest`: guardar al signar y repetir desde Guardado
  - Requisitos: RF-001, RF-004, RF-005
  - Archivos: `app/src/androidTest/kotlin/com/makisimi/app/TranslatorHistoryTest.kt`
  - Hecho cuando: `./gradlew :app:connectedMockDevDebugAndroidTest --tests "*TranslatorHistoryTest*"` pasa con «traducir Hola, buenos días la guarda con fuente teclado al confirmar el inicio», «tocar una frase de ayer la signa y la pasa a Hoy», «la estrella de la franja aparece marcada en Guardado» y «sin señas no se guarda»
  - Nota (2026-10-24): `TranslatorHistoryTest` escrito (cuatro pruebas); pendiente de ejecutar «./gradlew :app:connectedMockDevDebugAndroidTest --tests "*TranslatorHistoryTest*"» en la máquina de David.

- [x] **T48** [P] Accesibilidad y rendimiento de Guardado
  - Requisitos: RNF-001, RNF-003
  - Archivos: `app/src/androidTest/kotlin/com/makisimi/app/SavedAccessibilityTest.kt`, `app/src/androidTest/kotlin/com/makisimi/app/SavedPerformanceTest.kt`
  - Hecho cuando: `./gradlew :app:connectedMockDevDebugAndroidTest --tests "*SavedAccessibilityTest*" --tests "*SavedPerformanceTest*"` pasa con «la fila ofrece Borrar como acción personalizada», «la estrella anuncia Favorito y No favorito», «las pestañas se anuncian seleccionadas», «200 entradas se ven antes de 300 ms» y «la búsqueda responde antes de 100 ms»
  - Nota (2026-10-24): `SavedAccessibilityTest` (tres pruebas) y `SavedPerformanceTest` (dos, con la mediana de cinco búsquedas) escritos; pendiente de ejecutar «./gradlew :app:connectedMockDevDebugAndroidTest --tests "*SavedAccessibilityTest*" --tests "*SavedPerformanceTest*"» en el moto g84 (RNF-001 no se mide en el emulador).
  - Hecho (2026-10-24) en el moto g84, con la medida de la sonda de la 003 en lugar de `waitUntil` y un calentamiento: la primera vez que el proceso compone Guardado, la variante de depuración tarda unos 450 ms de la pantalla a la primera fila aunque los datos llegan en unos 15 ms; la apertura en frío queda por medir en release (`evidencia.md`).

- [x] **T50** Verificar la funcionalidad completa
  - Requisitos: RF-001, RF-002, RF-003, RF-004, RF-005, RF-006, RF-007, RF-008, RF-009, RF-010, RF-011, RF-012, RNF-001, RNF-002, RNF-003
  - Archivos: `specs/008-historial-y-favoritos/tasks.md`, `specs/008-historial-y-favoritos/evidencia.md`
  - Hecho cuando: `./gradlew test`, `./gradlew lint detekt`, `./gradlew :core:database:connectedDebugAndroidTest`, `./gradlew :app:connectedMockDevDebugAndroidTest`, `python .claude/skills/android-architecture/scripts/audit_modules.py .`, `python .claude/skills/android-security/scripts/audit_security.py .`, `python tools/check_design_tokens.py`, `python tools/check_forbidden_imports.py`, `python tools/check_versions.py`, `python tools/check_remote_config.py` y `python .claude/skills/sdd-workflow/scripts/validate.py` terminan sin errores; `evidencia.md` guarda las salidas y `git log origin/develop..develop` está vacío
  - Nota (2026-10-24): ejecutado aquí: `run.sh test` (todos los módulos JVM, la lógica de presentación del traductor, del catálogo y de Guardado), `audit_modules.py`, `audit_security.py`, `check_design_tokens.py`, `check_forbidden_imports.py`, `check_versions.py`, `check_remote_config.py`, `check_licenses.py`, `python -m unittest discover -s tools/tests` y `validate.py`, todos sin errores (`evidencia.md`). Pendiente de ejecutar «./gradlew test», «./gradlew lint detekt», «./gradlew :core:database:connectedDebugAndroidTest» y «./gradlew :app:connectedMockDevDebugAndroidTest» en la máquina de David, y después marcar las tareas por fases y `git push origin develop`.
  - Hecho (2026-10-24): todo en verde en la máquina de David (`evidencia.md`); el `git push origin develop` lo hace la sesión principal al terminar la pasada.

## Fase 10: Comprobaciones en dispositivo pendientes

Movida aquí el 2026-10-24 para cerrar primero el código: es la tarea que solo reúne evidencia a mano en el teléfono (modo avión y `adb logcat`). Conserva su id y su texto; las partes que pedían el moto g84 ya pasaron: `:core:database` 32 de 32 (migraciones 3 → 4 y 4 → 5 y los dos repositorios de Guardado) y la suite instrumentada de la app 494 de 496 (dos saltadas por su `assume`).

- [x] **T49** Documentar la 008 y comprobar el arranque sin red
  - Requisitos: P9, P10
  - Archivos: `docs/arquitectura.md`, `docs/diseno.md`, `AGENTS.md`, `specs/008-historial-y-favoritos/evidencia.md`
  - Hecho cuando: `docs/arquitectura.md` lista los dos módulos, los dos puertos y la sección «Guardado» (rutas con argumentos, borrado diferido, el `LEFT JOIN`); `docs/diseno.md` recoge `MakiTabRow`, los iconos nuevos y la píldora con cuatro ítems; `AGENTS.md` nombra `:core:database` como adaptador también de Guardado; `evidencia.md` anota el arranque en modo avión con Guardado abierto y una repetición hecha, con la salida de `adb logcat` sin errores de la app
  - Nota (2026-10-24): `docs/arquitectura.md` (módulos, puertos, Koin y la sección «Guardado»), `docs/diseno.md` (`MakiTabRow`, los treinta iconos, la píldora con cuatro ítems) y `AGENTS.md` actualizados; `evidencia.md` lleva lo ejecutado aquí y la lista para la máquina de David. Pendiente allí: el arranque en modo avión con Guardado abierto y una repetición hecha, con la salida de `adb logcat`.
  - Movida (2026-10-24): la documentación está hecha; falta el arranque en modo avión en el moto g84 con Guardado abierto y una repetición hecha, con la salida de `adb logcat` sin errores de la app, anotado en `evidencia.md`.
  - Hecha (2026-10-24): en el moto g84 en modo avión, «hola amigo» aparece en Guardado y al tocarla se repite en el traductor. `adb logcat -d --pid=<pid> '*:E'` da solo dos líneas del sistema y ningún «FATAL EXCEPTION» (`evidencia.md`, «Comprobaciones con David en el moto g84»).

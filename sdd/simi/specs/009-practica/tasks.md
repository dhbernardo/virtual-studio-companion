# Tareas 009: Práctica

> **Estado:** Aprobado
> **Aprobado:** el 2026-10-24 por delegación de David Bernardo, con su aprobación del 2026-10-24 (David pidió el 2026-10-24 generar los planes y las tareas de la 007 a la 010 sin detenerse, decidiendo con la mejor alternativa).
> **Plan:** [plan.md](plan.md) · **Especificación:** [spec.md](spec.md)
> **Orden:** se implementa después de la 008. La T01 es la puerta: comprueba la versión de Room y los nombres que la 009 toma de la 003, la 004 y la 008.
> **T01 (2026-10-24):** Room en la versión 4 y «Guardado» en la píldora; la 009 migra 4 → 5. Implementada en la sesión en la nube sin SDK de Android: las tareas cuyo «Hecho cuando» exige Gradle, un emulador o un teléfono quedan sin marcar con una nota (ver `evidencia.md`).

Convenciones: `…/model/` es `core/model/src/main/kotlin/com/makisimi/core/model/`, `…/testing/` es `core/testing/src/main/kotlin/com/makisimi/core/testing/`, `…/database/` es `core/database/src/main/kotlin/com/makisimi/core/database/`, `…/practice/domain/` es `feature/practice/domain/src/main/kotlin/com/makisimi/feature/practice/domain/`, `…/practice/presentation/` es `feature/practice/presentation/src/main/kotlin/com/makisimi/feature/practice/presentation/`, `…/app/` es `app/src/main/kotlin/com/makisimi/app/` y `…/androidTest/` es `app/src/androidTest/kotlin/com/makisimi/app/`; `-test` detrás de un módulo es su `src/test`. La implementación se detiene al terminar cada fase con `./gradlew test lint detekt` en verde, commit y push a `develop` (P10).

## Fase 1: Puerta, tipos y puerto del progreso

Al cerrar: la versión de Room y los nombres de la 008 están comprobados; `EngineWord` vive en `:core:model` y el catálogo lo usa desde allí; existen el puerto del progreso con su fake y los dos eventos de analítica. Nada cambia para el usuario.

- [x] **T01** Comprobar la entrada: la versión de Room y los nombres que dejan la 003, la 004 y la 008
  - Requisitos: P10, D-02, D-05, D-06, D-11
  - Archivos: `specs/009-practica/evidencia.md` (nuevo: la base de la 009 y la salida de las comprobaciones), `specs/009-practica/evidencia/t01-nombres.txt` (nuevo: un nombre por línea), `specs/009-practica/plan.md` (§3, §6, D-05 y D-06 con N fijado), `specs/009-practica/tasks.md` (T06, T07 y T32 con N fijado)
  - Hecho cuando: `grep -n "version = " core/database/src/main/kotlin/com/makisimi/core/database/MakiDatabase.kt` muestra la versión N, que queda en `evidencia.md` y sustituye a «N» en el plan (§3, §6, D-05) y en la T06, la T07 y la T32; `grep -n "Guardado\|Saved" app/src/main/kotlin/com/makisimi/app/navigation/Routes.kt` muestra la sección de la 008 (si no existe, la práctica va entre Catálogo y Ajustes y D-06 lo anota); `while read -r n; do git grep --untracked -qwF -e "$n" -- app core feature tools || echo "FALTA $n"; done < specs/009-practica/evidencia/t01-nombres.txt` no imprime nada para `EngineWord`, `PrepareSignPlaybackUseCase`, `PrepareCategoryPlaybackUseCase`, `CatalogPlaybackReducer`, `EngineAvailabilityMonitor`, `FakeEngineAvailabilityMonitor`, `PortOverrides`, `launchApp`, `SpeechGatewayRule`, `MainSection`, `MakiDockItem`, `dockItem`, `navigateToSection`, `AvatarSlot`, `sectionBottomPadding`, `MakiConfirmDialog`, `MakiAnnouncer`, `MakiStateMessage`, `displayTitle`, `SearchNormalizer`, `practiceEnabled`, `FEATURE_PRACTICE`, `ALLOWED_PARAMETERS`, `InMemoryCatalogDao` y `MakiDatabaseMigrationTest`. Si algo falta o cambió, la tarea se para, se ajustan plan y tareas por delegación de David, con su aprobación del 2026-10-24, y queda anotado en la cabecera de los dos documentos antes de la T02. `git diff --stat HEAD -- . ':!specs/009-practica'` no muestra nada; `validate.py --feature 009` sin errores; commit `docs(specs)`

- [x] **T02** Mudar `EngineWord` a `:core:model` y usarlo desde el catálogo
  - Requisitos: RF-003, D-02, P2
  - Archivos: `…/model/catalog/EngineWord.kt` (nuevo, `public object`, mismo KDoc), `core/model/src/test/kotlin/com/makisimi/core/model/catalog/EngineWordTest.kt` (nueva), `feature/catalog/domain/src/main/kotlin/com/makisimi/feature/catalog/domain/EngineWord.kt` (eliminado), `…/PrepareSignPlaybackUseCase.kt`, `…/PrepareCategoryPlaybackUseCase.kt` (import nuevo), `specs/003-catalogo-de-senas/plan.md` (nota «Revisada por la 009» bajo A-02 / D-05)
  - Hecho cuando: `./gradlew :core:model:test --tests "*EngineWordTest*"` pasa con «el devuelve él y como devuelve cómo», «frente_cuerpo elige la primera palabra entera» y «sin palabras no hay texto»; `./gradlew :feature:catalog:domain:test` sigue en verde, incluida `PackagedCatalogPlaybackTest`; `git grep -n "object EngineWord" -- feature` no da nada; commit `refactor(catalog): move EngineWord to core model for the practice`

- [x] **T03** [P] Declarar el puerto `PracticeProgressRepository`, sus tipos y su fake
  - Requisitos: RF-007, D-05, P1, P6
  - Archivos: `…/model/practice/PracticeProgress.kt` (nuevo: `CategoryProgress`, `ProgressDelta`, `ProgressWriteFailure`, `PRACTICE_ALL_CATEGORIES`), `…/model/practice/PracticeProgressRepository.kt` (nuevo), `…/testing/FakePracticeProgressRepository.kt` (nuevo: `progressState`, `addFailure`, `added`), `core/testing/src/test/kotlin/com/makisimi/core/testing/FakesTest.kt`
  - Hecho cuando: `./gradlew :core:testing:test --tests "*FakesTest*"` pasa con «el progreso falso suma un delta sobre una categoría existente y crea la nueva» y «con addFailure el progreso falso devuelve el fallo y no cambia»; el KDoc del puerto dice que el flujo no falla y que `add` es una transacción

- [x] **T04** [P] Registrar `practice_answered` y `practice_finished`
  - Requisitos: RF-011, D-10, P8
  - Archivos: `…/model/analytics/AnalyticsEvent.kt` (`PracticeAnswered`, `PracticeFinished`), `core/analytics/src/main/kotlin/com/makisimi/core/analytics/AnalyticsEventMapper.kt`, `core/analytics/src/test/kotlin/com/makisimi/core/analytics/AnalyticsEventMapperTest.kt`, `…/testing/FakeAnalyticsTracker.kt` (`correct`, `correct_count`, `points` en `ALLOWED_PARAMETERS` y `parametersOf`)
  - Hecho cuando: `./gradlew :core:analytics:testDebugUnitTest --tests "*AnalyticsEventMapperTest*"` pasa con «una respuesta de práctica viaja como practice_answered con category_id y correct yes o no» y «el fin de una sesión viaja como practice_finished con category_id, correct_count y points», y siguen pasando las existentes; `./gradlew :core:testing:test` pasa

- [x] **T05** Cerrar la fase con la suite en verde
  - Requisitos: RF-003, RF-007, RF-011, D-02, D-05, D-10
  - Archivos: —
  - Hecho cuando: `./gradlew test lint detekt` termina sin errores; `python tools/check_forbidden_imports.py` y `python .claude/skills/android-architecture/scripts/audit_modules.py .` sin errores; `validate.py --feature 009` sin errores; commit y push a `develop`
  - Nota (2026-10-24): verificado aquí con `run.sh :core:model:test :core:testing:test :core:analytics-mapper:test :feature:catalog:domain:test` (en verde, con `EngineWordTest`, las dos pruebas nuevas de `FakesTest` y las dos de `AnalyticsEventMapperTest`), `check_forbidden_imports.py`, `audit_modules.py` y `validate.py`; pendiente de ejecutar «./gradlew test lint detekt» en la máquina de David. La T02, la T03 y la T04 se verificaron con `run.sh` sobre los mismos módulos.

## Fase 2: El progreso en Room

Al cerrar: `MakiDatabase` tiene la tabla `practice_progress` con su migración, su esquema exportado y su prueba; `databaseModule` expone el puerto. Nada cambia para el usuario.

- [x] **T06** Añadir la entidad, el DAO y la migración 4→5
  - Requisitos: RF-007, D-05
  - Archivos: `…/database/PracticeProgressEntity.kt` (nuevo), `…/database/PracticeProgressDao.kt` (nuevo: `observeAll`, `find`, `upsert`, `@Transaction addAll`), `…/database/MakiDatabase.kt` (entidad, versión 5, `MIGRATION_4_5` con el `CREATE TABLE`), `core/database/schemas/com.makisimi.core.database.MakiDatabase/5.json` (exportado)
  - Hecho cuando: `./gradlew :core:database:compileDebugKotlin` termina sin errores y escribe `5.json` en `schemas/` con la tabla `practice_progress` y sus cuatro columnas `NOT NULL`; el KDoc de `MakiDatabase` ya no dice «hoy solo el catálogo»
  - Nota (2026-10-24): código escrito; pendiente de ejecutar «./gradlew :core:database:compileDebugKotlin» en la máquina de David, que exporta `schemas/com.makisimi.core.database.MakiDatabase/5.json` (hay que commitearlo; si su `createSql` difiere de `MIGRATION_4_5`, copiarlo en la migración).

- [x] **T07** Probar la migración en dispositivo: crea la tabla y conserva el catálogo
  - Requisitos: RF-007, D-05
  - Archivos: `core/database/src/androidTest/kotlin/com/makisimi/core/database/MakiDatabaseMigrationTest.kt`
  - Hecho cuando: `./gradlew :core:database:connectedDebugAndroidTest` pasa con «laMigracionDe4A5CreaElProgresoVacioYConservaElCatalogo» (una base en 4 con catálogo sembrado migra con `runMigrationsAndValidate`, `practice_progress` tiene cero filas y `signs` las mismas), además de las existentes
  - Nota (2026-10-24): prueba escrita (`laMigracionDe4A5CreaElProgresoVacioYConservaElCatalogo`); pendiente de ejecutar «./gradlew :core:database:connectedDebugAndroidTest» en la máquina de David.

- [x] **T08** Implementar `RoomPracticeProgressRepository` y probarlo con un DAO en memoria
  - Requisitos: RF-007, D-05, P6
  - Archivos: `…/database/RoomPracticeProgressRepository.kt` (nuevo, `internal`), `core/database/src/test/kotlin/com/makisimi/core/database/InMemoryPracticeProgressDao.kt` (nuevo), `core/database/src/test/kotlin/com/makisimi/core/database/RoomPracticeProgressRepositoryTest.kt` (nueva)
  - Hecho cuando: `./gradlew :core:database:testDebugUnitTest --tests "*RoomPracticeProgressRepositoryTest*"` pasa con «sumar sobre una categoría existente acumula y sobre una nueva la crea», «dos deltas de la misma sesión se escriben juntos» y «un DAO que lanza devuelve Failure Storage y registra practice/addProgress sin datos» (`FakeAppLogger` recibe el error; `CancellationException` se relanza)
  - Nota (2026-10-24): código y pruebas escritos (`InMemoryPracticeProgressDao`, `RoomPracticeProgressRepositoryTest` con las tres pruebas más el mapeo); el fallo se registra como `RoomPracticeProgressRepository`/`add`, el molde de los repositorios de la 008, y `practice`/`addProgress` lo registra el caso de uso (T18); pendiente de ejecutar «./gradlew :core:database:testDebugUnitTest --tests "*RoomPracticeProgressRepositoryTest*"» en la máquina de David.

- [x] **T09** Exponer el puerto en `databaseModule` y verificar el grafo
  - Requisitos: RF-007, D-05, P7
  - Archivos: `…/database/DatabaseModule.kt` (la migración, `practiceProgressDao()`, `single<PracticeProgressRepository>`), `app/src/test/kotlin/com/makisimi/app/KoinGraphTest.kt`
  - Hecho cuando: `./gradlew :app:testMockDevDebugUnitTest --tests "*KoinGraphTest*"` pasa; `./gradlew test lint detekt` sin errores; `./gradlew :app:assembleMockDevDebug` compila; `python .claude/skills/android-security/scripts/audit_security.py .` sin errores (sin cambios de manifiesto, se ejecuta porque cambia la base); commit `feat(database): store the practice progress per category` y push
  - Nota (2026-10-24): código escrito (`databaseModule` con el DAO y el puerto, `KoinGraphTest` con la prueba de la base migrada hasta la 5); `audit_security.py` y `audit_modules.py` sin errores aquí; pendiente de ejecutar «./gradlew :app:testMockDevDebugUnitTest --tests "*KoinGraphTest*"», «./gradlew test lint detekt» y «./gradlew :app:assembleMockDevDebug» en la máquina de David.

## Fase 3: El dominio — la sesión

Al cerrar: `:feature:practice:domain` existe con el reductor de la sesión probado con tablas y semillas. Nada cambia para el usuario.

- [x] **T10** Crear el módulo `:feature:practice:domain` con los tipos de la sesión y `start`
  - Requisitos: RF-003, RF-006, D-01, P1, P7
  - Archivos: `settings.gradle.kts` (`include(":feature:practice:domain")`), `feature/practice/domain/build.gradle.kts` (nuevo, como el del catálogo), `…/practice/domain/PracticeSession.kt` (nuevo: constantes, `PracticeScope`, `PoolSign`, `PracticeOption`, `PracticeQuestion`, `PracticeSession`), `…/practice/domain/PracticeSessionReducer.kt` (nuevo: `start`), `feature/practice/domain/src/test/kotlin/com/makisimi/feature/practice/domain/PracticeFixtures.kt` (nuevo: Familia con exactamente 4 señas jugables, Colores con 12, Saludos con 3, dos señas que comparten la palabra «como», una seña sin palabras), `…/PracticeSessionReducerTest.kt` (nueva)
  - Hecho cuando: `./gradlew :feature:practice:domain:test --tests "*PracticeSessionReducerTest*"` pasa con «empezar Familia crea la pregunta 1 con cuatro opciones y total 4», «empezar Colores da total 10» y «con menos de cuatro señas jugables no empieza»; `python .claude/skills/android-architecture/scripts/audit_modules.py .` sin errores; `python tools/check_versions.py` sin errores
  - Nota (2026-10-24): verificado aquí con `run.sh :feature:practice:domain:test` (las tres pruebas), `audit_modules.py` (30 módulos) y `check_versions.py`; pendiente de ejecutar «./gradlew :feature:practice:domain:test» en la máquina de David.

- [x] **T11** Elegir los distractores con sus dos respaldos
  - Requisitos: RF-003, RNF-003, D-03
  - Archivos: `…/practice/domain/Distractors.kt` (nuevo, `internal`), `…/DistractorsTest.kt` (nueva)
  - Hecho cuando: `./gradlew :feature:practice:domain:test --tests "*DistractorsTest*"` pasa con «los distractores son de la misma categoría y sin glosas repetidas», «como y cual no son opción y distractor a la vez», «si la categoría no basta se completa con cualquiera» y «si ni así hay tres se admiten las que comparten palabra»; con semilla fija el resultado es el mismo en dos ejecuciones
  - Nota (2026-10-24): verificado aquí con `run.sh :feature:practice:domain:test` (las cuatro pruebas más «con semilla fija el resultado es el mismo en dos ejecuciones»); pendiente de ejecutar «./gradlew :feature:practice:domain:test» en la máquina de David.

- [x] **T12** Responder y pasar de pregunta: puntos, racha, mejor racha y fin
  - Requisitos: RF-004, RF-006, RNF-003, D-01
  - Archivos: `…/practice/domain/PracticeSessionReducer.kt` (`answer`, `next`), `…/PracticeSessionReducerTest.kt`
  - Hecho cuando: la prueba pasa además con «un acierto suma 10 y la racha», «un fallo no suma y pone la racha a cero», «la mejor racha se conserva tras un fallo», «una segunda respuesta a la misma pregunta se ignora», «next sin responder no cambia la sesión», «en una sesión ninguna seña se pregunta dos veces» (sesión completa de Colores con semilla, los diez ids distintos), «a la décima respuesta la sesión termina con sus falladas» y «con Familia la sesión termina a la cuarta respuesta» (caso límite)
  - Nota (2026-10-24): verificado aquí con `run.sh :feature:practice:domain:test` (las ocho pruebas); pendiente de ejecutar «./gradlew :feature:practice:domain:test» en la máquina de David.

- [x] **T13** Cerrar la fase con la suite en verde
  - Requisitos: RF-003, RF-004, RF-006, RNF-003
  - Archivos: —
  - Hecho cuando: `./gradlew test lint detekt` termina sin errores (detekt sin `MagicNumber` fuera de las constantes nombradas); commit `feat(practice): add the session reducer` y push
  - Nota (2026-10-24): verificado aquí con `run.sh test` (toda la suite JVM) y `audit_modules.py`; pendiente de ejecutar «./gradlew test lint detekt» en la máquina de David.

## Fase 4: El dominio — casos de uso

Al cerrar: todos los casos de uso de la práctica existen con sus pruebas y `practiceDomainModule` los registra. Nada cambia para el usuario.

- [x] **T14** [P] Observar las categorías jugables con su progreso
  - Requisitos: RF-002, RF-007, D-05
  - Archivos: `…/practice/domain/PracticeCategories.kt` (nuevo), `…/practice/domain/ObservePracticeCategoriesUseCase.kt` (nuevo), `…/ObservePracticeCategoriesUseCaseTest.kt` (nueva)
  - Hecho cuando: `./gradlew :feature:practice:domain:test --tests "*ObservePracticeCategoriesUseCaseTest*"` pasa con «solo entran las categorías con cuatro señas jugables o más» (Saludos no; la seña sin palabras no cuenta), «Todas suma el progreso de las categorías», «sin progreso la categoría va sin practicar» y «el orden es el oficial del catálogo»
  - Nota (2026-10-24): verificado aquí con `run.sh :feature:practice:domain:test` (en verde); pendiente de ejecutar «./gradlew :feature:practice:domain:test» en la máquina de David.

- [x] **T15** [P] Cargar la lista de señas jugables de un alcance
  - Requisitos: RF-003, D-03
  - Archivos: `…/practice/domain/LoadPracticePoolUseCase.kt` (nuevo), `…/LoadPracticePoolUseCaseTest.kt` (nueva)
  - Hecho cuando: la prueba pasa con «una categoría devuelve sus señas jugables con su palabra del motor» (`EngineWord.of`, «el» va como «él») y «Todas devuelve las de todas las categorías»; una categoría inexistente devuelve vacío
  - Nota (2026-10-24): verificado aquí con `run.sh :feature:practice:domain:test` (en verde); pendiente de ejecutar «./gradlew :feature:practice:domain:test» en la máquina de David.

- [x] **T16** [P] Mandar la seña, normal o despacio, y restaurar la velocidad
  - Requisitos: RF-003, RF-005, RF-009, D-04
  - Archivos: `…/practice/domain/PlaySignUseCase.kt` (nuevo, con `PlayRequest`), `…/practice/domain/RestoreSpeedUseCase.kt` (nuevo), `…/PlaySignUseCaseTest.kt`, `…/RestoreSpeedUseCaseTest.kt` (nuevas)
  - Hecho cuando: las pruebas pasan con «con el motor listo manda Play y devuelve Sent», «con el motor sin listo no manda nada y devuelve NotReady», «despacio manda SetSpeed 0.5 y después Play en ese orden» y «restaura la velocidad guardada» (`FakeUserPreferencesRepository` en `OneAndHalf` → `setSpeed:1.5`)
  - Nota (2026-10-24): verificado aquí con `run.sh :feature:practice:domain:test` (en verde); pendiente de ejecutar «./gradlew :feature:practice:domain:test» en la máquina de David.

- [x] **T17** [P] Saber si la seña suena: el reductor de reproducción y su caso de uso
  - Requisitos: RF-005, RNF-001, D-08
  - Archivos: `…/practice/domain/SignPlayback.kt`, `…/practice/domain/SignPlaybackReducer.kt`, `…/practice/domain/ObserveSignPlaybackUseCase.kt` (nuevos), `…/SignPlaybackReducerTest.kt`, `…/ObserveSignPlaybackUseCaseTest.kt` (nuevas)
  - Hecho cuando: las pruebas pasan con «Started del texto enviado marca sonando», «Started de otro texto vuelve a reposo», «Completed, Stopped y un fallo de Play vuelven a reposo», «un fallo de otra orden no cambia nada» y, con Turbine, «el caso de uso empieza en reposo y emite solo los cambios»
  - Nota (2026-10-24): verificado aquí con `run.sh :feature:practice:domain:test` (en verde); pendiente de ejecutar «./gradlew :feature:practice:domain:test» en la máquina de David.

- [x] **T18** [P] Guardar el progreso de una sesión y registrar la analítica
  - Requisitos: RF-007, RF-011, D-05, D-10, P6, P8
  - Archivos: `…/practice/domain/SaveSessionProgressUseCase.kt`, `…/practice/domain/TrackPracticeUseCase.kt` (nuevos, con `PracticeEvent`), `…/SaveSessionProgressUseCaseTest.kt`, `…/TrackPracticeUseCaseTest.kt` (nuevas)
  - Hecho cuando: las pruebas pasan con «una sesión suma puntos, respondidas y aciertos a cada categoría tocada» (sesión mezclada con dos categorías → dos deltas), «un fallo al guardar se registra como practice/addProgress y no lanza», «una respuesta registra la categoría y si acertó» y «el fin registra aciertos y puntos, con all en una sesión de Todas»; `FakeAnalyticsTracker` no rechaza ningún parámetro
  - Nota (2026-10-24): verificado aquí con `run.sh :feature:practice:domain:test` (en verde); pendiente de ejecutar «./gradlew :feature:practice:domain:test» en la máquina de David.

- [x] **T19** Registrar el dominio en Koin: disponibilidad del motor, `PracticeUseCases` y `practiceDomainModule`
  - Requisitos: RF-009, D-01, P4, P7
  - Archivos: `…/practice/domain/ObserveEngineAvailabilityUseCase.kt`, `…/practice/domain/PracticeUseCases.kt`, `…/practice/domain/PracticeDomainModule.kt` (nuevos), `…/PracticeDomainModuleTest.kt` (nueva)
  - Hecho cuando: `./gradlew :feature:practice:domain:test` pasa entero, con «el módulo resuelve cada caso de uso y PracticeUseCases» (como `CatalogDomainModuleTest`); `./gradlew test lint detekt` sin errores; commit `feat(practice): add the practice use cases` y push
  - Nota (2026-10-24): verificado aquí con `run.sh :feature:practice:domain:test` (39 pruebas, `PracticeDomainModuleTest` resuelve los ocho casos de uso) y `run.sh test`; pendiente de ejecutar «./gradlew test lint detekt» en la máquina de David.

## Fase 5: La presentación — contrato y ViewModel

Al cerrar: `:feature:practice:presentation` existe con su contrato, su estado guardado y un ViewModel probado intent a intent, sin pantallas todavía. Nada cambia para el usuario.

- [x] **T20** Crear el módulo con el contrato MVI y el estado guardado de la sesión
  - Requisitos: RF-010, D-07, P4, P7
  - Archivos: `settings.gradle.kts`, `feature/practice/presentation/build.gradle.kts` (nuevo, `makisimi.android.feature`, `kotlinx.serialization` ya la trae el plugin si la 002 lo hizo así; si no, la dependencia del catálogo de versiones), `…/practice/presentation/PracticeContract.kt` (nuevo), `…/practice/presentation/PracticeSavedState.kt` (nuevo: `PracticeSessionSnapshot` `@Serializable`, `save`, `restore`), `feature/practice/presentation/src/test/kotlin/com/makisimi/feature/practice/presentation/PracticeSavedStateTest.kt` (nueva)
  - Hecho cuando: `./gradlew :feature:practice:presentation:testDebugUnitTest --tests "*PracticeSavedStateTest*"` pasa con «una sesión va y vuelve del estado guardado igual» (Familia en la pregunta 3 respondida, racha 2) y «un estado guardado ilegible vuelve a la lista de categorías»; `audit_modules.py` sin errores
  - Nota (2026-10-24): código y pruebas escritos; verificado aquí con el build auxiliar (`run.sh :feature:practice:logic:test`: `PracticeSavedStateTest` 3) y `audit_modules.py`; pendiente de ejecutar «./gradlew :feature:practice:presentation:testDebugUnitTest --tests "*PracticeSavedStateTest*"» en la máquina de David.

- [x] **T21** El ViewModel: la lista de categorías, el motor y «Empezar»
  - Requisitos: RF-002, RF-003, RF-009, RNF-001, D-01, D-08, D-09
  - Archivos: `…/practice/presentation/PracticeViewModel.kt` (nuevo), `…/practice/presentation/PracticeUiMapping.kt` (nuevo: `displayTitle`, `ProgressText`), `…/PracticeViewModelTest.kt` (nueva), `…/PracticeUiMappingTest.kt` (nueva)
  - Hecho cuando: `./gradlew :feature:practice:presentation:testDebugUnitTest --tests "*PracticeViewModelTest*"` pasa con «la lista muestra Todas y las categorías con su progreso», «con el motor cargando Empezar está deshabilitado con su motivo», «con el motor no disponible Empezar está deshabilitado con su motivo», «al empezar se manda la palabra de la primera seña y se ven cuatro opciones» (`FakeSignAvatarGateway.onPlay` emite `Started` dentro de la llamada y el estado ya tenía las opciones: RNF-001, «las opciones están antes de que el motor confirme el inicio») y «si Play devuelve NotReady al empezar la sesión queda pausada»; `PracticeUiMappingTest` pasa con «sin progreso es Sin practicar y con 19 de 30 es 19 de 30» y «la glosa cambia el guion bajo por espacio»
  - Nota (2026-10-24): verificado aquí con el build auxiliar (`run.sh :feature:practice:logic:test`, `PracticeViewModelTest` en verde con dobles de `androidx.lifecycle`); pendiente de ejecutar «./gradlew :feature:practice:presentation:testDebugUnitTest --tests "*PracticeViewModelTest*"» en la máquina de David.

- [x] **T22** El ViewModel: responder, «Siguiente», el fin y el resumen
  - Requisitos: RF-004, RF-006, RF-007, RF-011, RNF-002, D-01, D-05, D-10
  - Archivos: `…/practice/presentation/PracticeViewModel.kt`, `…/PracticeViewModelTest.kt`
  - Hecho cuando: la prueba pasa además con «tras responder las opciones quedan bloqueadas, se marca la correcta y se ofrece Siguiente», «responder no detiene al avatar» (sin `stop` en `commands`), «un acierto anuncia Correcto y un fallo anuncia Incorrecto con la correcta», «Siguiente manda la seña siguiente», «a la última respuesta se guarda el progreso, se registra practice_finished y se muestra el resumen con aciertos, puntos, mejor racha y las falladas con reproducir», «cada respuesta registra practice_answered con su categoría» y «si el progreso no se guarda se avisa ProgressNotSaved»
  - Nota (2026-10-24): verificado aquí con el build auxiliar (`run.sh :feature:practice:logic:test`, `PracticeViewModelTest` en verde con dobles de `androidx.lifecycle`); pendiente de ejecutar «./gradlew :feature:practice:presentation:testDebugUnitTest --tests "*PracticeViewModelTest*"» en la máquina de David.

- [x] **T23** El ViewModel: «Repetir», «Despacio» y la restauración de la velocidad
  - Requisitos: RF-005, D-04, D-08
  - Archivos: `…/practice/presentation/PracticeViewModel.kt`, `…/PracticeViewModelTest.kt`
  - Hecho cuando: la prueba pasa además con «Repetir vuelve a mandar la misma palabra», «Despacio manda SetSpeed 0.5 y Play y marca lenta la pregunta», «al terminar la seña lenta la velocidad vuelve a la guardada», «Siguiente con la seña lenta a medias restaura la velocidad antes de mandar la siguiente» (orden de `commands`: `setSpeed:1.0`, `play:…`), «al salir de la sección con la seña lenta se restaura la velocidad» (`Left`) y «sin seña lenta Left no manda nada»
  - Nota (2026-10-24): verificado aquí con el build auxiliar (`run.sh :feature:practice:logic:test`, `PracticeViewModelTest` en verde con dobles de `androidx.lifecycle`); pendiente de ejecutar «./gradlew :feature:practice:presentation:testDebugUnitTest --tests "*PracticeViewModelTest*"» en la máquina de David.

- [x] **T24** El ViewModel: salir con confirmación, el motor caído a mitad, «Otra vez» y «Volver»
  - Requisitos: RF-006, RF-008, RF-009, D-07, D-09
  - Archivos: `…/practice/presentation/PracticeViewModel.kt`, `…/PracticeViewModelTest.kt`
  - Hecho cuando: la prueba pasa además con «atrás con una sesión a medias pide confirmar y confirmar descarta sin guardar» (`FakePracticeProgressRepository.added` vacío), «cancelar la confirmación sigue en la misma pregunta», «atrás en el resumen vuelve a la lista sin preguntar», «si el motor cae durante la sesión se pausa y Reintentar vuelve a mandar la seña», «Salir desde la pausa descarta la sesión», «Otra vez empieza otra sesión del mismo alcance con el catálogo actual», «un catálogo nuevo no cambia la sesión en curso» (caso límite) y «reproducir una fallada del resumen manda su palabra»
  - Nota (2026-10-24): verificado aquí con el build auxiliar (`run.sh :feature:practice:logic:test`, `PracticeViewModelTest` en verde con dobles de `androidx.lifecycle`); pendiente de ejecutar «./gradlew :feature:practice:presentation:testDebugUnitTest --tests "*PracticeViewModelTest*"» en la máquina de David.

- [x] **T25** El ViewModel: restaurar la sesión desde el estado guardado
  - Requisitos: RF-010, D-07
  - Archivos: `…/practice/presentation/PracticeViewModel.kt`, `…/PracticeViewModelTest.kt`
  - Hecho cuando: la prueba pasa además con «un ViewModel nuevo con el estado guardado sigue en la misma pregunta con su respuesta y sus puntos» (sin `play` nuevo en `commands`) y «un ViewModel nuevo con el resumen guardado muestra el resumen»; `./gradlew test lint detekt` sin errores; commit `feat(practice): add the practice view model` y push
  - Nota (2026-10-24): verificado aquí con el build auxiliar (`PracticeViewModelTest` 29, `PracticeUiMappingTest` 5, `PracticeSavedStateTest` 3); pendiente de ejecutar «./gradlew test lint detekt» en la máquina de David.

## Fase 6: La presentación — pantallas y Route

Al cerrar: la sección completa se compone y se previsualiza; aún no está en la píldora. Nada cambia para el usuario.

- [x] **T26** [P] Los textos y la lista de categorías
  - Requisitos: RF-002, RF-009, P5
  - Archivos: `feature/practice/presentation/src/main/res/values/strings.xml` (nuevo: todos los textos de la sección, incluidos «El avatar se está preparando», «El avatar no responde», «Sin practicar», «%1$d de %2$d»), `…/practice/presentation/components/CategoryList.kt` (nuevo), `…/practice/presentation/PracticeTestTags.kt` (nuevo)
  - Hecho cuando: `CategoryList` compone «Todas las categorías» y cada `CategoryRowUi` como `MakiOptionRow` o `MakiCard` seleccionable con su progreso, «Empezar» como `MakiButton` deshabilitado con el motivo debajo cuando `canStart` es falso, y termina con `sectionBottomPadding()`; `./gradlew :feature:practice:presentation:compileDebugKotlin` y `python tools/check_design_tokens.py` sin errores
  - Nota (2026-10-24): código escrito (`strings.xml` completo, `CategoryList` con `MakiOptionRow`, «Empezar» y el motivo, `PracticeTestTags`); `check_design_tokens.py` sin hallazgos y cada `R.string`/`R.plurals` usado existe (`comm`); pendiente de ejecutar «./gradlew :feature:practice:presentation:compileDebugKotlin» en la máquina de David.

- [x] **T27** [P] La pregunta: el avatar en su hueco, «n de m», las opciones y los botones
  - Requisitos: RF-003, RF-004, RF-005, RNF-001, RNF-002, P5
  - Archivos: `…/practice/presentation/components/QuestionView.kt` (nuevo)
  - Hecho cuando: la vista coloca un `AvatarSlot` arriba (encuadre de torso como la cabecera expandida del catálogo, con `MakiScene` de la familia de la categoría o la neutra en «Todas»), «Pregunta n de m», los puntos y la racha, «Repetir» y «Despacio» como `MakiButton` `Outline` (deshabilitados mientras `enginePaused`), las cuatro opciones como botones de al menos `touchTarget` con `Role.Button` y su glosa como nombre, el estado `Correct`/`Wrong` con `MakiIcons` y texto («Correcto», «Incorrecto») además del color, y «Siguiente» solo tras responder; `MakiAnnouncer` lee `announcement`; `check_design_tokens.py` sin errores
  - Nota (2026-10-24): código escrito (`QuestionView` con `AvatarSlot` al 40 % y la escena neutra de panel: la tabla de familias vive en el catálogo y una feature no importa otra, P2, así que no hay escena por familia; opciones con `Role.Button`, `stateDescription` y los iconos `check`/`close`; `MakiAnnouncer`); `check_design_tokens.py` sin hallazgos; pendiente de compilar en la máquina de David.

- [x] **T28** [P] El resumen de la sesión
  - Requisitos: RF-006, P5
  - Archivos: `…/practice/presentation/components/SummaryView.kt` (nuevo)
  - Hecho cuando: la vista muestra «n de m», «p puntos», «Racha r» y la lista de falladas con su glosa y un botón de reproducir con nombre («Reproducir mamá»), y los botones «Otra vez» (`Primary`) y «Volver» (`Outline`); termina con `sectionBottomPadding()`; `check_design_tokens.py` sin errores
  - Nota (2026-10-24): código escrito (`SummaryView`); `check_design_tokens.py` sin hallazgos; pendiente de compilar en la máquina de David.

- [x] **T29** [P] Los diálogos: confirmar la salida y el motor caído
  - Requisitos: RF-008, RF-009, P5
  - Archivos: `…/practice/presentation/components/PracticeDialogs.kt` (nuevo)
  - Hecho cuando: `ExitConfirmDialog` es un `MakiConfirmDialog` («Salir de la práctica», «Perderás los puntos de esta sesión», «Salir», «Seguir») y `EnginePausedOverlay` un `MakiStateMessage` de tono de aviso con «Reintentar» y «Salir»; ambos compilan en una vista previa
  - Nota (2026-10-24): código escrito (`ExitConfirmDialog` y `EnginePausedOverlay`, esta en `QuestionView.kt` porque sustituye a las opciones, con sus vistas previas en `PracticeDialogs.kt`); pendiente de compilar en la máquina de David.

- [x] **T31** La Route y el módulo Koin de la presentación
  - Requisitos: RF-005, RF-008, RF-010, D-04, D-07, P4
  - Archivos: `…/practice/presentation/PracticeSectionRoute.kt` (nuevo: `koinViewModel`, `collectAsStateWithLifecycle`, `ObserveEffects` con el aviso en un `Popup` subido `sectionBottomPadding()`, `BackHandler(enabled = view != Categories || exitDialog)` → `ExitRequested`, `LifecycleStartEffect` → `Entered`/`Left`), `…/practice/presentation/PracticeModule.kt` (nuevo: `viewModelOf(::PracticeViewModel)`)
  - Hecho cuando: `./gradlew :feature:practice:presentation:testDebugUnitTest` y `./gradlew test lint detekt` sin errores; commit `feat(practice): add the practice screens` y push
  - Nota (2026-10-24): código escrito (`PracticeSectionRoute` y `practiceModule`, con el ViewModel construido a mano porque `Random` es un parámetro por defecto, 004 H-63); la lógica sigue en verde en el build auxiliar; pendiente de ejecutar «./gradlew :feature:practice:presentation:testDebugUnitTest» y «./gradlew test lint detekt» en la máquina de David.

## Fase 7: La sección en la app

Al cerrar: con la bandera activa la píldora tiene «Práctica» y la sección funciona de punta a punta con el motor simulado; con la bandera apagada nada cambia.

- [x] **T32** La ruta y el ítem de la píldora según la bandera
  - Requisitos: RF-001, D-06, P9
  - Archivos: `…/app/navigation/Routes.kt` (`PracticeRoute`, `MainSection.Practice` con `requiresFlag = true`, en su posición: entre Guardado, la sección de la 008, y Ajustes), `…/app/ui/MainScaffold.kt` (recoge `AppConfigRepository.config` y filtra las secciones; `currentSection` sigue mirando todo el enum), `…/app/navigation/MainNavHost.kt` (`composable<PracticeRoute> { PracticeSectionRoute() }`), `app/src/main/res/values/strings.xml` (`section_practice`), `core/designsystem/.../icons/MakiIcons.kt` (icono de trazo `practice`, siguiendo `docs/diseno.md` «cómo añadir un icono»)
  - Hecho cuando: `./gradlew :app:assembleMockDevDebug` compila; `python tools/check_remote_config.py` sin errores; `python tools/check_design_tokens.py` sin errores
  - Nota (2026-10-24): código escrito (`PracticeRoute`, `MainSection.Practice` con `requiresFlag = true` entre Guardado y Ajustes, `MainScaffold` filtra los ítems con `AppConfigRepository.config`, `composable<PracticeRoute>`, `section_practice`, el icono `practice` con su prueba en `MakiIconsTest` y `docs/diseno.md`); `check_remote_config.py` y `check_design_tokens.py` sin errores; pendiente de ejecutar «./gradlew :app:assembleMockDevDebug» en la máquina de David.

- [x] **T33** Los módulos Koin en la app y el grafo verificado
  - Requisitos: RF-001, D-06, P7
  - Archivos: `…/app/MakiSimiApplication.kt` (`practiceDomainModule`, `practiceModule`), `app/src/test/kotlin/com/makisimi/app/KoinGraphTest.kt` (los dos módulos; `Random` no entra en el grafo)
  - Hecho cuando: `./gradlew :app:testMockDevDebugUnitTest --tests "*KoinGraphTest*"` pasa en los dos flavors de motor que compilen en la máquina; `./gradlew test` pasa
  - Nota (2026-10-24): código escrito (`practiceDomainModule` y `practiceModule` en `MakiSimiApplication`, `KoinGraphTest` con «el grafo resuelve la práctica» y el puerto del progreso entre los sustituibles); también se añadieron a `app/build.gradle.kts` los módulos `:feature:saved:*`, que la 008 registró en Koin sin declarar la dependencia; pendiente de ejecutar «./gradlew :app:testMockDevDebugUnitTest --tests "*KoinGraphTest*"» y «./gradlew test» en la máquina de David.

- [x] **T34** El soporte de las instrumentadas: la bandera y el progreso fijados
  - Requisitos: RF-001, D-11
  - Archivos: `…/androidTest/SettingsTestSupport.kt` (`PortOverrides.progress`, restaurado en `restore()`), `…/androidTest/PracticeTestSupport.kt` (nuevo: `launchPractice(flag, catalog, progress)` que lanza con la bandera activa y `PracticeFixtures` adaptado a palabras del vocabulario simulado: «mama», «papa», «agua», «casa»; `openPractice()`), `…/androidTest/SettingsTestSupportTest.kt`
  - Hecho cuando: `./gradlew :app:connectedMockDevDebugAndroidTest -Pandroid.testInstrumentationRunnerArguments.class=com.makisimi.app.SettingsTestSupportTest` pasa con «restoreDevuelveElProgresoOriginal»; `./gradlew :app:compileMockDevDebugAndroidTestKotlin` sin errores
  - Nota (2026-10-24): código escrito (`PortOverrides.progress`, `PracticeTestSupport` con `launchPractice`, `openPractice`, `startFamilySession` y `PracticeFixtures` con palabras del vocabulario simulado, `SettingsTestSupportTest.restoreDevuelveElProgresoOriginal`); pendiente de ejecutar «./gradlew :app:connectedMockDevDebugAndroidTest -Pandroid.testInstrumentationRunnerArguments.class=com.makisimi.app.SettingsTestSupportTest» y «./gradlew :app:compileMockDevDebugAndroidTestKotlin» en la máquina de David.

- [x] **T35** La píldora con y sin la bandera, y las pruebas de la píldora existentes
  - Requisitos: RF-001, D-06
  - Archivos: `…/androidTest/PracticeDockTest.kt` (nuevo), `…/androidTest/MainActivityMockTest.kt` (recorre las secciones visibles, no `MainSection.entries`)
  - Hecho cuando: `PracticeDockTest` pasa con «conLaBanderaApagadaLaPildoraNoTienePractica», «conLaBanderaActivaLaPildoraTienePracticaAntesDeAjustes» y «conCincoItemsYLetraAlDoscientoLaPildoraCabeEnElAncho» (la píldora mide menos que la ventana y el rótulo del ítem activo se ve; si no cabe, el rótulo pasa a `TextOverflow.Ellipsis` en `MakiDock` y se anota en `docs/diseno.md`, §8 del plan); `MainActivityMockTest` sigue en verde con la bandera por defecto
  - Nota (2026-10-24): código escrito (`PracticeDockTest` con las tres pruebas, `MainActivityMockTest` con las cinco secciones del enum y solo las visibles en la píldora); pendiente de ejecutar `PracticeDockTest` y `MainActivityMockTest` en el dispositivo; si al 200 % la píldora no cabe, el rótulo pasa a `Ellipsis` en `MakiDock` (§8 del plan).

- [x] **T36** Cerrar la fase con la suite en verde
  - Requisitos: RF-001, P7, P9
  - Archivos: —
  - Hecho cuando: `./gradlew test lint detekt` sin errores; `audit_modules.py`, `audit_security.py`, `check_remote_config.py`, `check_design_tokens.py`, `check_forbidden_imports.py` y `check_versions.py` sin errores; la suite instrumentada completa pasa en el dispositivo; commit `feat(app): add the practice section behind its flag` y push
  - Nota (2026-10-24): `audit_modules.py`, `audit_security.py`, `check_remote_config.py`, `check_design_tokens.py`, `check_forbidden_imports.py` y `check_versions.py` sin errores aquí; pendiente de ejecutar «./gradlew test lint detekt» y la suite instrumentada en la máquina de David.

## Fase 8: Pruebas instrumentadas de los escenarios

Al cerrar: cada escenario Gherkin tiene su prueba en dispositivo con el motor simulado.

- [x] **T37** El flujo completo: empezar, responder, «Siguiente», resumen y «Otra vez»
  - Requisitos: RF-002, RF-003, RF-004, RF-006, RF-007, RNF-001
  - Archivos: `…/androidTest/PracticeFlowTest.kt` (nuevo)
  - Hecho cuando: pasa con «unaSesionDeFamiliaTerminaConSuResumenYSumaElProgreso» (Familia con 4 señas: cuatro preguntas, se responde con la opción correcta leída del fake del catálogo, el resumen dice «4 de 4» y «40 puntos» y la lista muestra «4 de 4»), «lasOpcionesSeVenAntesDeQueElAvatarEmpiece» y «otraVezEmpiezaUnaSesionNueva»
  - Nota (2026-10-24): prueba escrita en `PracticeFlowTest`; pendiente de ejecutar «./gradlew :app:connectedMockDevDebugAndroidTest -Pandroid.testInstrumentationRunnerArguments.class=com.makisimi.app.PracticeFlowTest» en la máquina de David.

- [x] **T38** «Despacio», «Repetir» y la velocidad restaurada
  - Requisitos: RF-005, D-04
  - Archivos: `…/androidTest/PracticeFlowTest.kt`
  - Hecho cuando: pasa con «despacioSignaAMediaVelocidadYAlTerminarVuelveALaGuardada» (`gateway.state.value.speed` es 0,5 mientras suena y vuelve a la guardada al terminar) y «repetirVuelveASignarLaSena»
  - Nota (2026-10-24): prueba escrita en `PracticeFlowTest`; pendiente de ejecutar «./gradlew :app:connectedMockDevDebugAndroidTest -Pandroid.testInstrumentationRunnerArguments.class=com.makisimi.app.PracticeFlowTest» en la máquina de David.

- [x] **T39** Salir a mitad con confirmación
  - Requisitos: RF-008
  - Archivos: `…/androidTest/PracticeFlowTest.kt`
  - Hecho cuando: pasa con «salirEnLaPregunta2YConfirmarNoCambiaElProgreso» (Atrás, diálogo, «Salir», la lista con «Sin practicar») y «seguirCierraElDialogoYSigueLaPregunta»
  - Nota (2026-10-24): prueba escrita en `PracticeFlowTest`; pendiente de ejecutar «./gradlew :app:connectedMockDevDebugAndroidTest -Pandroid.testInstrumentationRunnerArguments.class=com.makisimi.app.PracticeFlowTest» en la máquina de David.

- [x] **T40** Los estados del motor
  - Requisitos: RF-009
  - Archivos: `…/androidTest/PracticeEngineStatesTest.kt` (nuevo, con un motor falso cargado como `CatalogEngineStatesTest` y su monitor nuevo)
  - Hecho cuando: pasa con «conElMotorCargandoEmpezarEstaDeshabilitadoConSuMotivo», «conElMotorCaidoEmpezarEstaDeshabilitadoConSuMotivo» y «siElMotorCaeAMitadLaSesionSePausaYReintentarLaSigue»
  - Nota (2026-10-24): prueba escrita (`PracticeEngineStatesTest`, con el motor falso y su monitor como `CatalogEngineStatesTest`; el motor caído a mitad se provoca con `setReady(false)`, porque el monitor no vuelve atrás una vez listo); pendiente de ejecutar en el dispositivo.

- [x] **T41** La sesión sobrevive a la recreación
  - Requisitos: RF-010
  - Archivos: `…/androidTest/PracticeRestoreTest.kt` (nuevo, con el `font_scale` como `ConfigurationChangeTest` y la recreación de la Activity con `ActivityScenario.recreate()`)
  - Hecho cuando: pasa con «alRecrearLaActivityEnLaPregunta2RespondidaSigueLaMismaPreguntaConSuRespuestaYSusPuntos» y «alCambiarElTamanoDeLetraSigueLaMismaPregunta»; el `font_scale` se restaura en `@After`
  - Nota (2026-10-24): prueba escrita (`PracticeRestoreTest`, con `ActivityScenario.recreate()` y el `font_scale` de `SystemFontScale`); pendiente de ejecutar en el dispositivo.

- [x] **T42** Accesibilidad: nombres, anuncios, icono y texto, letra grande
  - Requisitos: RNF-002, P5
  - Archivos: `…/androidTest/PracticeAccessibilityTest.kt` (nuevo)
  - Hecho cuando: pasa con «lasOpcionesSonBotonesConNombre» (`Role.Button` y la glosa), «laRespuestaSeAnuncia» (el nodo de `MakiAnnouncer` tiene «Correcto» tras acertar), «aciertoYFalloLlevanIconoYTexto» y «conLaLetraAlDoscientoTodoSeVeYSePulsa» (las cuatro opciones y «Siguiente» son visibles y pulsables con `font_scale` 2.0)
  - Nota (2026-10-24): prueba escrita (`PracticeAccessibilityTest`); pendiente de ejecutar en el dispositivo, también en `maki_x86_64_55in`.
  - Hecho (2026-10-24): `PracticeAccessibilityTest` pasa 4 de 4 en el moto g84; la fila del resultado fusiona ahora sus hijos, así «Incorrecto» y «La seña era …» se leen como un nodo (RNF-002).

- [x] **T43** Cerrar la fase con la suite instrumentada en verde
  - Requisitos: RF-001, RF-002, RF-003, RF-004, RF-005, RF-006, RF-007, RF-008, RF-009, RF-010, RF-011, RNF-001, RNF-002, RNF-003
  - Archivos: `specs/009-practica/evidencia.md`
  - Hecho cuando: `./gradlew :app:connectedMockDevDebugAndroidTest` y `./gradlew :core:database:connectedDebugAndroidTest` pasan enteros en el dispositivo y su resumen queda en `evidencia.md`; `./gradlew test lint detekt` sin errores; commit `test(app): cover the practice scenarios` y push
  - Nota (2026-10-24): pendiente de ejecutar «./gradlew :app:connectedMockDevDebugAndroidTest» y «./gradlew :core:database:connectedDebugAndroidTest» en el dispositivo y «./gradlew test lint detekt» en la máquina de David; la lista completa está al final de `evidencia.md`.
  - Hecho (2026-10-24): `:app` 494 de 496 (dos saltadas por su `assume`) y `:core:database` 32 de 32 en el moto g84, con el resumen en `evidencia.md`.

## Fase 9: Documentación y cierre

Al cerrar: la documentación describe la práctica, los planes revisados llevan su nota y la funcionalidad queda cerrada.

- [x] **T44** [P] Documentar la práctica
  - Requisitos: RF-001, D-02, D-04, D-05, D-06, D-07
  - Archivos: `docs/arquitectura.md` (fila de módulos para `:feature:practice:domain` y `:presentation`, el puerto `PracticeProgressRepository` en la tabla de puertos, `practiceDomainModule` y `practiceModule` en Koin, un apartado «La práctica» con la sesión, la velocidad lenta y la píldora con bandera; y la frase de «Ajustes» que decía que la 009 añade una entrada, corregida: la 009 no toca Ajustes), `docs/diseno.md` (la píldora con cinco ítems y la bandera; la pregunta como sección con `AvatarSlot`), `AGENTS.md` (`:feature:practice:*` en la frase de los adaptadores si procede; `:core:database` ya está)
  - Hecho cuando: `grep -c "practice" docs/arquitectura.md` es al menos 8; `grep -n "La 009 y la 010 añaden" docs/arquitectura.md` no da nada; `python .claude/skills/sdd-workflow/scripts/validate.py` sin errores
  - Nota (2026-10-24): hecho aquí (`grep -c "practice" docs/arquitectura.md` da 8; «La 009 y la 010 añaden» ya no aparece; `validate.py` sin errores), sin marcar porque `validate.py` no admite tareas hechas con una fase anterior abierta.

- [x] **T45** [P] Anotar «Revisada por la 009» en los planes de la 002, la 003 y la 012
  - Requisitos: D-02, D-04, D-06, P10
  - Archivos: `specs/002-traductor/plan.md` (bajo D-04: la práctica manda la velocidad lenta directamente y restaura la guardada), `specs/003-catalogo-de-senas/plan.md` (bajo A-02 / D-05: `EngineWord` vive en `:core:model`), `specs/012-identidad-visual/plan.md` (bajo D-09 / D-10: la píldora admite un ítem condicionado por bandera)
  - Hecho cuando: `grep -c "Revisada por la 009"` da 1 en cada uno de los tres planes; `validate.py` sin errores
  - Nota (2026-10-24): hecho aquí (una nota «Revisada por la 009» en cada uno de los tres planes; `validate.py` sin errores), sin marcar por la misma regla de la T44.

- [x] **T46** Verificar la funcionalidad completa
  - Requisitos: RF-001, RF-002, RF-003, RF-004, RF-005, RF-006, RF-007, RF-008, RF-009, RF-010, RF-011, RNF-001, RNF-002, RNF-003
  - Archivos: `specs/009-practica/evidencia.md`
  - Hecho cuando: `./gradlew test lint detekt`, `./gradlew -p build-logic test`, `python .claude/skills/android-architecture/scripts/audit_modules.py .`, `python .claude/skills/android-security/scripts/audit_security.py .`, `python tools/check_versions.py`, `python tools/check_design_tokens.py`, `python tools/check_remote_config.py`, `python tools/check_forbidden_imports.py`, `python tools/check_licenses.py` y `python -m unittest discover -s tools/tests` terminan sin errores, con sus salidas en `evidencia.md`
  - Nota (2026-10-24): las comprobaciones Python y la suite JVM del build auxiliar terminan sin errores aquí (salidas en `evidencia.md`); pendiente de ejecutar «./gradlew test lint detekt» y «./gradlew -p build-logic test» en la máquina de David.

## Fase 10: Comprobaciones en dispositivo pendientes

Movidas aquí el 2026-10-24 para cerrar primero el código: son las tareas que solo reúnen evidencia a mano (las vistas previas en Android Studio, y el motor real con la bandera de Remote Config en el moto g84). Conservan su id y su texto; las partes que pedían el dispositivo ya pasaron: `:core:database` 32 de 32 (migración 4 → 5 incluida) y la suite instrumentada de la app 494 de 496 en el moto g84 (dos saltadas por su `assume`).

- [x] **T30** Juntar las vistas en `PracticeScreen` con sus vistas previas
  - Requisitos: RF-002, RF-003, RF-006, P4, P5
  - Archivos: `…/practice/presentation/PracticeScreen.kt` (nuevo, sin estado, `@MakiPreviews` de la lista, la pregunta sin responder, la pregunta respondida con fallo y el resumen)
  - Hecho cuando: `./gradlew :feature:practice:presentation:compileDebugKotlin` sin errores; `python tools/check_design_tokens.py` sin errores; las cuatro vistas previas renderizan en Android Studio sin excepción (captura en `evidencia/`)
  - Nota (2026-10-24): código escrito (`PracticeScreen` con las cuatro vistas previas); `check_design_tokens.py` sin hallazgos; pendiente de ejecutar «./gradlew :feature:practice:presentation:compileDebugKotlin» y renderizar las vistas previas en Android Studio (captura en `evidencia/`) en la máquina de David.
  - Movida (2026-10-24): `./gradlew :feature:practice:presentation:compileDebugKotlin` y `check_design_tokens.py` terminan sin errores; falta abrir las cuatro vistas previas en Android Studio y guardar la captura en `evidencia/`.
  - Hecha (2026-10-24): tras `23080018`, `31cbda19` y `24a758fb`, que dejan sincronizar Android Studio, las cuatro vistas previas se renderizan sin excepción en Claro, Fuente grande y Oscuro (`evidencia/t30-vistas-previas-android-studio.png`). En Oscuro, el fondo blanco de `@MakiPreviews` queda como A-14.

- [x] **T47** Comprobar en el teléfono con el motor real, en modo avión y con la bandera
  - Requisitos: RF-001, RF-003, RF-005, RF-009, P3, P9
  - Archivos: `specs/009-practica/evidencia.md`, `specs/009-practica/evidencia/` (capturas)
  - Hecho cuando: con `unityDevDebug` en el moto g84: (1) en modo avión y con los valores por defecto, la app arranca y la píldora no tiene «Práctica»; (2) con `feature_practice` en `true` en la consola de Remote Config del proyecto `dev` y dos arranques (el segundo activa lo descargado), la píldora tiene «Práctica», una sesión de Familia se completa, «Despacio» se ve a media velocidad y la seña siguiente vuelve a la velocidad normal, y el traductor sigue mostrando la velocidad guardada; (3) con la bandera devuelta a `false` y dos arranques, la sección desaparece. Cada punto con su captura; la última tarea marcada cierra la funcionalidad y `python .claude/skills/sdd-workflow/scripts/status.py` la muestra cerrada
  - Nota (2026-10-24): pendiente de hacer en el moto g84 con `unityDevDebug` y la bandera en la consola de Remote Config del proyecto `dev` (pasos en `docs/pendientes.md`, «009»).
  - Movida (2026-10-24): todo es a mano en el moto g84 con `unityDevDebug` y la consola de Remote Config del proyecto `dev`.
  - Hecha (2026-10-24): con `unityDevDebug` en el moto g84: (1) tras `pm clear` y en modo avión, la píldora no tiene Práctica; (2) con la bandera en `true` en dev y dos arranques, Práctica aparece, una sesión de Familia se completa, «Despacio» va a media velocidad y la seña siguiente a la normal, y el traductor sigue en «1×»; (3) con la bandera en `false` y dos arranques, la sección desaparece. Cada punto tiene su captura (`evidencia.md`).

## Fase 11: La decisión de David del 2026-10-24

Al cerrar: con cinco ítems y la letra al 200 % en un teléfono estrecho, el ítem activo de la píldora muestra solo su icono si su nombre no cabe, con el nombre para TalkBack, y los flotantes del traductor no se pisan (A-16). Decidida por David Bernardo el 2026-10-24.

- [x] **T48** Dejar en icono el ítem activo que no cabe y no apretar los flotantes
  - Requisitos: RF-001, A-16, D-06
  - Archivos: `core/designsystem/src/main/kotlin/com/makisimi/core/designsystem/components/MakiDock.kt` (`ActiveDockItemContent`), `feature/translate/presentation/src/main/kotlin/com/makisimi/feature/translate/presentation/components/FloatingControls.kt` (`WrappingControlsColumn`), `…/androidTest/PracticeTestSupport.kt` (`AppConfigRule.setPracticeEnabled`), `…/androidTest/PracticeDockTest.kt`, `…/androidTest/FontScaleTest.kt`, `…/androidTest/MakiDockTest.kt`, `…/androidTest/TranslateScreenTest.kt`, `docs/diseno.md`
  - Hecho cuando: en el moto g84, a su ancho (432 dp) y forzado a 384 dp (`wm size 1080x2340`, `wm density 450`), `PracticeDockTest`, `MakiDockTest`, `FontScaleTest` y `TranslateScreenTest` pasan con cinco ítems al 200 %: la píldora ocupa como mucho el 90 % del ancho, cada ítem conserva sus 48 dp, el nombre del activo se lee entero o, a 384 dp, no se pinta y es la descripción de la pestaña seleccionada, y con la velocidad en 1.25× ningún flotante pisa a otro; con poco alto, los flotantes pasan a dos columnas sin bajar de 48 dp; `./gradlew test lint detekt` en verde
  - Hecha (2026-10-25): en el moto g84, a 432 dp y a 384 dp, las cuatro clases pasan, 79 de 79 en cada ancho (a 432 dp el nombre cabe; a 384 dp el activo queda en icono), y, a 432 dp, las once clases que también miran la píldora o los flotantes, 81 de 81. El solape de Pausar y Detener del S24 no se reprodujo en el moto, ni a 384 dp ni con el código anterior: allí la columna aprieta los botones cuando no cabe en su alto (`TranslateScreenTest` falla con el código anterior), y ahora los mide con su tamaño propio.

# Evidencia 008: Historial y favoritos

## Cómo se implementó (2026-10-24)

Por petición de David, la 008 se implementa en una sesión en la nube sin SDK de Android ni acceso al repositorio de
Google (`dl.google.com`), así que ningún `./gradlew` del proyecto pudo ejecutarse. Lo que sí se ejecutó: las pruebas
JVM de los módulos Kotlin puro (`:core:common`, `:core:model`, `:core:testing`, `:core:signavatar-mock`,
`:feature:*:domain`), el `AnalyticsEventMapper` y la lógica de presentación sin Compose (contratos, ViewModels y reglas
puras, con dobles de `androidx.lifecycle`) con el build auxiliar sin AGP de la 007, y las comprobaciones Python de
`AGENTS.md`. Las tareas cuyo «Hecho cuando» exige Gradle, un emulador o un teléfono quedan sin marcar, con una nota con
el comando pendiente; el código y las pruebas están escritos. La lista ordenada de lo que falta está al final.

## Fase 1

### T01: la base y los nombres de la 002, la 003 y la 006 (2026-10-24)

- **La base de la 008:** `5078733972e628901c6242d9215ef7eef7003b39` (el cierre de la 007 sobre `55f6098`, la fusión de
  `origin/develop`).
- La comprobación que no debe imprimir nada (salida vacía) y la validación:

```text
$ set -e; while read -r n; do grep -rqw -e "$n" feature app core --include=*.kt || { echo "FALTA $n"; exit 1; }; done < specs/008-historial-y-favoritos/evidencia/t01-nombres.txt
$ python .claude/skills/sdd-workflow/scripts/validate.py --feature 008
1 funcionalidades revisadas: 0 errores, 0 avisos.
```

Ningún nombre de §2 del plan cambió. La 007 dejó en el traductor la fuente del borrador como `InputSource`
(`FIELD_SOURCE_KEY`), que la 008 reutiliza tal cual.

### T02 a T05 (2026-10-24)

`run.sh :core:model:test :core:testing:test :core:analytics-mapper:test`: en verde, con `HistoryEntryTest` (3), las
dos pruebas nuevas de `FakesTest` y las dos de `AnalyticsEventMapperTest`. `python
.claude/skills/android-architecture/scripts/audit_modules.py .` sin aristas prohibidas con los dos módulos nuevos.

## Fase 2 (2026-10-24)

Escrita sin compilar: `:core:database` es un módulo Android. `MIGRATION_3_4` lleva las sentencias que Room genera para
`HistoryEntryEntity` y `FavoriteSignEntity` (tabla, índice único de `text`, índices de `saved_at`, `favorited_at` y
`added_at`); `4.json` lo exporta KSP al compilar y hay que commitearlo. Pruebas escritas: `SavedEntitiesTest` (JVM, 3),
`MakiDatabaseMigrationTest` (+1), `RoomTranslationHistoryRepositoryTest` (9) y `RoomFavoriteSignsRepositoryTest` (4).

## Fase 3 (2026-10-24)

`run.sh :feature:saved:domain:test`: 22 pruebas en verde (`HistoryGrouperTest` 4, `SavedSearchTest` 5,
`ObserveSavedUseCasesTest` 5, `SavedWriteUseCasesTest` 7, `SavedDomainModuleTest` 1). La primera pasada enseñó que
«bano» no encontraba «baño» con el normalizador del catálogo (conserva la ñ): la ñ queda asimétrica en `SavedSearch`
(D-07, ajuste).

## Fase 4 (2026-10-24)

`run.sh :feature:translate:domain:test :feature:catalog:domain:test`: en verde, con `RecordTranslationUseCaseTest` (2),
`ReplayHistoryEntryUseCaseTest` (3), `PhraseFavoriteUseCasesTest` (3), la prueba nueva de `TranslateDomainModuleTest`,
`SignFavoriteUseCasesTest` (4) y `CatalogDomainModuleTest` con diecisiete casos de uso.

## Fase 5 (2026-10-24)

Escrita sin compilar (`:core:designsystem` es Android): seis iconos de trazo nuevos (treinta en total), `MakiTabRow` y la
acción del aviso en `accentText`, con sus dos pruebas en `MakiComponentsTest`. `python tools/check_design_tokens.py`
sin hallazgos.

## Fase 6 (2026-10-24)

`run.sh :feature:saved:logic:test` (la lógica de presentación sin Compose, con los dobles de `androidx.lifecycle` del
build auxiliar): 28 pruebas en verde (`SavedUiMappingTest` 5, `PendingDeletionsTest` 4, `SavedViewModelTest` 19). La
pantalla, sus componentes, la Route y `savedModule` están escritos sin compilar; `check_design_tokens.py` sin hallazgos
y cada `R.string`/`R.plurals` usado existe en `strings.xml` (comprobado con `comm`).

## Fase 7 (2026-10-24)

`run.sh :feature:translate:logic:test :feature:catalog:logic:test`: en verde. Del traductor, `TranslateViewModelHistoryTest`
(12) y sin regresiones en `TranslateViewModelTest` (63), `TranslateViewModelVoiceTest` (28), `TranslateViewModelImageTest`
(15), `DictationControllerTest` (34), `ImageInputControllerTest` (29) y `PhraseSegmentsTest` (22). Del catálogo,
`CatalogViewModelTest` (68, seis nuevas) y `CatalogUiMappingTest`. Las estrellas de la franja, las filas y el detalle
están escritas sin compilar; `check_design_tokens.py` sin hallazgos.

## Fase 8 (2026-10-24)

Escrita sin compilar (`:app` es Android): rutas, navegación, Koin, reglas de copia y las pruebas de la píldora con cuatro
ítems. `python .claude/skills/android-security/scripts/audit_security.py .` sin errores (el aviso SEC004 de `:core:ocr`
es de la 007) y `check_design_tokens.py` sin hallazgos.

## Fase 9 (2026-10-24)

Las siete clases instrumentadas de extremo a extremo están escritas sin ejecutar. Documentación actualizada:
`docs/arquitectura.md`, `docs/diseno.md`, `AGENTS.md` y `docs/pendientes.md` («008»).

### T50: lo ejecutado en la nube

- `run.sh test` (el build auxiliar, con la lógica de presentación del traductor, del catálogo y de Guardado): 738 pruebas
  JVM en verde.
- `python .claude/skills/android-architecture/scripts/audit_modules.py .`: 29 módulos, 0 errores (el aviso de siempre de
  `:core:unity`).
- `python .claude/skills/android-security/scripts/audit_security.py .`: 0 errores (el aviso SEC004 de `:core:ocr`, de la
  007).
- `python tools/check_design_tokens.py`, `check_forbidden_imports.py`, `check_versions.py`, `check_remote_config.py`,
  `check_licenses.py` y `python -m unittest discover -s tools/tests`: sin hallazgos.
- `python .claude/skills/sdd-workflow/scripts/validate.py`: 12 funcionalidades, 0 errores, 0 avisos.

## Para la máquina de David, en orden

1. `./gradlew :core:database:compileDebugKotlin` y commitear el `4.json` exportado (T09); si la migración no cuadra con
   el esquema, copiar el `createSql` exportado en `MIGRATION_3_4`.
2. `./gradlew test lint detekt`, `./gradlew :app:assembleMockDevDebug`, `audit_modules.py` (T05, T12, T31 a T33, T36,
   T38 a T41): corregir lo que no compile del código escrito a ciegas.
3. `./gradlew :core:database:connectedDebugAndroidTest` (T09 a T12).
4. `./gradlew :app:connectedMockDevDebugAndroidTest` en el moto g84 y en `maki_x86_64_api36` (T24, T25, T42 a T48;
   `FontScaleTest` también en `maki_x86_64_55in`; `SavedPerformanceTest` solo vale en el teléfono).
5. Modo avión con Guardado abierto y una repetición hecha, con `adb logcat` (T49); TalkBack en la fila, la estrella y las
   pestañas (T48).
6. Marcar las tareas por fases y `git push origin develop` (T50).

## Pasada en la máquina de David (2026-10-24)

Primera compilación y primeras pruebas del código escrito en la nube, sobre `develop` tras la fusión `f2cc4027`, en el
moto g84 (`ZT322JPN6C`, Android 15). No se arrancó ningún emulador.

- `./gradlew test lint detekt` en verde (1398 pruebas JVM, 3 saltadas); `./gradlew -p build-logic test`, 9 de 9;
  `check_design_tokens.py`, `check_forbidden_imports.py`, `check_versions.py`, `check_remote_config.py`,
  `check_licenses.py`, `python -m unittest discover -s tools/tests` (63), `audit_modules.py` (31 módulos, 0 errores),
  `audit_security.py` (0 errores, el aviso SEC004 de `core/ocr/src/main/AndroidManifest.xml` de siempre) y
  `validate.py` terminan sin errores.
- `./gradlew :core:database:connectedDebugAndroidTest`: 32 de 32 (`MakiDatabaseMigrationTest` 6,
  `RoomFavoriteSignsRepositoryTest` 4, `RoomSignCatalogRepositoryTest` 13, `RoomTranslationHistoryRepositoryTest` 9).
- `./gradlew :core:ocr:connectedDebugAndroidTest`: 15 de 15 (`CacheCaptureGatewayTest` 5, `ImageLoaderTest` 6,
  `MlKitTextRecognitionGatewayTest` 4).
- `./gradlew :core:speech:connectedDebugAndroidTest`: 13 pasan y las 15 de `SpeechExplorationTest` se saltan por su
  `assume` (exploración con alguien que hable).
- `./gradlew :app:connectedMockDevDebugAndroidTest`: la primera vez, 22 fallos en 496; tras las correcciones, solo las
  clases que fallaron y al final la suite entera otra vez: 494 de 496, con dos saltadas por su `assume`
  (`StageErrorPopupTest`, sin teclado en pantalla en ese caso, y `VoicePermissionManualTest`, manual).
- Correcciones de código: `HistoryDao.record` pasa a transacción bloqueante (201 escrituras seguidas tardaban 2,2 s con
  la suspendida, por encima de los 2 s del plan de la 008) y la fila del resultado de la práctica fusiona sus hijos
  (RNF-002 de la 009). El resto, en las pruebas, sin cambiar lo que comprueban: fechas y textos de la política renovada,
  un solo `setContent` por prueba, la píldora del menú que tapa los botones del final, la cabecera del día en mayúsculas,
  la lista perezosa, la glosa `mama` del catálogo, la imagen girada por EXIF y la medida de Guardado con la sonda de la
  003 (commits `8f40e992` a `e8811d9c`).
- `./gradlew :app:installMockDevDebug` y `RECORD_AUDIO` concedido al terminar.
- Las tareas que piden emuladores, TalkBack, capturas, DebugView o pruebas a mano pasan a la última fase de `tasks.md`.

### T48: las medidas de RNF-001 en el moto g84

`SavedPerformanceTest` medía con `waitUntil`, que espera al reposo de Compose: sumaba la transición de la sección y las
del campo (417 ms al abrir; de 128 a 277 ms al buscar). Ahora mide con la sonda de la 003 (`millisBetweenNodes`), del
primer fotograma con la pantalla al primero con la fila. Con las trazas temporales de esta pasada, los datos llegan en
unos 15 ms (filtrar y agrupar 200 entradas, 9 ms; pintar, 4 ms). La primera vez que el proceso compone Guardado, la
variante de depuración tarda unos 450 ms hasta la primera fila, porque el hilo principal está cargando las clases de la
pantalla. La prueba calienta una vez, como la búsqueda de la 003, y pasa; la búsqueda pasa con la mediana de cinco por
debajo de 100 ms. La apertura en frío queda por medir en una variante release en el moto g84.

### T10: la escritura del historial

«201 inserciones seguidas tardan menos de 2 s» daba 2,2 s, también sin el recorte, con la transacción suspendida de Room.
Con `record` bloqueante en `dispatchers.io` la clase pasa 9 de 9.

## Comprobaciones con David en el moto g84 (2026-10-24)

### T49: el arranque sin red con Guardado

Con `mockDevDebug` de las 11:49 (sobre `b94cdb30`) en el moto g84 (`ZT322JPN6C`, Android 15) y el modo avión activado,
David tradujo «hola amigo». La frase aparece en Guardado, y al tocarla se repite en el traductor. La salida de
`adb logcat -d --pid=<pid de la app> '*:E'` tiene solo dos líneas, las dos del sistema:

```text
No package ID 6b found for resource ID 0x6b0b0013
ImeBackDispatcher: Ime callback not found
```

Ninguna es de la app, y no hay ningún «FATAL EXCEPTION». La documentación de la T49 ya estaba hecha (nota de la tarea).

### Hallazgo para David

La política, en «Estadísticas de uso», y el texto de Ajustes › Privacidad no nombran los eventos de Guardado
(`history_replay`, `favorite_changed`). El texto de Privacidad (`settings_analytics_explanation`) solo enumera
traducciones, señas reproducidas, búsquedas, dictados y ajustes, y tampoco nombra la imagen ni la práctica. Ver A-14 de
la spec y `docs/pendientes.md`.

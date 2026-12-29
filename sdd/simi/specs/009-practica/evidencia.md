# Evidencia 009: Práctica

## Cómo se implementó (2026-10-24)

Por petición de David, la 009 se implementa en la misma sesión en la nube que la 007 y la 008, sin SDK de Android ni
acceso al repositorio de Google (`dl.google.com`), así que ningún `./gradlew` del proyecto pudo ejecutarse. Lo que sí se
ejecutó: las pruebas JVM de los módulos Kotlin puro (`:core:common`, `:core:model`, `:core:testing`,
`:core:signavatar-mock`, `:feature:*:domain`), el `AnalyticsEventMapper` y la lógica de presentación sin Compose
(contrato, estado guardado, mapeo y ViewModel, con dobles de `androidx.lifecycle`) con el build auxiliar sin AGP, y las
comprobaciones Python de `AGENTS.md`. Las tareas cuyo «Hecho cuando» exige Gradle, un emulador o un teléfono quedan sin
marcar, con una nota con el comando pendiente; el código y las pruebas están escritos. La lista ordenada de lo que falta
está al final.

## Fase 1

### T01: la entrada (2026-10-24)

- **La base de la 009:** `a39ef3cb88e178c4b069d6f0302441067147bab4` (el cierre de la 008).
- **La versión de Room:** `MakiDatabase.kt:21: version = 4,` → la 009 migra 4 → 5 (`MIGRATION_4_5`, `5.json`).
- **La píldora:** `Routes.kt` tiene `Saved(SavedSectionRoute, R.string.section_saved, MakiIcons.Ui.bookmark)` como
  cuarto ítem, con el comentario «la 009 pondrá Práctica entre este y Ajustes» → D-06 se mantiene.
- La comprobación de los nombres (salida vacía) y la validación:

```text
$ while read -r n; do git grep --untracked -qwF -e "$n" -- app core feature tools || echo "FALTA $n"; done < specs/009-practica/evidencia/t01-nombres.txt
$ python .claude/skills/sdd-workflow/scripts/validate.py --feature 009
1 funcionalidades revisadas: 0 errores, 0 avisos.
```

Ningún nombre de §2 del plan cambió. Sustituido «N» por 4 y «N+1» por 5 en el plan (§3, §6, D-05, §9) y en la T06,
la T07 y la T32.

### T02 a T05 (2026-10-24)

`run.sh :core:model:test :core:testing:test :core:analytics-mapper:test :feature:catalog:domain:test`: en verde, con
`EngineWordTest` (3), las dos pruebas nuevas de `FakesTest` y las dos de `AnalyticsEventMapperTest`;
`PackagedCatalogPlaybackTest` sigue pasando con `EngineWord` en `:core:model`. `python tools/check_forbidden_imports.py`,
`python .claude/skills/android-architecture/scripts/audit_modules.py .`, `python tools/check_versions.py` y
`validate.py --feature 009` sin errores. T05 queda sin marcar: `./gradlew test lint detekt` no se puede ejecutar aquí.

## Fase 2 (2026-10-24)

Escrita sin compilar: `:core:database` es un módulo Android. `MIGRATION_4_5` lleva la sentencia que Room genera para
`PracticeProgressEntity` (tabla `practice_progress`, clave primaria `category_id`); `5.json` lo exporta KSP al compilar
y hay que commitearlo. Pruebas escritas: `RoomPracticeProgressRepositoryTest` (JVM, 4, sobre `InMemoryPracticeProgressDao`),
`MakiDatabaseMigrationTest` (+1) y `KoinGraphTest` (+1: migraciones 1→2, 2→3, 3→4 y 4→5 y el puerto en `databaseModule`).
`python .claude/skills/android-security/scripts/audit_security.py .` sin errores (el aviso SEC004 de `:core:ocr` es el de
la 007); `audit_modules.py` y `check_forbidden_imports.py` sin errores.

## Fase 3 (2026-10-24)

`run.sh :feature:practice:domain:test`: 16 pruebas en verde (`PracticeSessionReducerTest` 11, `DistractorsTest` 5), con
las semillas fijas de las tareas. `audit_modules.py` (30 módulos, sin aristas prohibidas) y `check_versions.py` sin
errores. El módulo `:feature:practice:domain` es `makisimi.jvm.library` y solo depende de `:core:model` y `:core:common`.

## Fase 4 (2026-10-24)

`run.sh :feature:practice:domain:test`: 39 pruebas en verde (`ObservePracticeCategoriesUseCaseTest` 5,
`LoadPracticePoolUseCaseTest` 3, `PlaySignUseCaseTest` 3, `RestoreSpeedUseCaseTest` 1, `SignPlaybackReducerTest` 4,
`ObserveSignPlaybackUseCaseTest` 1, `SaveSessionProgressUseCaseTest` 3, `TrackPracticeUseCaseTest` 2,
`PracticeDomainModuleTest` 1, más las 16 de la fase 3). La primera pasada enseñó que `allPlayable` cuenta también las
categorías con menos de cuatro señas, porque «Todas» las practica igual (`LoadPracticePoolUseCase(All)`); la prueba
se ajustó, no el código.

## Fase 5 (2026-10-24)

`run.sh :feature:practice:logic:test` (la lógica de presentación sin Compose, con los dobles de `androidx.lifecycle`
del build auxiliar y el plugin de kotlinx.serialization): 37 pruebas en verde (`PracticeViewModelTest` 29,
`PracticeUiMappingTest` 5, `PracticeSavedStateTest` 3). La primera pasada enseñó que las opciones se publicaban después
de la orden al motor (RNF-001): el ViewModel publica ahora la pregunta antes de `play` (ajuste, no cambio de plan). La
fila «Todas» no lleva nombre en el estado: lo pone la pantalla desde `strings.xml`, para que el ViewModel no reciba
textos. Las pruebas del ViewModel cubren cada intent con lógica (P4).

## Fase 6 (2026-10-24)

Escrita sin compilar (`:feature:practice:presentation` es Android): `strings.xml`, `CategoryList`, `QuestionView` (con
`EnginePausedOverlay`), `SummaryView`, `PracticeDialogs`, `PracticeScreen` con cuatro vistas previas,
`PracticeSectionRoute` y `practiceModule`. `python tools/check_design_tokens.py` sin hallazgos y cada `R.string` y
`R.plurals` usado existe en `strings.xml` (comprobado con `comm`, sin recursos sobrantes). La pregunta usa la escena
neutra de panel: la tabla de familias por categoría vive en `:feature:catalog:presentation` y la práctica no puede
importarla (P2), como el chip de Guardado en la 008 (ajuste de la T27, anotado en el plan bajo D-07).

## Fase 7 (2026-10-24)

Escrita sin compilar (`:app` y `:core:designsystem` son Android): el icono `practice` (31 iconos; `MakiIconsTest`
actualizada), `PracticeRoute` y `MainSection.Practice` con `requiresFlag`, `MainScaffold` filtrando los ítems con la
configuración vigente, la ruta en `MainNavHost`, los dos módulos Koin en `MakiSimiApplication`, `KoinGraphTest` (+1,
y el puerto del progreso entre los que las instrumentadas sustituyen), `PortOverrides.progress`,
`PracticeTestSupport`, `PracticeDockTest` (3) y `MainActivityMockTest` con las cinco secciones. Hallazgo ajeno a la 009
corregido de paso: `app/build.gradle.kts` no declaraba `:feature:saved:domain` ni `:feature:saved:presentation`, que
`MakiSimiApplication` ya importaba desde la 008; sin ellos la app no compila. Las seis comprobaciones Python de la T36
terminan sin errores.

## Fase 8 (2026-10-24)

Escritas sin ejecutar (son instrumentadas): `PracticeFlowTest` (7: la sesión de Familia con su resumen y su progreso,
las opciones antes de que el avatar empiece, «Otra vez», «Despacio» con la velocidad del simulado, «Repetir», salir en
la pregunta 2 con confirmación y «Seguir»), `PracticeEngineStatesTest` (3), `PracticeRestoreTest` (2) y
`PracticeAccessibilityTest` (4). La opción correcta se reconoce por la palabra que el simulado publica en `playback`,
que en `PracticeFixtures` es también el id y la glosa de la seña.

## Fase 9 (2026-10-24)

Documentación: `docs/arquitectura.md` (filas de los dos módulos, el puerto, Koin, el apartado «La práctica» y la frase de
Ajustes corregida), `docs/diseno.md` (la píldora con cinco ítems y la bandera; el hueco del avatar en la pregunta; 31
iconos), `AGENTS.md` (Room en la versión 5), las notas «Revisada por la 009» en los planes de la 002, la 003 y la 012,
`docs/pendientes.md` («009») y `specs/decisiones-2026-10-24.md` («### 009»).

### T46 (2026-10-24)

```text
$ python .claude/skills/android-architecture/scripts/audit_modules.py .
31 módulos analizados: 0 errores, 1 avisos.
$ python .claude/skills/android-security/scripts/audit_security.py .
468 archivos analizados: 0 errores, 1 avisos.
$ python tools/check_versions.py
0 versiones fuera de gradle/libs.versions.toml.
$ python tools/check_design_tokens.py
Sin literales visuales ni formas escritas a mano fuera de core/designsystem.
$ python tools/check_remote_config.py
Configuración remota coherente: claves y valores por defecto iguales en Kotlin y XML.
$ python tools/check_forbidden_imports.py
Sin imports de Unity, android.util.Log ni android.speech fuera de su adaptador, ni de los iconos de Material, ni AudioRecord ni MediaRecorder.
$ python tools/check_licenses.py
check_licenses: los recursos legales tienen su formato y cada librería del catálogo, su entrada
$ python -m unittest discover -s tools/tests
OK
$ python .claude/skills/sdd-workflow/scripts/validate.py
12 funcionalidades revisadas: 0 errores, 0 avisos.
$ run.sh test  (build auxiliar sin AGP)
exit 0
```

## Lo que queda para la máquina de David, en orden

1. `./gradlew :core:database:compileDebugKotlin` y commitear `core/database/schemas/com.makisimi.core.database.MakiDatabase/5.json` (T06); si `MakiDatabaseMigrationTest` señala una diferencia con `MIGRATION_4_5`, copiar el `createSql` exportado.
2. `./gradlew test lint detekt`, `./gradlew :app:assembleMockDevDebug` y `python .claude/skills/android-architecture/scripts/audit_modules.py .`; corregir lo que no compile del código Android y Compose escrito a ciegas (`:core:database`, `:core:designsystem`, `:feature:practice:presentation`, `:app`). `./gradlew -p build-logic test` (T46).
3. `./gradlew :core:database:connectedDebugAndroidTest` (T07) y `./gradlew :core:database:testDebugUnitTest --tests "*RoomPracticeProgressRepositoryTest*"` (T08).
4. `./gradlew :app:testMockDevDebugUnitTest --tests "*KoinGraphTest*"` y `./gradlew :feature:practice:presentation:testDebugUnitTest` (T09, T20 a T25, T31).
5. `./gradlew :app:connectedMockDevDebugAndroidTest` en el moto g84 y en `maki_x86_64_api36`: `SettingsTestSupportTest`, `PracticeDockTest` (el 200 % también en `maki_x86_64_55in`), `MainActivityMockTest`, `FontScaleTest`, `PracticeFlowTest`, `PracticeEngineStatesTest`, `PracticeRestoreTest` y `PracticeAccessibilityTest` (T34, T35, T37 a T43).
6. Las vistas previas de `PracticeScreen` en Android Studio, con captura en `evidencia/` (T30).
7. La comprobación con el motor real, la bandera y el modo avión (T47), con capturas.
8. Marcar las tareas por fases y `git push origin develop`.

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

### T43 y T46: resumen

`PracticeFlowTest` 7, `PracticeEngineStatesTest` 3, `PracticeRestoreTest` 2 y `PracticeAccessibilityTest` 4 pasan en el
moto g84, con `PracticeDockTest` y `SettingsTestSupportTest`; la suite de la app, 494 de 496, y `:core:database`,
32 de 32 con la migración 4 → 5. Las comprobaciones de la T46 son las de la lista de arriba, todas sin errores.

## Comprobaciones con David en el moto g84 (2026-10-24)

### T30: las vistas previas de `PracticeScreen` en Android Studio

David sincronizó Android Studio. La sincronización pedía artefactos que la verificación de dependencias no conocía, y la
arreglaron tres commits: `23080018` admite los `-sources.jar`, los javadoc y el `src.zip` de Gradle (solo los lee el
IDE), `31cbda19` verifica los metadatos de Groovy 4.0.32 y `24a758fb` los de los módulos de Groovy que trae Gradle 9.6.0. Después, las cuatro vistas previas de
`PracticeScreen` (`PracticeCategoriesPreview`, `PracticeQuestionPreview`, `PracticeQuestionAnsweredPreview` y
`PracticeSummaryPreview`) se renderizan sin excepción en Claro, Fuente grande y Oscuro:
[t30-vistas-previas-android-studio.png](evidencia/t30-vistas-previas-android-studio.png). En la captura se difuminó la
foto del perfil de la cuenta de Android Studio.

Detalle estético: en «Oscuro» el fondo de la vista previa sale blanco, porque `@MakiPreviews` usa
`showBackground = true`. Pasa en todas las vistas previas del proyecto, nunca en la app (`docs/pendientes.md`).

### T47: el motor real, el modo avión y la bandera

Se usó `unityDevDebug` de las 13:07 (sobre `143a3303`) en el moto g84 (`ZT322JPN6C`, Android 15). David publicó
Remote Config desde la plantilla. `feature_practice` vale `false` por defecto, que es el valor de prod, y `true` con las
condiciones por `app.id` de dev y qa.

1. **Modo avión y valores por defecto.** Tras `adb shell pm clear com.makisimi.app.dev` y con el modo avión activado,
   la app arranca. La píldora tiene Traductor, Catálogo, Guardado y Ajustes, sin Práctica:
   [t47-1-avion-sin-practica-moto_g84.png](evidencia/t47-1-avion-sin-practica-moto_g84.png).
2. **La bandera en `true`.** Sin modo avión y tras dos arranques, Práctica aparece entre Guardado y Ajustes:
   [t47-2-con-practica-moto_g84.png](evidencia/t47-2-con-practica-moto_g84.png). David completó una sesión de Familia
   de 10 preguntas, con 4 aciertos de 10. «Despacio» se vio a media velocidad, y la seña siguiente, a la normal. El
   traductor sigue en «1×»: [t47-2-sesion-familia-moto_g84.mp4](evidencia/t47-2-sesion-familia-moto_g84.mp4). La
   grabación se recomprimió con H.264 (CRF 28), a la misma resolución y duración: pasa de 54 MB a 2,2 MB.
3. **La bandera devuelta a `false`.** David puso dev a `false` y publicó. Tras dos arranques, Práctica desaparece:
   [t47-3-bandera-false-sin-practica-moto_g84.png](evidencia/t47-3-bandera-false-sin-practica-moto_g84.png). Después
   David la volvió a poner en `true` en dev.

### Hallazgos para David

- La política («Estadísticas de uso») y el texto de Ajustes › Privacidad no nombran `practice_answered` ni
  `practice_finished` (A-13 de la spec; 008 A-14).
- En el S24 limpio (384 dp), con `feature_practice` activa y la letra al 200 %, la píldora tiene cinco ítems. El rótulo
  «Traductor» del ítem activo pasa de su línea, y los flotantes Pausar y Detener del traductor se solapan 45 px
  ([../010-primer-arranque/evidencia/t23-t32-suite-s24-limpio.txt](../010-primer-arranque/evidencia/t23-t32-suite-s24-limpio.txt),
  §6). Las pruebas fijan ahora la configuración por defecto (`d9ca5166`), así que no lo ven.

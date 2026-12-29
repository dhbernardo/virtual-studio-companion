# Evidencia 010: Primer arranque

## Cómo se implementó (2026-10-24)

Por petición de David, la 010 se implementa en la misma sesión en la nube que la 007, la 008 y la 009, sin SDK de
Android ni acceso al repositorio de Google (`dl.google.com`), así que ningún `./gradlew` del proyecto pudo ejecutarse.
Lo que sí se ejecutó: las pruebas JVM de los módulos Kotlin puro (`:core:common`, `:core:model`, `:core:testing`,
`:core:signavatar-mock`, `:feature:*:domain`) y la lógica de presentación sin Compose (contrato, ViewModel y textos,
con dobles de `androidx.lifecycle`) con el build auxiliar sin AGP, y las comprobaciones Python de `AGENTS.md`. Las
tareas cuyo «Hecho cuando» exige Gradle, un emulador o un teléfono quedan sin marcar, con una nota con el comando
pendiente; el código y las pruebas están escritos. La lista ordenada de lo que falta está al final.

## Fase 1

### T01: la entrada (2026-10-24)

- **La base de la 010:** `9223e410492bb98f8e8194c18e33189cfa31007e` (el cierre de la 009).
- **La 007, la 008 y la 009:** `status.py` las muestra en etapa «implementar» (1/42, 0/50 y 4/47), no «cerradas»:
  las tres están implementadas en código en esta rama, con todas sus tareas escritas, pero sus tareas no se marcan
  hasta que Gradle, el emulador y el teléfono las verifiquen en la máquina de David (`docs/pendientes.md`). Por
  decisión de David (2026-10-24, «implementa todo hasta la 010») la 010 las da por implementadas y sigue; la
  comprobación de cierre de las tres queda para su máquina, junto con la de esta.
- **La imagen en el traductor (A-07):** `git grep -qw "imageInputEnabled" -- feature/translate && echo OK` → `OK`
  (`CheckImageInputUseCase` de la 007 lee la bandera; la página «cómo se usa» puede nombrar «fotografía»).
- **Los nombres de plan §2** (salida vacía, ninguno falta):

```text
$ while read -r n; do git grep --untracked -qwF -e "$n" -- app core feature || echo "FALTA $n"; done < specs/010-primer-arranque/evidencia/t01-nombres.txt
$ python .claude/skills/sdd-workflow/scripts/validate.py --feature 010
1 funcionalidades revisadas: 0 errores, 0 avisos.
```

- **Las claves de DataStore** (`git grep -n "booleanPreferencesKey\|stringPreferencesKey\|intPreferencesKey" -- core/datastore/src/main`),
  todas en `DataStoreUserPreferencesRepository.kt`; la 007, la 008 y la 009 no añadieron ninguna (sus datos van en
  Room o en memoria):

| Clave | Quién la escribe | Cuenta para «heredada» (D-02) |
|-------|------------------|-------------------------------|
| `theme` | el usuario («Apariencia», 005) | sí |
| `analytics_consent` | el usuario («Privacidad», 005; la introducción, 010) | sí |
| `playback_speed` | el usuario (la velocidad del traductor, 002) | sí |
| `framing` | el usuario (el encuadre del traductor, 002) | sí |
| `avatar_header_expanded` | el usuario (plegar la cabecera del catálogo, 003) | sí |
| `avatar_id` | el usuario (la pantalla Avatar, 004); la vía la borra si el motor retira el avatar, pero solo si había uno guardado | sí |
| `scene_background` | el usuario (la pantalla Avatar, 004) | sí |
| `voice_auto_translate` | el usuario («Voz», 006) | sí |
| `idle_motion_enabled`, `idle_motion_intensity` | el usuario o la vía del motor sola, ante un rechazo al arrancar (004 D-03) | no |
| `brightness` | el usuario o la vía del motor sola (004 D-03) | no |
| `performance_mode` | el usuario o la vía del motor sola (004 D-03) | no |
| `onboarding_completed` | la introducción (010) | es la propia marca |

`USER_WRITTEN_KEYS` de la T04 son las ocho filas con «sí». Nada cambió respecto a plan §2, §3 y §5.

### T02 a T05 (2026-10-24)

`run.sh :core:model:test :core:testing:test` y después `run.sh test` (toda la suite JVM del build auxiliar): en verde,
con las dos pruebas nuevas de `FakesTest`. `python tools/check_design_tokens.py`, `python tools/check_forbidden_imports.py`,
`python .claude/skills/android-architecture/scripts/audit_modules.py .` (31 módulos, 0 errores) y
`validate.py --feature 010` sin errores. La T04 (`:core:datastore`, Android) queda escrita sin ejecutar: sus cinco
pruebas nuevas y la de `PreferenceCodecsTest` corren con `./gradlew :core:datastore:testDebugUnitTest` en la máquina de
David. T05 queda sin marcar: `./gradlew test lint detekt` no se puede ejecutar aquí.

## Fase 2 (2026-10-24)

`run.sh :feature:launch:domain:test`: en verde, con `ResolveStartupUseCaseTest` (9), `ResolveIntroductionInputsUseCaseTest`
(4) y `CompleteOnboardingUseCaseTest` (4). El build auxiliar gana `:feature:launch:logic` (la lógica de la puerta sin
Compose: `LaunchContract`, `LaunchViewModel` y, después, el paquete `onboarding/`, con los dobles de `androidx.lifecycle`):
`run.sh :feature:launch:logic:test` pasa `LaunchViewModelTest` (17 pruebas, dos nuevas y la de `holdsSplash` ampliada
con `Onboarding`). `LaunchContent` y `LaunchContentTest` («conLaIntroduccionPendienteElContenidoSeComponeConElFondoLeido»)
quedan escritos sin ejecutar (Compose). `check_design_tokens.py`, `check_forbidden_imports.py`, `audit_modules.py` y
`validate.py --feature 010` sin errores. La puerta devuelve `Onboarding`, pero nadie compone todavía la introducción:
`LaunchContent` compone el contenido igual y `MainScaffold` sigue arrancando en el traductor hasta la fase 5.
T06, T07 y T08 quedan sin marcar aunque se verificaron aquí: `validate.py` no admite tareas hechas en una fase con una
anterior incompleta (la T04 y la T05 esperan a Gradle); al marcarlas en la máquina de David, con la fase 1, se
marcan estas tres con su nota.

## Fase 3 (2026-10-24)

Escrita sin compilar (`:core:designsystem` es Compose): `MakiSizes.illustrationLarge` (200 dp), `MakiPageIndicator`,
`MakiIllustration` (tres dibujos con `Canvas` y los papeles del tema, `clearAndSetSemantics`), sus vistas previas, las
dos pruebas nuevas de `MakiComponentsTest` y las filas de `docs/diseno.md`. `python tools/check_design_tokens.py` sin
hallazgos (las coordenadas de los dibujos son fracciones de 0 a 1 dentro de `core/designsystem/`, con `MagicNumber`
suprimido en el archivo); `validate.py --feature 010` sin errores.

## Fase 4 (2026-10-24)

`run.sh :feature:launch:logic:test` (la lógica de la introducción sin Compose, más `OnboardingConsentChainTest` compilada
desde `app/src/test`): en verde, con `IntroductionTextsTest` (2), `OnboardingWordCountTest` (2), `OnboardingViewModelTest`
(14), `OnboardingConsentChainTest` (3) y `LaunchViewModelTest` (17). El rojo de la T15, con 61 palabras añadidas a la
página 3 antes de dejar los textos definitivos:

```text
OnboardingWordCountTest > ninguna página de la introducción supera las 60 palabras FAILED
    java.lang.AssertionError: páginas con más de 60 palabras: {page3=89}
```

Ajuste de D-08 (anotado en el plan): `IntroductionTexts.howToUseTitle(inputs)` devuelve un `HowToUseTitle` puro y
`howToUseTitleRes` lo traduce al recurso en `OnboardingPageContent.kt`, para que la regla se pruebe sin `R`.
`OnboardingScreen`, `OnboardingPageContent` y `OnboardingRoute` quedan escritos sin compilar; cada `R.string` usado
existe en `strings.xml` y ninguno sobra (`comm`). `check_design_tokens.py` y `check_forbidden_imports.py` sin
hallazgos; `validate.py --feature 010` sin errores. Nadie navega todavía a la introducción.

## Fase 5 (2026-10-24)

Escrita sin compilar (`:app`, `:feature:settings:presentation` y las instrumentadas son Android): `FirstRunRoute` e
`IntroductionRoute`, `MainNavHost(startDestination)`, `finishOnboarding()`, `MainScaffold(firstRun)` con la píldora
oculta en los dos destinos, `MainActivity` leyendo la puerta, la fila «Ver introducción» en «Acerca de» con su efecto y
su prueba de ViewModel, `OnboardingTestSupport` (`FirstRunRule`, `markOnboardingCompleted`, `onboardingPending()`),
`resetSettings()` y `launchApp` escribiendo la marca, `FirstRunRule` en 15 clases, `OnboardingTest` (19 casos), la
prueba nueva de `AboutTest` y la de `FontScaleTest`. Verificado aquí:

```text
$ for f in $(grep -ln "MainActivity" app/src/androidTest/kotlin/com/makisimi/app/*Test.kt); do grep -q "FirstRunRule\|launchApp\|resetSettings" "$f" || echo "SIN MARCA $f"; done
$ python scripts/export_privacy_policy.py
export_privacy_policy: el correo de prod es un marcador (contacto@example.com): da makisimi.prod.contactEmail en gradle.properties o con --contact
$ echo $?
2
$ python tools/check_licenses.py
check_licenses: los recursos legales tienen su formato y cada librería del catálogo, su entrada
$ python -m unittest discover -s tools/tests -p "test_export_privacy_policy.py"
OK
```

El bucle no imprime nada; el script reescribió `app/src/androidTest/assets/legal/privacy_policy.txt` (con «si ya
viste la introducción») antes de parar por el correo marcador; `docs/privacidad` no existe y no cambia. Las fechas de
la política siguen en `2026-10-24`: la 007 las puso ese mismo día. Dos ajustes anotados en el plan: el destino raíz se
llama `FirstRunRoute` (D-03) y `howToUseTitle` devuelve un enum puro (D-08).

**Riesgo anotado (D-10):** las clases que lanzan la Activity con `createAndroidComposeRule` y llaman a `resetSettings()`
en `@Before` escriben la marca después de lanzar; en el primer arranque de un emulador limpio la primera de ellas podría
ver la introducción si la puerta lee DataStore antes que la escritura. `AboutTest`, la primera por orden alfabético,
pasa por `launchApp`, que escribe antes de lanzar, así que la marca ya está cuando llegan las demás. Si la T23 lo ve
fallar en `maki_x86_64_55in`, la salida es `FirstRunRule` también en esas clases.

## Fase 6 (2026-10-24)

`docs/arquitectura.md`, `docs/firebase.md`, `docs/diseno.md` y `AGENTS.md` (71 líneas) describen la introducción;
`docs/pendientes.md` gana la sección «010». Las comprobaciones Python de `AGENTS.md`, `run.sh test` y `validate.py`
en verde (salida más abajo). Las siete comprobaciones manuales de plan §9 (T33) y las instrumentadas (T23, T30, T32,
T34) necesitan el moto g84 y los emuladores.

## Lo que queda para la máquina de David, en orden

1. `./gradlew test lint detekt` y `./gradlew :app:assembleMockDevDebug`; corregir lo que no compile (DataStore, Compose
   y `:app` nunca compilaron aquí) y `python .claude/skills/android-architecture/scripts/audit_modules.py .`.
2. `./gradlew :core:datastore:testDebugUnitTest` (T04), `:feature:launch:domain:test` (T06 a T08),
   `:feature:launch:presentation:testDebugUnitTest` (T09, T14 a T17), `:feature:settings:presentation:testDebugUnitTest --tests "*AboutViewModelTest*"` (T26)
   y `:app:testMockDevDebugUnitTest --tests "*KoinGraphTest*" --tests "*OnboardingConsentChainTest*"` (T09, T19, T20).
3. `./gradlew :feature:launch:presentation:lintDebug` (T14) y las vistas previas de `OnboardingScreen` en Android Studio.
4. En el moto g84: `LaunchContentTest` (T09), `MakiComponentsTest` (T11 a T13), `OnboardingTest` (T24, T25, T28, T29),
   `AboutTest` (T28), `FontScaleTest` (T29), `LegalDocumentTest` (T27) y después `./gradlew :app:connectedMockDevDebugAndroidTest`
   entera (T30, T34).
5. En `maki_x86_64_55in` recién creado (`adb shell pm clear com.makisimi.app.dev`): `./gradlew :app:connectedMockDevDebugAndroidTest`
   (T23, T32).
6. Las siete comprobaciones manuales de plan §9 en el moto g84 (T33): instalación limpia, actualización desde la versión
   anterior con «Oscuro» elegido, modo avión, letra al 200 % y TalkBack, el cronómetro (< 30 s), DebugView con
   `unityDevDebug` sin «Logging event» hasta «Aceptar», y las capturas claras y oscuras de las cuatro páginas (T22, T30).
7. Marcar las tareas por fases (T01 a T34) y `git push origin develop`.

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

### Lo que pasó en el moto g84

`OnboardingTest`, `AboutTest`, `LaunchContentTest`, `LegalDocumentTest` y `MakiComponentsTest` en verde dentro de la
suite; `FontScaleTest` también, con «laIntroduccionSeLeeEnteraAl200PorCiento» corregida en la prueba (el pager guardado
seguía en la página anterior y el texto de la analítica se desplaza solo, encima de los botones).

## T23 y T32: la suite en `maki_x86_64_55in` recién borrado (2026-10-24, sin cerrar)

La ejecutó el agente por delegación de David. El emulador tiene Android 16 (API 36) y una pantalla de 1080 × 2160 a
440 ppp. Se arrancó con `emulator -avd maki_x86_64_55in -wipe-data -no-snapshot-load` y se esperaron 2 minutos tras
`sys.boot_completed=1`. Después se instaló `mockDevDebug`, se ejecutó `adb shell pm clear com.makisimi.app.dev` y, por
último, `ANDROID_SERIAL=emulator-5554 ./gradlew :app:connectedMockDevDebugAndroidTest`. Tal como queda tras borrarlo,
el emulador trae `font_scale` 1.0 y `show_ime_with_hard_keyboard` 0.

- **Primera pasada, sobre `b94cdb30` con el arreglo de `:core:ocr`.** El emulador se cayó a los 38 minutos, tras 263 de
  497 pruebas. El registro dice `Failed to bind to texture: invalid color buffer` y `cmd: Can't find service: package`.
  Hasta ahí fallaron 3 pruebas: `DockKeyboardTest`, por `ComposeNotIdleException`; `MakiComponentsTest#dashedDibujaUnBordeDiscontinuo`,
  con «huecos: 0»; y `MakiShadowsTest`, en el momento de la caída.
- **Segunda pasada, sobre `84bcf43e`.** Se borró otra vez y se arrancó con `-gpu swiftshader_indirect`, que tardó 385 s.
  De 498 pruebas pasan 491, 6 fallan y 1 se salta por su `assume` (`VoicePermissionManualTest`, manual):
  [instrumentadas-maki_x86_64_55in.xml](evidencia/instrumentadas-maki_x86_64_55in.xml). Pasan todas las de la marca de
  la introducción, entre ellas `OnboardingTest`, `FontScaleTest` (23 de 23), `MakiComponentsTest`, `MakiShadowsTest` y
  `MakiDockTest`. Ninguna clase muestra la introducción por error, así que D-10 se cumple.
- **Las 6 que fallan necesitan el teclado en pantalla.** Son `AppNoticeHostTest`, `CatalogEngineStatesTest` y
  `CatalogFlowTest` (una cada una), dos de `DockKeyboardTest` y una de `StageErrorPopupTest`. Las seis esperan a que se
  abra el teclado y se agotan. En una captura tomada durante la prueba, Gboard (`15.9.1…-preload-x86_64`, sin
  actualizar) solo muestra su barra flotante de teclado físico. Siguieron fallando solas, también tras
  `settings put secure show_ime_with_hard_keyboard 1` (el requisito de los AVD, plan de la 012), tras `ime reset` y
  tras un arranque en frío sin borrar. Al volver a ejecutarlas después de ese arranque, el emulador mostró «System UI
  isn't responding». Es la segunda caída, así que se dejó de usar. En la primera pasada, cinco de esas seis habían
  pasado en el mismo emulador, y en el S24 pasan todas. No se cambió código.

Las T23 y T32 siguen abiertas: piden la suite entera en verde en este emulador.

## T23 y T32: la suite en el S24 limpio (2026-10-24)

Por decisión de David (2026-10-24), el S24 Ultra (`RFCXB0V6W0M`, Android 16, 384 dp de ancho) en estado limpio
sustituye a `maki_x86_64_55in` recién creado, que se cayó dos veces. Para dejarlo limpio se desinstalaron la app y su
paquete de prueba, que borra los datos igual que `pm clear`, se instalaron los dos con `adb install -r -t` y se
ejecutó una sola vez `am instrument -w -r`, sobre `0aee5183`. La salida y el detalle por clases están en
[t23-t32-suite-s24-limpio.txt](evidencia/t23-t32-suite-s24-limpio.txt).

- **El bucle de la T23** no imprime nada en las 33 clases de `app/src/androidTest` que nombran `MainActivity`.
- **La pasada única** tardó 897,7 s y dio 500 pruebas: 493 pasan, 6 fallan y 1 se salta por su `assume`
  (`VoicePermissionManualTest`, manual). Ninguna prueba vio la introducción por error, así que D-10 se cumple.
- **Los 6 fallos** son 5 de `FontScaleTest` y 1 de `MainActivityMockTest`, y fallan también solos. Las dos clases
  leían el Remote Config real, y tras la instalación limpia el teléfono descargó la plantilla de desarrollo, con
  `feature_practice=true`. Con Práctica, la píldora tiene cinco ítems, y las pruebas estaban escritas para cuatro. El
  arreglo es solo de las pruebas: `d9ca5166` añade `AppConfigRule`, que carga `AppConfig.DEFAULTS`. Con él, las dos
  clases pasan 33 de 33, y el total queda en **499 de 500, con 0 fallos y 1 saltada**.

Lo que vieron esas pruebas con cinco ítems al 200 % («Traductor» pasa de su línea, y Pausar y Detener se solapan
45 px) queda como hallazgo de la 009 (su `evidencia.md` y `docs/pendientes.md`).

## Comprobaciones con David en el moto g84 (2026-10-24)

David las hizo a mano en el moto g84 (`ZT322JPN6C`, Android 15) entre las 12:30 y las 13:40. Se usaron dos
compilaciones: `mockDevDebug` de las 11:49 (sobre `b94cdb30`) para la instalación limpia y el cronómetro, y
`unityDevDebug` de las 13:07 (sobre `143a3303`) para TalkBack, la letra al 200 %, la analítica y la actualización.

### T10: abrir la app con las preferencias de siempre

En el moto, la app abrió la introducción y no el traductor: las suites instrumentadas la habían reinstalado, así que
no quedaban las preferencias de siempre. Cubre ese caso del usuario que ya existía la actualización desde la versión
anterior de la T33: sin introducción, con «Oscuro» y con «Privacidad» como estaban.

### T22 y T33 (1): la instalación limpia

Tras la reinstalación de las pruebas, la introducción sale sin píldora. David tocó «Saltar» y «Aceptar» y llegó al
traductor, con el avatar en reposo y la píldora de cuatro ítems. Cerró la app y la abrió otra vez, y salió el
traductor, sin la introducción:
[t22-t33-instalacion-limpia-moto_g84.mp4](evidencia/t22-t33-instalacion-limpia-moto_g84.mp4) y
[t22-traductor-tras-aceptar-moto_g84.png](evidencia/t22-traductor-tras-aceptar-moto_g84.png).

### T33: las siete comprobaciones de plan §9

| # | Comprobación | Resultado |
|---|---|---|
| 1 | Instalación limpia | La introducción sale, «Aceptar» abre el traductor y al cerrar y abrir no vuelve (arriba). |
| 2 | Actualización desde la versión anterior | Se desinstaló la app y se instaló `mockDevDebug` de `918aa945`, anterior a la 007, compilado en un worktree. David eligió «Oscuro». Después se instaló encima la `unityDevDebug` actual. No sale la introducción, el tema Oscuro se conserva y «Compartir estadísticas de uso» sigue desactivado: [t33-actualizacion-oscuro-moto_g84.png](evidencia/t33-actualizacion-oscuro-moto_g84.png). |
| 3 | Modo avión en la instalación limpia (P9) | En la 009 T47 (1), con `unityDevDebug`, `pm clear` y el modo avión, la app arranca y llega al traductor. Tras `pm clear` solo se llega a él a través de la introducción. La sesión no anotó la introducción aparte. |
| 4 | Letra al 200 % y TalkBack | Con `unityDevDebug`, `pm clear`, `font_scale` 2.0 y TalkBack activado por `adb` (los dos restaurados después), ningún texto se corta. «Siguiente» y «Saltar» se anuncian por su nombre. En las páginas, TalkBack dice «1 de 4 elementos», el recuento del carrusel con la página de la analítica, y no «Página 1 de 3» del indicador: hallazgo, A-18. Grabación: [t33-talkback-200-moto_g84.mp4](evidencia/t33-talkback-200-moto_g84.mp4), que empieza con el tutorial de TalkBack del sistema. |
| 5 | El cronómetro | De la primera página al traductor, 10 s con «Saltar» y «Aceptar», por debajo de 30 s (RF-008). |
| 6 | La analítica antes de decidir | Con `debug.firebase.analytics.app` y `log.tag.FA VERBOSE`, el registro `FA` muestra 0 «Logging event» antes de «Aceptar», con «Setting app measurement enabled (FE): false». Tras «Aceptar» aparecen `first_open` y `session_start` (RF-005). |
| 7 | Las capturas claras y oscuras | Más abajo (T30). |

### T30: las capturas de las cuatro páginas

Se tomaron con `adb`, avanzando con «Siguiente», tras `pm clear`, con `mockDevDebug`. Para el oscuro se usó
`cmd uimode night yes`, que después volvió a `no`.

| Página | Claro | Oscuro |
|---|---|---|
| 1, «Hola, soy Maki Simi» | [t30-pagina1-claro-moto_g84.png](evidencia/t30-pagina1-claro-moto_g84.png) | [t30-pagina1-oscuro-moto_g84.png](evidencia/t30-pagina1-oscuro-moto_g84.png) |
| 2, «Escribe, dicta o fotografía» | [t30-pagina2-claro-moto_g84.png](evidencia/t30-pagina2-claro-moto_g84.png) | [t30-pagina2-oscuro-moto_g84.png](evidencia/t30-pagina2-oscuro-moto_g84.png) |
| 3, «Señas pendientes de validar» | [t30-pagina3-claro-moto_g84.png](evidencia/t30-pagina3-claro-moto_g84.png) | [t30-pagina3-oscuro-moto_g84.png](evidencia/t30-pagina3-oscuro-moto_g84.png) |
| 4, «¿Compartir estadísticas de uso?» | [t30-pagina4-claro-moto_g84.png](evidencia/t30-pagina4-claro-moto_g84.png) | [t30-pagina4-oscuro-moto_g84.png](evidencia/t30-pagina4-oscuro-moto_g84.png) |

Detalle de diseño: las páginas 3 y 4 usan la misma ilustración, la mano con la interrogación (A-19). Desde la T36,
la página 4 tiene la suya (A-22, más abajo).

### T30 y T34: la suite y las comprobaciones

- `./gradlew test lint detekt :app:assembleMockDevDebug :app:assembleUnityDevDebug`: `BUILD SUCCESSFUL` sobre
  `222714c5`.
- `check_versions.py`, `check_design_tokens.py`, `check_forbidden_imports.py`, `check_remote_config.py` y
  `check_licenses.py` terminan con 0. `audit_modules.py` da 0 errores y `audit_security.py`, 0 errores, con el aviso
  SEC004 de siempre. `validate.py` termina sin errores.
- La suite de la app pasó en el moto g84, 494 de 496 con dos saltadas por su `assume` («Pasada en la máquina de
  David»). En el S24 limpio da 499 de 500 con el arreglo de prueba (arriba).

## Fase 8: las decisiones de David del 2026-10-24

### T35: TalkBack y el carrusel (A-21)

En el moto g84, con `mockDevDebug`, `pm clear`, TalkBack activado por `adb` y «Mostrar respuesta hablada» en sus
ajustes (los dos restaurados después). Al abrir la introducción, TalkBack enfoca el título:

| Antes | Después |
|---|---|
| «Hola, soy Maki Simi. Encabezado. En un carrusel horizontal»: [a21-talkback-antes-moto_g84.png](evidencia/a21-talkback-antes-moto_g84.png) | «Hola, soy Maki Simi. Encabezado»: [a21-talkback-despues-moto_g84.png](evidencia/a21-talkback-despues-moto_g84.png) |

Antes del cambio, el árbol de accesibilidad de Android tenía `CollectionInfo(1, 3)` en el nodo del pager, el único con
información de colección. Después no queda ninguna, y lo comprueba
«elCarruselNoSeAnunciaComoListaYSoloElIndicadorDaLaPagina». `input tap` y los atajos de teclado no mueven el foco de
TalkBack, así que el recorrido elemento a elemento no se repitió a mano: lo cubre esa prueba, que lee el mismo árbol que
TalkBack.

### T36: la ilustración de la página 4 (A-22)

Tras `pm clear`, con `mockDevDebug`, tres toques en «Siguiente» con `uiautomator`; para el oscuro,
`cmd uimode night yes`, que después volvió a `no`.

| Página | Claro | Oscuro |
|---|---|---|
| 4, «¿Compartir estadísticas de uso?» | [a22-pagina4-claro-moto_g84.png](evidencia/a22-pagina4-claro-moto_g84.png) | [a22-pagina4-oscuro-moto_g84.png](evidencia/a22-pagina4-oscuro-moto_g84.png) |

### La suite de lo que cambió

`am instrument` en el moto g84 con `OnboardingTest`, `FontScaleTest` y `MakiComponentsTest`: 100 de 100 en 169 s.

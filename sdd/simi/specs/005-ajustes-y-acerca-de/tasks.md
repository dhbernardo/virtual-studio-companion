# Tareas 005: Ajustes y acerca de

> **Estado:** Aprobado
> **Aprobado:** 2026-10-22, por delegación de David, con su aprobación del 2026-10-24, con la versión 2.
> **Plan:** [plan.md](plan.md) · **Especificación:** [spec.md](spec.md)
> **Versión 2 (2026-10-22):** pasa la auditoría del desglose del mismo día (orden y cobertura de las pruebas, tamaño y condiciones comprobables, y método de la evidencia y de la certificación): 36 hallazgos, 16 mayores y 20 menores, varios repetidos entre enfoques y ninguno bloqueante, todos resueltos en esta versión. Cambia sobre todo:
> - Desglosar antes de certificar la 004 y antes del commit `docs(specs)` de la spec y del plan se decidió por delegación de David, con su aprobación del 2026-10-24: la T01 hace de puerta, busca también `LaunchContent`, `AvatarSettingsTest`, `AvatarTestSupport` y `holdWrites`, y si algo cambió el ajuste pasa la puerta 2 antes de la T02. La entrada pide el árbol limpio y apunta la base de la 005.
> - Ajustes se construye como la pantalla Avatar de la 004. La fase 8 trae el esqueleto con las dos tarjetas que ya tenía el marcador, la Route, la sustitución del marcador, el apoyo de las pruebas y la navegación. La fase 9 añade «Apariencia», «Privacidad» y el aviso, cada uno con su instrumentada escrita antes. Las barras del sistema, el reinicio de las clases existentes y el identificador de la instalación van aparte, en la fase 10. Lo mismo vale para «Ver la versión publicada» (T78, con su diálogo en la T79) y para las filas de «Acerca de», que llevan su anuncio en su propia tarea.
> - `:app` depende de `:feature:settings:presentation` desde la T40, que la usa, y las fases 4 y 7 cierran también con la instrumentada. Cada dependencia de un constructor y cada callback de una Route entran en la tarea que los usa, porque detekt no deja pasar un parámetro sin usar.
> - Entran las pruebas que faltaban: el contenido que ve `LaunchContentTest`, la restauración del grafo de `SettingsTestSupport`, un `SecurityException` del lanzador, el tema observado, compartir en el ViewModel, los efectos de navegación de «Acerca de», del documento y de «Licencias», el aviso y el diálogo que cambian de tema sin cerrarse, copiar el enlace sin tienda ni navegador, el doble toque en una licencia y la guardia de prod con un solo valor real. La contaminación entre clases se prueba en una sola instalación.
> - Las caracterizaciones que quedan dejan en la evidencia de su fase la salida de la ejecución en rojo. Las condiciones que no tenían comando ganan su búsqueda o su prueba, y los textos que la spec cita se comprueban tal cual.
> - Los avisos `NOTICE` tienen su propia referencia y el texto de Apache 2.0 va entero, con su APPENDIX (T66). La revisión de las transitivas usa un guion y se parte en extracción y clasificación (T64 y T127). La política se escribe en bloques de dos o tres apartados, y su apartado de permisos dice qué permisos de más nombra (T69).
> - Las tareas grandes se parten con números nuevos (T120 a T141), sin renumerar, y las fases pasan de 19 a 22. La certificación comprueba al empezar el módulo de Unity y `google-services.json`, fija con un guion el método de la analítica y cubre RF-016 sin navegador y los dos avisos de copia en Android 8.0.
> - Las notas que la auditoría pedía en el plan (cabecera, §3, §4, §8, §9 y D-04) las escriben las tareas que hacen el cambio, en su mismo commit (T01, T40, T65, T66 y T87), porque esta revisión solo toca `tasks.md`. Lo que tocaba a la 006, la 007 y la 010, cuyos planes siguen en borrador, va a `docs/firebase.md` y `docs/arquitectura.md` (T104 y T106).
>
> **Versión 1 (2026-10-22):** primer desglose, sobre el plan aprobado (versión 3). Las decisiones propias del desglose se toman por delegación de David y cuentan con su aprobación del 2026-10-24: el orden de las fases de los textos legales (los textos y la revisión de las dependencias transitivas antes que la pantalla de documento), que cada fila o enlace llegue con su destino, los nombres de prueba marcados «(nueva)», que el exportador escriba la referencia de la política antes de comprobar el correo (T102) y que la lista de las dependencias transitivas quede también en `evidencia.md` (T64).

Convenciones de este desglose: los comandos se ejecutan desde la raíz del repositorio, en Git Bash; `./gradlew` es `.\gradlew` en PowerShell. Paquete base `com.makisimi`. Abreviaturas de rutas: `…/model/` es `core/model/src/main/kotlin/com/makisimi/core/model/` y `…/model-test/`, `core/model/src/test/kotlin/com/makisimi/core/model/`; `…/testing/` y `…/testing-test/`, lo mismo bajo `core/testing/` con el paquete `com.makisimi.core.testing`; `…/designsystem/`, `core/designsystem/src/main/kotlin/com/makisimi/core/designsystem/`; `…/launch/` y `…/launch-test/`, `feature/launch/presentation/src/main/kotlin/com/makisimi/feature/launch/presentation/` y su `src/test/...`; `…/settings-domain/` y `…/settings-domain-test/`, `feature/settings/domain/src/main/kotlin/com/makisimi/feature/settings/domain/` y su `src/test/...`; `…/settings-ui/` y `…/settings-ui-test/`, lo mismo bajo `feature/settings/presentation/` con el paquete `com.makisimi.feature.settings.presentation`; `…/settings-res/`, `feature/settings/presentation/src/main/res/values/`; `…/app/`, `app/src/main/kotlin/com/makisimi/app/`; `…/app-test/`, `app/src/test/kotlin/com/makisimi/app/`; `…/androidTest/`, `app/src/androidTest/kotlin/com/makisimi/app/`; `…/buildlogic/`, `build-logic/convention/src/main/kotlin/com/makisimi/buildlogic/`.

Cada tarea que añade comportamiento escribe primero su prueba y la ve fallar por el motivo esperado antes de escribir el código (`06-implement.md`). Los nombres de las pruebas son los de la trazabilidad del plan (§4 y §9): en JVM, en español entre comillas invertidas; en las instrumentadas, la frase en camelCase; en Python, en snake_case. Los que el plan no fija los fija la tarea y van marcados «(nueva)». Una prueba que no puede fallar en la fase roja, porque el comportamiento lo dejó una tarea anterior, va marcada «de regresión» o «de caracterización», y la tarea dice cómo se enseña su rojo: quitando un momento lo que la hace pasar, cambio que se deshace antes de terminar. La salida real de esa ejecución en rojo (la prueba y su mensaje de fallo) va en la tabla de evidencia de la fase. Los esqueletos de pantalla (T43, T59, T73 y T91) se componen sin prueba propia: la escribe antes, y la ve fallar, la tarea que los conecta (T123, T61, T75 y T92). Los filtros de una clase JVM van con `--tests` (`test` en los módulos JVM, `testDebugUnitTest` en las librerías Android, `testMockDevDebugUnitTest` en `:app` y `-p build-logic :convention:test` en los plugins); los de Python, con `python -m unittest discover -s tools/tests -p "<archivo>"`; los de una instrumentada, con `-Pandroid.testInstrumentationRunnerArguments.class=com.makisimi.app.<Clase>`, una clase por invocación, salvo donde la tarea da varias separadas por comas: entonces corren en ese orden en una sola instalación.

Las instrumentadas corren con el flavor `mock`. Un AVD arrancado solo tiene el serial `emulator-5554`, así que se arrancan de uno en uno:

- moto g84 (API 35, navegación de tres botones): `ANDROID_SERIAL=ZT322JPN6C ./gradlew :app:connectedMockDevDebugAndroidTest`;
- `maki_x86_64_api36` (gestos): primero `adb -s emulator-5554 shell settings put secure show_ime_with_hard_keyboard 1` y después `ANDROID_SERIAL=emulator-5554 ./gradlew :app:connectedMockDevDebugAndroidTest`;
- `maki_x86_64_55in` (letra grande): `ANDROID_SERIAL=emulator-5554 ./gradlew :app:connectedMockDevDebugAndroidTest -Pandroid.testInstrumentationRunnerArguments.class=com.makisimi.app.FontScaleTest`;
- `maki_x86_64_api26` (Android 8.0, `google_apis`, sin Play Store, tres botones, sin modo oscuro del sistema): `ANDROID_SERIAL=emulator-5554 ./gradlew :app:connectedMockDevDebugAndroidTest -Pandroid.testInstrumentationRunnerArguments.class=com.makisimi.app.<Clase>`, una vez con `SystemThemeTest`, otra con `AboutTest` y otra con `LegalDocumentTest` (plan §9).
- Desde el 2026-10-23, a petición de David, el Samsung S24 Ultra (`RFCXB0V6W0M`, SM-S928B, Android 16, API 36, navegación por gestos, 1080 × 2340 a 450 ppp) sustituye a `maki_x86_64_api36`: donde una tarea dice `maki_x86_64_api36`, o su parte de «los dos dispositivos», vale el S24 con `ANDROID_SERIAL=RFCXB0V6W0M` (`show_ime_with_hard_keyboard` ya vale 1 en él).

«La suite instrumentada en el moto g84» es el primer comando; «en los dos dispositivos», el primero y el segundo; «y en el de letra grande», además el tercero; «y en Android 8.0», además el cuarto con sus clases. Una clase sola añade su filtro al comando de su dispositivo. Las clases nuevas de la app lanzan la Activity con `SettingsTestSupport.launchApp(overrides)` después de `resetSettings()`; todas las que tocan el tema, el consentimiento o el modo simulado del teléfono llaman a `resetSettings()` en `@Before` y en `@After`, y las que copian usan `ClipboardGuard` (plan D-20). Las que simulan el teléfono en claro o en oscuro lo hacen con `setApplicationNightMode`, desde la API 31; por debajo se saltan con `assumeTrue` y su motivo, nunca en silencio, salvo en `maki_x86_64_api26`, que es claro sin simular nada. Las comprobaciones con el motor real usan `unityDevDebug` en el moto g84 (necesita `core/unity/unityLibrary`; `docs/unity.md`). La compilación minimizada es `mockDevRelease`, firmada con la clave de depuración porque la variante release no declara firma (`apksigner sign --ks ~/.android/debug.keystore --ks-pass pass:android --ks-key-alias androiddebugkey --out <apk-firmado> <apk-sin-firmar>`) e instalada con `adb install -r`. Su evidencia, con los scripts que la sacan, queda en `specs/005-ajustes-y-acerca-de/evidencia.md` y `specs/005-ajustes-y-acerca-de/evidencia/`; en Git Bash, los comandos de `adb` con rutas del dispositivo llevan `MSYS_NO_PATHCONV=1`. El id de la app en dev es `com.makisimi.app.dev`. «La base de la 005» es el commit `docs(specs)` de la condición de entrada, cuyo hash apunta la T01 en `evidencia.md`; «la base de una fase», el commit anterior a su primera tarea, que anota la evidencia de la fase.

Toda tarea termina además, como pide AGENTS.md, con `./gradlew test lint detekt`, `python tools/check_design_tokens.py` y `python .claude/skills/sdd-workflow/scripts/validate.py --feature 005` sin errores; la que toca módulos o dependencias, también con `python .claude/skills/android-architecture/scripts/audit_modules.py .`, y la que toca el manifiesto, con `python .claude/skills/android-security/scripts/audit_security.py .`. La regla es de AGENTS.md y esta revisión no la cambia: mientras se trabaja basta con las pruebas del módulo, y la suite completa se ejecuta una vez al terminar la tarea. Como detekt corre con `warningsAsErrors` y `maxIssues: 0`, cada dependencia de un constructor y cada parámetro de una función entran en la tarea que los usa por primera vez. Se exceptúan, mientras dura su cambio local sin commit, las tareas de evidencia cuyo cambio rompe a propósito alguna prueba (apps desactivadas, modo avión, consentimiento concedido): la suite la ejecuta, con esos cambios revertidos, la tarea que cierra la fase. Las pruebas JVM que rompe una tarea las arregla esa misma tarea; las de cierre solo ajustan, en las instrumentadas existentes, esperas y estados de partida que exige un cambio de contrato hecho en la fase (un `LaunchUiState` construido a mano, por ejemplo), nunca aserciones. Las tareas de preparación y de cierre citan la decisión (`D-NN`), la aclaración (`A-NN`) o el principio (`PN`) que las motiva. Sin disposiciones apaisadas (constitución §2).

**Condición de entrada:** antes de la T01, `python .claude/skills/sdd-workflow/scripts/status.py --feature 004` y `python .claude/skills/sdd-workflow/scripts/status.py --feature 012` muestran las dos «Etapa : cerrada (7/7)»; el commit `docs(specs)` que lleva la spec enmendada, el plan aprobado y estas tareas de la 005 está hecho (plan, cabecera, H-81) y `git status --short` sobre `develop` no muestra nada; y sobre `develop` `./gradlew test lint detekt` y la suite instrumentada en el moto g84 terminan en verde (`06-implement.md`). Estas tareas se desglosaron el 2026-10-22 con la 004 en «implementar (5/7)», con 0 de 123 tareas, la 012 en certificación y la spec y el plan de la 005 sin commit. El plan pedía desglosar después de certificar la 004 (cabecera y §8). Desglosar antes, con la T01 como puerta, se decidió por delegación de David, con su aprobación del 2026-10-24, y la T01 lo anota en el plan. La 005 parte de lo que deja la 004; los números de tarea que siguen son los de la versión 2 de sus tareas, y la T01 comprueba los nombres, no los números: el grafo `SettingsGraph` con `SettingsRoute` y `AvatarRoute` (004 T60), la fila «Avatar» del marcador con `MainTestTags.AVATAR_ENTRY`, `AvatarTestSupport.openAvatar()` y `AvatarSettingsTest` (T61), `MakiSwitchRow` (T46), `MakiNavigationRow` sin `onClickLabel` y `MakiConfirmDialog` (T48), `SettingChange` (T07), `failWrites` y `holdWrites` (T05), y `holdsSplash`, `LaunchContent` y `LaunchContentTest` (T68).

**Orden (plan §3, «Bloques»):** las fases 1 a 3 son el bloque 1 (modelo, puerto y adaptador del lanzador, escrituras con resultado, evento del tema, arranque, manifiesto y valores por entorno; nada cambia para el usuario); la 4 y la 5, el bloque 2 (dominio); la 6, el bloque 3 (sistema de diseño); de la 7 a la 17, el bloque 4 (pantallas, navegación, tema del sistema y pruebas de la app); de la 18 a la 22, el bloque 5 (scripts, documentos y certificación). Dentro del bloque 4 manda la prioridad. Primero va Ajustes (HU-01, HU-02 y HU-08, P1; fases 7 a 10) y después «Acerca de» con sus versiones (HU-03, P1; fase 11). Siguen la política (HU-04, P2; fases 13 y 14), las acciones que abren otra app (HU-05, P2, y HU-06, P3; fases 15 y 16) y «Licencias» (HU-07, P3; fase 17). Los textos legales, también los de las licencias, van en las fases 12 y 13, antes que la pantalla de documento, por dos motivos: esa pantalla es una sola para la política y las dos licencias, y la revisión de las dependencias transitivas (T64 y T127) puede parar la funcionalidad ante una licencia no prevista (A-21), así que conviene saberlo antes de construir encima.

**Cada control llega con su destino.** Una tarjeta, una fila, un enlace o una pulsación de Ajustes, de «Acerca de» y de los documentos se compone en la tarea que la conecta con su pantalla o su acción, con su prueba escrita antes, así que ninguna fase deja un control que no hace nada. En Ajustes, la fila «Avatar» llega con la sustitución del marcador (T123), los chips del tema en la T44, el interruptor en la T51 y el aviso de no guardar en la T52; la tarjeta «Acerca de» se vuelve pulsable en la T61, y la explicación de A-15 con el enlace «Política de privacidad» de «Privacidad» llegan en la T75. En los documentos, «Ver la versión publicada» llega en la T78, con su diálogo de copiar en la T79, en la misma fase. Las filas de «Acerca de» llegan en la T76 (la política), la T84 (el correo), la T133 (valorar), la T85 (compartir) y la T92 («Licencias»); las de «Licencias», en la T93, dentro de la misma fase. Cada callback de una Route entra en la tarea que lo usa.

**Fuera de estas tareas.** La corrección de `MainActivity.openStore` (plan D-15) es de la 001 y no tiene tarea aquí: se hace en su propio commit `fix(app)` contra la spec de la 001 cuando la fase 3 deja el lanzador, y no bloquea ninguna fase de la 005. Tampoco se toca `:feature:avatar` (D-14) ni se crean las preferencias, banderas o tarjetas de la 006, la 009 y la 010 (D-18). No se escribe en los planes de la 006, la 007 ni la 010, que siguen en borrador: lo que les afecta (volver a contrastar el apartado «Permisos» de la política y la copia de seguridad con el consentimiento concedido) queda en `docs/firebase.md` y `docs/arquitectura.md` (T106 y T104). Alcance que sale del propósito de la spec y que el plan ya aceptó: `MakiChoiceChips` baja de línea también en el encuadre y los modos de la pantalla Avatar de la 004 (D-14, H-89), así que la T34 lo prueba con letra grande y la T108 lo captura.

**Pausas:** cada fase termina con una tarea que ejecuta la suite y detiene la implementación con la tabla de evidencia de `06-implement.md` hasta el visto bueno. Las fases que solo tocan módulos JVM o recursos de una feature cierran con la suite JVM, el lint y la compilación de la app; las que tocan adaptadores, el sistema de diseño o `:app`, también con la suite instrumentada; las de evidencia, con sus cambios locales revertidos, los ajustes del teléfono restaurados y `git status --short` sin nada fuera de `specs/`.

## Fase 1: Revisiones, modelo y preferencias (bloque 1)

Al cerrar: la entrada y los nombres de la 004 están comprobados y la base de la 005, apuntada; los planes revisados llevan su nota; `:core:model` tiene `PublisherConfig`, `DeviceModel`, `StoreLink` y el puerto del lanzador con su fake; guardar el tema y el consentimiento devuelve su resultado, y el tema tiene su evento. Nada cambia para el usuario.

- [x] **T01** Comprobar la entrada y los nombres que deja la 004
  - Requisitos: P10, D-02, D-09, D-10, D-14, D-20
  - Archivos: `specs/005-ajustes-y-acerca-de/evidencia.md` (nuevo: la base de la 005, la salida de la búsqueda y las clases de la 004 que dependen del tema o del consentimiento), `specs/005-ajustes-y-acerca-de/plan.md` (cabecera y fila de §8 «La 004 cambia al implementarse»)
  - Hecho cuando: se cumple la condición de entrada y `evidencia.md` apunta el hash del commit `docs(specs)` como «la base de la 005»; `git grep --untracked -nE "MakiNavigationRow|MakiSwitchRow|MakiConfirmDialog|SettingChange|failWrites|holdWrites|holdsSplash|SettingsGraph|AvatarRoute|AVATAR_ENTRY|openAvatar|LaunchContent|AvatarSettingsTest|AvatarTestSupport" -- app core feature`, con su salida en `evidencia.md`, encuentra cada nombre con la forma que dan plan §2 y §5 y estas tareas (`LaunchContent` cubre también `LaunchContentTest`). Si alguno cambió o falta, la tarea se para: se ajustan plan §2 y §5 y estas tareas, el ajuste pasa la puerta 2 por delegación de David (con su aprobación del 2026-10-24) y queda anotado en la cabecera de los dos documentos antes de la T02. `evidencia.md` lista además las clases instrumentadas que lanzan `MainActivity` (`git grep --untracked -lE "createAndroidComposeRule<MainActivity>|ActivityScenario.launch" -- app/src/androidTest`) y marca, entre las de la 004, las que dependen del tema, del modo noche o del consentimiento, que reinicia la T50. La cabecera del plan dice que estas tareas se desglosaron antes de certificar la 004 y antes del commit `docs(specs)`, con la T01 como puerta, «decidido por delegación de David, pendiente de su revisión», y deja de citar «(y 002 D-07)», porque esa decisión creó `MakiChoiceChips` sin fijar su disposición; la fila de §8 «La 004 cambia al implementarse» dice lo mismo. `git diff --stat HEAD -- . ':!specs/005-ajustes-y-acerca-de'` no muestra nada; `validate.py --feature 005` sin errores; commit `docs(specs)`

- [x] **T120** Anotar las revisiones de la 005 en los planes de la 001, la 004 y la 012
  - Requisitos: P10, D-09, D-10, D-11, D-14, D-15, D-19
  - Archivos: `specs/001-cimientos-del-proyecto/plan.md`, `specs/004-avatar-y-apariencia/plan.md`, `specs/012-identidad-visual/plan.md`
  - Hecho cuando: el plan de la 001 lleva «Revisada por la 005» bajo D-23 (`StoreLink` se muda a `:core:model` y la corrección pendiente de `openStore`, D-15), en la línea de `MainActivity` (barras del sistema, D-09), en la de `LaunchViewModel` (`app_opened`, D-11) y en la del manifiesto (registro de pantallas, D-19); el de la 004, bajo D-06 (`holdsSplash` espera al tema), D-08 (la fila se muda), D-10 (`onClickLabel` y chips que bajan de línea) y D-18 (las dos escrituras devuelven `AppResult`); el de la 012, en la fila de RF-013; `git diff --stat HEAD -- . ':!specs/005-ajustes-y-acerca-de/tasks.md'` solo muestra esos tres `plan.md` (ninguna spec de otra funcionalidad cambia); `validate.py --feature 005` sin errores; commit `docs(specs)`

- [x] **T02** [P] Añadir `PublisherConfig` y `DeviceModel` a `:core:model`
  - Requisitos: RF-005, RF-006, RNF-002, RNF-005, D-16
  - Archivos: `…/model/app/PublisherConfig.kt` (nuevo), `…/model/app/DeviceModel.kt` (nuevo), `…/model-test/app/DeviceModelTest.kt` (nueva)
  - Hecho cuando: `./gradlew :core:model:test --tests "*DeviceModelTest*"` pasa con «motorola y moto g84 5G dan motorola moto g84 5G», «si el modelo ya empieza por el fabricante no lo repite», «Google y Pixel 8 dan Google Pixel 8», «la etiqueta solo usa el fabricante y el modelo» y «quita los espacios sobrantes»; `label` no cambia mayúsculas; `PublisherConfig` es la `data class` de plan §5 con `privacyPolicyUrl` y `contactEmail`

- [x] **T03** [P] Mudar `StoreLink` a `:core:model` con la cadena de la ficha
  - Requisitos: RF-007, RF-011, RF-018, D-15
  - Archivos: `…/model/app/StoreLink.kt` (movido desde `…/launch/StoreLink.kt`, que se borra), `…/model-test/app/StoreLinkTest.kt` (movida desde `…/launch-test/StoreLinkTest.kt`), `…/launch/LaunchRoute.kt`, `…/app/MainActivity.kt` (solo el import)
  - Hecho cuando: `./gradlew :core:model:test --tests "*StoreLinkTest*"` pasa con las existentes y «candidates da la tienda y después la ficha web» y «web da la ficha de la tienda en el navegador»; `uri` conserva su firma; `git grep --untracked -n "feature.launch.presentation.StoreLink" -- app core feature` no devuelve nada; `./gradlew :app:compileMockDevDebugKotlin :feature:launch:presentation:testDebugUnitTest` termina sin errores; `openStore` no cambia (D-15)

- [x] **T04** Declarar el puerto `ExternalAppLauncher` y su fake, que contesta según la petición
  - Requisitos: RF-005, RF-006, RF-007, RF-011, RF-018, D-05
  - Archivos: `…/model/external/ExternalAppLauncher.kt` (nuevo: `ExternalRequest`, `ExternalOutcome` y el puerto de plan §5), `…/testing/FakeExternalAppLauncher.kt` (nuevo), `…/testing-test/FakesTest.kt`
  - Hecho cuando: `./gradlew :core:testing:test --tests "*FakesTest*"` pasa con «el lanzador falso guarda cada petición en orden y contesta según la petición: market NoApp y https Opened»; `ExternalOutcome` tiene `Opened`, `NoApp` y `Failed`; el KDoc del puerto dice que se llama desde el hilo principal y nunca lanza

- [x] **T05** Devolver el resultado al guardar el tema y el consentimiento (revisa 004 D-18)
  - Requisitos: RF-013, RF-014, D-10, P6
  - Archivos: `…/model/preferences/PreferenceWriteFailure.kt` (nuevo), `…/model/preferences/UserPreferencesRepository.kt`, `core/datastore/src/main/kotlin/com/makisimi/core/datastore/DataStoreUserPreferencesRepository.kt`, `core/datastore/src/test/kotlin/com/makisimi/core/datastore/DataStoreUserPreferencesRepositoryTest.kt`, `…/testing/FakeUserPreferencesRepository.kt`, `…/testing-test/FakesTest.kt`
  - Hecho cuando: `./gradlew :core:datastore:testDebugUnitTest --tests "*DataStoreUserPreferencesRepositoryTest*"` pasa con «con el archivo ilegible, guardar el tema y el consentimiento devuelven el fallo y no lanzan» y la de la 004 «una escritura que falla no lanza y registra un error no fatal»; `./gradlew :core:testing:test --tests "*FakesTest*"` pasa con «con failWrites setTheme y setAnalyticsConsent devuelven el fallo y no cambian nada»; `setTheme` y `setAnalyticsConsent` devuelven `AppResult<Unit, PreferenceWriteFailure>` y las demás escrituras siguen devolviendo `Unit`; `./gradlew :app:compileMockDevDebugKotlin :app:compileMockDevDebugAndroidTestKotlin` termina sin errores

- [x] **T06** [P] Registrar el tema elegido como `setting_changed`
  - Requisitos: RF-010, D-11
  - Archivos: `…/model/analytics/AnalyticsEvent.kt` (`SettingChange.Theme`), `core/analytics/src/main/kotlin/com/makisimi/core/analytics/AnalyticsEventMapper.kt`, `core/analytics/src/test/kotlin/com/makisimi/core/analytics/AnalyticsEventMapperTest.kt`, `…/testing/FakeAnalyticsTracker.kt` (`parametersOf`)
  - Hecho cuando: `./gradlew :core:analytics:testDebugUnitTest --tests "*AnalyticsEventMapperTest*"` pasa con «el tema viaja como setting_changed con setting theme y setting_value system, light o dark» y las existentes; el mapper sigue siendo el único sitio que fija `setting` y `setting_value`; `./gradlew :core:testing:test` pasa

- [x] **T07** Cerrar la fase con la suite en verde
  - Requisitos: RF-010, RF-013, RF-014, D-05, D-10
  - Archivos: las instrumentadas existentes que hayan roto los tipos o el puerto (solo esperas y estados de partida, nunca aserciones)
  - Hecho cuando: `./gradlew test lint detekt` termina sin errores; la suite instrumentada en el moto g84 termina en verde; `python tools/check_versions.py` y `validate.py --feature 005` sin errores; la implementación se detiene con la evidencia de la fase hasta el visto bueno

## Fase 2: Arranque, manifiesto y valores por entorno (bloque 1)

Al cerrar: el splash y el contenido esperan también al tema, `app_opened` solo sale si la analítica estaba activa al arrancar, Firebase no registra pantallas, y cada entorno tiene en `BuildConfig` su dirección de la política y su correo de contacto, con la guardia del bundle de tienda de prod.

- [x] **T08** Retener el splash y el contenido hasta leer el tema guardado (revisa 004 D-06)
  - Requisitos: RF-001, D-09
  - Archivos: `…/launch/LaunchContract.kt`, `…/launch/LaunchViewModel.kt`, `…/launch/LaunchContent.kt` (su condición de composición pasa a mirar `holdsSplash` si hoy solo mira el fondo), `…/launch-test/LaunchViewModelTest.kt`, `…/androidTest/LaunchContentTest.kt` (y cualquier otra instrumentada que construya `LaunchUiState` a mano: su estado de partida gana la preferencia leída)
  - Hecho cuando: `./gradlew :feature:launch:presentation:testDebugUnitTest --tests "*LaunchViewModelTest*"` pasa con «con el fondo leído y el tema sin leer el splash sigue» y las existentes, entre ellas «preferencia sistema sigue el modo del dispositivo» y «el splash espera al fondo guardado»; `LaunchUiState.preference` es nula hasta la primera lectura, y `resolvedTheme` también; `holdsSplash` es la expresión de plan §5; escrita antes, «conElFondoLeidoYElTemaSinLeerNoSeComponeElContenido» (nueva) pasa en el moto g84 junto a las existentes de `LaunchContentTest`, cuyo `LaunchUiState` de partida gana `preference` sin que cambie ninguna aserción; `git grep --untracked -ln "LaunchUiState(" -- app/src/androidTest` solo muestra clases adaptadas en esta tarea; `./gradlew :app:compileMockDevDebugKotlin :app:compileMockDevDebugAndroidTestKotlin` termina sin errores

- [x] **T09** Registrar `app_opened` solo si la analítica estaba activa al arrancar (revisa 001)
  - Requisitos: RF-012, D-11
  - Archivos: `…/launch/LaunchViewModel.kt`, `…/launch-test/LaunchViewModelTest.kt`
  - Hecho cuando: `./gradlew :feature:launch:presentation:testDebugUnitTest --tests "*LaunchViewModelTest*"` pasa con «conceder la analítica con la app abierta no registra app_opened» y «con la analítica activa al arrancar registra app_opened una sola vez», además de las existentes de `app_opened`; solo cuenta el primer valor que emite `applyAnalyticsConsent()`

- [x] **T10** [P] Apagar el registro automático de pantallas de Firebase
  - Requisitos: RNF-002, D-19, P8
  - Archivos: `app/src/main/AndroidManifest.xml`, `specs/005-ajustes-y-acerca-de/evidencia.md` (los recuentos del manifiesto)
  - Hecho cuando: tras `./gradlew :app:processMockDevReleaseMainManifest`, `grep -A1 google_analytics_automatic_screen_reporting_enabled app/build/intermediates/merged_manifest/mockDevRelease/processMockDevReleaseMainManifest/AndroidManifest.xml` muestra `android:value="false"`; en ese manifiesto, el número de `<uses-permission` y de `<queries>` (`grep -c`) es el de antes del cambio, y los dos recuentos quedan en el mensaje del commit y en `evidencia.md` (los compara la T119); `audit_security.py` termina con 0 errores

- [x] **T11** [P] Llevar a `BuildConfig` la dirección de la política y el correo de contacto de cada entorno
  - Requisitos: RNF-005, D-08, P9
  - Archivos: `…/buildlogic/PublisherProperties.kt` (nuevo: nombres de las propiedades, marcadores, escape para `BuildConfig` y la regla «es un marcador»), `build-logic/convention/src/main/kotlin/AndroidApplicationConventionPlugin.kt`, `build-logic/convention/src/test/kotlin/FlavorsBuildTest.kt`
  - Hecho cuando: `./gradlew -p build-logic :convention:test --tests "*FlavorsBuildTest*"` pasa con «las 12 variantes tienen el id, el app_name y el BuildConfig esperados», adaptada y ejecutada con `-Pmakisimi.prod.privacyPolicyUrl` y `-Pmakisimi.prod.contactEmail`: la línea esperada gana `CONTACT_EMAIL` y `PRIVACY_POLICY_URL` en el orden de plan §6, y las variantes de dev y qa llevan `https://example.com/maki-simi/privacidad` y `contacto@example.com` y las de prod, los valores pasados; los valores se leen con `providers.gradleProperty`; `./gradlew makisimiVariants` imprime los dos campos con los marcadores

- [x] **T12** Hacer fallar solo el empaquetado del bundle de tienda de prod mientras sigan los marcadores
  - Requisitos: RNF-005, D-08, A-02
  - Archivos: `…/buildlogic/VerifyStoreConfigTask.kt` (nuevo), `build-logic/convention/src/main/kotlin/AndroidApplicationConventionPlugin.kt`, `build-logic/convention/src/test/kotlin/FlavorsBuildTest.kt`
  - Hecho cuando: `./gradlew -p build-logic :convention:test --tests "*FlavorsBuildTest*"` pasa, sobre el mismo proyecto TestKit, con «la comprobación falla con los marcadores y nombra las dos propiedades», ampliada con una segunda ejecución sobre ese mismo proyecto (dirección real y correo marcador: el mensaje nombra solo `makisimi.prod.contactEmail`), «con valores reales la comprobación pasa», «empaquetar el bundle de tienda de prod pasa por la comprobación» (`--dry-run` de `packageMockProdReleaseBundle`) y «el assemble de prod y el bundle de dev no pasan por ella» (`--dry-run` de `assembleMockProdRelease` y `packageMockDevReleaseBundle`); el mensaje es el de plan §5; solo `packageMockProdReleaseBundle` y `packageUnityProdReleaseBundle` dependen de `verifyProdStoreConfig`; `./gradlew test lint` sigue pasando con los marcadores

- [x] **T13** Cerrar la fase con la suite en verde
  - Requisitos: RF-001, RF-012, RNF-002, RNF-005, D-08, D-09, D-19
  - Archivos: las instrumentadas existentes que haya roto la espera del tema en el arranque (solo esperas y estados de partida, nunca aserciones)
  - Hecho cuando: `./gradlew test lint detekt` y `./gradlew -p build-logic test` (unos 3 minutos) terminan sin errores; `audit_security.py` con 0 errores; la suite instrumentada en el moto g84 termina en verde; `validate.py --feature 005` sin errores; la implementación se detiene con la evidencia de la fase hasta el visto bueno

## Fase 3: El lanzador de otras apps (cierre del bloque 1)

Al cerrar: `:app` tiene el adaptador del lanzador, creado al arrancar y probado interceptando sus intents, y el grafo da `PublisherConfig` y `DeviceModel`. Desde aquí puede hacerse, fuera de la 005, el `fix(app)` de `openStore` (D-15).

- [x] **T14** Lanzar desde la Activity reanudada la vista de una dirección y el selector de compartir
  - Requisitos: RF-005, RF-007, RF-011, D-05
  - Archivos: `…/app/external/IntentExternalAppLauncher.kt` (nuevo; por ahora solo recibe la `Application`), `…/androidTest/IntentExternalAppLauncherTest.kt` (nueva)
  - Hecho cuando: escritas antes, «verUnaDireccionLanzaActionViewConEsaDireccion» y «compartirLanzaElSelectorConUnSendDeTextoPlanoConElTexto» (`ACTION_CHOOSER` cuyo `EXTRA_INTENT` es `ACTION_SEND` `text/plain` con `EXTRA_TEXT`) pasan en el moto g84; el monitor es `object : Instrumentation.ActivityMonitor()` con `onStartActivity` sobrescrito, se añade con la Activity en RESUMED y se quita en `@After`, y cada lanzador que construye la prueba se cierra con su `close()` interno (D-05); el lanzador sigue la Activity reanudada con `ActivityLifecycleCallbacks` registrados en su constructor

- [x] **T121** Componer el correo con el asunto codificado y sin flag de tarea nueva en ninguna petición
  - Requisitos: RF-006, RNF-002, D-05
  - Archivos: `…/app/external/IntentExternalAppLauncher.kt`, `…/androidTest/IntentExternalAppLauncherTest.kt`
  - Hecho cuando: escritas antes, «elCorreoLanzaSendtoConElAsuntoCodificadoEnLaUriYEnExtraSubjectSinCuerpoNiOtrosExtras» (`mailto:contacto@example.com?subject=` con el asunto codificado por `Uri.encode`, `%20` y `%C2%B7`, y el mismo asunto en `EXTRA_SUBJECT`, sin `EXTRA_TEXT` ni `EXTRA_EMAIL`) y «ningunaPeticionLlevaElFlagDeTareaNueva» (nueva; las tres peticiones) pasan en el moto g84; `git grep --untracked -nE "FLAG_ACTIVITY_NEW_TASK|applicationContext" -- app/src/main/kotlin/com/makisimi/app/external` no devuelve nada

- [x] **T15** Dar `NoApp` sin registrar cuando ninguna app atiende y `Failed` registrado sin Activity reanudada o con un `SecurityException`
  - Requisitos: RF-016, RF-017, RF-018, RF-021, D-05, P6
  - Archivos: `…/app/external/IntentExternalAppLauncher.kt` (gana `AppLogger`), `…/androidTest/IntentExternalAppLauncherTest.kt`
  - Hecho cuando: escritas antes, «unEsquemaQueNingunaAppAbreDaNoAppSinCerrarLaApp» (nueva; el monitor devuelve nulo para ese esquema, así que llega al sistema, y `FakeAppLogger` no recibe nada), «sinActividadReanudadaDaFailedYLoRegistra» (nueva; un lanzador creado con la Activity ya reanudada no la ve, y `FakeAppLogger` recibe `error(COMPONENT, "open", …)` sin datos) y «unSecurityExceptionAlLanzarDaFailedYLoRegistra» (nueva; el monitor lanza `SecurityException` para un esquema de prueba, y `FakeAppLogger` recibe `error(COMPONENT, "open", e)`) pasan en el moto g84; el constructor recibe `AppLogger` desde esta tarea, y las pruebas de la T14 y la T121 lo construyen con `FakeAppLogger`

- [x] **T16** Dar al grafo `PublisherConfig`, `DeviceModel` y el lanzador creado al arrancar
  - Requisitos: RF-005, RF-006, RNF-002, RNF-005, D-05, D-16
  - Archivos: `…/app/di/AppModule.kt`, `…/app-test/KoinGraphTest.kt`
  - Hecho cuando: `./gradlew :app:testMockDevDebugUnitTest --tests "*KoinGraphTest*"` pasa con «PublisherConfig refleja el BuildConfig del entorno» y «el lanzador se crea al arrancar», con `Application` en `handBuilt`; hay un solo enlace, `single<ExternalAppLauncher>(createdAtStart = true)`; `DeviceModel` sale de `Build.MANUFACTURER` y `Build.MODEL`, y `git grep --untracked -nE "DEVICE_NAME|ANDROID_ID" -- app/src/main core/model feature` no devuelve nada

- [x] **T17** Comprobar que ningún `single` creado bajo demanda recibe un puerto que las instrumentadas sustituyen
  - Requisitos: D-20
  - Archivos: `…/app-test/KoinGraphTest.kt`
  - Hecho cuando: «ningún single creado bajo demanda recibe un puerto que las instrumentadas sustituyen» pasa: lee con reflexión de Java los parámetros del constructor del tipo de cada `single` que no se crea al arrancar y falla si alguno es `ExternalAppLauncher`, `SignCatalogRepository` o `UserPreferencesRepository`; su rojo se enseña declarando un momento un `single` perezoso que recibe `ExternalAppLauncher`

## Fase 4: Dominio de Ajustes (bloque 2)

Al cerrar: `:feature:settings:domain` observa y elige el tema, ve y guarda el consentimiento y observa la versión del catálogo guardado, con los cinco casos de uso agrupados en `SettingsUseCases` y registrados en el grafo.

- [x] **T19** Crear `:feature:settings:domain` con la elección del tema
  - Requisitos: RF-001, RF-010, RF-013, D-01, D-10, D-11
  - Archivos: `settings.gradle.kts`, `feature/settings/domain/build.gradle.kts` (nuevo: `makisimi.jvm.library`, `:core:model`, `:core:common` y `koin-core`; `:core:testing` en pruebas), `…/settings-domain/SettingSaveResult.kt`, `…/settings-domain/SelectThemeUseCase.kt`, `…/settings-domain-test/SelectThemeUseCaseTest.kt`
  - Hecho cuando: `./gradlew :feature:settings:domain:test --tests "*SelectThemeUseCaseTest*"` pasa con «elegir Oscuro con Sistema guardado lo guarda y registra theme dark», «cada opción viaja con su valor: Sistema system, Claro light, Oscuro dark», «elegir la opción ya guardada no guarda ni registra» y «si la escritura falla devuelve fallo y no registra» (con `failWrites`); `first()` solo da `Unchanged` y el evento sale solo tras un `Success`; `audit_modules.py` sin errores

- [x] **T122** Observar el tema guardado
  - Requisitos: RF-001, D-01
  - Archivos: `…/settings-domain/ObserveThemePreferenceUseCase.kt`, `…/settings-domain-test/ObserveThemePreferenceUseCaseTest.kt` (nueva)
  - Hecho cuando: escrita antes, `./gradlew :feature:settings:domain:test --tests "*ObserveThemePreferenceUseCaseTest*"` pasa con «emite el tema guardado y sus cambios» (nueva; con Turbine y `FakeUserPreferencesRepository`: Sistema y, tras guardar Oscuro, Oscuro)

- [x] **T20** Ver y guardar «Compartir estadísticas de uso» sin registrar eventos
  - Requisitos: RF-002, RF-012, RF-014, D-10, A-07, A-10
  - Archivos: `…/settings-domain/ObserveAnalyticsSharingUseCase.kt`, `…/settings-domain/SetAnalyticsSharingUseCase.kt`, `…/settings-domain-test/ObserveAnalyticsSharingUseCaseTest.kt`, `…/settings-domain-test/SetAnalyticsSharingUseCaseTest.kt`
  - Hecho cuando: `./gradlew :feature:settings:domain:test` pasa con «solo concedido se ve activado; desconocido y denegado, desactivado», «activar con el consentimiento desconocido guarda concedido», «desactivar guarda denegado» y «si la escritura falla devuelve fallo y el consentimiento sigue como estaba»; el constructor de `SetAnalyticsSharingUseCase` no recibe `AnalyticsTracker` (garantía de estructura de RF-012)

- [x] **T21** Observar la versión del catálogo guardado
  - Requisitos: RF-004, RF-015, RF-019, D-12
  - Archivos: `…/settings-domain/ObserveStoredCatalogVersionUseCase.kt`, `…/settings-domain-test/ObserveStoredCatalogVersionUseCaseTest.kt`
  - Hecho cuando: `./gradlew :feature:settings:domain:test --tests "*ObserveStoredCatalogVersionUseCaseTest*"` pasa, con Turbine y `FakeSignCatalogRepository`, con «con el catálogo dbc15dc9 guardado emite dbc15dc9», «una sincronización a e41a07b2 se emite sin volver a suscribirse» y «sin catálogo guardado emite nulo y después la versión sembrada»; no importa nada de `:feature:catalog` (P2)

- [x] **T22** Agrupar los casos de uso de Ajustes y registrar el módulo de dominio en el grafo
  - Requisitos: RF-001, RF-002, RF-019, D-01, D-18
  - Archivos: `…/settings-domain/SettingsUseCases.kt`, `…/settings-domain/SettingsDomainModule.kt`, `app/build.gradle.kts` (`implementation(project(":feature:settings:domain"))`), `…/app/MakiSimiApplication.kt`, `…/app-test/KoinGraphTest.kt`
  - Hecho cuando: `./gradlew :app:testMockDevDebugUnitTest --tests "*KoinGraphTest*"` pasa con «el grafo resuelve SettingsUseCases» (nueva; falla mientras `settingsDomainModule` no está en `koinModules()`) y las existentes; `SettingsUseCases` agrupa los cinco de plan §5 y su KDoc dice que la 006 añade aquí sus casos de uso (D-18); `audit_modules.py` sin errores

- [x] **T23** Cerrar la fase con la suite en verde
  - Requisitos: RF-001, RF-002, RF-004, RF-015, D-01
  - Archivos: las instrumentadas existentes que haya roto el grafo nuevo (solo esperas y estados de partida, nunca aserciones)
  - Hecho cuando: `./gradlew test lint detekt` y `./gradlew :app:assembleMockDevDebug` terminan sin errores; la suite instrumentada en el moto g84 termina en verde, porque la T22 cambia el grafo con el que arranca la `Application`; `audit_modules.py` y `validate.py --feature 005` sin errores; la implementación se detiene con la evidencia de la fase hasta el visto bueno

## Fase 5: Dominio de «Acerca de» y de las acciones externas (cierre del bloque 2)

Al cerrar: el dominio forma el detalle técnico del asunto y decide qué se pide a otra app y con qué respaldo, probado entero en la JVM con el lanzador falso.

- [x] **T24** [P] Formar el detalle técnico del asunto del correo
  - Requisitos: RF-006, RNF-002, D-06, D-16, A-16
  - Archivos: `…/settings-domain/GetContactDetailUseCase.kt`, `…/settings-domain-test/GetContactDetailUseCaseTest.kt`
  - Hecho cuando: `./gradlew :feature:settings:domain:test --tests "*GetContactDetailUseCaseTest*"` pasa con «en prod el detalle es 1.0.0 (1) · motorola moto g84 5G», «en dev añade dev y mock» y «en qa con el motor real añade qa y unity»; el constructor solo recibe `AppInfo` y `DeviceModel`

- [x] **T25** Pedir la versión publicada y el correo, con la dirección para copiar si falta la app
  - Requisitos: RF-005, RF-006, RF-016, RF-017, D-05, A-14
  - Archivos: `…/settings-domain/OpenExternalUseCase.kt` (nuevo: `ExternalAction`, `MissingApp`, `ExternalResult` y el caso de uso de plan §5, que por ahora recibe el lanzador y `PublisherConfig`), `…/settings-domain-test/OpenExternalUseCaseTest.kt`
  - Hecho cuando: `./gradlew :feature:settings:domain:test --tests "*OpenExternalUseCaseTest*"` pasa con «la versión publicada pide la dirección del entorno», «sin navegador la versión publicada devuelve la dirección para copiar», «el contacto pide un correo a la dirección del entorno con el asunto recibido» y «sin app de correo devuelve la dirección para copiar», con `FakeExternalAppLauncher`

- [x] **T26** Valorar con la tienda, después la ficha web y después el enlace para copiar
  - Requisitos: RF-007, RF-018, RF-021, D-15, A-14
  - Archivos: `…/settings-domain/OpenExternalUseCase.kt` (gana `AppInfo`), `…/settings-domain-test/OpenExternalUseCaseTest.kt`
  - Hecho cuando: `OpenExternalUseCaseTest` pasa además con «valorar pide market://details?id=com.makisimi.app también en dev», «valorar con tienda hace una sola petición», «sin tienda valorar pide la ficha web» y «sin tienda ni navegador valorar devuelve el enlace web para copiar»; la cadena sale de `StoreLink.candidates(appInfo.storeApplicationId)`

- [x] **T27** Compartir el mensaje con el enlace web y no ofrecer respaldo cuando el lanzador falla
  - Requisitos: RF-011, RF-005, RF-006, RF-007, D-05, A-14
  - Archivos: `…/settings-domain/OpenExternalUseCase.kt`, `…/settings-domain-test/OpenExternalUseCaseTest.kt`
  - Hecho cuando: `OpenExternalUseCaseTest` pasa además con «compartir entrega el mensaje y el enlace web en la línea siguiente», «compartir con NoApp devuelve NotOpened» y «con Failed cualquier acción devuelve NotOpened sin respaldo ni diálogo», que incluye «Valorar» con `Failed` en la tienda sin pedir la ficha web

- [x] **T28** Registrar en el grafo los casos de uso de las acciones externas
  - Requisitos: RF-005, RF-006, RNF-002, D-01, D-11
  - Archivos: `…/settings-domain/SettingsDomainModule.kt`, `…/app-test/KoinGraphTest.kt`
  - Hecho cuando: `./gradlew :app:testMockDevDebugUnitTest --tests "*KoinGraphTest*"` pasa con «el grafo resuelve GetContactDetailUseCase y OpenExternalUseCase» (nueva); `git grep --untracked -n "AnalyticsTracker" -- feature/settings/domain/src/main` solo aparece en `SelectThemeUseCase.kt` (garantía de estructura de RF-012 y RNF-002: ni el consentimiento ni las acciones externas registran)

- [x] **T29** Cerrar el bloque 2 con la suite en verde
  - Requisitos: RF-005, RF-006, RF-007, RF-011, RF-016, RF-017, RF-018, RF-021, D-05
  - Archivos: —
  - Hecho cuando: `./gradlew test lint detekt` y `./gradlew :app:assembleMockDevDebug` terminan sin errores; `audit_modules.py` y `validate.py --feature 005` sin errores; la implementación se detiene con la evidencia del bloque hasta el visto bueno

## Fase 6: Sistema de diseño (bloque 3)

Al cerrar: `:core:designsystem` tiene `MakiTopBar` y `MakiSectionHeader`, la fila de navegación anuncia su acción, la tarjeta se puede pulsar y los chips bajan de línea, todo probado en `MakiComponentsTest`, y la pantalla Avatar de la 004 se sigue leyendo con letra grande. `:feature:avatar` no cambia.

- [x] **T30** Crear `MakiTopBar`
  - Requisitos: RNF-001, RF-020, D-14
  - Archivos: `…/designsystem/components/MakiTopBar.kt` (nuevo), `…/androidTest/MakiComponentsTest.kt`
  - Hecho cuando: escrita antes, `MakiComponentsTest` pasa en el moto g84 con «laBarraSuperiorTieneAtrasConNombreYElTituloEsEncabezado»; la barra es `MakiIconButton(MakiIcons.Ui.back, Neutral)` con su nombre y el título en `headlineSmall` con `heading()`, con `heightIn(min = touchTarget)` y el título en varias líneas; las vistas previas con un título largo, en claro y en oscuro, compilan; `git diff --stat -- feature/avatar` no muestra nada

- [x] **T31** Crear `MakiSectionHeader`
  - Requisitos: RNF-001, D-14
  - Archivos: `…/designsystem/components/MakiSectionHeader.kt` (nuevo), `…/androidTest/MakiComponentsTest.kt`
  - Hecho cuando: escrita antes, `MakiComponentsTest` pasa en el moto g84 con «elEncabezadoDeApartadoEsUnEncabezado»; el texto va en `labelLarge`, `onSurfaceVariant` y mayúsculas, y el lector recibe el texto tal cual

- [x] **T32** Dar a `MakiNavigationRow` una acción anunciada opcional
  - Requisitos: RNF-001, D-14
  - Archivos: `…/designsystem/components/MakiNavigationRow.kt`, `…/androidTest/MakiComponentsTest.kt`
  - Hecho cuando: escrita antes, `MakiComponentsTest` pasa en el moto g84 con «laFilaDeNavegacionAnunciaSuAccion» y los casos de la fila de la 004; `onClickLabel` es el último parámetro, con `null` por defecto, y ninguna llamada de la 004 cambia (`git diff --stat -- feature/avatar` no muestra nada)

- [x] **T33** Hacer pulsable `MakiCard` como un botón de un solo nodo
  - Requisitos: RF-019, RNF-001, D-14
  - Archivos: `…/designsystem/components/MakiCard.kt`, `…/androidTest/MakiComponentsTest.kt`, `core/designsystem/src/test/kotlin/com/makisimi/core/designsystem/theme/MakiThemeContrastTest.kt` (solo si falta el par)
  - Hecho cuando: escrita antes, `MakiComponentsTest` pasa en el moto g84 con «laTarjetaPulsableEsUnBotonDeUnSoloNodoConSuAccion» (`Role.Button`, un solo nodo, la pulsación recortada a `hero(corner)` y su `onClickLabel`) y los casos existentes de `MakiCard` sin `onClick`; `./gradlew :core:designsystem:testDebugUnitTest --tests "*MakiThemeContrastTest*"` pasa con el par gráfico `onPrimaryContainer / primaryContainer` del chevrón

## Fase 7: Ajustes: contrato y ViewModel (bloque 4)

Al cerrar: `SettingsViewModel` enseña lo guardado, elige el tema, conmuta la analítica contra lo guardado y avisa si no se puede guardar, sin registrar nada por el consentimiento; la cadena hasta la recogida está probada en la JVM, y `:app` depende ya del módulo de presentación.

- [x] **T36** Crear `:feature:settings:presentation` con el contrato de Ajustes y sus efectos de navegación
  - Requisitos: RF-003, RF-009, RF-019, D-01, D-03, P4
  - Archivos: `settings.gradle.kts`, `feature/settings/presentation/build.gradle.kts` (nuevo: `makisimi.android.feature`, `namespace = "com.makisimi.feature.settings.presentation"` e `implementation(project(":feature:settings:domain"))`), `…/settings-ui/CatalogVersionUi.kt`, `…/settings-ui/settings/SettingsContract.kt`, `…/settings-ui/settings/SettingsViewModel.kt`, `…/settings-ui-test/settings/SettingsViewModelTest.kt`
  - Hecho cuando: `./gradlew :feature:settings:presentation:testDebugUnitTest --tests "*SettingsViewModelTest*"` pasa con «Avatar emite abrir Avatar», «Política de privacidad emite abrir la política» y «Acerca de emite abrir Acerca de»; el ViewModel recibe por ahora solo `AppInfo`, como valor, y lo usa en el primer estado (`SettingsUseCases` llega en la T37, que es la que lo usa); `audit_modules.py` sin errores

- [x] **T37** Dar al estado de Ajustes lo guardado, con `Loading` hasta la primera lectura
  - Requisitos: RF-002, RF-004, RF-015, RF-019, D-10, D-12
  - Archivos: `…/settings-ui/settings/SettingsViewModel.kt` (gana `SettingsUseCases`), `…/settings-ui-test/settings/SettingsViewModelTest.kt`
  - Hecho cuando: `SettingsViewModelTest` pasa además con «el estado refleja el tema, el consentimiento y las versiones guardadas», «mientras no llega la primera lectura no hay tema marcado ni interruptor y sus intents no guardan nada», «antes de la primera lectura no se dice no disponible ni versión 0» (con el dispatcher sin avanzar) y «sin catálogo la tarjeta dice no disponible y cambia al guardarse»; las pruebas de la T36 construyen ya el ViewModel con `SettingsUseCases` sobre los fakes

- [x] **T38** Elegir el tema desde el ViewModel y avisar si no se guarda
  - Requisitos: RF-001, RF-010, RF-013, D-10, D-17
  - Archivos: `…/settings-ui/settings/SettingsViewModel.kt`, `…/settings-ui-test/settings/SettingsViewModelTest.kt`
  - Hecho cuando: `SettingsViewModelTest` pasa además con «elegir Oscuro lo marca cuando se guarda», «elegir la opción marcada no hace nada» y «una escritura del tema que falla deja la opción como estaba y avisa una vez»; las escrituras van en orden con un `Mutex`

- [x] **T39** Conmutar la analítica contra lo guardado, en orden y sin registrar eventos
  - Requisitos: RF-002, RF-012, RF-014, D-10, D-11
  - Archivos: `…/settings-ui/settings/SettingsViewModel.kt`, `…/settings-ui-test/settings/SettingsViewModelTest.kt`
  - Hecho cuando: `SettingsViewModelTest` pasa además con «conmutar con el consentimiento desconocido lo deja activado», «dos conmutaciones seguidas activan y desactivan», «activar y desactivar la analítica no registra ningún evento» (con `SelectThemeUseCase` sobre un `FakeAnalyticsTracker` dentro de `SettingsUseCases`, H-29) y «una escritura del consentimiento que falla deja el control como estaba y avisa»; el valor pedido se calcula dentro del `Mutex` como el contrario de lo guardado

- [x] **T40** Probar en la JVM la cadena del interruptor hasta la recogida de analítica
  - Requisitos: RF-002, RF-012, RF-014
  - Archivos: `app/build.gradle.kts` (`implementation(project(":feature:settings:presentation"))`), `…/app-test/ConsentChainTest.kt` (nueva), `specs/005-ajustes-y-acerca-de/plan.md` (fila de `app/build.gradle.kts` en §3)
  - Hecho cuando: `./gradlew :app:testMockDevDebugUnitTest --tests "*ConsentChainTest*"` pasa con «desactivar en Ajustes apaga la recogida y borra los datos del teléfono», «activar con el consentimiento desconocido enciende la recogida», «desactivar en Ajustes no registra ningún evento» y «si no se puede guardar la desactivación la recogida sigue encendida», con `SettingsViewModel` y `ApplyAnalyticsConsentUseCase` reales sobre `FakeUserPreferencesRepository` y `FakeAnalyticsTracker`; es de integración: su rojo se enseña haciendo un momento que `SetAnalyticsSharingUseCase` guarde `Unknown` al desactivar; la existente «retirar desactiva y borra» de `ApplyAnalyticsConsentUseCaseTest` sigue pasando (caso límite de los eventos pendientes, 001 RF-021); `:app` gana aquí la dependencia de `:feature:settings:presentation`, que la prueba necesita, y `audit_modules.py` termina sin errores; en el mismo commit, la fila de `app/build.gradle.kts` de plan §3 dice «[B2] el dominio y [B4] la presentación»

- [x] **T41** Probar el interruptor en las variantes sin servicio de analítica
  - Requisitos: RF-002, D-11
  - Archivos: `…/app-test/ConsentChainTest.kt`
  - Hecho cuando: `ConsentChainTest` pasa además con «sin Firebase configurado el grafo da el rastreador nulo y activar y desactivar guardan concedido y denegado sin lanzar», que resuelve `AnalyticsTracker` de `analyticsModule` con `FirebaseAvailability(isConfigured = false)`; de caracterización: su rojo se enseña dando un momento el rastreador de Firebase aunque no esté configurado

- [x] **T42** Cerrar la fase con la suite en verde
  - Requisitos: RF-001, RF-002, RF-012, RF-013, RF-014, D-10
  - Archivos: las instrumentadas existentes que haya roto la dependencia nueva de `:app` (solo esperas y estados de partida, nunca aserciones)
  - Hecho cuando: `./gradlew test lint detekt` y `./gradlew :app:assembleMockDevDebug` terminan sin errores; la suite instrumentada en el moto g84 termina en verde, porque la T40 cambia `:app`; `audit_modules.py` y `validate.py --feature 005` sin errores; la implementación se detiene con la evidencia de la fase hasta el visto bueno

## Fase 8: Ajustes en la app: la pantalla, el marcador sustituido y la navegación (bloque 4)

Al cerrar: en `mockDevDebug`, Ajustes es la pantalla de la feature, con su título, la tarjeta «Avatar», que abre la pantalla de la 004, y la tarjeta «Acerca de» con la versión y el catálogo. Las pruebas de la 012 y de la 004 pasan con las etiquetas de `SettingsTestTags`. `SettingsTestSupport` sustituye puertos y deja el grafo como estaba, y un doble toque no apila dos pantallas. «Apariencia» y «Privacidad» llegan en la fase 9, cada una con su prueba.

- [x] **T43** Componer el esqueleto de Ajustes con las tarjetas que ya tenía el marcador: «Avatar» y «Acerca de»
  - Requisitos: RF-009, RF-019, RNF-001, D-14, D-17, D-18
  - Archivos: `…/settings-ui/settings/AppSettingsScreen.kt`, `…/settings-ui/settings/components/AvatarCard.kt`, `…/settings-ui/settings/components/AboutCard.kt`, `…/settings-ui/SettingsTestTags.kt` (nuevo: `SCREEN`, `AVATAR_ENTRY`, `ABOUT_CARD` y `ABOUT_LOGO`), `…/settings-res/strings.xml`
  - Hecho cuando: `./gradlew :feature:settings:presentation:compileDebugKotlin lint detekt` termina sin errores y `check_design_tokens.py` sin literales; la Screen es sin estado (`state`, `onIntent`, `snackbarHostState`), una columna desplazable con `SettingsTestTags.SCREEN` que termina con `sectionBottomPadding()` y su `MakiSnackbarHost` abajo en el `Box` (D-17), con «Ajustes» como título y `heading()`; «Avatar» es `MakiCard` `BottomEnd` con la `MakiNavigationRow` «Avatar» y «Apariencia, brillo y batería», que manda `AvatarClicked`; «Acerca de» es `MakiCard` `TopStart`, plana y en `primaryContainer`, con el logo, «Maki Simi %1$s (%2$d)» y la línea del catálogo («Catálogo %1$s · señas pendientes de validar con hablantes de LSP», «Catálogo no disponible · …» o nada con `Loading`), todavía sin pulsación ni chevrón (T61); un KDoc da el orden de A-04 y marca el sitio de «Apariencia» (T44), de «Voz» de la 006 y de «Privacidad» (T51); `git grep -nF "Apariencia, brillo y batería" -- feature/settings/presentation/src/main/res/values/strings.xml` encuentra el texto; las vistas previas (`Loading` y `Loaded`, con el catálogo conocido y no disponible, en claro y en oscuro) compilan

- [x] **T45** Crear la Route y el módulo Koin de Ajustes
  - Requisitos: RF-009, RF-019, P4
  - Archivos: `…/settings-ui/settings/AppSettingsRoute.kt`, `…/settings-ui/SettingsModule.kt`, `…/app/MakiSimiApplication.kt`, `…/app-test/KoinGraphTest.kt`
  - Hecho cuando: `./gradlew :app:testMockDevDebugUnitTest --tests "*KoinGraphTest*"` pasa con «el grafo resuelve las pantallas de Ajustes» (nueva; falla mientras `settingsModule` no está en `koinModules()`) y las existentes; la Route recoge el estado con el ciclo de vida y traduce `OpenAvatar` a `onOpenAvatar`, su único callback por ahora, con `ObserveEffects` (los otros efectos llegan con su destino: `SaveFailed` en la T52, `OpenAbout` en la T61 y `OpenPrivacyPolicy` en la T75); `audit_modules.py` sin errores

- [x] **T46** Mover a `SettingsTestTags` las etiquetas de Ajustes que usan las pruebas, sin cambiar nada visible
  - Requisitos: RF-009, RF-019, D-02
  - Archivos: `…/app/ui/SettingsPlaceholderScreen.kt`, `…/app/ui/MainTestTags.kt`, `…/androidTest/MainActivityMockTest.kt`, `…/androidTest/IdentityShadowsTest.kt`, `…/androidTest/AvatarTestSupport.kt`
  - Hecho cuando: el marcador lleva `SettingsTestTags.SCREEN`, `ABOUT_CARD`, `ABOUT_LOGO` y `AVATAR_ENTRY` en lugar de las de `MainTestTags`, que pierde `PLACEHOLDER`, `ABOUT`, `ABOUT_LOGO` y `AVATAR_ENTRY`; `git grep --untracked -nE "MainTestTags\.(PLACEHOLDER|ABOUT|ABOUT_LOGO|AVATAR_ENTRY)\b" -- app` no devuelve nada; `MainActivityMockTest`, `IdentityShadowsTest` («laTarjetaAcercaDeEsPlana») y `AvatarSettingsTest` (con `openAvatar()` por `SettingsTestTags.AVATAR_ENTRY`) pasan enteras en el moto g84 sin cambiar ninguna aserción

- [x] **T123** Sustituir el marcador por la pantalla de la feature
  - Requisitos: RF-009, RF-019, D-02
  - Archivos: `…/app/navigation/MainNavHost.kt`, `…/app/ui/SettingsPlaceholderScreen.kt` (borrado), `…/app/ui/MainScaffold.kt`, `app/src/main/res/values/strings.xml` (sin `settings_about`, `settings_about_version`, `settings_about_validation`, `settings_avatar` ni `settings_avatar_summary`), `…/androidTest/MainActivityMockTest.kt`
  - Hecho cuando: escrita antes y vista fallar contra el marcador, que no tiene la línea del catálogo, «ajustesMuestraAvatarYAcercaDeConVersionCatalogoYAvisoEncimaDeLaPildora» (nueva; sustituye a «ajustesMuestraElTituloAjustesYLaTarjetaAcercaDeConLogoNombreVersionYAvisoDeValidacion» de la 012, y la T44 y la T51 la amplían hasta la de plan §4) pasa en el moto g84. Comprueba el título «Ajustes», la fila «Avatar» encima de la tarjeta «Acerca de», el logo, «Maki Simi <versión> (<código>)» con el `AppInfo` del grafo y «Catálogo <versión> · señas pendientes de validar con hablantes de LSP» con la versión del `SignCatalogRepository` del grafo, la columna desplazable y la tarjeta encima de la píldora. `MainActivityMockTest`, `IdentityShadowsTest` y `AvatarSettingsTest` pasan enteras en el moto g84; `git grep --untracked -n "SettingsPlaceholderScreen" -- app` no devuelve nada; `MainNavHost` compone `AppSettingsRoute` en `SettingsRoute` y ya no recibe `appInfo`, que la insignia de entorno sigue leyendo en `MainScaffold` (revisa 004 D-08: la fila «Avatar» se muda a la feature)

- [x] **T47** Sustituir puertos en las instrumentadas con `launchApp(overrides)` y comprobar que el grafo vuelve a su estado
  - Requisitos: D-20
  - Archivos: `…/androidTest/SettingsTestSupport.kt` (nuevo: `launchApp(overrides)` y su restauración), `…/androidTest/SettingsTestSupportTest.kt` (nueva)
  - Hecho cuando: escrita antes y vista fallar mientras `@After` no restaura, «trasRestaurarElGrafoVuelveALasInstanciasOriginales» (nueva) pasa en el moto g84. Guarda `get<UserPreferencesRepository>()`, `get<SignCatalogRepository>()` y `get<ExternalAppLauncher>()`, lanza la app con `launchApp` y los tres fakes, comprueba que el grafo da los fakes, ejecuta la restauración y comprueba con `===` que vuelven las mismas instancias. `launchApp` guarda la instancia original de cada puerto que sustituye, carga los fakes con `loadKoinModules` antes de lanzar la Activity (con `createEmptyComposeRule` y `ActivityScenario`) y en `@After` vuelve a declarar cada puerto con esa misma instancia, sin crear otro DataStore ni otra base de datos (D-20)

- [x] **T124** Reiniciar los ajustes entre pruebas y probar con ello la fila «Avatar»
  - Requisitos: RF-009, RF-020, D-20
  - Archivos: `…/androidTest/SettingsTestSupport.kt` (`openSettings()` y `resetSettings()`), `…/androidTest/SettingsTest.kt` (nueva)
  - Hecho cuando: `SettingsTest` pasa en el moto g84 con «laFilaAvatarAbreLaPantallaAvatarConLaPildoraEnAjustes», lanzada con `launchApp()` después de `resetSettings()`; de regresión de la T123: su rojo se enseña quitando un momento `AvatarCard` de la pantalla; `resetSettings()` deja Sistema, el consentimiento desconocido y `MODE_NIGHT_AUTO` y espera a que el repositorio dé Sistema

- [x] **T48** Navegar dentro de Ajustes con `launchSingleTop` y solo desde la entrada actual
  - Requisitos: RF-020, RF-009, D-02
  - Archivos: `…/app/navigation/NavigationActions.kt` (`navigateInSettings` y `onlyIfCurrent`), `…/app/navigation/MainNavHost.kt`, `…/androidTest/SettingsNavigationTest.kt` (nueva)
  - Hecho cuando: escrita antes, «dosToquesSeguidosEnUnaFilaAbrenUnaSolaPantallaYUnAtrasVuelveAAjustes» (en la fila «Avatar»: los dos toques en un solo `performTouchInput { click(); advanceEventTime(100); click() }` con `mainClock.autoAdvance = false`, y un solo Atrás vuelve a Ajustes) falla con el `navigate` de la 004 y pasa en el moto g84; «unToqueDuranteElFundidoDeLaPantallaQueEntraTambienNavega» (el Atrás de la barra de Avatar durante el fundido de 700 ms vuelve a Ajustes) pasa en el moto g84, de regresión: su rojo se enseña envolviendo un momento ese callback en `dropUnlessResumed`; cada callback de `SettingsGraph` que existe ya, la fila «Avatar» y el `onBack` de Avatar, pasa por `onlyIfCurrent`, y los que llegan después lo hacen en su propia tarea; `AvatarSettingsTest` sigue pasando

## Fase 9: Ajustes: el tema, la analítica y el aviso en la app (bloque 4)

Al cerrar: «Apariencia» elige el tema y lo aplica en menos de 1 s sin recrear la Activity; «Privacidad» enseña y conmuta la analítica y se anuncia con su nombre, su texto de apoyo y su estado; si no se puede guardar, el aviso se lee encima de la píldora y cambia de tema sin cerrarse; las cuatro tarjetas van en el orden de A-04. La explicación de A-15 y el enlace a la política llegan en la T75, y la tarjeta «Acerca de» se pulsa desde la T61.

- [x] **T51** Enseñar y conmutar «Compartir estadísticas de uso» en «Privacidad»
  - Requisitos: RF-002, RF-019, RNF-001, A-04, A-15
  - Archivos: `…/settings-ui/settings/components/PrivacyCard.kt`, `…/settings-ui/settings/AppSettingsScreen.kt`, `…/settings-ui/SettingsTestTags.kt` (`ANALYTICS`), `…/settings-res/strings.xml`, `…/androidTest/SettingsTest.kt`, `…/androidTest/MainActivityMockTest.kt`
  - Hecho cuando: escritas antes y vistas fallar porque no hay interruptor, «conElConsentimientoDesconocidoElInterruptorSeVeDesactivado», «activarYDesactivarLaAnaliticaGuardaConcedidoYDenegado» y «elInterruptorDeLaAnaliticaSeAnunciaConSuNombreSuTextoDeApoyoYSuEstado» (un nodo fusionado con los dos textos, `Role.Switch` y `ToggleableState`) pasan en el moto g84, con `@After` que deja el consentimiento desconocido; la prueba de la T123, ampliada con «Privacidad» entre «Avatar» y «Acerca de» y renombrada «ajustesMuestraLasCuatroTarjetasEnOrdenYAcercaDeConVersionCatalogoYAvisoEncimaDeLaPildora» (el nombre de plan §4), pasa en el moto g84 con las cuatro tarjetas en el orden de A-04; «Privacidad» es `MakiCard` `TopEnd` con `MakiSectionHeader` y `MakiSwitchRow` «Compartir estadísticas de uso» con «Nunca el texto que traduces», que no se compone con `Loading` y manda `AnalyticsSharingToggled`; `git grep -nF "Compartir estadísticas de uso" -- feature/settings/presentation/src/main/res/values/strings.xml` y lo mismo con «Nunca el texto que traduces» encuentran los textos; las vistas previas compilan

- [x] **T52** Avisar en la app cuando no se puede guardar el tema o el consentimiento
  - Requisitos: RF-013, RF-014, D-17, D-20
  - Archivos: `…/settings-ui/settings/AppSettingsRoute.kt`, `…/settings-res/strings.xml` (`settings_save_failed`), `…/androidTest/SettingsTest.kt`
  - Hecho cuando: escritas antes y vistas fallar porque la Route no enseña el aviso, con `FakeUserPreferencesRepository` y `failWrites` cargados por `launchApp` antes de lanzar la Activity, «siNoSePuedeGuardarElTemaSigueMarcadoSistemaYElAvisoSeLeeEncimaDeLaPildora» y «siNoSePuedeGuardarElConsentimientoElInterruptorSigueActivadoYSeAvisa» pasan en el moto g84, con el aviso «No se pudo guardar el cambio. Inténtalo de nuevo.» entero por encima de la píldora; la Route enseña `SaveFailed` con `settings_save_failed` en el `MakiSnackbarHost` de la pantalla; en el moto g84, una sola invocación con `-Pandroid.testInstrumentationRunnerArguments.class=com.makisimi.app.SettingsTest,com.makisimi.app.UserPreferencesDataStoreTest,com.makisimi.app.ThemeIdentityTest` termina en verde (las clases que siguen a una sustitución usan otra vez el repositorio real)

- [x] **T53** Recolorear sin cerrarlo el aviso cuando cambia el modo del teléfono
  - Requisitos: RF-013, RNF-001, D-17, D-20
  - Archivos: `…/androidTest/SettingsTest.kt`
  - Hecho cuando: «conElAvisoVisibleElCambioDeModoDelTelefonoLoRecoloreaSinCerrarlo» (nueva; caso límite de la spec, §6) pasa en el moto g84. Parte de «Sistema», el teléfono simulado en claro y `failWrites`, con el aviso «No se pudo guardar…» visible y `mainClock.autoAdvance = false`; tras `setApplicationNightMode(MODE_NIGHT_YES)`, el aviso sigue visible y su píldora de fondo toma el color de `MakiTheme` oscuro (`captureToImage`). Corre desde la API 31. De caracterización de la T52 y de D-17: su rojo se enseña cerrando un momento el aviso cuando cambia `LocalConfiguration`

## Fase 10: Ajustes en el teléfono: reinicio de las clases, identificador y barras del sistema (bloque 4)

Al cerrar: las clases existentes empiezan con los ajustes reiniciados y ninguna hereda el tema ni el consentimiento de otra; desactivar y reactivar la analítica cambia el identificador de la instalación; las barras del sistema siguen el tema elegido, también en Android 8.0; la primera pantalla sale ya con el tema guardado, y una frase en curso no se corta al cambiar el tema.

- [x] **T50** Reiniciar los ajustes antes de cada clase existente que depende del estado inicial
  - Requisitos: RF-001, RF-002, D-20
  - Archivos: `…/androidTest/MainActivityMockTest.kt`, `…/androidTest/IdentityShadowsTest.kt`, `…/androidTest/ThemeIdentityTest.kt`, `…/androidTest/UiModeTest.kt`, `…/androidTest/FontScaleTest.kt` y las clases de la 004 que la T01 marcó en `evidencia.md` (por ejemplo `…/androidTest/AvatarStartupTest.kt`)
  - Hecho cuando: todas llaman a `resetSettings()` en `@Before` y esperan a que el repositorio dé «Sistema» y a que Compose quede ocioso antes de empezar. Con una variante local sin commit de `SettingsTest` que deja «Oscuro» y el consentimiento concedido sin su `@After`, el moto g84 corre una sola invocación: `-Pandroid.testInstrumentationRunnerArguments.class=com.makisimi.app.SettingsTest,com.makisimi.app.MainActivityMockTest,com.makisimi.app.IdentityShadowsTest,com.makisimi.app.ThemeIdentityTest,com.makisimi.app.UiModeTest,com.makisimi.app.FontScaleTest` más las clases de la 004 marcadas, en ese orden y sobre la misma instalación. Esa invocación termina en verde, y sin el `resetSettings()` de `@Before` falla en alguna; las dos salidas quedan en la evidencia de la fase. La variante se revierte y `git status --short` no muestra `SettingsTest.kt`

- [x] **T54** Comprobar que desactivar y reactivar la analítica cambia el identificador de la instalación
  - Requisitos: RF-002, A-07
  - Archivos: `…/androidTest/SettingsTest.kt`, `specs/005-ajustes-y-acerca-de/evidencia.md`
  - Hecho cuando: `test -f app/google-services.json` termina con 0 (si no, la tarea se para: aquí la prueba no puede saltarse); «desactivarYReactivarLaAnaliticaCambiaElIdentificadorDeLaInstalacion» pasa en el moto g84 sin saltarse: lee `FirebaseAnalytics.getAppInstanceId()` con `waitUntil` antes de denegar y después de volver a conceder, y son distintos; en un clon sin `google-services.json` se salta con `assumeTrue` y su motivo; de caracterización, porque el cambio lo hace el `resetData()` de la 001: su rojo se enseña quitando un momento la llamada a `tracker.resetData()` de `ApplyAnalyticsConsentUseCase`; la salida de las dos ejecuciones, la roja y la verde, queda en `evidencia.md` (la enlaza la T140)

- [x] **T126** Cambiar el tema con una frase en curso sin cortarla
  - Requisitos: RF-001, D-09
  - Archivos: `…/androidTest/SystemThemeTest.kt`
  - Hecho cuando: «conUnaFraseEnCursoElegirOscuroNoLaCortaYLlegaASuUltimaPalabra» (empieza una frase con `TranslatorTestSupport`, va a Ajustes, elige «Oscuro», vuelve al traductor y espera con `waitForPlaybackIdle` a la última palabra) pasa en el moto g84; de caracterización: su rojo se enseña recreando un momento la Activity al cambiar el tema; `git grep --untracked -n "SignAvatarGateway" -- feature/settings` no devuelve nada (garantía de estructura de «el motor no recibe ninguna orden»)

## Fase 11: «Acerca de»: versiones, aviso y créditos (bloque 4)

Al cerrar: la tarjeta «Acerca de» se pulsa y abre su pantalla, con la versión de la app, la del catálogo guardado (que cambia sin salir o dice «no disponible»), el aviso y los créditos, dentro de la sección Ajustes.

- [x] **T58** Dar a «Acerca de» su estado con las versiones y el detalle del contacto
  - Requisitos: RF-004, RF-015, RF-006, D-12
  - Archivos: `…/settings-ui/about/AboutContract.kt` (las versiones, el detalle y los intents de navegación; el diálogo de copiar llega en la T80), `…/settings-ui/about/AboutViewModel.kt`, `…/settings-ui-test/about/AboutViewModelTest.kt`
  - Hecho cuando: `./gradlew :feature:settings:presentation:testDebugUnitTest --tests "*AboutViewModelTest*"` pasa con «muestra 1.0.0 (1), dbc15dc9 y el detalle del contacto», «el catálogo nuevo llega sin salir», «sin catálogo muestra no disponible», «antes de la primera lectura no se dice no disponible ni versión 0» y «Política, Licencias y Atrás emiten su efecto» (nueva); recibe `AppInfo` como valor, `ObserveStoredCatalogVersionUseCase` y `GetContactDetailUseCase`, y ningún `AnalyticsTracker` (`OpenExternalUseCase` llega en la T80, que lo usa)

- [x] **T59** Componer la pantalla «Acerca de» con la barra, las versiones, el aviso y los créditos
  - Requisitos: RF-004, RNF-001, D-14, A-17
  - Archivos: `…/settings-ui/about/AboutAppScreen.kt`, `…/settings-ui/SettingsTestTags.kt` (`ABOUT_SCREEN`), `…/settings-res/strings.xml`
  - Hecho cuando: `./gradlew :feature:settings:presentation:compileDebugKotlin lint detekt` termina sin errores y `check_design_tokens.py` sin literales; la pantalla es una columna desplazable con `MakiTopBar` «Acerca de» y «Volver a Ajustes», `MakiLogoBadge`, «Maki Simi %1$s (%2$d)», «Catálogo de señas %1$s» o «Catálogo de señas: no disponible» (nada con `Loading`), «Las señas son aproximaciones pendientes de validar con hablantes de LSP», `MakiSectionHeader` «Créditos» con los cuatro créditos de A-17, y termina con `sectionBottomPadding()` y su `MakiSnackbarHost`; `git grep -nF "Las señas son aproximaciones pendientes de validar con hablantes de LSP" -- feature/settings/presentation/src/main/res/values/strings.xml` y lo mismo con «Catálogo de señas: no disponible» encuentran los textos; las filas llegan con su acción (T76, T84, T133, T85 y T92); las vistas previas (catálogo conocido y no disponible, en claro y en oscuro) compilan

- [x] **T60** Crear la Route de «Acerca de» y registrar su ViewModel
  - Requisitos: RF-004, RF-020, P4
  - Archivos: `…/settings-ui/about/AboutAppRoute.kt`, `…/settings-ui/SettingsModule.kt`, `…/app-test/KoinGraphTest.kt`
  - Hecho cuando: `./gradlew :app:testMockDevDebugUnitTest --tests "*KoinGraphTest*"` pasa con «el grafo resuelve las pantallas de Ajustes» ampliada a `AboutViewModel`; la Route recoge el estado con el ciclo de vida y traduce `NavigateBack` a `onBack` con `ObserveEffects` (`onOpenPrivacyPolicy` llega en la T76 y `onOpenLicenses` en la T92)

- [x] **T61** Abrir «Acerca de» desde su tarjeta de Ajustes
  - Requisitos: RF-004, RF-019, RF-020, D-02, D-14
  - Archivos: `…/settings-ui/settings/components/AboutCard.kt` (pulsación, `onClickLabel` «abrir Acerca de» y chevrón), `…/settings-ui/settings/AppSettingsRoute.kt` (`onOpenAbout`), `…/settings-res/strings.xml` (`settings_about_open`), `…/app/navigation/Routes.kt` (`AboutRoute`, sin argumentos), `…/app/navigation/MainNavHost.kt`, `…/androidTest/AboutTest.kt` (nueva), `…/androidTest/SettingsTest.kt`
  - Hecho cuando: escritas antes y vistas fallar porque la tarjeta no es un botón, «laTarjetaAcercaDeEsUnBotonQueAbreAcercaDe» (`SettingsTest`) y «acercaDeMuestraVersionCatalogoAvisoYCreditos» (`AboutTest`, lanzada con `launchApp` después de `resetSettings()`) pasan en el moto g84; `:app` navega con `navigateInSettings(AboutRoute)` dentro de `onlyIfCurrent`, y el Atrás de «Acerca de» hace `popBackStack()` del mismo modo; `IdentityShadowsTest` («laTarjetaAcercaDeEsPlana») sigue pasando

- [x] **T62** Ver en «Acerca de» y en su tarjeta el catálogo que cambia o que falta
  - Requisitos: RF-004, RF-015
  - Archivos: `…/androidTest/AboutTest.kt`
  - Hecho cuando: con `FakeSignCatalogRepository` cargado por `launchApp`, «unCatalogoNuevoSeVeSinSalirDeAcercaDe» (de dbc15dc9 a e41a07b2) y «sinCatalogoGuardadoLaTarjetaYAcercaDeDicenNoDisponibleYCambianAlGuardarse» (la tarjeta de Ajustes dice «Catálogo no disponible · …» y pasa a «Catálogo dbc15dc9 · …», y después «Acerca de», H-31) pasan en el moto g84; de caracterización de la T58 y la T61: su rojo se enseña tomando un momento solo el primer valor del flujo del catálogo

## Fase 12: Dependencias de terceros y textos de las licencias (bloque 4)

Al cerrar: las dependencias de ejecución de las dos variantes de tienda están revisadas con un guion y clasificadas; la lista de terceros tiene sus prefijos; los textos de Apache 2.0, con sus avisos `NOTICE`, y de la OFL 1.1 son iguales a sus referencias en el teléfono; y los documentos se separan en encabezados y párrafos. Si la revisión encuentra una licencia no prevista, la fase se para y se vuelve a la spec (A-21).

- [x] **T64** Extraer con un guion las dependencias de ejecución de las dos variantes de tienda, sus licencias y sus avisos
  - Requisitos: RF-008, RNF-004, D-13, A-21
  - Archivos: `specs/005-ajustes-y-acerca-de/evidencia/transitivas.py` (nuevo, de un solo uso, como los guiones de `specs/003-catalogo-de-senas/evidencia/`), `specs/005-ajustes-y-acerca-de/evidencia/notices/` (nuevo si hay avisos), `specs/005-ajustes-y-acerca-de/evidencia.md` («Revisión de las dependencias transitivas»)
  - Hecho cuando: antes de empezar, `test -d core/unity/unityLibrary` termina con 0 (si no, se sincroniza según `docs/unity.md` o la tarea se para). Las salidas de `./gradlew :app:dependencies --configuration mockProdReleaseRuntimeClasspath` y `--configuration unityProdReleaseRuntimeClasspath` se guardan en `evidencia/`. `python specs/005-ajustes-y-acerca-de/evidencia/transitivas.py <las dos salidas>` busca cada coordenada en `~/.gradle/caches/modules-2/files-2.1`, saca las `<licenses>` de su POM y la lista de `META-INF/NOTICE*` y `META-INF/LICENSE*` de su JAR o del `classes.jar` de su AAR, y copia cada `NOTICE` tal cual en `evidencia/notices/<grupo>__<artefacto>.txt`. También escribe la tabla en `evidencia.md`, con la columna de la entrada en «sin entrada», que rellena la T127, e imprime el número de coordenadas distintas. La tabla tiene una fila por coordenada distinta de las dos salidas, cada una con su licencia; los archivos locales de `unityLibrary` (jar y aar sin POM) van en filas propias asignadas a la entrada `unity`

- [x] **T127** Clasificar las dependencias con las entradas de la lista y anotar el procedimiento
  - Requisitos: RF-008, RNF-004, D-13, A-21
  - Archivos: `specs/005-ajustes-y-acerca-de/evidencia.md`, `docs/arquitectura.md` (el procedimiento de plan §3 con el guion de la T64, junto a «cómo se añade una dependencia», y por qué se cubre sin entrada propia cada componente que lo haga)
  - Hecho cuando: cada fila de la tabla de la T64 nombra la entrada de plan §3 que la cubre por sus prefijos o su entrada propia (al menos Stately, Dagger y javax.inject, y las anotaciones y Guava si están en el camino de ejecución); ninguna fila queda sin entrada (`grep -c "| sin entrada |" specs/005-ajustes-y-acerca-de/evidencia.md` da 0); el mensaje del commit lleva la misma lista; si aparece una licencia distinta de Apache 2.0, de la OFL 1.1 o de las condiciones de un proveedor, la tarea se para antes de la T65 y se vuelve a la spec con una aclaración nueva (A-21)

- [x] **T65** Escribir la lista de componentes de terceros con sus prefijos de coordenadas
  - Requisitos: RF-008, RNF-004, D-03, D-13
  - Archivos: `…/settings-ui/document/LegalDocumentId.kt` (nuevo, sin `@Serializable`), `…/settings-ui/licenses/ThirdPartyNotices.kt` (nuevo: `LicenseKind`, `ThirdPartyComponent`, `components` y, aparte, `internal val coveredCoordinates`), `…/settings-res/legal_licenses.xml` (nuevo: nombres, autores y etiquetas de licencia, `translatable="false"`), `…/settings-ui-test/licenses/ThirdPartyNoticesTest.kt`, `specs/005-ajustes-y-acerca-de/plan.md` (§4 y §9, el nombre nuevo)
  - Hecho cuando: `./gradlew :feature:settings:presentation:testDebugUnitTest --tests "*ThirdPartyNoticesTest*"` pasa con «cada componente tiene nombre, autor y licencia», «cada licencia que exige su texto tiene su documento», «Nunito lleva la OFL 1.1 con su aviso de copyright» y «cada componente tiene su entrada de prefijos, vacía solo si no tiene coordenadas» (antes «cada componente tiene sus prefijos de coordenadas»: Nunito, Unity y Mixamo, vacías; Kotlin, con los prefijos que le asignó la T127; plan §4 y §9 cambian el nombre en el mismo commit); las entradas son las de la tabla de plan §3 más las que dejó la T127, en el orden de A-13, con el autor y la licencia de su POM y su `META-INF`; la de Firebase es «Firebase y Google Play services», con «Apache 2.0 y licencia del SDK de Android» y `LicenseKind.Apache2`; los prefijos no están en `ThirdPartyComponent` ni en ningún estado

- [x] **T66** Escribir el texto completo de Apache 2.0, con los avisos `NOTICE`, y sus referencias de prueba
  - Requisitos: RF-008, RNF-003, D-04, D-13
  - Archivos: `…/settings-res/legal_licenses.xml` (`legal_apache_blocks`), `app/src/androidTest/assets/legal/apache-2.0.txt` (nuevo: `https://www.apache.org/licenses/LICENSE-2.0.txt` tal cual, APPENDIX incluido), `app/src/androidTest/assets/legal/notices/` (nuevo si la T64 encontró avisos: las copias de `evidencia/notices/` de los componentes con Apache 2.0), `…/androidTest/LegalDocumentTest.kt` (nueva), `specs/005-ajustes-y-acerca-de/plan.md` (D-04, «Prueba en el teléfono»)
  - Hecho cuando: escrita antes, «losTextosLegalesSonIgualesASusReferencias» pasa en el moto g84 (la OFL entra en la T128 y la política en la T102). Compara bloque a bloque `legal_apache_blocks`, leído con `getStringArray`, con la lista esperada: por cada archivo de `notices/`, en orden alfabético, el encabezado `## <grupo>:<artefacto>` sacado del nombre del archivo y los párrafos del aviso, y después los párrafos de `apache-2.0.txt`. Las referencias se leen con el `context` de la instrumentación; sus párrafos van separados por una línea vacía y se comparan con los espacios juntados. Cada archivo de `assets/legal/notices/` es igual a su copia de `evidencia/notices/` (`cmp` no muestra diferencias); el recurso lleva el texto de apache.org entero, APPENDIX incluido. Las comillas rectas del original van como `\"` y `\'`, un bloque por párrafo, y ningún elemento empieza por `@` o `?`. En el mismo commit, D-04 («Prueba en el teléfono») dice cómo se comparan los avisos y que el APPENDIX entra, «decidido por delegación de David, pendiente de su revisión»

- [x] **T128** Escribir el texto completo de la OFL 1.1 con el aviso de Nunito y su referencia
  - Requisitos: RF-008, RNF-003, D-04, D-13
  - Archivos: `…/settings-res/legal_licenses.xml` (`legal_ofl_blocks`, con el aviso de Nunito como primer bloque), `app/src/androidTest/assets/legal/ofl-1.1.txt` (nuevo: copia de `core/designsystem/NUNITO-OFL.txt`), `…/androidTest/LegalDocumentTest.kt`
  - Hecho cuando: «losTextosLegalesSonIgualesASusReferencias», ampliada antes y vista fallar porque no hay `legal_ofl_blocks`, compara además `legal_ofl_blocks` con `ofl-1.1.txt` y pasa en el moto g84; `cmp app/src/androidTest/assets/legal/ofl-1.1.txt core/designsystem/NUNITO-OFL.txt` no muestra diferencias; las comillas rectas del original van como `\"` y `\'`, un bloque por párrafo y ningún elemento empieza por `@` o `?`

- [x] **T67** [P] Separar los documentos en encabezados y párrafos
  - Requisitos: RF-005, RF-008, RNF-001, D-04
  - Archivos: `…/settings-ui/document/LegalBlocks.kt`, `…/settings-ui-test/document/LegalBlocksTest.kt`
  - Hecho cuando: `./gradlew :feature:settings:presentation:testDebugUnitTest --tests "*LegalBlocksTest*"` pasa con «una línea que empieza por ## es un encabezado y las demás, párrafos» y «la marca {contacto} se sustituye por el correo del entorno»; `LegalBlocks.parse` es pura

- [x] **T70** Cerrar la fase con la suite en verde
  - Requisitos: RF-008, RNF-003, RNF-004, D-04, D-13
  - Archivos: —
  - Hecho cuando: `./gradlew test lint detekt` termina sin errores; la suite instrumentada en el moto g84 termina en verde, con `LegalDocumentTest`; `validate.py --feature 005` sin errores; la implementación se detiene con la evidencia de la fase hasta el visto bueno

## Fase 13: La política de privacidad (bloque 4)

Al cerrar: la política tiene sus catorce apartados en el orden de plan §3, con sus dos fechas, sin comillas ASCII ni más marca que `{contacto}`, contrastada con las páginas de Firebase y con el manifiesto fusionado.

- [x] **T68** Escribir la fecha y los apartados 1 a 3 de la política de privacidad
  - Requisitos: RF-005, RNF-003, D-04, A-01, A-06
  - Archivos: `…/settings-res/legal_privacy_policy.xml` (nuevo: `legal_policy_date`, `legal_policy_date_label` y `legal_policy_blocks`)
  - Hecho cuando: `./gradlew :feature:settings:presentation:compileDebugKotlin lint` termina sin errores; `legal_policy_date` (ISO) y `legal_policy_date_label` («22 de octubre de 2026» o el día en que se fije el texto) son la misma fecha; `legal_policy_blocks` empieza con «## Quién hace Maki Simi», «## Las señas» y «## Lo que escribes, dictas o fotografías», en ese orden y con el contenido de plan §3. Sobre `feature/settings/presentation/src/main/res/values/legal_privacy_policy.xml`, tres búsquedas fijan el formato. Cada `<item>` abre y cierra en la misma línea: `git grep -n "<item>" -- <archivo> | grep -vc "</item>"` da 0. No hay comillas ASCII, solo «» y ’: `git grep -nE "<item>[^<]*[\\\"']" -- <archivo>` no devuelve nada. `{contacto}` es la única marca entre llaves: `git grep -noE "\{[^}]*\}" -- <archivo> | grep -v "{contacto}"` tampoco devuelve nada. Desde la T98, `check_licenses.py` vigila lo mismo

- [x] **T129** Escribir los apartados 4 a 6 de la política: la voz, las fotos y las estadísticas de uso
  - Requisitos: RF-005, RNF-002, RNF-003, D-19, A-01, A-07, A-15
  - Archivos: `…/settings-res/legal_privacy_policy.xml`
  - Hecho cuando: siguen, en este orden y con el contenido de plan §3, «## La voz», «## Las fotos» y «## Estadísticas de uso (si las activas)» (sus seis puntos y los 2 meses); las tres búsquedas de la T68 siguen sin resultados; `./gradlew :feature:settings:presentation:compileDebugKotlin lint` sin errores; el commit cita las dos páginas de Firebase (la de la sección de seguridad de los datos de Google Play y la de privacidad y seguridad) con las que se contrastó cada frase sobre Analytics

- [x] **T130** Escribir los apartados 7 y 8 de la política: los informes de fallos y la configuración remota
  - Requisitos: RF-005, RNF-002, RNF-003, D-19, A-15
  - Archivos: `…/settings-res/legal_privacy_policy.xml`
  - Hecho cuando: siguen, en este orden y con el contenido de plan §3, «## Informes de fallos» (lo que llevan, que se envían siempre, los eventos de contexto y los 90 días) y «## Configuración remota»; las tres búsquedas de la T68 siguen sin resultados; `./gradlew :feature:settings:presentation:compileDebugKotlin lint` sin errores; el commit cita las páginas de Firebase con las que se contrastó cada frase sobre Crashlytics y Remote Config

- [x] **T69** Escribir los apartados 9 a 11 de la política y contrastar los permisos con el manifiesto
  - Requisitos: RF-005, RNF-002, RNF-003, D-19, A-15
  - Archivos: `…/settings-res/legal_privacy_policy.xml`
  - Hecho cuando: siguen, en este orden y con el contenido de plan §3, «## Lo que se guarda en el teléfono» (con la copia de seguridad de Android y el consentimiento incluido), «## Permisos» y «## Lo que no hacemos». Tras `./gradlew :app:processMockProdReleaseMainManifest`, `grep -o 'uses-permission[^>]*name="[^"]*"' app/build/intermediates/merged_manifest/mockProdRelease/processMockProdReleaseMainManifest/AndroidManifest.xml` da los permisos de hoy. Cada uno de ellos, salvo `…DYNAMIC_RECEIVER_NOT_EXPORTED_PERMISSION`, aparece en «Permisos»: Internet, el estado de la red y mantener el teléfono activo, que son los de «Permisos esperados en el manifiesto fusionado» de `docs/firebase.md`. Los únicos que el apartado nombra de más son el micrófono (`RECORD_AUDIO`, de la 006) y la cámara (`CAMERA`, de la 007), porque la primera versión publicada los incluye (plan §3), y la T106 deja anotado que la 006 y la 007 vuelven a contrastarlo. Las tres búsquedas de la T68 siguen sin resultados; `./gradlew :feature:settings:presentation:compileDebugKotlin lint` sin errores

- [x] **T131** Escribir los apartados 12 a 14 de la política: tus datos, los cambios y la edad
  - Requisitos: RF-005, RNF-003, D-04, D-19, A-15, A-20
  - Archivos: `…/settings-res/legal_privacy_policy.xml`
  - Hecho cuando: siguen, en este orden y con el contenido de plan §3, «## Tus datos», «## Cambios en esta política» y «## Edad» («Maki Simi no está dirigida a menores de 13 años», pendiente de la revisión de David, H-99), y con ellos son catorce encabezados; `git grep -niE "historial|favorit" -- feature/settings/presentation/src/main/res/values/legal_privacy_policy.xml` no devuelve nada (H-98); las tres búsquedas de la T68 siguen sin resultados; `./gradlew :feature:settings:presentation:compileDebugKotlin lint` sin errores

- [x] **T132** Cerrar la fase con la suite en verde
  - Requisitos: RF-005, RNF-002, RNF-003, D-04, D-19
  - Archivos: —
  - Hecho cuando: `./gradlew test lint detekt` y `./gradlew :app:assembleMockDevDebug` terminan sin errores; `validate.py --feature 005` sin errores; la implementación se detiene con la evidencia de la fase hasta el visto bueno

## Fase 14: La pantalla de documento y la política en la app (bloque 4)

Al cerrar: «Política de privacidad», desde «Privacidad» y desde «Acerca de», abre la política dentro de la app con su título, su fecha y sus apartados, y Atrás vuelve a la pantalla de origen; «Privacidad» lleva la explicación de A-15. El ViewModel del documento ya pide la versión publicada con la guardia y el diálogo de copiar; su fila llega en la fase 15 con sus pruebas.

- [x] **T71** Crear el ViewModel del documento, que ofrece la versión publicada solo en la política
  - Requisitos: RF-005, RF-008, D-03
  - Archivos: `…/settings-ui/document/LegalDocumentContract.kt`, `…/settings-ui/document/LegalDocumentViewModel.kt`, `…/settings-ui-test/document/LegalDocumentViewModelTest.kt`
  - Hecho cuando: `./gradlew :feature:settings:presentation:testDebugUnitTest --tests "*LegalDocumentViewModelTest*"` pasa con «la política ofrece la versión publicada y las licencias no» y «Atrás emite volver» (nueva); recibe el `LegalDocumentId` y `PublisherConfig` como valor, y ningún `AnalyticsTracker` (`OpenExternalUseCase` llega en la T72, que lo usa)

- [x] **T72** Abrir la versión publicada con la guardia de 2 s y el diálogo de copiar
  - Requisitos: RF-005, RF-016, D-07, A-14, A-16
  - Archivos: `…/settings-ui/external/ExternalActionsHandler.kt` (nuevo), `…/settings-ui/external/CopyKind.kt` (nuevo: `CopyKind`, `CopyDialogUi` y `MissingApp.copyKind()`), `…/settings-ui/document/LegalDocumentViewModel.kt` (gana `OpenExternalUseCase`), `…/settings-ui-test/document/LegalDocumentViewModelTest.kt`
  - Hecho cuando: `LegalDocumentViewModelTest` pasa además, con tiempo virtual, con «Ver la versión publicada pide la dirección una sola vez», «sin navegador abre el diálogo con la dirección» y «Copiar la dirección publicada emite copiar con Dirección copiada»; tras un `Opened`, otra acción externa se ignora durante `EXTERNAL_LAUNCH_GUARD_MILLIS` (2 000 ms), y `NotOpened` y `Unavailable` no ponen la guardia; `Mail` y `Browser` copian como dirección y `StoreAndBrowser`, como enlace

- [x] **T73** Componer la pantalla de documento con su barra, su fecha y sus bloques
  - Requisitos: RF-005, RF-008, RNF-001, RNF-003, D-04
  - Archivos: `…/settings-ui/document/LegalDocumentContent.kt`, `…/settings-ui/document/LegalDocumentScreen.kt`, `…/settings-ui/SettingsTestTags.kt` (`DOCUMENT`), `…/settings-res/strings.xml`
  - Hecho cuando: `./gradlew :feature:settings:presentation:compileDebugKotlin lint detekt` termina sin errores y `check_design_tokens.py` sin literales; la pantalla es una `Column` con `verticalScroll` (sin `LazyColumn`) con `MakiTopBar` («Volver» y el título del documento), «Versión del %1$s» con `legal_policy_date_label` solo en la política, los encabezados en `titleMedium` con `heading()` y los párrafos en `bodyLarge` sin altos fijos, con `{contacto}` sustituido por `LegalBlocks.parse`, y termina con `sectionBottomPadding()`; «Ver la versión publicada» no está todavía: llega con sus pruebas en la T78; `LegalDocumentContent` da para cada `LegalDocumentId` su título, su fecha (solo la política) y su `string-array`; las vistas previas de la política, de Apache 2.0 y de la OFL, en claro y en oscuro, compilan

- [x] **T74** Crear la Route del documento y registrar su ViewModel con el documento por parámetro
  - Requisitos: RF-005, RF-008, D-03
  - Archivos: `…/settings-ui/document/LegalDocumentRoute.kt`, `…/settings-ui/SettingsModule.kt`, `…/app-test/KoinGraphTest.kt`
  - Hecho cuando: `./gradlew :app:testMockDevDebugUnitTest --tests "*KoinGraphTest*"` pasa con `LegalDocumentId` en `handBuilt` y «el grafo resuelve las pantallas de Ajustes» resolviendo `LegalDocumentViewModel` con `parametersOf(LegalDocumentId.PrivacyPolicy)`; la Route usa `koinViewModel { parametersOf(document) }` y traduce `NavigateBack` a `onBack`, que `:app` ejecuta con `popBackStack()` dentro de `onlyIfCurrent` en cada destino que la compone (T75, T93)

- [x] **T75** Abrir la política dentro de la app desde «Privacidad», con la explicación de A-15
  - Requisitos: RF-003, RF-005, RF-020, D-02, D-03, A-15
  - Archivos: `…/settings-ui/settings/components/PrivacyCard.kt` (la explicación y el enlace `MakiButton(Text)` «Política de privacidad»), `…/settings-ui/settings/AppSettingsRoute.kt` (`onOpenPrivacyPolicy`), `…/settings-ui/SettingsTestTags.kt` (`PRIVACY_LINK`), `…/settings-res/strings.xml` (`settings_analytics_explanation` y `settings_privacy_policy`), `…/app/navigation/Routes.kt` (`PrivacyPolicyRoute`, sin argumentos), `…/app/navigation/MainNavHost.kt`, `…/androidTest/LegalDocumentTest.kt`, `…/androidTest/SettingsTest.kt`
  - Hecho cuando: escritas antes y vistas fallar porque no hay enlace, «privacidadMuestraLaExplicacionYElEnlaceAbreLaPoliticaEnLaApp» (`SettingsTest`, con los textos de A-15 leídos de los recursos) y «laPoliticaMuestraTituloFechaYPrimerApartado» (`LegalDocumentTest`, con el texto exacto «Versión del » seguido de `legal_policy_date_label`, H-76) pasan en el moto g84; `git grep -nF "Si lo activas, Maki Simi envía a Google Analytics qué funciones usas" -- feature/settings/presentation/src/main/res/values/strings.xml` encuentra el principio de la explicación tal como lo cita la spec; `PrivacyPolicyRoute` compone `LegalDocumentRoute(LegalDocumentId.PrivacyPolicy)`; su apertura navega con `navigateInSettings` dentro de `onlyIfCurrent`, y su Atrás hace `popBackStack()` dentro de `onlyIfCurrent`

- [x] **T76** Abrir la política también desde «Acerca de» y volver a la pantalla de origen
  - Requisitos: RF-005, RF-020, D-02, A-04
  - Archivos: `…/settings-ui/about/AboutAppScreen.kt` (`MakiSectionHeader` «Contacto y legal» y la fila «Política de privacidad»), `…/settings-ui/about/AboutAppRoute.kt` (`onOpenPrivacyPolicy`), `…/settings-res/strings.xml` (`about_more` y `about_privacy_policy`), `…/app/navigation/MainNavHost.kt`, `…/androidTest/SettingsNavigationTest.kt`
  - Hecho cuando: escrita antes, «laPoliticaAbiertaDesdeAjustesVuelveAAjustesYDesdeAcercaDeAAcercaDe» pasa en el moto g84; la fila es una `MakiNavigationRow` sin `onClickLabel`, porque no sale de la app; `:app` navega a `PrivacyPolicyRoute` con `navigateInSettings` dentro de `onlyIfCurrent`

## Fase 15: La versión publicada en la app y las acciones de «Acerca de» en el ViewModel (bloque 4)

Al cerrar: al final de la política, «Ver la versión publicada» pide la dirección del entorno, se anuncia como abrir el navegador y, sin navegador, ofrece copiar la dirección; `AboutViewModel` pide el correo, la ficha y compartir con sus respaldos y su guardia.

- [x] **T78** Añadir al final de la política «Ver la versión publicada», anunciada como abrir el navegador
  - Requisitos: RF-005, RNF-001, RNF-002, D-04
  - Archivos: `…/settings-ui/document/LegalDocumentScreen.kt`, `…/settings-res/strings.xml` (`legal_policy_open_published` y `legal_policy_open_hint`), `…/androidTest/LegalDocumentTest.kt`
  - Hecho cuando: escritas antes y vistas fallar porque no hay fila, con `FakeExternalAppLauncher` cargado por `launchApp`, «verLaVersionPublicadaPideLaDireccionDelEntorno» (la esperada sale del `PublisherConfig` del grafo, no de un literal) y «verLaVersionPublicadaSeAnunciaComoAbrirElNavegador» (`SemanticsActions.OnClick` con la etiqueta «abrir el navegador», H-24) pasan en el moto g84; la fila es una `MakiNavigationRow` con `onClickLabel` que manda `OpenPublishedClicked`, solo en la política

- [x] **T79** Mostrar sin navegador la dirección publicada con «Copiar» y «Cerrar»
  - Requisitos: RF-016, D-07, D-20, A-16
  - Archivos: `…/settings-ui/external/CopyDialog.kt` (nuevo), `…/settings-ui/document/LegalDocumentRoute.kt`, `…/settings-ui/document/LegalDocumentScreen.kt`, `…/settings-res/strings.xml` (`external_missing_browser`, `external_copy`, `external_close` y `external_copied_address`), `…/androidTest/SettingsTestSupport.kt` (`ClipboardGuard`), `…/androidTest/LegalDocumentTest.kt`
  - Hecho cuando: escrita antes y vista fallar porque no hay diálogo, «sinNavegadorMuestraLaDireccionConCopiarYCerrarYCopiarLaDejaEnElPortapapeles» (el lanzador falso contesta `NoApp` a `https`) pasa en el moto g84; el diálogo es `MakiConfirmDialog` con «No hay ningún navegador», la dirección, «Copiar» y «Cerrar»; la Route copia con `LocalClipboard.setClipEntry` desde su `rememberCoroutineScope` y, solo con `SDK_INT <= 32`, enseña «Dirección copiada» en el `MakiSnackbarHost` de la pantalla; `git grep --untracked -n "LocalClipboardManager" -- feature` no devuelve nada; `ClipboardGuard` lee el portapapeles después de que la ventana tenga el foco y lo restaura, o lo vacía, en `@After` antes de cerrar la Activity

- [x] **T80** Pedir el correo desde el ViewModel de «Acerca de» y ofrecer copiar la dirección si falta la app
  - Requisitos: RF-006, RF-017, D-07
  - Archivos: `…/settings-ui/about/AboutContract.kt` (`copyDialog`, `ContactClicked`, `CopyConfirmed`, `CopyDismissed` y `CopyToClipboard`), `…/settings-ui/about/AboutViewModel.kt` (gana `OpenExternalUseCase`), `…/settings-ui-test/about/AboutViewModelTest.kt`
  - Hecho cuando: `AboutViewModelTest` pasa además con «sin correo abre el diálogo con la dirección», «Copiar con el correo emite copiar con Dirección copiada y cierra el diálogo» y «Cerrar cierra sin copiar»; el ViewModel pasa la acción a `ExternalActionsHandler`; `KoinGraphTest` sigue pasando con el constructor nuevo

- [x] **T81** Valorar y compartir desde el ViewModel de «Acerca de», con el enlace para copiar si la ficha no se abre
  - Requisitos: RF-007, RF-011, RF-021, D-07
  - Archivos: `…/settings-ui/about/AboutContract.kt` (`RateClicked` y `ShareClicked`), `…/settings-ui/about/AboutViewModel.kt`, `…/settings-ui-test/about/AboutViewModelTest.kt`
  - Hecho cuando: `AboutViewModelTest` pasa además con «sin tienda ni navegador abre el diálogo con el enlace», «Copiar el enlace de la ficha emite copiar con Enlace copiado» y «compartir entrega al lanzador el mensaje y el enlace web» (nueva; `ShareClicked(message)` llega a `FakeExternalAppLauncher` como `ShareText` con el mensaje y, en la línea siguiente, `https://play.google.com/store/apps/details?id=com.makisimi.app`)

- [x] **T82** Comprobar la guardia de 2 s al valorar
  - Requisitos: RF-007, D-07
  - Archivos: `…/settings-ui-test/about/AboutViewModelTest.kt`
  - Hecho cuando: con tiempo virtual, «Valorar pide la tienda una sola vez aunque se pulse dos veces» y «pasados dos segundos se puede valorar otra vez» pasan; de regresión de la T72: su rojo se enseña poniendo un momento `guardMillis` a 0

## Fase 16: Las acciones de «Acerca de» en el teléfono (bloque 4)

Al cerrar: «Enviar sugerencia o reportar un problema», «Valorar» y «Compartir» piden a otra app lo que dice la spec y se anuncian como acciones que abren otra app; dos toques en «Valorar» piden una sola vez; cuando falta la app se ofrece copiar; y el diálogo se lee con letra grande y cambia de tema sin cerrarse.

- [x] **T84** Añadir «Enviar sugerencia o reportar un problema» con el asunto de los recursos
  - Requisitos: RF-006, RNF-001, RNF-002, D-06, A-16
  - Archivos: `…/settings-ui/about/AboutAppScreen.kt` (la fila, con `onClickLabel` «abrir el correo»; el asunto con `about_contact_subject` y `contactDetail`), `…/settings-res/strings.xml` (`about_contact`, `about_contact_hint` y `about_contact_subject`), `…/androidTest/AboutTest.kt`
  - Hecho cuando: escritas antes y vistas fallar porque no hay fila, con `FakeExternalAppLauncher` cargado por `launchApp`, «enviarSugerenciaPideUnCorreoConElAsuntoDeLaVarianteYSinCuerpo» (a `PublisherConfig.contactEmail`, con el asunto formado con el `AppInfo` y el `DeviceModel` del grafo, « · dev · mock» incluido) y «lasFilasQueAbrenOtraAppAnuncianQueAppAbren» (`SemanticsActions.OnClick` con «abrir el correo»; la T133 y la T85 la amplían con sus filas) pasan en el moto g84

- [x] **T133** Añadir «Valorar», que pide la ficha en la tienda y si no la ficha web
  - Requisitos: RF-007, RF-018, RNF-001, D-06
  - Archivos: `…/settings-ui/about/AboutAppScreen.kt` (la fila, con `onClickLabel` «abrir la tienda»), `…/settings-res/strings.xml` (`about_rate` y `about_rate_hint`), `…/androidTest/AboutTest.kt`
  - Hecho cuando: escritas antes y vistas fallar porque no hay fila, «valorarPideLaFichaDeProduccionEnLaTienda» (`market://details?id=com.makisimi.app`), «sinTiendaValorarPideLaFichaWeb» (el lanzador contesta `NoApp` a `market` y `Opened` a `https`) y «lasFilasQueAbrenOtraAppAnuncianQueAppAbren», ampliada con «abrir la tienda», pasan en el moto g84

- [x] **T85** Añadir «Compartir» con el mensaje de los recursos
  - Requisitos: RF-011, RNF-001, D-06
  - Archivos: `…/settings-ui/about/AboutAppScreen.kt` (la fila, con `onClickLabel` «elegir con qué app compartir» y el mensaje `about_share_message`), `…/settings-res/strings.xml` (`about_share`, `about_share_hint` y `about_share_message`), `…/androidTest/AboutTest.kt`
  - Hecho cuando: escritas antes y vistas fallar porque no hay fila, «compartirEntregaElMensajeYElEnlaceEnLaLineaSiguiente» (el lanzador falso recibe `ShareText` con «Maki Simi: traduce a Lengua de Señas Peruana con un avatar» y, en la línea siguiente, `https://play.google.com/store/apps/details?id=com.makisimi.app`) y «lasFilasQueAbrenOtraAppAnuncianQueAppAbren», ampliada con «elegir con qué app compartir», pasan en el moto g84

- [x] **T86** Comprobar en el teléfono que dos toques seguidos en «Valorar» piden una sola vez
  - Requisitos: RF-007, D-07
  - Archivos: `…/androidTest/AboutTest.kt`
  - Hecho cuando: «dosToquesSeguidosEnValorarPidenUnaSolaVez» (los dos toques en un solo `performTouchInput`, con `mainClock.autoAdvance = false`; el lanzador falso recibe una sola petición) pasa en el moto g84; de caracterización de la T72 y la T133: su rojo se enseña poniendo un momento `guardMillis` a 0

- [x] **T88** Leer entero el diálogo de copiar al 200 %
  - Requisitos: RNF-001, D-17, D-20
  - Archivos: `…/androidTest/SettingsTestSupport.kt` (el ajuste del `font_scale` real del sistema, mudado desde `FontScaleTest`), `…/androidTest/FontScaleTest.kt`, `…/androidTest/AboutTest.kt`
  - Hecho cuando: «elDialogoDeCopiarConElEnlaceDeLaFichaSeLeeEntero» (con el `font_scale` real a 2,0 y el lanzador falso contestando `NoApp` a `market` y a `https`; restaurado en `@After`, y `adb shell settings get system font_scale` devuelve después el valor previo) pasa en el moto g84; de caracterización de la T87: su rojo se enseña fijando un momento `maxLines = 1` al texto del diálogo; `FontScaleTest` sigue pasando en el moto g84 con el ajuste mudado

- [x] **T134** Recolorear sin cerrarlo el diálogo de copiar cuando cambia el modo del teléfono
  - Requisitos: RNF-001, D-17, D-20
  - Archivos: `…/androidTest/AboutTest.kt`
  - Hecho cuando: «conElDialogoDeCopiarAbiertoElCambioDeModoDelTelefonoLoRecoloreaSinCerrarlo» («Sistema» y `setApplicationNightMode(MODE_NIGHT_YES)`, desde la API 31) pasa en el moto g84; de caracterización de la T87 y de D-17: su rojo se enseña cerrando un momento el diálogo cuando cambia `LocalConfiguration`

## Fase 17: «Licencias» y cierre del bloque 4

Al cerrar: «Acerca de» abre «Licencias», que lista cada componente con su autor y su licencia y abre el texto completo de las que lo exigen; un doble toque no apila dos textos; las cuatro pantallas mantienen la píldora en Ajustes, se leen al 130 % y al 200 %, y la suite pasa en todos los dispositivos.

- [x] **T90** Crear el ViewModel de «Licencias»
  - Requisitos: RF-008, D-03, P4
  - Archivos: `…/settings-ui/licenses/LicensesContract.kt`, `…/settings-ui/licenses/LicensesViewModel.kt`, `…/settings-ui-test/licenses/LicensesViewModelTest.kt`
  - Hecho cuando: `./gradlew :feature:settings:presentation:testDebugUnitTest --tests "*LicensesViewModelTest*"` pasa con «la lista sigue el orden de A-13», «pulsar la licencia de Nunito abre la OFL 1.1 y la de Koin, la Apache 2.0» y «Atrás emite volver» (nueva); el estado es una `ImmutableList`

- [x] **T91** Componer «Licencias» y crear su Route
  - Requisitos: RF-008, RNF-001, D-14
  - Archivos: `…/settings-ui/licenses/ThirdPartyLicensesScreen.kt`, `…/settings-ui/licenses/ThirdPartyLicensesRoute.kt`, `…/settings-ui/SettingsModule.kt`, `…/settings-ui/SettingsTestTags.kt` (`LICENSES`), `…/settings-res/strings.xml`
  - Hecho cuando: `./gradlew :feature:settings:presentation:compileDebugKotlin lint detekt` termina sin errores y `check_design_tokens.py` sin literales; la pantalla lleva `MakiTopBar` «Licencias» con «Volver a Acerca de», «Maki Simi usa estos componentes de terceros.» y, por componente, una `MakiNavigationRow` (nombre y «autor · licencia») que manda `LicenseClicked` si tiene texto en la app, o una `Column` fusionada con el mismo relleno y alto mínimo, sin `onClick`, sin `Role.Button` y sin chevrón si no (H-77); la Route traduce `NavigateBack` a `onBack` (`onOpenLicense` llega en la T93); `./gradlew :app:testMockDevDebugUnitTest --tests "*KoinGraphTest*"` pasa con «el grafo resuelve las pantallas de Ajustes» ampliada a `LicensesViewModel`; las vistas previas en claro y en oscuro compilan

- [x] **T92** Abrir «Licencias» desde «Acerca de» y listar los componentes
  - Requisitos: RF-008, RF-020, RNF-001
  - Archivos: `…/settings-ui/about/AboutAppScreen.kt` (la fila «Licencias»), `…/settings-ui/about/AboutAppRoute.kt` (`onOpenLicenses`), `…/settings-res/strings.xml` (`about_licenses`), `…/app/navigation/Routes.kt` (`LicensesRoute`, sin argumentos), `…/app/navigation/MainNavHost.kt`, `…/androidTest/LicensesTest.kt` (nueva)
  - Hecho cuando: escritas antes y vistas fallar porque no hay fila, «licenciasListaCadaComponenteConAutorYLicencia» (entre ellos «Nunito», de The Nunito Project Authors, con «SIL Open Font License 1.1») y «unComponenteSinTextoNoEsUnBotonYSeLeeConAutorYLicencia» pasan en el moto g84; la apertura navega con `navigateInSettings` dentro de `onlyIfCurrent`, y el Atrás de «Licencias» hace `popBackStack()` dentro de `onlyIfCurrent`

- [x] **T93** Leer el texto de una licencia desde «Licencias»
  - Requisitos: RF-008, RNF-003, D-03, D-04
  - Archivos: `…/settings-ui/licenses/ThirdPartyLicensesRoute.kt` (`onOpenLicense`), `…/app/navigation/Routes.kt` (`ApacheLicenseRoute` y `OflLicenseRoute`, sin argumentos), `…/app/navigation/MainNavHost.kt` (`OpenLicenseText` con un `when` exhaustivo), `…/androidTest/LicensesTest.kt`
  - Hecho cuando: escritas antes y vistas fallar porque el toque no navega, «pulsarNunitoAbreLaOflConSuAvisoDeCopyright» (el aviso «Copyright 2014 The Nunito Project Authors» y el texto de la OFL 1.1) y «unaFraseConComillasDeLaLicenciaSaleLiteral» (`"License" shall mean`, desde Koin, H-52) pasan en el moto g84; `OpenLicenseText` navega con `navigateInSettings` dentro de `onlyIfCurrent`, y el Atrás de cada texto hace `popBackStack()` dentro de `onlyIfCurrent`; `git grep --untracked -n "@Serializable" -- feature/settings` no devuelve nada

- [x] **T135** Comprobar que dos toques seguidos en una licencia abren un solo texto
  - Requisitos: RF-020, D-02
  - Archivos: `…/androidTest/SettingsNavigationTest.kt`
  - Hecho cuando: «dosToquesSeguidosEnUnaLicenciaAbrenUnSoloTextoYUnAtrasVuelveALicencias» (nueva; en la fila de Koin, los dos toques en un solo `performTouchInput` con `mainClock.autoAdvance = false`, y un solo Atrás vuelve a «Licencias») pasa en el moto g84; de caracterización de la T93: su rojo se enseña navegando un momento con `navigate` sin `launchSingleTop` y fuera de `onlyIfCurrent`

## Fase 18: Comprobaciones y página publicada (bloque 5)

Al cerrar: `tools/check_licenses.py` vigila la lista de licencias y el formato de los recursos legales; `scripts/export_privacy_policy.py` genera la página de la política, guarda las versiones publicadas y escribe la referencia con la que el teléfono compara la copia de la app.

- [x] **T97** Comprobar que cada librería de ejecución del catálogo tiene su entrada en «Licencias»
  - Requisitos: RNF-004, RF-008, D-13
  - Archivos: `tools/check_licenses.py` (nuevo), `tools/tests/test_check_licenses.py` (nueva), `tools/tests/fixtures/licenses/` (nuevo: un catálogo y un `ThirdPartyNotices.kt` mínimos)
  - Hecho cuando: `python -m unittest discover -s tools/tests -p "test_check_licenses.py"` pasa con «test_una_libreria_de_ejecucion_sin_entrada_termina_con_1_y_la_nombra», «test_los_plugins_las_de_prueba_y_los_bom_no_cuentan» y «test_el_catalogo_actual_termina_con_0»; lee `coveredCoordinates` con una expresión regular, como `check_remote_config.py`, y descarta lo que plan §3 enumera; `python tools/check_licenses.py` termina con 0 sobre el repositorio

- [x] **T98** Vigilar los escapes y los primeros caracteres de los recursos legales
  - Requisitos: RNF-003, RF-005, RF-008, D-04
  - Archivos: `tools/check_licenses.py`, `tools/tests/test_check_licenses.py`, `tools/tests/fixtures/licenses/`
  - Hecho cuando: `test_check_licenses.py` pasa además con «test_una_comilla_sin_escapar_en_un_recurso_legal_termina_con_1», «test_una_barra_o_una_comilla_ascii_en_la_politica_termina_con_1» y «test_un_elemento_que_empieza_por_arroba_o_interrogacion_termina_con_1» (nueva); `python tools/check_licenses.py` sigue terminando con 0 sobre los recursos reales, y desde aquí vigila también lo que comprobaban las búsquedas de la T68

- [x] **T99** Comprobar la fecha legible de la política y la copia de la OFL de las pruebas
  - Requisitos: RNF-003, RF-005, D-04
  - Archivos: `tools/check_licenses.py`, `tools/tests/test_check_licenses.py`, `tools/tests/fixtures/licenses/`
  - Hecho cuando: `test_check_licenses.py` pasa además con «test_la_fecha_legible_distinta_de_la_iso_termina_con_1» (con los nombres de los meses en español) y «test_una_ofl_de_las_pruebas_distinta_de_nunito_ofl_termina_con_1» (nueva); `python tools/check_licenses.py` sigue terminando con 0

- [x] **T100** [P] Generar la página de la política con el correo de prod
  - Requisitos: RNF-003, RNF-005, D-04, A-02
  - Archivos: `scripts/export_privacy_policy.py` (nuevo), `tools/tests/test_export_privacy_policy.py` (nueva), `tools/tests/fixtures/privacy/` (nuevo: con «», ’, entidades XML y espacios dobles, sin escapes de Android)
  - Hecho cuando: `python -m unittest discover -s tools/tests -p "test_export_privacy_policy.py"` pasa con «test_el_html_lleva_el_titulo_la_fecha_legible_y_cada_apartado_en_orden», «test_la_marca_de_contacto_lleva_el_correo_de_prod_y_un_marcador_termina_con_2» y «test_una_marca_entre_llaves_sin_sustituir_termina_con_2_y_la_politica_real_no_lleva_ninguna»; el correo sale de `gradle.properties` o de `--contact`; `python scripts/export_privacy_policy.py` termina con 2 mientras `makisimi.prod.contactEmail` sea el marcador, y lo nombra

- [x] **T101** Guardar cada versión publicada y no dejar cambiarla sin fecha nueva
  - Requisitos: RNF-003, D-04, A-20
  - Archivos: `scripts/export_privacy_policy.py`, `tools/tests/test_export_privacy_policy.py`, `tools/tests/fixtures/privacy/` (una carpeta `docs/privacidad/` de prueba con una versión publicada)
  - Hecho cuando: `test_export_privacy_policy.py` pasa además con «test_una_version_publicada_con_otro_texto_o_con_otro_correo_termina_con_2» y «test_publicar_escribe_la_de_su_fecha_y_el_indice_solo_enlaza_las_publicadas»; `--publish` se niega con 2 si el archivo de la fecha existe con otro contenido; `git ls-files docs/privacidad` no devuelve nada (la 005 no publica ninguna versión)

- [x] **T102** Escribir la referencia de la política para las pruebas del teléfono y compararla en `LegalDocumentTest`
  - Requisitos: RNF-003, RF-005, D-04, A-20
  - Archivos: `scripts/export_privacy_policy.py`, `app/src/androidTest/assets/legal/privacy_policy.txt` (nuevo, lo escribe el script), `tools/tests/test_export_privacy_policy.py`, `…/androidTest/LegalDocumentTest.kt`
  - Hecho cuando: «test_la_referencia_de_las_pruebas_del_telefono_esta_al_dia» (lee el XML real y la referencia) pasa; el script escribe la referencia, un bloque por línea y con `{contacto}` sin sustituir, antes de comprobar el correo, así que queda al día también con el marcador; «losTextosLegalesSonIgualesASusReferencias» compara además `legal_policy_blocks` con `privacy_policy.txt` y pasa en el moto g84; cambiar una palabra de la política sin volver a ejecutar el script hace fallar las dos (se comprueba y se deshace)

- [x] **T103** Cerrar la fase con la suite en verde
  - Requisitos: RNF-003, RNF-004, D-04, D-13
  - Archivos: —
  - Hecho cuando: `python -m unittest discover -s tools/tests` pasa; `python tools/check_versions.py`, `check_design_tokens.py`, `python tools/check_remote_config.py`, `python tools/check_forbidden_imports.py` y `python tools/check_licenses.py` terminan con 0; `./gradlew test lint detekt` termina sin errores; `LegalDocumentTest` pasa en el moto g84; `validate.py --feature 005` sin errores; la implementación se detiene con la evidencia de la fase hasta el visto bueno

## Fase 19: Documentos (bloque 5)

Al cerrar: la arquitectura, el sistema de diseño, la analítica y la lista de publicación describen lo que dejó la 005, con lo que deben saber la 006, la 007 y la 010; y AGENTS.md conoce las dos herramientas nuevas.

- [x] **T104** Documentar la arquitectura de Ajustes y las herramientas nuevas
  - Requisitos: RF-008, RF-020, RNF-004, D-01, D-02, D-05, D-18, D-20
  - Archivos: `docs/arquitectura.md`, `AGENTS.md`
  - Hecho cuando: `docs/arquitectura.md` describe `:feature:settings:domain` y `:feature:settings:presentation`, los destinos de `SettingsGraph` con `navigateInSettings` y `onlyIfCurrent`, el puerto `ExternalAppLauncher` y su adaptador en `:app`, cómo una funcionalidad añade un apartado a Ajustes («Voz» de la 006 entre «Avatar» y «Privacidad», y las entradas de la 009 y la 010, D-18), y `SettingsTestSupport` (`launchApp` y su restauración, `resetSettings`, `ClipboardGuard`, el modo simulado del teléfono y el aviso del sistema al leer el portapapeles desde Android 12); lleva una nota para la 010: restaurar la copia de seguridad trae a otro teléfono el consentimiento concedido, porque DataStore entra en la copia (plan §8), y la 010 lo tiene en cuenta al decidir cuándo preguntar; el procedimiento de la T127 sigue ahí; AGENTS.md lista `python tools/check_licenses.py` entre las auditorías y `python scripts/export_privacy_policy.py` (con `--publish` al publicar) entre los comandos; `validate.py --feature 005` sin errores

- [x] **T105** [P] Documentar los componentes nuevos y las tarjetas de Ajustes en el sistema de diseño
  - Requisitos: RNF-001, RF-019, D-09, D-14
  - Archivos: `docs/diseno.md`
  - Hecho cuando: `docs/diseno.md` describe `MakiTopBar`, `MakiSectionHeader`, el `onClickLabel` de `MakiNavigationRow`, `MakiCard` pulsable y `MakiChoiceChips` en `FlowRow` (también en el encuadre y los modos de la 004); las esquinas de las cuatro tarjetas de Ajustes («Apariencia» `BottomStart`, «Avatar» `BottomEnd`, «Privacidad» `TopEnd` y «Acerca de» `TopStart`, plana en `primaryContainer`); los scrims de `colors.xml` como excepción, con su procedencia de AndroidX (H-46); y, como pendiente fuera de la 005, pasar la barra de la pantalla Avatar a `MakiTopBar`

- [x] **T106** [P] Documentar la analítica del tema y la lista de publicación de Firebase
  - Requisitos: RF-010, RNF-002, RNF-005, D-19, A-20
  - Archivos: `docs/firebase.md`
  - Hecho cuando: la tabla de Analytics gana `setting_changed` con `setting` `theme` y `setting_value` `system`, `light` o `dark` (la preferencia elegida, no el tema efectivo); el apartado del manifiesto nombra `google_analytics_automatic_screen_reporting_enabled=false`; «Permisos esperados en el manifiesto fusionado» dice que la funcionalidad que añada `RECORD_AUDIO` (006) o `CAMERA` (007) vuelve a contrastar con el manifiesto el apartado «Permisos» de la política (T69). Una sección «Lista de publicación» (nueva si aún no existe) lleva estos pasos: dar `makisimi.prod.privacyPolicyUrl` y `makisimi.prod.contactEmail`; fijar en la consola 2 meses de conservación de los datos de eventos; comprobar que la política describe exactamente las funciones del bundle; ejecutar `python scripts/export_privacy_policy.py --publish` y subir `docs/privacidad/` tal cual, sin borrar nada; rellenar el formulario de seguridad de los datos de Play a partir de la política, sin la solicitud de borrado; y declarar el público objetivo de acuerdo con «Edad»

- [x] **T107** Cerrar la fase con la suite en verde
  - Requisitos: RF-008, RF-010, RNF-004, D-14, D-19
  - Archivos: —
  - Hecho cuando: `./gradlew test lint detekt` termina sin errores; `python -m unittest discover -s tools/tests` y las cinco comprobaciones de `tools/` terminan con 0; `git diff --stat <base de la fase>..HEAD -- . ':!specs/005-ajustes-y-acerca-de'` solo muestra `docs/` y `AGENTS.md`; `validate.py --feature 005` sin errores; la implementación se detiene con la evidencia de la fase hasta el visto bueno

## Fase 23: Comprobaciones en dispositivo pendientes

Movidas aquí el 2026-10-23 a petición de David, para cerrar primero el código: son las tareas que solo reúnen evidencia en el teléfono o necesitan dispositivos que no se han ejecutado (los emuladores `maki_x86_64_api36`, `maki_x86_64_55in` y `maki_x86_64_api26`, el motor real, TalkBack o la compilación minimizada). Conservan su id y su texto; las partes que pedían el moto g84 ya pasaron (suite instrumentada 317 de 318, una saltada por su `assume`). Las fases 20, 21 y 22 quedaron vacías y se quitaron sus encabezados. La guardia del bundle de tienda de prod (T141) seguirá fallando mientras A-02 y A-17 usen los marcadores `example.com`: es lo previsto.

- [x] **T18** Cerrar el bloque 1 con la suite completa en verde
  - Requisitos: RF-001, RF-012, RNF-002, RNF-005, D-05, D-08, D-19
  - Archivos: las instrumentadas existentes que haya roto el bloque (solo esperas y estados de partida, nunca aserciones)
  - Hecho cuando: `./gradlew test lint detekt` y `./gradlew -p build-logic test` terminan sin errores; la suite instrumentada en los dos dispositivos termina en verde, con `MainActivityMockTest` sin cambios (nada visible cambió); `audit_security.py`, `audit_modules.py` y `python tools/check_forbidden_imports.py` terminan con 0; `validate.py --feature 005` sin errores; la implementación se detiene con la evidencia del bloque hasta el visto bueno

- [x] **T34** Bajar de línea los chips de elección en lugar de desplazarlos
  - Requisitos: RF-001, RNF-001, D-14
  - Archivos: `…/designsystem/components/MakiChoiceChips.kt`, `…/androidTest/MakiComponentsTest.kt` (casos de los chips de la 004 adaptados), `…/androidTest/FontScaleTest.kt` (solo si un caso de la 004 da por hecha la fila desplazable)
  - Hecho cuando: escrita antes, `MakiComponentsTest` pasa en el moto g84 con «losChipsBajanDeLineaAlDoscientosYSiguenSiendoUnGrupoDeRadio» y los casos de los chips de la 004, adaptados a `FlowRow` con `selectableGroup`; la firma no cambia; `AvatarSettingsTest` (encuadre y modos de la 004) pasa en el moto g84; el caso de la pantalla Avatar que la 004 añadió a `FontScaleTest` (su T70) pasa en el moto g84 y en `maki_x86_64_55in`, con el encuadre y los modos bajando de línea sin cortarse (alcance que el plan aceptó, D-14 y H-89)

- [x] **T35** Cerrar el bloque 3 con la suite en verde en los tres dispositivos
  - Requisitos: RF-001, RF-019, RNF-001, D-14
  - Archivos: las instrumentadas existentes que hayan roto los chips (solo esperas y estados de partida, nunca aserciones)
  - Hecho cuando: `./gradlew test lint detekt` y `python tools/check_design_tokens.py` terminan sin errores; la suite instrumentada en los dos dispositivos y en el de letra grande termina en verde; `validate.py --feature 005` sin errores; la implementación se detiene con la evidencia del bloque hasta el visto bueno

- [x] **T49** Cerrar la fase con la suite en verde en los dos dispositivos
  - Requisitos: RF-009, RF-019, RF-020, D-02, D-20
  - Archivos: las instrumentadas existentes que haya roto la sustitución del marcador (solo esperas y estados de partida, nunca aserciones)
  - Hecho cuando: `./gradlew test lint detekt` y `check_design_tokens.py` terminan sin errores; la suite instrumentada en los dos dispositivos termina en verde; `audit_modules.py` y `validate.py --feature 005` sin errores; la implementación se detiene con la evidencia de la fase hasta el visto bueno

- [x] **T44** Elegir el tema en «Apariencia» y verlo aplicado en menos de 1 s sin recrear la Activity
  - Requisitos: RF-001, RF-019, RNF-001, D-14, A-04
  - Archivos: `…/settings-ui/settings/components/AppearanceCard.kt`, `…/settings-ui/settings/AppSettingsScreen.kt`, `…/settings-ui/SettingsTestTags.kt` (`THEME`), `…/settings-res/strings.xml`, `…/androidTest/SettingsTest.kt`, `…/androidTest/MainActivityMockTest.kt`
  - Hecho cuando: escritas antes y vistas fallar porque no hay «Oscuro», pasan en el moto g84 dos pruebas. La primera es «elegirOscuroPintaLaAppEnOscuroEnMenosDeUnSegundoSinRecrearLaActividad»: con el teléfono simulado en claro, espera con `waitUntil` a que el píxel de fondo de `captureToImage` sea el `background` oscuro de `MakiTheme`, «Oscuro» queda marcado y la instancia de la Activity es la misma, con un plazo de 1 000 ms. La segunda es «ajustesMuestraAvatarYAcercaDe…», ampliada con «Apariencia» como primera tarjeta. La primera pasa también en `maki_x86_64_api36`, con un plazo de 3 000 ms, y escribe el tiempo medido en logcat con la etiqueta `SettingsTest` (`adb logcat -d -s SettingsTest`), que va a la evidencia de la fase. «Apariencia» es `MakiCard` `BottomStart` con `MakiSectionHeader`, «Tema» y `MakiChoiceChips` Claro, Oscuro y Sistema, sin ninguno marcado con `Loading`, que mandan `ThemeSelected`; las vistas previas en claro y en oscuro compilan

- [x] **T125** Cerrar la fase con la suite en verde en los dos dispositivos
  - Requisitos: RF-001, RF-002, RF-013, RF-014, RF-019, RNF-001, D-17
  - Archivos: las instrumentadas existentes que hayan roto las tarjetas nuevas (solo esperas y estados de partida, nunca aserciones)
  - Hecho cuando: `./gradlew test lint detekt` y `check_design_tokens.py` terminan sin errores; la suite instrumentada en los dos dispositivos termina en verde; `validate.py --feature 005` sin errores; la implementación se detiene con la evidencia de la fase hasta el visto bueno

- [x] **T55** Fijar las barras del sistema con el tema efectivo
  - Requisitos: RF-001, D-09, A-12, A-19
  - Archivos: `…/app/ui/SystemBarsTheme.kt` (nuevo: `applySystemBars(dark)`), `…/app/MainActivity.kt`, `app/src/main/res/values/colors.xml` (`system_bar_scrim_light` y `system_bar_scrim_dark`, los de AndroidX), `…/androidTest/SystemThemeTest.kt` (nueva)
  - Hecho cuando: escritas antes y vistas fallar con el `enableEdgeToEdge()` único de hoy, «conElTelefonoEnClaroYOscuroElegidoLosIconosDeLasBarrasSonClaros» y «conClaroElegidoLosIconosDeLasBarrasSonOscuros» (esta con el teléfono simulado en oscuro) pasan en el moto g84 y en `maki_x86_64_api36`, leyendo `WindowCompat.getInsetsController(window, decorView)` (en `maki_x86_64_api26` la pasa la T57, con la barra de navegación incluida, H-105); `MainActivity` observa `resolvedTheme` sin nulos y sin repetir; `git grep --untracked -n "setApplicationNightMode" -- app/src/main feature core` no devuelve nada (la app no fija el modo noche, D-09)

- [x] **T56** Ver oscuro el primer fotograma con «Oscuro» guardado
  - Requisitos: RF-001, D-09
  - Archivos: `…/androidTest/SystemThemeTest.kt`
  - Hecho cuando: «conOscuroGuardadoElPrimerFotogramaDelContenidoYaEsOscuro» (la preferencia escrita antes de lanzar y, con `mainClock.autoAdvance = false`, el primer fotograma compuesto del contenido) pasa en el moto g84 y en `maki_x86_64_api36` (en `maki_x86_64_api26`, en la T57); de regresión de la T08: su rojo se enseña quitando un momento `preference == null` de `holdsSplash`

- [x] **T57** Cerrar la fase con la suite en verde, también en Android 8.0
  - Requisitos: RF-001, RF-002, RF-013, RF-014, RNF-001, D-09, D-20
  - Archivos: las instrumentadas existentes que haya roto la fase (solo esperas y estados de partida, nunca aserciones)
  - Hecho cuando: `./gradlew test lint detekt` termina sin errores; la suite instrumentada en los dos dispositivos termina en verde y `SystemThemeTest` pasa en `maki_x86_64_api26` («conClaroElegidoLosIconosDeLasBarrasSonOscuros», con la barra de navegación incluida, y «conOscuroGuardadoElPrimerFotogramaDelContenidoYaEsOscuro»; las que simulan el teléfono, saltadas con su motivo); `validate.py --feature 005` sin errores; la implementación se detiene con la evidencia de la fase hasta el visto bueno

- [x] **T63** Cerrar la fase con la suite en verde en los dos dispositivos
  - Requisitos: RF-004, RF-015, RF-019, D-12
  - Archivos: las instrumentadas existentes que haya roto la fase (solo esperas y estados de partida, nunca aserciones)
  - Hecho cuando: `./gradlew test lint detekt` termina sin errores; la suite instrumentada en los dos dispositivos termina en verde; `validate.py --feature 005` sin errores; la implementación se detiene con la evidencia de la fase hasta el visto bueno

- [x] **T77** Cerrar la fase con la suite en verde en los dos dispositivos
  - Requisitos: RF-003, RF-005, RF-020, D-03, D-04
  - Archivos: las instrumentadas existentes que haya roto la fase (solo esperas y estados de partida, nunca aserciones)
  - Hecho cuando: `./gradlew test lint detekt` termina sin errores; la suite instrumentada en los dos dispositivos termina en verde; `validate.py --feature 005` sin errores; la implementación se detiene con la evidencia de la fase hasta el visto bueno

- [x] **T83** Cerrar la fase con la suite en verde en los dos dispositivos
  - Requisitos: RF-005, RF-006, RF-007, RF-011, RF-016, RF-017, RF-021, D-07
  - Archivos: las instrumentadas existentes que haya roto la fase (solo esperas y estados de partida, nunca aserciones)
  - Hecho cuando: `./gradlew test lint detekt` termina sin errores; la suite instrumentada en los dos dispositivos termina en verde; `validate.py --feature 005` sin errores; la implementación se detiene con la evidencia de la fase hasta el visto bueno

- [x] **T87** Ofrecer en el teléfono copiar la dirección o el enlace cuando falta la app
  - Requisitos: RF-017, RF-021, D-07, A-16
  - Archivos: `…/settings-ui/about/AboutAppRoute.kt` (copiar con `LocalClipboard` y el aviso hasta Android 12), `…/settings-ui/about/AboutAppScreen.kt` (`CopyDialog`), `…/settings-res/strings.xml` (`external_missing_mail`, `external_missing_store` y `external_copied_link`), `…/androidTest/AboutTest.kt`, `specs/005-ajustes-y-acerca-de/plan.md` (§4, fila de RF-021)
  - Hecho cuando: escritas antes y vistas fallar porque «Acerca de» no tiene diálogo, con `ClipboardGuard`, pasan tres pruebas. «sinAppDeCorreoMuestraLaDireccionYCopiarLaDejaEnElPortapapeles» es la primera. La segunda es «sinTiendaNiNavegadorValorarMuestraElEnlaceYCopiarLoDejaEnElPortapapeles», que sustituye a «sinTiendaNiNavegadorValorarMuestraElEnlaceParaCopiar»: pulsa «Copiar» y lee en el portapapeles `https://play.google.com/store/apps/details?id=com.makisimi.app`, como pide el escenario de RF-021; plan §4 cambia el nombre en el mismo commit. La tercera es «copiarMuestraElAvisoPropioSoloHastaAndroid12», que comprueba los dos tipos: «Dirección copiada» con el correo y «Enlace copiado» con valorar. Las tres pasan en el moto g84, donde no hay aviso propio, y la tercera también en `maki_x86_64_api26`, con los dos avisos

- [x] **T89** Cerrar la fase con la suite en verde, también en Android 8.0
  - Requisitos: RF-006, RF-007, RF-011, RF-017, RF-018, RF-021, RNF-001
  - Archivos: las instrumentadas existentes que haya roto la fase (solo esperas y estados de partida, nunca aserciones)
  - Hecho cuando: `./gradlew test lint detekt` termina sin errores; la suite instrumentada en los dos dispositivos termina en verde, y `AboutTest` y `LegalDocumentTest` pasan en `maki_x86_64_api26` (la prueba del cambio de modo, saltada con su motivo); `validate.py --feature 005` sin errores; la implementación se detiene con la evidencia de la fase hasta el visto bueno

- [x] **T94** Mantener la sección y la pila en todas las pantallas de Ajustes
  - Requisitos: RF-020, D-02
  - Archivos: `…/androidTest/SettingsNavigationTest.kt`
  - Hecho cuando: «volverALaSeccionReabreLicenciasYAtrasVuelveAAcercaDeYAAjustes» y «cadaPantallaDeAjustesMantieneLaPildoraEnAjustes» (la política, «Acerca de», «Licencias» y el texto de una licencia, con `MainTestTags.dockItem` de Ajustes seleccionado, H-79) pasan en el moto g84 y en `maki_x86_64_api36`; de caracterización del grafo de la 004 y de la T48: su rojo se enseña sacando un momento `LicensesRoute` de `SettingsGraph`

- [x] **T95** Leer Ajustes, «Acerca de», «Licencias» y los documentos al 130 % y al 200 %
  - Requisitos: RNF-001
  - Archivos: `…/androidTest/FontScaleTest.kt`
  - Hecho cuando: «alCientoTreintaYAlDoscientosAjustesNoCortaElTemaNiPasaBajoLaPildora» (el selector de tema baja de línea en vez de cortarse) y «alCientoTreintaYAlDoscientosAcercaDeLicenciasYLosDocumentosSeLeenEnteros» pasan en el moto g84 y en `maki_x86_64_55in`, por `LocalDensity`, sin texto cortado ni superpuesto y por encima de la píldora; de caracterización de las pantallas de la T43 a la T93: su rojo se enseña fijando un momento un alto a la tarjeta «Apariencia» y a una fila de «Licencias»

- [x] **T96** Cerrar el bloque 4 con la suite completa en todos los dispositivos
  - Requisitos: RF-001, RF-002, RF-003, RF-004, RF-005, RF-008, RF-009, RF-019, RF-020, RNF-001, D-02, D-11, D-20
  - Archivos: las instrumentadas existentes que haya roto el bloque (solo esperas y estados de partida, nunca aserciones)
  - Hecho cuando: `./gradlew test lint detekt` termina sin errores; la suite instrumentada en los dos dispositivos, en el de letra grande y en Android 8.0 termina en verde; `audit_modules.py`, `python tools/check_forbidden_imports.py` y `check_design_tokens.py` terminan con 0; `git grep --untracked -n "AnalyticsTracker" -- feature/settings/presentation/src/main` no devuelve nada (D-11: ningún ViewModel de la feature registra); `validate.py --feature 005` sin errores; la implementación se detiene con la evidencia del bloque hasta el visto bueno

- [x] **T108** Capturar las cuatro pantallas en claro y en oscuro con el motor real
  - Requisitos: RF-019, RF-004, RF-005, RF-008, RNF-001, A-04
  - Archivos: `specs/005-ajustes-y-acerca-de/evidencia.md`, `specs/005-ajustes-y-acerca-de/evidencia/`
  - Hecho cuando: antes de empezar, `test -d core/unity/unityLibrary && test -f app/google-services.json` termina con 0 (si no, la tarea se para); con `unityDevDebug` en el moto g84, `evidencia.md` recoge en claro y en oscuro, elegidos en la app, cinco pantallas: Ajustes junto a `specs/012-identidad-visual/bocetos/Ajustes.dc.html` (sin la tarjeta del avatar actual, la velocidad ni el encuadre, A-04), «Acerca de», «Licencias», la política y el texto de Apache 2.0. Lleva también la lista de diferencias con el boceto para la revisión de David y una captura de la pantalla Avatar de la 004 con la letra del sistema al 200 % (`adb shell settings put system font_scale 2.0`, devuelto después al valor previo), con el encuadre y los modos bajando de línea (D-14)

- [x] **T109** Cambiar el tema con una frase en curso y el motor real, y arrancar en frío con «Oscuro»
  - Requisitos: RF-001, D-09, A-19
  - Archivos: `specs/005-ajustes-y-acerca-de/evidencia.md`, `specs/005-ajustes-y-acerca-de/evidencia/`
  - Hecho cuando: con `unityDevDebug` en el moto g84 y una frase en curso, se pasa por Claro, Oscuro y Sistema y después se cambia el modo del teléfono con `adb shell cmd uimode night yes` y `no`; el modo se apunta antes con `adb shell cmd uimode night`, se devuelve al terminar y se comprueba. La frase no se corta (grabación). En cada paso, el extracto de `adb shell dumpsys window windows` de la ventana de Maki Simi muestra `statusBars` y `navigationBars` entre los tipos visibles y la apariencia de las barras: `APPEARANCE_LIGHT_STATUS_BARS` y `APPEARANCE_LIGHT_NAVIGATION_BARS` presentes con el tema claro y ausentes con el oscuro; las capturas lo confirman. Un arranque en frío con «Oscuro» (`adb shell am force-stop com.makisimi.app.dev` y abrir), grabado con `screenrecord`, muestra oscura la primera pantalla de la app

- [x] **T110** Abrir Ajustes y los documentos en la compilación minimizada
  - Requisitos: RF-020, RF-005, RF-008, D-03
  - Archivos: `specs/005-ajustes-y-acerca-de/evidencia.md`, `specs/005-ajustes-y-acerca-de/evidencia/`
  - Hecho cuando: `adb logcat -b crash -c` antes de instalar; `./gradlew :app:assembleMockDevRelease`, firmada con la clave de depuración e instalada en el moto g84, abre Ajustes, la política, «Licencias», el texto de Apache 2.0 y el de Nunito (OFL) y vuelve con Atrás sin cerrarse (capturas); `adb logcat -b crash -d` no muestra nada de `com.makisimi.app.dev`

- [x] **T111** Recorrer las cuatro pantallas con TalkBack
  - Requisitos: RNF-001
  - Archivos: `specs/005-ajustes-y-acerca-de/evidencia.md`, `specs/005-ajustes-y-acerca-de/evidencia/`
  - Hecho cuando: `evidencia.md` recoge el guion, quién lo ejecutó (David o, por delegación, el agente) y, por cada paso, lo anunciado, con una grabación `screenrecord` hecha con «Mostrar salida de voz» de TalkBack activado: los apartados como encabezados; el tema como un grupo de tres opciones con la marcada («Oscuro, seleccionado»); el interruptor con su nombre, su texto de apoyo y su estado; la tarjeta «Acerca de» y las filas como botones de un solo nodo; «Valorar, botón, toca dos veces para abrir la tienda», y lo mismo con el correo, compartir y «Ver la versión publicada»; un componente sin texto en «Licencias», sin papel de botón; TalkBack queda apagado al terminar

- [x] **T136** Cerrar la fase con la evidencia completa
  - Requisitos: RF-001, RF-019, RNF-001, D-09
  - Archivos: `specs/005-ajustes-y-acerca-de/evidencia.md`
  - Hecho cuando: `evidencia.md` enlaza cada captura, grabación y extracto de la fase; el modo del teléfono, el `font_scale` y TalkBack están como antes; `git status --short` no muestra nada fuera de `specs/005-ajustes-y-acerca-de/`; `./gradlew test lint detekt` y la suite instrumentada en el moto g84 terminan en verde; `validate.py --feature 005` sin errores; la implementación se detiene con la evidencia de la fase hasta el visto bueno

- [x] **T112** Abrir de verdad el correo
  - Requisitos: RF-006, RNF-002, A-14
  - Archivos: `specs/005-ajustes-y-acerca-de/evidencia.md`, `specs/005-ajustes-y-acerca-de/evidencia/`
  - Hecho cuando: antes de empezar, `test -d core/unity/unityLibrary && test -f app/google-services.json` termina con 0 (si no, la tarea se para); con `unityDevDebug` en el moto g84 (capturas), Gmail abre la redacción a `contacto@example.com` con el asunto «Maki Simi <versión> (<código>) · motorola moto g84 5G · dev · unity» y el cuerpo vacío, y otro cliente de correo si hay uno a mano; dos toques seguidos abren una sola redacción; y «redactar el correo, Inicio, icono de Maki Simi» deja constancia de lo que acepta plan §8 (grabación)

- [x] **T137** Abrir de verdad la ficha en Play Store
  - Requisitos: RF-007, A-14
  - Archivos: `specs/005-ajustes-y-acerca-de/evidencia.md`, `specs/005-ajustes-y-acerca-de/evidencia/`
  - Hecho cuando: con `unityDevDebug` en el moto g84, «Valorar» abre Play Store en `market://details?id=com.makisimi.app` (la ficha no existe antes de publicar, A-14), y dos toques seguidos la abren una sola vez (captura y grabación)

- [x] **T138** Abrir de verdad el selector de compartir
  - Requisitos: RF-011
  - Archivos: `specs/005-ajustes-y-acerca-de/evidencia.md`, `specs/005-ajustes-y-acerca-de/evidencia/`
  - Hecho cuando: con `unityDevDebug` en el moto g84, «Compartir» abre el selector del sistema, que recibe el mensaje y, en la línea siguiente, el enlace de la ficha (captura del texto en la app elegida), y dos toques seguidos lo abren una sola vez (grabación)

- [x] **T139** Abrir de verdad la versión publicada en el navegador
  - Requisitos: RF-005, RNF-002
  - Archivos: `specs/005-ajustes-y-acerca-de/evidencia.md`, `specs/005-ajustes-y-acerca-de/evidencia/`
  - Hecho cuando: con `unityDevDebug` en el moto g84, «Ver la versión publicada» abre el navegador en `https://example.com/maki-simi/privacidad`, y dos toques seguidos lo abren una sola vez (captura y grabación)

- [x] **T113** Volver a la app tras girar en otra app y tras cerrar el proceso
  - Requisitos: RF-020, D-02
  - Archivos: `specs/005-ajustes-y-acerca-de/evidencia.md`, `specs/005-ajustes-y-acerca-de/evidencia/`
  - Hecho cuando: con `unityDevDebug` en el moto g84, se gira el teléfono en el navegador que abre «Ver la versión publicada» y se vuelve: Maki Simi queda en vertical y en la misma pantalla, `adb shell pidof com.makisimi.app.dev` da el mismo número antes y después, y el escenario no muestra el indicador de carga del motor al volver (grabación desde antes de girar hasta después de volver). Después, `adb shell am kill com.makisimi.app.dev` con la app en segundo plano en «Licencias», en «Acerca de», en la política y en el texto de Apache 2.0, y volver, reabre cada vez la misma pantalla y el mismo documento (capturas antes y después). `adb shell settings get system accelerometer_rotation` da lo mismo antes y después: el giro automático queda como estaba

- [x] **T114** Cerrar la fase con la evidencia completa
  - Requisitos: RF-005, RF-006, RF-007, RF-011, RF-020, D-02
  - Archivos: `specs/005-ajustes-y-acerca-de/evidencia.md`
  - Hecho cuando: `evidencia.md` enlaza cada captura, grabación y extracto de la fase; el giro y las apps del teléfono están como antes; `git status --short` no muestra nada fuera de `specs/005-ajustes-y-acerca-de/`; `./gradlew test lint detekt` y la suite instrumentada en el moto g84 terminan en verde; `validate.py --feature 005` sin errores; la implementación se detiene con la evidencia de la fase hasta el visto bueno

- [x] **T115** Comprobar el arranque, las barras y los avisos de copia en Android 8.0
  - Requisitos: RF-001, RF-017, RF-021, RNF-001, A-19
  - Archivos: `specs/005-ajustes-y-acerca-de/evidencia.md`, `specs/005-ajustes-y-acerca-de/evidencia/`
  - Hecho cuando: antes de empezar, `test -d core/unity/unityLibrary && test -f app/google-services.json` termina con 0 (lo necesitan la T117 y la T140; si no, la tarea se para); con `mockDevDebug` en `maki_x86_64_api26`, `evidencia.md` recoge varias capturas y grabaciones. Un arranque en frío con «Oscuro», grabado con `screenrecord`, con la primera pantalla de la app oscura. «Sistema» en claro. Las barras con tres botones con «Claro» (iconos oscuros también en la barra de navegación) y con «Oscuro». Los dos avisos propios, «Dirección copiada» (correo) y «Enlace copiado» (valorar), con la letra del sistema al 200 % (`adb shell settings put system font_scale 2.0`, devuelto después al valor previo)

- [x] **T116** Comprobar en Android 8.0 los respaldos sin tienda, sin correo y sin navegador
  - Requisitos: RF-016, RF-017, RF-018, RF-021, A-14
  - Archivos: `specs/005-ajustes-y-acerca-de/evidencia.md`, `specs/005-ajustes-y-acerca-de/evidencia/`
  - Hecho cuando: en `maki_x86_64_api26` con `mockDevDebug`, `evidencia.md` recoge primero los manejadores que da `adb shell pm query-activities` (o `cmd package query-activities`) para `ACTION_VIEW` sobre `https://example.com/maki-simi/privacidad` y sobre `market://details?id=com.makisimi.app`, y para `ACTION_SENDTO` sobre `mailto:`. Después recoge cada respaldo. «Valorar» sin tienda abre la ficha web (RF-018). Con cada manejador de `mailto:` desactivado con `adb shell pm disable-user --user 0`, «Enviar sugerencia o reportar un problema» muestra la dirección con «Copiar» y «Cerrar» (RF-017). Con cada manejador de `https` desactivado también, «Valorar» muestra el enlace con «Copiar» y «Cerrar» (RF-021) y «Ver la versión publicada» muestra la dirección con «Copiar» y «Cerrar» (RF-016). Al terminar, `pm enable` de cada uno, y la misma consulta los muestra de vuelta. No se desactiva ninguna app del moto g84

- [x] **T117** Comprobar con el motor real que conceder solo deja los eventos automáticos y que el tema llega como `setting_changed`
  - Requisitos: RF-002, RF-010, RF-012, RNF-002, D-11, D-19, A-10
  - Archivos: `specs/005-ajustes-y-acerca-de/evidencia/analitica.sh` (nuevo: los pasos de `adb`, las marcas de tiempo y los filtros de logcat), `specs/005-ajustes-y-acerca-de/evidencia.md`, `specs/005-ajustes-y-acerca-de/evidencia/`
  - Hecho cuando: se usa `unityDevDebug` en el moto g84 con `adb shell setprop debug.firebase.analytics.app com.makisimi.app.dev`, `adb shell setprop log.tag.FA VERBOSE` y `adb shell setprop log.tag.FA-SVC VERBOSE`, el consentimiento desconocido y `adb logcat -c`. Se concede en Ajustes, el guion apunta la marca de tiempo y pasan 60 s sin tocar nada. Las líneas «Logging event» de `adb logcat -d -v time -s FA FA-SVC` posteriores a la marca solo nombran `first_open`, `session_start` o `user_engagement`, sin `app_opened` ni `setting_changed`. Después, elegir «Oscuro» y «Claro» deja dos `setting_changed` con `setting` `theme` y `setting_value` `dark` y `light`. Los extractos que saca `analitica.sh` y las capturas de DebugView quedan en `evidencia.md`

- [x] **T140** Comprobar con el motor real que tras desactivar la analítica no sale ningún evento ni ningún `screen_view`
  - Requisitos: RF-002, RF-012, RNF-002, D-11, D-19, A-07
  - Archivos: `specs/005-ajustes-y-acerca-de/evidencia/analitica.sh`, `specs/005-ajustes-y-acerca-de/evidencia.md`
  - Hecho cuando: siguiendo a la T117, se desactiva en Ajustes y el guion apunta la marca. Después se cambia el tema dos veces, se traduce una frase, se reproduce una seña del catálogo, se pasa por todas las secciones de la píldora y por Ajustes, «Acerca de», «Licencias» y la política, y se esperan 60 s. Las líneas «Logging event» posteriores a la marca salen vacías, y en toda la sesión de la T117 y de esta no hay ningún `screen_view` (D-19). `evidencia.md` enlaza la ejecución sin saltar de «desactivarYReactivarLaAnaliticaCambiaElIdentificadorDeLaInstalacion» (T54). Al terminar, `adb shell setprop debug.firebase.analytics.app .none.` y `adb shell pm clear com.makisimi.app.dev`; al abrir la app, Ajustes muestra «Compartir estadísticas de uso» desactivado y «Sistema» marcado (captura)

- [x] **T118** Leer la política y una licencia en modo avión
  - Requisitos: RNF-003, RF-005, RF-008, A-05, P9
  - Archivos: `specs/005-ajustes-y-acerca-de/evidencia.md`, `specs/005-ajustes-y-acerca-de/evidencia/`
  - Hecho cuando: con el moto g84 en modo avión (`adb shell cmd connectivity airplane-mode enable`, y `disable` al terminar, comprobado con `adb shell settings get global airplane_mode_on`), la política muestra su título, «Versión del …» y el primer apartado, y «Licencias» abre el texto de Nunito (capturas)

- [x] **T141** Comprobar la página de la política, la guardia del bundle de tienda y el assemble de prod con los marcadores
  - Requisitos: RNF-003, RNF-005, A-02, P9
  - Archivos: `specs/005-ajustes-y-acerca-de/evidencia.md`
  - Hecho cuando: `python scripts/export_privacy_policy.py` termina con 2 nombrando el correo marcador (si David ya dio el real, termina con 0 y comprueba la versión vigente); `./gradlew :app:bundleUnityProdRelease` falla con el mensaje de plan §5, que nombra las dos propiedades, y `./gradlew :app:assembleMockProdRelease` termina sin errores con los mismos marcadores; las tres salidas quedan en `evidencia.md`

- [x] **T119** Ejecutar la suite completa y todas las comprobaciones
  - Requisitos: RF-001, RF-002, RF-003, RF-004, RF-005, RF-006, RF-007, RF-008, RF-009, RF-010, RF-011, RF-012, RF-013, RF-014, RF-015, RF-016, RF-017, RF-018, RF-019, RF-020, RF-021, RNF-001, RNF-002, RNF-003, RNF-004, RNF-005
  - Archivos: `specs/005-ajustes-y-acerca-de/evidencia.md`
  - Hecho cuando: terminan todos con 0 `./gradlew test lint detekt`, `./gradlew -p build-logic test`, `./gradlew :core:database:connectedDebugAndroidTest`, la suite instrumentada en los dos dispositivos, `FontScaleTest` en el de letra grande, `SystemThemeTest`, `AboutTest` y `LegalDocumentTest` en Android 8.0 y `./gradlew :app:assembleUnityDevDebug`; también `python -m unittest discover -s tools/tests`, `python tools/check_versions.py`, `python tools/check_design_tokens.py`, `python tools/check_remote_config.py`, `python tools/check_forbidden_imports.py`, `python tools/check_licenses.py`, `python .claude/skills/android-architecture/scripts/audit_modules.py .` y `python .claude/skills/android-security/scripts/audit_security.py .`. `git diff --stat <base de la 005>..HEAD -- gradle/verification-metadata.xml gradle/libs.versions.toml` no muestra nada (sin dependencias nuevas, P7). En el manifiesto fusionado de `mockDevRelease`, los recuentos de `<uses-permission` y de `<queries>` son los que apuntó la T10. `evidencia.md` enlaza la T01, la T54, la T64, la T127 y las de certificación (de la T108 a la T118 y de la T136 a la T141). Lista además los pendientes de David: los valores de A-02, los nombres de A-17, la edad de 13 o 14 años de H-99, la conservación de 2 meses en la consola de Firebase (si no la comprobó), las capturas de A-04, la nota para la 010 sobre la copia de seguridad (T104) y las decisiones tomadas por delegación, entre ellas desglosar antes de certificar la 004 (T01). `python .claude/skills/sdd-workflow/scripts/validate.py --feature 005` termina sin errores; la implementación se detiene para la certificación

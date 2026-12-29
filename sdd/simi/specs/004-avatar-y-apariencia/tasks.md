# Tareas 004: Avatar y apariencia

> **Estado:** Aprobado
> **Aprobado:** 2026-10-22, por delegación de David, con su aprobación del 2026-10-24, con la versión 2.
> **Plan:** [plan.md](plan.md) · **Especificación:** [spec.md](spec.md)
> **Reordenación (2026-10-22):** a petición de David, para cerrar primero el código, las tareas que solo reúnen evidencia con el motor real o en un dispositivo y siguen pendientes pasan, con su número y su texto, a la fase 21, al final: las de las fases 8, 18, 19 y 20; la T108; la T73, cuya parte del manifiesto ya está en git pero no su comprobación en el teléfono; y las que piden además la suite en `maki_x86_64_api36` o en el de letra grande, o la revisión MVI en `evidencia.md` (T35, T57, T65, T70, T71, T112 y T72), cuyo código y cuyas pruebas en el moto g84 ya pasan. El encabezado de la fase 8 desaparece de su sitio (la fase 16 queda sin tareas) y el resto de fases conserva su número.
> **Versión 2 (2026-10-22):** pasa la auditoría del desglose del mismo día (cobertura y orden de las pruebas, tamaño y condiciones comprobables, método de la evidencia con el motor real): 35 hallazgos, 16 mayores y 19 menores, varios repetidos entre enfoques y ninguno bloqueante, todos resueltos en esta versión. Cambia sobre todo: una condición de entrada (la 003 y la 012 cerradas); la pantalla se construye por bloques, cada uno con su instrumentada escrita antes, después de la ruta y la entrada desde Ajustes (fases 13 y 14); entran las pruebas que faltaban (las combinaciones de D-01, las reglas de D-02 y D-04 sin prueba, el contraste de los componentes nuevos, el resguardo de la Route, Mateo y el fondo al arrancar, la escena tras restablecer, los chips de batería y el interruptor); las tareas grandes se parten con números nuevos (T83 a T123), sin renumerar, y las fases pasan de 14 a 20; y la evidencia con el motor real fija su método (protocolo de CPU, primer `SetAvatar` desde su entrega, manos con su mínimo y su máximo, arranque en frío antes y después, fotogramas y reactividad, TalkBack, analítica, P3 sin Unity y la variante release). Las notas que la auditoría pedía en el plan (§3, §5, D-02 y D-10) las escriben las tareas que hacen el cambio, en su mismo commit (T33, T34, T41, T85, T97 y T109), porque esta revisión solo toca `tasks.md`.
> **Versión 1 (2026-10-22):** primer desglose, sobre el plan aprobado (versión 3).

Convenciones de este desglose: los comandos se ejecutan desde la raíz del repositorio, en Git Bash; `./gradlew` es `.\gradlew` en PowerShell. Paquete base `com.makisimi`; las rutas de Kotlin siguen `<módulo>/src/main/kotlin/com/makisimi/<módulo>/` y las pruebas `<módulo>/src/test/kotlin/...` o `<módulo>/src/androidTest/kotlin/...`. Abreviaturas de rutas: `…/model/` es `core/model/src/main/kotlin/com/makisimi/core/model/`; `…/designsystem/`, `core/designsystem/src/main/kotlin/com/makisimi/core/designsystem/`; `…/avatar-domain/` y `…/avatar-domain-test/`, `feature/avatar/domain/src/main/kotlin/com/makisimi/feature/avatar/domain/` y `feature/avatar/domain/src/test/kotlin/com/makisimi/feature/avatar/domain/`; `…/avatar-presentation/` y `…/avatar-presentation-test/`, lo mismo bajo `feature/avatar/presentation/`; `…/app/`, `app/src/main/kotlin/com/makisimi/app/`; `…/androidTest/`, `app/src/androidTest/kotlin/com/makisimi/app/`.

Cada tarea que añade comportamiento escribe primero su prueba y la ve fallar por el motivo esperado antes de escribir el código (`06-implement.md`). Los nombres de las pruebas son los de la trazabilidad del plan (§4 y §9): en JVM, en español entre comillas invertidas; en las instrumentadas, la frase en camelCase. Los que el plan no fija los fija la tarea y van marcados «(nueva)». Una prueba que no puede fallar en la fase roja, porque el comportamiento ya existe o lo dejó una tarea anterior, va marcada «de regresión» o «de caracterización», y la tarea dice cómo se enseña su rojo: quitando un momento lo que la hace pasar, o con un valor provisional que no llega, que se retira antes de terminar. Así son, entre otras, las tareas que solo prueban lo que dejaron otras (T69, T70, T107, T110 y T112). Los filtros de una clase JVM van con `--tests` (`test` en los módulos JVM, `testDebugUnitTest` en las librerías Android, `testMockDevDebugUnitTest` en `:app`); los de una instrumentada, con `-Pandroid.testInstrumentationRunnerArguments.class=com.makisimi.app.<Clase>`, una clase por invocación.

Las instrumentadas corren con el flavor `mock`. Un AVD arrancado solo tiene el serial `emulator-5554`, así que se arrancan de uno en uno:

- moto g84 (navegación de tres botones): `ANDROID_SERIAL=ZT322JPN6C ./gradlew :app:connectedMockDevDebugAndroidTest`;
- `maki_x86_64_api36` (gestos): primero `adb -s emulator-5554 shell settings put secure show_ime_with_hard_keyboard 1` (lo necesitan `DockKeyboardTest` y las pruebas de teclado de la T112) y después `ANDROID_SERIAL=emulator-5554 ./gradlew :app:connectedMockDevDebugAndroidTest`;
- `maki_x86_64_55in` (letra grande): `ANDROID_SERIAL=emulator-5554 ./gradlew :app:connectedMockDevDebugAndroidTest -Pandroid.testInstrumentationRunnerArguments.class=com.makisimi.app.FontScaleTest`.

«La suite instrumentada en el moto g84» es el primer comando; «en los dos dispositivos», el primero y el segundo; «y en el de letra grande», además el tercero. Una clase sola añade su filtro al comando de su dispositivo. Las que tocan el motor o la apariencia llaman a `resetEngine()` y `resetAppearance()` de `AvatarTestSupport` en `@Before` y `@After` (plan §8). Las comprobaciones con el motor real usan `unityDevDebug` en el moto g84 y, donde se dice, `unityDevRelease`: `./gradlew :app:assembleUnityDevRelease`, firmada con la clave de depuración porque la variante release no declara firma (`apksigner sign --ks ~/.android/debug.keystore --ks-pass pass:android --ks-key-alias androiddebugkey --out <apk-firmado> <apk-sin-firmar>`) e instalada con `adb install -r`. Su evidencia, con los scripts que la sacan, queda en `specs/004-avatar-y-apariencia/evidencia.md` y `specs/004-avatar-y-apariencia/evidencia/`; en Git Bash, los comandos de `adb` con rutas del dispositivo llevan `MSYS_NO_PATHCONV=1`. «La base» de una fase es el commit anterior a su primera tarea, y la evidencia de la fase lo anota.

Toda tarea termina además, como pide AGENTS.md, con `./gradlew test lint detekt`, `python tools/check_design_tokens.py` y `python .claude/skills/sdd-workflow/scripts/validate.py --feature 004` sin errores. Se exceptúan, mientras dura su cambio local sin commit, las tareas de evidencia con el motor real (fases 8, 18, 19 y 20) cuyo cambio rompe a propósito alguna prueba (Ahorro, un avatar o un encuadre como valor de fábrica, un consentimiento concedido al arrancar): la suite la ejecuta, con esos cambios revertidos, la tarea que cierra la fase. Las pruebas JVM que rompe una tarea las arregla esa misma tarea; las de cierre solo ajustan instrumentadas existentes. Las tareas de preparación y de cierre citan la decisión (`D-NN`), la aclaración (`A-NN`) o el principio (`PN`) que las motiva. Sin disposiciones apaisadas (constitución §2).

**Condición de entrada:** antes de la T01, `python .claude/skills/sdd-workflow/scripts/status.py --feature 003` y `python .claude/skills/sdd-workflow/scripts/status.py --feature 012` muestran las dos «Etapa : cerrada (7/7)», y sobre `develop` `./gradlew test lint detekt` y la suite instrumentada en el moto g84 terminan en verde (`06-implement.md`, constitución §5). El 2026-10-22 las dos están en «verificar (6/7)», con todas sus tareas hechas y la certificación en curso. La 004 parte de lo que dejan: la T34 edita `CatalogViewModel` y su prueba (003 T42 y T45) y anota bajo la 003 D-12 que reescribió la 003 T49; la T64 sigue el `@After` de `CatalogEngineStatesTest` (003 T45); la T109 anota bajo 012 D-07; y la T70 amplía `ThemeIdentityTest` y `FontScaleTest`, que tocó la 012 T58. Si la certificación de la 003 o de la 012 cambia alguno de esos archivos, la tarea parte de su versión nueva.

**Orden (plan §3, «Bloques»):** las fases 1 y 2 son el bloque 1 (puerto, preferencias y adaptadores, sin cambio visible); de la 3 a la 7, el bloque 2 (el reductor de la vía, los casos de uso y la vía arrancada con la app; la fase 7 lo cierra con la suite completa en los dos dispositivos); la 8 es la exploración con el motor real del cierre del bloque 2, cuyas cifras y decisiones se anotan en el plan antes de empezar la 9; la 9 y la 10, el bloque 3 (sistema de diseño); de la 11 a la 16, el bloque 4 (ViewModel, pantalla, navegación, escena de color, arranque y avisos); de la 17 a la 20, el bloque 5 (motor real, documentos y certificación). **Pausas:** cada fase termina con una tarea que ejecuta la suite y detiene la implementación con la tabla de evidencia de `06-implement.md` hasta el visto bueno. Las fases que solo tocan módulos JVM cierran con la suite JVM, el lint y la compilación de la app; las que tocan adaptadores, el sistema de diseño o `:app`, también con la suite instrumentada; las de evidencia con el motor real (8, 18, 19 y 20), con sus cambios locales revertidos, `git status --short` sin nada fuera de `specs/` y la suite que diga su tarea de cierre.

## Fase 1: Tipos y preferencias de la apariencia (bloque 1)

Al cerrar: `:core:model` tiene los tipos de la apariencia, DataStore guarda los seis valores nuevos, restablece en una sola edición y ninguna escritura lanza. Nada cambia para el usuario.

- [x] **T01** Añadir a `:core:model` los tipos de la apariencia y los campos nuevos del estado del motor
  - Requisitos: RF-005, RF-006, RF-007, RF-008, D-13, D-15, P1
  - Archivos: `…/model/preferences/AvatarAppearance.kt` (nuevo: `SceneBackground`, `IdleMotionPreference`, `BrightnessPercent`, `PerformanceMode`, `AppearanceDefaults` y los `toEngine()` de §5), `…/model/signavatar/SignAvatarModels.kt` (`IdleMotion`, `FrameRates` y los tres campos de `SignAvatarState`), `core/model/src/test/kotlin/com/makisimi/core/model/preferences/AvatarAppearanceTest.kt` (nueva)
  - Hecho cuando: `./gradlew :core:model:test` pasa con «la intensidad admite de 0 a 100 en pasos de 10», «el brillo admite de 50 a 150 en pasos de 10 y viaja al motor dividido entre 100» (nueva) y «Normal, Ahorro y Fluido dan 10 y 60, 5 y 30, 15 y 90»; `SceneBackground.fromWire` devuelve nulo ante un valor desconocido; `SignAvatarState` gana `brightness = 1f`, `idleMotion` activa con intensidad 1 y `frameRates` 10 y 60, con el KDoc «solo el simulado los rellena» de §5; `./gradlew :app:assembleMockDevDebug` compila

- [x] **T02** Codificar el avatar, el fondo, la vida en reposo, el brillo y el modo, con el valor de fábrica ante lo inválido
  - Requisitos: RF-002, RF-005, RF-006, RF-007, RF-008, D-15, A-18
  - Archivos: `core/datastore/src/main/kotlin/com/makisimi/core/datastore/PreferenceCodecs.kt`, `core/datastore/src/test/kotlin/com/makisimi/core/datastore/PreferenceCodecsTest.kt`
  - Hecho cuando: `./gradlew :core:datastore:testDebugUnitTest --tests "*PreferenceCodecsTest*"` pasa con «una intensidad fuera de rango vale 100» (-10 y 110), «un brillo fuera de paso vale 100» (125), «una intensidad fuera de paso y un brillo fuera de rango valen el de fábrica» (nueva; 45, y 40 y 160: completa D-15), «un modo desconocido vale Normal», «un fondo desconocido vale el de la app», «un id de avatar vacío vale el predeterminado» y «cada valor admitido va y vuelve igual», y siguen pasando las existentes; las cadenas son las de la tabla de plan §6 y un valor inválido no avisa ni registra

- [x] **T03** Guardar en DataStore las cinco preferencias nuevas y exponerlas en el puerto y en su fake
  - Requisitos: RF-002, RF-004, RF-005, RF-006, RF-007, RF-008, A-25
  - Archivos: `…/model/preferences/UserPreferencesRepository.kt`, `core/datastore/src/main/kotlin/com/makisimi/core/datastore/DataStoreUserPreferencesRepository.kt`, `core/testing/src/main/kotlin/com/makisimi/core/testing/FakeUserPreferencesRepository.kt`, `core/datastore/src/test/kotlin/com/makisimi/core/datastore/DataStoreUserPreferencesRepositoryTest.kt`
  - Hecho cuando: `./gradlew :core:datastore:testDebugUnitTest --tests "*DataStoreUserPreferencesRepositoryTest*"` pasa con «el avatar elegido sobrevive al reabrir» y «cada ajuste nuevo sobrevive al reabrir»; las claves nuevas son `avatar_id`, `scene_background`, `idle_motion_enabled`, `idle_motion_intensity`, `brightness` y `performance_mode`, cada flujo lleva `distinctUntilChanged` y `setAvatarId(null)` borra `avatar_id`; el fake tiene un `MutableStateFlow` por preferencia nueva y `./gradlew :core:testing:compileKotlin` compila; los comentarios «004, A-05» del puerto dicen «spec 002, A-05» (A-25)

- [x] **T04** Restablecer la apariencia en una sola edición sin tocar la velocidad
  - Requisitos: RF-012
  - Archivos: `…/model/preferences/UserPreferencesRepository.kt`, `core/datastore/src/main/kotlin/com/makisimi/core/datastore/DataStoreUserPreferencesRepository.kt`, `core/testing/src/main/kotlin/com/makisimi/core/testing/FakeUserPreferencesRepository.kt`, `core/datastore/src/test/kotlin/com/makisimi/core/datastore/DataStoreUserPreferencesRepositoryTest.kt`
  - Hecho cuando: `./gradlew :core:datastore:testDebugUnitTest --tests "*DataStoreUserPreferencesRepositoryTest*"` pasa con «restablecer escribe los valores de fábrica en una edición y no toca la velocidad»: una sola `edit` borra `avatar_id` y deja `framing` en `full`, `scene_background` en `app`, la vida en reposo activa al 100 %, el brillo en 100 y el modo en `normal`, y `playback_speed` sigue igual; el fake hace lo mismo sobre sus flujos

- [x] **T05** Hacer que ninguna escritura de preferencias lance y dar al fake `failWrites` y `holdWrites`
  - Requisitos: RF-003, RF-010, D-18, P6
  - Archivos: `…/model/preferences/UserPreferencesRepository.kt` (KDoc), `core/datastore/src/main/kotlin/com/makisimi/core/datastore/DataStoreUserPreferencesRepository.kt`, `core/testing/src/main/kotlin/com/makisimi/core/testing/FakeUserPreferencesRepository.kt`, `core/datastore/src/test/kotlin/com/makisimi/core/datastore/DataStoreUserPreferencesRepositoryTest.kt`, `core/testing/src/test/kotlin/com/makisimi/core/testing/FakesTest.kt`
  - Hecho cuando: «una escritura que falla no lanza y registra un error no fatal» pasa con un `DataStore` que lanza `IOException` al escribir, recorriendo las seis escrituras nuevas, `resetAppearance()` y las cinco existentes (`setTheme`, `setAnalyticsConsent`, `setPlaybackSpeed`, `setFraming` y `setAvatarHeader`): ninguna propaga, el flujo sigue con el valor anterior y `FakeAppLogger` recibe `logger.error(COMPONENT, "write", cause)` sin valores; `./gradlew :core:testing:test` pasa con «con failWrites las escrituras no cambian nada y con holdWrites esperan a soltarse» (nueva); el KDoc del puerto dice que ninguna escritura lanza (D-18)

- [x] **T06** Cerrar la fase con la suite en verde
  - Requisitos: RF-002, RF-012, D-15, D-18
  - Archivos: las instrumentadas existentes que hayan roto los tipos o el puerto (solo se ajustan esperas, nunca aserciones)
  - Hecho cuando: `./gradlew test lint detekt` termina sin errores; la suite instrumentada en el moto g84 termina en verde, incluida `UserPreferencesDataStoreTest`; `python tools/check_versions.py` y `python .claude/skills/sdd-workflow/scripts/validate.py --feature 004` sin errores; la implementación se detiene con la evidencia de la fase hasta el visto bueno

## Fase 2: Analítica y adaptadores del motor (bloque 1)

Al cerrar: la analítica sabe registrar los ajustes y la propiedad del avatar, los dos adaptadores entregan en orden de llegada lo que retienen, el simulado guarda en su estado lo que aplica y el fake del motor contesta dentro de la propia llamada. Para el usuario solo cambia que, con el simulado, cambiar de avatar durante una frase emite `stopped`, como el motor real.

- [x] **T07** [P] Registrar los cambios de ajuste y el restablecimiento con valores tipados
  - Requisitos: RF-013, D-12, A-20, P8
  - Archivos: `…/model/analytics/AnalyticsEvent.kt` (`SettingChanged`, `SettingChange` sellada y `AppearanceReset`), `core/analytics/src/main/kotlin/com/makisimi/core/analytics/AnalyticsEventMapper.kt`, `core/testing/src/main/kotlin/com/makisimi/core/testing/FakeAnalyticsTracker.kt`, `core/analytics/src/test/kotlin/com/makisimi/core/analytics/AnalyticsEventMapperTest.kt`
  - Hecho cuando: `./gradlew :core:analytics:testDebugUnitTest --tests "*AnalyticsEventMapperTest*"` pasa con «elegir Mateo viaja como setting_changed con setting avatar y setting_value SignAvatarIK_Ch31», «cada ajuste viaja con su setting_value estable» (la tabla de A-20 entera, construida por un `when` propio del mapper y sin el `wire` de la persistencia), «restablecer viaja como appearance_reset sin parámetros» y «ningún parámetro se llama value»; `FakeAnalyticsTracker.ALLOWED_PARAMETERS` y `parametersOf` admiten `setting` y `setting_value`

- [x] **T08** Añadir la propiedad de usuario `avatar_id`, tipada, al puerto de analítica y a sus tres implementaciones
  - Requisitos: RF-013, D-12, P8
  - Archivos: `…/model/analytics/AnalyticsTracker.kt` (`UserProperty` sellada con `Avatar(AvatarId)` y `setUserProperty(property)`), `core/analytics/src/main/kotlin/com/makisimi/core/analytics/AnalyticsEventMapper.kt`, `core/analytics/src/main/kotlin/com/makisimi/core/analytics/FirebaseAnalyticsTracker.kt`, `core/analytics/src/main/kotlin/com/makisimi/core/analytics/NoOpAnalyticsTracker.kt`, `core/testing/src/main/kotlin/com/makisimi/core/testing/FakeAnalyticsTracker.kt`, `core/analytics/src/test/kotlin/com/makisimi/core/analytics/AnalyticsEventMapperTest.kt`
  - Hecho cuando: `./gradlew :core:analytics:testDebugUnitTest --tests "*AnalyticsEventMapperTest*"` pasa con «la propiedad del avatar se llama avatar_id y lleva su id»; el nombre de la propiedad solo lo fija el mapper; `NoOpAnalyticsTracker.setUserProperty` no hace nada y `FakeAnalyticsTracker.userProperties` graba cada propiedad; `./gradlew :core:testing:compileKotlin :app:assembleMockDevDebug` compila

- [x] **T09** [P] Entregar en orden de llegada las órdenes que retienen los dos adaptadores
  - Requisitos: RF-009, D-17
  - Archivos: `…/model/signavatar/SignAvatarGateway.kt` (solo KDoc), `core/signavatar/src/main/kotlin/com/makisimi/core/signavatar/UnitySignAvatarGateway.kt`, `core/signavatar-mock/src/main/kotlin/com/makisimi/core/signavatar/mock/SimulatedSignAvatarGateway.kt`, `core/signavatar/src/test/kotlin/com/makisimi/core/signavatar/UnitySignAvatarGatewayTest.kt`, `core/signavatar-mock/src/test/kotlin/com/makisimi/core/signavatar/mock/SimulatedSignAvatarGatewayTest.kt`
  - Hecho cuando: `./gradlew :core:signavatar:testDebugUnitTest --tests "*UnitySignAvatarGatewayTest*" :core:signavatar-mock:test --tests "*SimulatedSignAvatarGatewayTest*"` pasa con «una orden pedida desde un colector del paso a listo sale detrás de la cola» en las dos clases (en la de Unity con `FakeUnityMessenger`; en las dos con un colector sin despacho que pide una orden al ver listo); además, solo en `UnitySignAvatarGatewayTest`, con «el paso a listo por status también envía la cola una vez» (nueva, de regresión: `dispatch` ya llama a `flushPending()` en cualquier paso de no listo a listo, así que pasa al escribirla; su rojo se enseña quitando un momento ese `flushPending()` del paso por `status`); y siguen pasando «encola las ordenes hasta ready y las envia en orden» y «las ordenes anteriores a ready salen solas al estar listo»; `send` y `whenReady` entregan directo solo con el motor listo y la cola vacía, y los dos siguen publicando listo antes de vaciarla; el KDoc del puerto lleva el texto del orden de llegada de §5; `protocol/` no cambia

- [x] **T10** Guardar en el estado del simulado el brillo, la vida en reposo y las tasas, y emitir `stopped` al cambiar de avatar durante una frase
  - Requisitos: RF-002, RF-007, D-13, A-18, A-32
  - Archivos: `core/signavatar-mock/src/main/kotlin/com/makisimi/core/signavatar/mock/SimulatedSignAvatarGateway.kt`, `core/signavatar-mock/src/test/kotlin/com/makisimi/core/signavatar/mock/SimulatedSignAvatarGatewayTest.kt`
  - Hecho cuando: `./gradlew :core:signavatar-mock:test --tests "*SimulatedSignAvatarGatewayTest*"` pasa con «el brillo, la vida en reposo y las tasas aceptados quedan en el estado» y «setAvatar durante una frase emite stopped y después avatarChanged», y siguen pasando «avisa listo en menos de 1 s con Lucia y los cuatro avatares» y «valores fuera de rango responden INVALID_VALUE y el catalogo NOT_READY»; `UnitySignAvatarGateway`, `SignAvatarEventJson` y `SignAvatarStateReducer` no rellenan los campos nuevos (A-32)

- [x] **T11** [P] Dejar que el fake del motor conteste un `setAvatar` dentro de la propia llamada
  - Requisitos: RF-009, D-01
  - Archivos: `core/testing/src/main/kotlin/com/makisimi/core/testing/FakeSignAvatarGateway.kt` (`onSetAvatar`), `core/testing/src/test/kotlin/com/makisimi/core/testing/FakesTest.kt`
  - Hecho cuando: `./gradlew :core:testing:test` pasa con «onSetAvatar contesta dentro de la propia llamada y la orden queda registrada» (nueva) y sigue pasando «el fake registra las ordenes recibidas y emite los eventos que se le piden»

- [x] **T12** Cerrar el bloque 1 con la suite en verde
  - Requisitos: RF-009, RF-013, D-12, D-13, D-17
  - Archivos: las instrumentadas existentes que hayan roto el orden de llegada o el `stopped` del simulado (solo se ajustan esperas, nunca aserciones)
  - Hecho cuando: `./gradlew test lint detekt` termina sin errores; la suite instrumentada en el moto g84 termina en verde, con `CatalogFlowTest`, `AvatarHeaderTest` y `TranslatorFlowTest` sin aserciones cambiadas: `git diff <base de la fase 1> -- app/src/androidTest/kotlin/com/makisimi/app/CatalogFlowTest.kt app/src/androidTest/kotlin/com/makisimi/app/AvatarHeaderTest.kt app/src/androidTest/kotlin/com/makisimi/app/TranslatorFlowTest.kt | grep -cE '^[+-].*assert'` da 0; `./gradlew :app:assembleUnityDevDebug` compila; `python tools/check_forbidden_imports.py` sin hallazgos; `validate.py --feature 004` sin errores; la implementación se detiene con la evidencia del bloque 1 hasta el visto bueno

## Fase 3: La vía única — arranque, cambios, vista previa y rechazos (bloque 2)

Al cerrar: existe `:feature:avatar:domain` con `EngineSettingsReducer`, puro e `internal`, que ya decide el orden del arranque, los cambios posteriores, los pasos de la vista previa y los rechazos (D-01, D-03 y D-04), probado con tablas en la JVM sin dispatchers. Nada se cablea todavía.

- [x] **T13** Crear `:feature:avatar:domain` con el reductor de la vía y el orden de la primera lectura
  - Requisitos: RF-002, RF-009, D-01, D-07, P1
  - Archivos: `settings.gradle.kts`, `feature/avatar/domain/build.gradle.kts` (nuevo, `makisimi.jvm.library`: `:core:model`, `:core:common`, `koin-core`; `:core:testing` en pruebas), `…/avatar-domain/EngineSettingsReducer.kt` (nuevo: `EngineSettingsState`, `SavedEngineSettings`, `EngineSettingsInput`, `EngineSettingsOutcome`, `EngineCommand`, `SettingWrite`, `AvatarDeadline`), `…/avatar-domain/SyncEngineSettingsUseCase.kt` (nuevo, por ahora solo con `EngineSettingsNotice` y `AvatarRetired`, que `EngineSettingsOutcome.notices` ya declara; la clase llega en la T28), `…/avatar-domain-test/EngineSettingsReducerTest.kt` (nueva)
  - Hecho cuando: `./gradlew :feature:avatar:domain:test --tests "*EngineSettingsReducerTest*"` pasa con «la primera lectura con todo guardado pide avatar, encuadre, vida en reposo, brillo y tasas en ese orden», «la primera lectura con Mateo guardado lo pide antes que el encuadre» y «con los valores de fábrica no manda SetAvatar»; `python .claude/skills/android-architecture/scripts/audit_modules.py .` termina con 0 errores

- [x] **T83** No repetir nada al pasar a listo y mandar una sola vez con el motor ya listo
  - Requisitos: RF-009, D-01
  - Archivos: `…/avatar-domain/EngineSettingsReducer.kt`, `…/avatar-domain-test/EngineSettingsReducerTest.kt`
  - Hecho cuando: `./gradlew :feature:avatar:domain:test --tests "*EngineSettingsReducerTest*"` pasa además con «al pasar a listo no vuelve a mandar ninguna orden» y «con el motor ya listo en la primera lectura cada orden sale una sola vez»

- [x] **T14** Mandar tras el arranque solo el encuadre y la vida en reposo que cambian
  - Requisitos: RF-004, RF-006, RF-015, D-01
  - Archivos: `…/avatar-domain/EngineSettingsReducer.kt`, `…/avatar-domain-test/EngineSettingsReducerTest.kt`
  - Hecho cuando: `./gradlew :feature:avatar:domain:test --tests "*EngineSettingsReducerTest*"` pasa además con «un encuadre guardado nuevo sale una sola vez», «la vida en reposo guardada viaja con enabled e intensidad entre 0 y 1» y «desactivada manda enabled falso con la intensidad guardada»

- [x] **T84** Mandar el modo y el brillo que cambian, y pedir la lista si el motor pasa a listo sin ella
  - Requisitos: RF-007, RF-008, RF-011, D-01
  - Archivos: `…/avatar-domain/EngineSettingsReducer.kt`, `…/avatar-domain-test/EngineSettingsReducerTest.kt`
  - Hecho cuando: `./gradlew :feature:avatar:domain:test --tests "*EngineSettingsReducerTest*"` pasa además con «elegir Ahorro manda reposo 5 y reproducción 30 una vez» con las tres filas del escenario esquema de RF-008 (Normal a Ahorro, Normal a Fluido y Ahorro a Normal), «un brillo guardado con el motor cargando se pide una vez y el paso a listo no lo repite» y «al pasar a listo sin lista pide los avatares»

- [x] **T15** Llevar por la vía los pasos de la vista previa sin repetirlos al soltar
  - Requisitos: RF-006, RF-007, RF-015, RNF-001, D-01, D-04, A-15
  - Archivos: `…/avatar-domain/AppearancePreviewChannel.kt` (nuevo: `AppearancePreview`, `PreviewControl` y el canal, `Channel(BUFFERED)` con `trySend` y `receiveAsFlow`), `…/avatar-domain/EngineSettingsReducer.kt`, `…/avatar-domain-test/EngineSettingsReducerTest.kt`
  - Hecho cuando: `./gradlew :feature:avatar:domain:test --tests "*EngineSettingsReducerTest*"` pasa además con «un paso de la vista previa sale una vez y al soltar no se repite» y «un Released que se cruza con la emisión del guardado no manda el valor viejo» (nueva; la primera combinación de D-01): `Released` descarta la vista previa de su control y manda el guardado leído solo si difiere de lo último enviado

- [x] **T16** Dejar el valor de fábrica ante un rechazo del brillo, la vida en reposo o las tasas
  - Requisitos: RF-010, D-01, D-03, A-26
  - Archivos: `…/avatar-domain/EngineSettingsReducer.kt`, `…/avatar-domain-test/EngineSettingsReducerTest.kt`
  - Hecho cuando: `./gradlew :feature:avatar:domain:test --tests "*EngineSettingsReducerTest*"` pasa además con «un brillo rechazado guarda y envía una vez el de fábrica y registra un error no fatal sin valores» (guardado 120 y rechazo de 1,3: escribe 100, sale 1,0 y el error es `setBrightness`), «una vida en reposo rechazada vuelve a la de fábrica», «unas tasas rechazadas vuelven a Normal», «un rechazo de un paso de la vista previa descarta la vista previa y deja el de fábrica», «un rechazo de un paso de la vista previa tras un envío de fábrica vuelve a mandar el de fábrica una sola vez» (nueva; la segunda combinación de D-01: el paso cuenta como otro valor enviado, así que su rechazo vuelve a aplicar D-03 una vez), «un segundo rechazo sin otro valor enviado no reintenta» y «un rechazo de otra orden no toca los ajustes» (incluido el de `SetSpeed`); ningún resultado de un rechazo lleva avisos

- [x] **T17** Cerrar la fase con la suite en verde
  - Requisitos: RF-009, RF-010, D-01, D-03, D-04
  - Archivos: —
  - Hecho cuando: `./gradlew test lint detekt` termina sin errores y `./gradlew :app:assembleMockDevDebug` compila; `python .claude/skills/android-architecture/scripts/audit_modules.py .` y `validate.py --feature 004` sin errores; la implementación se detiene con la evidencia de la fase hasta el visto bueno

## Fase 4: La vía única — el avatar (bloque 2)

Al cerrar: el reductor tiene las reglas del avatar de D-02: a lo sumo una orden en vuelo con su plazo, que solo cuenta con el motor listo, las respuestas atribuidas por orden de llegada, el avatar retirado (RF-003) por sus dos caminos, el `AVATAR_NOT_FOUND` de una elección y el restablecimiento, también con el motor cargando.

- [x] **T18** Elegir avatar con a lo sumo una orden en vuelo
  - Requisitos: RF-002, D-02, A-18
  - Archivos: `…/avatar-domain/EngineSettingsReducer.kt`, `…/avatar-domain-test/EngineSettingsReducerTest.kt`
  - Hecho cuando: `./gradlew :feature:avatar:domain:test --tests "*EngineSettingsReducerTest*"` pasa además con «elegir Mateo con el motor listo manda SetAvatar una vez y fija el plazo» y «dos elecciones seguidas mandan la primera y, al confirmarse, solo la última»

- [x] **T85** Liberar al vencer el plazo la orden de `SetAvatar` en vuelo
  - Requisitos: RF-002, D-01, D-02, A-18, A-31
  - Archivos: `…/avatar-domain/EngineSettingsReducer.kt`, `…/avatar-domain-test/EngineSettingsReducerTest.kt`, `specs/004-avatar-y-apariencia/plan.md` (D-02, una frase)
  - Hecho cuando: `./gradlew :feature:avatar:domain:test --tests "*EngineSettingsReducerTest*"` pasa además con «tras el plazo sin respuesta una elección vuelve al valor confirmado sin aviso ni registro», «el plazo de la orden de arranque no toca la preferencia ni avisa», «un plazo con un testigo que ya no es el vigente no hace nada», «el plazo que vence con otra elección pendiente no pisa la elección nueva y manda la última» (nueva; la tercera combinación de D-01: con Mateo en vuelo y Rosa elegida después, al vencer el plazo de Mateo la preferencia sigue en Rosa y sale `SetAvatar` de Rosa con su plazo) y «el plazo de la orden de arranque empieza al ver listo, no al pedirla» (nueva; D-02: con el motor cargando, el resultado de la primera lectura no pide plazo, y lo pide la entrada que ve listo); en el mismo commit, D-02 dice que al vencer el plazo de una elección se vuelve al valor confirmado solo si la preferencia sigue en el id vencido y que, si no, sale el último objetivo (A-18 y «nunca pisa una elección posterior»), decidido por delegación de David, con su aprobación del 2026-10-24

- [x] **T19** Atribuir las respuestas de `SetAvatar` por orden de llegada
  - Requisitos: RF-002, D-02, A-31
  - Archivos: `…/avatar-domain/EngineSettingsReducer.kt`, `…/avatar-domain-test/EngineSettingsReducerTest.kt`
  - Hecho cuando: `./gradlew :feature:avatar:domain:test --tests "*EngineSettingsReducerTest*"` pasa además con «las respuestas se atribuyen por orden de llegada a las órdenes sin respuesta, liberadas o no», «el avatarChanged tardío de una elección vencida la vuelve a guardar si no hubo otra elección», «el avatarChanged tardío de una elección vencida no pisa una elección posterior» y «un avatarChanged ajeno no consume ninguna orden»

- [x] **T20** Pasar al predeterminado y avisar una sola vez cuando la lista del motor ya no trae el avatar guardado
  - Requisitos: RF-003, D-02, A-13
  - Archivos: `…/avatar-domain/EngineSettingsReducer.kt`, `…/avatar-domain-test/EngineSettingsReducerTest.kt`
  - Hecho cuando: `./gradlew :feature:avatar:domain:test --tests "*EngineSettingsReducerTest*"` pasa además con «el avatar guardado que el motor no informa pasa al predeterminado y avisa una vez con su alias» y «con el motor ya listo en la primera lectura, el avatar retirado avisa una vez y no se pide»

- [x] **T86** Pasar al predeterminado y avisar una sola vez ante el `AVATAR_NOT_FOUND` de la orden de arranque
  - Requisitos: RF-003, D-02, A-13
  - Archivos: `…/avatar-domain/EngineSettingsReducer.kt`, `…/avatar-domain-test/EngineSettingsReducerTest.kt`
  - Hecho cuando: `./gradlew :feature:avatar:domain:test --tests "*EngineSettingsReducerTest*"` pasa además con «el AVATAR_NOT_FOUND del arranque pasa al predeterminado y avisa una vez», «el AVATAR_NOT_FOUND del arranque llega antes de ver listo y avisa una vez», «la lista y el error del mismo arranque avisan una sola vez» y «un AVATAR_NOT_FOUND tardío de la orden de arranque vencida avisa una vez»

- [x] **T87** Volver al valor confirmado sin avisar ante el `AVATAR_NOT_FOUND` de una elección
  - Requisitos: RF-002, RF-003, D-02
  - Archivos: `…/avatar-domain/EngineSettingsReducer.kt`, `…/avatar-domain-test/EngineSettingsReducerTest.kt`
  - Hecho cuando: `./gradlew :feature:avatar:domain:test --tests "*EngineSettingsReducerTest*"` pasa además con «AVATAR_NOT_FOUND tras elegir en la lista vuelve al valor confirmado, registra el error, pide la lista y no avisa» y «un AVATAR_NOT_FOUND tardío de una elección vencida solo registra y pide la lista» (nueva; D-02)

- [x] **T21** Restablecer mandando solo lo que cambió, también con el motor cargando
  - Requisitos: RF-012, RF-011, D-02, A-29, A-30
  - Archivos: `…/avatar-domain/EngineSettingsReducer.kt`, `…/avatar-domain-test/EngineSettingsReducerTest.kt`
  - Hecho cuando: `./gradlew :feature:avatar:domain:test --tests "*EngineSettingsReducerTest*"` pasa además con «restablecer manda solo lo que cambió y SetAvatar al predeterminado» (con las seis filas del escenario esquema de RF-012), «restablecer con el predeterminado ya en pantalla y una frase en curso no manda SetAvatar ni Stop», «restablecer con el motor cargando y Mateo guardado manda SetAvatar al predeterminado solo tras la respuesta de la orden de arranque» y «restablecer con el motor cargando y Mateo retirado no avisa»

- [x] **T22** Cerrar la fase con la suite en verde y todos los nombres del reductor
  - Requisitos: RF-002, RF-003, RF-012, D-01, D-02
  - Archivos: `specs/004-avatar-y-apariencia/evidencia/nombres-de-pruebas.py` (nuevo)
  - Hecho cuando: `./gradlew test lint detekt` termina sin errores; `python specs/004-avatar-y-apariencia/evidencia/nombres-de-pruebas.py EngineSettingsReducerTest feature/avatar/domain/src/test/kotlin/com/makisimi/feature/avatar/domain/EngineSettingsReducerTest.kt` (script de esta tarea: reúne los nombres entre comillas latinas que plan §4 da a la clase y los del «Hecho cuando» de cada tarea de este archivo que la nombra, y busca cada uno en el archivo de prueba, sin los caracteres que Kotlin no admite en esos nombres) sale con 0 y no lista ninguno ausente, incluidas las tres combinaciones de D-01 (T15, T16 y T85); `validate.py --feature 004` sin errores; la implementación se detiene con la evidencia de la fase hasta el visto bueno

## Fase 5: Casos de uso que leen el motor y la apariencia (bloque 2)

Al cerrar: los casos de uso con los que la pantalla Avatar lee la lista de avatares, los ajustes guardados, si el motor está listo y si está signando existen y se prueban con fakes en la JVM.

- [x] **T23** [P] Observar la lista de avatares con el predeterminado, el actual y el que está cambiando
  - Requisitos: RF-001, RF-002, D-02
  - Archivos: `…/avatar-domain/ObserveAvatarChoicesUseCase.kt` (nuevo, con `AvatarChoice` y `AvatarChoices`), `…/avatar-domain-test/ObserveAvatarChoicesUseCaseTest.kt` (nueva)
  - Hecho cuando: `./gradlew :feature:avatar:domain:test --tests "*ObserveAvatarChoicesUseCaseTest*"` pasa con «marca el predeterminado y el actual», «sin motor listo espera», «el elegido distinto del actual queda cambiando hasta avatarChanged», «con un solo avatar la fila es la actual» y «la lista se actualiza cuando el motor informa avatares»

- [x] **T24** [P] Observar los ajustes guardados que muestra la pantalla
  - Requisitos: RF-004, RF-005, RF-006, RF-007, RF-008
  - Archivos: `…/avatar-domain/ObserveAppearanceUseCase.kt` (con `Appearance`), `…/avatar-domain-test/ObserveAppearanceUseCaseTest.kt` (nueva)
  - Hecho cuando: `./gradlew :feature:avatar:domain:test --tests "*ObserveAppearanceUseCaseTest*"` pasa con «emite los ajustes guardados y cada cambio» (nueva)

- [x] **T25** [P] Saber si el motor está listo, sin contar ningún plazo
  - Requisitos: RF-011, D-16, A-27
  - Archivos: `…/avatar-domain/ObserveEngineReadyUseCase.kt`, `…/avatar-domain-test/ObserveEngineReadyUseCaseTest.kt` (nueva)
  - Hecho cuando: `./gradlew :feature:avatar:domain:test --tests "*ObserveEngineReadyUseCaseTest*"` pasa con «falso mientras carga y tras un fallo, verdadero al pasar a listo», que además avanza el tiempo virtual más allá de `ENGINE_READY_TIMEOUT_MILLIS` sin listo y sigue viendo falso, sin ninguna otra emisión (D-16)

- [x] **T88** [P] Saber si el motor está signando
  - Requisitos: RF-002, A-18
  - Archivos: `…/avatar-domain/ObservePlaybackActiveUseCase.kt`, `…/avatar-domain-test/ObservePlaybackActiveUseCaseTest.kt` (nueva)
  - Hecho cuando: `./gradlew :feature:avatar:domain:test --tests "*ObservePlaybackActiveUseCaseTest*"` pasa con «verdadero reproduciendo o en pausa y falso en reposo» (nueva)

- [x] **T89** Cerrar la fase con la suite en verde
  - Requisitos: RF-001, RF-011, D-16, A-18
  - Archivos: —
  - Hecho cuando: `./gradlew test lint detekt` termina sin errores y `./gradlew :app:assembleMockDevDebug` compila; `validate.py --feature 004` sin errores; la implementación se detiene con la evidencia de la fase hasta el visto bueno

## Fase 6: Casos de uso que guardan, previsualizan y registran (bloque 2)

Al cerrar: los casos de uso con los que la pantalla guarda, restablece, pasa la vista previa y registra la analítica existen y se prueban con fakes en la JVM; ninguno habla con el motor salvo para leerlo, y la vista previa solo pasa al canal con el motor listo.

- [x] **T90** [P] Guardar cada cambio de la apariencia sin hablar con el motor
  - Requisitos: RF-002, RF-004, RF-005, RF-006, RF-007, RF-008
  - Archivos: `…/avatar-domain/UpdateAppearanceUseCase.kt` (con `AppearanceChange`), `…/avatar-domain-test/UpdateAppearanceUseCaseTest.kt` (nueva)
  - Hecho cuando: `./gradlew :feature:avatar:domain:test --tests "*UpdateAppearanceUseCaseTest*"` pasa con «cada cambio guarda su preferencia» (nueva; los seis `AppearanceChange`, cada uno en su flujo de `FakeUserPreferencesRepository`); el caso de uso solo recibe `UserPreferencesRepository` (plan §5), así que no tiene cómo hablar con el motor

- [x] **T91** [P] Restablecer la apariencia en una sola edición
  - Requisitos: RF-012
  - Archivos: `…/avatar-domain/ResetAppearanceUseCase.kt`, `…/avatar-domain-test/ResetAppearanceUseCaseTest.kt` (nueva)
  - Hecho cuando: `./gradlew :feature:avatar:domain:test --tests "*ResetAppearanceUseCaseTest*"` pasa con «restablecer pide una sola edición y no toca la velocidad» (nueva)

- [x] **T92** [P] Pasar la vista previa al canal solo con el motor listo
  - Requisitos: RF-006, RF-007, RF-011, D-04, A-15
  - Archivos: `…/avatar-domain/PreviewAppearanceUseCase.kt`, `…/avatar-domain-test/PreviewAppearanceUseCaseTest.kt` (nueva)
  - Hecho cuando: `./gradlew :feature:avatar:domain:test --tests "*PreviewAppearanceUseCaseTest*"` pasa con «el paso del brillo con el motor listo llega al canal sin guardarse», «sin motor listo la vista previa no envía nada» y «Released sale siempre»

- [x] **T26** [P] Traducir las acciones de la pantalla a analítica
  - Requisitos: RF-013, D-12, P8
  - Archivos: `…/avatar-domain/TrackAppearanceUseCase.kt` (con `AppearanceEvent`), `…/avatar-domain-test/TrackAppearanceUseCaseTest.kt` (nueva)
  - Hecho cuando: `./gradlew :feature:avatar:domain:test --tests "*TrackAppearanceUseCaseTest*"` pasa con «elegir Mateo registra el cambio de avatar con su id» y «cada cambio viaja con su tipo»

- [x] **T93** [P] Fijar la propiedad `avatar_id` con el avatar que muestra el motor y el consentimiento
  - Requisitos: RF-013, D-12, P8
  - Archivos: `…/avatar-domain/TrackEffectiveAvatarUseCase.kt`, `…/avatar-domain-test/TrackEffectiveAvatarUseCaseTest.kt` (nueva)
  - Hecho cuando: `./gradlew :feature:avatar:domain:test --tests "*TrackEffectiveAvatarUseCaseTest*"` pasa con «con consentimiento fija avatar_id al pasar a listo y con cada cambio» (también cuando el consentimiento se concede después) y «sin consentimiento no fija nada»

- [x] **T27** Cerrar la fase con la suite en verde
  - Requisitos: RF-002, RF-012, RF-013, D-04, D-12
  - Archivos: —
  - Hecho cuando: `./gradlew test lint detekt` termina sin errores y `./gradlew :app:assembleMockDevDebug` compila; `validate.py --feature 004` sin errores; la implementación se detiene con la evidencia de la fase hasta el visto bueno

## Fase 7: La vía en el ámbito de la app (cierre del bloque 2)

Al cerrar: la vía corre desde el arranque de Koin y es la única que manda avatar, encuadre, vida en reposo, brillo y tasas; el traductor solo manda la velocidad; el catálogo repite el encuadre de su cabecera al pasar el motor a listo. Para el usuario el traductor y el catálogo siguen igual.

- [x] **T28** Cablear la vía: suscripción antes de la primera orden, orden del arranque y un solo consumidor
  - Requisitos: RF-004, RF-009, RF-015, D-01
  - Archivos: `…/avatar-domain/SyncEngineSettingsUseCase.kt`, `…/avatar-domain-test/SyncEngineSettingsUseCaseTest.kt` (nueva)
  - Hecho cuando: `./gradlew :feature:avatar:domain:test --tests "*SyncEngineSettingsUseCaseTest*"` pasa con «la suscripción a los eventos está antes de la primera orden» (con `onSetAvatar`), «con el motor cargando y con el motor ya listo el arranque llega al gateway en el orden de RF-009», «las órdenes salen en el hilo principal» (`TestDispatcherProvider` con dispatchers distintos), «un solo consumidor atiende las entradas de una en una», «aplica el encuadre guardado al motor» (trasladada de la 002) y «un encuadre guardado llega al motor sin que el traductor exista»; la vía escucha `gateway.events` con `launch(start = CoroutineStart.UNDISPATCHED)` y no recibe `AnalyticsTracker`

- [x] **T29** Llevar a la vía el plazo de `SetAvatar`, los pasos del canal de la vista previa y las escrituras que fallan
  - Requisitos: RF-002, RF-003, RF-006, RF-007, D-02, D-04, D-18, A-31
  - Archivos: `…/avatar-domain/SyncEngineSettingsUseCase.kt` (con `AVATAR_CHANGE_TIMEOUT_MILLIS`), `…/avatar-domain-test/SyncEngineSettingsUseCaseTest.kt`
  - Hecho cuando: `./gradlew :feature:avatar:domain:test --tests "*SyncEngineSettingsUseCaseTest*"` pasa además con «el plazo pedido llega al reductor con su testigo tras AVATAR_CHANGE_TIMEOUT_MILLIS» (tiempo virtual), «el plazo de la orden de arranque cuenta desde que la vía ve listo» (nueva; tiempo virtual: con el motor cargando más que el plazo, ningún `DeadlineExpired` llega antes de que pase `AVATAR_CHANGE_TIMEOUT_MILLIS` desde `setReady`), «un paso que llega por el canal de la vista previa sale al motor sin guardarse» (nueva) y «si guardar el predeterminado falla, la vía sigue y el aviso sale una vez» (`failWrites`); `AVATAR_CHANGE_TIMEOUT_MILLIS` vale 10 000, provisional hasta la T39

- [x] **T30** Construir el módulo Koin del dominio del avatar y resolver de verdad cada pieza
  - Requisitos: RF-009, D-07
  - Archivos: `…/avatar-domain/AvatarSettingsUseCases.kt`, `…/avatar-domain/AvatarDomainModule.kt`, `…/avatar-domain-test/AvatarDomainModuleTest.kt` (nueva)
  - Hecho cuando: `./gradlew :feature:avatar:domain:test --tests "*AvatarDomainModuleTest*"` pasa con «el módulo construye la vía, los casos de uso de la pantalla y un solo canal» (`koinApplication` con los puertos falsos y `koin.get<…>()`, como `CatalogDomainModuleTest`); `AppearancePreviewChannel` va con `singleOf` y el resto con `factoryOf`, y ninguna pieza tiene parámetros con valor por defecto

- [x] **T31** Arrancar la vía con la app y publicar sus avisos en `AppNotices`
  - Requisitos: RF-003, RF-013, RF-015, D-01, D-11
  - Archivos: `app/build.gradle.kts` (`implementation(project(":feature:avatar:domain"))`), `…/app/engine/EngineSettingsStarter.kt` (nuevo), `…/app/notices/AppNotices.kt` (nuevo), `app/src/test/kotlin/com/makisimi/app/EngineSettingsStarterTest.kt` (nueva), `app/src/test/kotlin/com/makisimi/app/AppNoticesTest.kt` (nueva)
  - Hecho cuando: `./gradlew :app:testMockDevDebugUnitTest --tests "*EngineSettingsStarterTest*" --tests "*AppNoticesTest*"` pasa con «el avatar retirado llega a AppNotices una sola vez con el alias del predeterminado», «con consentimiento concedido fija avatar_id al pasar a listo» (`TestScope`, `FakeSignAvatarGateway`, `FakeUserPreferencesRepository`, `FakeAnalyticsTracker` y los casos de uso reales) y «un aviso publicado antes de que la pantalla escuche se entrega una sola vez»

- [x] **T32** Registrar la vía y el starter en el grafo de la app
  - Requisitos: RF-009, RF-015, D-01, D-07
  - Archivos: `…/app/di/AppModule.kt`, `…/app/MakiSimiApplication.kt`, `app/src/test/kotlin/com/makisimi/app/KoinGraphTest.kt`
  - Hecho cuando: `./gradlew :app:testMockDevDebugUnitTest --tests "*KoinGraphTest*"` pasa con «el grafo arranca la vía de los ajustes del motor con la app» y las existentes («el grafo de Koin del flavor resuelve todas las dependencias», «el grafo incluye el catálogo y arranca la sincronización con la app»); `AppNotices` es `single` y `EngineSettingsStarter` es `single(createdAtStart = true)` en el ámbito `APP_SCOPE_QUALIFIER`; `koinModules()` incluye `avatarDomainModule`

- [x] **T33** Sacar el encuadre de la vía del traductor (revisa 002 D-04)
  - Requisitos: RF-004, RF-015, D-01
  - Archivos: `feature/translate/domain/src/main/kotlin/com/makisimi/feature/translate/domain/SyncEnginePreferencesUseCase.kt`, `feature/translate/domain/src/main/kotlin/com/makisimi/feature/translate/domain/SetFramingUseCase.kt` (solo KDoc), `feature/translate/domain/src/test/kotlin/com/makisimi/feature/translate/domain/SyncEnginePreferencesUseCaseTest.kt`, `feature/translate/presentation/src/test/kotlin/com/makisimi/feature/translate/presentation/TranslateViewModelTest.kt`, `specs/002-traductor/plan.md`, `specs/004-avatar-y-apariencia/plan.md` (§3, la línea de la 002)
  - Hecho cuando: `./gradlew :feature:translate:domain:test :feature:translate:presentation:testDebugUnitTest` pasa con «no manda el encuadre al motor y lo emite» (sustituye a «aplica el encuadre guardado al motor», que ya vive en `SyncEngineSettingsUseCaseTest`), con «aplica la velocidad guardada al motor al arrancar y cada cambio antes de emitirla» y «manda la orden aunque el motor no esté listo» sin `setFraming` en la lista esperada y la velocidad antes de emitir, con «pulsar encuadre pasa a torso lo guarda y el botón lo muestra» y «en cara pulsar encuadre vuelve a cuerpo» comprobando la preferencia y el estado en vez de `gateway.commands`, y con «una velocidad nueva repite el análisis de la vista previa» sin cambios; en el mismo commit que el código, `specs/002-traductor/plan.md` lleva la nota «Revisada por la 004 (D-01)» en D-04 y en la fila de trazabilidad del encuadre, con el hueco de la velocidad fuera del traductor (plan §8), y la línea de la 002 en §3 de este plan dice «(modificado en la T33)» en vez de «(modificado al aprobar este plan)»

- [x] **T34** [P] Repetir el encuadre de la cabecera del catálogo al pasar el motor a listo (revisa 003 D-12)
  - Requisitos: RF-009, D-17
  - Archivos: `feature/catalog/presentation/src/main/kotlin/com/makisimi/feature/catalog/presentation/CatalogViewModel.kt`, `feature/catalog/presentation/src/test/kotlin/com/makisimi/feature/catalog/presentation/CatalogViewModelTest.kt`, `specs/003-catalogo-de-senas/plan.md`, `specs/004-avatar-y-apariencia/plan.md` (§3, la línea de la 003)
  - Hecho cuando: sobre la 003 cerrada (condición de entrada: `CatalogViewModel` y su prueba son los que dejaron sus T42 y T45), `./gradlew :feature:catalog:presentation:testDebugUnitTest --tests "*CatalogViewModelTest*"` pasa con «al pasar el motor a listo vuelve a pedir el encuadre de la cabecera» y «fuera del catálogo el paso a listo no pide encuadre», y siguen pasando «salir restaura el encuadre guardado» y «fuera del catálogo los cambios de la cabecera no piden encuadre»; en el mismo commit que el código, `specs/003-catalogo-de-senas/plan.md` lleva bajo D-12, tal como la dejó la 003 T49, la nota «Revisada por la 004 (D-17)», y la línea de la 003 en §3 de este plan dice «(modificado en la T34)»

## Fase 9: Colores de la escena (bloque 3)

Al cerrar: el sistema de diseño tiene los seis colores de escena en claro y en oscuro con su color de contenido y su contraste comprobado, también frente a las manos, la escena se puede recolorear, el indicador de carga acepta un color de contenido y `:core:ui` sabe qué par corresponde a cada fondo guardado. Nada se ve todavía distinto.

- [x] **T40** Añadir los seis colores de escena con su tinte, su forma y su contenido, en claro y en oscuro
  - Requisitos: RF-005, D-05, A-10, P5
  - Archivos: `…/designsystem/theme/MakiPalette.kt`, `…/designsystem/theme/Tokens.kt` (`MakiSceneColor`, `MakiSceneColors` y `MakiSizes.swatch`), `…/designsystem/theme/ColorSchemes.kt` (`LightMakiSceneColors` y `DarkMakiSceneColors`), `…/designsystem/theme/MakiTheme.kt` (`sceneColors`), `core/designsystem/src/test/kotlin/com/makisimi/core/designsystem/theme/MakiTokensTest.kt`
  - Hecho cuando: `./gradlew :core:designsystem:testDebugUnitTest --tests "*MakiTokensTest*"` pasa con «hay seis colores de escena con tinte, forma y contenido en claro y en oscuro»; los tonos son los de plan §5, o los que fijó la T39; `MakiSizes.swatch` mide 40 dp; `python tools/check_design_tokens.py` sin literales

- [x] **T41** Comprobar el contraste del contenido sobre cada color y el de las manos frente a la escena
  - Requisitos: RF-005, D-05, A-10, P5
  - Archivos: `core/designsystem/src/test/kotlin/com/makisimi/core/designsystem/theme/MakiThemeContrastTest.kt`, `…/designsystem/theme/MakiPalette.kt` (solo si un par no llega), `specs/004-avatar-y-apariencia/plan.md` (§5, solo si cambia un tono)
  - Hecho cuando: `./gradlew :core:designsystem:testDebugUnitTest --tests "*MakiThemeContrastTest*"` pasa con «el contenido de cada color de escena se lee sobre su tinte y su forma» (`text` y `graphic` de `content` sobre `tint` y sobre `shape` de los seis en los dos temas, en `pairsOf`, más los de la muestra «Fondo de la app»: `onPrimaryContainer` sobre `primaryContainer` y sobre `categoryPalette.neutral.scene`) y «para cada avatar al menos dos colores de escena contrastan con sus manos en claro y en oscuro» (nueva; un color cuenta para un avatar si la luminancia mínima y la máxima de sus manos, las de §5, dan las dos 3 a 1 o más frente a su `tint`); las dos son de caracterización, porque los tonos de §5 (o los de la T39) se eligieron para pasar: el rojo se enseña con valores provisionales que no llegan (`content` igual a `tint` en Arena claro, y una mano de luminancia 0,29, #C68642, que en claro solo llega a 3 a 1 con Negro), que se quitan antes de terminar; si un par real no llega, `MakiPalette.kt` cambia ese tono y, en el mismo commit, la tabla de §5 del plan lleva el valor nuevo (la T74 la copia a `docs/diseno.md`)

- [x] **T42** Recolorear la escena y dar al indicador de carga un color de contenido
  - Requisitos: RF-005, D-05
  - Archivos: `…/designsystem/components/MakiAvatarScene.kt` (`MakiScene.recolored`, `MakiSceneDefaults.blob()` y `app()`), `…/designsystem/components/MakiLoadingIndicator.kt`, `core/designsystem/src/test/kotlin/com/makisimi/core/designsystem/theme/MakiTokensTest.kt`, `…/androidTest/MakiComponentsTest.kt`
  - Hecho cuando: `./gradlew :core:designsystem:testDebugUnitTest --tests "*MakiTokensTest*"` pasa con «recolorear una escena conserva estilo, esquina y círculo»; `MakiComponentsTest` pasa en el moto g84 con «elIndicadorConColorDeContenidoPintaAnilloYTextoEnEseColor» (nueva; sin `contentColor`, el texto sigue en `onSurfaceVariant`) y las existentes, entre ellas «elIndicadorDeCargaEsTurquesaPleno», que fija el anillo en `primary` con `contentColor` nulo

- [x] **T43** Elegir en `:core:ui` el par de cada fondo guardado
  - Requisitos: RF-005, D-05, P2
  - Archivos: `core/ui/src/main/kotlin/com/makisimi/core/ui/avatar/SceneBackgroundColors.kt` (nuevo: `LocalSceneBackground` y `MakiSceneColors.forBackground`), `core/ui/src/test/kotlin/com/makisimi/core/ui/avatar/SceneBackgroundColorsTest.kt` (nueva)
  - Hecho cuando: `./gradlew :core:ui:testDebugUnitTest --tests "*SceneBackgroundColorsTest*"` pasa con «Fondo de la app no da color y cada color da su par y su contenido»; `LocalSceneBackground` vale `SceneBackground.App` por defecto y `forBackground` es un `when` sobre los seis campos

- [x] **T44** Cerrar la fase con la suite en verde
  - Requisitos: RF-005, D-05, P5
  - Archivos: las instrumentadas existentes que hayan roto el indicador o la escena (solo se ajustan esperas, nunca aserciones)
  - Hecho cuando: `./gradlew test lint detekt` termina sin errores; la suite instrumentada en el moto g84 termina en verde, incluidas `AvatarSceneTest`, `StageScreenTest` y `ThemeIdentityTest` sin aserciones cambiadas: `git diff <base de la fase 9> -- app/src/androidTest/kotlin/com/makisimi/app/AvatarSceneTest.kt app/src/androidTest/kotlin/com/makisimi/app/StageScreenTest.kt app/src/androidTest/kotlin/com/makisimi/app/ThemeIdentityTest.kt | grep -cE '^[+-].*assert'` da 0; `python tools/check_design_tokens.py` sin literales; `validate.py --feature 004` sin errores; la implementación se detiene con la evidencia de la fase hasta el visto bueno

## Fase 10: Componentes nuevos del sistema de diseño (bloque 3)

Al cerrar: los seis componentes que pide la pantalla existen en `:core:designsystem`, con 48 dp, nombre y valor anunciables, el contraste de lo que pintan comprobado en claro y en oscuro (A-24) y sus pruebas de componente, todavía sin usar.

- [x] **T45** Crear `MakiSlider` en enteros, con pasos y con nombre y valor anunciables
  - Requisitos: RNF-002, RF-006, RF-007, D-04, D-10, A-15, A-28
  - Archivos: `…/designsystem/components/MakiSlider.kt` (nuevo), `…/androidTest/MakiComponentsTest.kt`
  - Hecho cuando: `./gradlew :app:connectedMockDevDebugAndroidTest -Pandroid.testInstrumentationRunnerArguments.class=com.makisimi.app.MakiComponentsTest` pasa en el moto g84 con «elDeslizadorAnunciaSuValorYAvanzaUnPasoConLaAccionYConLasFlechas» (`SetProgress` y `performKeyInput`, cada uno llama a `onValueChange` y a `onValueChangeFinished`) y «unArrastreCanceladoAvisaDelFinDelGestoConElUltimoPaso» (`down`, `moveBy` y `cancel`); si Material no avanza con las flechas, `MakiSlider` añade el manejo de teclas (plan §8)

- [x] **T46** Crear `MakiSwitchRow` y `MakiOptionRow`
  - Requisitos: RNF-002, RF-001, RF-006, D-10
  - Archivos: `…/designsystem/components/MakiSwitchRow.kt` (nuevo), `…/designsystem/components/MakiOptionRow.kt` (nuevo), `…/androidTest/MakiComponentsTest.kt`
  - Hecho cuando: `MakiComponentsTest` pasa en el moto g84 con «elInterruptorEsUnSoloNodoConPapelDeInterruptor» y «laFilaDeOpcionEsUnBotonDeRadioDe48dp»

- [x] **T47** Crear `MakiSwatchChoices` con nombre visible y la marca en el color de contenido
  - Requisitos: RNF-002, RF-005, D-05, D-10
  - Archivos: `…/designsystem/components/MakiSwatchChoices.kt` (nuevo, con `MakiSwatchItem`), `…/androidTest/MakiComponentsTest.kt`
  - Hecho cuando: `MakiComponentsTest` pasa en el moto g84 con «lasMuestrasTienenNombreVisibleYPapelDeRadio», «laMuestraFondoDeLaAppTieneNombreVisibleYPapelDeRadio» y «laMuestraElegidaLlevaLaMarcaYSuEstadoSeleccionado»; cada muestra mide `sizes.swatch` dentro de `touchTarget`, con borde `outline`

- [x] **T48** Crear `MakiConfirmDialog` y `MakiNavigationRow`
  - Requisitos: RNF-002, RF-012, RF-014, D-10
  - Archivos: `…/designsystem/components/MakiConfirmDialog.kt` (nuevo), `…/designsystem/components/MakiNavigationRow.kt` (nuevo), `…/androidTest/MakiComponentsTest.kt`
  - Hecho cuando: `MakiComponentsTest` pasa en el moto g84 con «elDialogoDeConfirmacionLlamaAConfirmarOACancelar» (nueva) y «laFilaDeNavegacionEsUnSoloBotonDe48dpConSuSubtitulo» (nueva); el diálogo usa los colores y las formas del tema y la fila lleva `chevronRight` decorativo

- [x] **T97** Comprobar el contraste de lo que pintan los componentes nuevos en claro y en oscuro
  - Requisitos: RNF-002, D-10, A-24, P5
  - Archivos: `core/designsystem/src/test/kotlin/com/makisimi/core/designsystem/theme/MakiThemeContrastTest.kt`, `…/designsystem/components/MakiSlider.kt` y `…/designsystem/components/MakiSwitchRow.kt` (solo si un par no llega: fijan sus colores con papeles del tema que lleguen; si hiciera falta un tono nuevo, se para, porque es un cambio de plan), `specs/004-avatar-y-apariencia/plan.md` (D-10 y la fila de RNF-002 de §4)
  - Hecho cuando: `./gradlew :core:designsystem:testDebugUnitTest --tests "*MakiThemeContrastTest*"` pasa con «los componentes nuevos contrastan en claro y en oscuro» (nueva): en `pairsOf`, los pares `graphic` sobre `surface` de la pista activa, la pista inactiva y el pulgar de `MakiSlider`, y de la pista y el pulgar de `MakiSwitchRow` encendido y apagado, con los colores que esos componentes pintan, más los pares de `MakiOptionRow`, `MakiConfirmDialog` y `MakiNavigationRow` que `pairsOf` aún no tenga, todos a su umbral en los dos temas (si todos llegan al escribirla, el rojo se enseña con un par provisional, como en la T41); en el mismo commit, D-10 y la fila de RNF-002 de §4 nombran la prueba (la pide A-24 y el plan no la traía)

- [x] **T49** Cerrar el bloque 3 con la suite en verde
  - Requisitos: RF-005, RNF-002, D-10, P5
  - Archivos: —
  - Hecho cuando: `./gradlew test lint detekt` termina sin errores y las vistas previas de los seis componentes compilan; la suite instrumentada en el moto g84 termina en verde; `python tools/check_design_tokens.py` sin literales; `validate.py --feature 004` sin errores; la implementación se detiene con la evidencia del bloque 3 hasta el visto bueno

## Fase 11: ViewModel de la pantalla Avatar — lista y ajustes por elección (bloque 4)

Al cerrar: `:feature:avatar:presentation` tiene el contrato MVI y un ViewModel que muestra la lista, elige avatar, guarda el encuadre, el fondo, el modo y la vida en reposo y atiende Atrás, probado en la JVM con fakes y, donde importa lo que sale al motor, con la vía real en `backgroundScope`. La pantalla aún no se ve.

- [x] **T50** Crear `:feature:avatar:presentation` con el contrato, los textos y el nombre de cada fondo
  - Requisitos: RF-005, RNF-002, D-07, P4
  - Archivos: `settings.gradle.kts`, `feature/avatar/presentation/build.gradle.kts` (nuevo, `makisimi.android.feature`, `namespace = "com.makisimi.feature.avatar.presentation"` e `implementation(project(":feature:avatar:domain"))`), `…/avatar-presentation/AvatarSettingsContract.kt`, `…/avatar-presentation/SceneBackgroundLabels.kt`, `feature/avatar/presentation/src/main/res/values/strings.xml`, `…/avatar-presentation-test/SceneBackgroundLabelsTest.kt` (nueva)
  - Hecho cuando: `./gradlew :feature:avatar:presentation:testDebugUnitTest --tests "*SceneBackgroundLabelsTest*"` pasa con «cada fondo tiene su nombre visible» (nueva; los siete valores de `SceneBackground` dan siete recursos de texto distintos); los textos de §5 están en `strings.xml`; `python .claude/skills/android-architecture/scripts/audit_modules.py .` termina con 0 errores

- [x] **T98** Dar al ViewModel su estado inicial, la lista de avatares y Atrás
  - Requisitos: RF-001, RF-014, P4
  - Archivos: `…/avatar-presentation/AvatarSettingsViewModel.kt`, `…/avatar-presentation-test/AvatarSettingsViewModelTest.kt` (nueva)
  - Hecho cuando: `./gradlew :feature:avatar:presentation:testDebugUnitTest --tests "*AvatarSettingsViewModelTest*"` pasa con «mientras no llega la primera lectura no hay controles y sus intents no guardan nada», «la lista muestra los cuatro avatares con Lucía predeterminada y actual» y «pulsar Atrás emite NavigateBack» (nueva)

- [x] **T51** Elegir avatar desde la pantalla, con «Cambiando…» y la nota de la frase en curso
  - Requisitos: RF-002, D-02, A-18
  - Archivos: `…/avatar-presentation/AvatarSettingsViewModel.kt`, `…/avatar-presentation-test/AvatarSettingsViewModelTest.kt`
  - Hecho cuando: `./gradlew :feature:avatar:presentation:testDebugUnitTest --tests "*AvatarSettingsViewModelTest*"` pasa además con «elegir Mateo lo guarda y su fila dice Cambiando hasta que el motor lo confirma», «pulsar el actual mientras otro cambia lo vuelve a elegir», «pulsar el avatar actual no guarda nada», «mientras el motor signa se ve la nota de que se detendrá» y «tras el plazo sin respuesta la fila deja de decir Cambiando» (con la vía real y tiempo virtual)

- [x] **T52** Guardar el encuadre, el fondo, el modo y la vida en reposo elegidos
  - Requisitos: RF-004, RF-005, RF-006, RF-008
  - Archivos: `…/avatar-presentation/AvatarSettingsViewModel.kt`, `…/avatar-presentation-test/AvatarSettingsViewModelTest.kt`
  - Hecho cuando: `AvatarSettingsViewModelTest` pasa además con «elegir Cara guarda el encuadre y no manda nada al motor», «elegir Arena guarda el fondo y no manda nada al motor» (nueva), «elegir Ahorro guarda el modo» y «desactivar la vida en reposo deshabilita la intensidad y conserva su valor»

- [x] **T99** Cerrar la fase con la suite en verde
  - Requisitos: RF-001, RF-002, RF-004, RF-005, RF-008, P4
  - Archivos: —
  - Hecho cuando: `./gradlew test lint detekt` termina sin errores y `./gradlew :app:assembleMockDevDebug` compila; `validate.py --feature 004` sin errores; la implementación se detiene con la evidencia de la fase hasta el visto bueno

## Fase 12: ViewModel de la pantalla Avatar — deslizadores, rechazos, restablecer y analítica (bloque 4)

Al cerrar: el ViewModel está completo: deslizadores con borrador, vista previa y guardado al soltar, la nota única con el motor sin listo, `Released` al terminar la escritura, los rechazos, el borrador abandonado, restablecer y la analítica de las acciones del usuario. La pantalla aún no se ve.

- [x] **T53** Llevar los deslizadores con borrador y vista previa, y guardar al soltar
  - Requisitos: RF-006, RF-007, RNF-001, RNF-002, D-04, A-15
  - Archivos: `…/avatar-presentation/AvatarSettingsViewModel.kt`, `…/avatar-presentation-test/AvatarSettingsViewModelTest.kt`
  - Hecho cuando: `AvatarSettingsViewModelTest` pasa además con «bajar la intensidad al 40 % pasa 0,4 como vista previa durante el gesto y guarda 40 al soltar», «con el motor listo, arrastrar de 100 a 120 manda 1,1 y 1,2 una vez cada uno y soltar no manda nada más» y «un paso de accesibilidad manda una sola orden» (las que miran órdenes, con la vía real en `backgroundScope` y `gateway.commands`)

- [x] **T100** Mostrar la nota única y guardar con el motor sin listo
  - Requisitos: RF-011, D-04, D-16, A-27
  - Archivos: `…/avatar-presentation/AvatarSettingsViewModel.kt`, `…/avatar-presentation-test/AvatarSettingsViewModelTest.kt`
  - Hecho cuando: `AvatarSettingsViewModelTest` pasa además con «con el motor cargando o caído la nota es la misma y desaparece al pasar a listo», «con el motor cargando se ve la nota y subir el brillo lo guarda» y «con el motor cargando, arrastrar a 120 y soltar deja una sola orden setBrightness:1.2» (con la vía real en `backgroundScope` y `FakeSignAvatarGateway` sin listo)

- [x] **T101** Mandar `Released` al terminar la escritura si no empezó otro gesto, y devolver el motor si la escritura falla
  - Requisitos: RF-006, RF-007, D-04, D-18
  - Archivos: `…/avatar-presentation/AvatarSettingsViewModel.kt`, `…/avatar-presentation-test/AvatarSettingsViewModelTest.kt`
  - Hecho cuando: `AvatarSettingsViewModelTest` pasa además, con la vía real en `backgroundScope`, con «un gesto nuevo antes de terminar la escritura no manda Released» (nueva; `holdWrites`: con la suelta aún escribiéndose llega un paso nuevo del mismo deslizador; al soltar la escritura no sale `Released` y lo último en `gateway.commands` es el paso nuevo) y «si guardar al soltar falla, el control y el motor vuelven al valor guardado» (nueva; `failWrites`: el estado muestra el guardado y `gateway.commands` termina con él)

- [x] **T102** Mostrar el de fábrica tras un rechazo, también a mitad de un arrastre
  - Requisitos: RF-010, D-03, A-26
  - Archivos: `…/avatar-presentation/AvatarSettingsViewModel.kt`, `…/avatar-presentation-test/AvatarSettingsViewModelTest.kt`
  - Hecho cuando: `AvatarSettingsViewModelTest` pasa además, con la vía real en `backgroundScope`, con «tras un rechazo el control muestra el de fábrica y no hay ningún efecto» (brillo guardado en 120 y `FakeSignAvatarGateway.emit` de un `Failed(InvalidValue)` de `SetBrightness`: el estado muestra 100 y no sale ningún efecto) y «un rechazo durante el arrastre no mueve el borrador y al soltar se guarda el valor soltado» (nueva; A-26: el borrador sigue en el paso del gesto y, al soltar, se guarda ese valor)

- [x] **T54** Cerrar con `DraftAbandoned` el borrador abandonado y la suelta que aún se escribe
  - Requisitos: RF-006, RF-007, D-04, A-06, A-28
  - Archivos: `…/avatar-presentation/AvatarSettingsViewModel.kt`, `…/avatar-presentation-test/AvatarSettingsViewModelTest.kt`
  - Hecho cuando: `AvatarSettingsViewModelTest` pasa además con «un borrador sin soltar no se guarda y un ViewModel nuevo muestra el guardado», «un borrador abandonado devuelve al motor el valor guardado» y «salir mientras se guarda la suelta no deja la vista previa abierta y Restablecer después llega al motor» (con la vía real y `holdWrites`); `DraftAbandoned` manda `Released` con `trySend`, sin `viewModelScope`, y el ViewModel no tiene `onCleared` propio

- [x] **T55** Restablecer la apariencia con confirmación
  - Requisitos: RF-012
  - Archivos: `…/avatar-presentation/AvatarSettingsViewModel.kt`, `…/avatar-presentation-test/AvatarSettingsViewModelTest.kt`
  - Hecho cuando: `AvatarSettingsViewModelTest` pasa además con «Restablecer pide confirmación y Cancelar no cambia nada» (con la vía real en `backgroundScope`: tras «Cancelar» las preferencias siguen iguales y `gateway.commands` no gana ninguna orden) y «confirmar restablece y registra appearance_reset»

- [x] **T56** Registrar en la analítica solo las acciones del usuario
  - Requisitos: RF-013, RNF-002, D-12
  - Archivos: `…/avatar-presentation/AvatarSettingsViewModel.kt`, `…/avatar-presentation-test/AvatarSettingsViewModelTest.kt`
  - Hecho cuando: `AvatarSettingsViewModelTest` pasa además, con `FakeAnalyticsTracker`, con «cada acción del usuario registra su setting_changed una sola vez» (tabla: Mateo → `Avatar(SignAvatarIK_Ch31)`, Cara, Arena, desactivar → `idle_motion` `off`, soltar en 120, paso de accesibilidad a 110 y Ahorro), «pulsar el actual sin otro cambiando, abandonar un borrador y Cancelar no registran nada» y «los pasos del arrastre no registran nada hasta soltar»

## Fase 13: Pantalla Avatar — esqueleto, entrada desde Ajustes y lista (bloque 4)

Al cerrar: en `mockDevDebug`, Ajustes tiene la fila «Avatar»; la pantalla se abre con su barra, el escenario fijo arriba con el 40 % del alto y la lista de avatares debajo; Atrás y la vuelta a la sección funcionan y la píldora sigue en Ajustes.

- [x] **T58** Componer el esqueleto de la pantalla: barra, escenario fijo arriba y columna desplazable
  - Requisitos: RF-001, D-09, P5
  - Archivos: `…/avatar-presentation/AvatarSettingsScreen.kt`, `…/avatar-presentation/AvatarSettingsTestTags.kt`
  - Hecho cuando: `./gradlew :feature:avatar:presentation:compileDebugKotlin lint detekt` termina sin errores y `python tools/check_design_tokens.py` sin literales; la Screen compone la barra (Atrás, que manda `BackClicked`, y el título «Avatar»), un `AvatarSlot` a todo el ancho con `MakiSceneDefaults.blob()` y una columna desplazable que recorta su contenido y termina con `sectionBottomPadding()`, todavía sin bloques: cada bloque llega con su instrumentada (la lista en la T62; encuadre, fondo y modo en la T104; vida en reposo y brillo en la T105; restablecer en la T106), y el 40 % del alto lo prueba la T62; las vistas previas de la pantalla cargando, en claro y en oscuro, compilan

- [x] **T59** Crear la Route y el módulo Koin de la pantalla
  - Requisitos: RF-014, D-04, D-07, P4
  - Archivos: `…/avatar-presentation/AvatarSettingsRoute.kt`, `…/avatar-presentation/AvatarSettingsModule.kt`, `app/build.gradle.kts`, `…/app/MakiSimiApplication.kt`, `app/src/test/kotlin/com/makisimi/app/KoinGraphTest.kt`
  - Hecho cuando: `./gradlew :app:testMockDevDebugUnitTest --tests "*KoinGraphTest*"` pasa con «el grafo resuelve la pantalla Avatar» (nueva; falla mientras `avatarSettingsModule` no está en `koinModules()`) y las existentes; la Route recoge el estado con el ciclo de vida, atiende `NavigateBack` con `ObserveEffects` y manda `DraftAbandoned` en el `onDispose` de un `DisposableEffect` (lo prueba la T107)

- [x] **T60** Meter Ajustes en un grafo anidado con el destino Avatar y elegir la sección de la píldora por la jerarquía del destino
  - Requisitos: RF-014, D-08, A-11
  - Archivos: `…/app/navigation/Routes.kt` (`SettingsGraph` y `AvatarRoute`), `…/app/navigation/MainNavHost.kt`, `…/app/ui/MainScaffold.kt`, `…/androidTest/MainActivityMockTest.kt` (sin cambios)
  - Hecho cuando: al pasar `MainSection.Settings.route` a `SettingsGraph` con `navigation<SettingsGraph>(startDestination = SettingsRoute)`, que registra también `AvatarRoute` con `AvatarSettingsRoute(onBack = { popBackStack() })`, la existente «laPildoraEstaYLaSeccionCambiaAlPulsarla» de `MainActivityMockTest` falla en el moto g84 (Ajustes deja de verse seleccionada, porque el destino es `SettingsRoute` y no `SettingsGraph`); con `MainScaffold` eligiendo la sección por `destination.hierarchy`, `MainActivityMockTest` pasa entera, sin cambios, en el moto g84

- [x] **T61** Añadir la fila «Avatar» a Ajustes y probar la entrada, Atrás y la vuelta a la sección
  - Requisitos: RF-014, D-08, A-11
  - Archivos: `…/app/ui/SettingsPlaceholderScreen.kt`, `…/app/ui/MainTestTags.kt` (`AVATAR_ENTRY`), `app/src/main/res/values/strings.xml` (`settings_avatar` y `settings_avatar_summary`), `…/androidTest/AvatarTestSupport.kt` (nuevo), `…/androidTest/AvatarSettingsTest.kt` (nueva)
  - Hecho cuando: escritas antes y vistas fallar porque no hay fila, `./gradlew :app:connectedMockDevDebugAndroidTest -Pandroid.testInstrumentationRunnerArguments.class=com.makisimi.app.AvatarSettingsTest` pasa en el moto g84 con «laFilaAvatarAbreLaPantallaYLaPildoraSigueEnAjustes», «atrasVuelveAAjustes» (desde la pantalla Avatar, una vez con el botón de la barra y otra con `Espresso.pressBack()`, el Atrás del sistema) y «volverALaSeccionAjustesReabreAvatar»; la fila `MakiNavigationRow` «Avatar», con «Apariencia, brillo y batería», va encima de «Acerca de»; `AvatarTestSupport` comprueba al empezar que el gateway del grafo es el simulado y está listo, y ofrece `openAvatar()`, `resetAppearance()` y `resetEngine()`; `MainActivityMockTest` sigue pasando

- [x] **T62** Mostrar la lista de avatares con sus marcas y notas debajo del escenario
  - Requisitos: RF-001, RF-002, RNF-002, D-09, A-12, A-18
  - Archivos: `…/avatar-presentation/components/AvatarList.kt`, `…/avatar-presentation/AvatarSettingsScreen.kt`, `…/androidTest/AvatarSettingsTest.kt`
  - Hecho cuando: escrita antes, `AvatarSettingsTest` pasa en el moto g84 además con «abrirAvatarMuestraLosCuatroConLuciaPredeterminadaYActualYElEscenarioArriba»: los cuatro alias en filas `MakiOptionRow`, Lucía con «Predeterminado, actual», el rectángulo del escenario (`AvatarSlot`) mide el 40 % del alto de la sección con 1 dp de tolerancia y la columna de los controles empieza debajo de él (D-09, «El hueco del avatar»); con `resetEngine()` y `resetAppearance()` en `@Before` y `@After` y la vuelta a Ajustes en `@After`; las vistas previas de la lista (esperando, lista, cambiando y signando, en claro y en oscuro) compilan

- [x] **T103** Cerrar la fase con la suite en verde
  - Requisitos: RF-001, RF-014, D-08, D-09
  - Archivos: las instrumentadas existentes que haya roto el grafo anidado (solo se ajustan esperas, nunca aserciones)
  - Hecho cuando: `./gradlew test lint detekt` termina sin errores; la suite instrumentada en el moto g84 termina en verde; `python .claude/skills/android-architecture/scripts/audit_modules.py .` sin errores; `validate.py --feature 004` sin errores; la implementación se detiene con la evidencia de la fase hasta el visto bueno

## Fase 14: Pantalla Avatar — controles, superficie simulada y estados del motor (bloque 4)

Al cerrar: la pantalla tiene todos sus controles (encuadre, fondo guardado todavía sin recolorear, modo, vida en reposo, brillo y restablecer), cada uno probado en el dispositivo; la superficie simulada enseña el alias y el brillo; el resguardo de la Route está probado; y la pantalla funciona con el motor cargando y caído.

- [x] **T104** Elegir el encuadre, el fondo y el modo en la pantalla
  - Requisitos: RF-004, RF-005, RF-008, RNF-002
  - Archivos: `…/avatar-presentation/components/AppearanceControls.kt` (encuadre, fondo y batería), `…/avatar-presentation/AvatarSettingsScreen.kt`, `…/androidTest/AvatarSettingsTest.kt`
  - Hecho cuando: escritas antes, `AvatarSettingsTest` pasa en el moto g84 además con «elegirCaraHaceQueElBotonDeEncuadreDelTraductorSeAnuncieEncuadreCara» (partiendo de otro encuadre; el anuncio es la única semántica comprobable del icono, que `FloatingControls` elige con el mismo `framing`: el icono de cara se ve en la captura de la T76), «lasMuestrasDelFondoTienenNombreYElegirArenaLaGuarda» (nueva; las siete muestras con su nombre visible y papel de botón de opción, y Arena seleccionada y guardada; la escena se recolorea en la fase 15) y «elegirAhorroLoMarcaYLoGuarda» (nueva); las vistas previas de los controles compilan

- [x] **T105** Ajustar la vida en reposo y el brillo con el interruptor y los deslizadores
  - Requisitos: RF-006, RF-007, RNF-002, A-15
  - Archivos: `…/avatar-presentation/components/AppearanceControls.kt` (vida en reposo y brillo), `…/androidTest/AvatarSettingsTest.kt`
  - Hecho cuando: escritas antes, `AvatarSettingsTest` pasa en el moto g84 además con «losDeslizadoresSeAjustanEnPasosDeDiezConLaAccionDeAccesibilidad» y «desactivarLaVidaEnReposoDeshabilitaLaIntensidad» (nueva; el interruptor es un solo nodo con papel de interruptor y, apagado, el deslizador de intensidad queda deshabilitado con su valor)

- [x] **T106** Restablecer la apariencia con confirmación desde la pantalla
  - Requisitos: RF-012
  - Archivos: `…/avatar-presentation/components/ResetAppearance.kt`, `…/avatar-presentation/AvatarSettingsScreen.kt`, `…/androidTest/AvatarSettingsTest.kt`
  - Hecho cuando: escrita antes, `AvatarSettingsTest` pasa en el moto g84 además con «restablecerConConfirmacionDevuelveLosControlesALosValoresDeFabrica»; las vistas previas del botón y del diálogo, en claro y en oscuro, compilan

- [x] **T63** Mostrar en la superficie simulada el alias y el brillo
  - Requisitos: RF-002, RF-007, D-13, A-22
  - Archivos: `core/ui/src/main/kotlin/com/makisimi/core/ui/avatar/SimulatedAvatarSurface.kt`, `core/ui/src/main/res/values/strings.xml`, `…/androidTest/AvatarSettingsTest.kt`
  - Hecho cuando: escritas antes, `AvatarSettingsTest` pasa en el moto g84 además con «elegirMateoLoMarcaActualYLaSuperficieSimuladaLoMuestra» y «subirElBrilloAl120LoMuestraLaSuperficieSimulada»: la superficie anuncia el alias y el brillo (la silueta más clara u oscura se revisa en las capturas de la T72)

- [x] **T107** Probar el resguardo de la Route al recrear la Activity y al salir a mitad de un arrastre
  - Requisitos: RF-007, D-04, A-06, A-28
  - Archivos: `…/androidTest/AvatarSettingsTest.kt`
  - Hecho cuando: `AvatarSettingsTest` pasa en el moto g84 además con «recrearLaActividadAMitadDeUnArrastreDevuelveElMotorAlBrilloGuardado» (nueva; con el brillo guardado en 100, `performTouchInput { down(…); moveBy(…) }` sin soltar hasta el paso de 120 %, esperar a que el estado del simulado tenga `brightness` 1,2 (T10) y `activityRule.scenario.recreate()`, porque la app es solo vertical y se recrea, no se rota: al destruirse la Activity el sistema cancela el toque y cuenta como soltar (A-28), así que el control muestra 120 %, la preferencia guarda 120 y el simulado sigue en 1,2, el valor guardado; visto en el moto g84, la versión anterior de esta frase esperaba 100) y «salirAMitadDelArrastreDevuelveElMotorAlBrilloGuardado» (nueva; el mismo gesto y `onBackPressedDispatcher.onBackPressed()` en el hilo de interfaz: vuelve a Ajustes, el estado del simulado vuelve a 1,0 y la preferencia sigue en 100); la segunda es la de regresión del cableado de la T59: el rojo se enseña quitando un momento el `DisposableEffect` de la Route

- [x] **T64** Probar la pantalla con el motor cargando y con el motor caído
  - Requisitos: RF-011, D-16, A-27
  - Archivos: `…/androidTest/AvatarEngineStatesTest.kt` (nueva)
  - Hecho cuando: `./gradlew :app:connectedMockDevDebugAndroidTest -Pandroid.testInstrumentationRunnerArguments.class=com.makisimi.app.AvatarEngineStatesTest` pasa en el moto g84 con «conElMotorCargandoSeVenLasNotasYElBrilloSeGuarda» y «conElMotorCaidoLaNotaEsLaMismaYElEscenarioOfreceReintentar», con este orden: en `@Before`, `resetEngine()` y `resetAppearance()` con el simulado del grafo y, después, `loadKoinModules` con un `FakeSignAvatarGateway` sin listo, antes de lanzar la Activity; en `@After`, cerrar la Activity, descargar su módulo, recargar el mismo `EngineBindings.engineModule` (sin volver a declarar `avatarDomainModule`) y, después, `resetEngine()` y `resetAppearance()` con el simulado

## Fase 15: Fondo de color y puerta de arranque (bloque 4)

Al cerrar: el color guardado pinta la escena de todas las secciones desde el primer contenido tras el splash; al restablecer, la escena vuelve a la de su sección; y al arrancar se ven el avatar, el brillo y el fondo guardados. El arranque en frío tiene su medida de antes de la puerta.

- [x] **T66** [P] Calcular la escena del escenario con el fondo guardado
  - Requisitos: RF-005, D-05
  - Archivos: `feature/stage/presentation/src/main/kotlin/com/makisimi/feature/stage/presentation/StageScene.kt` (nuevo, `internal`), `feature/stage/presentation/src/test/kotlin/com/makisimi/feature/stage/presentation/StageSceneTest.kt` (nueva)
  - Hecho cuando: `./gradlew :feature:stage:presentation:testDebugUnitTest --tests "*StageSceneTest*"` pasa con «Fondo de la app deja la escena y el indicador como están» y «con un color recolorea la escena y da su contenido»

- [x] **T109** Recolorear la escena del escenario con el fondo guardado (revisa 012 D-07)
  - Requisitos: RF-005, RNF-001, D-05
  - Archivos: `feature/stage/presentation/src/main/kotlin/com/makisimi/feature/stage/presentation/StageScreen.kt`, `…/app/navigation/MainNavHost.kt` (el traductor publica `MakiSceneDefaults.blob()`), `…/androidTest/AvatarSceneTest.kt`, `specs/012-identidad-visual/plan.md`, `specs/004-avatar-y-apariencia/plan.md` (§3, la línea de la 012)
  - Hecho cuando: sobre la 012 cerrada (condición de entrada), `./gradlew :app:connectedMockDevDebugAndroidTest -Pandroid.testInstrumentationRunnerArguments.class=com.makisimi.app.AvatarSceneTest` pasa en el moto g84 con «conArenaElEscenarioPintaArenaConElEstiloQuePublicaLaSeccion», «cambiarElFondoRecoloreaLaEscenaEnElFotogramaSiguiente» y las existentes; en el mismo commit que el código, `specs/012-identidad-visual/plan.md` lleva bajo D-07 la nota «Revisada por la 004 (D-05)» y la línea de la 012 en §3 de este plan dice «(modificado en la T109)»

- [x] **T67** Leer el fondo guardado en la puerta de arranque y retener el splash hasta tenerlo
  - Requisitos: RF-005, RF-009, D-06, A-23
  - Archivos: `feature/launch/domain/src/main/kotlin/com/makisimi/feature/launch/domain/ObserveSceneBackgroundUseCase.kt` (nuevo), `feature/launch/domain/src/main/kotlin/com/makisimi/feature/launch/domain/LaunchDomainModule.kt`, `feature/launch/domain/src/test/kotlin/com/makisimi/feature/launch/domain/ObserveSceneBackgroundUseCaseTest.kt` (nueva), `feature/launch/presentation/src/main/kotlin/com/makisimi/feature/launch/presentation/LaunchContract.kt`, `feature/launch/presentation/src/main/kotlin/com/makisimi/feature/launch/presentation/LaunchViewModel.kt`, `feature/launch/presentation/src/test/kotlin/com/makisimi/feature/launch/presentation/LaunchViewModelTest.kt`
  - Hecho cuando: `./gradlew :feature:launch:domain:test :feature:launch:presentation:testDebugUnitTest` pasa con «emite el fondo guardado y cada cambio» y «el splash espera al fondo guardado», y siguen pasando las existentes; `LaunchUiState` gana `sceneBackground` (nulo hasta la primera emisión) y `holdsSplash = gate == Checking || (gate == Ready && sceneBackground == null)`

- [x] **T68** Componer el contenido solo con el fondo leído y retener el splash con `holdsSplash`
  - Requisitos: RF-009, D-06, A-23
  - Archivos: `feature/launch/presentation/src/main/kotlin/com/makisimi/feature/launch/presentation/LaunchContent.kt` (nuevo), `feature/launch/presentation/src/main/kotlin/com/makisimi/feature/launch/presentation/LaunchRoute.kt`, `…/app/MainActivity.kt`, `…/androidTest/LaunchContentTest.kt` (nueva)
  - Hecho cuando: `./gradlew :app:connectedMockDevDebugAndroidTest -Pandroid.testInstrumentationRunnerArguments.class=com.makisimi.app.LaunchContentTest` pasa en el moto g84 con «conElFondoSinLeerNoSeComponeElContenido» y «elPrimerContenidoCompuestoYaVeArena»; `MainActivity` retiene el splash con `launchViewModel.uiState.value.holdsSplash`; `UpdateRequiredScreenTest` y `MainActivityMockTest` siguen pasando

- [x] **T69** Probar el fondo elegido en el traductor y en la cabecera del catálogo, y la escena tras restablecer
  - Requisitos: RF-005, RF-012
  - Archivos: `…/androidTest/AvatarSettingsTest.kt`, `…/androidTest/AvatarHeaderTest.kt` (gana `resetEngine()` en `@Before` y `@After`)
  - Hecho cuando: en el moto g84 pasan `AvatarSettingsTest` con «elegirArenaPintaArenaEnElTraductorYEnLaCabeceraDelCatalogoExpandidaYCompacta», «volverAFondoDeLaAppDevuelveLaFormaTurquesaYEnFamiliaLaTarjetaCoral» y «restablecerConPizarraDevuelveLaEscenaDelTraductorASusTonos» (nueva; la fila «fondo» del escenario esquema de RF-012: tras restablecer, la escena del traductor vuelve a `primaryContainer` y `categoryPalette.neutral.scene`), las tres por `MakiSceneSemantics.Scene`, y `AvatarHeaderTest` entera

- [x] **T110** Ver al arrancar el avatar, el encuadre, el brillo y el fondo guardados
  - Requisitos: RF-002, RF-005, RF-009
  - Archivos: `…/androidTest/AvatarStartupTest.kt` (nueva)
  - Hecho cuando: en el moto g84 pasa `AvatarStartupTest` con «conArenaGuardadaElTraductorPintaArenaAlAbrir» y «conMateoArenaYBrillo120GuardadosLaSuperficieSimuladaLosMuestraAlAbrir» (nueva; RF-002 «Mateo tras reiniciar» y RF-009: con Mateo, torso, Arena y brillo 120 guardados, la superficie simulada anuncia Mateo, torso y 120 % y la escena es Arena por `MakiSceneSemantics.Scene`), las dos con `createEmptyComposeRule` y `ActivityScenario.launch` tras escribir las preferencias, y con `resetEngine()` y `resetAppearance()` en `@Before` y `@After`

- [x] **T111** Cerrar la fase con la suite en verde
  - Requisitos: RF-005, RF-009, D-05, D-06
  - Archivos: las instrumentadas existentes que hayan roto la puerta de arranque o la escena recoloreada (solo se ajustan esperas, nunca aserciones)
  - Hecho cuando: `./gradlew test lint detekt` termina sin errores; la suite instrumentada en el moto g84 termina en verde; `python tools/check_design_tokens.py` sin literales; `validate.py --feature 004` sin errores; la implementación se detiene con la evidencia de la fase hasta el visto bueno

## Fase 16: Modo oscuro, letra grande y avisos de la app (cierre del bloque 4)

Al cerrar: el fondo elegido se ve con su variante oscura, la pantalla Avatar aguanta la letra al 200 % sin pasar nada bajo el escenario, y el aviso del avatar retirado se ve encima de la píldora en cualquier sección, también con el teclado abierto. Es el cierre del bloque 4.

## Fase 17: Barra de estado con el motor real y documentos (bloque 5)

Al cerrar: con el motor real la barra de estado se ve como con el simulado, y la arquitectura, el sistema de diseño y la integración con Unity están documentados.

- [x] **T74** [P] Documentar la vía única, los colores de escena, los componentes nuevos y el anfitrión de avisos
  - Requisitos: RF-003, RF-005, RF-009, D-01, D-05, D-10, D-11, D-17, P5
  - Archivos: `docs/arquitectura.md`, `docs/diseno.md`
  - Hecho cuando: `docs/arquitectura.md` describe `:feature:avatar:domain` y `:feature:avatar:presentation`, la vía única con su reductor y su starter, el canal de la vista previa, la puerta de arranque con el fondo y el orden de llegada de las órdenes retenidas; `docs/diseno.md` tiene los seis colores de escena con su contenido en claro y en oscuro (la tabla de plan §5, con los tonos que dejó la T41), las dos tablas de contraste de A-10 (el contenido sobre tinte y forma; las manos de cada avatar frente a la escena, con la luminancia mínima y la máxima de plan §5), los pares de los componentes nuevos (T97), los seis componentes nuevos y la regla de `AppNoticeHost`; `validate.py --feature 004` sin errores

- [x] **T75** Cerrar la fase con la suite en verde
  - Requisitos: D-14, A-16, P5, P8
  - Archivos: —
  - Hecho cuando: `./gradlew test lint detekt` termina sin errores; `./gradlew :app:assembleMockDevDebug :app:assembleUnityDevDebug` compila; la suite instrumentada en el moto g84 termina en verde; `validate.py --feature 004` sin errores; la implementación se detiene con la evidencia de la fase hasta el visto bueno

## Fase 21: Mediciones y evidencia con el motor real (pendientes)

Reúne, con su número y su texto, las tareas de evidencia que quedaban sin hacer el 2026-10-22 (ver la cabecera). Las referencias a «la fase 8» y a las fases 18 a 20 se refieren a las subsecciones de esta fase.

### Fase 8: Exploración con el motor real (cierre del bloque 2)

Con `unityDevDebug` (`./gradlew :app:installUnityDevDebug`) en el moto g84 y cambios locales sin commit, se miden las cifras que fijan el plazo de `SetAvatar`, deciden RNF-003 y dan las luminancias de las manos para la tabla de contraste. Las T36 a T38 y T94 a T96 no terminan con la suite, porque sus cambios locales la rompen a propósito: la ejecuta la T39 tras revertirlos. Al cerrar, las cifras están en `plan.md` (D-02, §5 y §8) y en `evidencia.md`, los cambios locales revertidos, los ajustes del teléfono restaurados y lo que pida una decisión, resuelto antes de la fase 9.

**Protocolo de CPU** (A-08 y A-17; lo usan las T36, T94 y T78 y lo ejecuta `specs/004-avatar-y-apariencia/evidencia/cpu-reposo.py`, que crea la T36 y deja su registro en `evidencia/`):

1. Antes: anotar los valores del teléfono (`adb shell settings get global stay_on_while_plugged_in`, `adb shell settings get system screen_brightness_mode` y `adb shell settings get system screen_brightness`); poner el modo avión, `adb shell svc power stayon usb`, `adb shell settings put system screen_brightness_mode 0` y `adb shell settings put system screen_brightness 128` (el valor se anota); la vida en reposo de fábrica y el avatar quieto en el traductor.
2. 30 s en reposo y, después, tres tandas de 2 minutos por modo. Al principio y al final de cada tanda, `adb shell 'cat /proc/$(pidof <applicationId>)/stat'`: utime y stime son los campos 14 y 15 contados tras el último «)» (el 12.º y el 13.º de los que le siguen, porque el nombre del proceso puede llevar espacios), y la tanda vale la diferencia de su suma. `<applicationId>` es el que da `./gradlew makisimiVariants` para la variante (`com.makisimi.app.dev` en `dev`).
3. Al principio y al final de cada tanda, `adb shell dumpsys power | grep -E "mWakefulness=|Display Power: state="` muestra `Awake` y `ON`; una tanda con la pantalla apagada se repite.
4. Cuenta la mediana de las tres tandas de cada modo y el porcentaje de Ahorro frente a Normal.
5. Al terminar, se restauran los tres ajustes anotados y se quita el modo avión.

- [x] **T36** Medir el tiempo de CPU en reposo con Normal
  - Requisitos: RNF-003, RF-008, A-08, A-17
  - Archivos: `specs/004-avatar-y-apariencia/evidencia.md` (nuevo, sección «Exploración del bloque 2»), `specs/004-avatar-y-apariencia/evidencia/cpu-reposo.py` (nuevo), `specs/004-avatar-y-apariencia/evidencia/`
  - Hecho cuando: `evidencia.md` recoge, con el protocolo de CPU y `unityDevDebug` sin cambios locales (Normal es el modo de fábrica), los ajustes del teléfono anotados, las tres tandas de Normal con su valor y la salida de `dumpsys power` de cada una (pantalla encendida en todas), la mediana y los ajustes restaurados (`settings get` devuelve los valores anotados)

- [x] **T94** Medir el tiempo de CPU en reposo con Ahorro y, como dato, con `unityDevRelease`
  - Requisitos: RNF-003, RF-008, A-08, A-17
  - Archivos: `specs/004-avatar-y-apariencia/evidencia.md`, `specs/004-avatar-y-apariencia/evidencia/`
  - Hecho cuando: `evidencia.md` recoge, con el protocolo de CPU y un cambio local sin commit que hace de Ahorro el modo de fábrica, las tres tandas de Ahorro con `unityDevDebug`, su mediana y el porcentaje frente a la mediana de Normal de la T36; como dato, una tanda de Normal y otra de Ahorro con `unityDevRelease` firmada como dice el encabezado; los ajustes del teléfono restaurados y el cambio local revertido (`git status --short` sin nada fuera de `specs/`)

- [x] **T37** Medir el primer `SetAvatar` a cada avatar inactivo desde su entrega
  - Requisitos: RF-002, D-02, A-18
  - Archivos: `specs/004-avatar-y-apariencia/evidencia.md`, `specs/004-avatar-y-apariencia/evidencia/`
  - Hecho cuando: `evidencia.md` recoge, con dos cambios locales sin commit (uno que escribe en logcat, con la etiqueta `MakiEvidence`, la entrega real de cada orden en `UnitySignAvatarGateway`, al vaciar la cola o en el envío directo, y la llegada de cada `avatarChanged`; otro que hace de un avatar inactivo, `SignAvatarIK_Ch07`, `SignAvatarIK_Ch26` o `SignAvatarIK_Ch31`, el valor por defecto del códec de `avatar_id`), tres arranques en frío por avatar (`adb shell am force-stop` y `am start`, sin `avatar_id` guardado): por intento, el tiempo desde la entrega de `SetAvatar` hasta `avatarChanged` (las dos marcas de `MakiEvidence`) y el «Motor IK listo en X ms» del registro de Unity; el peor caso por avatar y en total; y el extracto de logcat de cada intento en `evidencia/`

- [x] **T95** Comprobar qué hace Unity en pausa con un `SetAvatar` pendiente
  - Requisitos: RF-002, D-02, A-31
  - Archivos: `specs/004-avatar-y-apariencia/evidencia.md`, `specs/004-avatar-y-apariencia/evidencia/`
  - Hecho cuando: con las marcas de la T37 y un cambio local sin commit que, 3 s después de que la vía vea listo, escribe una vez con `setAvatarId` un avatar inactivo (una elección de verdad, con su plazo), y con el búfer de eventos vaciado al empezar (`adb logcat -b events -c`), `evidencia.md` recoge: (a) en tres arranques en frío, uno por avatar inactivo, pulsando Inicio (`adb shell input keyevent KEYCODE_HOME`) en cuanto logcat muestra la entrega, el bloqueo del hilo de interfaz, medido con el tiempo que da el mensaje «while trying to pause the Unity Engine» o, si no sale, entre las marcas de `onPause` y `onStop` de `MainActivity` en logcat, y `adb logcat -b events -d | grep -c am_anr` da 0; (b) en otro arranque en frío, pasando a segundo plano 15 s (más que el plazo provisional de 10 s) en cuanto sale la entrega: a los 12 s, `adb shell run-as com.makisimi.app.dev strings files/datastore/user_preferences.preferences_pb` ya no muestra el id (el plazo volvió al valor confirmado) y, tras volver con `am start`, logcat muestra `avatarChanged` después de reanudar y la misma lectura muestra `avatar_id` con el id elegido (la respuesta tardía lo vuelve a guardar, D-02 y A-31)

- [x] **T38** Medir la escritura de DataStore
  - Requisitos: RNF-001, A-17
  - Archivos: `specs/004-avatar-y-apariencia/evidencia.md`
  - Hecho cuando: `evidencia.md` recoge, con un cambio local sin commit que escribe 30 veces el brillo, una por segundo, y anota en logcat (`MakiEvidence`) la duración de cada `edit`, las 30 duraciones en el moto g84 y su p95 por rango más cercano (la 29.ª de las 30 ordenadas)

- [x] **T96** Muestrear el tono de las manos de los cuatro avatares
  - Requisitos: RF-005, A-10
  - Archivos: `specs/004-avatar-y-apariencia/evidencia.md`, `specs/004-avatar-y-apariencia/evidencia/manos.py` (nuevo), `specs/004-avatar-y-apariencia/evidencia/`
  - Hecho cuando: `evidencia/` guarda una captura (`adb exec-out screencap -p`) de Lucía, Valeria, Rosa y Mateo en el traductor, en reposo, con encuadre torso y brillo 100 % (un cambio local sin commit hace de torso y de cada avatar los valores por defecto de sus códecs); `python specs/004-avatar-y-apariencia/evidencia/manos.py` toma de cada captura al menos cinco puntos interiores de cada mano, en las dos manos (palma o dorso, lo que se vea, con zonas iluminadas y en sombra), y da su color, su luminancia relativa con la fórmula de `MakiThemeContrastTest`, la luminancia mínima y la máxima por avatar y, con las dos, cuántos de los seis colores de plan §5 dan 3 a 1 o más frente a su `tint` en claro y en oscuro; `evidencia.md` recoge las coordenadas, los valores y esa tabla

- [x] **T39** Anotar las cifras en el plan, fijar el plazo y resolver lo que pida una decisión
  - Requisitos: RNF-001, RNF-003, RF-002, RF-005, D-02, A-10, A-17
  - Archivos: `specs/004-avatar-y-apariencia/plan.md` (D-02, §5 y §8), `…/avatar-domain/SyncEngineSettingsUseCase.kt` (`AVATAR_CHANGE_TIMEOUT_MILLIS`), `specs/004-avatar-y-apariencia/evidencia.md`
  - Hecho cuando: D-02 lleva el plazo (al menos tres veces el peor primer cambio de la T37) y el bloqueo de la pausa de la T95; §5, la luminancia mínima y la máxima de las manos de cada avatar (T96); §8, el resultado de RNF-003 (T36 y T94) y el p95 de `edit` (T38); `AVATAR_CHANGE_TIMEOUT_MILLIS` vale el plazo anotado; los cambios locales de las T36 a T38 y T94 a T96 están revertidos (`git status --short` solo muestra los documentos, la evidencia y la constante); `./gradlew test lint detekt` termina sin errores; si Ahorro no llega al 30 %, si el bloqueo de la pausa llega a 4 s en algún intento o hay algún ANR (umbral decidido por delegación de David, con su aprobación del 2026-10-24: el ANR salta a 5 s) o si, con la luminancia mínima y la máxima de cada avatar, menos de dos colores dan 3 a 1 en claro o en oscuro (lo que calcula `manos.py`), la alternativa elegida de §8 (en claro, las mismas aplicadas a los tonos claros) consta en `plan.md` como decisión de David o como «decidido por delegación de David, pendiente de su revisión», con su enmienda de la spec si la pide; `validate.py --feature 004` sin errores; la implementación se detiene con la evidencia de la exploración hasta el visto bueno

### Fase 18: Certificación con el motor real — capturas y grabaciones (bloque 5)

Todo con `unityDevDebug` en el moto g84, con la evidencia y sus scripts en `evidencia.md` y `evidencia/`. Al cerrar, las capturas y las grabaciones que pide la certificación están hechas y revisadas.

- [x] **T76** Capturar los cuatro avatares, el brillo y la pantalla Avatar con el motor real
  - Requisitos: RF-001, RF-002, RF-004, RF-007, A-22, A-24
  - Archivos: `specs/004-avatar-y-apariencia/evidencia.md`, `specs/004-avatar-y-apariencia/evidencia/`
  - Hecho cuando: `evidencia.md` enlaza capturas de los cuatro avatares elegidos en la pantalla Avatar; del brillo al 50, 100 y 150 %; del botón de encuadre del traductor con el icono de cara tras elegir «Cara» (RF-004); y de la pantalla Avatar en claro y en oscuro, con la insignia de `dev` sin tapar el título

- [x] **T113** Capturar «Fondo de la app» y los seis colores en claro
  - Requisitos: RF-005, A-10
  - Archivos: `specs/004-avatar-y-apariencia/evidencia.md`, `specs/004-avatar-y-apariencia/evidencia/capturas-colores.py` (nuevo, adaptado de `specs/012-identidad-visual/evidencia/t51-capturas.py`), `specs/004-avatar-y-apariencia/evidencia/`
  - Hecho cuando: `python specs/004-avatar-y-apariencia/evidencia/capturas-colores.py ZT322JPN6C specs/004-avatar-y-apariencia/evidencia claro` deja, para «Fondo de la app» y cada uno de los seis colores (elegidos en la pantalla Avatar), una captura del traductor, de la cabecera del catálogo expandida y compacta, y del indicador de carga en el traductor durante un arranque en frío con ese color guardado (28 capturas), y `evidencia.md` las enlaza

- [x] **T114** Capturar «Fondo de la app» y los seis colores en oscuro
  - Requisitos: RF-005, A-10
  - Archivos: `specs/004-avatar-y-apariencia/evidencia.md`, `specs/004-avatar-y-apariencia/evidencia/`
  - Hecho cuando: con el sistema en oscuro (`adb shell cmd uimode night yes`, restaurado con `night no` al terminar) y el tema de la app en «Sistema», `python specs/004-avatar-y-apariencia/evidencia/capturas-colores.py ZT322JPN6C specs/004-avatar-y-apariencia/evidencia oscuro` deja las mismas 28 capturas en oscuro, y `evidencia.md` las enlaza

- [x] **T77** Grabar el primer cambio a cada avatar sin fotogramas negros
  - Requisitos: RF-002, A-18
  - Archivos: `specs/004-avatar-y-apariencia/evidencia.md`, `specs/004-avatar-y-apariencia/evidencia/cambio-avatar.py` (nuevo, adaptado de `specs/012-identidad-visual/evidencia/t53-transiciones.py`), `specs/004-avatar-y-apariencia/evidencia/`
  - Hecho cuando: `cambio-avatar.py` graba con `screenrecord`, para cada avatar inactivo y en un arranque en frío distinto (así es el primer cambio de su proceso), el cambio desde Lucía elegido en la pantalla Avatar y la vuelta a Lucía, saca los fotogramas con ffmpeg a 15 por segundo y cuenta como negro un píxel con los tres canales por debajo de 40, como la 003 y la 012; el recuento de fotogramas con negro en el rectángulo del escenario es 0 en las seis transiciones (012 RNF-004), y `evidencia.md` recoge el registro y enlaza las grabaciones

- [x] **T115** Medir la reactividad del encuadre, el fondo y el brillo en Normal
  - Requisitos: RNF-001, RF-004, RF-005, RF-007, A-17
  - Archivos: `specs/004-avatar-y-apariencia/evidencia.md`, `specs/004-avatar-y-apariencia/evidencia/reactividad.py` (nuevo, adaptado de `t53-transiciones.py` y `t53-resalte.py` de `specs/012-identidad-visual/evidencia/`), `specs/004-avatar-y-apariencia/evidencia/`
  - Hecho cuando: con «Mostrar toques» (`adb shell settings put system show_touches 1`, restaurado al terminar) y el modo Normal, `reactividad.py` graba con `screenrecord`, saca los fotogramas a 60 por segundo con ffmpeg (`fps=60`, que da un paso fijo de 16,7 ms aunque la grabación vaya a tasa variable y la pantalla a 120 Hz) y mide, en 10 intentos por ajuste, desde el fotograma en que desaparece el círculo del toque (la suelta, cuando actúan los chips, las muestras y el toque en la pista) hasta el primero en que cambia el rectángulo del escenario: encuadre (un chip), fondo (una muestra) y brillo (un toque en la pista un paso más allá del valor, sin arrastrar); con n = 10, el p95 por rango más cercano es el máximo, así que los 10 intentos de cada ajuste quedan por debajo de 300 ms; `evidencia.md` recoge las 30 cifras y el registro

- [x] **T116** Medir la reactividad del encuadre, el fondo y el brillo en Ahorro
  - Requisitos: RNF-001, RF-008, A-17
  - Archivos: `specs/004-avatar-y-apariencia/evidencia.md`, `specs/004-avatar-y-apariencia/evidencia/`
  - Hecho cuando: con el mismo método de la T115 y el modo Ahorro elegido en la pantalla, los 10 intentos del encuadre y del brillo quedan por debajo de 500 ms y los del fondo por debajo de 300 ms (A-17); `evidencia.md` recoge las 30 cifras y el registro

- [x] **T117** Cerrar la fase con la evidencia completa y la revisión de las capturas
  - Requisitos: RF-005, RNF-001, A-24, P5
  - Archivos: `specs/004-avatar-y-apariencia/evidencia.md`
  - Hecho cuando: la revisión de David de las capturas de las T76, T113 y T114 (A-24) consta en `evidencia.md`, o como «decidido por delegación de David, pendiente de su revisión»; `evidencia.md` enlaza cada captura, grabación y registro de la fase; los ajustes del teléfono que tocaron las tareas (modo oscuro, «Mostrar toques») están restaurados; `git status --short` no muestra nada fuera de `specs/004-avatar-y-apariencia/`; `validate.py --feature 004` sin errores; la implementación se detiene con la evidencia de la fase hasta el visto bueno

### Fase 19: Certificación con el motor real — consumo, arranque, restauración y pausa (bloque 5)

Con `unityDevDebug` en el moto g84, salvo donde se dice `mockDevDebug` o `unityDevRelease`. Al cerrar, RNF-003, el arranque en frío, la restauración del proceso, el orden del arranque y la pausa con un cambio pendiente están comprobados con el motor real.

- [x] **T78** Medir el consumo de Ahorro frente a Normal con los modos elegidos en la pantalla
  - Requisitos: RNF-003, RF-008, A-08, A-17
  - Archivos: `specs/004-avatar-y-apariencia/evidencia.md`, `specs/004-avatar-y-apariencia/evidencia/`
  - Hecho cuando: `evidencia.md` recoge, con el protocolo de CPU de la fase 8 (`evidencia/cpu-reposo.py`) y los modos elegidos en la pantalla Avatar, tres tandas por modo con `unityDevDebug`, la pantalla encendida en todas (`dumpsys power`) y los ajustes del teléfono restaurados; la mediana de Ahorro queda al menos un 30 % por debajo de la de Normal (o el umbral que fijó la T39); y, como dato, una tanda por modo con `unityDevRelease` firmada con la clave de depuración

- [x] **T118** Medir el arranque en frío después de la puerta con el fondo
  - Requisitos: RF-009, D-06
  - Archivos: `specs/004-avatar-y-apariencia/evidencia.md`
  - Hecho cuando: con el método y la variante de la T108 (`mockDevDebug`, diez arranques en frío con `am force-stop` y `am start -W`) sobre el commit actual, `evidencia.md` recoge la mediana, el mínimo y el máximo de `TotalTime` junto a los de la T108: las dos medianas quedan por debajo de 2 s (001) y se anota la diferencia (plan §8); si la T108 no se hizo, el «antes» se compila del commit anterior a la T67 en un árbol aparte (`git worktree add <ruta-temporal> <commit>`, con `local.properties` y `app/google-services.json` copiados sin añadirlos al índice, y `git worktree remove --force <ruta-temporal>` al terminar)

- [x] **T79** Comprobar con el motor real la restauración del proceso en el catálogo
  - Requisitos: RF-009, D-17
  - Archivos: `specs/004-avatar-y-apariencia/evidencia.md`, `specs/004-avatar-y-apariencia/evidencia/`
  - Hecho cuando: `evidencia.md` recoge cinco `adb shell am kill com.makisimi.app.dev` con la app en segundo plano en el catálogo (`pidof` vacío tras cada uno), volviendo cada vez desde recientes, con el torso en la cabecera expandida (una captura por vuelta) (D-17)

- [x] **T119** Comprobar la restauración del proceso en la pantalla Avatar
  - Requisitos: RF-004, RF-015, D-01
  - Archivos: `specs/004-avatar-y-apariencia/evidencia.md`, `specs/004-avatar-y-apariencia/evidencia/`
  - Hecho cuando: `evidencia.md` recoge, con `mockDevDebug` y con `unityDevDebug`, un `adb shell am kill com.makisimi.app.dev` con la app en segundo plano en Ajustes > Avatar y, al volver sin pasar por el traductor, elegir «Cara» y verla aplicada: la superficie simulada anuncia «Cara» (captura) y, con el motor real, el avatar se ve en cara (captura) (RF-015)

- [x] **T120** Comprobar con el motor real el orden del arranque y la vuelta tras salir con Atrás
  - Requisitos: RF-002, RF-009, D-01, D-17
  - Archivos: `specs/004-avatar-y-apariencia/evidencia.md`, `specs/004-avatar-y-apariencia/evidencia/`
  - Hecho cuando: `evidencia.md` recoge, con Mateo, torso, Arena, vida en reposo al 40 %, brillo 120 % y Ahorro elegidos en la pantalla y una variante sin commit que escribe en logcat (`MakiEvidence`) cada orden que entrega `UnitySignAvatarGateway`, un arranque en frío en el que `SetAvatar`, `SetFraming`, `SetIdleMotion`, `SetBrightness` y `SetFrameRates` salen una vez cada una y en ese orden (extracto de logcat) y una captura de Mateo sobre la escena Arena; y salir con Atrás y volver con un PID distinto (`pidof` antes y después) y Mateo visible (captura) (plan §8); la variante, revertida

- [x] **T80** Comprobar con el motor real la pausa con un cambio de avatar pendiente, Atrás y el modo avión
  - Requisitos: RF-002, RF-014, D-02, P9
  - Archivos: `specs/004-avatar-y-apariencia/evidencia.md`
  - Hecho cuando: `evidencia.md` recoge (a) con el método de la T95, elegir en la pantalla un avatar nunca cargado y pulsar Inicio en el acto: el bloqueo del hilo de interfaz y `adb logcat -b events -d | grep -c am_anr` en 0; (b) elegir otro avatar nunca cargado, pasar a segundo plano más tiempo que el plazo y volver: logcat muestra `avatarChanged` después de reanudar y el estado final es que ninguna fila dice «Cambiando…», la lista marca actual el avatar elegido y `adb shell run-as com.makisimi.app.dev strings files/datastore/user_preferences.preferences_pb` muestra su id en `avatar_id`, aunque la respuesta llegó después del plazo (D-02); Atrás del sistema y el botón de la barra de la pantalla Avatar vuelven a Ajustes; y, en modo avión, la app arranca y la pantalla Avatar cambia de avatar y de brillo

- [x] **T121** Cerrar la fase con la evidencia completa
  - Requisitos: RNF-003, RF-009, D-02
  - Archivos: `specs/004-avatar-y-apariencia/evidencia.md`
  - Hecho cuando: `evidencia.md` enlaza cada medida, extracto y captura de la fase; las variantes sin commit están revertidas y los ajustes del teléfono restaurados; `git status --short` no muestra nada fuera de `specs/004-avatar-y-apariencia/`; `validate.py --feature 004` sin errores; la implementación se detiene con la evidencia de la fase hasta el visto bueno

### Fase 20: Certificación — accesibilidad, analítica y comprobación final (bloque 5)

Al cerrar, la funcionalidad queda lista para la verificación independiente de la etapa 7.

- [x] **T81** Recorrer la pantalla Avatar con TalkBack y con un teclado físico
  - Cierre (2026-10-23): dada por cerrada por decisión de David, sin el recorrido con TalkBack de los pasos 2 a 6 (no se puede guiar por adb en el moto g84; la parte del teclado físico sí pasa).
  - Nota (2026-10-23): la parte del teclado está hecha (evidencia.md, «T81»); TalkBack no se deja guiar por adb en el moto g84 (los gestos y atajos inyectados no mueven el foco y uiautomator lo suspende): los pasos (2) a (6) necesitan a una persona.
  - Requisitos: RNF-002, RF-006, RF-007
  - Archivos: `specs/004-avatar-y-apariencia/evidencia.md`, `specs/004-avatar-y-apariencia/evidencia/`
  - Hecho cuando: `evidencia.md` recoge el guion, quién lo ejecutó (David o, por delegación, el agente) y, por cada paso, lo anunciado, con una grabación `screenrecord` en `evidencia/` hecha con «Mostrar salida de voz» de TalkBack activado: (1) abrir Ajustes > Avatar con TalkBack; (2) la lista anuncia cada avatar y «Predeterminado, actual» en Lucía; (3) el brillo anuncia «Brillo» y «100 %», y deslizar arriba y abajo lo lleva a 110 % y de vuelta a 100 %; (4) lo mismo con la intensidad, en pasos de 10; (5) cada muestra anuncia su nombre y su papel de botón de opción; (6) el interruptor anuncia su nombre, su estado y su papel; y, sin TalkBack y con el foco en el brillo, `adb shell input keyevent KEYCODE_DPAD_RIGHT` lo sube un paso (capturas antes y después)

- [x] **T122** Comprobar la analítica de los ajustes con y sin consentimiento
  - Requisitos: RF-013, P8
  - Archivos: `specs/004-avatar-y-apariencia/evidencia.md`
  - Hecho cuando: con `unityDevDebug`, `adb shell setprop debug.firebase.analytics.app com.makisimi.app.dev`, `adb shell setprop log.tag.FA VERBOSE` y `adb shell setprop log.tag.FA-SVC VERBOSE`: (1) con una variante sin commit que llama a `setAnalyticsConsent(Granted)` al arrancar (hasta la 005 no hay interfaz para concederlo), logcat muestra un `setting_changed` con `setting` y `setting_value` por cada ajuste cambiado en la pantalla (avatar, encuadre, fondo, vida en reposo, brillo y modo), un `appearance_reset` y la propiedad `avatar_id`, sin ningún parámetro `value` ni texto del usuario (extracto en `evidencia.md`; captura de DebugView si está a mano); (2) con la variante revertida y los datos de la app borrados (`adb shell pm clear com.makisimi.app.dev`, consentimiento `Unknown`), los mismos pasos dejan en logcat 0 líneas de Analytics relevantes, contadas como en `specs/002-traductor/evidencia.md` («RNF-003 — Privacidad»); al terminar, `adb shell setprop debug.firebase.analytics.app .none.` y `git status --short` sin nada fuera de `specs/`

- [x] **T123** Comprobar P3 sin el módulo de Unity y la variante release
  - Requisitos: RF-002, RF-007, RF-014, P3, P8
  - Archivos: `specs/004-avatar-y-apariencia/evidencia.md`, `specs/004-avatar-y-apariencia/evidencia/`
  - Hecho cuando: en un árbol de trabajo aparte (`git worktree add <ruta-temporal> HEAD`; `core/unity/unityLibrary` no se versiona, así que no está), con `local.properties` y `app/google-services.json` copiados sin añadirlos al índice, `./gradlew :app:assembleMockDevDebug test` termina sin errores, y después `git worktree remove --force <ruta-temporal>`; `./gradlew :app:bundleUnityProdRelease` termina sin errores y `grep requested-visible-insets app/build/intermediates/merged_manifest/unityProdRelease/processUnityProdReleaseMainManifest/AndroidManifest.xml` muestra `StatusBars|NavigationBars`; con `unityDevRelease` firmada con la clave de depuración en el moto g84, la app arranca, abre Ajustes > Avatar y cambia de avatar y de brillo (capturas); `evidencia.md` recoge las salidas

- [x] **T82** Ejecutar la suite completa y todas las comprobaciones
  - Cierre (2026-10-23): dada por cerrada por decisión de David, sin esperar a la T81; todas sus comprobaciones pasan en el moto g84 y las de los emuladores constan en la evidencia.
  - Nota (2026-10-23): todas las comprobaciones pasan en el moto g84 sobre `2e97822` (evidencia.md, «T82») y las de los emuladores constan en `4b9651a`; queda abierta solo por los pasos de TalkBack de la T81.
  - Requisitos: RF-001, RF-002, RF-003, RF-004, RF-005, RF-006, RF-007, RF-008, RF-009, RF-010, RF-011, RF-012, RF-013, RF-014, RF-015, RNF-001, RNF-002, RNF-003
  - Archivos: —
  - Hecho cuando: `./gradlew test lint detekt`, `./gradlew -p build-logic test`, `./gradlew :core:database:connectedDebugAndroidTest`, la suite instrumentada en los dos dispositivos y `FontScaleTest` en el de letra grande, `./gradlew :app:assembleUnityDevDebug`, `python -m unittest discover -s tools/tests`, `python tools/check_versions.py`, `python tools/check_design_tokens.py`, `python tools/check_remote_config.py`, `python tools/check_forbidden_imports.py`, `python .claude/skills/android-architecture/scripts/audit_modules.py .` y `python .claude/skills/android-security/scripts/audit_security.py .` terminan todos con 0; `gradle/verification-metadata.xml` no cambia (sin dependencias nuevas, P7); `evidencia.md` enlaza las comprobaciones de las T36 a T39, T94 a T96, T108, T73, T76 a T81 y T113 a T123; `python .claude/skills/sdd-workflow/scripts/validate.py --feature 004` termina sin errores; la implementación se detiene para la certificación

### Pruebas en el segundo dispositivo y revisión pendientes (de las fases 7, 12, 14 y 16)

Su código y sus pruebas pasan en el moto g84 (2026-10-22); falta lo que piden en `maki_x86_64_api36`, en el de letra grande o en `evidencia.md`.

- [x] **T35** Cerrar el bloque 2 con la suite completa en verde en los dos dispositivos
  - Requisitos: RF-004, RF-009, RF-015, D-01, D-17
  - Archivos: las instrumentadas existentes que haya roto la vía nueva (solo se ajustan esperas, nunca aserciones)
  - Hecho cuando: `./gradlew test lint detekt` termina sin errores; la suite instrumentada termina en verde en los dos dispositivos, con `TranslatorControlsTest` viendo el encuadre en la superficie simulada y `AvatarHeaderTest` el torso de la cabecera; `python .claude/skills/android-architecture/scripts/audit_modules.py .` y `python tools/check_forbidden_imports.py` sin hallazgos; `validate.py --feature 004` sin errores; la implementación se detiene con la evidencia del bloque 2 hasta el visto bueno

- [x] **T57** Cerrar la fase con la suite en verde, los nombres del ViewModel y la revisión MVI
  - Requisitos: RF-002, RF-006, RF-007, RF-012, RF-013, D-04, P4
  - Archivos: `specs/004-avatar-y-apariencia/evidencia.md` (sección «Fase 12: contrato MVI»)
  - Hecho cuando: `./gradlew test lint detekt` termina sin errores y `./gradlew :app:assembleMockDevDebug` compila; `python specs/004-avatar-y-apariencia/evidencia/nombres-de-pruebas.py AvatarSettingsViewModelTest feature/avatar/presentation/src/test/kotlin/com/makisimi/feature/avatar/presentation/AvatarSettingsViewModelTest.kt` sale con 0; `evidencia.md` anota cada punto de la lista de comprobación de `.claude/skills/android-mvi-compose/SKILL.md` con su resultado («sí», «no» o «no aplica», con el archivo y la línea que lo muestran) y ninguno queda en «no»; `validate.py --feature 004` sin errores; la implementación se detiene con la evidencia de la fase hasta el visto bueno

- [x] **T65** Cerrar la fase con la suite en verde en los dos dispositivos
  - Requisitos: RF-001, RF-002, RF-011, RF-014, D-08, D-09
  - Archivos: las instrumentadas existentes que hayan roto los controles o el gateway sustituido (solo se ajustan esperas, nunca aserciones)
  - Hecho cuando: `./gradlew test lint detekt` termina sin errores; la suite instrumentada termina en verde en los dos dispositivos, incluida `CatalogEngineStatesTest`, que corre en la misma suite después de `AvatarEngineStatesTest`; `python .claude/skills/android-architecture/scripts/audit_modules.py .` sin errores; `validate.py --feature 004` sin errores; la implementación se detiene con la evidencia de la fase hasta el visto bueno

- [x] **T70** Comprobar el fondo en oscuro y la pantalla Avatar con letra grande
  - Requisitos: RF-005, RNF-002, D-09
  - Archivos: `…/androidTest/ThemeIdentityTest.kt`, `…/androidTest/FontScaleTest.kt`
  - Hecho cuando: sobre la 012 cerrada (condición de entrada), `ThemeIdentityTest` pasa en el moto g84 con «enOscuroConArenaElTraductorPublicaLaVarianteOscura» y la existente «enOscuroElTraductorPublicaLaEscenaConElTinteOscuro»; `FontScaleTest` pasa en el moto g84 y en el de letra grande con «alDoscientosLaPantallaAvatarNoDesbordaYNadaPasaBajoElEscenario» y las existentes

- [x] **T71** [P] Mostrar el aviso de la app encima de la píldora en cualquier sección
  - Requisitos: RF-003, D-11, A-13
  - Archivos: `…/app/ui/AppNoticeHost.kt` (nuevo), `…/app/ui/MainScaffold.kt`, `…/app/ui/MainTestTags.kt` (`APP_NOTICE`), `app/src/main/res/values/strings.xml` (`app_notice_avatar_retired`), `…/androidTest/AppNoticeHostTest.kt` (nueva)
  - Hecho cuando: `./gradlew :app:connectedMockDevDebugAndroidTest -Pandroid.testInstrumentationRunnerArguments.class=com.makisimi.app.AppNoticeHostTest` pasa en el moto g84 y en `maki_x86_64_api36` con «elAvisoDelAvatarRetiradoSeVeEnteroEncimaDeLaPildoraEsRegionVivaEducadaYUnSoloNodo», publicando en `AppNotices`, y antes de publicar no existe ningún nodo `APP_NOTICE` (sin aviso no hay `Popup`); el `Popup` va subido `sectionBottomPadding()`, no enfocable y con `SnackbarDuration.Long`

- [x] **T112** Dejar el aviso de la app encima del teclado y junto al aviso del catálogo
  - Requisitos: RF-003, D-11, A-33
  - Archivos: `…/androidTest/AppNoticeHostTest.kt`, `…/app/ui/AppNoticeHost.kt` (solo si alguna no pasa)
  - Hecho cuando: `AppNoticeHostTest` pasa en el moto g84 y en `maki_x86_64_api36` (con `show_ime_with_hard_keyboard 1`) además con «conElTecladoDeLaBusquedaAbiertoElAvisoQuedaEncimaDelTeclado» y «conElAvisoDeLaAppVisibleEntrarAlCatalogoYAvisarDejaLasDosRegionesVivas», publicando en `AppNotices`; si pasan al escribirlas, porque el desplazamiento de la T71 ya lo cumple, son de regresión y el rojo de la primera se enseña quitando un momento el desplazamiento `sectionBottomPadding()` del `Popup`

- [x] **T72** Cerrar el bloque 4 con la suite completa en verde
  - Requisitos: RF-001, RF-003, RF-005, RF-009, RF-014, RNF-002, D-05, D-06, D-11
  - Archivos: las instrumentadas existentes que hayan roto la escena oscura, la letra grande o el anfitrión de avisos (solo se ajustan esperas, nunca aserciones), `specs/004-avatar-y-apariencia/evidencia/`
  - Hecho cuando: `./gradlew test lint detekt` termina sin errores; la suite instrumentada termina en verde en los dos dispositivos y `FontScaleTest` en el de letra grande; `python tools/check_design_tokens.py`, `python tools/check_forbidden_imports.py` y `python .claude/skills/android-architecture/scripts/audit_modules.py .` sin hallazgos; `evidencia/` guarda, para la revisión, capturas de la pantalla Avatar con `mockDevDebug` en claro y en oscuro y de la superficie simulada con el brillo al 50 y al 150 % (la silueta más clara u oscura de la T63); `validate.py --feature 004` sin errores; la implementación se detiene con la evidencia del bloque 4 hasta el visto bueno

### Otras tareas de evidencia (de las fases 15 y 17)

- [x] **T108** Medir el arranque en frío antes de la puerta con el fondo
  - Requisitos: RF-009, D-06
  - Archivos: `specs/004-avatar-y-apariencia/evidencia.md` (sección «Arranque en frío»)
  - Hecho cuando: antes de empezar la T67, con `mockDevDebug` compilado del commit de ese momento e instalado en el moto g84 y la app abierta una vez, diez arranques en frío (`adb shell am force-stop com.makisimi.app.dev` y `adb shell am start -W -n com.makisimi.app.dev/com.makisimi.app.MainActivity`), y `evidencia.md` recoge el commit, la mediana, el mínimo y el máximo de `TotalTime`, como `specs/012-identidad-visual/evidencia.md` («Arranque en frío»)

- [x] **T73** [P] Pedir al reproductor de Unity que no oculte la barra de estado
  - Requisitos: D-14, A-16, P8
  - Archivos: `app/src/unity/AndroidManifest.xml`, `docs/unity.md`, `specs/004-avatar-y-apariencia/evidencia.md`, `specs/004-avatar-y-apariencia/evidencia/`
  - Hecho cuando: tras `./gradlew :app:processUnityDevDebugMainManifest :app:processUnityProdReleaseMainManifest`, `grep requested-visible-insets` en `app/build/intermediates/merged_manifest/unityDevDebug/processUnityDevDebugMainManifest/AndroidManifest.xml` y en `app/build/intermediates/merged_manifest/unityProdRelease/processUnityProdReleaseMainManifest/AndroidManifest.xml` muestra `StatusBars|NavigationBars` (`tools:replace="android:value"`); en el moto g84, `adb shell dumpsys window | grep -iE "statusBars.*visible"` da con `unityDevDebug` la misma salida que con `mockDevDebug` (la barra de estado visible), y `evidencia.md` recoge las dos salidas y capturas del traductor y de la pantalla Avatar sin nada bajo la barra; `python .claude/skills/android-security/scripts/audit_security.py .` termina con 0 errores; `docs/unity.md` explica el meta-dato y recoge la petición de A-22 a Rimaq (§6 de `api-android.md` con los cuatro avatares y, en §1, qué hacen `SetIdleMotion`, `SetFrameRates` y `SetBrightness` al rechazar un valor)

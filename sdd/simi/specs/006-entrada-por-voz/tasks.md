# Tareas 006: Entrada por voz

> **Estado:** Aprobado
> **Aprobado:** 2026-10-22, por delegación de David, con su aprobación del 2026-10-24, con la versión 2.
> **Plan:** [plan.md](plan.md) · **Especificación:** [spec.md](spec.md)
> **Versión 2 (2026-10-22):** pasa la auditoría del desglose del mismo día (orden y cobertura de las pruebas, tamaño y condiciones comprobables, y método de la exploración, de las instrumentadas y de la certificación): 32 hallazgos, 8 mayores y 24 menores, varios repetidos entre enfoques y ninguno bloqueante, todos resueltos en esta versión. Cambia sobre todo:
> - La puerta de los nombres (T01) es un bucle que falla por sí solo y busca palabras completas, también los nombres de la 005 que la 006 amplía o cita letra por letra: sus pruebas, sus textos, la comprobación de 005 D-20 y los valores de `ExternalOutcome`, `SettingSaveResult` y `PreferenceWriteFailure`. Fija además el nombre del ajuste del `font_scale` real que usan la T125 y la T126. La entrada comprueba también el módulo de Unity y `google-services.json`.
> - Toda instrumentada que lanza `MainActivity` fija el puerto de voz: `launchApp` lo deja sin servicio salvo que el caso pida otro (T57), y `SpeechGatewayRule` va también en las clases que no miran la voz (T159 y T160), con una búsqueda que lo comprueba al cerrar el bloque 4 (T130). Es un ajuste de D-18, decidido por delegación de David, con su aprobación del 2026-10-24, que la T57 escribe en el plan.
> - El adaptador real tiene una instrumentada sin nadie que hable (`SystemSpeechRecognitionGatewayTest`, T13), y `speechModule` pasa a la T14. `TimeSource.WithComparableMarks` entra en `handBuilt` en la T45, que registra `DictateUseCase`, y `KoinGraphTest` gana `Context` si aún no lo tiene (T14).
> - Las pruebas que esperan el resultado en el campo parten de «Traducir al terminar de dictar» desactivada (T84, T85 y T102, comprobado en la T86), `TranslatorKeyboardTest` reinicia los ajustes (T58), y las medidas de la T127 y la T128 terminan cada dictado con «Cancelar».
> - Entran las pruebas que faltaban: el campo enfocado al terminar, «Cancelar» con un parcial visible, la gracia sin parciales, cancelar durante la espera de TalkBack, el «Preparando…» tardío, el anuncio con aviso, los fallos esperados fuera de `AppLogger`, el cableado del ViewModel de «Terminar», del permiso y de «Continuar», la petición de `RECORD_AUDIO` desde la Route (T163), «Ahora no» con el flotante, nada pedido al volver de los ajustes, `setting_changed` desde la tarjeta y la vuelta a Ajustes sin servicio (T166). `ConsentChainTest`, de la 005, se adapta a `SettingsUseCases` (T48 y T118).
> - Las tareas grandes se parten con números nuevos (T157 a T171), sin renumerar. La T88 pasa a la fase 16, con los demás casos del resultado en la app, y la certificación en el moto g84 se parte en dos fases, así que las fases pasan de 24 a 25. Las fases 10 y 11 cierran también con la suite instrumentada.
> - Las condiciones ganan su comando o su número: los márgenes de los plazos y de la espera de TalkBack (T26 y T129), las medidas sin la cota en los emuladores (T127 y T128), el recuento de funciones del ViewModel (T59) y de las notas «Revisada por la 006» (T02), y las clases de la franja de la 002 (T113). Las fechas de la política se fijan con el texto final (T132).
> - La prueba manual del permiso se instala y se lanza sin `connectedAndroidTest` y espera a la persona en toda la secuencia de «No volver a preguntar» (T99 y T149). La certificación dice cómo se instala la app y quién habla, comprueba el permiso concedido y que lo dictado no llega a logcat, tiene salida para los casos que quizá no se pueden provocar, prueba la variante release con R8 en el teléfono (T171) y compila el bundle de tienda (T156).
> - Las notas que la auditoría pedía en el plan (§3, §4, D-15, D-18, la fila de §8 y §10) las escriben las tareas que hacen el cambio, en su mismo commit (T02, T13, T57 y T84), porque esta revisión solo toca `tasks.md`.
>
> **Versión 1 (2026-10-22):** primer desglose, sobre el plan aprobado (versión 3). David pidió el 2026-10-22 que la 004, la 005 y la 006 tengan por ahora solo sus documentos, sin código. Por eso estas tareas se escriben con la 004 en «implementar (5/7)» con 0 de 123 tareas, la 005 en «implementar (5/7)» con 0 de 141 y su plan en una revisión paralela, y la spec, el plan y el parche 1.1.2 de la constitución de la 006 sin commit. El plan pedía desglosar con la 005 certificada (cabecera, «Depende de», y §8, fila «La 004 o la 005 cambian nombres al implementarse»). Desglosar antes, con la T01 como puerta de los nombres, como hizo la 005 con la 004 (005 T01), se decidió por delegación de David, con su aprobación del 2026-10-24. Las demás decisiones propias del desglose se toman por la misma delegación y cuentan con su aprobación del 2026-10-24:
> - Las anotaciones «Revisada por la 006», que el plan pone en la T01, van en la T02, justo detrás de la puerta: las dos juntas pasarían de 30 minutos. La T02 cambia esa referencia en la cabecera, §3, D-15, la fila de §8 y §10 del plan (versión 2).
> - El controlador del dictado se construye en la JVM (fases 10 y 11) antes de que el ViewModel recoja lo que produce (fase 13), porque cada resultado nuevo obliga a tocar el `when` del ViewModel y el de la Route; la petición del permiso al sistema entra después, en la fase 14. Desde la versión 2, el lanzador de la Route tiene su propia prueba, escrita antes y vista fallar porque no se pide nada (T163), y el cableado del ViewModel, la suya en la JVM (T90, T91 y T161).
> - Las pruebas de la app que solo recorren lo que ya dejaron tareas anteriores van marcadas «de caracterización» y dicen cómo se enseña su rojo.
> - Lo que encuentra la exploración del servicio real se anota en D-03 y en `evidencia.md`. `verification.md`, que el plan nombra y no existe hasta la etapa 7, lo toma de ahí.
> - La comprobación de qué deja instalado `connectedAndroidTest`, que D-05 pone en «la primera tarea de [B4]», va en la T57, que es esa tarea.
> - Los nombres de prueba que el plan no fija los fija la tarea y van marcados «(nueva)», también los métodos de `SpeechExplorationTest`, uno por grupo de pasos del guion de D-03.
>
> **Alcance alrededor del propósito de la spec, ya aceptado por el plan:** la espera del inicio de la 002 sale a `PendingTranslation` sin cambiar su comportamiento, por el límite de funciones de detekt (D-04); `MakiTextField` gana una sobrecarga y `MakiConfirmDialog` la etiqueta `confirmClickLabel` (revisa 004 D-10); `launchApp` de la 005 pasa a restaurar cualquier tipo y `CatalogTestSupport` gana una medida desde el hilo principal, solo para las pruebas (D-18, H-67, H-97); y la franja de la 002 calla mientras se dicta (enmienda de 002 RNF-002, H-75). Ninguna tarea construye nada fuera de la spec y del plan. La versión 2 solo añade pruebas, comprobaciones y evidencia (la instrumentada del adaptador, la regla del puerto en las clases que no miran la voz, la variante release y el bundle de tienda); tampoco construye nada fuera de ellos.

Convenciones de este desglose: los comandos se ejecutan desde la raíz del repositorio, en Git Bash; `./gradlew` es `.\gradlew` en PowerShell. Paquete base `com.makisimi`. Abreviaturas de rutas:

- `…/model/` es `core/model/src/main/kotlin/com/makisimi/core/model/`, y `…/model-test/`, `core/model/src/test/kotlin/com/makisimi/core/model/`;
- `…/testing/` y `…/testing-test/`, lo mismo bajo `core/testing/` con el paquete `com.makisimi.core.testing`;
- `…/speech/`, `…/speech-test/` y `…/speech-androidTest/`, `core/speech/src/main/kotlin/com/makisimi/core/speech/`, su `src/test/...` y su `src/androidTest/kotlin/com/makisimi/core/speech/`;
- `…/datastore/` y `…/datastore-test/`, lo mismo bajo `core/datastore/` con `com.makisimi.core.datastore`; `…/analytics/` y `…/analytics-test/`, bajo `core/analytics/` con `com.makisimi.core.analytics`;
- `…/designsystem/` y `…/designsystem-test/`, `core/designsystem/src/main/kotlin/com/makisimi/core/designsystem/` y su `src/test/...`;
- `…/translate-domain/` y `…/translate-domain-test/`, `feature/translate/domain/src/main/kotlin/com/makisimi/feature/translate/domain/` y su `src/test/...`;
- `…/translate-ui/` y `…/translate-ui-test/`, lo mismo bajo `feature/translate/presentation/` con `com.makisimi.feature.translate.presentation`; `…/translate-res/`, `feature/translate/presentation/src/main/res/values/`;
- `…/settings-domain/`, `…/settings-domain-test/`, `…/settings-ui/`, `…/settings-ui-test/` y `…/settings-res/`, lo mismo bajo `feature/settings/` (los deja la 005);
- `…/app/`, `app/src/main/kotlin/com/makisimi/app/`; `…/app-test/`, `app/src/test/kotlin/com/makisimi/app/`; `…/androidTest/`, `app/src/androidTest/kotlin/com/makisimi/app/`.

Cada tarea que añade comportamiento escribe primero su prueba y la ve fallar por el motivo esperado antes de escribir el código (`06-implement.md`). Los nombres de las pruebas son los de la trazabilidad del plan (§4 y §9): en JVM, en español entre comillas invertidas; en las instrumentadas, la frase en camelCase; en Python, en snake_case. Los que el plan no fija los fija la tarea y van marcados «(nueva)». Una prueba que no puede fallar en la fase roja, porque el comportamiento lo dejó una tarea anterior, va marcada «de regresión» o «de caracterización», y la tarea dice cómo se enseña su rojo: quitando un momento lo que la hace pasar, cambio que se deshace antes de terminar. La salida real de esa ejecución en rojo va en la tabla de evidencia de la fase. Los filtros de una clase JVM van con `--tests`: `test` en los módulos JVM (`:core:model`, `:core:testing`, `:feature:translate:domain`, `:feature:settings:domain`), `testDebugUnitTest` en las librerías Android (`:core:speech`, `:core:datastore`, `:core:analytics`, `:core:designsystem`, `:feature:translate:presentation`, `:feature:settings:presentation`) y `testMockDevDebugUnitTest` en `:app`. Los de Python, con `python -m unittest discover -s tools/tests -p "<archivo>"`. Los de una instrumentada, con `-Pandroid.testInstrumentationRunnerArguments.class=com.makisimi.app.<Clase>`, una clase por invocación, o `<Clase>#<método>` para un caso.

Las instrumentadas de la app corren con el flavor `mock`. Un AVD arrancado solo tiene el serial `emulator-5554`, así que se arrancan de uno en uno:

- moto g84 (API 35, navegación de tres botones): `ANDROID_SERIAL=ZT322JPN6C ./gradlew :app:connectedMockDevDebugAndroidTest`;
- `maki_x86_64_api36` (gestos): primero `adb -s emulator-5554 shell settings put secure show_ime_with_hard_keyboard 1` y después `ANDROID_SERIAL=emulator-5554 ./gradlew :app:connectedMockDevDebugAndroidTest`;
- `maki_x86_64_55in` (letra grande): `ANDROID_SERIAL=emulator-5554 ./gradlew :app:connectedMockDevDebugAndroidTest -Pandroid.testInstrumentationRunnerArguments.class=com.makisimi.app.FontScaleTest`, y desde la fase 20 también los dos casos de letra grande de `TranslatorVoiceTest` y `TranslatorVoicePermissionTest`, cada uno con su `#método`;
- `maki_x86_64_api26` (Android 8.0, `google_apis`, tres botones): `ANDROID_SERIAL=emulator-5554 ./gradlew :app:connectedMockDevDebugAndroidTest -Pandroid.testInstrumentationRunnerArguments.class=com.makisimi.app.<Clase>`, con `MakiComponentsTest`, `TranslatorKeyboardTest` y, desde que existe, `TranslatorVoicePermissionTest` (plan §9).

«La suite instrumentada en el moto g84» es el primer comando; «en los dos dispositivos», el primero y el segundo; «y en el de letra grande», además el tercero; «y en Android 8.0», además el cuarto con sus clases. Una clase sola añade su filtro al comando de su dispositivo. «La suite del adaptador en el moto g84» es `ANDROID_SERIAL=ZT322JPN6C ./gradlew :core:speech:connectedDebugAndroidTest`, con `-Pandroid.testInstrumentationRunnerArguments.class=com.makisimi.core.speech.<Clase>` para una clase.

Toda instrumentada que lanza `MainActivity` fija el puerto de voz, así que ninguna depende de que el dispositivo traiga un servicio de reconocimiento (D-18, con el ajuste de la T57). Las que lanzan la Activity en cada caso con `SettingsTestSupport.launchApp(overrides)` después de `resetSettings()` reciben por defecto un `FakeSpeechRecognitionGateway` sin servicio y una `MicrophoneDenialMemory` nueva (T57): son `TranslatorVoiceTest`, `TranslatorVoicePermissionTest` y `SettingsTest`, que pasan además las sustituciones de `VoiceTestSupport` (el puerto disponible o no, la bandera, la analítica y la memoria), y las demás clases de la 005 (`SettingsNavigationTest`, `AboutTest`, `LegalDocumentTest`, `LicensesTest` y `SystemThemeTest`). Las que siguen con `createAndroidComposeRule<MainActivity>` o `ActivityScenario` llevan `SpeechGatewayRule` con `order = 0`: con el servicio disponible, `TranslatorKeyboardTest`, `PopupAccessibilityTest`, `IdentityShadowsTest`, `DockKeyboardTest` y `FontScaleTest` (T58 y T159); sin servicio, `MainActivityMockTest`, salvo su caso de Ajustes con la voz (T123), y todas las demás (T160). Una prueba que «parte de la opción desactivada» escribe `setVoiceAutoTranslate(false)` con el `UserPreferencesRepository` del grafo antes de `launchApp` o, en las clases con `SpeechGatewayRule`, antes de tocar «Dictar»; `resetSettings()` la devuelve a activada en `@After`. Ninguna instrumentada concede ni revoca permisos; el permiso lo dice `FakeSpeechRecognitionGateway.permissionGranted`, y la explicación y la respuesta del sistema, el registro y la costura falsos de `VoiceTestSupport`. El modo oscuro del teléfono se simula con `setApplicationNightMode` desde la API 31, nunca con `cmd uimode` (D-18).

La evidencia, con los scripts que la sacan, queda en `specs/006-entrada-por-voz/evidencia.md` y `specs/006-entrada-por-voz/evidencia/`; en Git Bash, los comandos de `adb` con rutas del dispositivo llevan `MSYS_NO_PATHCONV=1`. El id de la app en dev es `com.makisimi.app.dev`. «La base de la 006» es el commit `docs(specs)` de la condición de entrada, cuyo hash apunta la T01 en `evidencia.md`; «la base de una fase», el commit anterior a su primera tarea, que anota la evidencia de la fase. Las comprobaciones con el motor real usan `unityDevDebug` en el moto g84 (necesita `core/unity/unityLibrary`; `docs/unity.md`). Cuando una tarea usa la app instalada, la instala antes con `./gradlew :app:installMockDevDebug` o `./gradlew :app:installUnityDevDebug`, que comparten el id y conservan los permisos concedidos; «el permiso concedido» es que `adb shell dumpsys package com.makisimi.app.dev | grep RECORD_AUDIO` muestra `granted=true`. «El estado inicial del permiso» (plan §9, H-93) se pone así: en la API 30 o más, `adb shell pm revoke com.makisimi.app.dev android.permission.RECORD_AUDIO` y `adb shell pm clear-permission-flags com.makisimi.app.dev android.permission.RECORD_AUDIO user-set user-fixed` (si una imagen no tiene el comando, desinstalar e instalar); en `maki_x86_64_api26`, desinstalar e instalar; y después `adb shell dumpsys package com.makisimi.app.dev` muestra `RECORD_AUDIO` sin conceder y sin esas marcas.

Toda tarea termina además, como pide AGENTS.md, con `./gradlew test lint detekt`, `python tools/check_design_tokens.py` y `python .claude/skills/sdd-workflow/scripts/validate.py --feature 006` sin errores; la que toca módulos o dependencias, también con `python .claude/skills/android-architecture/scripts/audit_modules.py .`; la que toca el manifiesto, con `python .claude/skills/android-security/scripts/audit_security.py .`; y la que toca `tools/`, con `python -m unittest discover -s tools/tests`. Mientras se trabaja basta con las pruebas del módulo; la suite completa se ejecuta una vez al terminar la tarea. Como detekt corre con `warningsAsErrors` y `maxIssues: 0`, cada dependencia de un constructor y cada parámetro entran en la tarea que los usa por primera vez (por ejemplo, `DictateUseCase` recibe `analytics` y `timeSource` en la T31 y `logger` en la T36), y cada `when` sobre un tipo sellado gana su rama en la tarea que añade el subtipo. Las pruebas JVM que rompe una tarea las arregla esa misma tarea; las de cierre solo ajustan, en las instrumentadas existentes, esperas y estados de partida que exige un cambio de contrato hecho en la fase, nunca aserciones. Se exceptúan, mientras dura su cambio local sin commit, las tareas de evidencia cuyo cambio rompe a propósito alguna prueba (el consentimiento concedido al arrancar, por ejemplo): la suite la ejecuta, con esos cambios revertidos, la tarea que cierra la fase. Las tareas de preparación y de cierre citan la decisión (`D-NN`), la aclaración (`A-NN`), el hallazgo (`H-NN`) o el principio (`PN`) que las motiva. Sin disposiciones apaisadas (constitución §2).

**Condición de entrada:** antes de la T01 se cumplen las cinco cosas siguientes.

1. `python .claude/skills/sdd-workflow/scripts/status.py --feature 004`, `--feature 005` y `--feature 012` muestran las tres «Etapa : cerrada (7/7)». La 012, porque aquí se adaptan sus pruebas del traductor (plan, cabecera).
2. David confirmó de forma explícita el parche 1.1.2 de P8 y la redacción de los apartados 3 y 4 de la política (A-07, A-21). Es condición para empezar [B1] (H-85): si la rechaza, la 006 vuelve a la puerta 1 y estas tareas no empiezan.
3. El commit `docs(specs)` que lleva `docs/constitution.md`, la spec, el plan y estas tareas de la 006 está hecho (plan, cabecera, paso 5), y `git status --short` sobre `develop` no muestra nada.
4. Sobre `develop`, `./gradlew test lint detekt` y la suite instrumentada en el moto g84 terminan en verde (`06-implement.md`).
5. `test -d core/unity/unityLibrary && test -f app/google-services.json` termina con 0: lo necesitan `:app:testUnityDevDebugUnitTest` y `:app:assembleUnityDevDebug` (T14, T16 y T49) y la certificación con el motor real (`docs/unity.md`).

La 006 parte de lo que dejan la 004 y la 005. La T01 comprueba los nombres que toma de ellas, no sus números de tarea, cada uno como palabra completa:

- el puerto `ExternalAppLauncher`, con `ExternalRequest`, `ExternalOutcome` y sus valores `ExternalOutcome.Opened`, `ExternalOutcome.NoApp` y `ExternalOutcome.Failed`; `IntentExternalAppLauncher`, `FakeExternalAppLauncher` e `IntentExternalAppLauncherTest`;
- `SettingsUseCases`, `SettingsPreferencesUi`, `SettingSaveResult` con `SettingSaveResult.Saved`, `SettingSaveResult.Unchanged` y `SettingSaveResult.Failed`, `SaveFailed`, `PreferenceWriteFailure` con `PreferenceWriteFailure.Storage`, `failWrites` y `SelectThemeUseCase`;
- `AppSettingsScreen`, con el KDoc del sitio de «Voz», `AppSettingsRoute` y `SettingsTestTags`;
- `SettingsTestSupport` con `launchApp`, `resetSettings` y su ajuste del `font_scale` real, cuyo nombre fija la T01 para la T125 y la T126; `SettingsTestSupportTest` con «trasRestaurarElGrafoVuelveALasInstanciasOriginales»; `ConsentChainTest`; y la comprobación de 005 D-20 en `KoinGraphTest`, «ningún single creado bajo demanda recibe un puerto que las instrumentadas sustituyen»;
- `MakiSwitchRow`, `MakiConfirmDialog`, `SettingChanged` y `SettingChange`, y «hay veintiún iconos de interfaz» en `MakiIconsTest`;
- las pruebas de la 005 que la 006 amplía o renombra: «ajustesMuestraLasCuatroTarjetasEnOrdenYAcercaDeConVersionCatalogoYAvisoEncimaDeLaPildora» (`MainActivityMockTest`), «alCientoTreintaYAlDoscientosAjustesNoCortaElTemaNiPasaBajoLaPildora» (`FontScaleTest`) y «privacidadMuestraLaExplicacionYElEnlaceAbreLaPoliticaEnLaApp» (`SettingsTest`), con `settings_analytics_explanation` y su texto «(traducciones, señas reproducidas, búsquedas y ajustes)»;
- la política: `legal_privacy_policy.xml` con `legal_policy_date`, `legal_policy_date_label` y `legal_policy_blocks`; `scripts/export_privacy_policy.py` y la referencia `privacy_policy.txt`, con «test_la_referencia_de_las_pruebas_del_telefono_esta_al_dia»; `LegalDocumentTest` con «losTextosLegalesSonIgualesASusReferencias»; y `tools/check_licenses.py` con «test_la_fecha_legible_distinta_de_la_iso_termina_con_1».

**Orden (plan §3, «Bloques»):**

- Las fases 1 a 4 son el bloque 1: puerto, adaptador, manifiesto, analítica, preferencia, petición del lanzador, fake y reglas de imports, sin nada visible (fases 1 y 2); y la exploración del servicio real (fases 3 y 4), cuyo resultado puede cambiar A-11 a A-13, RF-025 y D-03 antes de la fase 5.
- De la 5 a la 7, el bloque 2: el dominio del traductor y el de Ajustes.
- La 8, el bloque 3: el sistema de diseño. Su puerta son los casos del foco sin teclado en tres dispositivos.
- De la 9 a la 20, el bloque 4. Primero las pruebas con el puerto fijado y el traductor preparado (9) y el controlador del dictado en la JVM (10 y 11). Después, por prioridad:
  - «Dictar» y la hoja durante la escucha (12, HU-01, P1);
  - el resultado en el campo (13, HU-01, P1). Lleva también los parciales de HU-03 y la fuente voz de HU-04, que comparten `applyDictation` y `TranslateInput` con él;
  - el permiso (14 y 15, HU-02, P1);
  - los fallos del servicio, la disponibilidad, el motor sin listo y el dictado recortado (16, HU-01 y HU-05);
  - las interrupciones y los casos límite (17, HU-03);
  - la accesibilidad (18, RNF-003);
  - Ajustes (19, HU-04, P2);
  - la letra grande, los tiempos y la comprobación con TalkBack, que cierran el bloque (20).
- De la 21 a la 25, el bloque 5: la política, los documentos y la certificación.

**Pausas:** cada fase termina con una tarea que ejecuta la suite y detiene la implementación con la tabla de evidencia de `06-implement.md` hasta el visto bueno. Las fases que solo tocan módulos JVM cierran con la suite JVM, el lint y la compilación de la app; las que tocan el adaptador, el sistema de diseño, la app o el traductor, también con la suite instrumentada que dicen; las de exploración y de certificación, con el teléfono como estaba y `git status --short` sin nada fuera de `specs/006-entrada-por-voz/`.

**Fuera de estas tareas.** El commit `docs(specs)` de la spec, la constitución y el plan es de la condición de entrada. Escribir `docs/privacidad/<fecha>.html` con `--publish` lo hace David al publicar el bundle de tienda que lleva esta versión (D-16). La A-03 de la 007 la revisa su propia spec (A-18). Ninguna tarea cambia la spec de otra funcionalidad, salvo las enmiendas que pide la de la 006: 002 RNF-002 (T113), 005 RF-019 con su escenario (T121) y 005 A-15 (T133). Cada una viaja en el mismo commit que su código (P10, plan §12.10).

## Fase 1: Puerta, revisiones y tipos de la voz (bloque 1)

Al cerrar: la entrada y los nombres de la 004 y la 005 están comprobados y la base de la 006, apuntada; los planes revisados llevan su nota; `:core:model` tiene el puerto del reconocimiento con su fake, los tipos del evento del dictado y la petición de la ficha de la app; DataStore guarda «Traducir al terminar de dictar» con una escritura que devuelve su resultado; y la analítica sabe registrar el dictado y la opción. Nada cambia para el usuario.

- [x] **T01** Comprobar la entrada y los nombres que dejan la 004 y la 005
  - Requisitos: P10, D-05, D-06, D-15, D-16, D-18, H-85, H-86
  - Archivos: `specs/006-entrada-por-voz/evidencia.md` (nuevo: la base de la 006, la confirmación de David y la salida de las comprobaciones), `specs/006-entrada-por-voz/evidencia/t01-nombres.txt` (nuevo: los nombres de la cabecera que no son archivos, uno por línea y tal como se escriben en el código, también los de las pruebas con espacios), `specs/006-entrada-por-voz/plan.md` (cabecera y fila de §8 «La 004 o la 005 cambian nombres al implementarse»), `specs/006-entrada-por-voz/tasks.md` (el nombre del ajuste del `font_scale` en la T125 y la T126)
  - Hecho cuando: se cumple la condición de entrada, y `evidencia.md` apunta el hash del commit `docs(specs)` como «la base de la 006» y la fecha y las palabras con que David confirmó el parche 1.1.2 y la redacción de A-07 y A-21. Estas tres comprobaciones no imprimen nada, y su salida (vacía) queda en `evidencia.md`:
    - `while read -r n; do git grep --untracked -qwF -e "$n" -- app core feature scripts tools || echo "FALTA $n"; done < specs/006-entrada-por-voz/evidencia/t01-nombres.txt`, que busca cada nombre como palabra completa: así `SettingChange` no da por bueno `SettingChanged`, ni `ExternalAppLauncher` a `FakeExternalAppLauncher`;
    - `for f in feature/settings/presentation/src/main/res/values/legal_privacy_policy.xml scripts/export_privacy_policy.py tools/check_licenses.py app/src/androidTest/assets/legal/privacy_policy.txt app/src/test/kotlin/com/makisimi/app/ConsentChainTest.kt; do test -f "$f" || echo "FALTA $f"; done`;
    - `git grep -nw "pulse" -- core/designsystem/src/main`, porque `MakiMotion` solo tiene `short` y `medium`.

    Además, `git grep -n "Voz" -- feature/settings/presentation/src/main/kotlin/com/makisimi/feature/settings/presentation/settings/AppSettingsScreen.kt` muestra el KDoc del sitio de «Voz» entre «Avatar» y «Privacidad», y `git grep -n "font_scale" -- app/src/androidTest/kotlin/com/makisimi/app/SettingsTestSupport.kt` muestra la función que pone el `font_scale` real y lo devuelve: su nombre queda en `evidencia.md` y sustituye, en la T125 y la T126, a «el ajuste del `font_scale` real de `SettingsTestSupport`». Si algo cambió o falta, la tarea se para: se ajustan plan §2, §3 y §5 y las tareas que usan ese nombre (entre otras, T06, T14, T43, T46 a T48, T50, T70, T97, T121, T123, T125, T126 y T131 a T133), el ajuste pasa la puerta 2 por delegación de David, con su aprobación del 2026-10-24, y queda anotado en la cabecera de los dos documentos antes de la T02. La cabecera del plan y su fila de §8 dicen que estas tareas se desglosaron antes de implementar la 004 y la 005, «con la T01 como puerta», decidido por delegación de David, con su aprobación del 2026-10-24. `git diff --stat HEAD -- . ':!specs/006-entrada-por-voz'` no muestra nada; `validate.py --feature 006` sin errores; commit `docs(specs)`

- [x] **T02** Anotar «Revisada por la 006» en los planes de la 002, la 004, la 005 y la 012
  - Requisitos: P10, D-04, D-06, D-07, D-08, D-09, D-10, D-12, D-15, D-16, D-18, H-86
  - Archivos: `specs/002-traductor/plan.md`, `specs/004-avatar-y-apariencia/plan.md`, `specs/005-ajustes-y-acerca-de/plan.md`, `specs/012-identidad-visual/plan.md`, `specs/006-entrada-por-voz/plan.md` (cabecera, §3, D-15, la fila de §8 «La 004 o la 005 cambian nombres al implementarse» y §10: las anotaciones pasan de la T01 a la T02)
  - Hecho cuando: el plan de la 002 lleva «Revisada por la 006» bajo D-09 y `changeText` (006 D-08), D-12 (006 D-09), D-15 (006 D-04) y D-19 (006 D-07, D-10 y D-12); el de la 004, bajo D-10 (`confirmClickLabel`, 006 D-06) y D-18 (006 D-15); el de la 005, bajo D-01 y D-18 (006 D-15), D-05 (006 D-06), D-10 (006 D-15), D-20 (006 D-18) y §3 (006 D-16); el de la 012, bajo D-04 (006 D-10), D-10 (006 D-07) y D-12 (006 D-07). Cada nota ocupa una línea, dice qué cambia y nombra la decisión de la 006, así que `grep -c "Revisada por la 006"` da 4 en el plan de la 002, 2 en el de la 004, 6 en el de la 005 y 3 en el de la 012. `grep -n "T01" specs/006-entrada-por-voz/plan.md | grep -v "como puerta"` solo deja las referencias históricas: la nota de la versión 3 en la cabecera y H-86 en §11. `git diff --stat HEAD -- . ':!specs/006-entrada-por-voz/tasks.md'` solo muestra esos cinco `plan.md`: ninguna spec de otra funcionalidad cambia. `validate.py` (sin `--feature`) no da errores nuevos; commit `docs(specs)`

- [x] **T03** Declarar el puerto `SpeechRecognitionGateway` y su fake, que contesta lo programado
  - Requisitos: RF-001, RF-008, RF-009, RF-010, RF-020, RNF-001, D-01, P1
  - Archivos: `…/model/speech/SpeechRecognitionGateway.kt` (nuevo: `SpeechLanguage`, `SpeechRequest`, `SpeechEvent`, `SpeechFailure` y el puerto de plan §5), `…/testing/FakeSpeechRecognitionGateway.kt` (nuevo), `…/testing-test/FakesTest.kt`
  - Hecho cuando: `./gradlew :core:testing:test --tests "*FakesTest*"` pasa con «el reconocedor falso entrega lo programado y anota peticiones, finales y cancelaciones» y «el reconocedor falso anota la cancelación al dejar de recogerlo»; `SpeechLanguage.Peru.tag` es `es-PE` y `Spanish.tag`, `es`; `SpeechFailure` tiene las ocho categorías de plan §5; ningún tipo del puerto lleva `Locale`, `Intent` ni audio (garantía de estructura de RNF-001); el KDoc del puerto dice que nunca lanza, que no entrega audio y que hay una sola escucha a la vez

- [x] **T04** [P] Clasificar la duración de un dictado en tramos y nombrar sus resultados
  - Requisitos: RF-011, D-14, A-14
  - Archivos: `…/model/analytics/VoiceInput.kt` (nuevo: `VoiceDurationRange` con `of(duration)` y `VoiceInputResult`), `…/model-test/analytics/VoiceDurationRangeTest.kt` (nueva)
  - Hecho cuando: `./gradlew :core:model:test --tests "*VoiceDurationRangeTest*"` pasa con «4,9 s, 5 s, 15 s y 15,1 s dan lt_5s, 5_15s, 5_15s y gt_15s» y «cero segundos es lt_5s»; `VoiceInputResult` tiene los nueve valores de plan §5

- [x] **T05** Registrar `voice_input_finished` y la opción de la voz en `setting_changed`
  - Requisitos: RF-011, RF-013, D-14, P8
  - Archivos: `…/model/analytics/AnalyticsEvent.kt` (`VoiceInputFinished` y `SettingChange.VoiceAutoTranslate`), `…/analytics/AnalyticsEventMapper.kt`, `…/analytics-test/AnalyticsEventMapperTest.kt`, `…/testing/FakeAnalyticsTracker.kt`
  - Hecho cuando: `./gradlew :core:analytics:testDebugUnitTest --tests "*AnalyticsEventMapperTest*"` pasa con «el fin de un dictado viaja como voice_input_finished con duration_range y result» (los tres tramos y los nueve resultados, con un `when` propio del mapper y nunca `name.lowercase()`) y «la opción de la voz viaja como setting_changed con voice_auto_translate y on u off», y siguen pasando las existentes; `FakeAnalyticsTracker.ALLOWED_PARAMETERS` y `parametersOf` admiten `duration_range` y `result`, y `./gradlew :core:testing:test` pasa

- [x] **T06** Guardar «Traducir al terminar de dictar» con una escritura que devuelve su resultado (revisa 004 D-18)
  - Requisitos: RF-012, RF-013, RF-014, D-15, P6
  - Archivos: `…/model/preferences/UserPreferencesRepository.kt` (`voiceAutoTranslate` y `setVoiceAutoTranslate`), `…/datastore/DataStoreUserPreferencesRepository.kt`, `…/datastore-test/DataStoreUserPreferencesRepositoryTest.kt`, `…/testing/FakeUserPreferencesRepository.kt` (`voiceAutoTranslateState`), `…/testing-test/FakesTest.kt`
  - Hecho cuando: `./gradlew :core:datastore:testDebugUnitTest --tests "*DataStoreUserPreferencesRepositoryTest*"` pasa con «traducir al terminar de dictar vale activado sin guardar y se guarda desactivado» y «una escritura fallida de la opción devuelve el fallo y no lanza», además de las de la 004 y la 005. En esta última, con un `DataStore` que lanza `IOException` al escribir, la escritura devuelve `Failure(Storage)`, el flujo sigue en el valor anterior y `FakeAppLogger` recibe el error sin valores. La clave es `voice_auto_translate`, con `distinctUntilChanged`. `./gradlew :core:testing:test --tests "*FakesTest*"` pasa con «con failWrites la opción de la voz devuelve el fallo y no cambia»; `./gradlew :app:compileMockDevDebugKotlin :app:compileMockDevDebugAndroidTestKotlin` termina sin errores

- [x] **T07** [P] Pedir al lanzador la ficha de la app en los ajustes del sistema (revisa 005 D-05)
  - Requisitos: RF-016, D-06
  - Archivos: `…/model/external/ExternalAppLauncher.kt` (`ExternalRequest.AppSettings`), `…/app/external/IntentExternalAppLauncher.kt`, `…/androidTest/IntentExternalAppLauncherTest.kt`
  - Hecho cuando: escrita antes y vista fallar, «laFichaDeLaAppLanzaApplicationDetailsSettingsConElPaqueteDelEntorno» (con `ActivityMonitor`, como las de la 005) pasa en el moto g84 junto a las existentes de `IntentExternalAppLauncherTest`: el intent es `Settings.ACTION_APPLICATION_DETAILS_SETTINGS` con `package:com.makisimi.app.dev` y sin flags de tarea nueva; `./gradlew :app:compileMockDevDebugKotlin` termina sin errores

- [x] **T08** Cerrar la fase con la suite en verde
  - Requisitos: RF-011, RF-012, RF-013, RF-014, RF-016, D-01, D-06, D-14, D-15
  - Archivos: las instrumentadas existentes que hayan roto los tipos o el puerto (solo esperas y estados de partida, nunca aserciones)
  - Hecho cuando: `./gradlew test lint detekt` termina sin errores; la suite instrumentada en el moto g84 termina en verde; `python tools/check_versions.py` y `validate.py --feature 006` sin errores; la implementación se detiene con la evidencia de la fase hasta el visto bueno

## Fase 2: El adaptador `:core:speech` (bloque 1)

Al cerrar: existe `:core:speech`, con su manifiesto, el adaptador del servicio de voz del sistema, sus piezas puras probadas y su módulo Koin, cableado en `:app` para los dos motores. El manifiesto fusionado solo gana los tres elementos que pide RNF-001, y `check_forbidden_imports.py` confina `android.speech` y prohíbe `AudioRecord` y `MediaRecorder`. Nada cambia para el usuario.

- [x] **T09** Crear `:core:speech` con su manifiesto y la tabla de códigos del servicio
  - Requisitos: RF-008, RNF-001, D-02, A-13, A-17, P2, P7, P8
  - Archivos: `settings.gradle.kts` (`include(":core:speech")`), `core/speech/build.gradle.kts` (nuevo: `makisimi.android.library`, `namespace = "com.makisimi.core.speech"`, `:core:model`, `:core:common`, el BOM de Koin y `koin-android`; `:core:testing` en pruebas; en las instrumentadas, las mismas dependencias que `:core:database`), `core/speech/src/main/AndroidManifest.xml` (nuevo, el de plan §5), `…/speech/SpeechErrorCodes.kt` (nuevo), `…/speech-test/SpeechErrorCodesTest.kt` (nueva)
  - Hecho cuando: `./gradlew :core:speech:testDebugUnitTest --tests "*SpeechErrorCodesTest*"` pasa con «cada código del servicio da su categoría» (los códigos del 1 al 13, con la tabla de plan §5) y «un código desconocido es inesperado y conserva su número» (el 5 y el 99 dan `Unexpected` con su código); el manifiesto declara solo `RECORD_AUDIO`, `android.hardware.microphone` con `required="false"` y la consulta de `android.speech.RecognitionService`; `build.gradle.kts` no escribe ninguna versión; `audit_modules.py` termina con 0 errores

- [x] **T10** Guardar la escucha en curso sin que una vieja borre la nueva
  - Requisitos: RF-020, RF-024, D-02, H-22
  - Archivos: `…/speech/ActiveRecognition.kt` (nuevo), `…/speech-test/ActiveRecognitionTest.kt` (nueva)
  - Hecho cuando: `./gradlew :core:speech:testDebugUnitTest --tests "*ActiveRecognitionTest*"` pasa con «terminar con una escucha activa la alcanza», «sin escucha no alcanza nada» y «cerrar una escucha anterior no borra la actual»

- [x] **T11** Construir la petición al servicio con una lista cerrada de extras
  - Requisitos: RF-010, RNF-001, D-02, A-12, H-43
  - Archivos: `…/speech/RecognizerIntents.kt` (nuevo), `…/speech-androidTest/RecognizerIntentsTest.kt` (nueva)
  - Hecho cuando: escritas antes y vistas fallar, «laPeticionLlevaModeloLibreIdiomaParcialesUnaAlternativaYElPaquete» y «losExtrasDeLaPeticionSonExactamenteLosPermitidos» pasan en la suite del adaptador en el moto g84, con el filtro de `RecognizerIntentsTest`. La acción es `ACTION_RECOGNIZE_SPEECH` y `extras.keySet()` es exactamente el conjunto de los cinco de plan §5, con `es-PE` o `es` según la petición. Ninguno es `EXTRA_PREFER_OFFLINE`, `EXTRA_AUDIO_SOURCE`, `EXTRA_SEGMENTED_SESSION`, de audio, de silencio ni de filtro

- [x] **T12** Convertir lo que avisa el servicio en eventos, con la primera alternativa y sin audio
  - Requisitos: RF-004, RF-005, RF-008, RF-019, RNF-001, D-02, H-43
  - Archivos: `…/speech/RecognitionListenerBridge.kt` (nuevo), `…/speech-androidTest/RecognitionListenerBridgeTest.kt` (nueva)
  - Hecho cuando: escritas antes y vistas fallar, «listoParcialYFinalSeConviertenEnSusEventosConLaPrimeraAlternativa», «unResultadoSinAlternativasDaUnFinalVacio», «unErrorSeConvierteEnSuFallo» y «unBufferDeAudioNoProduceEvento» pasan en la suite del adaptador en el moto g84, con el filtro de `RecognitionListenerBridgeTest`. Llaman al puente con `Bundle` reales y sin servicio. El puente no copia ni guarda el `ByteArray` de `onBufferReceived`

- [x] **T13** Escuchar con el reconocedor del sistema en el hilo principal y soltarlo siempre
  - Requisitos: RF-001, RF-009, RF-020, RF-024, RF-026, RNF-001, D-02, H-39, P6, P8
  - Archivos: `…/speech/SystemSpeechRecognitionGateway.kt` (nuevo, `internal`), `…/speech-androidTest/SystemSpeechRecognitionGatewayTest.kt` (nueva), `specs/006-entrada-por-voz/plan.md` (§3, el árbol de `:core:speech`, y D-18, «El adaptador sin servicio»: la prueba nueva)
  - Hecho cuando: el adaptador sigue plan §3 («Dentro del adaptador») y §5. `isAvailable` va con `withContext(dispatchers.io)`, y `hasRecordPermission()` lee `checkSelfPermission(RECORD_AUDIO)`. `listen` es un `callbackFlow` con `flowOn(dispatchers.main)` que emite `Failed(ServiceMissing)` sin servicio y guarda la escucha en `ActiveRecognition` antes de `startListening`. `finishListening` va con `withContext(dispatchers.main)`. Cada llamada al reconocedor (crearlo, `setRecognitionListener`, `startListening`, `stopListening`, `cancel` y `destroy`) captura solo `SecurityException`, `IllegalStateException` e `IllegalArgumentException` y las registra con `AppLogger.error(COMPONENT, operación, e)` sin relanzarlas, con `destroy()` en un `finally`. `SpeechRecognizer` no se puede sustituir (D-18), así que la prueba usa el servicio real del moto g84 sin nadie que hable y sin Activity. Escritas antes y vistas fallar, pasan en la suite del adaptador en el moto g84, con el filtro de `SystemSpeechRecognitionGatewayTest` y un `FakeAppLogger`:
    - «terminarSinEscuchaNoLanza» (nueva): `finishListening()` sin escucha no lanza ni registra nada;
    - «elAdaptadorVeElServicioYElPermisoDelSistema» (nueva): `hasRecordPermission()` da lo mismo que `checkSelfPermission(RECORD_AUDIO)` del paquete de prueba, y en el moto g84 `isAvailable()` es verdadero (`assumeTrue` sobre `Build.MODEL`, con su motivo);
    - «unaEscuchaTerminaComoMuchoConUnEventoFinalYSeCompleta» (nueva): `listen(SpeechRequest(SpeechLanguage.Peru))`, recogido durante 10 s como mucho, no lanza, emite a lo sumo un `Final` o un `Failed`, siempre el último y con el flujo completado tras él, y, si el paquete de prueba no tiene el micrófono concedido, ese evento es `Failed(PermissionMissing)`; el informe dice cuál de los casos se dio y `evidencia.md` lo anota;
    - «cancelarUnaEscuchaYPedirOtraNoLanza» (nueva): una escucha cancelada a los 500 ms y otra pedida justo después no lanzan, y `FakeAppLogger` no recibe ningún error.

    `./gradlew :core:speech:testDebugUnitTest lint detekt` termina sin errores, también con `TooGenericExceptionCaught`. `git grep -n "flowOn(dispatchers.main)" -- core/speech/src/main` y `git grep -n "withContext(dispatchers.main)" -- core/speech/src/main` devuelven una línea cada uno, y `git grep -n "ComponentName" -- core/speech/src/main` no devuelve nada (el servicio predeterminado). La prueba nueva consta en plan §3 y D-18, decidido por delegación de David, con su aprobación del 2026-10-24

- [x] **T14** Cablear el reconocimiento de voz en la app con los dos motores y revisar el manifiesto fusionado
  - Requisitos: RF-001, RNF-001, D-02, D-18, A-17, P3, P8
  - Archivos: `…/speech/SpeechModule.kt` (nuevo: `speechModule`), `app/build.gradle.kts` (`implementation(project(":core:speech"))`), `…/app/MakiSimiApplication.kt` (`speechModule` en `koinModules()`), `…/app-test/KoinGraphTest.kt`, `specs/006-entrada-por-voz/evidencia.md` (el extracto del manifiesto)
  - Hecho cuando: antes de empezar, `test -d core/unity/unityLibrary && test -f app/google-services.json` termina con 0 (si no, la tarea se para). Escrita antes y vista fallar, «el grafo resuelve el reconocimiento de voz en los dos motores» pasa con `./gradlew :app:testMockDevDebugUnitTest --tests "*KoinGraphTest*" :app:testUnityDevDebugUnitTest --tests "*KoinGraphTest*"`, con el filtro detrás de cada tarea, porque `--tests` solo filtra la tarea que lo precede. «el grafo de Koin del flavor resuelve todas las dependencias» sigue pasando, con `Context` en `handBuilt` si aún no está, y la comprobación de 005 D-20, «ningún single creado bajo demanda recibe un puerto que las instrumentadas sustituyen», gana `SpeechRecognitionGateway`. Tras `./gradlew :app:processMockDevReleaseMainManifest`, `grep -nE "uses-permission|uses-feature|<queries>|RecognitionService" app/build/intermediates/merged_manifest/mockDevRelease/processMockDevReleaseMainManifest/AndroidManifest.xml` muestra, frente a «Permisos esperados en el manifiesto fusionado» de `docs/firebase.md`, solo tres elementos nuevos: `RECORD_AUDIO`, el micrófono con `required="false"` y la consulta de `android.speech.RecognitionService`. La salida queda en `evidencia.md`; `audit_security.py` y `audit_modules.py` terminan con 0 errores

- [x] **T15** [P] Confinar `android.speech` en `:core:speech` y prohibir `AudioRecord` y `MediaRecorder`
  - Requisitos: RNF-001, D-17, H-43, P8
  - Archivos: `tools/check_forbidden_imports.py`, `tools/tests/test_checks.py`, `tools/tests/fixtures/imports/` (casos nuevos: `android.speech` en una feature y en `core/speech`, y `AudioRecord` importado, con comodín, con el nombre completo y en un comentario)
  - Hecho cuando: `python -m unittest discover -s tools/tests -p "test_checks.py"` pasa con «test_android_speech_fuera_de_core_speech_termina_con_1», «test_android_speech_en_core_speech_termina_con_0», «test_audiorecord_o_mediarecorder_en_cualquier_sitio_termina_con_1», «test_audiorecord_con_import_comodin_o_nombre_completo_termina_con_1» y «test_audiorecord_en_un_comentario_termina_con_0», y siguen pasando las existentes; las reglas miran el código de producción de `app/`, `core/` y `feature/`; `python tools/check_forbidden_imports.py` termina con 0 sobre el repositorio

- [x] **T16** Cerrar la fase con la suite en verde
  - Requisitos: RF-001, RF-008, RF-010, RNF-001, D-02, D-17, P7
  - Archivos: —
  - Hecho cuando: antes de empezar, `test -d core/unity/unityLibrary && test -f app/google-services.json` termina con 0 (si no, la tarea se para). `./gradlew test lint detekt` termina sin errores; la suite del adaptador, con `SystemSpeechRecognitionGatewayTest`, y la suite instrumentada en el moto g84 terminan en verde; `./gradlew :app:assembleMockDevDebug :app:assembleUnityDevDebug` compila; `python -m unittest discover -s tools/tests`, `python tools/check_forbidden_imports.py`, `audit_modules.py` y `audit_security.py` terminan con 0; `git diff --stat <base de la 006> -- gradle/libs.versions.toml gradle/verification-metadata.xml` no muestra nada (P7); `validate.py --feature 006` sin errores; la implementación se detiene con la evidencia de la fase hasta el visto bueno

## Fase 5: El dictado en el dominio — texto, escucha, fin y evento (bloque 2)

Al cerrar: `:feature:translate:domain` tiene `DictationText` y `DictateUseCase`. Un dictado pide `es-PE`, emite «Preparando» y «Escuchando», da cada parcial con texto y termina con el resultado, el último parcial, «nada oído» o el fallo de A-13; «Terminar» tiene su gracia, y cada dictado registra un solo `voice_input_finished`. Todo se prueba con `FakeSpeechRecognitionGateway` y el reloj virtual de `runTest` (`testScheduler.timeSource`). Las constantes de `Dictation.kt` entran en la tarea que las usa, con los valores que dejó la T26. Nada se cablea todavía.

- [x] **T27** [P] Juntar el borrador y lo dictado con el techo de la 002
  - Requisitos: RF-004, RF-005, RF-023, D-08, A-08, H-34
  - Archivos: `…/translate-domain/DictationText.kt` (nuevo), `…/translate-domain-test/DictationTextTest.kt` (nueva)
  - Hecho cuando: `./gradlew :feature:translate:domain:test --tests "*DictationTextTest*"` pasa con «con el borrador Hola y buenos días da Hola buenos días», «lo que no cabe en el máximo se recorta y dice cuánto se quitó», «con el borrador por encima del máximo el techo es el borrador y lo dictado no cabe», «con el borrador lleno no cabe nada y se quita todo lo dictado» y «el dictado se añade sin cambiar su texto» (números y puntuación tal cual); el recorte pasa por `TextLimiter` con el techo `maxOf(maxChars, draft.length)`, que es el `limit` de `Composed`

- [x] **T28** Dictar: pedir `es-PE`, pasar a escuchar y terminar con el texto final
  - Requisitos: RF-005, RF-010, RF-019, D-03, A-11, A-12
  - Archivos: `…/translate-domain/Dictation.kt` (nuevo: `DictationUpdate` y `DictationEnd` de plan §5), `…/translate-domain/DictateUseCase.kt` (nuevo; por ahora solo recibe `speech`), `…/translate-domain-test/DictateUseCaseTest.kt` (nueva)
  - Hecho cuando: `./gradlew :feature:translate:domain:test --tests "*DictateUseCaseTest*"` pasa con «pide es-PE y emite Preparando y Escuchando al avisar el servicio» (el escenario de RF-010: la petición es `SpeechRequest(SpeechLanguage.Peru)`) y «el final con texto termina con Recognized»; el flujo es frío y emite un solo `Ended`

- [x] **T29** Emitir cada parcial con texto y tomar el primero como aviso de listo
  - Requisitos: RF-004, RF-019, D-03, A-11
  - Archivos: `…/translate-domain/DictateUseCase.kt`, `…/translate-domain-test/DictateUseCaseTest.kt`
  - Hecho cuando: `DictateUseCaseTest` pasa además con «cada parcial con texto se emite y los vacíos no» y «un parcial antes del aviso de listo cuenta como listo»; `Heard` lleva solo el parcial, sin el borrador

- [x] **T30** Terminar con el último parcial, o con «nada oído», cuando el final llega vacío
  - Requisitos: RF-007, RF-025, D-03, A-11
  - Archivos: `…/translate-domain/DictateUseCase.kt`, `…/translate-domain-test/DictateUseCaseTest.kt`
  - Hecho cuando: `DictateUseCaseTest` pasa además con «silencio o sin coincidencia sin parciales termina con NothingHeard», «un final vacío sin parciales termina con NothingHeard», «un final vacío tras un parcial termina con el último parcial» y «sin coincidencia tras un parcial termina con el último parcial»; ningún `Ended` lleva `Failed(NoMatch)`

- [x] **T31** Registrar un solo `voice_input_finished` con el tramo de la duración y su resultado
  - Requisitos: RF-011, D-03, D-14, A-14, P8
  - Archivos: `…/translate-domain/DictateUseCase.kt` (gana `analytics` y `timeSource`), `…/translate-domain-test/DictateUseCaseTest.kt`
  - Hecho cuando: `DictateUseCaseTest` pasa además con «registra voice_input_finished una vez con su tramo y su resultado» (las cuatro filas del escenario esquema de RF-011, con el reloj virtual), «cancelar la recogida registra cancelled» (el escenario de RF-011: 3 s y `lt_5s`) y «la duración cuenta desde la primera petición»; una marca impide registrar dos veces; `FakeAnalyticsTracker` no recibe ningún parámetro fuera de `duration_range` y `result`

- [x] **T32** Terminar cada fallo del servicio con su categoría de A-13
  - Requisitos: RF-008, RF-026, D-03, A-13, A-14
  - Archivos: `…/translate-domain/DictateUseCase.kt`, `…/translate-domain-test/DictateUseCaseTest.kt`
  - Hecho cuando: `DictateUseCaseTest` pasa además con «cada fallo del servicio termina con su fallo según A-13» (red, servidor que no responde, ocupado, sin permiso e inesperado, todos tras estar listo, cada uno con el `result` de la tabla de plan §5) y «sin servicio al pedir la escucha termina con ServiceMissing y registra error_unavailable». Que los fallos esperados no lleguen a `AppLogger` lo prueba la T36, cuando el caso de uso recibe `logger`

- [x] **T33** Terminar a petición, con una gracia de 5 s
  - Requisitos: RF-020, D-03, A-11, H-22, H-73
  - Archivos: `…/translate-domain/Dictation.kt` (`DICTATION_FINISH_GRACE_MILLIS`), `…/translate-domain/DictateUseCase.kt`, `…/translate-domain-test/DictateUseCaseTest.kt`
  - Hecho cuando: `DictateUseCaseTest` pasa además con «terminar pide finishListening y se queda con el final», «si tras terminar el servicio no entrega nada en 5 s termina con el último parcial», «si tras terminar no llega nada en 5 s y no hubo parcial termina con NothingHeard» (nueva; A-11 y el KDoc de `DictateUseCase`), «una petición de terminar antes de Escuchando se descarta» y «la gracia empieza una sola vez aunque se pida terminar dos veces»; `FakeSpeechRecognitionGateway.finishCalls` cuenta una llamada por petición atendida

- [x] **T34** Cerrar la fase con la suite en verde
  - Requisitos: RF-004, RF-005, RF-007, RF-008, RF-011, RF-020, RF-025, D-03, D-08
  - Archivos: —
  - Hecho cuando: `./gradlew test lint detekt` termina sin errores y `./gradlew :app:assembleMockDevDebug` compila; `validate.py --feature 006` sin errores; la implementación se detiene con la evidencia de la fase hasta el visto bueno

## Fase 6: El dictado en el dominio — plazos, reintentos, idioma y permiso (bloque 2)

Al cerrar: `DictateUseCase` tiene sus tres plazos, el reintento de un «ocupado» o un inesperado antes de estar listo y el respaldo a `es`, y solo registra con `AppLogger` lo inesperado. El permiso tiene la memoria de las negativas del proceso, la clasificación de la respuesta del sistema con la tabla de D-05 y la comprobación de cada toque. Nada se cablea todavía.

- [x] **T35** Terminar a los 30 s desde «Escuchando»
  - Requisitos: RF-024, D-03, A-03, A-11
  - Archivos: `…/translate-domain/Dictation.kt` (`DICTATION_LISTEN_LIMIT_MILLIS`), `…/translate-domain/DictateUseCase.kt`, `…/translate-domain-test/DictateUseCaseTest.kt`
  - Hecho cuando: `DictateUseCaseTest` pasa además con «a los 30 s desde Escuchando pide terminar y se queda con lo reconocido» (el escenario de RF-024) y «el plazo de 30 s empieza al avisar listo, no al pedir la escucha», con el reloj virtual

- [x] **T36** Dar por fallido el servicio que no avisa de listo en 5 s y registrar solo lo inesperado
  - Requisitos: RF-008, D-03, A-11, A-14, P6
  - Archivos: `…/translate-domain/Dictation.kt` (`DICTATION_READY_TIMEOUT_MILLIS`), `…/translate-domain/DictateUseCase.kt` (gana `logger`), `…/translate-domain-test/DictateUseCaseTest.kt`
  - Hecho cuando: `DictateUseCaseTest` pasa además con «sin listo en 5 s termina con Unexpected y lo registra sin texto», «un final con un código inesperado se registra con el código» (el código va en la operación que recibe `FakeAppLogger`, nunca un texto) y «un fallo esperado no se registra en AppLogger» (nueva; A-14: la red, el servidor que no responde, el ocupado tras estar listo, sin permiso, sin coincidencia y sin servicio dejan `FakeAppLogger` vacío); cada petición al servicio tiene su propio plazo de listo

- [x] **T37** Repetir una vez un «ocupado» o un inesperado que llega antes de estar listo
  - Requisitos: RF-008, D-03, A-13, H-32, H-52
  - Archivos: `…/translate-domain/Dictation.kt` (`DICTATION_RETRY_DELAY_MILLIS`), `…/translate-domain/DictateUseCase.kt`, `…/translate-domain-test/DictateUseCaseTest.kt`
  - Hecho cuando: `DictateUseCaseTest` pasa además con «un ocupado antes de estar listo se reintenta una vez y el segundo avisa», «un inesperado que el reintento supera no se registra» y «un inesperado tras estar listo no se reintenta», esta de regresión: su rojo se enseña reintentando un momento también tras estar listo. El reintento sigue en `Preparing`, usa el mismo idioma y espera la constante con el reloj virtual

- [x] **T38** Repetir una sola vez con `es` si el servicio rechaza `es-PE`
  - Requisitos: RF-021, D-19, A-12
  - Archivos: `…/translate-domain/DictateUseCase.kt`, `…/translate-domain-test/DictateUseCaseTest.kt`
  - Hecho cuando: `DictateUseCaseTest` pasa además con «es-PE rechazado repite una sola vez con es» y «es-PE y es rechazados terminan sin español tras dos peticiones» (los dos escenarios de RF-021); `FakeSpeechRecognitionGateway.requests` da `Peru` y `Spanish`, en ese orden, y nada más

- [x] **T39** Tratar el rechazo tardío del idioma y contar un solo dictado
  - Requisitos: RF-011, RF-021, D-19, A-12, A-14
  - Archivos: `…/translate-domain/DictateUseCase.kt`, `…/translate-domain-test/DictateUseCaseTest.kt`
  - Hecho cuando: `DictateUseCaseTest` pasa además con «un rechazo tras estar listo y sin texto vuelve a Preparando y el plazo de 30 s empieza con el segundo listo», «un rechazo tras un parcial con texto no repite» y «el respaldo de idioma y el reintento no registran un segundo evento»

- [x] **T40** [P] Clasificar la respuesta del sistema al permiso y recordarla mientras vive el proceso
  - Requisitos: RF-003, RF-016, D-05, A-10, H-24, H-26, H-82
  - Archivos: `…/translate-domain/MicrophonePermission.kt` (nuevo: `PermissionAnswer`, `DictateStep` y `MicrophoneDenialMemory`), `…/translate-domain/AnswerMicrophonePermissionUseCase.kt` (nuevo), `…/translate-domain-test/AnswerMicrophonePermissionUseCaseTest.kt` (nueva)
  - Hecho cuando: `./gradlew :feature:translate:domain:test --tests "*AnswerMicrophonePermissionUseCaseTest*"` pasa con las filas de la tabla de D-05: «la primera denegación con explicación posterior no es definitiva», «cerrar el diálogo sin responder la primera vez en el proceso no es definitivo», «denegar tras haber podido explicar es definitiva», «denegar sin explicación tras otra negativa en el proceso es definitiva» y «cerrar el diálogo dos veces seguidas sin responder es definitiva»; la clasificación es una función privada y pura; `remember`, `forgetPermanent` y `forgetAll` son `internal`, y la memoria no se guarda en disco

- [x] **T41** Decidir qué toca al tocar «Dictar» según el permiso real
  - Requisitos: RF-002, RF-016, RF-022, D-05, A-10
  - Archivos: `…/translate-domain/CheckMicrophoneUseCase.kt` (nuevo), `…/translate-domain-test/CheckMicrophoneUseCaseTest.kt` (nueva)
  - Hecho cuando: `./gradlew :feature:translate:domain:test --tests "*CheckMicrophoneUseCaseTest*"` pasa con «la definitiva conocida muestra su diálogo sin preguntar», «con el permiso concedido olvida lo sabido de las negativas» y «sin permiso y sin definitiva conocida muestra la explicación» (nueva); cada llamada lee el permiso real del puerto (`FakeSpeechRecognitionGateway.permissionGranted`)

- [x] **T42** Cerrar la fase con la suite en verde
  - Requisitos: RF-008, RF-016, RF-021, RF-024, D-03, D-05, D-19
  - Archivos: —
  - Hecho cuando: `./gradlew test lint detekt` termina sin errores y `./gradlew :app:assembleMockDevDebug` compila; `validate.py --feature 006` sin errores; la implementación se detiene con la evidencia de la fase hasta el visto bueno

## Fase 7: Disponibilidad, cableado del dominio y dominio de Ajustes (cierre del bloque 2)

Al cerrar: los seis casos de uso de la voz se resuelven con el grafo real dentro de `DictationUseCases`, con la memoria de las negativas como `single`; `KoinGraphTest` vigila los tipos que sustituyen las instrumentadas de la voz; y Ajustes tiene en `SettingsUseCases` sus tres casos de uso de la voz. Nada cambia para el usuario.

- [x] **T43** [P] Abrir la ficha de la app y olvidar la definitiva si se abrió
  - Requisitos: RF-016, D-05, D-06, A-10, H-54, H-82
  - Archivos: `…/translate-domain/OpenAppSettingsUseCase.kt` (nuevo), `…/translate-domain-test/OpenAppSettingsUseCaseTest.kt` (nueva)
  - Hecho cuando: `./gradlew :feature:translate:domain:test --tests "*OpenAppSettingsUseCaseTest*"` pasa con «pide la ficha de la app y dice si se abrió», «abrir los ajustes olvida la definitiva pero no la negativa» y «si la ficha no se abre no olvida nada» (con `FakeExternalAppLauncher` contestando `NoApp` y `Failed`)

- [x] **T44** [P] Ofrecer la voz solo con la bandera activa y el servicio disponible
  - Requisitos: RF-001, D-13, A-17
  - Archivos: `…/translate-domain/CheckVoiceInputUseCase.kt` (nuevo), `…/translate-domain-test/CheckVoiceInputUseCaseTest.kt` (nueva)
  - Hecho cuando: `./gradlew :feature:translate:domain:test --tests "*CheckVoiceInputUseCaseTest*"` pasa con «con la bandera apagada da falso sin preguntar al servicio» y «con la bandera activa da lo que diga el servicio», con `FakeAppConfigRepository.current` y `FakeSpeechRecognitionGateway.available`; lee el primer valor de la configuración, sin observarla (001 D-07)

- [x] **T45** Agrupar los casos de uso de la voz y registrarlos en el módulo del traductor
  - Requisitos: RF-006, RF-016, RF-017, D-03, D-04, D-05, H-63, H-82
  - Archivos: `…/translate-domain/ObserveVoiceAutoTranslateUseCase.kt` (nuevo), `…/translate-domain/DictationUseCases.kt` (nuevo), `…/translate-domain/TranslateDomainModule.kt`, `…/translate-domain-test/TranslateDomainModuleTest.kt` (nueva), `…/app-test/KoinGraphTest.kt` (`TimeSource.WithComparableMarks` en `handBuilt`)
  - Hecho cuando: `./gradlew :feature:translate:domain:test --tests "*TranslateDomainModuleTest*"` pasa con «cada caso de uso de la voz se resuelve con el grafo real» y «los tres casos de uso del permiso comparten la memoria de las negativas», con `koinApplication` sobre los fakes y el módulo real, como `CatalogDomainModuleTest`. `DictateUseCase` se registra con un `factory` escrito a mano con `TimeSource.Monotonic` (lección de 004 H-63), `MicrophoneDenialMemory` con `single`, y los otros cinco y `DictationUseCases` con `factoryOf`. El KDoc del módulo deja de decir «sin estado» y nombra la memoria, que dura lo que el proceso. Como `translateDomainModule` ya está en `koinModules()` y `verify()` mira también el constructor de las definiciones escritas a mano, `./gradlew :app:testMockDevDebugUnitTest --tests "*KoinGraphTest*"` pasa con «el grafo de Koin del flavor resuelve todas las dependencias» solo con `TimeSource.WithComparableMarks` en `handBuilt` (D-03); sin él falla, y esa salida va en la evidencia de la fase

- [x] **T46** Vigilar en el grafo de la app los tipos que sustituyen las pruebas de la voz
  - Requisitos: RF-001, D-18, H-65, H-67
  - Archivos: `…/app-test/KoinGraphTest.kt`
  - Hecho cuando: `./gradlew :app:testMockDevDebugUnitTest --tests "*KoinGraphTest*"` pasa con la comprobación de 005 D-20, «ningún single creado bajo demanda recibe un puerto que las instrumentadas sustituyen», ampliada con `AppConfigRepository`, `AnalyticsTracker` y `MicrophoneDenialMemory`, junto al `SpeechRecognitionGateway` de la T14, y con las demás de `KoinGraphTest`. De regresión: su rojo se enseña declarando un momento un `single` bajo demanda que recibe `AnalyticsTracker`. Si la comprobación encuentra un `single` real que recibe uno de esos tipos, ese tipo no se sustituye: la tarea se para y las pruebas que lo necesitaban se rehacen según D-18

- [x] **T47** [P] Guardar desde Ajustes «Traducir al terminar de dictar» y registrar el cambio solo si se guardó
  - Requisitos: RF-013, RF-014, D-14, D-15, H-21
  - Archivos: `…/settings-domain/SetVoiceAutoTranslateUseCase.kt` (nuevo), `…/settings-domain-test/SetVoiceAutoTranslateUseCaseTest.kt` (nueva)
  - Hecho cuando: `./gradlew :feature:settings:domain:test --tests "*SetVoiceAutoTranslateUseCaseTest*"` pasa con «desactivar guarda y registra voice_auto_translate off» (`Saved` y `SettingChanged(SettingChange.VoiceAutoTranslate(false))`), «la opción ya guardada no guarda ni registra» (`Unchanged`, con `first()`) y «si la escritura falla devuelve fallo y no registra» (con `failWrites`: `Failed`), como `SelectThemeUseCase`

- [x] **T48** Dar a Ajustes su propia lectura de la disponibilidad de la voz y de la opción
  - Requisitos: RF-012, D-13, D-15, H-46, P2
  - Archivos: `…/settings-domain/CheckVoiceInputUseCase.kt` (nuevo, con el mismo nombre que el del traductor), `…/settings-domain/ObserveVoiceAutoTranslateUseCase.kt` (nuevo), `…/settings-domain/SettingsUseCases.kt`, `…/settings-domain/SettingsDomainModule.kt`, `…/settings-domain-test/CheckVoiceInputUseCaseTest.kt` (nueva), `…/settings-ui-test/settings/SettingsViewModelTest.kt` y `…/app-test/ConsentChainTest.kt` (de la 005; en las dos, solo cómo se construye `SettingsUseCases`, con `FakeAppConfigRepository` y `FakeSpeechRecognitionGateway`)
  - Hecho cuando: `./gradlew :feature:settings:domain:test --tests "*CheckVoiceInputUseCaseTest*"` pasa con los mismos casos que el del traductor, «con la bandera apagada da falso sin preguntar al servicio» y «con la bandera activa da lo que diga el servicio», que juntos cubren «con la bandera apagada o sin servicio da falso» de RF-012. `SettingsUseCases` gana `observeVoiceAutoTranslate`, `setVoiceAutoTranslate` y `checkVoiceInput` sin que cambie el constructor de `SettingsViewModel`. `git grep -n "feature.translate" -- feature/settings` no devuelve nada (P2). `./gradlew :feature:settings:presentation:testDebugUnitTest` y `./gradlew :app:testMockDevDebugUnitTest --tests "*ConsentChainTest*"` pasan sin cambiar ninguna aserción; `audit_modules.py` sin errores

- [x] **T49** Cerrar el bloque 2 con la suite en verde
  - Requisitos: RF-001, RF-012, RF-013, RF-014, RF-016, D-03, D-05, D-13, D-15, D-18
  - Archivos: las instrumentadas existentes que haya roto el grafo nuevo (solo esperas y estados de partida, nunca aserciones)
  - Hecho cuando: antes de empezar, `test -d core/unity/unityLibrary && test -f app/google-services.json` termina con 0 (si no, la tarea se para). `./gradlew test lint detekt` termina sin errores; `./gradlew :app:assembleMockDevDebug :app:assembleUnityDevDebug` compila; la suite instrumentada en el moto g84 termina en verde, porque el grafo de la app gana los casos de uso y la memoria; `audit_modules.py` y `validate.py --feature 006` sin errores; la implementación se detiene con la evidencia del bloque 2 hasta el visto bueno

## Fase 8: El sistema de diseño (bloque 3)

Al cerrar: el sistema de diseño tiene el icono `mic`, el token `MakiMotion.pulse`, `MakiListeningIndicator`, `MakiAnnouncer`, la sobrecarga de `MakiTextField` con `TextFieldValue`, `readOnly` y `showKeyboardOnFocus`, y la etiqueta de confirmar de `MakiConfirmDialog`, todo con sus pruebas. La sobrecarga de `String` del campo no cambia, así que la búsqueda del catálogo no se toca. Nada se ve todavía distinto.

- [x] **T50** [P] Añadir el icono `mic` a `MakiIcons.Ui`
  - Requisitos: RF-001, D-07, P5
  - Archivos: `…/designsystem/icons/MakiIcons.kt` (`Ui.mic`, en `entries` y con su KDoc), `…/designsystem-test/icons/MakiIconsTest.kt`
  - Hecho cuando: `./gradlew :core:designsystem:testDebugUnitTest --tests "*MakiIconsTest*"` pasa con «hay veintidós iconos de interfaz» (antes «hay veintiún iconos de interfaz»; el número que confirmó la T01) y «cada icono mide 24 y solo tiene trazos de 2 con extremos y uniones redondeados»; el icono sigue «Cómo añadir un icono» de `docs/diseno.md`

- [x] **T51** Mostrar el estado de la escucha en texto, con un pulso que respeta «Quitar animaciones»
  - Requisitos: RF-019, RNF-003, D-11, P5
  - Archivos: `…/designsystem/theme/Tokens.kt` (`MakiMotion.pulse = 1200`), `…/designsystem-test/theme/MakiTokensTest.kt`, `…/designsystem/components/MakiListeningIndicator.kt` (nuevo), `…/androidTest/MakiComponentsTest.kt`
  - Hecho cuando: `./gradlew :core:designsystem:testDebugUnitTest --tests "*MakiTokensTest*"` pasa con «MakiMotion expone short, medium y pulse en milisegundos» (adaptada de «MakiMotion expone short y medium en milisegundos»); escrita antes y vista fallar, «elIndicadorDeEscuchaMuestraSuTextoYNoEsRegionViva» pasa en el moto g84, activo y sin activar: el texto siempre visible y sin `LiveRegion`; la animación usa `rememberInfiniteTransition` con `MakiMotion.pulse`; `python .claude/skills/android-compose-animations/scripts/audit_animations.py core/designsystem` termina sin errores

- [x] **T52** Anunciar a TalkBack un texto sin nada visible
  - Requisitos: RNF-003, D-11, H-53, H-88
  - Archivos: `…/designsystem/components/MakiAnnouncer.kt` (nuevo, con su tamaño de 1 dp en una constante privada del archivo), `…/androidTest/MakiComponentsTest.kt`
  - Hecho cuando: escrita antes y vista fallar, «elAnunciadorEstaEnElArbolDeAccesibilidadConLimitesNoVacios» pasa en el moto g84: con texto, el nodo tiene `LiveRegion` educada, `contentDescription` y límites no vacíos; con `null`, no anuncia nada; `check_design_tokens.py` no da hallazgos

- [x] **T53** Añadir al campo una sobrecarga con `TextFieldValue` y de solo lectura (revisa 012 D-04)
  - Requisitos: RF-019, D-10, H-74
  - Archivos: `…/designsystem/components/MakiTextField.kt`, `…/androidTest/MakiComponentsTest.kt`
  - Hecho cuando: escrita antes y vista fallar, «elCampoDeSoloLecturaNoAbreElTecladoNiCambiaSuTexto» pasa en el moto g84; la sobrecarga de `String` conserva su firma y sigue llamando a la de `String` de Material; las pruebas existentes de `MakiComponentsTest` y `CatalogScreenTest` siguen pasando en el moto g84

- [x] **T54** Enfocar el campo sin abrir el teclado, y abrirlo al tocarlo
  - Requisitos: RF-005, RF-015, D-10, H-29, H-63, H-71
  - Archivos: `…/designsystem/components/MakiTextField.kt` (`showKeyboardOnFocus` en `KeyboardOptions`), `…/androidTest/MakiComponentsTest.kt`
  - Hecho cuando: escritas antes y vistas fallar, «elCampoSinTecladoAlEnfocarseNoLoAbreYAlTocarloSi» y «devolverElTecladoAlEnfoqueConElCampoEnfocadoNoLoAbre» pasan en el moto g84; las aserciones de «no abre el teclado» esperan un tiempo fijo después de un control positivo en el mismo dispositivo, como el `assumeTrue(keyboardShown)` existente (D-10)

- [x] **T55** Dar al botón de confirmar de `MakiConfirmDialog` una etiqueta que diga a dónde lleva (revisa 004 D-10)
  - Requisitos: RF-016, RNF-003, D-06, H-76
  - Archivos: `…/designsystem/components/MakiConfirmDialog.kt` (`confirmClickLabel: String? = null`), `…/androidTest/MakiComponentsTest.kt`
  - Hecho cuando: escrita antes y vista fallar, «laEtiquetaDeConfirmarSeAnunciaComoSuAccion» (nueva) pasa en el moto g84: con la etiqueta, el botón de confirmar lleva `OnClick` con ella; sin ella, nada cambia; ninguna llamada de la 004 ni de la 005 cambia (`git diff --stat <base de la fase> -- feature` no muestra nada) y `./gradlew :app:compileMockDevDebugKotlin` termina sin errores

## Fase 9: Pruebas con el puerto de voz fijado y el traductor preparado para la voz (bloque 4)

Al cerrar: `launchApp` de la 005 restaura cualquier tipo que sustituya, deja el puerto de voz sin servicio salvo que el caso pida otro, y `resetSettings()` devuelve también la opción de la voz. `VoiceTestSupport` fija el puerto, la bandera, la analítica y una memoria nueva, y toda clase que lanza `MainActivity` sin `launchApp` lleva `SpeechGatewayRule`. La espera del inicio vive en `PendingTranslation`. El estado del traductor sabe de la voz y de qué pide el campo de la hoja, y `DictationController` dice si se ofrece la voz. Nada cambia para el usuario.

- [x] **T57** Hacer que `launchApp` restaure cualquier tipo y fije el puerto sin servicio, y que `resetSettings()` devuelva la opción de la voz (revisa 005 D-20)
  - Requisitos: RF-001, RF-012, RF-013, D-05, D-18, H-28, H-67, H-93
  - Archivos: `…/androidTest/SettingsTestSupport.kt`, `…/androidTest/SettingsTestSupportTest.kt`, `specs/006-entrada-por-voz/plan.md` (D-05: qué deja instalado `connectedAndroidTest`; D-18: el puerto fijado en toda clase que lanza `MainActivity`)
  - Hecho cuando: escritas antes y vistas fallar, pasan en el moto g84 «trasRestaurarElGrafoVuelveALasInstanciasOriginales» (de la 005), también con `AnalyticsTracker`, `SpeechRecognitionGateway`, `AppConfigRepository` y `MicrophoneDenialMemory` sustituidos (tras `@After`, `get<T>()` devuelve la misma instancia que antes de sustituir), y «sinSustitucionesDeVozLaunchAppDejaElPuertoSinServicioYUnaMemoriaNueva» (nueva): tras `launchApp()` sin sustituciones de la voz, `get<SpeechRecognitionGateway>()` es un `FakeSpeechRecognitionGateway` con `available` falso y `get<MicrophoneDenialMemory>()` no es la original, y tras `@After` vuelven las dos originales. `resetSettings()` deja `voice_auto_translate` en verdadero en `@Before` y en `@After`, y las pruebas de la 005 que lanzan con `launchApp` (`SettingsTest`, `SettingsNavigationTest`, `AboutTest`, `LegalDocumentTest`, `LicensesTest` y `SystemThemeTest`) siguen pasando sin cambiar ninguna aserción. D-18 dice que toda instrumentada que lanza `MainActivity` fija el puerto de voz: con `launchApp`, sin servicio salvo que el caso pida otro, y con `SpeechGatewayRule` en las demás (T58, T159 y T160), decidido por delegación de David, con su aprobación del 2026-10-24 (auditoría del desglose, versión 2 de estas tareas). Al terminar esa ejecución, `adb -s ZT322JPN6C shell pm list packages com.makisimi.app` dice si `connectedAndroidTest` dejó instalados los APK y, si los dejó, `adb -s ZT322JPN6C shell dumpsys package com.makisimi.app.dev | grep RECORD_AUDIO` dice si la instalación concedió el micrófono; D-05 lo anota (H-93)

- [x] **T58** Crear `SpeechGatewayRule`, con el puerto de voz y una memoria de las negativas nueva, y llevarla a `TranslatorKeyboardTest`
  - Requisitos: RF-001, D-18, H-23, H-66, H-99
  - Archivos: `…/androidTest/VoiceTestSupport.kt` (nuevo: `SpeechGatewayRule(available)` y las sustituciones de la voz para `launchApp`), `…/androidTest/SettingsTestSupportTest.kt`, `…/androidTest/TranslatorKeyboardTest.kt`
  - Hecho cuando: `SpeechGatewayRule` va con `@get:Rule(order = 0)` y la regla de la Activity con `order = 1`; carga un `FakeSpeechRecognitionGateway`, con servicio o sin él según su parámetro, y una `MicrophoneDenialMemory` nueva antes de lanzar la Activity, expone el fake a la prueba y al terminar vuelve a declarar las dos originales. Escrita antes y vista fallar, «trasLaReglaDelPuertoDeVozElGrafoVuelveALasInstanciasOriginales» (nueva) pasa en el moto g84. `TranslatorKeyboardTest` lleva la regla con el servicio disponible, llama a `resetSettings()` en `@Before` y en `@After`, como las clases de la 005, para poder partir de la opción desactivada (T84 y T85), y comprueba en `@Before` que su memoria no sabe ninguna negativa; sus pruebas pasan en el moto g84 sin cambiar ninguna aserción

- [x] **T159** Llevar `SpeechGatewayRule` a las clases de la ventana del lápiz, de la letra grande y de la pantalla principal
  - Requisitos: RF-001, D-18, H-23, H-66
  - Archivos: `…/androidTest/MainActivityMockTest.kt`, `…/androidTest/PopupAccessibilityTest.kt`, `…/androidTest/IdentityShadowsTest.kt`, `…/androidTest/DockKeyboardTest.kt`, `…/androidTest/FontScaleTest.kt`
  - Hecho cuando: las cinco llevan `SpeechGatewayRule` con `order = 0`: con el servicio disponible, `PopupAccessibilityTest`, `IdentityShadowsTest`, `DockKeyboardTest` y `FontScaleTest`, que la T76 adapta a la ventana del lápiz con «Dictar»; sin servicio, `MainActivityMockTest`, hasta que la T123 lo pone disponible en su caso de Ajustes. Con `TranslatorKeyboardTest`, las seis clases pasan en el moto g84 en una sola invocación y en este orden, sin cambiar ninguna aserción: `-Pandroid.testInstrumentationRunnerArguments.class=com.makisimi.app.MainActivityMockTest,com.makisimi.app.PopupAccessibilityTest,com.makisimi.app.IdentityShadowsTest,com.makisimi.app.DockKeyboardTest,com.makisimi.app.FontScaleTest,com.makisimi.app.TranslatorKeyboardTest`

- [x] **T160** Fijar el puerto sin servicio en las demás clases que lanzan `MainActivity`
  - Requisitos: RF-001, D-18, H-23
  - Archivos: `…/androidTest/TranslatorFlowTest.kt`, `…/androidTest/TranslatorControlsTest.kt`, `…/androidTest/TranslatorAppendTest.kt`, `…/androidTest/TranslatorPreviewTest.kt`, `…/androidTest/TranslatorRestoreTest.kt`, `…/androidTest/StageErrorPopupTest.kt`, `…/androidTest/ThemeIdentityTest.kt`, `…/androidTest/UiModeTest.kt`, `…/androidTest/AvatarHeaderTest.kt`, `…/androidTest/CatalogFlowTest.kt`, `…/androidTest/CatalogEngineStatesTest.kt`, `…/androidTest/ConfigurationChangeTest.kt` y las de la 004 y la 005 que encuentre la búsqueda de abajo
  - Hecho cuando: cada una lleva `SpeechGatewayRule` sin servicio con `order = 0`; en `CatalogEngineStatesTest`, que lanza con `ActivityScenario` en su `@Before`, la regla ya está cargada al lanzar. `git grep -lE "createAndroidComposeRule<MainActivity>|ActivityScenario\.launch\(MainActivity" -- app/src/androidTest | xargs -r grep -LE "SpeechGatewayRule|launchApp\("` no imprime nada. La suite instrumentada en el moto g84 termina en verde sin cambiar ninguna aserción. Es una garantía de estructura: estas clases no miran la voz, y la regla hace que el teléfono con servicio y el AVD sin él les enseñen la misma pantalla (D-18, T57)

- [x] **T59** Sacar la espera del inicio del ViewModel a `PendingTranslation` sin cambiar su comportamiento (revisa 002 D-15)
  - Requisitos: RF-017, D-04, A-09
  - Archivos: `…/translate-ui/PendingTranslation.kt` (nuevo, `internal`), `…/translate-ui/TranslateViewModel.kt`
  - Hecho cuando: lo que hacían `pendingSource`, `pendingText`, `closeComposerOnStart`, `waitOutcome`, `releaseWait` y `trackIfKnown` pasa a `PendingTranslation`, con los miembros de plan §5. `./gradlew :feature:translate:presentation:testDebugUnitTest --tests "*TranslateViewModelTest*"` pasa sin tocar `TranslateViewModelTest.kt`: `git diff --stat` de ese archivo no muestra nada. `awk '/^public class TranslateViewModel/,/^}/' feature/translate/presentation/src/main/kotlin/com/makisimi/feature/translate/presentation/TranslateViewModel.kt | grep -cE "^\s+((public|private|internal|override) )*fun "`, que cuenta solo las funciones de la clase, da 17 o menos, y el valor de partida, el de la base de la fase (19 al escribir estas tareas), y el final van en `evidencia.md`, y `./gradlew detekt` pasa sin ningún `@Suppress` nuevo (D-04). No añade comportamiento, así que no tiene fase roja

- [x] **T60** Dar al estado del traductor la voz y lo que pide el campo de la hoja (revisa 002 D-19)
  - Requisitos: RF-015, RF-019, D-07, D-10, H-40, P4
  - Archivos: `…/translate-ui/TranslateContract.kt` (`VoiceUi`, `DictationUi`, `VoiceDialogUi`, `FieldFocus`, `ComposerVisibility`, y `voice` y `composer` en `TranslateUiState`, con `composerOpen` derivado), `…/translate-ui/TranslateViewModel.kt`, `…/translate-ui-test/TranslateViewModelTest.kt`
  - Hecho cuando: `TranslateViewModelTest` pasa con «el lápiz abre la hoja pidiendo teclado y la restaurada también» (nueva: `ComposeClicked` y un `SavedStateHandle` con `composer_open` dan `Open(FieldFocus.Keyboard)`, y cerrarla da `Closed`) y con las existentes sin cambiar ninguna aserción, porque `composerOpen` pasa a ser `composer is Open`; `composer_open` sigue en `SavedStateHandle` con el mismo significado; `./gradlew :app:compileMockDevDebugKotlin` termina sin errores

- [x] **T61** Comprobar si se ofrece la voz al crear el traductor y al volver a primer plano
  - Requisitos: RF-001, D-04, D-13, A-17
  - Archivos: `…/translate-ui/voice/DictationController.kt` (nuevo, `internal`: `state` y `onStarted()`), `…/translate-ui/TranslateViewModel.kt` (recibe `DictationUseCases` y crea el controlador), `…/translate-ui/TranslateContract.kt` (`ScreenStarted`), `…/translate-ui-test/voice/DictationControllerTest.kt` (nueva), `…/translate-ui-test/TranslateViewModelTest.kt` (solo el constructor, con `DictationUseCases` sobre los fakes)
  - Hecho cuando: `./gradlew :feature:translate:presentation:testDebugUnitTest --tests "*DictationControllerTest*"` pasa con «al volver a primer plano vuelve a comprobar la bandera y el servicio»: al crearse y con cada `onStarted()`, `VoiceUi.offered` sigue a `CheckVoiceInputUseCase`, y es falso hasta la primera respuesta. El ViewModel copia `state` a `TranslateUiState.voice` y lleva `ScreenStarted` a `onStarted()`. `TranslateViewModelTest` pasa sin cambiar ninguna aserción; `viewModelOf(::TranslateViewModel)` resuelve el tercer parámetro y `KoinGraphTest` pasa

## Fase 10: El controlador del dictado en la JVM — escucha, fin y TalkBack (bloque 4)

Al cerrar: `DictationController` lleva un dictado con el permiso concedido desde el toque hasta su resultado o su aviso: «Preparando…» en el acto, «Escuchando…», el borrador más el parcial, «Terminar» con un canal por dictado, «Cancelar», el servicio ausente y la espera con TalkBack. Se prueba con `MainDispatcherRule` y los casos de uso reales sobre los fakes. El ViewModel todavía no recoge sus resultados (fase 13), y los toques sin permiso no hacen nada hasta la fase 11.

- [x] **T63** Pasar a «Preparando…» en el acto y llevar la escucha hasta su fin
  - Requisitos: RF-004, RF-019, RF-022, RNF-002, D-04, A-11
  - Archivos: `…/translate-ui/voice/DictationController.kt` (`dictate(draft, maxChars)`), `…/translate-ui-test/voice/DictationControllerTest.kt`
  - Hecho cuando: `DictationControllerTest` pasa además con «con el permiso concedido el toque pasa a Preparando y pide la escucha» (en el acto, sin esperar a ninguna consulta), «el parcial se muestra tras el borrador y sustituye al anterior» (`DictationUi.Listening.heard` es `DictationText.compose(borrador, parcial, máximo).text`), «un Preparando tras Escuchando vuelve a Preparando sin lo oído» (nueva; A-12 y D-19: el rechazo tardío del idioma) y «un segundo toque durante Preparando se ignora». Con `Ended`, el controlador vuelve a `Idle`; sus resultados llegan en la T64. Los pasos `ShowRationale` y `ShowDenied` todavía no hacen nada

- [x] **T64** Dar el resultado o el aviso de cada fin de dictado
  - Requisitos: RF-005, RF-007, RF-008, RF-026, D-04, A-13
  - Archivos: `…/translate-ui/voice/DictationController.kt` (`outcomes` y `DictationOutcome` con `Recognized` y `Notice`), `…/translate-ui/TranslateContract.kt` (`VoiceNotice`), `…/translate-ui-test/voice/DictationControllerTest.kt`
  - Hecho cuando: `DictationControllerTest` pasa además con «sin nada reconocido avisa No te escuché bien y no toca el borrador», «cada fallo del dictado da su aviso y devuelve el borrador» (la tabla `SpeechFailure` → `VoiceNotice` de plan §5) y «el servicio ausente al pedir la escucha avisa y oculta Dictar», y con «el resultado lleva el texto compuesto y si traducir solo según la opción» (nueva: `Recognized` con el texto ya compuesto, `removed`, `limit` y `autoTranslate` igual a la última opción observada); `outcomes` es un `Channel(BUFFERED)` con `receiveAsFlow`

- [x] **T65** Terminar y cancelar el dictado en curso
  - Requisitos: RF-009, RF-020, D-04, D-12, H-73
  - Archivos: `…/translate-ui/voice/DictationController.kt` (`finish()` y `cancel()`), `…/translate-ui-test/voice/DictationControllerTest.kt`
  - Hecho cuando: `DictationControllerTest` pasa además con «Terminar en Preparando no hace nada» (también en el `Preparing` que sigue a `Listening` tras el rechazo tardío del idioma), «un Terminar tardío no termina el dictado siguiente» (un canal de peticiones nuevo en cada dictado, cerrado al terminar) y «cancelar deja el campo como estaba y descarta lo que llegue después» (`FakeSpeechRecognitionGateway.cancellations` cuenta uno y no sale ningún resultado)

- [x] **T66** Esperar a TalkBack antes de pedir la escucha y no traducir solo con TalkBack
  - Requisitos: RF-006, RF-017, RNF-003, D-11, A-11, A-24, H-53, H-91
  - Archivos: `…/translate-domain/Dictation.kt` (`DICTATION_SCREEN_READER_DELAY_MILLIS`), `…/translate-ui/voice/DictationController.kt` (`screenReaderChanged(active)`), `…/translate-ui-test/voice/DictationControllerTest.kt`
  - Hecho cuando: `DictationControllerTest` pasa además con «con TalkBack activo Preparando se ve en el acto y la escucha se pide tras la espera» (la petición llega a los `DICTATION_SCREEN_READER_DELAY_MILLIS`, con el reloj virtual) y «con TalkBack activo el resultado no pide traducir aunque la opción esté activa» (el escenario de RF-006 con TalkBack, en la JVM) y «cancelar o parar durante la espera de TalkBack no pide la escucha ni registra nada» (nueva: con `cancel()`, que es lo que hacen «Cancelar» y `ScreenStopped` (T107), antes de que venza la espera, `fake.requests` sigue vacío pasada la espera y `FakeAnalyticsTracker` no recibe ningún evento, porque la escucha no llegó a pedirse; RF-009, RF-011); sin TalkBack no hay espera

- [x] **T67** Cerrar la fase con la suite en verde
  - Requisitos: RF-004, RF-007, RF-008, RF-009, RF-020, RF-022, RNF-003, D-04, D-11
  - Archivos: las instrumentadas existentes que haya roto el controlador, que el ViewModel ya crea (solo esperas y estados de partida, nunca aserciones)
  - Hecho cuando: `./gradlew test lint detekt` termina sin errores y `./gradlew :app:assembleMockDevDebug` compila; la suite instrumentada en el moto g84 termina en verde, porque el traductor ya crea el controlador (T61); `validate.py --feature 006` sin errores; la implementación se detiene con la evidencia de la fase hasta el visto bueno

## Fase 11: El controlador del dictado en la JVM — permiso, y el toque de «Dictar» en el ViewModel (bloque 4)

Al cerrar: `DictationController` muestra la explicación en cada toque sin permiso, la cierra con «Ahora no» y conserva el dictado pendiente con «Continuar». Clasifica la respuesta del sistema con los tres casos de uso del permiso, muestra el diálogo de la denegación definitiva, abre los ajustes del teléfono y distingue el permiso que le falta al servicio de voz. El ViewModel abre la hoja sin teclado con el «Dictar» flotante y lleva «Terminar» y «Cancelar» al controlador. La petición al sistema llega con la Route en la fase 14.

- [x] **T68** Mostrar la explicación en cada toque sin permiso y cerrarla con «Ahora no»
  - Requisitos: RF-002, RF-003, D-05, A-10
  - Archivos: `…/translate-ui/voice/DictationController.kt` (`dismissRationale()`), `…/translate-ui-test/voice/DictationControllerTest.kt`
  - Hecho cuando: `DictationControllerTest` pasa además con «tocar Dictar sin permiso abre la explicación y no pide la escucha», «Ahora no cierra la explicación sin pedir nada», «la explicación se repite en cada toque sin permiso» (el escenario «volver a tocar tras denegar» de RF-003, en la JVM) y «perder el permiso concedido vuelve a mostrar la explicación»; solo `Idle` lleva un diálogo

- [x] **T69** Conservar el dictado con «Continuar» y atender la respuesta del sistema
  - Requisitos: RF-002, RF-003, RF-022, D-05, A-10
  - Archivos: `…/translate-ui/voice/DictationController.kt` (`confirmRationale()` y `permissionAnswered(...)`), `…/translate-ui-test/voice/DictationControllerTest.kt`
  - Hecho cuando: `DictationControllerTest` pasa además con «conceder el permiso pide la escucha sin otro toque» y «una denegación no definitiva avisa Sin micrófono y no escucha». `confirmRationale()` solo actúa con la explicación abierta: la cierra y conserva el borrador y el máximo del dictado pendiente; la petición al sistema la emite la T91. La respuesta pasa por `AnswerMicrophonePermissionUseCase`

- [x] **T70** Mostrar el diálogo de la denegación definitiva y abrir los ajustes del teléfono
  - Requisitos: RF-016, RF-022, D-05, D-06, A-10, H-54
  - Archivos: `…/translate-ui/voice/DictationController.kt` (`openAppSettings()` y `dismissDenied()`), `…/translate-ui-test/voice/DictationControllerTest.kt`
  - Hecho cuando: `DictationControllerTest` pasa además con «una denegación definitiva abre su diálogo y el siguiente toque lo repite sin explicación», «Abrir ajustes cierra el diálogo si se abrió y si no lo deja abierto» (con `FakeExternalAppLauncher` contestando `Opened` y `NoApp`), «tras abrir los ajustes el siguiente toque vuelve a explicar y a preguntar» y «con el permiso concedido de nuevo el siguiente toque escucha aunque antes fuera definitiva»

- [x] **T71** Atender las respuestas sin dictado pendiente y el permiso que le falta al servicio de voz
  - Requisitos: RF-008, RF-011, RF-022, D-05, A-10, A-14, A-23, H-62, H-90
  - Archivos: `…/translate-ui/voice/DictationController.kt`, `…/translate-ui-test/voice/DictationControllerTest.kt`
  - Hecho cuando: `DictationControllerTest` pasa además con «una respuesta sin dictado pendiente no escucha y recuerda la negativa» (el escenario de RF-022 «conceder después de que el sistema cerrara la app», en la JVM), «sin permiso del servicio con el de Maki Simi concedido avisa que el servicio no tiene micrófono y no lo recuerda como una negativa» (`ServiceMicrophoneDenied` cuando `CheckMicrophoneUseCase` da `Listen`) y «la explicación y la denegación no registran nada» (`FakeAnalyticsTracker` sin eventos)

- [x] **T72** Abrir la hoja sin teclado con el «Dictar» flotante y no dictar mientras se espera el inicio
  - Requisitos: RF-015, RF-022, D-07, A-09
  - Archivos: `…/translate-ui/TranslateContract.kt` (`DictateClicked` y `canDictate`), `…/translate-ui/TranslateViewModel.kt`, `…/translate-ui-test/TranslateViewModelVoiceTest.kt` (nueva)
  - Hecho cuando: `./gradlew :feature:translate:presentation:testDebugUnitTest --tests "*TranslateViewModelVoiceTest*"` pasa con «Dictar con la hoja cerrada la abre sin teclado» (`Open(FieldFocus.None)` antes de `dictate`) y «Dictar está deshabilitado mientras se espera el inicio» (`canDictate` es falso con `awaitingStart`, y el toque se ignora)

- [x] **T161** Llevar «Terminar» y «Cancelar» del ViewModel al controlador
  - Requisitos: RF-009, RF-020, D-04, D-12
  - Archivos: `…/translate-ui/TranslateContract.kt` (`FinishDictationClicked` y `CancelDictationClicked`), `…/translate-ui/TranslateViewModel.kt`, `…/translate-ui-test/TranslateViewModelVoiceTest.kt`
  - Hecho cuando: escrita antes y vista fallar porque nada llega al controlador, `TranslateViewModelVoiceTest` pasa además con «Terminar y Cancelar llegan al controlador» (nueva): con el fake escuchando, `FinishDictationClicked` deja `fake.finishCalls` en 1 y, en otro dictado, `CancelDictationClicked` deja `fake.cancellations` en 1 y el borrador como estaba. Los botones llegan en la T79

- [x] **T73** Cerrar la fase con la suite en verde
  - Requisitos: RF-002, RF-003, RF-009, RF-015, RF-016, RF-020, RF-022, D-05, D-06
  - Archivos: las instrumentadas existentes que haya roto el contrato del traductor (solo esperas y estados de partida, nunca aserciones)
  - Hecho cuando: `./gradlew test lint detekt` termina sin errores y `./gradlew :app:assembleMockDevDebug` compila; la suite instrumentada en el moto g84 termina en verde, porque la fase cambia el contrato y el ViewModel del traductor (T72 y T161); `validate.py --feature 006` sin errores; la implementación se detiene con la evidencia de la fase hasta el visto bueno

## Fase 12: «Dictar» en el traductor y la hoja durante la escucha (bloque 4)

Al cerrar: en `mockDevDebug`, con el puerto fijado y el permiso concedido, el traductor muestra «Dictar» encima del lápiz y al principio de la fila de «Traducir», solo con la bandera y el servicio. El «Dictar» flotante abre la hoja sin teclado. Los dos pasan a «Preparando…» y, cuando el servicio avisa, a «Escuchando…» con «Terminar» y «Cancelar», con el campo sin poder editarse y sin «Limpiar» ni vista previa; «Cancelar» devuelve el borrador. El resultado llega al campo en la fase 13.

- [x] **T74** Poner «Dictar» al principio de la fila de «Traducir»
  - Requisitos: RF-001, D-07, H-69
  - Archivos: `…/translate-ui/components/TranslateInput.kt`, `…/translate-ui/components/ComposerSheet.kt` (le pasa `voice.offered` y `canDictate`), `…/translate-ui/TranslateTestTags.kt` (`SHEET_DICTATE`), `…/translate-res/strings.xml` (`translate_action_dictate`), `…/androidTest/TranslateScreenTest.kt`
  - Hecho cuando: escrita antes y vista fallar, «conLaVozOfrecidaDictarVaAlPrincipioDeLaFilaYTraducirAlFinal» (nueva) pasa en el moto g84. «sinVozTraducirSigueAlFinalDeLaFila» también pasa; es de regresión, y su rojo se enseña con `Arrangement.SpaceBetween`, que con un solo hijo lo pone al principio (H-69). El botón es `MakiIconButton(MakiIcons.Ui.mic, «Dictar», Tonal, elevated = false)`, habilitado con `canDictate`, y manda `DictateClicked`. Las demás de `TranslateScreenTest` siguen pasando

- [x] **T75** Poner el «Dictar» flotante encima del lápiz, en su misma ventana
  - Requisitos: RF-001, D-07, D-13, P5
  - Archivos: `…/translate-ui/components/FloatingControls.kt` (`EntryButtons` y `EntryButtonsUi`, en lugar de `ComposeButton`), `…/translate-ui/TranslateScreen.kt`, `…/translate-ui/TranslateTestTags.kt` (`DICTATE`), `…/androidTest/VoiceTestSupport.kt`, `…/androidTest/TranslatorVoiceTest.kt` (nueva)
  - Hecho cuando: escrita antes y vista fallar, «dictarSeVeEncimaDelLapizYEnLaFilaDeTraducir» (los dos primeros escenarios de RF-001) pasa en el moto g84, con `launchApp` y el puerto fijado disponible; los casos sin bandera y sin servicio son la T164. El flotante es un `MakiFloatingButton` neutro de 48 dp con `mic` y «Dictar», encima del lápiz y separado `spacing.small`, dentro de la ventana `COMPOSE_WINDOW`; el lápiz no se mueve. La T75 y la T76 van en un mismo commit (plan §3, [B4])

- [x] **T77** Mostrar «Preparando…» en la hoja y cerrar el teclado al empezar
  - Requisitos: RF-015, RF-022, RNF-003, D-07, D-10, D-11
  - Archivos: `…/translate-ui/components/ComposerSheet.kt` (pide foco y teclado solo con `Open(FieldFocus.Keyboard)`, y al pasar a `Preparing` cierra el teclado y quita el foco), `…/translate-ui/voice/DictationBar.kt` (nuevo: `MakiListeningIndicator` con «Preparando…», con su vista previa `@MakiPreviews`), `…/translate-ui/TranslateTestTags.kt` (`DICTATION_STATUS`), `…/translate-res/strings.xml` (`translate_dictation_preparing`), `…/androidTest/TranslatorVoiceTest.kt`, `…/androidTest/TranslatorKeyboardTest.kt`, `…/androidTest/TranslateScreenTest.kt`
  - Hecho cuando: escritas antes y vistas fallar, pasan en el moto g84 «dictarConLaHojaCerradaLaAbreSinTecladoYMuestraPreparando» (el escenario de RF-015), «dictarConElTecladoAbiertoLoCierraYMuestraPreparando» (el primer escenario de RF-022), en `TranslatorKeyboardTest` «abrirLaHojaConDictarNoAbreElTeclado» y en `TranslateScreenTest` «preparandoMuestraElEstadoEnLaHoja» (nueva). Las del lápiz de `TranslatorKeyboardTest` siguen pasando: el lápiz abre la hoja con foco y teclado (002 D-19)

- [x] **T79** Mostrar «Escuchando…» con «Terminar» y «Cancelar», y cancelar con el borrador intacto
  - Requisitos: RF-009, RF-019, RF-020, D-07, D-11, D-12, H-30
  - Archivos: `…/translate-ui/voice/DictationBar.kt` («Escuchando…» activo y un `FlowRow` con `MakiButton(Secondary)` «Terminar», habilitado en `Listening`, y `MakiButton(Text)` «Cancelar», con su vista previa), `…/translate-ui/TranslateTestTags.kt` (`DICTATION_FINISH` y `DICTATION_CANCEL`), `…/translate-res/strings.xml` (`translate_dictation_listening`, `translate_dictation_finish` y `translate_dictation_cancel`), `…/androidTest/TranslatorVoiceTest.kt`
  - Hecho cuando: escrita antes y vista fallar, «cancelarDevuelveElBorrador» pasa en el moto g84, con el primer escenario de RF-009: la escucha termina, `fake.cancellations` es 1, se ve «Dictar» y el campo contiene «Hola». El parcial visible del escenario lo añade la T83, cuando el campo ya muestra el borrador más el parcial. «Terminar» manda `FinishDictationClicked` y «Cancelar», `CancelDictationClicked`, que el ViewModel ya lleva al controlador (T161); la prueba de «Terminar» en la app es la T85

- [x] **T80** Dejar el campo sin poder editarse, sin «Limpiar» ni vista previa, mientras se dicta
  - Requisitos: RF-019, D-07, D-10, H-71
  - Archivos: `…/translate-ui/components/TranslateInput.kt` (`readOnly` y `Modifier.focusProperties { canFocus = false }` mientras se dicta, sin «Limpiar»), `…/translate-ui/components/ComposerSheet.kt` (sin vista previa ni fila de «Traducir» mientras se dicta), `…/translate-ui/TranslateContract.kt` (`isDictating`), `…/androidTest/TranslatorVoiceTest.kt`
  - Hecho cuando: escritas antes y vistas fallar, «alAvisarListoSeVeEscuchandoConTerminarYCancelarSinLimpiarNiVistaPrevia» y «elCampoNoSeEditaMientrasEscucha» pasan en el moto g84, con el escenario de RF-019: tocar el campo no abre el teclado ni cambia su texto

## Fase 13: El resultado del dictado en el campo (bloque 4)

Al cerrar: los avisos del dictado salen en la hoja; el campo muestra el borrador más el parcial y, al terminar, el resultado enfocado, con el cursor al final y sin teclado; «Terminar» se queda con lo reconocido; con la opción activa, el motor listo y sin recortar, el resultado se traduce con la fuente voz y la hoja se cierra; y la fuente es voz mientras el borrador lleve un dictado. El dictado recortado llega en la fase 16 (T88).

- [x] **T82** Aplicar en el ViewModel el resultado del dictado
  - Requisitos: RF-005, D-04, D-10, A-08
  - Archivos: `…/translate-ui/TranslateViewModel.kt` (recoge `outcomes`: `Recognized` guarda en `field_text` el texto compuesto y deja la hoja en `Open(FieldFocus.Quiet)`; `Notice` todavía no hace nada, hasta la T162), `…/translate-ui-test/TranslateViewModelVoiceTest.kt`
  - Hecho cuando: escrita antes y vista fallar, `TranslateViewModelVoiceTest` pasa además con «el resultado se guarda como borrador tras el borrador anterior y pide el foco sin teclado una vez». La marca de la fuente voz (`field_dictated`) no entra aquí: la crea, con su prueba, la T87

- [x] **T162** Avisar en la hoja de lo que no reconoce el dictado y de los fallos del servicio
  - Requisitos: RF-007, RF-008, D-04, A-13
  - Archivos: `…/translate-ui/TranslateContract.kt` (`TranslateNotice.Voice`), `…/translate-ui/TranslateViewModel.kt` (`Notice` avisa con `TranslateNotice.Voice`), `…/translate-ui/TranslateRoute.kt` (el texto de cada `VoiceNotice`), `…/translate-res/strings.xml` (los avisos de plan §5), `…/translate-ui-test/TranslateViewModelVoiceTest.kt`, `…/androidTest/TranslatorVoiceTest.kt`
  - Hecho cuando: escritas antes y vistas fallar, `TranslateViewModelVoiceTest` pasa además con «un aviso del dictado sale como aviso del traductor y no toca el borrador» (nueva), y «silencioSinParcialesAvisaYDevuelveElBorrador» (el escenario de RF-007) pasa en el moto g84. Los textos de los avisos son los de plan §5, letra por letra

- [x] **T83** Mostrar en el campo el borrador más el parcial, y contar lo que se ve
  - Requisitos: RF-004, D-08, D-10, H-72
  - Archivos: `…/translate-ui/TranslateContract.kt` (`fieldDisplay`, y `charCount` pasa a contar `fieldDisplay`), `…/translate-ui/components/TranslateInput.kt`, `…/androidTest/TranslatorVoiceTest.kt`, `…/androidTest/TranslateScreenTest.kt`
  - Hecho cuando: escritas antes y vistas fallar, «losParcialesSeVenTrasElBorradorYSustituyenAlAnterior» (el escenario de RF-004: «Hola buenos» y después «Hola buenos días», con «Escuchando…» visible) pasa en el moto g84, y «duranteLaEscuchaElContadorCuentaElBorradorYElParcial» en `TranslateScreenTest`; los parciales nunca llegan a `field_text`. «cancelarDevuelveElBorrador» (T79) se amplía hasta el escenario entero de RF-009: tras emitir «buenos» se ve «Hola buenos» y, tras «Cancelar», «Hola»; su rojo se enseña dejando un momento el parcial visible tras cancelar, y pasa en el moto g84

- [x] **T84** Dejar el resultado enfocado, con el cursor al final y sin teclado, una sola vez
  - Requisitos: RF-005, RF-006, D-10, H-29, H-63, H-71
  - Archivos: `…/translate-ui/components/TranslateInput.kt` (con `Open(Quiet)` y sin dictado, `showKeyboardOnFocus = false`, pide el foco y manda `FieldFocusHandled`), `…/translate-ui/TranslateContract.kt` (`FieldFocusHandled`), `…/translate-ui/TranslateViewModel.kt`, `…/translate-ui-test/TranslateViewModelVoiceTest.kt`, `…/androidTest/TranslatorVoiceTest.kt`, `…/androidTest/TranslatorKeyboardTest.kt`, `specs/006-entrada-por-voz/plan.md` (§4, fila de RF-005: el campo enfocado)
  - Hecho cuando: `TranslateViewModelVoiceTest` pasa además con «FieldFocusHandled consume la petición y cerrar la hoja la descarta». Escritas antes y vistas fallar, pasan en el moto g84, las dos partiendo de la opción desactivada, «conLaOpcionDesactivadaElResultadoQuedaConElCursorAlFinalYSinTeclado» (el escenario de RF-005 y el primero de RF-006: el campo está enfocado, con `assertIsFocused()`, que es lo que la hace fallar antes de esta tarea, porque el cursor al final y el teclado cerrado ya los dejan las T78 y T82; además lee `TextSelectionRange` del campo, «Traducir» habilitado y el avatar en reposo) y, en `TranslatorKeyboardTest`, «tocarElCampoTrasDictarAbreElTeclado». La aserción «sin teclado» espera un tiempo fijo después de un control positivo en el mismo dispositivo (H-63). La fila de RF-005 de plan §4 dice que la prueba comprueba el foco con `assertIsFocused()`

- [x] **T85** Quedarse con lo reconocido al pulsar «Terminar»
  - Requisitos: RF-020, D-02, D-10, H-71
  - Archivos: `…/androidTest/TranslatorVoiceTest.kt`, `…/androidTest/TranslatorKeyboardTest.kt`
  - Hecho cuando: «terminarSeQuedaConLoReconocido» (el escenario de RF-020: `fake.finishCalls` es 1 y, sin más texto del servicio, el campo contiene «Hola buenos») y, en `TranslatorKeyboardTest`, «tocarElCampoDuranteLaEscuchaYTerminarNoAbreElTeclado» pasan en el moto g84. Las dos parten de la opción desactivada, así que el resultado queda en el campo también después de la T86. Son de caracterización de las T79, T80, T84 y T161, y sus rojos se enseñan quitando un momento la llamada a `finish()` del ViewModel y el `canFocus = false` del campo

- [x] **T86** Traducir solo el resultado con la opción activa y el motor listo, con la fuente voz
  - Requisitos: RF-017, RF-018, D-09, A-09
  - Archivos: `…/translate-ui/TranslateViewModel.kt` (`applyDictation` pide `request(text, source = InputSource.Voice, closeComposer = true)`), `…/translate-ui-test/TranslateViewModelVoiceTest.kt`, `…/androidTest/TranslatorVoiceTest.kt`
  - Hecho cuando: escrita antes y vista fallar, «elResultadoSeTraduceSoloYLaHojaSeCierraConElCampoVacio» (el escenario de RF-017, con `FakeAnalyticsTracker` sustituido: `translation_requested` con `source = voice`) pasa en el moto g84. `TranslateViewModelVoiceTest` pasa además con «con la opción activa y el motor listo el resultado se traduce con fuente voz y la hoja se cierra con el campo vacío», «con otra frase signándose la nueva la sustituye», «con la opción activa y sin señas avisa No hay señas y la hoja queda abierta con el texto» y «con el motor cargando el resultado queda en el campo y no se envía al quedar listo» (los dos escenarios de RF-018, en la JVM). «tocarElCampoTrasDictarAbreElTeclado», «terminarSeQuedaConLoReconocido» y «tocarElCampoDuranteLaEscuchaYTerminarNoAbreElTeclado», que parten de la opción desactivada, siguen pasando en el moto g84

- [x] **T87** Registrar la fuente voz mientras el borrador lleve un dictado
  - Requisitos: RF-006, D-09, A-08
  - Archivos: `…/translate-ui/TranslateViewModel.kt` (crea la clave `field_dictated` en `SavedStateHandle`, la marca en `applyDictation` y la lee en `translate()`), `…/translate-ui-test/TranslateViewModelVoiceTest.kt`, `…/androidTest/TranslatorVoiceTest.kt`
  - Hecho cuando: escrita antes y vista fallar, «corregirYTraducirRegistraLaFuenteVoz» (el segundo escenario de RF-006, que parte de la opción desactivada, con `FakeAnalyticsTracker` sustituido) pasa en el moto g84. `TranslateViewModelVoiceTest` pasa además con «con la opción desactivada el resultado queda en el campo y Traducir lo envía con fuente voz», «tras editar un texto dictado la fuente sigue siendo voz» y «la fuente vuelve a ser teclado tras Limpiar, tras traducir o con el campo vacío»

## Fase 14: El permiso en la app — explicación y respuesta (bloque 4)

Al cerrar: sin el permiso, «Dictar» muestra «Dictar con el micrófono» encima de la hoja, también con el flotante; «Ahora no» la cierra sin pedir nada; «Continuar» pide `RECORD_AUDIO` una sola vez; y la respuesta del sistema da la escucha, el aviso o la explicación otra vez. Las pruebas fijan el registro de resultados y la explicación posible con `VoiceTestSupport`, sin el diálogo del sistema (D-18).

- [x] **T90** Llevar al controlador la respuesta del sistema al permiso
  - Requisitos: RF-003, RF-022, D-05, A-10
  - Archivos: `…/translate-ui/TranslateContract.kt` (`MicrophonePermissionAnswered`), `…/translate-ui/TranslateViewModel.kt` (`MicrophonePermissionAnswered` llega a `permissionAnswered`), `…/translate-ui-test/TranslateViewModelVoiceTest.kt`
  - Hecho cuando: escrita antes y vista fallar porque la respuesta no llega al controlador, `TranslateViewModelVoiceTest` pasa además con «la respuesta del permiso llega al controlador» (nueva): una respuesta denegada con la explicación posible antes y no después, que la tabla de D-05 da por definitiva, hace que el siguiente `DictateClicked` abra el diálogo de la denegación definitiva y no la explicación. Quien manda la respuesta, la Route, llega en la T163

- [x] **T91** Pedir el permiso con «Continuar» una sola vez
  - Requisitos: RF-002, D-05, H-96
  - Archivos: `…/translate-ui/voice/DictationController.kt` (`confirmRationale()` emite `DictationOutcome.RequestPermission` una vez), `…/translate-ui/TranslateContract.kt` (`RationaleConfirmed`, `RationaleDismissed` y el efecto `RequestMicrophonePermission`), `…/translate-ui/TranslateViewModel.kt` (`RequestPermission` da el efecto `RequestMicrophonePermission`), `…/translate-ui/TranslateRoute.kt` (la rama del efecto, vacía hasta la T163), `…/translate-ui-test/voice/DictationControllerTest.kt`, `…/translate-ui-test/TranslateViewModelVoiceTest.kt`
  - Hecho cuando: `DictationControllerTest` pasa además con «Continuar emite pedir el permiso» y «dos Continuar seguidos piden el permiso una sola vez», y `TranslateViewModelVoiceTest` con «Continuar llega al controlador y emite el efecto de pedir el permiso» (nueva: sin permiso, `DictateClicked` y `RationaleConfirmed` dan un solo `RequestMicrophonePermission`, y `RationaleDismissed` cierra la explicación sin efecto); las de la T69 siguen pasando

- [x] **T92** Mostrar «Dictar con el micrófono» con «Continuar» y «Ahora no»
  - Requisitos: RF-002, RNF-003, D-05, D-07, D-11, D-18, H-78
  - Archivos: `…/translate-ui/voice/VoiceDialogs.kt` (nuevo: la explicación con `MakiConfirmDialog`, con su vista previa), `…/translate-ui/TranslateScreen.kt` (`VoiceDialogs` después de `ComposerSheet`), `…/translate-res/strings.xml` (los textos de la explicación de plan §5), `…/androidTest/TranslateScreenTest.kt`, `…/androidTest/TranslatorVoicePermissionTest.kt` (nueva)
  - Hecho cuando: escritas antes y vistas fallar porque no hay diálogo, pasan en el moto g84 «sinPermisoDictarMuestraLaExplicacionConContinuarYAhoraNo» (el primer escenario de RF-002: busca el diálogo por su título y compara su texto entero con el de RF-002; la escucha no empieza) y, en `TranslateScreenTest`, «conLaExplicacionAbiertaSeVeElDialogoDelMicrofono» (nueva). «Continuar» manda `RationaleConfirmed` y «Ahora no», `RationaleDismissed`; sus escenarios son la T163 y la T93

- [x] **T163** Lanzar la petición de `RECORD_AUDIO` desde la Route, con una sola petición en curso
  - Requisitos: RF-002, RF-022, D-05, D-18, H-25, H-47, H-56, H-96
  - Archivos: `feature/translate/presentation/build.gradle.kts` (`implementation(libs.androidx.activity.compose)`, H-47), `…/translate-ui/voice/MicrophoneRationale.kt` (nuevo: `LocalMicrophoneRationale`), `…/translate-ui/TranslateRoute.kt` (`rememberLauncherForActivityResult(RequestPermission())`), `…/androidTest/VoiceTestSupport.kt` (el `ActivityResultRegistry` falso, que contesta lo que pide la prueba y anota la petición, y `LocalMicrophoneRationale` con «antes» y «después», en un `CompositionLocalProvider` al volver a poner el contenido), `…/androidTest/TranslatorVoicePermissionTest.kt`
  - Hecho cuando: con `LocalMicrophoneRationale` ya declarado y la costura de `VoiceTestSupport` escrita, «continuarLanzaLaPeticionDelPermisoDeMicrofono» (el segundo escenario de RF-002: el registro falso anota `RECORD_AUDIO`) se ve fallar porque la Route no lanza nada, y después pasa en el moto g84. La Route sigue plan §5: con el efecto, si no hay una petición en curso (`rememberSaveable`), la marca, anota la explicación posible (de `LocalMicrophoneRationale` o, si es nula, de `shouldShowRequestPermissionRationale` de `LocalActivity`) y lanza; con una en curso, ignora el efecto. En la respuesta quita la marca, vuelve a leer la explicación y manda `MicrophonePermissionAnswered` (T90). `./gradlew :feature:translate:presentation:testDebugUnitTest lint detekt` y `./gradlew :app:compileMockDevDebugKotlin` terminan sin errores; `audit_modules.py` sin errores; `git diff --stat <base de la 006> -- gradle/libs.versions.toml` no muestra nada

- [x] **T94** Atender en la app la denegación, el diálogo cerrado sin responder y la concesión
  - Requisitos: RF-003, RF-022, D-05, A-10, H-24
  - Archivos: `…/androidTest/TranslatorVoicePermissionTest.kt`
  - Hecho cuando: pasan en el moto g84, con la explicación fijada por `VoiceTestSupport`, «denegarAvisaSinMicrofonoYConservaElBorrador» (los dos escenarios de RF-003: el aviso, la escucha que no empieza, el campo con «Hola» y, al volver a tocar «Dictar», otra vez la explicación), «cerrarElDialogoSinResponderLaPrimeraVezAvisaYVuelveAExplicar» y «concederEmpiezaLaEscuchaSinOtroToque» (el segundo escenario de RF-022: «Preparando…» sin otro toque). Son de caracterización de las T69, T90, T91, T162 y T163: su rojo se enseña quitando un momento la llamada del ViewModel a `permissionAnswered`

## Fase 15: El permiso en la app — denegación definitiva y ajustes del teléfono (bloque 4)

Al cerrar: la denegación definitiva muestra «Sin micrófono no se puede dictar» con «Abrir ajustes», que abre la ficha de Maki Simi y lo anuncia así, y «Cerrar»; tras abrir la ficha, el siguiente toque vuelve a explicar y a preguntar, y con el permiso concedido allí se dicta sin explicación. Existe la prueba manual con el diálogo real del sistema, fuera de la suite.

- [x] **T96** Mostrar «Sin micrófono no se puede dictar» ante la denegación definitiva
  - Requisitos: RF-016, D-05, D-07, H-78
  - Archivos: `…/translate-ui/voice/VoiceDialogs.kt` (el diálogo de la denegación definitiva, con su vista previa), `…/translate-ui/TranslateContract.kt` (`DeniedDialogDismissed`), `…/translate-ui/TranslateViewModel.kt`, `…/translate-res/strings.xml` (sus textos de plan §5), `…/androidTest/TranslatorVoicePermissionTest.kt`, `…/androidTest/TranslateScreenTest.kt`
  - Hecho cuando: escritas antes y vistas fallar, pasan en el moto g84 «unaSegundaDenegacionAbreElDialogoDeAjustesYElSiguienteToqueLoRepite» (la fila de Android 11 o más del escenario esquema de RF-016 y el escenario «tocar Dictar tras la denegación definitiva», con el texto entero de RF-016 y sin la explicación ni petición nueva) y «laDefinitivaDeAndroidOchoADiezAbreElDialogoDeAjustes» (la fila de Android 8 a 10: explicación antes verdadera y después falsa). «Cerrar» manda `DeniedDialogDismissed`, y en `TranslateScreenTest` pasa «conLaDenegacionDefinitivaSeVeElDialogoDeAjustes» (nueva)

- [x] **T97** Abrir la ficha de Maki Simi con «Abrir ajustes» y anunciar a dónde lleva
  - Requisitos: RF-016, RNF-003, D-06, H-76
  - Archivos: `…/translate-ui/voice/VoiceDialogs.kt` (`confirmClickLabel` con `translate_voice_denied_open_settings_action`), `…/translate-ui/TranslateContract.kt` (`OpenAppSettingsClicked`), `…/translate-ui/TranslateViewModel.kt`, `…/translate-res/strings.xml`, `…/androidTest/VoiceTestSupport.kt` (`FakeExternalAppLauncher` en las sustituciones), `…/androidTest/TranslatorVoicePermissionTest.kt`
  - Hecho cuando: escritas antes y vistas fallar, «abrirAjustesPideLaFichaDeLaApp» (el escenario «Abrir ajustes» de RF-016: `FakeExternalAppLauncher.requests` es `[AppSettings]` y el diálogo se cierra) y «abrirAjustesSeAnunciaComoAbrirLosAjustesDelTelefono» (la acción `OnClick` del botón lleva «abrir los ajustes del teléfono») pasan en el moto g84; con el lanzador contestando `NoApp`, el diálogo sigue abierto

- [x] **T98** Volver a preguntar tras abrir los ajustes, o dictar si se concedió allí
  - Requisitos: RF-016, RF-022, D-05, A-10, H-54
  - Archivos: `…/androidTest/TranslatorVoicePermissionTest.kt`
  - Hecho cuando: «trasAbrirAjustesElSiguienteToqueVuelveAPreguntar» (el escenario «volver de los ajustes sin conceder» de RF-016) y «conElPermisoConcedidoDespuesDeAjustesDictarEscuchaSinExplicacion» (el último escenario de RF-022) pasan en el moto g84. Las dos comprueban, al volver de los ajustes y antes de tocar nada, que `fake.requests` está vacío y no se ve «Preparando…»: no empieza nada solo (A-10). Son de caracterización de las T43, T70 y T97, y su rojo se enseña quitando un momento el `forgetPermanent()` de `OpenAppSettingsUseCase`

## Fase 16: Fallos del servicio, disponibilidad, motor sin listo y dictado recortado en la app (bloque 4)

Al cerrar: la app enseña el aviso de cada error del servicio con el borrador intacto, se queda con el parcial ante un final vacío, repite con `es` y avisa si tampoco lo admite, no muestra «Dictar» sin la bandera o sin servicio y lo oculta cuando el servicio desaparece, al tocar o al volver a primer plano, deja el resultado en la hoja si el motor no está listo, y avisa una vez de un dictado recortado sin traducirlo.

- [x] **T101** Avisar en la hoja de cada error del servicio con el borrador intacto
  - Requisitos: RF-008, A-13
  - Archivos: `…/androidTest/TranslatorVoiceTest.kt`
  - Hecho cuando: «cadaErrorDelServicioAvisaYDevuelveElBorrador» pasa en el moto g84 con las cuatro filas del escenario esquema de RF-008: con el parcial «buenos» visible, la red, el servidor que no responde, el ocupado tras estar listo y el error desconocido dan su aviso letra por letra, la escucha termina y el campo vuelve a «Hola». Es de caracterización de las T64 y T162, y su rojo se enseña haciendo un momento que la rama `Notice` del ViewModel no avise

- [x] **T102** Quedarse con el parcial ante un final vacío, y repetir con `es` en la app
  - Requisitos: RF-021, RF-025, D-19
  - Archivos: `…/androidTest/TranslatorVoiceTest.kt`
  - Hecho cuando: pasan en el moto g84 «unFinalVacioTrasUnParcialSeQuedaConElParcial» (el escenario de RF-025, que parte de la opción desactivada: «Hola buenos días» en el campo y sin «No te escuché bien»), «respaldoDeIdiomaPideEsYEscucha» y «sinEspanolAvisaTrasDosPeticiones» (los dos escenarios de RF-021: `fake.requests` con `es-PE` y `es`, «Escuchando…» o el aviso, y el campo con «Hola»). Son de caracterización de las T30, T38, T82 y T162: el rojo de la primera se enseña terminando un momento con `NothingHeard` aunque haya parcial, y el de las otras dos, quitando un momento el respaldo de `DictateUseCase`

- [x] **T104** Volver a comprobar la voz al volver a primer plano
  - Requisitos: RF-001, D-13, A-17
  - Archivos: `…/translate-ui/TranslateRoute.kt` (`LifecycleEventEffect(ON_START)` manda `ScreenStarted`), `…/androidTest/TranslatorVoiceTest.kt`
  - Hecho cuando: escrita antes y vista fallar, «alVolverAPrimerPlanoSinServicioDictarDesaparece» (el último escenario de RF-001: con el fake disponible, `ActivityScenario.moveToState(CREATED)`, el fake sin servicio y `moveToState(RESUMED)`) pasa en el moto g84

- [x] **T164** Comprobar que sin la bandera o sin servicio no hay «Dictar» en ningún sitio
  - Requisitos: RF-001, D-13, A-17
  - Archivos: `…/androidTest/TranslatorVoiceTest.kt`
  - Hecho cuando: «conLaBanderaApagadaNoHayDictarEnNingunSitio» y «sinServicioNoHayDictarEnNingunSitio» (los escenarios tercero y cuarto de RF-001) pasan en el moto g84, con `launchApp`, el puerto fijado disponible y `FakeAppConfigRepository` con la bandera apagada en la primera, y el puerto sin servicio en la segunda: ni el flotante ni el de la hoja, que se abre con el lápiz. Son de caracterización de las T61, T74 y T75, y su rojo se enseña mostrando un momento los dos «Dictar» sin mirar `voice.offered`

- [x] **T105** Dejar el resultado en la hoja si el motor aún se prepara
  - Requisitos: RF-018, D-18, A-09, H-65
  - Archivos: `…/androidTest/TranslatorVoiceTest.kt`
  - Hecho cuando: «conElMotorCargandoElResultadoQuedaEnLaHoja» (los dos escenarios de RF-018) pasa en el moto g84. Sigue el patrón de `CatalogEngineStatesTest`: `FakeSignAvatarGateway` sin listo y su `EngineAvailabilityMonitor` se cargan con `loadKoinModules` antes de lanzar la Activity, y `@After` vuelve a cargar `EngineBindings.engineModule` y `engineAvailabilityModule`. El campo contiene «hola buenos días» con «El avatar se está preparando», y al pasar el motor a listo no se envía nada: `FakeSignAvatarGateway` no recibe ninguna frase. Es de caracterización de la T86, y su rojo se enseña traduciendo un momento aunque el motor no esté listo

- [x] **T88** Avisar una vez del dictado recortado y no traducirlo solo
  - Requisitos: RF-023, D-08, A-08
  - Archivos: `…/translate-ui/TranslateViewModel.kt`, `…/translate-ui-test/TranslateViewModelVoiceTest.kt`, `…/androidTest/TranslatorVoiceTest.kt`
  - Hecho cuando: escrita antes y vista fallar, «unDictadoRecortadoAvisaUnaVezYNoSeTraduce» (el escenario de RF-023: máximo 300, 280 en el campo y 40 dictados) pasa en el moto g84. `TranslateViewModelVoiceTest` pasa además con «un dictado recortado avisa una vez y no se traduce solo», y con «los parciales que no caben se recortan sin aviso», de caracterización de la T63, cuyo rojo se enseña componiendo un momento el parcial sin el techo. El aviso es `Trimmed(limit)`, con el `translate_notice_trimmed` de la 002. Viene de la fase 13 desde la versión 2 de estas tareas

## Fase 17: Interrupciones y casos límite (bloque 4)

Al cerrar: cerrar la hoja, cambiar de sección o dejar la app en segundo plano cancelan la escucha con el borrador intacto; mientras se dicta, «Traducir» y «Limpiar» no actúan y no se pide la vista previa; tras la muerte del proceso vuelve el borrador de antes; y cambiar el modo oscuro no interrumpe la escucha.

- [x] **T107** Cancelar la escucha al cerrar la hoja o al dejar de estar en primer plano
  - Requisitos: RF-009, D-12, A-16, H-36
  - Archivos: `…/translate-ui/TranslateContract.kt` (`ScreenStopped`), `…/translate-ui/TranslateViewModel.kt` (`ComposerDismissed` y `ScreenStopped` cancelan), `…/translate-ui-test/TranslateViewModelVoiceTest.kt`, `…/androidTest/TranslatorVoiceTest.kt`
  - Hecho cuando: `TranslateViewModelVoiceTest` pasa además con «cerrar la hoja durante la escucha la cancela y conserva el borrador» y «ScreenStopped durante la escucha la cancela». Escrita antes y vista fallar, «cerrarLaHojaDuranteLaEscuchaLaCancela» pasa en el moto g84, con el tercer escenario de RF-009: la hoja se cierra deslizándola y se vuelve a abrir con el lápiz, la escucha terminó y el campo contiene «Hola». Es el único camino del usuario hacia otra sección (H-36)

- [x] **T108** Mandar `ScreenStopped` desde la Route al pasar a segundo plano y al salir de la composición
  - Requisitos: RF-009, D-12, A-16, H-60
  - Archivos: `…/translate-ui/TranslateRoute.kt` (`LifecycleEventEffect(ON_STOP)` y el `onDispose` de un `DisposableEffect`), `…/androidTest/TranslatorVoiceTest.kt`
  - Hecho cuando: escrita antes y vista fallar, «pasarASegundoPlanoDuranteLaEscuchaLaCancela» pasa en el moto g84, con el segundo escenario de RF-009: tras `ActivityScenario.moveToState(CREATED)` y la vuelta, la escucha terminó, el campo contiene «Hola» y se ve «Dictar». El `onDispose` también manda `ScreenStopped` (garantía de estructura). Nada del dictado va a `SavedStateHandle`: sus claves siguen siendo `field_text`, `composer_open` y `append_id`, más `field_dictated` (T87), y lo comprueba la prueba de la muerte del proceso de la T109

- [x] **T109** Dejar sin efecto «Traducir» y «Limpiar» durante la escucha, sin guardar nunca un parcial
  - Requisitos: RF-009, RF-019, D-08, A-16
  - Archivos: `…/translate-ui/TranslateContract.kt` (`canTranslate` y `canClear` ganan `&& !isDictating`), `…/translate-ui-test/TranslateViewModelVoiceTest.kt`
  - Hecho cuando: escrita antes y vista fallar, «durante la escucha Traducir y Limpiar están deshabilitados y no se pide la vista previa» pasa. `TranslateViewModelVoiceTest` pasa además con «tras la muerte del proceso durante la escucha el borrador es el de antes de dictar» (un `SavedStateHandle` con lo que quedó guardado), de caracterización de la T82: su rojo se enseña guardando un momento el parcial en `field_text`

- [x] **T110** Seguir escuchando al cambiar el modo oscuro
  - Requisitos: RF-009, D-12, D-18, H-27
  - Archivos: `…/androidTest/TranslatorVoiceTest.kt`
  - Hecho cuando: «cambiarElModoOscuroDuranteLaEscuchaNoLaInterrumpe» pasa en el moto g84. Simula el cambio con `UiModeManager.setApplicationNightMode(MODE_NIGHT_YES)`, como `UiModeTest`, con `assumeTrue` de la API 31 y su motivo, y `resetSettings()` lo devuelve a `MODE_NIGHT_AUTO` en `@After`. Es de caracterización: `MainActivity` no se recrea por `uiMode`, y el rojo se enseña quitando un momento `uiMode` de sus `configChanges`

## Fase 18: Accesibilidad de la escucha (bloque 4)

Al cerrar: los botones del dictado tienen su nombre y el estado se lee «Dictado en curso» al preparar y al escuchar. Mientras se dicta, el campo no se lee, la franja calla y los avisos del traductor esperan. Al terminar se anuncia una vez «Dictado terminado», o solo el aviso. Y la Route sabe si TalkBack está activo.

- [x] **T112** Nombrar los botones del dictado y leer el estado igual al preparar y al escuchar
  - Requisitos: RNF-003, D-11, A-25, H-30, H-92
  - Archivos: `…/translate-ui/voice/DictationBar.kt` (`Modifier.semantics { contentDescription = … }` con «Terminar dictado» y «Cancelar dictado», y `clearAndSetSemantics` con «Dictado en curso» sobre el indicador), `…/translate-res/strings.xml` (`translate_dictation_finish_description`, `translate_dictation_cancel_description` y `translate_dictation_status_description`), `…/androidTest/TranslatorVoiceTest.kt`
  - Hecho cuando: escritas antes y vistas fallar, pasan en el moto g84 «losBotonesDelDictadoTienenSuNombre» («Dictar» en el flotante y en la hoja, «Terminar dictado» y «Cancelar dictado», con zonas táctiles de al menos 48 dp) y «elEstadoSeLeeIgualAlPrepararYAlEscuchar»

- [x] **T113** Callar la franja y el campo mientras se dicta (enmienda de 002 RNF-002)
  - Requisitos: RNF-003, D-11, A-15, H-75
  - Archivos: `…/translate-ui/components/PhraseStrip.kt` (`announce: Boolean = true`), `…/translate-ui/TranslateScreen.kt` (`announce = !isDictating`), `…/translate-ui/components/TranslateInput.kt` (`hideFromAccessibility()` mientras se dicta), `…/androidTest/TranslatorVoiceTest.kt`, `specs/002-traductor/spec.md` (RNF-002, con el texto de plan §12.10)
  - Hecho cuando: escrita antes y vista fallar, «mientrasEscuchaLaFranjaNoEsRegionVivaYElCampoNoSeLee» pasa en el moto g84, y al terminar la región viva `CURRENT_WORD` vuelve. Las clases que prueban la franja y su región viva desde la 002, `TranslateScreenTest`, `TranslatorFlowTest`, `TranslatorControlsTest` y `TranslatorRestoreTest`, siguen pasando en el moto g84 sin cambiar ninguna aserción. 002 RNF-002 dice «salvo mientras se dicta (spec 006, RNF-003)» y viaja en el mismo commit que el código (P10)

- [x] **T114** Retener los avisos del traductor hasta terminar el dictado
  - Requisitos: RNF-003, D-11, A-25, H-70
  - Archivos: `…/translate-ui/TranslateViewModel.kt` (`notify` retiene el último aviso mientras se dicta, y la recogida de `state` lo emite al volver a `Idle`), `…/translate-ui-test/TranslateViewModelVoiceTest.kt`
  - Hecho cuando: `TranslateViewModelVoiceTest` pasa además con «un aviso del motor durante la escucha no se muestra hasta terminar»: con `FakeSignAvatarGateway` dando un fallo de la frase que suena durante la escucha, no sale ningún `ShowNotice` hasta `Idle`, y entonces uno, antes del resultado del dictado

- [x] **T115** Pedir el anuncio de «Dictado terminado» una vez, o solo el aviso, desde el ViewModel
  - Requisitos: RNF-003, RF-007, RF-008, RF-023, D-11, H-33
  - Archivos: `…/translate-ui/TranslateContract.kt` (el efecto `AnnounceDictationFinished`), `…/translate-ui/TranslateViewModel.kt`, `…/translate-ui/TranslateRoute.kt` (la rama del efecto, vacía hasta la T165), `…/translate-ui-test/TranslateViewModelVoiceTest.kt`
  - Hecho cuando: escritas antes y vistas fallar, `TranslateViewModelVoiceTest` pasa además con «un resultado sin recortar anuncia Dictado terminado una vez» (nueva), «un dictado recortado anuncia solo el aviso del recorte» y «un dictado que termina con un aviso no anuncia Dictado terminado» (nueva: con «No te escuché bien» o con un fallo del servicio sale solo su aviso y ningún `AnnounceDictationFinished`)

- [x] **T165** Anunciar «Dictado terminado» con el anunciador de la pantalla
  - Requisitos: RNF-003, D-11, H-33, H-53
  - Archivos: `…/translate-ui/TranslateRoute.kt` («Dictado terminado» durante 2 s con el efecto), `…/translate-ui/TranslateScreen.kt` (`MakiAnnouncer` en la pantalla, no en la hoja), `…/translate-ui/TranslateTestTags.kt` (`DICTATION_ANNOUNCER`), `…/translate-res/strings.xml` (`translate_dictation_finished`), `…/androidTest/TranslatorVoiceTest.kt`
  - Hecho cuando: escrita antes y vista fallar, «alTerminarSeAnunciaDictadoTerminadoUnaVez» pasa en el moto g84: tras un resultado, el nodo `DICTATION_ANNOUNCER` lleva «Dictado terminado» como región viva educada y, pasados los 2 s, ya no anuncia nada

- [x] **T116** Saber en la Route si TalkBack está activo
  - Requisitos: RNF-003, RF-006, D-11, A-24, H-53
  - Archivos: `…/translate-ui/TranslateRoute.kt` (`AccessibilityManager.isTouchExplorationEnabled` y su oyente, que se quita en `onDispose`), `…/translate-ui/TranslateContract.kt` (`ScreenReaderChanged`), `…/translate-ui/TranslateViewModel.kt`, `…/translate-ui-test/TranslateViewModelVoiceTest.kt`
  - Hecho cuando: `TranslateViewModelVoiceTest` pasa además con «con TalkBack activo la escucha se pide tras la espera y el resultado no se traduce solo» (nueva: `ScreenReaderChanged(true)` llega al controlador). La Route manda `ScreenReaderChanged` al empezar y en cada cambio; es una garantía de estructura, que comprueba con TalkBack de verdad la T129

## Fase 19: Ajustes — la tarjeta «Voz» (bloque 4)

Al cerrar: con la voz disponible, Ajustes muestra entre «Avatar» y «Privacidad» la tarjeta «Voz» con «Traducir al terminar de dictar», activada mientras no se cambie. La opción se guarda, se registra solo si se guardó y avisa si no se pudo guardar. La tarjeta se lee entera con letra grande y con TalkBack, desaparece al volver a Ajustes sin servicio, y 005 RF-019 y su escenario dicen el orden con «Voz».

- [x] **T118** Esperar a saber si se ofrece la voz antes de enseñar las opciones de Ajustes
  - Requisitos: RF-012, D-15, H-83
  - Archivos: `…/settings-ui/settings/SettingsContract.kt` (`Loaded.voiceAutoTranslate: Boolean?`), `…/settings-ui/settings/SettingsViewModel.kt`, `…/settings-ui-test/settings/SettingsViewModelTest.kt`
  - Hecho cuando: `./gradlew :feature:settings:presentation:testDebugUnitTest --tests "*SettingsViewModelTest*"` pasa además con «hasta saber si se ofrece la voz sigue cargando y la opción llega con las demás» y «con la voz ofrecida el estado lleva la opción guardada» (sin voz, la opción es nula); las de la 005 que construyen `Loaded` ganan el campo nulo sin cambiar lo que comprueban. `./gradlew :app:testMockDevDebugUnitTest --tests "*ConsentChainTest*"` pasa sin cambiar ninguna aserción, porque su `CheckVoiceInputUseCase` sobre los fakes (T48) contesta y Ajustes deja de cargar

- [x] **T119** Volver a comprobar la voz al volver a Ajustes
  - Requisitos: RF-012, D-13, D-15, A-17
  - Archivos: `…/settings-ui/settings/SettingsContract.kt` (`ScreenStarted`), `…/settings-ui/settings/SettingsViewModel.kt`, `…/settings-ui/settings/AppSettingsRoute.kt` (`LifecycleEventEffect(ON_START)` manda `ScreenStarted`), `…/settings-ui-test/settings/SettingsViewModelTest.kt`
  - Hecho cuando: `SettingsViewModelTest` pasa además con «al volver a Ajustes vuelve a comprobar si se ofrece la voz» (la opción pasa a nula en su sitio, sin volver a `Loading`); la Route manda `ScreenStarted` en `ON_START`, y lo comprueba en la app, con la tarjeta ya compuesta, la T166

- [x] **T120** Conmutar «Traducir al terminar de dictar» contra lo guardado y avisar si no se guarda
  - Requisitos: RF-013, RF-014, D-15, H-21
  - Archivos: `…/settings-ui/settings/SettingsContract.kt` (`VoiceAutoTranslateToggled`), `…/settings-ui/settings/SettingsViewModel.kt` (en el `Mutex`, como el consentimiento), `…/settings-ui-test/settings/SettingsViewModelTest.kt`
  - Hecho cuando: `SettingsViewModelTest` pasa además con «conmutar la opción la desactiva cuando se guarda», «dos conmutaciones seguidas desactivan y activan», «una escritura fallida de la opción la deja como estaba y avisa una vez» (el `SaveFailed` de la 005) y «mientras no llegan la primera lectura y la primera comprobación de la voz sigue cargando y su intent no guarda nada» (también con la opción nula)

- [x] **T121** Mostrar la tarjeta «Voz» entre «Avatar» y «Privacidad» (enmienda de 005 RF-019)
  - Requisitos: RF-012, RF-013, D-15, A-05, H-77, H-78
  - Archivos: `…/settings-ui/settings/components/VoiceCard.kt` (nuevo: `MakiCard(corner = MakiHeroCorner.BottomStart)` con «Voz» y `MakiSwitchRow` con su texto de apoyo, con su vista previa `@MakiPreviews`), `…/settings-ui/settings/AppSettingsScreen.kt` (en el sitio del KDoc, solo con la opción no nula), `…/settings-ui/SettingsTestTags.kt` (`VOICE` y `VOICE_AUTO_TRANSLATE`), `…/settings-res/strings.xml` (`settings_voice`, `settings_voice_auto_translate` y `settings_voice_auto_translate_support`), `…/androidTest/SettingsTest.kt` (los casos de «Voz» pasan a `launchApp` el puerto disponible; los demás siguen con el que `launchApp` pone por defecto, sin servicio), `specs/005-ajustes-y-acerca-de/spec.md` (RF-019 y su primer escenario, con el texto de plan §12.10)
  - Hecho cuando: escritas antes y vistas fallar, pasan en el moto g84 «laTarjetaVozVaEntreAvatarYPrivacidadConLaOpcionActivada» (el primer escenario de RF-012, con el texto de apoyo entero) y «sinVozNoHayTarjetaVozYElOrdenEsElDeLa005» (el segundo). Las demás de `SettingsTest` y las clases de la 005 que pasan por Ajustes (`SettingsNavigationTest`, `AboutTest`, `LegalDocumentTest` y `LicensesTest`) pasan en el moto g84 sin cambiar ninguna aserción, con el puerto sin servicio que pone `launchApp` (T57). 005 RF-019 y su escenario dicen el orden con «Voz» y viajan en el mismo commit que el código (P10); `MainActivityMockTest` lo comprueba en la T123

- [x] **T122** Guardar la opción desde la tarjeta, anunciarla y avisar si no se guarda
  - Requisitos: RF-012, RF-013, RF-014, RNF-003, D-15, H-28, H-77
  - Archivos: `…/androidTest/SettingsTest.kt`
  - Hecho cuando: pasan en el moto g84 «elInterruptorDeLaVozSeAnunciaConSuNombreSuTextoDeApoyoYSuEstado» (un nodo fusionado con los dos textos, `Role.Switch` y `ToggleableState`), «desactivarLaOpcionSeGuardaTrasReiniciar» (el escenario de RF-013, con `FakeAnalyticsTracker` sustituido en `launchApp`: tras reiniciar, el interruptor sigue desactivado y se registró `setting_changed` con `setting` `voice_auto_translate` y `setting_value` `off`; `resetSettings()` la vuelve a activar antes y después) y «siNoSePuedeGuardarLaOpcionSigueActivadaYSeAvisa» (el escenario de RF-014, con `FakeUserPreferencesRepository` y `failWrites`). Son de caracterización de las T120 y T121, y su rojo se enseña quitando un momento la llamada del interruptor a `onToggle`

- [x] **T166** Comprobar que la tarjeta «Voz» desaparece al volver a Ajustes sin servicio
  - Requisitos: RF-012, D-13, D-15, A-17
  - Archivos: `…/androidTest/SettingsTest.kt`
  - Hecho cuando: «alVolverAAjustesSinServicioLaTarjetaVozDesaparece» (nueva) pasa en el moto g84: con el puerto disponible y Ajustes abierto con la tarjeta «Voz», `ActivityScenario.moveToState(CREATED)`, el fake sin servicio y `moveToState(RESUMED)`; «Voz» ya no se ve, «Avatar» y «Privacidad» siguen en su orden y la pantalla no vuelve a cargar (A-05, A-17). Es de caracterización de las T119 y T121, y su rojo se enseña quitando un momento el `LifecycleEventEffect(ON_START)` de `AppSettingsRoute`

## Fase 20: Letra grande, tiempos y TalkBack (cierre del bloque 4)

Al cerrar: la hoja durante la escucha y los dos diálogos se leen enteros con la letra del sistema al 200 %; «Preparando…» y los parciales llegan a tiempo en el moto g84; la espera de TalkBack y el anuncio final están comprobados con TalkBack; y todo el bloque está en verde en los cuatro dispositivos.

- [x] **T127** Medir que «Preparando…» se ve en menos de 100 ms desde el toque
  - Requisitos: RNF-002, D-18, H-57, H-97
  - Archivos: `…/androidTest/CatalogTestSupport.kt` (`millisBetweenNodes` sondea también las raíces de Compose de las demás ventanas, con `WindowInspector.getGlobalWindowViews()` desde la API 29, y `millisUntilNode(start, until)` parte de una marca de `SystemClock.elapsedRealtime()` tomada en el hilo principal), `…/androidTest/TranslatorVoiceTest.kt`, `specs/006-entrada-por-voz/evidencia.md`
  - Hecho cuando: «preparandoSeVeEnMenosDe100MsDesdeElToque» pasa en el moto g84: el toque se despacha a la vista raíz de la ventana de la hoja, en el centro de su «Dictar», en el mismo `Runnable` que toma la marca; tras un dictado de calentamiento, la mediana de cinco medidas queda por debajo de 100 ms. Cada dictado, también el de calentamiento, termina con «Cancelar», así que la hoja sigue abierta con su «Dictar» y nada se traduce. En los emuladores la prueba se ejecuta y mide igual, pero sin la aserción de la cota: solo la comprueba si `Build.MODEL` es `moto g84 5G`, y en los demás deja las medidas en el informe. `CatalogFlowTest` sigue pasando en el moto g84 con `millisBetweenNodes` ampliado, y las cinco medidas quedan en `evidencia.md`. Es de caracterización de la T63, y su rojo se enseña con una espera de 150 ms antes de pasar a `Preparing`

- [x] **T128** Medir que cada parcial se ve en menos de 300 ms
  - Requisitos: RNF-002, RF-004, H-57, H-97
  - Archivos: `…/androidTest/TranslatorVoiceTest.kt`, `specs/006-entrada-por-voz/evidencia.md`
  - Hecho cuando: «cadaParcialSeVeEnMenosDe300MsEnLaMediana» pasa en el moto g84: cada medida empieza en la marca del `Runnable` que llama a `fake.emit` y termina en el primer sondeo que ve el texto en el campo; tras un parcial de calentamiento, la mediana de cinco queda por debajo de 300 ms, y el dictado termina con «Cancelar». En los emuladores se ejecuta y mide igual, sin la aserción de la cota, como la T127, y las cinco medidas del moto g84 quedan en `evidencia.md`. Es de caracterización de la T83, y su rojo se enseña con una espera de 350 ms antes de publicar cada parcial

## Fase 21: Política de privacidad y documentos (bloque 5)

Al cerrar: la copia de la política tiene sus dos fechas nuevas y dice qué pasa con lo dictado, los dictados y la opción, con la referencia de las pruebas del teléfono regenerada; la explicación de la analítica nombra los dictados; y la arquitectura, el sistema de diseño, Firebase y AGENTS.md describen lo que dejó la 006.

- [x] **T131** Poner fecha nueva a la política y decir qué pasa con lo dictado (apartados 3 y 4)
  - Requisitos: RNF-004, D-16, A-07, A-21, H-20, H-81, P8
  - Archivos: `…/settings-res/legal_privacy_policy.xml` (`legal_policy_date`, `legal_policy_date_label` y los apartados 3 y 4), `app/src/androidTest/assets/legal/privacy_policy.txt` (lo reescribe el script), `…/androidTest/LegalDocumentTest.kt`
  - Hecho cuando: las dos fechas son la del día en que se escribe este texto, la misma en las dos; si la T132 cae otro día, las vuelve a poner. El apartado 3 lleva el texto de A-21, y el 4 añade «Maki Simi no graba ni guarda el audio y no se lo pide al servicio» y que el proveedor puede guardarlo según la configuración de la cuenta. Escrita antes y vista fallar, «laPoliticaMuestraLaFechaNuevaYLoQuePasaConLoDictado» pasa en el moto g84, sin red. `python scripts/export_privacy_policy.py` reescribe la referencia y termina con 0 o, como en la 005, con 2 solo por el correo marcador de prod; después, «losTextosLegalesSonIgualesASusReferencias» pasa en el moto g84. `python -m unittest discover -s tools/tests -p "test_export_privacy_policy.py"` pasa con «test_la_referencia_de_las_pruebas_del_telefono_esta_al_dia», y `python tools/check_licenses.py` termina con 0 (la regla de «test_la_fecha_legible_distinta_de_la_iso_termina_con_1»). `git status --short docs/privacidad` no muestra nada

- [x] **T132** Contar los dictados y la opción, y contrastar los permisos con el manifiesto (apartados 6, 9 y 10)
  - Requisitos: RNF-004, RNF-001, D-16, A-07
  - Archivos: `…/settings-res/legal_privacy_policy.xml` (apartados 6, 9 y 10, y las dos fechas si hace falta), `app/src/androidTest/assets/legal/privacy_policy.txt`, `…/androidTest/LegalDocumentTest.kt`, `specs/006-entrada-por-voz/evidencia.md`
  - Hecho cuando: el apartado 6 dice «los dictados: cuánto duraron, en tramos, y cómo terminaron, nunca lo dicho»; el 9 nombra «Traducir al terminar de dictar» entre los ajustes guardados; y el 10 coincide con lo que da, tras `./gradlew :app:processMockDevReleaseMainManifest`, `grep -nE "uses-permission|uses-feature|<queries>" app/build/intermediates/merged_manifest/mockDevRelease/processMockDevReleaseMainManifest/AndroidManifest.xml`, con la salida en `evidencia.md`. Escrita antes y vista fallar, «laPoliticaCuentaLosDictadosYLaOpcionDeLaVoz» (nueva) pasa en el moto g84. Es la última tarea que cambia la política, así que `legal_policy_date` y `legal_policy_date_label` quedan con el día en que se deja este texto final, la misma fecha en las dos (D-16, A-07), y «laPoliticaMuestraLaFechaNuevaYLoQuePasaConLoDictado» sigue pasando con ella. Tras volver a ejecutar `python scripts/export_privacy_policy.py`, siguen pasando «losTextosLegalesSonIgualesASusReferencias», «test_la_referencia_de_las_pruebas_del_telefono_esta_al_dia» y `python tools/check_licenses.py`, que termina con 0

- [x] **T133** [P] Nombrar los dictados en la explicación de la analítica (enmienda de 005 A-15)
  - Requisitos: RNF-004, A-07, A-22
  - Archivos: `…/settings-res/strings.xml` (`settings_analytics_explanation`), `…/androidTest/SettingsTest.kt`, `specs/005-ajustes-y-acerca-de/spec.md` (A-15, con el texto de plan §12.10)
  - Hecho cuando: con la aserción escrita antes y vista fallar, «privacidadMuestraLaExplicacionYElEnlaceAbreLaPoliticaEnLaApp» (de la 005) espera «(traducciones, señas reproducidas, búsquedas, dictados y ajustes)» y pasa en el moto g84; 005 A-15 dice lo mismo y viaja en el mismo commit que el código (P10); 005 RF-003 no cambia (A-22)

- [x] **T134** [P] Documentar en Firebase el evento, el ajuste, el permiso y las respuestas del formulario de seguridad de los datos
  - Requisitos: RNF-001, RNF-004, RF-011, RF-013, D-14, D-16, A-07, A-21, H-42, H-81
  - Archivos: `docs/firebase.md`
  - Hecho cuando: la tabla de Analytics gana `voice_input_finished`, con `duration_range` (`lt_5s`, `5_15s` y `gt_15s`) y `result` (los nueve valores), y `setting_changed` con `voice_auto_translate` y `on` u `off`; `translation_requested` dice que `source` puede ser `voice`. «Permisos esperados en el manifiesto fusionado» lista `RECORD_AUDIO`, el micrófono con `required="false"` y la consulta de `android.speech.RecognitionService`. La lista de publicación lleva las respuestas del formulario de seguridad de los datos: el audio no lo recoge ni lo transmite la app, sino el servicio del sistema; el texto no sale del teléfono; `voice_input_finished` entra en las interacciones con la app; y ni `RECORD_AUDIO` ni la consulta piden el formulario de declaración de permisos de Play Console. La primera y la última se contrastan con la ayuda vigente de Play Console, y el mensaje del commit cita las páginas consultadas (H-42, H-81)

- [x] **T135** [P] Documentar la arquitectura de la voz y los comandos nuevos
  - Requisitos: RNF-001, RF-016, D-02, D-05, D-15, D-17, D-18, H-82, H-93
  - Archivos: `docs/arquitectura.md`, `AGENTS.md`
  - Hecho cuando: `docs/arquitectura.md` describe `:core:speech` con el puerto y `speechModule`, `DictationUseCases`, `DictationController`, `MicrophoneDenialMemory` (el primer `single` con estado de un dominio, que dura lo que el proceso, H-82) y la tarjeta «Voz» en Ajustes. `AGENTS.md` gana en «Comandos» `./gradlew :core:speech:connectedDebugAndroidTest`, cómo se lanzan `SpeechExplorationTest` y `VoicePermissionManualTest` (esta, con la instalación y `adb shell am instrument` de la T99) y cómo se devuelve el permiso de micrófono a su estado inicial, marcas incluidas (H-93); y en «Límites», `android.speech` solo en `core/speech/` y ni `AudioRecord` ni `MediaRecorder` en ningún sitio. `AGENTS.md` sigue por debajo de 150 líneas y `validate.py` no da avisos nuevos

- [x] **T136** [P] Documentar los componentes nuevos y la tarjeta «Voz» en el sistema de diseño
  - Requisitos: RNF-003, RF-001, RF-012, D-07, D-10, D-11, D-15, P5
  - Archivos: `docs/diseno.md`
  - Hecho cuando: `docs/diseno.md` describe el icono `mic`, el «Dictar» flotante encima del lápiz, la sobrecarga del campo con `readOnly` y `showKeyboardOnFocus`, `MakiListeningIndicator` con `MakiMotion.pulse`, `MakiAnnouncer`, la etiqueta `confirmClickLabel` de `MakiConfirmDialog` y la esquina `BottomStart` de la tarjeta «Voz» en la tabla de las tarjetas de Ajustes; `validate.py --feature 006` sin errores

- [x] **T137** Cerrar la fase con la suite en verde
  - Requisitos: RNF-001, RNF-003, RNF-004, D-16, D-17
  - Archivos: —
  - Hecho cuando: `./gradlew test lint detekt` termina sin errores; `python -m unittest discover -s tools/tests`, `python tools/check_licenses.py` y las demás comprobaciones de `tools/` terminan con 0; `LegalDocumentTest` y `SettingsTest` pasan en el moto g84; `git diff --stat <base de la fase>..HEAD -- . ':!specs/006-entrada-por-voz'` solo muestra `docs/`, `AGENTS.md`, `legal_privacy_policy.xml`, el `strings.xml` de Ajustes, `privacy_policy.txt`, `LegalDocumentTest.kt`, `SettingsTest.kt` y la spec de la 005; `validate.py --feature 006` sin errores; la implementación se detiene con la evidencia de la fase hasta el visto bueno

## Fase 26: Exploración y comprobaciones en dispositivo pendientes

> **Cierre por decisión de David (2026-10-23):** a la pregunta sobre las suites en los emuladores contestó «Cerrar todos». Las partes que piden `maki_x86_64_55in`, `maki_x86_64_api26`, `maki_x86_64_api36` o el S24 quedan cerradas sin esa evidencia, como 004 T81 y T82; la evidencia en dispositivo es la del moto g84 (suite instrumentada en verde, 441 pruebas, y la sesión con David de `evidencia.md`). Con ella se marcan T17 (moto g84 y `maki_x86_64_55in` listados), T56, T62, T76, T78, T81, T89, T93, T95, T99 (parte del moto g84 hecha), T100, T103, T106, T111, T117, T123, T124, T125, T126, T130, T149 y T150. La T26 se marca porque su exploración está en D-03 y `:core:datastore` pasa en el checkout principal tras unir 7fe9733 y 3b4a643. La ejecución parcial en `maki_x86_64_55in`, detenida, dio 242 pruebas con 5 fallos solo de emulador, sin corregir por esa decisión.

> Movidas aquí el 2026-10-23 a petición de David, para cerrar primero el código: son las tareas que necesitan a una persona hablando al teléfono (las medidas del servicio real de la exploración de las fases 3 y 4), la certificación en dispositivo (fases 22 a 25) o los emuladores (`maki_x86_64_api36`, `maki_x86_64_55in` y `maki_x86_64_api26`), que no se ejecutaron. Conservan su id y su texto. Las fases 3, 4, 22, 23, 24 y 25 quedaron vacías y se quitaron sus encabezados; su texto de introducción va abajo, delante de sus tareas. Hasta la T26, el dominio usa los valores provisionales del plan: 5 s hasta listo, 5 s de gracia tras «Terminar» o los 30 s y 300 ms antes de recrear el reconocedor. El código y las pruebas de todas ellas están en git y la suite JVM y la instrumentada en el moto g84 terminan en verde; lo que falta es la medida, la persona o el dispositivo.

**De la antigua fase 3: Exploración del servicio real — servicios, listo, terminar e idioma (bloque 1)**

La exploración sigue el guion de D-03 en el moto g84 con la app de prueba de `:core:speech` y alguien que hable (David, o quien él diga; `evidencia.md` apunta quién). `SpeechExplorationTest` se salta con `assumeTrue` y su motivo salvo con `speechExploration=true`, así que la suite no cambia. Cada método se lanza con «la exploración de `<método>`»: `ANDROID_SERIAL=ZT322JPN6C ./gradlew :core:speech:connectedDebugAndroidTest -Pandroid.testInstrumentationRunnerArguments.class=com.makisimi.core.speech.SpeechExplorationTest#<método> -Pandroid.testInstrumentationRunnerArguments.speechExploration=true`. Las reglas de la prueba:

- concede el micrófono al paquete de prueba con `uiAutomation.grantRuntimePermission`, nunca a la app instalada;
- mantiene reanudada `ExplorationActivity` y crea la escucha desde su hilo principal;
- escribe en logcat, con la etiqueta `MakiExploration`, solo tiempos en milisegundos, códigos y, en el paso 13, nombres de claves y longitudes; nunca el texto reconocido (P8).

Cada tarea anota antes los ajustes del teléfono que toca (modo avión, apps desactivadas, `voice_recognition_service`, TalkBack, permisos del servicio) y los restaura después, y `evidencia.md` recoge el extracto de logcat de cada paso. Al cerrar la fase 4, lo encontrado está en D-03 y §9 del plan, y lo que contradiga A-11, A-12, A-13 o RF-025 está resuelto antes de la fase 5 (regla de D-03).

- [x] **T17** Listar los servicios de reconocimiento de cada dispositivo
  - Requisitos: RF-001, RF-012, RF-016, RF-026, D-18, H-59
  - Archivos: `specs/006-entrada-por-voz/evidencia.md` (sección «Exploración del bloque 1»), `specs/006-entrada-por-voz/plan.md` (§9, «Servicios de cada dispositivo»)
  - Hecho cuando: `evidencia.md` y §9 recogen, para el moto g84 y para `maki_x86_64_api36`, `maki_x86_64_55in` y `maki_x86_64_api26`, arrancados de uno en uno, la salida de `adb shell cmd package query-services -a android.speech.RecognitionService` (o la de `adb shell dumpsys package` filtrada por `RecognitionService` donde ese comando no exista) y la de `adb shell settings get secure voice_recognition_service`. §9 nombra el dispositivo sin servicio, o dice que todos lo tienen y que el caso negativo de RF-001 y RF-012 solo lo prueba el puerto falso. También dice si algún Android 8 a 10 trae servicio, para RF-016 y para el idioma (§8)

- [x] **T18** Crear la exploración fuera de la suite y comprobar que el servicio avisa de listo
  - Requisitos: RF-019, RF-022, D-03, D-18, H-89, H-90, P8
  - Archivos: `core/speech/src/androidTest/AndroidManifest.xml` (nuevo: `ExplorationActivity`), `…/speech-androidTest/ExplorationActivity.kt` (nuevo: `android.app.Activity` con un `EditText` y un botón creados en código), `…/speech-androidTest/SpeechExplorationTest.kt` (nuevo, con `listoSinErrorNueve` (nuevo)), `specs/006-entrada-por-voz/evidencia.md`
  - Hecho cuando: la suite del adaptador en el moto g84 termina en verde con `SpeechExplorationTest` saltada y su motivo en el informe. `evidencia.md` recoge el paso 1: el paquete de `adb shell settings get secure voice_recognition_service` y su versión, con `adb shell dumpsys package <paquete> | grep versionName`. Recoge también el paso 2, con la exploración de `listoSinErrorNueve`: en tres intentos, `onReadyForSpeech` llega sin el error 9 con la Activity en primer plano; un 9 queda anotado para contrastarlo en el paso 11 (T157). Tras dictar «prueba de exploración», el `EditText` muestra el texto y `adb logcat -d -s MakiExploration | grep -c "exploración"` da 0

- [x] **T19** Medir el tiempo hasta listo y el final tras «Terminar» y tras los 30 s
  - Requisitos: RF-019, RF-020, RF-024, D-02, D-03, A-11, H-22
  - Archivos: `…/speech-androidTest/SpeechExplorationTest.kt` (`tiempoHastaListo` y `terminarAlcanzaElReconocedor`, nuevos), `specs/006-entrada-por-voz/evidencia.md`
  - Hecho cuando: `evidencia.md` recoge los pasos 3 y 4. Con la exploración de `tiempoHastaListo`: cinco tiempos hasta listo en caliente y tres en frío (dos tras `adb shell am force-stop <paquete del servicio>` y uno tras reiniciar el teléfono), y el mayor frente a los 5 s del plazo de listo. Con la de `terminarAlcanzaElReconocedor`, que recoge `SystemSpeechRecognitionGateway.listen` y llama a `finishListening()` mientras alguien habla: cinco intentos con «Terminar» antes de 5 s y uno a los 30 s, cada uno con el tiempo hasta el `Final`. Es el paso obligatorio de D-03: si alguno no llega en menos de 1 s, la tarea lo anota y la T26 lo resuelve antes de la fase 5

- [x] **T20** Anotar los códigos en modo avión, el idioma suelto y el orden del rechazo
  - Requisitos: RF-008, RF-010, RF-021, D-03, D-19, A-12, A-13, H-51
  - Archivos: `…/speech-androidTest/SpeechExplorationTest.kt` (`codigosEnModoAvion` e `idiomaSueltoYNoAdmitido`, nuevos), `specs/006-entrada-por-voz/evidencia.md`
  - Hecho cuando: `evidencia.md` recoge los pasos 5 a 7. Con el modo avión (`adb shell cmd connectivity airplane-mode enable`, y `disable` al terminar, comprobado con `adb shell settings get global airplane_mode_on`) y la exploración de `codigosEnModoAvion`, los códigos y su orden con `es-PE` y con `es`. Con la de `idiomaSueltoYNoAdmitido`, si el servicio acepta `es`, qué contesta con `tlh` y en qué orden llegan `onReadyForSpeech` y el rechazo. Cada código lleva la categoría que le da `SpeechErrorCodes` y si contradice A-12 o A-13 (un 13 en modo avión, por ejemplo)

- [x] **T21** Cerrar la primera parte de la exploración
  - Cierre (2026-10-23): hecha en el moto g84 (evidencia.md, «Fase 26 en el moto g84 sin persona»): la suite del adaptador termina en verde (32 pruebas, 0 fallos, las 15 de `SpeechExplorationTest` saltadas con su motivo); el modo avión está desactivado. Los extractos de logcat en bruto de la exploración se perdieron (el búfer del teléfono se reescribió); `evidencia.md` enlaza el resumen de cada paso («Exploración en el moto g84»).
  - Requisitos: RF-019, RF-020, RF-021, D-03, A-11, A-12
  - Archivos: `specs/006-entrada-por-voz/evidencia.md`
  - Hecho cuando: `evidencia.md` enlaza el extracto de cada paso de las T17 a T20 y su resumen; el modo avión está desactivado; con `SpeechExplorationTest.kt` en el commit de la fase, `git status --short` no muestra nada fuera de `specs/006-entrada-por-voz/`; la suite del adaptador en el moto g84 termina en verde con la exploración saltada; `validate.py --feature 006` sin errores; la implementación se detiene con la evidencia de la fase hasta el visto bueno

**De la antigua fase 4: Exploración — errores, otros usos del micrófono, TalkBack y servicio desactivado (cierre del bloque 1)**

Con las reglas de la fase 3. Al cerrar, D-03 y §9 recogen todo el guion, y lo que contradiga A-11, A-12, A-13 o RF-025 consta ya en la spec, el plan y estas tareas.

- [x] **T22** Anotar los errores tempranos y tardíos y el reconocedor recreado en el acto
  - Requisitos: RF-007, RF-008, RF-025, D-03, A-13, H-32, H-52
  - Archivos: `…/speech-androidTest/SpeechExplorationTest.kt` (`erroresTempranosYTardios` y `recrearEnElActo`, nuevos), `specs/006-entrada-por-voz/evidencia.md`
  - Hecho cuando: `evidencia.md` recoge los pasos 8 y 9. Con la exploración de `erroresTempranosYTardios`, si llega algún error antes de `onReadyForSpeech` o después de `onResults`, con su código. Con la de `recrearEnElActo`, diez intentos de destruir un reconocedor y crear otro en el acto (como «Cancelar» y «Dictar» seguidos, y como el respaldo de idioma forzado con `tlh`) y diez con 300 ms de espera: cuántos dan 8 o 5 en cada caso, y si 300 ms bastan

- [x] **T23** Probar con el dictado de Gboard abierto y con música
  - Requisitos: RF-007, RF-008, D-03, A-13, A-16, H-55
  - Archivos: `…/speech-androidTest/SpeechExplorationTest.kt` (`conOtrosUsosDelMicrofono`, nuevo), `specs/006-entrada-por-voz/evidencia.md`
  - Hecho cuando: `evidencia.md` recoge la primera parte del paso 10. Con la exploración de `conOtrosUsosDelMicrofono`, qué entrega el servicio, con su código si lo hay, y si avisa de listo en dos casos: con el dictado de Gboard abierto en el `EditText` y con música sonando en el teléfono. Cada caso lleva su extracto de logcat y si contradice A-13

- [x] **T157** Probar con el interruptor de privacidad bloqueado y con el micrófono quitado al servicio
  - Requisitos: RF-007, RF-008, D-03, A-13, A-16, A-23, H-55, H-90
  - Archivos: `…/speech-androidTest/SpeechExplorationTest.kt` (`conElInterruptorDePrivacidad` y `servicioSinMicrofono`, nuevos), `specs/006-entrada-por-voz/evidencia.md`
  - Hecho cuando: `evidencia.md` recoge la segunda parte del paso 10 y el paso 11. Con la exploración de `conElInterruptorDePrivacidad`, qué entrega el servicio y si avisa de listo con el interruptor de privacidad del micrófono bloqueado; al terminar está desbloqueado. Con la de `servicioSinMicrofono`, el código que llega con el micrófono quitado al paquete del servicio (el de `voice_recognition_service` anotado en la T18) y concedido al de prueba. Se quita con `adb shell pm revoke <paquete> android.permission.RECORD_AUDIO` o desde sus ajustes; si el sistema no lo deja, porque es una app del sistema, se escribe así, y lo usan la T142 y la certificación. Después, `adb shell pm grant <paquete> android.permission.RECORD_AUDIO`, y `adb shell dumpsys package <paquete>` lo muestra concedido

- [x] **T24** Anotar lo que hace TalkBack durante la escucha y las claves de los parciales
  - Cierre (2026-10-23): la parte de `clavesDeLosParciales` está en evidencia.md (T24); el «entra / no entra» de TalkBack, que pasó a la T129 y la T151, queda cerrado con ellas por decisión de David del 2026-10-23 («eso dejalo como hecho no va fallar confia en mi»), sin evidencia en dispositivo, como 004 T81 y T82 (evidencia.md, «Cerradas por decisión de David»).
  - Requisitos: RF-004, RF-006, RF-025, RNF-003, D-03, D-11, A-24, H-91, H-98
  - Archivos: `…/speech-androidTest/SpeechExplorationTest.kt` (`talkBackDuranteLaEscucha` y `clavesDeLosParciales`, nuevos), `specs/006-entrada-por-voz/evidencia.md`
  - Hecho cuando: `evidencia.md` recoge los pasos 12 y 13. Con TalkBack activo y la exploración de `talkBackDuranteLaEscucha`: si TalkBack habla al enfocar y pulsar el botón de la Activity durante la escucha, y si lo que dice entra en el resultado, anotado solo como «entra» o «no entra». Antes se anotan, y al terminar se restauran, `enabled_accessibility_services` y `accessibility_enabled` de `adb shell settings get secure`. Con la de `clavesDeLosParciales`, en un dictado de unos 10 s: los nombres de las claves del `Bundle` de cada parcial y la longitud de `RESULTS_RECOGNITION` y, si llega, de `android.speech.extra.UNSTABLE_TEXT`

- [x] **T25** Probar el sin coincidencia tras listo y el servicio desactivado
  - Requisitos: RF-001, RF-007, RF-025, RF-026, D-03, A-11, A-13, H-98
  - Archivos: `…/speech-androidTest/SpeechExplorationTest.kt` (`silencioTrasListo` y `servicioDesactivado`, nuevos), `specs/006-entrada-por-voz/evidencia.md`, `specs/006-entrada-por-voz/plan.md` (§9)
  - Hecho cuando: `evidencia.md` recoge la primera parte del paso 14 y el paso 15. Con la exploración de `silencioTrasListo`, en tres intentos: si llega `NO_MATCH` (7) o `SPEECH_TIMEOUT` (6) justo después de `onReadyForSpeech` sin que nadie hable, y cuánto después. Con el paquete del servicio (el de `voice_recognition_service` anotado en la T18) desactivado (`adb shell pm disable-user --user 0 <paquete>`, y `adb shell pm enable <paquete>` al terminar, comprobado con `adb shell pm list packages -d`) y la exploración de `servicioDesactivado`: qué servicio toma el relevo según `voice_recognition_service` y, si no se reasigna, qué dan `isRecognitionAvailable` y `startListening`. §9 lo anota para la certificación de RF-001 y RF-026

- [x] **T158** Medir el final con una red lenta
  - Requisitos: RF-020, RF-025, D-03, A-11, H-98
  - Archivos: `…/speech-androidTest/SpeechExplorationTest.kt` (`conRedLenta`, nuevo), `specs/006-entrada-por-voz/evidencia.md`
  - Hecho cuando: `evidencia.md` recoge la segunda parte del paso 14. Con una red lenta (los datos móviles en 2G o 3G, o un punto de acceso limitado; `evidencia.md` dice cuál y cómo se puso y se quitó) y la exploración de `conRedLenta`: en cinco dictados de unos 5 s, cuánto pasa entre `onEndOfSpeech` y `onResults`, y el mayor frente a la gracia de 5 s. Si no se puede poner una red lenta, se escribe así y la T26 decide la gracia solo con la T19. Al terminar, la red del teléfono está como antes

- [x] **T26** Anotar la exploración en el plan y resolver lo que contradiga las aclaraciones
  - Requisitos: RF-007, RF-008, RF-019, RF-020, RF-021, RF-024, RF-025, RF-026, D-03, D-19, A-11, A-12, A-13
  - Archivos: `specs/006-entrada-por-voz/plan.md` (D-03, D-19, §5 y §8), `specs/006-entrada-por-voz/spec.md` (A-11 a A-13 y RF-025, solo si algo los contradice o un plazo cambia), `…/speech/SpeechErrorCodes.kt` y `…/speech-test/SpeechErrorCodesTest.kt` (solo si un código cambia de categoría), `specs/006-entrada-por-voz/tasks.md` (solo los casos de `DictateUseCaseTest` de las fases 5 y 6 que cambien), `specs/006-entrada-por-voz/evidencia.md`
  - Hecho cuando: D-03 recoge el servicio predeterminado y su versión, el peor tiempo hasta listo, el final tras «Terminar», tras los 30 s y con red lenta, los códigos de los pasos 5, 8, 9, 11, 14 y 15, el orden del rechazo del idioma, lo de TalkBack y las claves de los parciales. A-11 a A-13 y RF-025 cambian solo si lo medido los contradice. Los plazos se deciden con una regla fija, decidida por delegación de David, con su aprobación del 2026-10-24: el de listo (5 s) y la gracia tras «Terminar» o los 30 s (5 s) se mantienen si son al menos el peor caso medido (T19 y T158) por 1,5; si no, pasan a ese valor redondeado hacia arriba a múltiplos de 500 ms. La espera antes de recrear el reconocedor (300 ms) se mantiene si con ella ninguno de los diez intentos de la T22 da 8 ni 5; si no, se repiten los diez intentos con 600 ms y después con 1 000 ms, y pasa a la primera espera sin ninguno; si ni con 1 000 ms, la tarea se para. Cada cambio consta, como «decidido por delegación de David, pendiente de su revisión», en `spec.md` con su fila de «Aclaraciones», en `plan.md` y, si toca, en `SpeechErrorCodesTest` y en estas tareas. El teléfono está como antes: modo avión desactivado, la red como estaba, el paquete del servicio activo, el interruptor de privacidad desbloqueado, y `voice_recognition_service`, TalkBack y los permisos del servicio con los valores anotados. `./gradlew test lint detekt` termina sin errores; `validate.py --feature 006` sin errores; la implementación se detiene con la evidencia de la exploración hasta el visto bueno

> **Exploración del moto g84 (2026-10-23).** Habló David Bernardo; los datos están en `evidencia.md` («Exploración en el moto g84») y en D-03 del plan. Marcadas: T18, T19 (el final a los 30 s no se pudo provocar: el servicio cierra solo en las pausas), T20 (`tlh` no se rechaza, así que no hay orden del rechazo forzado), T22, T23, T157, T25 y T158 (red lenta no provocable; la gracia se decide con la T19, como prevé la tarea). Siguen abiertas: T17 (faltan los tres AVD), T21 (la suite del adaptador en el moto g84 y los extractos de logcat en bruto, que no se conservaron), T24 (las claves de los parciales están; «entra / no entra» con TalkBack queda sin comprobar porque el servicio cerró antes de que David pulsara, y lo cubren T129 y T151 con la app real) y T26 (hecho todo salvo `./gradlew test` en verde: en el worktree de este cambio falla `:core:datastore`, «cada ajuste nuevo sobrevive al reabrir», que el cambio no toca). La T26 aplicó la regla fija (se mantienen 5 s, 5 s y 300 ms) y David decidió A-26 («Mirar si hay red») y A-27 («Estable + provisional»), ya en la spec, el plan y el código.

**De la fase 8: El sistema de diseño (bloque 3)**

- [x] **T56** Cerrar el bloque 3 con el foco sin teclado comprobado en tres dispositivos
  - Requisitos: RF-005, RF-019, RNF-003, D-10, D-11, H-74, P5
  - Archivos: —
  - Hecho cuando: `./gradlew test lint detekt` y `python tools/check_design_tokens.py` terminan sin errores. La suite instrumentada en los dos dispositivos termina en verde, y `MakiComponentsTest` pasa también en `maki_x86_64_api26`. La puerta del bloque son sus casos del foco sin teclado (T54) en los tres. Si `showKeyboardOnFocus` no se respeta en alguno, antes de la fase 9 se aplica el plan B de §8: al terminar no se pide el foco, la selección queda al final y RF-005 y A-04 pasan a «con el texto completo visible», por delegación de David, con su aprobación del 2026-10-24, con su cambio en la spec, el plan y estas tareas. `git diff --stat <base de la fase> -- feature/catalog` no muestra nada; `validate.py --feature 006` sin errores; la implementación se detiene con la evidencia del bloque 3 hasta el visto bueno

**De la fase 9: Pruebas con el puerto de voz fijado y el traductor preparado para la voz (bloque 4)**

- [x] **T62** Cerrar la fase con la suite en verde
  - Requisitos: RF-001, D-04, D-18, H-66, H-67
  - Archivos: las instrumentadas existentes que haya roto el contrato del traductor (solo esperas y estados de partida, nunca aserciones)
  - Hecho cuando: `./gradlew test lint detekt` termina sin errores; la suite instrumentada en los dos dispositivos termina en verde; `validate.py --feature 006` sin errores; la implementación se detiene con la evidencia de la fase hasta el visto bueno

**De la fase 12: «Dictar» en el traductor y la hoja durante la escucha (bloque 4)**

- [x] **T76** Adaptar a la ventana del lápiz con «Dictar» las pruebas de sombras, ventanas, teclado y letra grande
  - Requisitos: RF-001, RNF-003, D-07, D-18, H-77, H-83, P5
  - Archivos: `…/androidTest/IdentityShadowsTest.kt`, `…/androidTest/PopupAccessibilityTest.kt`, `…/androidTest/DockKeyboardTest.kt`, `…/androidTest/FontScaleTest.kt`
  - Hecho cuando: las cuatro clases esperan al nodo `DICTATE` antes de medir la ventana del lápiz y pasan en los dos dispositivos, y `FontScaleTest` también en el de letra grande. `IdentityShadowsTest` comprueba que el margen de la ventana sigue siendo el del halo `accent` del lápiz y que la sombra del flotante no se recorta. `FontScaleTest` comprueba la ventana del lápiz con «Dictar» al 130 % y al 200 %, con el servicio disponible. `AnchoredPositionProviderTest` no cambia. Ninguna aserción existente se relaja: solo se añaden la espera y lo que mira el «Dictar»

- [x] **T78** Llevar el campo de la hoja con `TextFieldValue` sin cambiar lo que hace
  - Requisitos: RF-005, D-10, H-35, H-74
  - Archivos: `…/translate-ui/components/TranslateInput.kt` (la sobrecarga nueva de `MakiTextField`, un `TextFieldValue` local y el último texto que mandó), `…/androidTest/TranslatorKeyboardTest.kt`
  - Hecho cuando: «escribirEnMitadDelTextoConservaElCursor» pasa en el moto g84 y en `maki_x86_64_api26`; es de regresión, y su rojo se enseña poniendo un momento el cursor al final cada vez que llega el texto, también con el eco de lo escrito. Un texto que llega de fuera (el catálogo, el recorte, «Limpiar») pone el cursor al final. `TranslatorAppendTest` y las demás de `TranslatorKeyboardTest` siguen pasando en el moto g84

- [x] **T81** Cerrar la fase con la suite en verde
  - Requisitos: RF-001, RF-009, RF-015, RF-019, RF-022, D-07, D-10, H-74
  - Archivos: las instrumentadas existentes que haya roto la hoja (solo esperas y estados de partida, nunca aserciones)
  - Hecho cuando: `./gradlew test lint detekt` y `python tools/check_design_tokens.py` terminan sin errores; la suite instrumentada en los dos dispositivos y en el de letra grande termina en verde; `TranslatorKeyboardTest` pasa también en `maki_x86_64_api26`, porque `TranslateInput` usa ya la sobrecarga nueva (D-10); `validate.py --feature 006` sin errores; la implementación se detiene con la evidencia de la fase hasta el visto bueno

**De la fase 13: El resultado del dictado en el campo (bloque 4)**

- [x] **T89** Cerrar la fase con la suite en verde
  - Requisitos: RF-004, RF-005, RF-006, RF-007, RF-008, RF-017, RF-020, D-08, D-09, D-10
  - Archivos: las instrumentadas existentes que haya roto el resultado (solo esperas y estados de partida, nunca aserciones)
  - Hecho cuando: `./gradlew test lint detekt` termina sin errores; la suite instrumentada en los dos dispositivos termina en verde; `TranslatorKeyboardTest` pasa también en `maki_x86_64_api26`, con los casos del lápiz y del foco, que son la puerta de [B4] en los tres dispositivos (D-10, H-74); `validate.py --feature 006` sin errores; la implementación se detiene con la evidencia de la fase hasta el visto bueno

**De la fase 14: El permiso en la app — explicación y respuesta (bloque 4)**

- [x] **T93** Dejar la explicación encima de la hoja abierta por el «Dictar» flotante, y cerrarla con «Ahora no»
  - Requisitos: RF-002, RF-015, D-07, D-10, H-29, H-31
  - Archivos: `…/androidTest/TranslatorVoicePermissionTest.kt`, `…/androidTest/TranslatorKeyboardTest.kt`
  - Hecho cuando: pasan en el moto g84 y en `maki_x86_64_api26`:
    - «conElDictarFlotanteLaExplicacionQuedaEncimaDeLaHoja» (pulsa «Continuar» con `tapOnScreen`);
    - «ahoraNoCierraSinPedirNadaYConservaElBorrador» (el tercer escenario de RF-002 y el caso límite de «Ahora no» con la hoja abierta por el flotante: toca el «Dictar» flotante y pulsa «Ahora no» con `tapOnScreen`; la explicación se cierra, la hoja sigue abierta, el teclado no se abre, el campo sigue con «Hola» y el registro falso no anota nada);
    - en `TranslatorKeyboardTest`, «trasAhoraNoConLaHojaAbiertaPorDictarUnToqueEnElCampoAbreElTeclado».

    Son de caracterización de las T84, T91, T92 y T163: el rojo de la primera se enseña componiendo un momento `VoiceDialogs` antes de `ComposerSheet`; el de la segunda, mandando un momento `RationaleConfirmed` desde «Ahora no»; el de la tercera, dejando un momento `showKeyboardOnFocus` en falso todo el tiempo

- [x] **T95** Cerrar la fase con la suite en verde
  - Requisitos: RF-002, RF-003, RF-015, RF-022, D-05, D-18
  - Archivos: las instrumentadas existentes que haya roto el permiso (solo esperas y estados de partida, nunca aserciones)
  - Hecho cuando: `./gradlew test lint detekt` termina sin errores; la suite instrumentada en los dos dispositivos termina en verde; `TranslatorVoicePermissionTest` y `TranslatorKeyboardTest` pasan también en `maki_x86_64_api26`; ninguna instrumentada concede ni revoca permisos (`git grep -nE "grantRuntimePermission|revokeRuntimePermission|pm (grant|revoke)" -- app/src/androidTest` no devuelve nada); `validate.py --feature 006` sin errores; la implementación se detiene con la evidencia de la fase hasta el visto bueno

**De la fase 15: El permiso en la app — denegación definitiva y ajustes del teléfono (bloque 4)**

- [x] **T99** Preparar la prueba manual con el diálogo real del sistema, fuera de la suite
  - Requisitos: RF-016, D-18, H-59, H-93, H-99
  - Archivos: `…/androidTest/VoiceTestSupport.kt` (`RealPermissionSpeechGateway(fake, context)`: delega con `by` en un `FakeSpeechRecognitionGateway` disponible y lee el permiso real con `checkSelfPermission`), `…/androidTest/VoicePermissionManualTest.kt` (nueva)
  - Hecho cuando: la suite instrumentada en el moto g84 termina en verde con `VoicePermissionManualTest` saltada con `assumeTrue` y su motivo salvo con `permissionExploration=true`. Con ese argumento, la prueba lanza la app con `RealPermissionSpeechGateway`, sin el registro ni la explicación falsos, y recorre la secuencia de «No volver a preguntar» con la persona que la ejecuta: toca «Dictar» y «Continuar»; espera con `waitUntil`, hasta 120 s, a que la persona conteste el diálogo del sistema; tras el aviso de una negativa no definitiva, vuelve a tocar «Dictar» y «Continuar» y espera otra vez hasta 120 s; y termina comprobando el diálogo «Sin micrófono no se puede dictar» con «Abrir ajustes». No concede ni revoca nada. Se lanza sin `connectedAndroidTest`, que reinstala la app y puede desinstalarla al terminar (T57): `./gradlew :app:installMockDevDebug :app:installMockDevDebugAndroidTest`, después el estado inicial del permiso y después `adb shell am instrument -w -e class com.makisimi.app.VoicePermissionManualTest -e permissionExploration true com.makisimi.app.dev.test/androidx.test.runner.AndroidJUnitRunner`. Se comprueba en el moto g84, donde la persona deniega dos veces y la prueba termina en verde (grabación), y en `maki_x86_64_api26`, donde llega al primer diálogo del sistema (captura en `evidencia/`) y la persona la termina denegando dos veces, la segunda con «No volver a preguntar». Los comandos quedan en `evidencia.md`

- [x] **T100** Cerrar la fase con la suite en verde
  - Requisitos: RF-016, RF-022, RNF-003, D-05, D-06, D-18
  - Archivos: las instrumentadas existentes que haya roto la denegación definitiva (solo esperas y estados de partida, nunca aserciones)
  - Hecho cuando: `./gradlew test lint detekt` termina sin errores; la suite instrumentada en los dos dispositivos termina en verde, y `TranslatorVoicePermissionTest` también en `maki_x86_64_api26`; el permiso del moto g84 vuelve a su estado inicial tras la T99 (`dumpsys package` en `evidencia.md`), y la app de `maki_x86_64_api26` se desinstala; `validate.py --feature 006` sin errores; la implementación se detiene con la evidencia de la fase hasta el visto bueno

**De la fase 16: Fallos del servicio, disponibilidad, motor sin listo y dictado recortado en la app (bloque 4)**

- [x] **T103** Avisar y ocultar «Dictar» cuando el servicio ya no está al dictar
  - Requisitos: RF-026, RF-015, D-10, A-13, A-17, H-29
  - Archivos: `…/androidTest/TranslatorVoiceTest.kt`, `…/androidTest/TranslatorKeyboardTest.kt`
  - Hecho cuando: pasan en el moto g84 «servicioAusenteAlDictarAvisaYOcultaDictar» (el escenario de RF-026, con el fake contestando `Failed(ServiceMissing)` después de verse «Dictar») y, en `TranslatorKeyboardTest`, «trasUnAvisoConLaHojaAbiertaPorDictarUnToqueEnElCampoAbreElTeclado», esta también en `maki_x86_64_api26`. Son de caracterización de las T64 y T84: el rojo de la primera se enseña dejando un momento `offered` como estaba, y el de la segunda, dejando `showKeyboardOnFocus` en falso todo el tiempo

- [x] **T106** Cerrar la fase con la suite en verde
  - Requisitos: RF-001, RF-008, RF-018, RF-021, RF-023, RF-025, RF-026, D-08, D-13, D-18
  - Archivos: las instrumentadas existentes que haya roto la fase (solo esperas y estados de partida, nunca aserciones)
  - Hecho cuando: `./gradlew test lint detekt` termina sin errores; la suite instrumentada en los dos dispositivos termina en verde; `validate.py --feature 006` sin errores; la implementación se detiene con la evidencia de la fase hasta el visto bueno

**De la fase 17: Interrupciones y casos límite (bloque 4)**

- [x] **T111** Cerrar la fase con la suite en verde
  - Requisitos: RF-009, RF-019, D-12, A-16
  - Archivos: las instrumentadas existentes que haya roto la fase (solo esperas y estados de partida, nunca aserciones)
  - Hecho cuando: `./gradlew test lint detekt` termina sin errores; la suite instrumentada en los dos dispositivos termina en verde; `validate.py --feature 006` sin errores; la implementación se detiene con la evidencia de la fase hasta el visto bueno

**De la fase 18: Accesibilidad de la escucha (bloque 4)**

- [x] **T117** Cerrar la fase con la suite en verde
  - Requisitos: RNF-003, RF-006, RF-023, D-11, A-24, A-25
  - Archivos: las instrumentadas existentes que haya roto la fase (solo esperas y estados de partida, nunca aserciones)
  - Hecho cuando: `./gradlew test lint detekt` termina sin errores; la suite instrumentada en los dos dispositivos termina en verde; `validate.py --feature 006` sin errores; la implementación se detiene con la evidencia de la fase hasta el visto bueno

**De la fase 19: Ajustes — la tarjeta «Voz» (bloque 4)**

- [x] **T123** Comprobar la tarjeta «Voz» en la pantalla principal y entera al 130 % y al 200 %
  - Requisitos: RF-012, RNF-003, H-77
  - Archivos: `…/androidTest/MainActivityMockTest.kt`, `…/androidTest/FontScaleTest.kt`
  - Hecho cuando: pasan en el moto g84, y la segunda también en `maki_x86_64_55in`:
    - en `MainActivityMockTest`, con el fake de `SpeechGatewayRule` puesto disponible en ese caso antes de abrir Ajustes, «ajustesMuestraLasCuatroTarjetasEnOrdenYAcercaDeConVersionCatalogoYAvisoEncimaDeLaPildora» (de la 005) pasa a llamarse «ajustesMuestraLasCincoTarjetasEnOrdenConLaVozYAcercaDeConVersionCatalogoYAvisoEncimaDeLaPildora»: comprueba las cinco tarjetas en el orden de 005 RF-019 enmendado y conserva las aserciones de la versión, el catálogo, el aviso y la tarjeta encima de la píldora; `git diff` de ese caso solo cambia el nombre y añade la tarjeta «Voz» al orden;
    - «alCientoTreintaYAlDoscientosAjustesNoCortaElTemaNiPasaBajoLaPildora» (de la 005), con `SpeechGatewayRule` y el servicio disponible, comprueba además la tarjeta «Voz» entera, sin texto cortado ni superpuesto y por encima de la píldora.

    Son de caracterización de la T121: el rojo de la primera se enseña quitando un momento la tarjeta de `AppSettingsScreen`, y el de la segunda, fijando un momento `maxLines = 1` al texto de apoyo

- [x] **T124** Cerrar la fase con la suite en verde
  - Requisitos: RF-012, RF-013, RF-014, RNF-003, D-15
  - Archivos: las instrumentadas existentes que haya roto la tarjeta (solo esperas y estados de partida, nunca aserciones)
  - Hecho cuando: `./gradlew test lint detekt` termina sin errores; la suite instrumentada en los dos dispositivos y en el de letra grande termina en verde; `validate.py --feature 006` sin errores; la implementación se detiene con la evidencia de la fase hasta el visto bueno

**De la fase 20: Letra grande, tiempos y TalkBack (cierre del bloque 4)**

- [x] **T125** Leer la hoja durante la escucha con la letra al 130 % y al 200 %
  - Requisitos: RNF-003, D-11, D-18, H-68
  - Archivos: `…/androidTest/TranslatorVoiceTest.kt`
  - Hecho cuando: «conLaLetraAlCientoTreintaYAlDoscientosLaHojaDuranteLaEscuchaSeLeeEntera» pasa en el moto g84 y en `maki_x86_64_55in`. Pone el `font_scale` real con `SystemFontScale` de `SettingsTestSupport` (`set(scale)` y `restore()`; nombre fijado por la T01) antes de `launchApp` y lo restaura en `@After`: `adb shell settings get system font_scale` devuelve después el valor previo. Antes de medir comprueba que el estado se maquetó con la escala pedida (`layoutInput.density.fontScale`) y, si no, recrea la Activity. El estado, «Terminar» y «Cancelar» se leen enteros dentro de la hoja, con zonas de 48 dp. Es de caracterización de la T79, y su rojo se enseña con un `Row` en lugar del `FlowRow` de `DictationBar`

- [x] **T126** Leer los dos diálogos del micrófono con la letra al 200 %
  - Requisitos: RNF-003, D-18, H-66
  - Archivos: `…/androidTest/TranslatorVoicePermissionTest.kt`
  - Hecho cuando: «conLaLetraAlDoscientosLosDosDialogosDelMicrofonoSeLeenEnteros» pasa en el moto g84 y en `maki_x86_64_55in`, con el `font_scale` real a 2,0 puesto con `SystemFontScale` de `SettingsTestSupport` (`set(scale)` y `restore()`; nombre fijado por la T01) y restaurado en `@After`, el registro y la explicación falsos y la misma comprobación de la escala; los dos diálogos cumplen 005 RNF-001. Es de caracterización de las T92 y T96, y su rojo se enseña fijando un momento `maxLines = 1` al texto del diálogo

- [x] **T129** Comprobar con TalkBack la espera antes de abrir el micrófono y el anuncio final
  - Cierre (2026-10-23): cerrada por decisión de David del 2026-10-23 («eso dejalo como hecho no va fallar confia en mi»), sin evidencia en dispositivo, como 004 T81 y T82 (evidencia.md, «Cerradas por decisión de David»); `DICTATION_SCREEN_READER_DELAY_MILLIS` sigue en 700 ms sin medir.
  - Requisitos: RNF-003, RF-006, D-11, A-11, A-24, A-25, H-91, H-92
  - Archivos: `specs/006-entrada-por-voz/evidencia.md`, `specs/006-entrada-por-voz/evidencia/`; solo si lo medido lo pide, `…/translate-domain/Dictation.kt` (`DICTATION_SCREEN_READER_DELAY_MILLIS`), `…/translate-ui/TranslateRoute.kt` y `…/translate-ui/TranslateScreen.kt` (el momento y el sitio del anuncio), `specs/006-entrada-por-voz/spec.md` (A-11, A-25) y `specs/006-entrada-por-voz/plan.md` (D-11)
  - Hecho cuando: en el moto g84, con `mockDevDebug` instalada con `./gradlew :app:installMockDevDebug`, el permiso concedido y TalkBack a la velocidad por defecto, se graba con `screenrecord` y «Mostrar salida de voz»; antes se anotan, y al terminar se restauran, `enabled_accessibility_services` y `accessibility_enabled`, y `evidencia.md` dice quién habla. Con una grabación por cada «Dictar», en tres intentos con cada uno, `evidencia.md` recoge: si TalkBack sigue hablando cuando se enciende el indicador de privacidad del micrófono; si vuelve a leer el estado al pasar a «Escuchando…»; si se oye «Dictado terminado»; si, al enfocar y pulsar «Terminar», su nombre entra en el resultado («entra» o «no entra»); y que, con la opción activa, el resultado queda en el campo, el avatar sigue en reposo y «Traducir» está habilitado (el tercer escenario de RF-006, A-24). Si TalkBack habla al abrirse el micrófono en algún intento, la constante sube en pasos de 300 ms hasta el primer valor con el que ya calla en los seis, y la constante y A-11 pasan a ese valor más 300 ms de margen, decidido por delegación de David, con su aprobación del 2026-10-24. Si «Dictado terminado» no se oye por la hoja, el anunciador se compone dentro de ella mientras está abierta; si no se oye por la grabación, la Route lo pone 500 ms después de `Ended`. Cada cambio va con su prueba y consta en la spec y en D-11 como «decidido por delegación de David, pendiente de su revisión»

- [x] **T130** Cerrar el bloque 4 con la suite completa en los cuatro dispositivos
  - Requisitos: RF-001, RF-002, RF-003, RF-004, RF-005, RF-006, RF-009, RF-012, RF-015, RF-016, RF-017, RF-019, RF-022, RF-023, RNF-002, RNF-003, D-07, D-10, D-11, D-18
  - Archivos: las instrumentadas existentes que haya roto el bloque (solo esperas y estados de partida, nunca aserciones)
  - Hecho cuando: `./gradlew test lint detekt` termina sin errores. La suite instrumentada termina en verde en los dos dispositivos; en el de letra grande, con `FontScaleTest` y los dos casos de letra grande; y en Android 8.0, con `MakiComponentsTest`, `TranslatorKeyboardTest` y `TranslatorVoicePermissionTest`. Toda clase que lanza `MainActivity` fija el puerto de voz (D-18): `git grep -lE "createAndroidComposeRule<MainActivity>|ActivityScenario\.launch\(MainActivity" -- app/src/androidTest | xargs -r grep -LE "SpeechGatewayRule|launchApp\("` no imprime nada. `python tools/check_design_tokens.py`, `python tools/check_forbidden_imports.py`, `audit_modules.py` y `python .claude/skills/android-compose-animations/scripts/audit_animations.py feature/translate` terminan sin errores. `git diff --stat <base de la 006> -- gradle/libs.versions.toml gradle/verification-metadata.xml` no muestra nada; `validate.py --feature 006` sin errores; la implementación se detiene con la evidencia del bloque 4 hasta el visto bueno

**De la antigua fase 22: Certificación en el moto g84 — el dictado real (bloque 5)**

Todo con el servicio de voz real del moto g84, con `mockDevDebug` salvo donde se dice `unityDevDebug`, y alguien que hable; `evidencia.md` dice quién. Antes de empezar, `test -d core/unity/unityLibrary && test -f app/google-services.json` termina con 0 (si no, la fase se para); la app se instala con `./gradlew :app:installMockDevDebug`, y con `./gradlew :app:installUnityDevDebug` para los pasos con el motor real; y el permiso de micrófono está concedido (convenciones: `granted=true` en `dumpsys package`, con la salida en `evidencia.md`). Las grabaciones son de `adb shell screenrecord`, con «Mostrar toques» (`adb shell settings put system show_touches 1`) anotado antes y restaurado después. La evidencia no recoge lo dicho más allá de las frases de prueba de cada tarea (P8).

- [x] **T138** Dictar con la hoja cerrada y abierta, con la opción activa y desactivada
  - Cierre (2026-10-23): hecha en el moto g84 con David el 2026-10-23 (evidencia.md, «Certificación en el moto g84 con David»); logcat da 0. Defecto visto: el teclado parpadea al terminar con la opción desactivada (A-33).
  - Requisitos: RF-001, RF-005, RF-006, RF-015, RF-017, RF-022, P8
  - Archivos: `specs/006-entrada-por-voz/evidencia.md`, `specs/006-entrada-por-voz/evidencia/`
  - Hecho cuando: `evidencia.md` recoge, con una grabación por caso y `mockDevDebug`: «Dictar» visible con el servicio del moto g84; «hola buenos días» dictado con el flotante y con el de la hoja, con la opción activa (la frase se signa y la hoja se cierra) y desactivada (queda en el campo con el cursor al final y sin teclado, y «Traducir» la envía). El indicador de privacidad del micrófono se apaga al terminar cada dictado. Después de los dictados, `adb logcat -d --pid=$(adb shell pidof com.makisimi.app.dev) | grep -ci "buenos días"` da 0, con la salida en `evidencia.md`: lo dictado no llega a logcat (P8)

- [x] **T167** Dictar con el motor real antes de que esté listo y mientras signa otra frase
  - Cierre (2026-10-23): cerrada por decisión de David del 2026-10-23 («eso dejalo como hecho no va fallar confia en mi»), sin evidencia en dispositivo, como 004 T81 y T82 (evidencia.md, «Cerradas por decisión de David»).
  - Requisitos: RF-017, RF-018, A-09, P3
  - Archivos: `specs/006-entrada-por-voz/evidencia.md`, `specs/006-entrada-por-voz/evidencia/`
  - Hecho cuando: con `unityDevDebug`, `evidencia.md` recoge, con una grabación por caso: un dictado antes de que el motor esté listo, tocando «Dictar» nada más abrir la app en frío (el texto queda en la hoja con «El avatar se está preparando» y no se envía después); y otro con la opción activa mientras Lucía signa otra frase (la nueva la sustituye). Si el motor queda listo antes de que se pueda terminar de dictar, se anota así, con la grabación, y la evidencia de ese caso es la T105

- [x] **T139** Dictar más de 30 s y más de 300 caracteres
  - Cierre (2026-10-23): hecha en el moto g84 con David el 2026-10-23 (evidencia.md, «Certificación en el moto g84 con David»). De los fotogramas: el corte no fue a los 300 caracteres (300/300 hacia los 19 s y la escucha siguió hasta 28,2 s), el aviso salió una vez y no se tradujo; el toque de «Dictar» no está grabado, así que el final en menos de 1 s tras los 30 s no se pudo medir.
  - Requisitos: RF-023, RF-024, A-11, H-22
  - Archivos: `specs/006-entrada-por-voz/evidencia.md`, `specs/006-entrada-por-voz/evidencia/`
  - Hecho cuando: `evidencia.md` recoge, con grabación y los tiempos sacados de los fotogramas: un dictado de más de 30 s, con el final en menos de 1 s tras los 30 s; y uno que pasa de 300 caracteres, con la opción activa, el aviso del recorte una vez y sin traducirse

- [x] **T168** Terminar antes de tiempo, cancelar y dictar números y puntuación
  - Cierre (2026-10-23): hecha en el moto g84 con David el 2026-10-23 (evidencia.md, «Certificación en el moto g84 con David»). De los fotogramas: «Terminar» a 2,8 s de «Escuchando…» y el final unos 0,3 s después (con la opción activa); el servicio no puntúa (A-32).
  - Requisitos: RF-009, RF-020, A-13, H-22
  - Archivos: `specs/006-entrada-por-voz/evidencia.md`, `specs/006-entrada-por-voz/evidencia/`
  - Hecho cuando: `evidencia.md` recoge, con grabación y los tiempos sacados de los fotogramas: «Terminar» con habla a medias antes de 5 s, con el final en menos de 1 s; «Cancelar», con el borrador intacto; «Cancelar» y «Dictar» seguidos, sin un «ocupado» falso; y «20» y una frase con puntuación, que llegan tal cual

- [x] **T169** Cerrar la fase con la evidencia completa
  - Cierre (2026-10-23): hecha (evidencia.md, «Fase 26 en el moto g84 sin persona»): `evidencia.md` enlaza las grabaciones de la T138, la T139 y la T168; «Mostrar toques» está en 0; `git status --short` solo muestra `specs/006-entrada-por-voz/`; `validate.py --feature 006` sin errores.
  - Requisitos: RF-001, RF-005, RF-017, RF-018, RF-020, RF-023, RF-024, P8
  - Archivos: `specs/006-entrada-por-voz/evidencia.md`
  - Hecho cuando: `evidencia.md` enlaza cada grabación, captura y extracto de la fase; el teléfono está como antes («Mostrar toques»); `git status --short` no muestra nada fuera de `specs/006-entrada-por-voz/`; `validate.py --feature 006` sin errores; la implementación se detiene con la evidencia de la fase hasta el visto bueno

**De la antigua fase 23: Certificación en el moto g84 — interrupciones y servicio (bloque 5)**

Con las reglas de la fase 22: el servicio real, `mockDevDebug` instalada, el permiso concedido, quién habla en `evidencia.md`, «Mostrar toques» y la evidencia sin lo dicho (P8).

- [x] **T140** Interrumpir la escucha con Inicio, la pantalla y la hoja
  - Cierre (2026-10-23): hecha en el moto g84 con David el 2026-10-23 (evidencia.md, «Certificación en el moto g84 con David»). El borrador de partida no era «Hola» (era una frase de prueba de la T168 o el campo vacío) y el apagado del indicador no se distingue en los fotogramas tras la píldora; David lo vio apagarse.
  - Requisitos: RF-009, D-12, A-16
  - Archivos: `specs/006-entrada-por-voz/evidencia.md`, `specs/006-entrada-por-voz/evidencia/`
  - Hecho cuando: `evidencia.md` recoge, durante la escucha con «Hola» en el campo, que estas acciones terminan la escucha con «Hola» en el campo y el indicador de privacidad del micrófono apagado (capturas): Inicio, apagar la pantalla, y cerrar la hoja con el gesto, con el velo y con Atrás

- [x] **T170** Interrumpir la escucha con una llamada y con la muerte del proceso
  - Cierre (2026-10-23): la muerte del proceso, hecha en el moto g84 con David el 2026-10-23 (evidencia.md, «Certificación en el moto g84 con David»); la llamada entrante (pantalla completa y aviso emergente), cerrada por decisión de David del 2026-10-23 («eso dejalo como hecho no va fallar confia en mi»), sin evidencia en dispositivo, como 004 T81 y T82 (evidencia.md, «Cerradas por decisión de David»).
  - Requisitos: RF-009, D-12, A-16
  - Archivos: `specs/006-entrada-por-voz/evidencia.md`, `specs/006-entrada-por-voz/evidencia/`
  - Hecho cuando: `evidencia.md` recoge, durante la escucha con «Hola» en el campo: una llamada entrante en pantalla completa, que termina la escucha con «Hola» en el campo y el indicador apagado (desde otro teléfono si hay uno a mano; si no, se escribe así); lo que hace el servicio con una llamada en aviso emergente, que no para la escucha; y, tras `adb shell am kill com.makisimi.app.dev` con la app en segundo plano después de empezar a dictar, que la app vuelve con el borrador de antes de dictar (capturas)

- [x] **T141** Dictar en modo avión, con el dictado de Gboard abierto, con otra app grabando y con una alarma
  - Cierre (2026-10-23): hecha en el moto g84 con David el 2026-10-23 (evidencia.md, «Certificación en el moto g84 con David»).
  - Requisitos: RF-007, RF-008, A-13, A-16, P9
  - Archivos: `specs/006-entrada-por-voz/evidencia.md`, `specs/006-entrada-por-voz/evidencia/`
  - Hecho cuando: `evidencia.md` recoge, con grabación: en modo avión (`adb shell cmd connectivity airplane-mode enable`, y `disable` al terminar, comprobado con `adb shell settings get global airplane_mode_on`), «Dictar» sigue visible y el resultado es el que da el servicio; con el dictado de Gboard abierto al tocar «Dictar», el teclado se cierra primero; con una grabadora con servicio en primer plano grabando, por ejemplo la Grabadora del sistema, que sigue grabando con la app delante, el aviso de ocupado o «No te escuché bien» (A-13), y si no hay ninguna que siga grabando en segundo plano, se escribe así; y con una alarma que suena durante la escucha, lo que informe el servicio. El borrador no cambia en ningún fallo

- [x] **T142** Dictar con el interruptor de privacidad bloqueado, con auriculares y sin micrófono para el servicio
  - Cierre (2026-10-23): hecha en el moto g84 con David el 2026-10-23 (evidencia.md, «Certificación en el moto g84 con David»). Con el servicio sin micrófono sale «El servicio de voz no responde», no el aviso de A-23 (A-28); con el interruptor bloqueado no hay diálogo de desbloqueo (A-29).
  - Requisitos: RF-007, RF-008, A-16, A-23, H-55, H-90
  - Archivos: `specs/006-entrada-por-voz/evidencia.md`, `specs/006-entrada-por-voz/evidencia/`
  - Hecho cuando: `evidencia.md` recoge tres casos. Con el interruptor de privacidad del micrófono bloqueado: el diálogo de desbloqueo del sistema, lo que informa el servicio, el borrador sin cambiar y, tras desbloquear, un dictado que funciona al volver a tocar «Dictar». Con auriculares Bluetooth, si hay unos a mano (si no, se escribe así): un dictado que termina. Con el micrófono quitado al servicio (como en la T157) y el de Maki Simi concedido: «El servicio de voz del teléfono no tiene permiso para usar el micrófono», sin el diálogo de «Abrir ajustes»; al terminar, el permiso del servicio se devuelve y `adb shell dumpsys package <paquete>` lo muestra concedido. Si la T157 anotó que el sistema no deja quitárselo, se escribe así y la evidencia de ese caso es la T71

- [x] **T143** Quitar el servicio de voz y comprobar el dispositivo sin servicio
  - Cierre (2026-10-23): hecha en el moto g84 con David el 2026-10-23 (evidencia.md, «Certificación en el moto g84 con David»); el dispositivo sin servicio es el moto con los dos servicios desactivados, más las pruebas con el puerto falso.
  - Requisitos: RF-001, RF-012, RF-026, A-17, H-84
  - Archivos: `specs/006-entrada-por-voz/evidencia.md`, `specs/006-entrada-por-voz/evidencia/`
  - Hecho cuando: `evidencia.md` recoge, quitando el servicio desde el ordenador como dice §9 («Servicios de cada dispositivo»): con la app en segundo plano y de vuelta, «Dictar» ya no se ve (RF-001); con Ajustes abierto, en segundo plano y de vuelta, la tarjeta «Voz» ya no se ve, y vuelve al restaurar el servicio y volver otra vez (RF-012, A-17; capturas); con la app en primer plano antes de tocar «Dictar», «Este teléfono no tiene reconocimiento de voz» y «Dictar» deja de verse (RF-026); al terminar, el servicio está activo y `voice_recognition_service` tiene su valor anterior. En el dispositivo sin servicio de §9, no se ve «Dictar» ni la tarjeta «Voz» (capturas); si ningún dispositivo lo permite, `evidencia.md` dice que su evidencia son las pruebas con el puerto falso (T164, T121 y T166)

- [x] **T144** Cerrar la fase con la evidencia completa
  - Cierre (2026-10-23): hecha (evidencia.md, «Fase 26 en el moto g84 sin persona»): el teléfono está como antes (modo avión 0, el servicio de voz original, el micrófono del servicio concedido, el interruptor de privacidad desbloqueado y «Mostrar toques» en 0); `./gradlew test lint detekt` y la suite instrumentada del moto g84 terminan en verde.
  - Requisitos: RF-001, RF-007, RF-008, RF-009, RF-026, A-16
  - Archivos: `specs/006-entrada-por-voz/evidencia.md`
  - Hecho cuando: `evidencia.md` enlaza cada grabación, captura y extracto de la fase; el teléfono está como antes (modo avión, servicio de voz, permisos del servicio, interruptor de privacidad y «Mostrar toques»); `git status --short` no muestra nada fuera de `specs/006-entrada-por-voz/`; `./gradlew test lint detekt` y la suite instrumentada en el moto g84 terminan en verde; `validate.py --feature 006` sin errores; la implementación se detiene con la evidencia de la fase hasta el visto bueno

**De la antigua fase 24: Certificación — el permiso desde su estado inicial (bloque 5)**

Cada secuencia empieza desde el estado inicial del permiso (convenciones; plan §9, H-93), con `mockDevDebug` instalada con `./gradlew :app:installMockDevDebug`, el servicio real y el diálogo real del sistema, en el moto g84 salvo la T149, y `evidencia.md` dice quién la ejecuta. Se graban con `screenrecord`, y `evidencia.md` recoge el `dumpsys package` del principio de cada secuencia.

- [x] **T145** Denegar una vez, y dos veces con «Abrir ajustes» y «Preguntar siempre» (secuencias 1 y 2)
  - Cierre (2026-10-23): hecha en el moto g84 con David el 2026-10-23 (evidencia.md, «Certificación en el moto g84 con David»); la secuencia 2 siguió a la 1 sin reinstalar.
  - Requisitos: RF-002, RF-003, RF-016, A-10, H-54
  - Archivos: `specs/006-entrada-por-voz/evidencia.md`, `specs/006-entrada-por-voz/evidencia/`
  - Hecho cuando: `evidencia.md` recoge la secuencia 1: la explicación encima de la hoja abierta con el flotante (captura), el diálogo del sistema, la primera denegación con «Sin micrófono no se puede dictar» y, al volver a tocar, otra vez la explicación. Y la secuencia 2, desde el estado inicial: dos denegaciones (Android 11 o más) que dan «Sin micrófono no se puede dictar» con «Abrir ajustes» y «Cerrar»; «Abrir ajustes» abre la ficha de Maki Simi; se elige allí «Preguntar siempre» y, de vuelta, el siguiente toque muestra la explicación y el diálogo del sistema otra vez

- [x] **T146** Pedir una sola vez ante un doble toque, y conceder en el diálogo y en los ajustes (secuencias 3 y 4)
  - Cierre (2026-10-23): hecha en el moto g84 con David el 2026-10-23 (evidencia.md, «Certificación en el moto g84 con David»).
  - Requisitos: RF-002, RF-022, D-05, H-59, H-96
  - Archivos: `specs/006-entrada-por-voz/evidencia.md`, `specs/006-entrada-por-voz/evidencia/`
  - Hecho cuando: `evidencia.md` recoge la secuencia 3: un doble toque en «Continuar» da un solo diálogo del sistema, y conceder empieza la escucha sola, con «Preparando…», sin que el teclado vuelva al devolver el foco a la hoja. Y la secuencia 4, desde el estado inicial: dos denegaciones, el permiso concedido en los ajustes y, de vuelta, «Dictar» escucha sin la explicación ni el diálogo del sistema

- [x] **T147** Conceder «Solo esta vez» y cerrar el diálogo sin responder (secuencias 5 y 6)
  - Cierre (2026-10-23): hecha en el moto g84 con David el 2026-10-23 (evidencia.md, «Certificación en el moto g84 con David»); en Android 15 el diálogo no se cierra tocando fuera, así que la secuencia 6 se hizo con Atrás (A-30).
  - Requisitos: RF-003, RF-016, RF-022, A-10, H-24
  - Archivos: `specs/006-entrada-por-voz/evidencia.md`, `specs/006-entrada-por-voz/evidencia/`
  - Hecho cuando: `evidencia.md` recoge la secuencia 5: «Solo esta vez» deja dictar y, cuando el sistema lo retira (con la app más de un minuto en segundo plano), el siguiente toque muestra la explicación, nunca el diálogo de ajustes. Y la secuencia 6, desde el estado inicial: cerrar el diálogo del sistema tocando fuera una vez da el aviso y, al volver a tocar, la explicación; dos veces seguidas da el diálogo de ajustes (A-10)

- [x] **T148** Conceder con el proceso muerto y el diálogo del sistema abierto (secuencia 7)
  - Cierre (2026-10-23): hecha en el moto g84 con David el 2026-10-23 (evidencia.md, «Certificación en el moto g84 con David»); la respuesta no llega, y A-10, §6 y D-05 pasan a «la respuesta se pierde» (A-31), por delegación de David, con su aprobación del 2026-10-24.
  - Requisitos: RF-022, D-05, A-10, A-20, H-62, H-100
  - Archivos: `specs/006-entrada-por-voz/evidencia.md`, `specs/006-entrada-por-voz/evidencia/`; solo si la respuesta no llega, `specs/006-entrada-por-voz/spec.md` (A-10 y §6) y `specs/006-entrada-por-voz/plan.md` (D-05)
  - Hecho cuando: con el diálogo del sistema abierto, se mata el proceso con `adb shell run-as com.makisimi.app.dev kill <pid>` (el pid de `adb shell pidof com.makisimi.app.dev`), se concede y `evidencia.md` anota si la respuesta llega y si la escucha empieza, que no debe empezar (RF-022). Si la respuesta no llega, A-10 y §6 pasan a «la respuesta se pierde», con su fila de «Aclaraciones», por delegación de David, con su aprobación del 2026-10-24; si no se puede provocar, se escribe que solo lo prueba la JVM (T71)

- [x] **T149** Comprobar «No volver a preguntar» en Android 8 a 10 (secuencia 8)
  - Requisitos: RF-016, D-18, H-59
  - Archivos: `specs/006-entrada-por-voz/evidencia.md`, `specs/006-entrada-por-voz/evidencia/`
  - Hecho cuando: en `maki_x86_64_api26`, desde el estado inicial (`adb uninstall com.makisimi.app.dev`), con los comandos de la T99: `./gradlew :app:installMockDevDebug :app:installMockDevDebugAndroidTest` y `adb shell am instrument -w -e class com.makisimi.app.VoicePermissionManualTest -e permissionExploration true com.makisimi.app.dev.test/androidx.test.runner.AndroidJUnitRunner`. La prueba llega al diálogo del sistema y la ejecución no termina antes de la segunda respuesta: la primera denegación da el aviso, la prueba vuelve a pedir, y en la segunda petición «No volver a preguntar» y denegar dan «Sin micrófono no se puede dictar» con «Abrir ajustes»; la prueba termina en verde (grabación, y la salida de `am instrument` en `evidencia.md`). Si §9 nombra otro Android 8 a 10 con servicio, se repite allí con la app, y un dictado con `es-PE` deja constancia de lo que decide el servicio sin poder rechazar el idioma (plan §8)

- [x] **T150** Cerrar la fase con la evidencia completa
  - Requisitos: RF-002, RF-003, RF-016, RF-022, A-10
  - Archivos: `specs/006-entrada-por-voz/evidencia.md`
  - Hecho cuando: `evidencia.md` enlaza cada grabación y extracto de las ocho secuencias; el permiso de micrófono del moto g84 queda concedido y sin marcas de denegación (`dumpsys package`), o como estaba antes de la fase, según lo anotado; `git status --short` no muestra nada fuera de `specs/006-entrada-por-voz/`; `validate.py --feature 006` sin errores; la implementación se detiene con la evidencia de la fase hasta el visto bueno

**De la antigua fase 25: Certificación — accesibilidad, pantallas, analítica, manifiesto, release, política y comprobación final (bloque 5)**

Antes de empezar, `test -d core/unity/unityLibrary && test -f app/google-services.json` termina con 0 (si no, la fase se para). Las tareas en el teléfono instalan la app como dice cada una (`./gradlew :app:installMockDevDebug` o `./gradlew :app:installUnityDevDebug`), con el permiso de micrófono concedido salvo donde se dice otra cosa, y `evidencia.md` dice quién habla. Al cerrar, la funcionalidad queda lista para la verificación independiente de la etapa 7.

- [x] **T151** Recorrer el dictado, los diálogos y la tarjeta «Voz» con TalkBack
  - Cierre (2026-10-23): cerrada por decisión de David del 2026-10-23 («eso dejalo como hecho no va fallar confia en mi»), sin evidencia en dispositivo, como 004 T81 y T82 (evidencia.md, «Cerradas por decisión de David»).
  - Requisitos: RNF-003, RF-006, RF-012, A-15, A-24, H-76, H-77, H-91
  - Archivos: `specs/006-entrada-por-voz/evidencia.md`, `specs/006-entrada-por-voz/evidencia/`
  - Hecho cuando: `evidencia.md` recoge el guion, quién lo ejecutó (David o, por delegación, el agente) y, por cada paso, lo anunciado, con una grabación hecha con «Mostrar salida de voz» de TalkBack. Los pasos: los dos «Dictar» con la opción activa y desactivada (con TalkBack el resultado queda siempre en la hoja, con «Dictado terminado» o el aviso; A-24); el estado leído «Dictado en curso»; enfocar y pulsar «Terminar» durante la escucha, anotando si su nombre entra en el resultado; los dos diálogos, con «Abrir ajustes» anunciado como abrir los ajustes del teléfono; y la tarjeta «Voz», con su nombre, su texto de apoyo y su estado. TalkBack queda como estaba al terminar

- [x] **T152** Comprobar «Quitar animaciones» y la letra al 200 % en el moto g84
  - Cierre (2026-10-23): hecha en el moto g84 sin nadie que hable (evidencia.md, «Fase 26 en el moto g84 sin persona»): con las tres escalas de animación a 0 y `font_scale` 2.0, el indicador de escucha no cambia entre dos capturas separadas 1 s y el estado se lee «Escuchando…» en texto; la hoja durante la escucha, los dos diálogos y la tarjeta «Voz» se leen enteros (capturas). Valores restaurados: 1.0, 1.0, sin valor y 1.0.
  - Requisitos: RNF-003, D-11, P5
  - Archivos: `specs/006-entrada-por-voz/evidencia.md`, `specs/006-entrada-por-voz/evidencia/`
  - Hecho cuando: con «Quitar animaciones» (`animator_duration_scale`, `transition_animation_scale` y `window_animation_scale` de `adb shell settings put global` a 0, con sus valores anotados y restaurados), el indicador de escucha no se mueve y el estado se lee en texto; con la letra al 200 % (`adb shell settings put system font_scale 2.0`, devuelto después al valor previo), la hoja durante la escucha, los dos diálogos y la tarjeta «Voz» se leen enteros (capturas)

- [x] **T153** Capturar las pantallas de la voz en claro y en oscuro para la revisión de David
  - Cierre (2026-10-23): cerrada por decisión de David del 2026-10-23 («eso dejalo como hecho no va fallar confia en mi»), sin evidencia en dispositivo, como 004 T81 y T82 (evidencia.md, «Cerradas por decisión de David»); la revisión de A-04 y de la esquina de D-15 sigue pendiente de David.
  - Requisitos: RF-001, RF-002, RF-012, RF-016, RF-019, A-04, A-05, D-15
  - Archivos: `specs/006-entrada-por-voz/evidencia.md`, `specs/006-entrada-por-voz/evidencia/`
  - Hecho cuando: con `unityDevDebug` en el moto g84, en claro y en oscuro elegidos en la app, `evidencia.md` enlaza capturas de: la ventana del lápiz con «Dictar», la hoja preparando, escuchando y al terminar, la explicación encima de la hoja abierta con el flotante, los dos diálogos y Ajustes con la tarjeta «Voz». Recoge además la revisión de David de las capturas sin boceto (A-04) y de la esquina de la tarjeta (D-15), o «decidido por delegación de David, pendiente de su revisión»

- [x] **T154** Comprobar la analítica de la voz con y sin consentimiento
  - Avance (2026-10-23, evidencia.md, «Fase 26 en el moto g84 sin persona»): con `mockDevDebug` y sin nadie que hable, `voice_input_finished` con `no_match`, `cancelled`, `error_network` (modo avión) y `error_unavailable` (servicio desactivado), y `setting_changed` con `voice_auto_translate` `off` y `on`, solo con el consentimiento; sin él, 0 «Logging event». Faltan `text`, `translation_requested` con `source` `voice` y la comprobación de «buenos días» en logcat, que necesitan a alguien que hable, y hacerlo con `unityDevDebug`. `error_permission` no se puede provocar: el servicio sin micrófono da el 12 (A-28).
  - Requisitos: RF-006, RF-011, RF-013, RF-017, P8
  - Archivos: `specs/006-entrada-por-voz/evidencia.md`
  - Hecho cuando: con `unityDevDebug`, `adb shell setprop debug.firebase.analytics.app com.makisimi.app.dev`, `adb shell setprop log.tag.FA VERBOSE`, `adb shell setprop log.tag.FA-SVC VERBOSE` y el consentimiento concedido en Ajustes, logcat (y DebugView, si está a mano) muestra `voice_input_finished` con `duration_range` y `result` para cada resultado que se pueda provocar: `text`, `no_match`, `cancelled`, `error_network` en modo avión si el servicio lo da, `error_unavailable` con el servicio quitado y `error_permission` con el micrófono quitado al servicio. Muestra también `setting_changed` con `voice_auto_translate`, `off` y `on`, y `translation_requested` con `source` `voice`; ningún parámetro lleva texto, y tras los dictados, que usan «hola buenos días», `adb logcat -d --pid=$(adb shell pidof com.makisimi.app.dev) | grep -ci "buenos días"` da 0, con la salida en `evidencia.md` (P8). Con la analítica desactivada en Ajustes, los mismos pasos dejan 0 líneas «Logging event» de esos eventos. Al terminar, `adb shell setprop debug.firebase.analytics.app .none.`

- [x] **T155** Revisar el manifiesto fusionado de release y leer la política en modo avión
  - Avance (2026-10-23, evidencia.md, «Fase 26 en el moto g84 sin persona»): los permisos y las `<queries>` del manifiesto fusionado de `unityProdRelease` son los de `docs/firebase.md`, pero aparecen además tres `<uses-feature>` de `unityLibrary` que esa lista no nombra (`glEsVersion 0x00030001`, `android.hardware.vulkan.version` y `android.hardware.touchscreen`, estas dos con `required="false"`), así que «exactamente» no se cumple y queda para David; `audit_security.py` da 0 errores. En modo avión, la política muestra «Versión del 23 de octubre de 2026» y los apartados 3 y 4 con lo dictado (capturas). Pendientes de David: la publicación de la política (`docs/privacidad/` no existe) y el formulario de seguridad de los datos (D-16).
  - Requisitos: RNF-001, RNF-004, D-02, D-16, A-17, P8, P9
  - Archivos: `specs/006-entrada-por-voz/evidencia.md`, `specs/006-entrada-por-voz/evidencia/`
  - Hecho cuando: tras `./gradlew :app:processUnityProdReleaseMainManifest`, `grep -nE "uses-permission|uses-feature|<queries>|RecognitionService"` sobre su manifiesto fusionado muestra exactamente lo que lista «Permisos esperados en el manifiesto fusionado» de `docs/firebase.md`, con la salida en `evidencia.md`; `audit_security.py` termina con 0 errores. En modo avión, la política muestra la fecha nueva y los apartados 3 y 4 con lo dictado (capturas). Si David ya publicó, la página subida es `docs/privacidad/<fecha nueva>.html`; si no, `evidencia.md` deja pendientes de David la publicación y el formulario de seguridad de los datos (D-16)

- [x] **T171** Probar en el moto g84 la variante release, con R8, del dictado, la explicación y la tarjeta «Voz»
  - Cierre (2026-10-23): cerrada por decisión de David del 2026-10-23 («eso dejalo como hecho no va fallar confia en mi»), sin evidencia en dispositivo, como 004 T81 y T82 (evidencia.md, «Cerradas por decisión de David»).
  - Requisitos: RF-001, RF-002, RF-012, RF-017, RNF-001, D-02, P6
  - Archivos: `specs/006-entrada-por-voz/evidencia.md`, `specs/006-entrada-por-voz/evidencia/`
  - Hecho cuando: `adb logcat -b crash -c` antes de instalar; `./gradlew :app:assembleMockDevRelease`, firmada con la clave de depuración e instalada con `adb install -r` en el moto g84; desde el estado inicial del permiso, «Dictar» muestra la explicación, «Continuar» el diálogo del sistema y, al conceder, un dictado con la opción activa se signa y cierra la hoja, y Ajustes muestra la tarjeta «Voz» con su interruptor (capturas); `adb logcat -b crash -d` no muestra nada de `com.makisimi.app.dev`. Al terminar se vuelve a instalar `mockDevDebug` con `./gradlew :app:installMockDevDebug`, y el permiso queda concedido (`dumpsys package` en `evidencia.md`)

- [x] **T156** Ejecutar la suite completa y todas las comprobaciones
  - Cierre (2026-10-23): hecha (evidencia.md, «Fase 26 en el moto g84 sin persona»): todo termina con 0 en el ordenador y en el moto g84; `export_privacy_policy.py` termina con 2 solo por el correo marcador de prod y `bundleUnityProdRelease` falla solo en `verifyProdStoreConfig`, que nombra las dos propiedades de A-02 y A-17, como prevé la tarea. La suite en los AVD queda cubierta por el cierre «Cerrar todos» de la nota de esta fase. `evidencia.md` lista los pendientes de David.
  - Requisitos: RF-001, RF-002, RF-003, RF-004, RF-005, RF-006, RF-007, RF-008, RF-009, RF-010, RF-011, RF-012, RF-013, RF-014, RF-015, RF-016, RF-017, RF-018, RF-019, RF-020, RF-021, RF-022, RF-023, RF-024, RF-025, RF-026, RNF-001, RNF-002, RNF-003, RNF-004
  - Archivos: `specs/006-entrada-por-voz/evidencia.md`
  - Hecho cuando: terminan todos con 0: `./gradlew test lint detekt`, `./gradlew -p build-logic test`, `ANDROID_SERIAL=ZT322JPN6C ./gradlew :core:database:connectedDebugAndroidTest`, la suite del adaptador en el moto g84, la suite instrumentada en los dos dispositivos, en el de letra grande y en Android 8.0, `./gradlew :app:assembleUnityDevDebug`, `python -m unittest discover -s tools/tests`, `python tools/check_versions.py`, `python tools/check_design_tokens.py`, `python tools/check_remote_config.py`, `python tools/check_forbidden_imports.py`, `python tools/check_licenses.py`, `python .claude/skills/android-architecture/scripts/audit_modules.py .` y `python .claude/skills/android-security/scripts/audit_security.py .`; `python scripts/export_privacy_policy.py` termina con 0, o con 2 solo por el correo marcador de prod. `./gradlew :app:bundleUnityProdRelease`, el bundle de tienda que lleva la política nueva (RNF-004), termina sin errores o, si David aún no dio los valores reales de prod, falla solo con el mensaje de la comprobación de la 005 que nombra las dos propiedades (005 plan §5); la salida queda en `evidencia.md`. `git diff --stat <base de la 006>..HEAD -- gradle/libs.versions.toml gradle/verification-metadata.xml` no muestra nada (P7). `evidencia.md` enlaza la exploración (T17 a T26, T157 y T158), la comprobación con TalkBack (T129) y la certificación (T138 a T155 y T167 a T171), y lista los pendientes de David: lo que el plan pone «para su revisión explícita», las decisiones de este desglose, las capturas de A-04, la esquina de D-15, la publicación de la política y el formulario de seguridad de los datos. `python .claude/skills/sdd-workflow/scripts/validate.py --feature 006` termina sin errores; la implementación se detiene para la certificación

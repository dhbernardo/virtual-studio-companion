# Evidencia 006: Entrada por voz

## Fase 1

### T01: entrada y nombres de la 004 y la 005 (2026-10-23)

- **La base de la 006:** `09abb1eed35bc3c8e0a0f46dca71daada929efaa` (`docs(specs): approve the 006 spec, plan and tasks by delegation`).
- **Confirmación de David:** el 2026-10-23 pidió seguir con la 006 en modo rápido («si continuemos con la 006 con el mismo modo rapido»). La confirmación explícita del parche 1.1.2 de P8 y de la redacción de A-07 y A-21 quedó pendiente de su revisión hasta el 2026-10-24, cuando David Bernardo aprobó todo lo decidido por delegación; la constitución marca desde entonces 1.1.2 como aprobada por él.
- **Modo rápido:** por petición de David, en las fases 1 y 2 se escribe el código y las pruebas sin ejecutar Gradle, las pruebas, lint ni detekt. Las condiciones 1 y 4 de la entrada (estado de la 004, la 005 y la 012, y la suite en verde sobre `develop`) no se ejecutaron en esta pasada; la 004 y la 005 están cerradas según el registro del proyecto.
- **Condición 5:** `test -d core/unity/unityLibrary && test -f app/google-services.json` terminó con 0.

Las tres comprobaciones que no deben imprimir nada (salida vacía):

```text
$ while read -r n; do git grep --untracked -qwF -e "$n" -- app core feature scripts tools || echo "FALTA $n"; done < specs/006-entrada-por-voz/evidencia/t01-nombres.txt
$ for f in feature/settings/presentation/src/main/res/values/legal_privacy_policy.xml scripts/export_privacy_policy.py tools/check_licenses.py app/src/androidTest/assets/legal/privacy_policy.txt app/src/test/kotlin/com/makisimi/app/ConsentChainTest.kt; do test -f "$f" || echo "FALTA $f"; done
$ git grep -nw "pulse" -- core/designsystem/src/main
```

El sitio de «Voz» en `AppSettingsScreen`:

```text
AppSettingsScreen.kt:35: * «Apariencia», «Avatar», «Voz» de la 006 (entre «Avatar» y «Privacidad», D-18), «Privacidad» y «Acerca de». Los
AppSettingsScreen.kt:68:            // Aquí entra «Voz» de la 006 (D-18)
```

El ajuste del `font_scale` real en `SettingsTestSupport.kt` es la clase **`SystemFontScale`**, con `set(scale: Float)` y `restore()` (líneas 250 a 269). Ese nombre sustituye en la T125 y la T126 a «el ajuste del `font_scale` real de `SettingsTestSupport`». Ningún otro nombre cambió.

## Fase 2

### T14: el manifiesto fusionado (pendiente)

En el modo rápido no se ejecuta Gradle, así que el extracto de `processMockDevReleaseMainManifest` queda pendiente para el cierre de la fase (T16). Se espera que, frente a «Permisos esperados en el manifiesto fusionado» de `docs/firebase.md`, solo aparezcan tres elementos nuevos, todos del manifiesto de `:core:speech`: `RECORD_AUDIO`, `android.hardware.microphone` con `required="false"` y la consulta de `android.speech.RecognitionService`.

## Fases 3 y 4: exploración del servicio real (pendiente)

En el modo rápido solo se escribe el código de la exploración: `ExplorationActivity`, `ExplorationSession` y `SpeechExplorationTest` en `core/speech/src/androidTest/`, con un método por grupo de pasos del guion de D-03 (T18 a T25, T157 y T158). La lista de servicios de cada dispositivo (T17), las medidas en el moto g84 con alguien que hable, los extractos de logcat y la decisión de los plazos (T26) quedan pendientes. Mientras tanto, el dominio usa los valores provisionales del plan: 5 s hasta listo, 5 s de gracia tras «Terminar» o los 30 s y 300 ms antes de recrear el reconocedor.

Cada método se lanza con `ANDROID_SERIAL=ZT322JPN6C ./gradlew :core:speech:connectedDebugAndroidTest -Pandroid.testInstrumentationRunnerArguments.class=com.makisimi.core.speech.SpeechExplorationTest#<método> -Pandroid.testInstrumentationRunnerArguments.speechExploration=true`, y lo que registra se lee con `adb logcat -d -s MakiExploration`. El argumento `attempts` cambia el número de intentos de los métodos que repiten (por ejemplo, `attempts=1` para cada medida en frío de `tiempoHastaListo`).

## Fases 6 y 7: plazos, permiso y cableado del dominio (pendiente)

En el modo rápido se escriben el código y las pruebas de la T35 a la T41 y de la T43 a la T48 sin ejecutar Gradle. Los plazos usan los valores provisionales del plan mientras la T26 sigue pendiente: 5 s hasta listo (`DICTATION_READY_TIMEOUT_MILLIS`), 30 s de escucha, 5 s de gracia y 300 ms antes de repetir (`DICTATION_RETRY_DELAY_MILLIS`). `DictateUseCase` registra con `AppLogger` las operaciones `readyTimeout` y `serviceError:<código>`, con el componente `DictateUseCase`. Quedan pendientes los rojos de las pruebas de regresión (T37, «un inesperado tras estar listo no se reintenta», y T46), la salida de `KoinGraphTest` sin `TimeSource.WithComparableMarks` en `handBuilt` (T45) y los cierres con la suite (T42 y T49). La T48 añade además `AppConfigRepository` y `SpeechRecognitionGateway` a los tipos externos con los que `KoinGraphTest` verifica `settingsDomainModule`, porque los casos de uso nuevos de Ajustes los piden.

## Fase 8: el sistema de diseño (pendiente)

En el modo rápido se escriben el código y las pruebas de la T50 a la T55 sin ejecutar Gradle ni dispositivos: el icono `mic`, `MakiMotion.pulse` y `MakiListeningIndicator`, `MakiAnnouncer`, la sobrecarga de `MakiTextField` con `TextFieldValue`, `readOnly` y `showKeyboardOnFocus`, y `confirmClickLabel` en `MakiConfirmDialog`. Quedan pendientes los rojos de cada prueba nueva, `audit_animations.py` sobre `core/designsystem` (T51), `check_design_tokens.py`, `:app:compileMockDevDebugKotlin` (T55) y el cierre del bloque 3 (T56): `MakiComponentsTest` en el moto g84, `maki_x86_64_api36` y `maki_x86_64_api26`, con los casos del foco sin teclado como puerta, y el plan B de §8 si `showKeyboardOnFocus` no se respeta en alguno. Los casos del teclado se omiten con `assumeTrue` si el dispositivo no lo muestra al tocar el campo editable, y las aserciones negativas esperan 1,5 s fijos tras ese control positivo.

## Fase 9: pruebas con el puerto fijado y el traductor preparado

### T59: funciones de `TranslateViewModel`

Con el recuento de la T59 (`awk '/^public class TranslateViewModel/,/^}/' … | grep -cE "^\s+((public|private|internal|override) )*fun "`), la base de la fase da 19 y, con la espera del inicio en `PendingTranslation`, 16. La ejecución de `TranslateViewModelTest` y de `detekt` queda pendiente por el modo rápido; `TranslateViewModelTest.kt` no se toca.

### Pendiente de la fase

La T57 a la T61 se escriben sin ejecutar Gradle ni dispositivos. Quedan pendientes los rojos de las pruebas nuevas, la ejecución de `SettingsTestSupportTest` y de las seis clases de la T159 en una sola invocación, la búsqueda de la T160 (al escribirla no imprime nada), lo que deja instalado `connectedAndroidTest` en el moto g84 (D-05, T57) y el cierre de la fase con la suite en los dos dispositivos (T62).

## Fases 10 y 11: el controlador del dictado en la JVM (pendiente)

En el modo rápido se escriben el código y las pruebas de la T63 a la T66, de la T68 a la T72 y la T161 sin ejecutar Gradle ni dispositivos. `DictationController` lleva el dictado desde el toque hasta su resultado o su aviso, con un canal de «Terminar» nuevo en cada dictado, la espera con TalkBack (`DICTATION_SCREEN_READER_DELAY_MILLIS`, 700 ms provisionales hasta la comprobación con TalkBack, H-92) y la secuencia del permiso; hasta conocer la opción observada, el resultado no traduce solo. La petición del permiso al sistema (`RequestPermission`) llega con la T91. Pruebas nuevas no fijadas por el plan: «el parcial que no cabe se recorta al techo sin aviso», «Terminar escuchando pide el final al servicio», «sin TalkBack no hay espera», «Continuar sin la explicación abierta no hace nada», «Dictar con la hoja abierta con el lápiz no cambia lo que pide el campo» y «sin la voz ofrecida Dictar no hace nada». `TranslateViewModel` pasa de 16 a 17 funciones con `dictate()`. Quedan pendientes los rojos de cada prueba nueva y los cierres con la suite y `:app:assembleMockDevDebug` en el moto g84 (T67 y T73).

## Fases 12 y 13: «Dictar», la hoja durante la escucha y el resultado en el campo (pendiente)

En el modo rápido se escriben el código y las pruebas de la T74 a la T80 y de la T82 a la T87, con la T162, sin ejecutar Gradle ni dispositivos. `InputUi` gana `dictateVisible`, `canDictate`, `isDictating` y `quietFocus`, y `ComposerUi`, `fieldFocus` y `dictation`, así que `ComposerSheet` recibe la voz por `toComposer()`. `TranslateInput` lleva un `TextFieldValue` propio con los textos que mandó y aún no le volvieron, para que un eco que llega un fotograma tarde no pierda una letra (H-35). `isKeyboardVisible()` pasa a `ComposeTestRule`, para usarse también con `launchApp`, y `TranslatorTestSupport` gana `waitForDictate()` y `assertKeyboardStaysHidden()`, con una espera fija de 1,5 s (H-63); `VoiceTestSupport` gana `disableVoiceAutoTranslate()`. Hasta la T88, un resultado recortado no se traduce solo pero aún no avisa. Pruebas nuevas no fijadas por el plan: «alCientoTreintaYAlDoscientosLaVentanaDelLapizConDictarSeVeEnteraEncimaDeLaPildora» (`FontScaleTest`, T76). `TranslateViewModel` pasa de 17 a 18 funciones con `applyDictation`. Quedan pendientes los rojos de cada prueba nueva y los cierres con la suite en los dispositivos (T81 y T89).

## Fases 14 y 15: el permiso en la app (pendiente)

En el modo rápido se escriben el código y las pruebas de la T90 a la T94, la T163 y de la T96 a la T99 sin ejecutar Gradle ni dispositivos. `confirmRationale` emite `DictationOutcome.RequestPermission`, que el ViewModel convierte en el efecto `RequestMicrophonePermission`; dos pruebas del controlador de la T69 pasan a esperar esa petición antes del aviso o del diálogo. La petición vive en `rememberMicrophonePermissionRequest` de `voice/MicrophoneRationale.kt`, junto a `LocalMicrophoneRationale`, y la Route solo la llama, para no alargarla. `VoiceDialogs` lleva los dos diálogos con `MakiConfirmDialog` y se compone después de la hoja. `VoiceTestSupport` gana `FakePermissionDialog` (el `ActivityResultRegistry` falso, que contesta en el siguiente mensaje del hilo principal las respuestas que pone cada caso y, al conceder, da el permiso al fake), `showWithFakePermission(scenario)`, que vuelve a poner el contenido como `showAppReadingTheme`, con el tema claro y sin la puerta de arranque, el `FakeExternalAppLauncher` en las sustituciones y `RealPermissionSpeechGateway`. Pruebas nuevas no fijadas por el plan: «la respuesta del permiso llega al controlador» y «Continuar llega al controlador y emite el efecto de pedir el permiso» (`TranslateViewModelVoiceTest`), «conLaExplicacionAbiertaSeVeElDialogoDelMicrofono» y «conLaDenegacionDefinitivaSeVeElDialogoDeAjustes» (`TranslateScreenTest`) y «dosDenegacionesTerminanEnElDialogoDeAjustes» (`VoicePermissionManualTest`). `TranslateViewModel` sigue con 18 funciones. Quedan pendientes los rojos de cada prueba nueva, la ejecución manual de la T99 en el moto g84 y en `maki_x86_64_api26` y los cierres con la suite en los dispositivos (T95 y T100).

## Fases 16 y 17: fallos del servicio, disponibilidad, motor sin listo, recorte e interrupciones (pendiente)

En el modo rápido se escriben el código y las pruebas de la T101 a la T105, la T164, la T88 y de la T107 a la T110 sin ejecutar Gradle ni dispositivos. La Route manda `ScreenStarted` en `ON_START` y `ScreenStopped` en `ON_STOP` y en el `onDispose` de un `DisposableEffect`; `ScreenStopped` cancela la escucha, y cerrar la hoja la cancela dentro de `setComposerOpen(false)`, para que cada rama de `onIntent` siga siendo una sola llamada. El resultado recortado avisa con `Trimmed(limit)` desde `applyDictation`. `canTranslate` y `canClear` ya llevaban `!isDictating` desde la T80, así que la T109 solo añade sus pruebas. `TranslatorVoiceTest` gana `waitForNotice` (con el plazo de `PHRASE_TIMEOUT_MILLIS`, porque los avisos van en cola), `listenWithPartial`, `assertNoDictateAnywhere` y `loadFakeEngine`, que carga `FakeSignAvatarGateway` y su `GatewayEngineAvailabilityMonitor` como `CatalogEngineStatesTest` y que `@After` deshace; `launchWithVoice` devuelve el `ActivityScenario`. `TranslateViewModel` sigue con 18 funciones. Quedan pendientes los rojos de cada prueba nueva y los cierres con la suite en los dispositivos (T106 y T111).

## Fases 18 y 19: accesibilidad de la escucha y la tarjeta «Voz» (pendiente)

En el modo rápido se escriben el código y las pruebas de la T112 a la T116, la T165 y de la T118 a la T123 y la T166 sin ejecutar Gradle ni dispositivos. Con `clearAndSetSemantics`, el texto visible del estado («Preparando…» o «Escuchando…») sale del árbol de accesibilidad, así que las esperas de la fase del dictado pasan a mirar «Terminar», deshabilitado hasta que el servicio escucha (`isDictationPreparing` e `isDictationListening` en `TranslatorTestSupport`), y `preparandoMuestraElEstadoEnLaHoja` (`TranslateScreenTest`) comprueba «Dictado en curso» en lugar de «Preparando…»: es el contrato que cambia la T112, no una espera. Los avisos retenidos salen con `onVoice`, que copia el estado del controlador y que la recogida de los resultados llama antes de tratar cada uno, para que lo retenido salga antes de lo que da el final; `TranslateViewModel` pasa a 19 funciones, una menos que el límite de detekt. El anuncio de «Dictado terminado» lo pone la Route con un contador y un `LaunchedEffect`, que reinicia los 2 s con cada anuncio, y TalkBack lo lee `ObserveScreenReader`, en `voice/ScreenReader.kt`. La prueba de la T114 termina el dictado con «No te escuché bien», para que el orden de los dos avisos no dependa de la T115; la de la NoSigns con la opción activa espera desde la T115 el anuncio antes del aviso. En Ajustes, `Loaded.voiceAutoTranslate` tiene `null` por defecto, así que las construcciones de la 005 no cambian, y `SettingsViewModelTest` usa por defecto un servicio de voz sin servicio. `SettingsTestSupport` gana `relaunch`, que cierra la Activity y la vuelve a lanzar con las mismas sustituciones, para «tras reiniciar» (T122). Pruebas nuevas no fijadas por el plan: «un resultado sin recortar anuncia Dictado terminado una vez», «un dictado que termina con un aviso no anuncia Dictado terminado» y «con TalkBack activo la escucha se pide tras la espera y el resultado no se traduce solo» (`TranslateViewModelVoiceTest`), y «alVolverAAjustesSinServicioLaTarjetaVozDesaparece» (`SettingsTest`). Quedan pendientes los rojos de cada prueba nueva, los de caracterización de las T122, T123 y T166, y los cierres con la suite en los dispositivos (T117 y T124).

## Fase 20: letra grande, tiempos y TalkBack (pendiente)

En el modo rápido se escriben las pruebas de la T125 a la T128 sin ejecutar Gradle ni dispositivos. Los textos del estado no están en el árbol de accesibilidad (`clearAndSetSemantics`, T112), así que la escala de la hoja se comprueba en el texto de «Terminar», y el estado se da por entero si sus límites recortados miden lo que el nodo y quedan dentro de la hoja. Si la hoja o la explicación se maquetaron antes de recibir la escala, la prueba cancela el dictado (o cierra la explicación con «Ahora no»), recrea la Activity y vuelve a empezar; en `TranslatorVoicePermissionTest`, tras recrear, vuelve a poner el diálogo del permiso falso. `millisUntilNode(start, until)` es una extensión de `ComposeTestRule` (las clases de la voz usan `createEmptyComposeRule`) y busca en las ventanas de `WindowInspector`, así que las dos pruebas de tiempo se saltan por debajo de la API 29; la cota solo se comprueba con `Build.MODEL == "moto g84 5G"` y las medidas van a logcat con la etiqueta `MakiVoiceTiming`. El calentamiento de la T127 es un dictado con el «Dictar» flotante, que deja la hoja abierta sin teclado. Quedan pendientes los rojos de caracterización, las medidas en `evidencia.md` (T127 y T128), la comprobación con TalkBack (T129) y el cierre del bloque 4 en los cuatro dispositivos (T130).

## Fase 21: política de privacidad y documentos (pendiente)

En el modo rápido se escriben el texto, las pruebas y los documentos de la T131 a la T136 sin ejecutar Gradle ni dispositivos; `python scripts/export_privacy_policy.py` reescribió la referencia y terminó con 2 solo por el correo marcador de prod, y `python tools/check_licenses.py`, con 0. Las dos fechas de la política son el 2026-10-23, el día del texto final (T131 y T132). Las páginas de la ayuda de Play Console consultadas para el formulario de seguridad de los datos están en el commit de la T134. Quedan pendientes los rojos de las pruebas nuevas, las pruebas de Python y el cierre de la fase (T137).

### T132: el apartado 10 frente al manifiesto fusionado (pendiente)

En el modo rápido no se ejecuta Gradle, así que la salida de `grep -nE "uses-permission|uses-feature|<queries>"` sobre el manifiesto fusionado de `mockDevRelease`, tras `./gradlew :app:processMockDevReleaseMainManifest`, queda pendiente para el cierre de la fase (T137); el que hay en `app/build/` es del 2026-10-23 a las 14:06, anterior a `:core:speech`. Por los manifiestos de origen se espera: `INTERNET`, `ACCESS_NETWORK_STATE` y `WAKE_LOCK` (`:core:analytics`), `RECORD_AUDIO`, `android.hardware.microphone` con `required="false"` y la consulta de `android.speech.RecognitionService` (`:core:speech`), la consulta de `market://` (`:app`) y el permiso interno `DYNAMIC_RECEIVER_NOT_EXPORTED_PERMISSION`, que añade AndroidX. El apartado 10 nombra Internet, el estado de la red, mantener el teléfono activo y el micrófono; la cámara la nombraba ya la 005 (plan 005, §3, apartado 10) para la foto de un texto, que ningún manifiesto pide todavía: queda para la revisión de David.

## Cierre del código (2026-10-23)

Tras la pasada en modo rápido, la suite se ejecutó y se arregló: `./gradlew test lint detekt` en verde (1043 ejecuciones JVM, 0 fallos, 3 saltadas); en el moto g84, `:app:connectedMockDevDebugAndroidTest` 399 pruebas, 0 fallos y 2 saltadas, `:core:speech:connectedDebugAndroidTest` 25, 0 fallos y 15 saltadas (`SpeechExplorationTest`, sin `speechExploration=true`), y `:core:database:connectedDebugAndroidTest` 17, 0 fallos. `./gradlew :app:assembleUnityDevDebug` compila; `check_forbidden_imports.py`, `audit_modules.py`, `audit_security.py` y `audit_animations.py core/designsystem` terminan con 0; `git diff --stat 09abb1e -- gradle/libs.versions.toml gradle/verification-metadata.xml` no muestra nada, y ninguna instrumentada concede ni revoca permisos. A petición de David, lo que necesita una persona hablando, la certificación o los emuladores pasa a la fase 26 de `tasks.md`.

### T14 y T132: el manifiesto fusionado de `mockDevRelease`

Tras `./gradlew :app:processMockDevReleaseMainManifest`, `grep -nE "uses-permission|uses-feature|<queries>|RecognitionService"`:

```text
16:    <queries>
23:            <action android:name="android.speech.RecognitionService" />
27:    <uses-permission android:name="android.permission.INTERNET" />
28:    <uses-permission android:name="android.permission.ACCESS_NETWORK_STATE" />
29:    <uses-permission android:name="android.permission.WAKE_LOCK" />
30:    <uses-permission android:name="android.permission.RECORD_AUDIO" />
31:    <uses-feature
39:    <uses-permission android:name="com.makisimi.app.dev.DYNAMIC_RECEIVER_NOT_EXPORTED_PERMISSION" />
```

La `<uses-feature>` es `android.hardware.microphone` con `android:required="false"`, y `<queries>` lleva además la de `market://`. Frente a lo esperado, solo entran los tres elementos de `:core:speech`. El apartado 10 de la política nombra Internet, el estado de la red, mantener el teléfono activo y el micrófono; la cámara quedó pendiente de la revisión de David, que aprobó el apartado el 2026-10-24 (la 007 lo reescribió sin pedir el permiso de cámara).

### T127 y T128: las medidas en el moto g84

De `adb logcat` con la etiqueta `MakiVoiceTiming`, en la suite instrumentada del cierre:

```text
«Preparando…»: [26, 27, 25, 27, 27] ms, mediana 27 ms, en moto g84 5G
cada parcial: [10, 10, 10, 9, 10] ms, mediana 10 ms, en moto g84 5G
```

## Exploración en el moto g84 (2026-10-23, T17 a T26)

Habló David Bernardo, de 19:51 a 20:19, en el moto g84 5G (`ZT322JPN6C`, Android 15). La app de prueba (`speech-debug-androidTest.apk`) se instaló con `adb install -r -t -g` y cada método se lanzó con `adb shell am instrument -w -e speechExploration true -e class com.makisimi.core.speech.SpeechExplorationTest#<método> com.makisimi.core.speech.test/androidx.test.runner.AndroidJUnitRunner`, sin Gradle, para no chocar con los emuladores. Lo de abajo es lo que dio `adb logcat -s MakiExploration` en cada paso (solo tiempos, códigos, nombres de claves y longitudes; ningún texto, P8); el búfer de logcat del teléfono se reescribió después con otras ejecuciones y no se conservó el extracto en bruto.

### T17 (moto g84) y T18: servicio y paso 2

- `voice_recognition_service` = `com.google.android.tts/com.google.android.apps.speech.tts.googletts.service.GoogleTTSRecognitionService`; `versionName` de `com.google.android.tts`: `googletts.google-speech-apk_20260914.02_p2.986315744` (la de sistema, `20240805.01_p0.659565918`). También está `com.google.android.as/com.google.android.apps.miphone.aiai.app.AiAiSpeechRecognitionService` (`V.41.playstore.oemfull.843410720`). Los AVD siguen pendientes (T17).
- `listoSinErrorNueve`, diciendo «prueba de exploración»: 3 de 3 avisan de listo sin el 9 (127, 67 y 70 ms) y terminan en `results` (36, 37 y 28 caracteres), códigos `[]`. Orden: ready, beginning, partial…, endOfSpeech, (partial), results.

### T19: pasos 3 y 4

- `tiempoHastaListo`: en caliente 126, 57, 64, 67 y 77 ms; en frío tras `am force-stop com.google.android.tts`, 357 y 317 ms; tras reiniciar el teléfono, 636 ms. El peor, 636 ms, frente a los 5 s del plazo.
- `terminarAlcanzaElReconocedor`, con David hablando seguido: cinco «Terminar» a los 2 s de listo, final tras la petición en 131, 139, 128, 156 y 163 ms (todos `Final`, menos de 1 s). El de los 30 s **no se pudo provocar**: dos veces el servicio cerró solo por fin del habla (a unos 6 y 11 s de listo); en otra escucha con habla continua (paso 6) siguió 19 s sin cerrar.

### T20: pasos 5 a 7

- `codigosEnModoAvion` (`cmd connectivity airplane-mode enable`, y `disable` al terminar): `es-PE`, ready 124 ms y **12** a 158 ms; `es`, ready 61 ms y **12** a 65 ms. `SpeechErrorCodes` daba `LanguageRejected`: contradecía A-12 y A-13 (sin red, el aviso del idioma en vez del de conexión). Lo resuelve A-26.
- `idiomaSueltoYNoAdmitido`: `es` se acepta (ready 124 ms, parciales durante 19 s, códigos `[]`); `tlh` **no se rechaza** (ready 78 ms y `results` con 67 caracteres, códigos `[]`), así que no hay orden de rechazo forzado que anotar. En los pasos 5 y 15 el 12 llega después de listo; en el 11, sin listo.

### T22: pasos 8 y 9

- `erroresTempranosYTardios`: sin hablar, 3 de 3 ready y el 7 a 3,5 a 6,7 s; hablando, 3 de 3 ready y parciales hasta el fin de la ventana de 20 s. Ningún error antes de listo ni en los 3 s tras el final.
- `recrearEnElActo`, sin voz: `cancelThenDictate` 0 de 10 con 8 o 5 sin espera y 0 de 10 con 300 ms; `forcedFallback` (`tlh` y luego `es`) 0 de 10 sin espera y 0 de 10 con 300 ms (cada escucha con `tlh` acaba en 7 hacia los 5,2 s).

### T23 y T157: pasos 10 y 11

- `conOtrosUsosDelMicrofono`: con el dictado de Gboard abierto, ready 98 ms y 7 a 5,2 s (ningún 8 ni 9); con música, ready 107 ms y parciales sin parar 20 s (hasta 268 caracteres), sin final ni error. No contradice A-13 (silencio → RF-007).
- `conElInterruptorDePrivacidad`: el primer intento desde los ajustes rápidos no lo bloqueó (`dumpsys sensor_privacy`, estado 2); con `adb shell cmd sensor_privacy enable 0 microphone` (estado 1), ready 109 ms y 7 a 5,2 s, como silencio. Desbloqueado al terminar (estado 2).
- `servicioSinMicrofono`: `pm revoke com.google.android.tts android.permission.RECORD_AUDIO` da **12** a 367 ms, sin listo (no el 9). Devuelto con `pm grant`: `granted=true`, `GRANTED_BY_ROLE`.

### T24: pasos 12 y 13

- `talkBackDuranteLaEscucha`: antes, `enabled_accessibility_services`=null y `accessibility_enabled`=0 (restaurados). En tres intentos el servicio cerró solo por fin del habla a 4,3, 3,7 y 11 s, con resultado (15, 15 y 88 caracteres), antes de que David pulsara «Terminar» con TalkBack: «entra / no entra» **sin comprobar**; pasa a T129 y T151 con la app real.
- `clavesDeLosParciales` (de las escuchas de los pasos 2, 6 y 10): cada parcial trae `android.speech.extra.UNSTABLE_TEXT`, `current_locale` y `results_recognition`; los primeros, `results_recognition` de longitud 0 y la cola de 4 a 10; después la cola de 0 a 24, y la estable puede bajar (182 → 176; 54 → 46). El final trae `confidence_scores`, `current_locale` y `results_recognition`, sin cola. Lo resuelve A-27.

### T25 y T158: pasos 14 y 15

- `silencioTrasListo`: 3 de 3 ready y el 7 a 5 102, 5 116 y 5 096 ms; nunca el 6.
- `conRedLenta`: **no provocable**, no hubo forma práctica de limitar la red del moto. Con la red normal, de `endOfSpeech` a `results`, 137, 125 y 106 ms (paso 2); sin red, el 12 al momento (paso 5). La T26 decide la gracia con la T19.
- `servicioDesactivado` (`pm disable-user --user 0 com.google.android.tts`): el sistema reasigna `voice_recognition_service` a `com.google.android.as/…AiAiSpeechRecognitionService`; `isRecognitionAvailable` verdadero, ready 751 ms y **12** a 2,5 s. Con `pm enable`, `voice_recognition_service` no vuelve solo y se restauró con `settings put secure voice_recognition_service com.google.android.tts/…GoogleTTSRecognitionService`.

**Estado final del teléfono:** modo avión 0; interruptor de privacidad desbloqueado (2); `com.google.android.tts` activo con `RECORD_AUDIO` concedido; `voice_recognition_service` el original; TalkBack apagado y la accesibilidad como estaba.

### T26: los plazos y los dos cambios de David

Con la regla fija de la T26 (por delegación de David, con su aprobación del 2026-10-24), los tres plazos se mantienen: listo, 636 ms × 1,5 = 954 ms ≤ 5 s; gracia, 163 ms × 1,5 = 244,5 ms ≤ 5 s (sin red lenta ni final de 30 s medibles); recrear, 0 de 10 con 8 o 5 con 300 ms. D-03 del plan recoge los quince pasos.

David Bernardo decidió el 2026-10-23, él mismo y no por delegación, lo que la exploración contradecía:

- **A-26, «Mirar si hay red»:** con el 12 o el 13, el adaptador mira si la red activa tiene `NET_CAPABILITY_INTERNET`; sin red, `SpeechFailure.Network` (aviso de conexión, `error_network`, sin respaldo a `es`); con red, A-12 como antes. `SpeechErrorCodes.toFailure(code, isOnline)` sigue puro y `NetworkStatus` es la costura. `ACCESS_NETWORK_STATE` entra en el manifiesto de `:core:speech`, y el fusionado de `mockDevRelease` (`./gradlew :app:processMockDevReleaseMainManifest`, `grep -nE "uses-permission|uses-feature|<queries>|RecognitionService"`) es el mismo que en la T14: `INTERNET`, `ACCESS_NETWORK_STATE` (una vez), `WAKE_LOCK`, `RECORD_AUDIO`, la característica del micrófono, la consulta de `RecognitionService` y `DYNAMIC_RECEIVER_NOT_EXPORTED_PERMISSION`; nada nuevo frente a `docs/firebase.md`. Queda para la revisión de David que, con red, el servicio sin micrófono (12 sin listo) acabe en «no reconoce español» y no en el aviso de A-23.
- **A-27, «Estable + provisional»:** el parcial es `results_recognition` seguido de `UNSTABLE_TEXT`, con un solo espacio si los dos tienen texto; el final sigue siendo solo `results_recognition`. Un parcial con solo la cola cuenta como listo (A-11) y, sin final con texto, el último parcial con su cola es el resultado (RF-025).

## Certificación en el moto g84 con David (2026-10-23)

Ejecutó y habló David Bernardo, de 20:20 a 21:55, en el moto g84 5G (`ZT322JPN6C`, Android 15), con el servicio de voz real (`com.google.android.tts/…GoogleTTSRecognitionService`). La app era `mockDevDebug` compilada de `7fe9733`/`3b4a643`; las secuencias del permiso usaron la de `4159128` + `63f9f1a`. Las grabaciones son de `adb shell screenrecord` con «Mostrar toques» (`adb shell settings put system show_touches 1`); al cerrar esta sesión **sigue en 1** (`adb shell settings get system show_touches`), así que el teléfono aún no está como antes en ese ajuste. La evidencia no recoge lo dicho más allá de las frases de prueba fijas (P8); las grabaciones sí muestran en pantalla lo que David leyó en voz alta en la T139.

Los tiempos de la T139, la T168 y la T140 se sacaron de los fotogramas con `ffmpeg -ss <inicio> -t <duración> -i <vídeo> -vf "fps=10,…,drawtext=…%{pts\:hms}…,tile=8x3"` en una carpeta temporal fuera del repositorio; los tiempos son del vídeo (screenrecord graba con fotogramas variables, así que la resolución es de unos 100 ms). Los toques se ven por «Mostrar toques».

### T99 (parte del moto g84): la prueba manual con el diálogo real

`./gradlew :app:installMockDevDebug :app:installMockDevDebugAndroidTest` y `adb shell am instrument -w -e class com.makisimi.app.VoicePermissionManualTest -e permissionExploration true com.makisimi.app.dev.test/androidx.test.runner.AndroidJUnitRunner` a las 20:26: `OK (1 test)`, 16,4 s, con dos «No permitir» de David; las marcas finales del permiso, `USER_SET|USER_FIXED`. Dos intentos previos fallaron por la prueba (la regla no encontraba jerarquía Compose mientras el diálogo del sistema tapaba la app), corregido en `63f9f1a`. Grabación [t99-permiso-moto_g84.mp4](evidencia/t99-permiso-moto_g84.mp4) y salida [t99-permiso-moto_g84.txt](evidencia/t99-permiso-moto_g84.txt). **Falta la parte de `maki_x86_64_api26`** (primer diálogo del sistema con captura y la persona denegando dos veces, la segunda con «No volver a preguntar»), así que la T99 sigue abierta.

### T145: secuencias 1 y 2

- **Secuencia 1:** con la hoja abierta por el «Dictar» flotante, la explicación «Dictar con el micrófono» aparece encima de la hoja ([t145-explicacion-moto_g84.png](evidencia/t145-explicacion-moto_g84.png)); «Continuar» abre el diálogo del sistema; «No permitir» da el aviso «Sin micrófono no se puede dictar»; un nuevo «Dictar» vuelve a mostrar la explicación.
- **Secuencia 2** (seguida de la 1, sin reinstalar): la segunda negativa da el diálogo «Sin micrófono no se puede dictar» con «Abrir ajustes» y «Cerrar» ([t145-sin-microfono-moto_g84.png](evidencia/t145-sin-microfono-moto_g84.png)); `dumpsys package` muestra `USER_SET|USER_FIXED`. «Abrir ajustes» abre la ficha de Maki Simi; allí, Permisos → Micrófono → «Preguntar siempre»; de vuelta, «Dictar» muestra la explicación y «Continuar» el diálogo del sistema de tres opciones.

### T146: secuencias 3 y 4

- **Secuencia 3:** un doble toque rápido en «Continuar» abre un solo diálogo del sistema; «Mientras la app está en uso» empieza la escucha sola; David dijo «hola cómo estás», la hoja se cerró y el avatar signó (opción «Traducir al terminar de dictar» activa). El teclado no apareció en ningún momento.
- **Secuencia 4:** dos negativas, el permiso concedido en los ajustes del teléfono y, de vuelta, «Dictar» escucha sin explicación ni diálogo del sistema; el campo mostró «Hola cómo estás». Grabación [t146-secuencia4-moto_g84.mp4](evidencia/t146-secuencia4-moto_g84.mp4).

### T147: secuencias 5 y 6

- **Secuencia 5:** «Solo esta vez» deja dictar; con la app 1,5 min en segundo plano el sistema lo retira (`granted=false`, `ONE_TIME`); el siguiente «Dictar» muestra la explicación, no el diálogo de ajustes.
- **Secuencia 6:** en Android 15 el diálogo del sistema **no se cierra tocando fuera**, solo con Atrás; tocar fuera de la explicación de la app tampoco la cierra. Con Atrás, dos cierres seguidos dan «Sin micrófono no se puede dictar» con «Abrir ajustes» (A-10). El sistema no lo cuenta como negativa: las marcas quedan sin `USER_SET` ni `USER_FIXED`. Lo recoge la fila A-30 de las aclaraciones.

### T148: secuencia 7

Con el diálogo del sistema abierto, `adb shell pidof com.makisimi.app.dev` → 16009 y `adb shell run-as com.makisimi.app.dev kill 16009`; David concedió («Mientras la app está en uso»). El permiso quedó concedido (`granted=true`, `USER_SET`), pero la app no se recreó: el teléfono quedó en el lanzador y sin proceso. **La respuesta no llega** y la escucha no empieza (RF-022 se cumple). Al abrir la app, «Dictar» escucha directamente, sin explicación ni diálogo. Por la regla de la T148, A-10 y §6 de la spec y D-05 del plan pasan a «la respuesta se pierde» (el permiso sí queda concedido en el sistema), con su fila A-31, por delegación de David, con su aprobación del 2026-10-24.

### T138: los cuatro dictados

Permiso concedido; «Dictar» visible con el servicio del moto g84.

| Caso | Grabación | Lo que se ve |
|------|-----------|--------------|
| Flotante, opción activa | [t138-1-flotante-activa.mp4](evidencia/t138-1-flotante-activa.mp4) | «hola buenos días» se signa y la hoja se cierra |
| Hoja, opción activa | [t138-2-hoja-activa.mp4](evidencia/t138-2-hoja-activa.mp4) | igual |
| Flotante, opción desactivada | [t138-3-flotante-desactivada.mp4](evidencia/t138-3-flotante-desactivada.mp4) | la frase queda en el campo con el cursor al final y sin teclado, y «Traducir» la signa; al terminar, el teclado se abre un instante y se cierra (defecto, A-33) |
| Hoja, opción desactivada | [t138-4-hoja-desactivada.mp4](evidencia/t138-4-hoja-desactivada.mp4) | queda en el campo, sin teclado, y «Traducir» la signa |

David vio apagarse el indicador verde del micrófono al terminar cada dictado. Después de los dictados, `adb logcat -d --pid=<pid de pidof com.makisimi.app.dev> | grep -ci "buenos días"` → **0**, y con «buenos dias» → **0**: lo dictado no llega a logcat (P8).

### T139: más de 30 s y más de 300 caracteres

Grabación [t139-largo.mp4](evidencia/t139-largo.mp4), opción activa, David leyendo un texto largo. De los fotogramas:

- El vídeo empieza con la escucha ya en «Escuchando…» y el campo vacío (0/300); el primer parcial sale a 0,5 s. **El toque de «Dictar» no está en la grabación**, así que el inicio de la escucha no se puede fijar desde los fotogramas: fue antes de 0,0 s.
- El contador llega a **300/300 hacia los 19 s** y la escucha **sigue** («Escuchando…», «Terminar» activo) hasta los 28,2 s: el corte **no** lo dio el límite de 300 caracteres.
- El final llega entre 28,2 y 28,3 s, sin ningún toque en pantalla: la hoja deja de escuchar, el campo queda con 300/300 y sale «Se recortó el texto a 300 caracteres» **una vez**. No se traduce: la hoja sigue abierta y el avatar en reposo hasta que David toca «Traducir» a los 53 s.
- Si el corte fue el de los 30 s, la escucha empezó hacia −1,7 s; los fotogramas no lo pueden confirmar ni descartar (tampoco descartan un fin del habla del servicio). Lo que sí se ve es que el final no esperó a ningún toque y llegó con habla en curso. El final en menos de 1 s tras los 30 s **no se puede medir** con esta grabación.
- A 28,4–28,5 s el teclado se abre un instante y se cierra (A-33), también con la opción activa cuando el resultado no se traduce.

### T168: «Terminar», «Cancelar», números y puntuación

Grabación [t168-casos.mp4](evidencia/t168-casos.mp4). De los fotogramas: la opción **estaba activa** hasta los 61 s, cuando David la desactivó en Ajustes (se ve el interruptor); los casos con la opción desactivada son los de después.

- **«Terminar» con habla a medias:** toque en «Terminar» a 15,8 s, 2,8 s después de que la hoja pasara a «Escuchando…» (13,0 s), con el habla en curso; el resultado se aplica (la hoja se cierra y el avatar signa) a 16,1 s: **unos 0,3 s**. En el caso del principio del vídeo, toque a 1,5 s y resultado a 1,8 s (también unos 0,3 s; su inicio no está grabado). Los dos son con la opción activa; «Terminar» no depende de la opción.
- **«Cancelar»:** con la opción activa, toque a 29 s y el campo vuelve a «prueba» intacto a 30 s; con la opción desactivada, toque a 79,4 s y el campo vuelve al borrador de antes de dictar a 79,5–79,6 s.
- **«Cancelar» y «Dictar» seguidos:** «Dictar» a 81,0 s, 1,6 s después del «Cancelar»; «Preparando…» a 81,1 s y «Escuchando…» a 81,2 s, sin ningún aviso de ocupado. Lo mismo a 29–31 s.
- **Números y puntuación:** «tengo 20 años. ¿Y tú?» llega como «tengo 20 años y tú»: el «20» en cifras y **sin punto ni signos de interrogación**; el servicio no puntúa (la app pasa el texto tal cual; A-32). La coma que se ve en el campo la escribió David con el teclado (73–74 s).
- Entre 99 y 105 s el servicio da «No te escuché bien, inténtalo de nuevo» y el borrador no cambia.
- Con la opción desactivada, al terminar cada dictado (69, 88 y 108 s) el teclado se abre un instante y se cierra (A-33).

### T140: Inicio, pantalla y hoja

Grabación [t140-interrupciones.mp4](evidencia/t140-interrupciones.mp4). Las capturas que pide la tarea son fotogramas de esta grabación. El borrador de partida **no era «Hola»**: en los dos primeros casos era «prueba, tengo 20 años y tú» (frases de prueba de la T168) y en los tres de la hoja, el campo vacío. De los fotogramas:

| Interrupción | Momento | Lo que queda |
|--------------|---------|--------------|
| Inicio | toque a ~2 s, con un parcial en el campo | a 7 s, de vuelta desde Recientes: la hoja abierta, sin escuchar, con el borrador de antes (26/300) |
| Apagar la pantalla | a ~21 s, con parciales en el campo | a 26 s, tras desbloquear: la hoja abierta, sin escuchar, con el borrador de antes (26/300) |
| Gesto en la hoja | arrastre del asa a 38,7–39,0 s | la hoja se cierra y el avatar queda en reposo; al reabrirla (43 s) el campo está vacío, como antes de dictar |
| Velo | toque en el velo a 47,6 s | la hoja se cierra a 47,8 s; al reabrirla (52 s) el campo está vacío |
| Atrás | toque en Atrás a 58,0 s | la hoja se cierra a 58,1 s; la grabación no la vuelve a abrir |

En los cinco la escucha se corta (como vio David). **El indicador del micrófono:** en cada dictado sale la píldora verde unos 3,5 s y luego se reduce a un punto que, a la resolución de la grabación, deja de verse aunque la escucha siga; así que su apagado exacto en cada interrupción **no se puede afirmar desde los fotogramas**. Lo que sí se ve es que después de cada interrupción no hay píldora ni punto, y que el siguiente dictado vuelve a encender la píldora. El campo con «Hola» de la tarea no se reprodujo tal cual.

### T170: la muerte del proceso (la llamada, por decisión de David)

«borrador» en el campo, «Dictar», «hola…», Inicio y `adb shell am kill com.makisimi.app.dev` (pid 16658, muerto); al volver, el campo dice «borrador» ([t170-borrador-tras-kill-moto_g84.png](evidencia/t170-borrador-tras-kill-moto_g84.png)). La llamada entrante, en pantalla completa y en aviso emergente, no se probó (hace falta otro teléfono): la cierra la decisión de David de abajo.

### T141: modo avión, Gboard, otra app grabando y alarma

- **Modo avión:** `adb shell cmd connectivity airplane-mode enable` (`settings get global airplane_mode_on` → 1); «Dictar» sigue visible y sale el aviso de conexión (A-26, `7fe9733`). Al terminar, `disable` → 0. Grabación [t141-avion.mp4](evidencia/t141-avion.mp4) y captura [t141-avion.png](evidencia/t141-avion.png).
- **Gboard:** con el foco en el campo y el teclado visible, tocar «Dictar» oculta el teclado y la escucha funciona. [t141-gboard.mp4](evidencia/t141-gboard.mp4).
- **Otra app grabando:** la Grabadora de Motorola (`com.motorola.audiorecorder`) grabando con Maki Simi delante: «No te escuché bien. Inténtalo de nuevo.» (A-13, silencio); el borrador no cambia. Sin grabación propia.
- **Alarma:** un temporizador de 15 s (`adb shell am start -a android.intent.action.SET_TIMER … SKIP_UI`) que suena durante la escucha: el dictado sigue escribiendo, sin aviso. [t141-alarma.mp4](evidencia/t141-alarma.mp4).

### T142: privacidad, auriculares y servicio sin micrófono

- **Interruptor de privacidad bloqueado** (`adb shell cmd sensor_privacy enable 0 microphone`, estado 1): al tocar «Dictar» **no** aparece el diálogo de desbloqueo del sistema (el micrófono lo usa el servicio, no la app); sale «No te escuché bien»; «prueba» sigue en el campo. Desbloqueado (estado 2), «Dictar» funciona. [t142-privacidad.mp4](evidencia/t142-privacidad.mp4). Lo recoge A-29.
- **Auriculares Bluetooth** de David: un dictado que termina con el texto. [t142-bluetooth.mp4](evidencia/t142-bluetooth.mp4).
- **Micrófono quitado al servicio** (`adb shell pm revoke com.google.android.tts android.permission.RECORD_AUDIO`) con el de Maki Simi concedido: sale «El servicio de voz no responde», **no** el aviso de A-23, porque el servicio no informa el 9 (da el 12, como en la T157); sin «Abrir ajustes». Permiso devuelto con `pm grant`: `dumpsys package com.google.android.tts` → `granted=true`, `GRANTED_BY_ROLE`. [t142-servicio-sin-mic.mp4](evidencia/t142-servicio-sin-mic.mp4) y [t142-servicio-sin-mic.png](evidencia/t142-servicio-sin-mic.png). Lo recoge A-28.

### T143: sin servicio de voz

Con `com.google.android.tts` y `com.google.android.as` desactivados (`adb shell pm disable-user --user 0 <paquete>`; `query-services` de `android.speech.RecognitionService` vacío), el moto g84 hace de dispositivo sin servicio:

- con la app en segundo plano y de vuelta, «Dictar» ya no se ve (RF-001; [t143-sin-dictar.png](evidencia/t143-sin-dictar.png));
- en Ajustes, la tarjeta «Voz» no se ve, y vuelve al restaurar los servicios y volver (RF-012, A-17);
- con la app en primer plano, quitar el servicio y tocar «Dictar» da «Este teléfono no tiene reconocimiento de voz» y «Dictar» desaparece (RF-026; [t143-tras-aviso.png](evidencia/t143-tras-aviso.png)).

Al terminar, los dos paquetes activos (`pm enable`) y `voice_recognition_service` con su valor anterior (`com.google.android.tts/…GoogleTTSRecognitionService`). El dispositivo sin servicio de §9 es este mismo moto con los servicios desactivados; la tarjeta y «Dictar» ocultos están además cubiertos por las pruebas con el puerto falso (T164, T121 y T166).

**Estado del teléfono al terminar la sesión:** el servicio de voz original, sin modo avión (0), el micrófono desbloqueado (2), el micrófono del servicio concedido y el de Maki Simi concedido; «Mostrar toques» sigue en 1.

### Cerradas por decisión de David sin evidencia en dispositivo (2026-10-23)

David Bernardo escribió el 2026-10-23, él mismo: «eso dejalo como hecho no va fallar confia en mi». Se refería a: dictar con el avatar real antes de que esté listo y mientras signa (T167), una llamada entrante durante el dictado (la parte de la llamada de la T170), los recorridos con TalkBack (T129 y T151), las capturas en claro y en oscuro para su revisión (T153) y el dictado con la variante release (T171). Por esa decisión, como las T81 y T82 de la 004, esas tareas se marcan hechas **sin evidencia en dispositivo**. El «entra / no entra» de TalkBack de la T24, que la exploración pasó a la T129 y la T151, queda cerrado con ellas por la misma decisión. Con la T153 quedan también sin capturas la revisión de A-04 y de la esquina de D-15, que siguen pendientes de David; con la T129, la constante de espera de TalkBack sigue en 700 ms sin medir.

## Fase 26 en el moto g84 sin persona (2026-10-23)

Lo hizo el agente en el moto g84 5G (`ZT322JPN6C`, Android 15), con `mockDevDebug`, sin nadie que hablara y con los emuladores cerrados. Las partes de los AVD o del S24 las cubre el cierre «Cerrar todos» de la nota de la fase 26 de `tasks.md` (`ef70272`).

Antes de empezar se anotaron estos ajustes del teléfono:

- `window_animation_scale` y `transition_animation_scale`: 1.0; `animator_duration_scale`: sin valor;
- `font_scale`: 1.0; `show_touches`: 0; `airplane_mode_on`: 0;
- `enabled_accessibility_services`: null; `accessibility_enabled`: 0;
- `voice_recognition_service`: el de `com.google.android.tts`.

### Suites y comprobaciones (T21, T26, T144, T156)

Esta orden terminó con `BUILD SUCCESSFUL`:

```text
ANDROID_SERIAL=ZT322JPN6C ./gradlew test lint detekt :app:connectedMockDevDebugAndroidTest :core:speech:connectedDebugAndroidTest :core:database:connectedDebugAndroidTest :core:datastore:connectedDebugAndroidTest --continue
```

| Suite | Pruebas | Fallos | Saltadas |
|---|---|---|---|
| JVM, con `:core:datastore` (T26) | 1055 | 0 | 3 |
| `:app` | 402 | 0 | 2 |
| `:core:speech` (T21) | 32 | 0 | 15 |
| `:core:database` | 17 | 0 | — |

- En `:app` se saltan `VoicePermissionManualTest` (falta `permissionExploration=true`) y un `assumeTrue` de `StageErrorPopupTest` (la tarjeta centrada queda bajo el teclado).
- En `:core:speech` se salta `SpeechExplorationTest` (falta `speechExploration=true`).
- `:core:datastore` no tiene pruebas instrumentadas.

Los extractos de logcat de la exploración (T17 a T20) se perdieron, porque otras ejecuciones reescribieron el búfer del teléfono. Su resumen está en «Exploración en el moto g84».

T156, el resto:

| Comprobación | Resultado |
|---|---|
| `./gradlew -p build-logic test` | 0 |
| `./gradlew :app:assembleUnityDevDebug` | 0 |
| `python -m unittest discover -s tools/tests` | 0 |
| `check_versions.py`, `check_design_tokens.py`, `check_remote_config.py`, `check_forbidden_imports.py`, `check_licenses.py` | 0 |
| `audit_modules.py .` | 0 (26 módulos, 0 errores) |
| `audit_security.py .` | 0 (371 archivos, 0 errores) |
| `audit_animations.py feature/translate` | 0 |
| `python scripts/export_privacy_policy.py` | 2, solo por el correo marcador (`contacto@example.com`) |
| `git diff --stat 09abb1e..HEAD -- gradle/libs.versions.toml gradle/verification-metadata.xml` | vacío (P7) |
| `./gradlew :app:bundleUnityProdRelease` | falla solo en `:app:verifyProdStoreConfig`, como se espera |

El mensaje de `verifyProdStoreConfig`:

```text
El bundle de tienda de prod necesita makisimi.prod.privacyPolicyUrl y makisimi.prod.contactEmail con valores reales; hoy: makisimi.prod.privacyPolicyUrl es el marcador https://example.com/maki-simi/privacidad; makisimi.prod.contactEmail es el marcador contacto@example.com. Ponlos en gradle.properties o con -P.
```

T144 y T169: el teléfono está como antes y `git status --short` solo muestra `specs/006-entrada-por-voz/`. Las grabaciones y capturas de las dos fases están enlazadas en «Certificación en el moto g84 con David».

### T152: sin animaciones y con la letra al 200 %

Se pusieron a 0 las tres escalas de animación (`window_animation_scale`, `transition_animation_scale` y `animator_duration_scale`, con `adb shell settings put global`) y la letra a 2.0 (`adb shell settings put system font_scale 2.0`). Después se abrió la app y se tocó «Dictar» sin hablar.

- **La hoja durante la escucha** ([t152-escuchando-200-sin-animaciones.png](evidencia/t152-escuchando-200-sin-animaciones.png)): se leen enteros «Escuchando…», «Terminar» y «Cancelar». Las capturas a 1 s y a 2 s del toque son idénticas píxel a píxel, también en la zona del indicador: el indicador no se mueve.
- **La explicación** ([t152-explicacion-200.png](evidencia/t152-explicacion-200.png)): sale con el permiso quitado con `pm revoke`.
- **«Sin micrófono no se puede dictar»** ([t152-sin-microfono-200.png](evidencia/t152-sin-microfono-200.png)): sale tras dos «No permitir» en el diálogo del sistema.
- **La tarjeta «Voz»** ([t152-ajustes-voz-200.png](evidencia/t152-ajustes-voz-200.png)).

Todo se lee entero. En la suite de arriba pasan también en el moto g84 los casos de letra grande de la T123, la T125 y la T126, que ponen el `font_scale` real.

Al terminar:

- animaciones a 1.0, 1.0 y `animator_duration_scale` borrado (sin valor);
- `font_scale` a 1.0;
- el permiso con `pm clear-permission-flags … user-set user-fixed` y `pm grant`: `granted=true`, sin `USER_SET` ni `USER_FIXED`.

### T154: la analítica, la parte sin voz

Se pusieron `debug.firebase.analytics.app` a `com.makisimi.app.dev` y `log.tag.FA` y `log.tag.FA-SVC` a `VERBOSE`. Los pasos:

1. el interruptor «Traducir al terminar de dictar», apagado y encendido;
2. un «Dictar» sin hablar;
3. un «Dictar» con «Cancelar».

Extracto: [t154-analitica-moto_g84.txt](evidencia/t154-analitica-moto_g84.txt).

- **Sin consentimiento** («Compartir estadísticas de uso» apagado): 0 líneas «Logging event» y 4 «Event not sent since app measurement is disabled».
- **Con consentimiento:**
  - `setting_changed` con `voice_auto_translate`, `off` y `on`;
  - `voice_input_finished` con `no_match` (`5_15s`) y con `cancelled` (`lt_5s`);
  - en modo avión, `voice_input_finished` con `error_network`;
  - con `com.google.android.tts` y `com.google.android.as` desactivados, `voice_input_finished` con `error_unavailable`.

Ningún parámetro lleva texto.

**La parte con voz (2026-10-23, David hablando, `mockDevDebug` de 1505a25 y 58deedc, consentimiento concedido en Ajustes):** con `debug.firebase.analytics.app` y `log.tag.FA` en VERBOSE, David cambió «Traducir al terminar de dictar» y dictó «tengo veinte años. ¿Y tú?» con la opción activa (dos veces) y desactivada (una). `adb logcat -d -s FA:V FA-SVC:V`, solo nombres y parámetros:

```text
setting_changed        setting=voice_auto_translate, setting_value=off
setting_changed        setting=voice_auto_translate, setting_value=on
voice_input_finished   result=text, duration_range=lt_5s
translation_requested  text_length=13, source=voice, signs=7
voice_input_finished   result=text, duration_range=lt_5s
translation_requested  text_length=18, source=voice, signs=9
setting_changed        setting=voice_auto_translate, setting_value=off
voice_input_finished   result=text, duration_range=lt_5s
```

Ningún parámetro lleva texto, y `adb logcat -d | grep -ci "veinte años\|20 años\|y tú"` da 0: lo dictado no llega a logcat (P8). David vio los mismos eventos en DebugView de la consola de Firebase: `setting_changed` con `voice_auto_translate` y `off`, `voice_input_finished` y `translation_requested`. La T154 se cierra así. Se usó `mockDevDebug` en lugar de `unityDevDebug`: la analítica de la voz no depende del motor. `error_permission` no se puede provocar con este servicio, que da el 12 sin micrófono (A-28). En el mismo dictado, con `EXTRA_ENABLE_FORMATTING` pedido (58deedc), el servicio de Google del moto g84 **no** puso punto ni signos de interrogación: ignora la petición (A-32). Con la opción desactivada, el teclado no se abrió ni parpadeó al terminar (A-33, 1505a25).

Al terminar:

- el consentimiento, apagado de nuevo;
- `debug.firebase.analytics.app` en `.none.`, y `log.tag.FA` y `log.tag.FA-SVC` vacíos;
- los dos servicios activos (`pm list packages -d` no los muestra);
- `voice_recognition_service`, el original;
- modo avión, 0.

### T155: el manifiesto de `unityProdRelease` y la política en modo avión

Tras `./gradlew :app:processUnityProdReleaseMainManifest`, `grep -nE "uses-permission|uses-feature|<queries>|RecognitionService"`:

```text
16:    <queries>
23:            <action android:name="android.speech.RecognitionService" />
27:    <uses-permission android:name="android.permission.INTERNET" />
28:    <uses-permission android:name="android.permission.ACCESS_NETWORK_STATE" />
29:    <uses-permission android:name="android.permission.WAKE_LOCK" />
30:    <uses-permission android:name="android.permission.RECORD_AUDIO" />
31:    <uses-feature        (android.hardware.microphone, required="false")
39:    <uses-permission android:name="com.makisimi.app.DYNAMIC_RECEIVER_NOT_EXPORTED_PERMISSION" />
41:    <uses-feature android:glEsVersion="0x00030001" />
42:    <uses-feature        (android.hardware.vulkan.version, required="false")
45:    <uses-feature        (android.hardware.touchscreen, required="false")
```

Los permisos, la característica del micrófono y las `<queries>` de `market` y de `RecognitionService` son los de `docs/firebase.md`. Frente a esa lista sobraban las tres `<uses-feature>` de las líneas 41 a 45, que trae `unityLibrary` y no son de la 006. David decidió el 2026-10-23 añadirlas a `docs/firebase.md` como requisitos del avatar (la de OpenGL ES 3.1 es obligatoria), y con eso el manifiesto coincide con la lista. `audit_security.py` termina con 0 errores. La T155 se cierra.

Con el modo avión puesto (`cmd connectivity airplane-mode enable`; `airplane_mode_on` da 1), Ajustes → «Política de privacidad» muestra «Versión del 23 de octubre de 2026» y los apartados 3 («Lo que escribes, dictas o fotografías») y 4 («La voz»): [t155-politica-avion-1.png](evidencia/t155-politica-avion-1.png) y [t155-politica-avion-2.png](evidencia/t155-politica-avion-2.png). Después, `disable` (0).

La política no está publicada: `docs/privacidad/` no existe.

### Pendientes de David (T156)

- Lo que el plan pone «para su revisión explícita» y las decisiones tomadas por delegación en este desglose: la regla de los plazos de la T26, A-28 a A-33 y el plan B de §8.
- Las capturas de A-04 y la esquina de D-15. La T153 se cerró sin capturas.
- Los valores reales de A-02 y A-17: `makisimi.prod.privacyPolicyUrl` y `makisimi.prod.contactEmail`.
- La publicación de la política (`export_privacy_policy.py --publish`) y el formulario de seguridad de los datos (D-16).

### Estado del teléfono al terminar

- «Mostrar toques»: 0.
- Animaciones: 1.0, 1.0 y sin valor.
- `font_scale`: 1.0.
- Modo avión: 0.
- TalkBack apagado: `enabled_accessibility_services` null y `accessibility_enabled` 0.
- `voice_recognition_service`: el original.
- `mockDevDebug` instalada, con `RECORD_AUDIO` en `granted=true`.

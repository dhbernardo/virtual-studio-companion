# Certificación 002: Traductor

**Veredicto:** CONFORME
**Fecha:** 2026-10-19

<!-- Valores del veredicto: PENDIENTE, CONFORME o NO CONFORME. -->

## 1. Matriz de trazabilidad

Pruebas JVM (`./gradlew test`), instrumentadas con el motor simulado en un Motorola moto g84 5G (Android 15), en el AVD
`maki_x86_64_api36` (Android 16) y en el AVD `maki_x86_64_55in` (5,46", Android 16) (`connectedMockDevDebugAndroidTest`,
38/38 en cada uno, T27 y T28), y comprobaciones manuales con el motor real recogidas en [evidencia.md](evidencia.md).
Resultado de la ejecución de hoy (sección 2).

| Requisito | Escenario | Prueba automatizada | Resultado |
|-----------|-----------|---------------------|-----------|
| RF-001 | traducir una frase | `TranslateTextUseCaseTest` › envía el texto normalizado al motor; `TranslationReducerTest` › started fija la frase confirmada con las palabras del último análisis, sync con la frase nueva antes de started enlaza el análisis y started no pierde palabras ni señas; `TranslateViewModelTest` › traducir envía el texto y queda a la espera del inicio, started muestra la frase confirmada con sus señas previstas, al confirmar el inicio se vacía el campo y se cierra la hoja, la espera se abre antes de enviar la orden y un motor que confirma en la misma llamada cierra la hoja; `TranslatorFlowTest` › escribirEnLaHojaTraducirYVerLaFraseEnLaFranjaConElPrimerTramoResaltadoYLaHojaCerrada (dispositivo); manual con Lucía (evidencia, RF-001) | pasa |
| RF-002 | solo espacios | `TranslateViewModelTest` › con el campo en blanco traducir está deshabilitado y no se envía nada; `TextForEngineTest` › solo espacios tabulaciones y saltos de línea cuenta como blanco, la puntuación sola no es blanco; `TranslateTextUseCaseTest` › rechaza el texto en blanco sin llamar al motor | pasa |
| RF-003 | texto sin nada signable | `TranslationReducerTest` › NO_SIGNS a Play en reposo avisa sin señas y queda en reposo, NO_SIGNS a Play con otra frase en curso avisa y la frase continúa; `TranslateViewModelTest` › sin señas muestra el aviso conserva el texto del campo y vuelve a permitir traducir, sin señas la hoja sigue abierta, sin señas tras un tramo de la frase anterior la hoja sigue abierta con su texto; `TranslatorFlowTest` › sinSenasElAvisoSeVeDentroDeLaHojaAbierta (dispositivo, con «!!! ???») | pasa |
| RF-004 | pegar un texto demasiado largo | `TextLimiterTest` › recorta a máximo y dice cuántos quitó, no toca un texto dentro del límite; `ObserveTextLimitUseCaseTest` › lee el máximo de la configuración remota; `TranslateViewModelTest` › pegar más del máximo recorta y avisa con el máximo, teclear en el límite no avisa, el contador refleja el texto y el máximo; `AppConfigParserTest` › translate_max_chars inválido usa 300 y registra la clave; `TranslateScreenTest` › unAvisoSeMuestraDentroDeLaHojaAbierta (dispositivo) | pasa |
| RF-005 | resaltar «buenos» | `TranslationReducerTest` › span resalta solo el tramo en curso, completed quita el resaltado y conserva la frase; `PhraseSegmentsTest` › la palabra en curso lleva el estilo de resaltado y ninguna otra; `TranslatorFlowTest` › alTerminarLaFraseNoQuedaResaltado (dispositivo); manual con Lucía: «buenos» resaltada (evidencia, `unity-traducido.png`) | pasa |
| RF-006 | deletrear «David» | `PhraseSegmentsTest` › una letra en curso resalta la letra y mantiene la palabra deletreada marcada; `TranslationReducerTest` › un tramo de letra conserva la palabra deletreada; manual con Lucía: letra «D» y «v» de «David» (evidencia, `unity-velocidad-2x.png`, `unity-pausa.png`) | pasa |
| RF-007 | pausar en «días» | `ControlPlaybackUseCaseTest` › cada acción manda su orden; `TranslationReducerTest` › paused conserva el tramo y resumed continúa; `TranslateViewModelTest` › pausar muestra reanudar con el tramo en curso; `TranslateScreenTest` › enPausaElControlMuestraReanudar; `TranslatorControlsTest` › pausarMuestraReanudarYReanudarContinua (dispositivo); manual con Lucía (evidencia, `unity-pausa.png`) | pasa |
| RF-008 | detener a mitad | `TranslationReducerTest` › stopped vuelve al reposo sin tramo y conserva la frase; `TranslateViewModelTest` › detener conserva la frase confirmada y habilita repetir; `TranslatorControlsTest` › detenerDejaRepetirDisponible (dispositivo); manual con Lucía («Avatar en reposo», «Repetir») | pasa |
| RF-009 | repetir la última frase | `TranslateViewModelTest` › repetir vuelve a enviar la frase confirmada sin registrar analítica, sin frase anterior repetir está deshabilitado, repetir no toca la hoja; `TranslatorControlsTest` › repetirVuelveASignarLaFraseEntera (dispositivo); manual con Lucía | pasa |
| RF-010 | subir un paso durante la frase | `PlaybackSpeedTest` › next recorre los seis pasos en orden y de 2× vuelve a 0,5×; `SetPlaybackSpeedUseCaseTest` › guarda el paso elegido; `SyncEnginePreferencesUseCaseTest` › aplica la velocidad guardada al motor al arrancar y cada cambio antes de emitirla; `PreferenceCodecsTest` › la velocidad se guarda y se lee por su texto estable; `TranslateViewModelTest` › pulsar velocidad avanza un paso lo guarda y el botón lo muestra, cambiar la velocidad en pausa la guarda y conserva la pausa; `TranslatorControlsTest` › pulsarVelocidadPasaDe1xA1Punto25x (dispositivo); `TranslateScreenTest` › laVelocidadMediaSeMuestraComoCeroPuntoCincoPorEquis | pasa |
| RF-010 | de 2× vuelve a 0,5× | `PlaybackSpeedTest` (ciclo completo); `TranslateViewModelTest` › en 2× pulsar velocidad vuelve a 0,5×; manual con Lucía: 1× → 2× → 0,5× → 1× por el flotante (evidencia) | pasa |
| RF-011 | el motor rechaza la velocidad | `SyncEnginePreferencesUseCaseTest` › una velocidad rechazada vuelve a la anterior y registra un error no fatal sin texto; `TranslationReducerTest` › INVALID_VALUE a SetSpeed durante la frase no cambia la fase ni avisa; `TranslateViewModelTest` › velocidad rechazada no muestra ningún aviso | pasa |
| RF-012 | tocar «buenos» | `PlayWordUseCaseTest` › una palabra con seña o deletreada pide su tramo; `TranslateViewModelTest` › tocar una palabra con seña pide su tramo; `TranslationReducerTest` › started de la misma frase conserva palabras y señas aunque el último análisis sea de otro texto; `TranslatorFlowTest` › tocarUnaPalabraLaVuelveASignarSolaYLaFraseConservaSusMarcas (dispositivo) | pasa |
| RF-013 | tocar una palabra ignorada | `PlayWordUseCaseTest` › una palabra ignorada no envía nada; `TranslateViewModelTest` › tocar una palabra ignorada avisa sin cambiar la reproducción; `TranslateScreenTest` › tocarUnaPalabraIgnoradaEmiteWordTapped; `TranslatorFlowTest` › tocarUnaPalabraIgnoradaMuestraElAvisoYElAvatarSigueIgual (dispositivo, «你好») | pasa |
| RF-014 | vista previa de «Hola, buenos días David» | `AnalyzeTextUseCaseTest` › pide el análisis del texto normalizado; `TranslateViewModelTest` › la vista previa se pide 600 ms después de dejar de escribir, no se pide con el motor sin estar listo, la vista previa muestra palabras señas y duración, una velocidad nueva repite el análisis de la vista previa; `TranslatorPreviewTest` › laVistaPreviaMarcaDavidComoDeletreadaYResumeLasSenas (dispositivo, dentro de la hoja) | pasa |
| RF-015 | pasar a torso | `FramingTest` › next recorre cuerpo torso y cara y vuelve a cuerpo; `SetFramingUseCaseTest` › guarda el encuadre elegido; `SyncEnginePreferencesUseCaseTest` › aplica el encuadre guardado al motor; `TranslateViewModelTest` › pulsar encuadre pasa a torso lo guarda y el botón lo muestra, en cara pulsar encuadre vuelve a cuerpo; `TranslatorControlsTest` › pulsarEncuadrePasaATorso (dispositivo); manual con Lucía: torso y cara (evidencia) | pasa |
| RF-016 | escribir con el motor cargando | `ObserveTranslationUseCaseTest` › sin listo en quince segundos queda no disponible, un fallo antes de listo deja no disponible, con el motor listo la disponibilidad es lista, el plazo no se dispara si ready ya llegó; `TranslateViewModelTest` › con el motor cargando se escribe pero no se traduce; `TranslateScreenTest` › conElMotorCargandoSeLeeElAvatarSeEstaPreparandoYTraducirEstaDeshabilitado, conElMotorNoDisponibleSeLeeElAvatarNoEstaDisponible, conElMotorCargandoLosFlotantesEstanDeshabilitados | pasa |
| RF-017 | volver del catálogo durante una pausa | `ObserveTranslationUseCaseTest` › arranca con la foto del motor y pide el análisis de la frase en curso después de suscribirse, con el estado antes que el evento la frase nueva conserva análisis y señas; `TranslationReducerTest` › la foto del motor en pausa restaura frase tramo y fase; `TranslateViewModelTest` › restaura el texto escrito del estado guardado, restaura la hoja abierta del estado guardado; `TranslatorRestoreTest` › alVolverDelCatalogoElBorradorYLaPausaSeConservan (dispositivo) | pasa |
| RF-018 | limpiar mientras signa | `TranslateViewModelTest` › limpiar vacía el campo y la vista previa sin tocar la frase ni la reproducción | pasa |
| RF-019 | evento de traducción | `TrackTranslationUseCaseTest` › registra longitud señas y fuente, el evento no lleva el texto; `TranslateViewModelTest` › registra el evento al empezar la frase tras analysis y started sin el texto, con el estado antes que el evento registra una sola vez; `AnalyticsEventMapperTest` › translation_requested lleva text_length signs y source | pasa |
| RF-020 | abrir la hoja, escribir y cerrarla sin traducir | `TranslateViewModelTest` › abrir la hoja la deja abierta y cerrarla conserva el borrador, restaura la hoja abierta del estado guardado, cerrar la hoja mientras espera y confirmar el inicio vacía el borrador; `TranslatorKeyboardTest` › elLapizAbreLaHojaConElCampoEnfocadoYElTecladoYAlCerrarlaElBorradorSeConserva (dispositivo; el campo queda enfocado, el teclado aparece en los tres dispositivos, cerrar con «atrás» conserva el texto) | pasa |
| RF-021 | la sección mientras signa | `TranslateScreenTest` › sinFraseNoHayFranjaYElHuecoDelEscenarioOcupaLaSeccion, conFraseLaFranjaVaEncimaYLosCincoFlotantesYElLapizEstanPresentes; `TranslatorFlowTest` › laFraseSeVeEnLaFranjaSinDesplazarYLosFlotantesEstanVisibles; `SetAvatarBackgroundUseCaseTest` › pide al motor el color recibido; `StageViewModelTest` › un fondo nuevo llega al motor; manual con Lucía: flotantes y hoja encima del avatar real, fondo del tema, un solo anfitrión tras A-18 (evidencia) | pasa |
| RNF-001 | resaltado < 100 ms y recomposición acotada | `TranslateViewModelTest` › un tramo nuevo cambia solo el tramo en curso del estado; informe del compilador de Compose: `PhraseWord`, `HighlightedPhrase`, `PhraseStrip`, `FloatingControls` y `TranslateScreen` restartable + skippable con parámetros estables; sonda de latencia en el moto g84: 15 tramos, 13 por debajo de 100 ms con la sobrecarga del arnés incluida, mediana 75 ms, 204 ms solo en la primera aparición de la franja; `gfxinfo` p50 12 ms (evidencia, RNF-001) | cumple |
| RNF-002 | color más otro medio, región viva, 200 % | `PhraseSegmentsTest` › cada estilo distingue por color y por otro medio y fija texto y fondo del mismo par; `MakiThemeContrastTest` (pares `highlight*`); `TranslatorFlowTest` › laRegionVivaAnunciaLaPalabraEnCurso; `TranslateScreenTest` › losBotonesDeVelocidadYEncuadreDescribenSuValor; `FontScaleTest` › conFontScale2NingunTextoDeLaPantallaPrincipalQuedaRecortado, laFraseConfirmadaSeLeeCompletaAl200PorCiento, losFlotantesSiguenVisiblesAl200PorCiento (dispositivo) | cumple (recorrido con TalkBack pendiente de David; no automatizable) |
| RNF-003 | el texto no sale del dispositivo ni a registros | `TrackTranslationUseCaseTest` › el evento no lleva el texto; `SyncEnginePreferencesUseCaseTest` › el registro del rechazo no lleva texto; `TranslateViewModelTest` › ningún evento de analítica contiene el texto escrito; `FakeAnalyticsTracker` rechaza parámetros fuera de la lista; logcat completo con marcador y frase con tildes: 0 líneas de la app con el texto (evidencia, RNF-003) | cumple |
| RNF-004 | teclado en 5,5" y Android 10 | `TranslatorKeyboardTest` (dispositivo, tres dispositivos); manual con la hoja abierta en `maki_x86_64_55in`, `Pixel_4_-_API_29_-_10` y moto g84 (evidencia, RNF-004); con la hoja cerrada, `TranslatorFlowTest` › laFraseSeVeEnLaFranjaSinDesplazarYLosFlotantesEstanVisibles | cumple |
| Caso límite | doble toque en «Traducir» | `TranslateViewModelTest` › un segundo toque mientras espera el inicio se ignora aunque llegue el análisis, un tramo de la frase anterior durante la espera no cierra la hoja ni vacía el campo | pasa |
| Caso límite | saltos de línea o tabulaciones | `TextForEngineTest` › cambia saltos de línea y tabulaciones por espacios sin cambiar la longitud; `TranslateTextUseCaseTest` › envía el texto normalizado al motor; manual con Lucía: frase con Intro (evidencia, `unity-frase-tildes.png`) | pasa |
| Caso límite | solo emojis o puntuación | `TranslationReducerTest` › NO_SIGNS a Play en reposo avisa sin señas y queda en reposo; `TranslatorFlowTest` › sinSenasElAvisoSeVeDentroDeLaHojaAbierta | pasa |
| Caso límite | palabra de más de 40 letras | `PhraseSegmentsTest` › una palabra deletreada de 41 letras resalta cada letra por índice; `TranslatorPreviewTest` › unaPalabraDe41LetrasSeDeletreaEnLaVistaPrevia (dispositivo) | pasa |
| Caso límite | cambio de velocidad en pausa | `TranslateViewModelTest` › cambiar la velocidad en pausa la guarda y conserva la pausa; `SyncEnginePreferencesUseCaseTest` › manda la velocidad aunque el motor esté en pausa | pasa |
| Caso límite | error a mitad de la frase | `TranslationReducerTest` › un error sin orden conocida durante la frase avisa y vuelve al reposo sin tramo, un error sin orden conocida en reposo no cambia nada; `TranslateViewModelTest` › un fallo a mitad de frase muestra No se pudo completar la traducción y vuelve al reposo | pasa |
| Caso límite | tocar una palabra durante la reproducción | `TranslateViewModelTest` › tocar una palabra mientras signa pide su tramo; `TranslationReducerTest` › started de la misma frase conserva palabras y señas aunque el último análisis sea de otro texto | pasa |
| Caso límite | editar el campo mientras signa | `TranslateViewModelTest` › editar el campo no cambia la frase confirmada ni su resaltado | pasa |
| Caso límite | encuadre o velocidad con el motor en error | `TranslateViewModelTest` › elegir velocidad con el motor sin listo guarda la preferencia; `SyncEnginePreferencesUseCaseTest` › manda la orden aunque el motor no esté listo | pasa |
| Caso límite | límite remoto menor que el texto | `TranslateViewModelTest` › un límite menor que el texto marca el contador y deshabilita traducir | pasa |
| Caso límite | velocidad en 2× o encuadre en cara | `PlaybackSpeedTest`, `FramingTest`; `TranslateViewModelTest` › en 2× pulsar velocidad vuelve a 0,5×, en cara pulsar encuadre vuelve a cuerpo | pasa |
| Caso límite | sin señas con la hoja abierta | `TranslateViewModelTest` › sin señas la hoja sigue abierta; `TranslatorFlowTest` › sinSenasElAvisoSeVeDentroDeLaHojaAbierta | pasa |
| Caso límite | cerrar la hoja durante la espera del inicio | `TranslateViewModelTest` › cerrar la hoja mientras espera y confirmar el inicio vacía el borrador | pasa |
| Caso límite | «Detener» durante la espera y `Started` tardío | `TranslateViewModelTest` › detener durante la espera y recibir started después conserva la hoja y no registra | pasa |
| Caso límite | rotación con la hoja abierta | `TranslateViewModelTest` › restaura la hoja abierta del estado guardado (`composer_open` en `SavedStateHandle`); `RotationTest` › alGirarLaSuperficieSigueYReadySeEmiteUnaVez (dispositivo; el escenario) | pasa |
| Caso límite | frase de más de tres líneas | `FontScaleTest` › laFraseConfirmadaSeLeeCompletaAl200PorCiento (cada palabra con `performScrollTo()` dentro de la franja) | pasa |

## 2. Ejecución de la suite

Ejecutada hoy, 2026-10-19, sin caché (`--rerun-tasks`):

| Comando | Resultado |
|---------|-----------|
| `./gradlew test lint detekt --rerun-tasks` | BUILD SUCCESSFUL (1 min 2 s): 254 pruebas JVM en 17 módulos, 0 fallos (`:feature:translate:domain` 51, `:feature:translate:presentation` 52, `:core:signavatar` 43, `:core:signavatar-mock` 20, `:app` 18, `:feature:launch:domain` 13, `:feature:launch:presentation` 12, `:core:remoteconfig` 10, `:feature:stage:domain` 6, `:feature:stage:presentation` 6, `:core:analytics` 5, `:core:common` 5, `:core:datastore` 5, `:core:designsystem` 2, `:core:model` 2, `:core:testing` 2, `:core:ui` 2); lint y detekt sin errores |
| `./gradlew -p build-logic test --rerun-tasks` | BUILD SUCCESSFUL: 3 pruebas de TestKit, 0 fallos |
| `./gradlew :app:connectedMockDevDebugAndroidTest` | 38/38 en el moto g84, `maki_x86_64_api36` y `maki_x86_64_55in` (T27, 00:15–00:21); tras A-18, `TranslatorRestoreTest`, `MainActivityMockTest`, `FontScaleTest` y `RotationTest` de nuevo en verde en el moto g84 (11:28) |
| `./gradlew :app:assembleUnityDevDebug` | BUILD SUCCESSFUL con cada exportación (la tercera a las 12:46: APK de 116 098 974 B, manifiesto fusionado con `appCategory` = `productivity`); instalada en el moto g84 para la evidencia y las comprobaciones de la certificación |
| `./gradlew test lint detekt` tras `5b3eba0` (12:40) | BUILD SUCCESSFUL; `ReceiverClassTest` 1/1 en `unityDev`, `unityQa` y `unityProd`; `python -m unittest discover -s tools/tests` → 22 pruebas, OK |
| `python -m unittest discover -s tools/tests`, `tools/check_*.py`, `audit_modules.py`, `audit_security.py`, `validate.py --feature 002` | todos en 0 (T27 y de nuevo hoy en la sección 3) |
| Segunda pasada del verificador (13:00, sobre `5b3eba0`) | `./gradlew test detekt --no-build-cache` → 258 pruebas JVM, 0 fallos; lint al día sin errores; `connectedMockDevDebugAndroidTest` en el moto g84 → 39/39 (1 min 29 s); `tools/tests` 22/22; auditorías en 0 |
| `./gradlew :feature:translate:presentation:testDebugUnitTest` tras H-15 (`d016ada`) | `TranslateViewModelTest` en verde con la corrección de H-05 y con dos fallos («dos toques seguidos…») sin ella |
| `gradle/verification-metadata.xml` | sin cambios en toda la 002 |

## 3. Cumplimiento de la constitución

| Principio | Cumple | Evidencia |
|-----------|--------|-----------|
| P1 — puertos y adaptadores | sí | `python .claude/skills/android-architecture/scripts/audit_modules.py .` → 18 módulos analizados: 0 errores, 0 avisos; `:feature:translate:domain` es Kotlin puro y solo ve `:core:model` y `:core:common`; los tipos nuevos (`PlaybackSpeed.next`, `Framing.next`, `ENGINE_READY_TIMEOUT_MILLIS`) viven en `:core:model` |
| P2 — features sin conocerse | sí | `audit_modules.py` y `python tools/check_forbidden_imports.py` → sin imports de Unity ni de otra feature; el traductor recibe el escenario como hueco desde `MainNavHost` (D-18) y `:feature:stage` solo gana `SetAvatarBackgroundUseCase` a través del puerto (D-21) |
| P3 — Unity encapsulado | sí | `check_forbidden_imports.py`: ningún `com.unity3d.*` fuera de `core/signavatar/`; las 38 instrumentadas corren con el flavor `mock`; el único cambio en `:core:signavatar` es el orden de la superficie (`UnityAvatarView`) |
| P4 — MVI | sí | `TranslateContract` inmutable con derivados; `onIntent` única entrada; `TranslateViewModel` solo recibe `SavedStateHandle` y `TranslateUseCases`; `TranslateScreen` sin estado propio y con vistas previas por estado; efectos solo para avisos (D-14) |
| P5 — sistema de diseño | sí | `python tools/check_design_tokens.py` → sin literales visuales fuera de `core/designsystem`; siete componentes `Maki*` y cuatro tokens `highlight*`; `MakiThemeContrastTest` en verde; palabras pulsables de 48 dp |
| P6 — errores como valores | sí | `TranslationUpdate(state, notice)`, `TranslateRequest`, `PlayWordResult`; `AppLogger.error` solo desde `SyncEnginePreferencesUseCase` y sin texto del usuario |
| P7 — versiones y dependencias | sí | `python tools/check_versions.py` → 0 versiones fuera de `gradle/libs.versions.toml`; `gradle/verification-metadata.xml` sin cambios en toda la 002 |
| P8 — privacidad y permisos | sí | `python .claude/skills/android-security/scripts/audit_security.py .` → 174 archivos analizados: 0 errores, 0 avisos; ningún permiso nuevo; RNF-003 en la matriz y en la evidencia |
| P9 — configuración remota con valor local | sí | `python tools/check_remote_config.py` → claves y valores por defecto iguales en Kotlin y XML (`translate_max_chars` = 300) |
| P10 — especificación primero | sí | spec, plan y tareas aprobados antes del código; el rediseño de A-10 a A-18 actualizó spec y plan en los mismos commits que el código (5cdbf5a, f82481a, f36846d); dos rondas de auditoría independiente de la revisión del plan; gancho `commit-msg` activo; `python .claude/skills/sdd-workflow/scripts/validate.py --feature 002` → 0 errores, 0 avisos |

## 4. Verificación independiente

- **Quién verificó:** subagente aislado (sin acceso a la conversación de implementación ni a `tasks.md`), dos pasadas
- **Qué recibió:** `docs/constitution.md`, `specs/002-traductor/spec.md`, `specs/002-traductor/plan.md` y el código de la funcionalidad (commits `afc4245..HEAD`), sin `tasks.md` ni la conversación de implementación
- **Conclusión de la primera pasada (2026-10-19, 12:00):** NO CONFORME: un hallazgo mayor (H-01: con el motor real, el
  propio motor escribía el texto del usuario en logcat al responder `NO_SIGNS`; RNF-003/P8) y ocho menores (H-02 a
  H-09). Comprobó RF-001 a RF-021 y los casos límite contra código y pruebas, la concurrencia estado-antes-que-evento y
  evento-en-la-misma-llamada, la privacidad en la app (sin camino salvo el del motor), «Fuera de alcance» (nada
  construido de más) y P1 a P10; ejecutó `test detekt lint` (254 JVM, 0 fallos), las 38 instrumentadas en el moto g84 y
  las auditorías. No pudo comprobar TalkBack, RNF-004 en el AVD de 5,5" (solo capturas) ni la muerte del proceso en
  dispositivo.
- **Conclusión de la segunda pasada (2026-10-19, 13:00, sobre `5b3eba0`):** CONFORME. Confirmó corregidos H-01 a
  H-07, H-09 y H-11 en código, pruebas y exportación (`global-metadata.dat` y `level0` del módulo sincronizado ya
  sin el texto ni la clase antigua), H-08 corregido en parte con el resto aceptado y H-10 aceptado; revisó `5b3eba0`,
  `989c69c`, los cuatro commits del repositorio Unity, las carreras de D-15 y el alcance (40 archivos desde la
  primera pasada, ninguno fuera del plan; catálogo y `verification-metadata.xml` intactos). Ejecutó `./gradlew test
  detekt --no-build-cache` (258 pruebas JVM, 0 fallos, 3 omitidas: `ReceiverClassTest` en `mock*`), lint al día sin
  errores, las ocho auditorías y `validate.py`, y `connectedMockDevDebugAndroidTest` en el moto g84 (39/39,
  1 min 29 s). Tres hallazgos menores nuevos: H-14 (barra de estado oculta con el motor real), H-15 (las pruebas de
  H-05 pasaban también sin la corrección) y H-16 (referencias rezagadas en plan, arquitectura y evidencia), tratados
  en la tabla. No comprobó TalkBack, RNF-001 (se apoya en T28), la intermitencia de H-10 ni las instrumentadas
  `unity*`.

## 5. Hallazgos

| ID | Gravedad | Descripción | Estado |
|----|----------|-------------|--------|
| H-01 | mayor | Con el motor real, `SignBridge.Fail` registraba con `Debug.LogWarning` el mensaje de `NO_SIGNS` con el texto completo del usuario, que acababa en logcat (`W Unity: SignBridge [NO_SIGNS] Play: Nada del texto se puede signar: !!! ???`). Reproducido en el moto g84. Es código del repositorio Rimaq, no de esta app (nunca se edita `unityLibrary`). | corregido en Rimaq (commit `ef8c83d`: el mensaje ya no lleva el texto), reexportado por David el 2026-10-19 y sincronizado con `scripts/sync_unity.py`; comprobación en el moto g84 con la segunda (12:18) y la tercera exportación (12:46): logcat solo muestra «W Unity: SignBridge [NO_SIGNS] Play: Nada del texto se puede signar» y ninguna línea con el texto enviado («!!! ???»); la hoja sigue abierta con el aviso (`verify_unity3.log`) |
| H-02 | menor | `ObserveEngineStatusUseCase.DEFAULT_TIMEOUT_MILLIS` seguía en `15_000L`: el commit `1904a18` (T02) solo marcó la tarea. | corregido (`d0edf11`: ahora es `ENGINE_READY_TIMEOUT_MILLIS`) |
| H-03 | menor | La spec 001 (RF-016, «con fondo transparente») no se enmendó al pasar la superficie de Unity bajo la ventana (D-21). | corregido (`989c69c`: enmienda A-09 de la 001) |
| H-04 | menor | La vista previa no se pedía si el motor quedaba listo después del `debounce` (texto escrito mientras cargaba o borrador restaurado). | corregido (`63c0c5c`: se pide al pasar a `Ready` si hay texto; prueba «la vista previa se pide al quedar listo el motor si hay texto escrito») |
| H-05 | menor | Dos toques rápidos en velocidad o encuadre podían avanzar un solo paso (el siguiente se calculaba desde el estado aún no actualizado). | corregido (`63c0c5c`: se parte del último paso pedido; pruebas «dos toques seguidos en velocidad/encuadre avanzan dos pasos») |
| H-06 | menor | Con el límite remoto por debajo del texto, el aviso de recorte citaba el límite en vez del techo aplicado. | corregido (`63c0c5c`: `Trimmed(techo)`; prueba «con el límite por debajo del texto el aviso de recorte cita el techo aplicado») |
| H-07 | menor | Código muerto tras A-18 (`showsStage`, `STAGE_HEIGHT_FRACTION`, import de `StageRoute` en `MainScaffold`); `MakiChoiceChips` y `MakiMenuButton` sin consumidor. | corregido en `MainScaffold`/`Routes` (`bd1aa7d`); los dos componentes se conservan a propósito para 004 y 005 (D-07), anotado |
| H-08 | menor | Pruebas instrumentadas más débiles que su nombre (palabra tocada, «Repetir», palabra pausada), estado compartido del DataStore entre pruebas, sin prueba de persistencia real de velocidad y encuadre, `assumeTrue` al final de `TranslatorKeyboardTest`. | corregido en parte (`63c0c5c`: la región viva nombra la palabra en pausa, «En pausa en «días»», y las pruebas afirman la palabra tocada, que «Repetir» empieza por «Hola» y la palabra pausada al volver; `UserPreferencesDataStoreTest` cubre velocidad y encuadre); el estado compartido del simulador y del DataStore se acepta con la restauración en `finally`, y `assumeTrue` se mantiene (hoy el teclado aparece en los tres dispositivos); anotado |
| H-09 | menor | Caso límite «encuadre o velocidad con el motor en error» contradecía RF-016 (flotantes deshabilitados). | corregido (`63c0c5c`: la spec precisa que solo llega por preferencias guardadas o un cambio en curso) |
| H-10 | menor | (propio, T28) `TranslatorFlowTest` falló una vez en cinco ejecuciones en el moto g84 (`waitForComposerClosed`, 5 s) y pasó en las otras cuatro y tres repeticiones seguidas. | anotado; sin cambio |
| H-11 | menor | (propio, T28) El marcador del catálogo compartía la superficie de Unity con el traductor en anfitriones de distinto tamaño y la dejaba a medio pintar. | corregido (`f36846d`, A-18) |
| H-12 | menor | (propio, certificación) La segunda exportación de Unity siguió arrancando a pantalla completa aunque `ProjectSettings.asset` ya decía `androidStartInFullscreen: 0` (b54528d): el editor abierto conserva los ajustes en memoria y los reescribió al exportar (`git diff` mostró el valor en 1 tras exportar); la app con el motor real ocultaba la barra de navegación del sistema. | corregido en Rimaq (`4543ab8`: `AndroidExportPipeline` fuerza `startInFullscreen = false` y `androidIsGame = false` en cada exportación); comprobado con la tercera exportación (barra de navegación visible, `unity-barra-navegacion.png`) |
| H-13 | menor | (propio, certificación) La escena `Menu.unity` configuraba `_receiverClass: com.bernardo.talk.SignAvatarReceiver` en vez del valor por defecto del código, así que cada exportación caía en la reserva `<applicationId>.SignAvatarReceiver` y la app necesitaba puentes por entorno. | corregido (`886e271` en Rimaq; `5b3eba0` retira los puentes, fija `ReceiverClassTest` y añade la guarda de `scripts/sync_unity.py` con dos pruebas) |
| H-14 | menor | (verificador, segunda pasada) Con el flavor `unity` la barra de estado del sistema queda oculta en toda la app (`dumpsys window`: `type=statusBars … visible=false`; con `mock`, visible): el módulo exporta el meta-dato `unity.requested-visible-insets = NavigationBars` (`androidRequestedVisibleInsets`), que el exportador no fuerza. No incumple ningún requisito de la 002. | anotado: 004 decide (001 H-10b) si el exportador pide también `StatusBars` o la app sobrescribe el meta-dato en `app/src/unity/AndroidManifest.xml`; A-11 de la 001, `docs/unity.md` y `evidencia.md` lo dejan escrito |
| H-15 | menor | (verificador, segunda pasada) Las pruebas «dos toques seguidos en velocidad/encuadre avanzan dos pasos» pasaban también sin la corrección de H-05: con el dispatcher sin confinar y el repositorio falso síncrono, la preferencia vuelve dentro del primer toque. | corregido (`d016ada`: las dos pruebas ponen `Dispatchers.Main` en un `StandardTestDispatcher` para que la ida y vuelta quede pendiente hasta `runCurrent()`; comprobado que con `_uiState.value.speed.next()` en vez del último paso pedido fallan las dos y el resto de la clase pasa) |
| H-16 | menor | (verificador, segunda pasada) `plan.md` (§1, árbol, D-18 y riesgos) y `docs/arquitectura.md` seguían citando `showsStage`, retirado en `bd1aa7d`; `evidencia.md` mantenía como pendiente el avatar oculto bajo el velo, resuelto por `989c69c`, y no citaba las tres capturas nuevas. | corregido en el commit de esta certificación (texto; sin cambio de requisitos) |

Mejoras del puente Unity pedidas por David el 2026-10-19 (commits `ef8c83d`, `b54528d`, `886e271` y `4543ab8` de
Rimaq; tres exportaciones, la tercera ya con la escena y el exportador corregidos, sincronizada con
`scripts/sync_unity.py` y compilada con `assembleUnityDevDebug`): `Replay` repite la frase entera aunque lo último
fuera un tramo; «Start in fullscreen» e «Is Game» desactivados por el propio exportador (H-12); la escena configura la
clase receptora `com.makisimi.app.SignAvatarReceiver` y la app retiró los puentes por entorno de `app/src/unityDev` y
`unityQa` (H-13, `5b3eba0`). Comprobado con el motor real en el moto g84 (`verify_unity3.log`, 12:46): el arranque no
registra ningún aviso de clase receptora, el avatar queda listo y traduce sin los puentes; `ReceiverClassTest` pasa en
`unityDev`, `unityQa` y `unityProd`; `sync_unity.py` avisó con la segunda exportación («aún apunta a
com.bernardo.talk…») y confirma la clase nueva con la tercera; la barra de navegación del sistema vuelve a verse
([unity-barra-navegacion.png](evidencia/unity-barra-navegacion.png)), mientras la barra de estado sigue oculta con el
motor real (001 H-10b, decisión en 004); con la hoja abierta el avatar sigue viéndose bajo el velo
([unity-avatar-bajo-hoja.png](evidencia/unity-avatar-bajo-hoja.png)) porque `UnityPlayerHolder` ya solo reenvía a
Unity la recuperación del foco (`989c69c`); tras tocar «David» y pulsar «Repetir», la franja resalta «Hola» y después
«buenos» ([unity-repetir-hola.png](evidencia/unity-repetir-hola.png), a 2×, capturas a 0,6 s y 1,0 s del toque). Entre
dos comprobaciones el sistema mató el proceso en segundo plano (`cch+15 CEM`) y al volver la frase no estaba: la frase
vive en el motor, que muere con el proceso; RF-017 y A-13 solo exigen restaurar el borrador y la hoja (cubierto en
`TranslateViewModelTest` con `SavedStateHandle`; no comprobado en el dispositivo).

## 6. Desviaciones respecto a la especificación

- **Rediseño de la sección (A-10 a A-16, 2026-10-18).** Pedido por David al ver la disposición original en 5,5" y en el
  moto g84: avatar a pantalla casi completa, frase en franja superior, botones flotantes cíclicos y hoja de escritura.
  `spec.md` (RF-001, RF-003, RF-008, RF-010, RF-014 a RF-018, RF-020, RF-021, RNF-002, RNF-004) y `plan.md`
  (D-06, D-07, D-11, D-14, D-15 revisadas; D-18 a D-21) cambiaron antes que el código; commit `5cdbf5a` y siguientes
  (T29 a T35). La revisión del plan pasó dos rondas de auditoría independiente (RECHAZADA → APROBADA CON CORRECCIONES
  MENORES, aplicadas).
- **D-11 en tres versiones.** Escenario al 25 % con el teclado (plan original) → ocultar escenario y controles con el
  teclado (commit `171bcf4`, aprobado por David) → el teclado solo vive en la hoja de escritura (rediseño).
- **D-15 revisada (A-12).** La espera del inicio se libera por «inicio confirmado» (texto pedido y fase `Playing` sin
  tramo) y se abre antes de enviar la orden porque el motor simulado responde en la misma llamada (commit `f82481a`).
- **A-17 (D-21).** La superficie de Unity pasa a ir bajo la ventana y el escenario pide al motor el fondo del tema; el
  resultado visible de 001 RF-016 se mantiene (comprobado con Lucía).
- **A-18.** El marcador del catálogo deja de mostrar el escenario hasta 003: con el motor real, pasar la superficie
  entre anfitriones de distinto tamaño la dejaba a medio pintar (commit `f36846d`, verificado en el teléfono).
- **Pruebas instrumentadas con el motor real.** No ejecutables: Unity mata su proceso al destruirse la Activity entre
  pruebas; sustituidas por la verificación manual de `evidencia.md`, como preveía §9 del plan.
- **Pendiente de David.** Recorrido con TalkBack (RNF-002) y, opcional, contador de recomposiciones en el Layout
  Inspector (RNF-001; el informe del compilador y la sonda de latencia lo cubren).
- **Seguimientos anotados fuera de 002.** El avatar real deja de verse bajo el velo mientras se escribe (Unity se pausa
  al perder el foco; 004 decide); la insignia de entorno se solapa con la franja en `dev`/`qa` (004/005); `Replay` tras
  `PlaySpan` y la clase receptora por defecto en el repositorio Unity (`docs/unity.md`).

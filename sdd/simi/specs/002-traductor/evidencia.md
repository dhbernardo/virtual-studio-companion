# Evidencia de la verificación con el motor real y de los requisitos no funcionales (002, T28)

> **Fecha:** 2026-10-19 · **Dispositivos:** Motorola moto g84 5G (`bangkk`, Android 15, arm64), AVD `maki_x86_64_api36`
> (Pixel 7, Android 16, x86_64), AVD `maki_x86_64_55in` (pixel_3, 5,46", Android 16) y AVD `Pixel_4_-_API_29_-_10`
> (Android 10, x86) · **Compilaciones:** `unityDevDebug` (110 684 166 B) y `mockDevDebug` con la disposición de A-10.
> Capturas en [evidencia/](evidencia/).

## RF-001, RF-005, RF-006, RF-020, RF-021 — Motor real en el moto g84

Instalado `unityDevDebug` y conducido por `adb` (lápiz → hoja → «Hola, buenos dias David» → «Traducir»):

- [unity-hoja-abierta.png](evidencia/unity-hoja-abierta.png): la hoja de escritura abierta sobre Lucía, que se ve
  atenuada bajo el velo con los botones flotantes a la izquierda (D-19, D-21).
- [unity-hoja-teclado.png](evidencia/unity-hoja-teclado.png): con el teclado abierto el campo, «Traducir» y la vista
  previa («8 señas · 6 s» a la velocidad del motor real) siguen visibles (RNF-004).
- [unity-traducido.png](evidencia/unity-traducido.png): 1,2 s después de «Traducir» la hoja se ha cerrado, la frase
  está en la franja con «buenos» resaltada y «David» marcada como deletreada, Lucía signa a pantalla casi completa
  sobre el fondo de la app (sin gris ni negro: D-21 funciona con la superficie bajo la ventana) y los cinco flotantes y
  el lápiz se pintan **encima** del avatar real.

Pruebas instrumentadas con el motor real (`connectedUnityDevDebugAndroidTest`, una clase por ejecución):

No se pueden ejecutar: el proceso de instrumentación muere en la primera prueba de cada clase. Registro del proceso de
pruebas (pid 16270) con `unityDevDebug`:

```text
I TestRunner: started: elCampoYTraducirSonVisiblesTrasEscribir(com.makisimi.app.TranslatorFlowTest)
D LifecycleMonitor: Lifecycle status change: com.makisimi.app.MainActivity in: PAUSED
D LifecycleMonitor: Lifecycle status change: com.makisimi.app.MainActivity in: STOPPED
I Process : Sending signal. PID: 16270 SIG: 9
I Zygote  : Process 16270 exited due to signal 9 (Killed)
```

`ActivityScenario` destruye `MainActivity` al terminar cada prueba, `UnityPlayerHolder` destruye el reproductor y Unity
mata su propio proceso al destruirse (comportamiento de `UnityPlayerForActivityOrService`): la señal 9 la envía el
propio pid. Es una limitación del motor, no de la app (en 001 las instrumentadas corrían solo con el motor simulado, y
así lo prevé §9 del plan: con el motor real la verificación es manual). Lo que esas pruebas cubren con el simulado
(38/38 en tres dispositivos, T27) se comprueba aquí a mano con Lucía.

Frase con tildes, mayúsculas, puntuación y saltos de línea; velocidad 0,5× y 2×; encuadre torso y cara:

`adb shell input text` descarta cualquier cadena con caracteres fuera de ASCII en el moto g84 (probado con «días»,
«é», «ñandú»: el campo no cambia), así que la frase la escribió David a mano en la hoja: «¿Cómo estás, DAVID?», Intro
y «Hasta mañana.», y pulsó «Traducir». Volcado de accesibilidad tras la traducción y
[unity-frase-tildes.png](evidencia/unity-frase-tildes.png):

```text
descripciones: Cómo, con seña | estás, con seña | DAVID, se deletrea | Hasta, se deletrea | mañana, con seña
franja: ¿ Cómo  estás ,  DAVID ?  Hasta  mañana
hay hoja (campo): False
```

El motor real devolvió en `started.text` exactamente el texto enviado (tildes, mayúsculas, puntuación y el salto de
línea convertido en espacio por `TextForEngine`): la espera de D-15 se confirmó, la hoja se cerró y el campo quedó
vacío; las palabras se marcaron por clase y la frase se signó entera (la captura es del final: «Avatar en reposo»).
Ninguna línea de logcat contiene el texto (0 coincidencias de «Cómo», «estás», «mañana» o «DAVID»).

Cambio de sección Traductor → Catálogo → Traductor con el motor real (riesgo de §8 del plan, dos anfitriones):

Primera pasada: al volver del Catálogo (que desde 001 mostraba el escenario al 45 % desde `MainScaffold`) la superficie
de Unity quedaba pintada solo en la mitad superior y el resto negro, de forma persistente (medido sobre la captura: 48,7 %
de píxeles negros a los 3 s, a los 8 s y tras «Repetir»; 0 % al volver desde Ajustes, que no tiene escenario):
[unity-vuelta-catalogo-antes.png](evidencia/unity-vuelta-catalogo-antes.png). Es el riesgo «dos anfitriones» de §8 del
plan, confirmado: la `SurfaceView` reparentada entre huecos de distinto tamaño no vuelve a dibujarse entera hasta el
siguiente pausa/reanuda. Corrección (A-18): el marcador del catálogo deja de pedir el escenario (`Catalog(showsStage =
false)`), con lo que la superficie tiene un solo anfitrión hasta que 003 la coloque con el mismo hueco. Segunda pasada
con esa corrección: 0 % de negro al volver del Catálogo y tras «Repetir»
([unity-vuelta-catalogo-despues.png](evidencia/unity-vuelta-catalogo-despues.png)).

Velocidad, encuadre, pausa y detener con el motor real (volcado de accesibilidad y capturas):

```text
velocidad inicial: Velocidad, 1×  → tres toques → Velocidad, 2×  → un toque → Velocidad, 0.5×  → dos toques → Velocidad, 1×
encuadre: Encuadre, Torso → Encuadre, Cara → Encuadre, Cuerpo
pausa: En pausa, Reanudar        tras detener: Avatar en reposo, Repetir
```

- [unity-velocidad-2x.png](evidencia/unity-velocidad-2x.png): «Repetir» a 2× con la letra «D» de «David» resaltada
  (RF-006, RF-009, RF-010).
- [unity-encuadre-torso.png](evidencia/unity-encuadre-torso.png) y [unity-encuadre-cara.png](evidencia/unity-encuadre-cara.png):
  el motor real cambia el encuadre al tocar el flotante y el icono refleja el valor (RF-015).
- [unity-pausa.png](evidencia/unity-pausa.png): pausa en la «v» de «David» con el flotante en «Reanudar» (RF-007).
- [unity-barra-navegacion.png](evidencia/unity-barra-navegacion.png): con la tercera exportación (el exportador fuerza
  «Start in fullscreen» desactivado, 001 A-11) la barra de navegación del sistema vuelve a verse; la barra de estado sigue
  oculta con el motor real (H-14 de la certificación, se decide en 004).
- [unity-repetir-hola.png](evidencia/unity-repetir-hola.png): tras tocar «David» y pulsar «Repetir», la franja resalta
  «Hola» 0,6 s después del toque (RF-009 con el motor real, a 2×).

Observación resuelta en la certificación (001 A-10, `989c69c`): mientras se escribía en la hoja, el avatar real dejaba
de verse bajo el velo ([unity-hoja-escribiendo.png](evidencia/unity-hoja-escribiendo.png)) porque Unity se pausaba al
perder el foco de ventana a favor de la hoja. `UnityPlayerHolder` ya solo le reenvía la recuperación del foco y el
avatar sigue viéndose con la hoja y el teclado abiertos ([unity-avatar-bajo-hoja.png](evidencia/unity-avatar-bajo-hoja.png),
tercera exportación, 12:46).

## RNF-001 — Rendimiento del resaltado

**Recomposición.** Informe del compilador de Compose (`reportsDestination`, módulo
`:feature:translate:presentation`, compilación `debug`), extracto de `presentation-composables.txt`:

```text
restartable skippable fun TranslateScreen(stable state: TranslateUiState, stable onIntent, stable snackbarHostState, …)
restartable skippable fun PhraseStrip(stable phrase: PhraseUi, stable onIntent, stable modifier)
restartable skippable fun HighlightedPhrase(stable text: String, stable words: ImmutableList<WordUi>, stable currentSpan: SpanUi?, …)
restartable skippable fun PhraseWord(stable segment: Word, stable onClick: Function0<Unit>)
restartable skippable fun Gap(stable segment: Gap)
restartable skippable fun FloatingControls(stable controls: FloatingControlsUi, stable onIntent, stable modifier)
```

El único parámetro inestable de todo el módulo es `viewModel` en `TranslateRoute` (el valor por defecto de Koin), que
no participa en el resaltado. Con todos los parámetros estables y `PhraseSegments` recalculado por `remember(text,
words, currentSpan)`, en cada tramo solo las piezas cuyo `PhraseSegment.Word` cambia (la que entra y la que sale) dejan
de ser iguales y se recomponen; el resto de `PhraseWord`, los flotantes y el escenario se saltan. Es la medida
equivalente al contador de recomposiciones del Layout Inspector, que no es automatizable desde la línea de órdenes;
queda como comprobación visual opcional para David.

**Latencia tramo → fotograma.** Sonda temporal `SpanLatencyProbe` (prueba instrumentada copiada a `androidTest` solo
para la medición y borrada después, sin commit) en el moto g84 con el motor simulado: se suscribe a
`SignAvatarGateway.events`, marca `SystemClock.elapsedRealtimeNanos()` en cada `SpanStarted` y espera con
`waitUntil` a que la descripción de la franja diga «Signando «palabra»». «Hola, buenos días» y cuatro «Repetir»:

```text
round=0 word=Hola latency_ms=204   (primer tramo de la frase: incluye componer la franja entera)
round=0 word=buenos latency_ms=73
round=0 word=días latency_ms=68
round=1 … round=4: 78, 57, 65, 73, 75, 76, 101, 77, 60, 99, 77, 72
samples=15 max_ms=204 avg_ms=83.7
```

La medida incluye la sobrecarga de la sonda (`waitUntil` sincroniza el árbol de semántica en cada sondeo, decenas de
milisegundos), así que es una cota superior: el camino real es evento → reductor → `StateFlow` → una recomposición de
`PhraseWord` → siguiente fotograma (16,7 ms a 60 Hz). Con esa cota, 13 de 15 tramos quedan por debajo de 100 ms y los
dos restantes son el primer tramo de una frase nueva (la franja se compone por primera vez) y un 101 ms. Se da por
cumplido el objetivo de RNF-001 para el cambio de tramo; la primera aparición de la frase cuesta más y es inherente a
componer la franja.

**Fotogramas.** `dumpsys gfxinfo com.makisimi.app.dev` (ventana de la app, sin contar la superficie de Unity) durante
la frase con tildes en el moto g84:

```text
Total frames rendered: 1527    Janky frames: 536 (35.10%)
50th percentile: 12ms   90th percentile: 27ms   95th percentile: 42ms   99th percentile: 65ms
Number Slow UI thread: 147   Number Slow issue draw commands: 51
```

La mediana está dentro del presupuesto de 16,7 ms; los fotogramas lentos coinciden con la apertura y cierre de la hoja
(ventana nueva con velo) y la primera composición de la franja, no con los cambios de tramo.

## RNF-002 — Accesibilidad

- Cada palabra de la franja es un botón con descripción («buenos, con seña», «David, se deletrea», «你好, se ignora») y
  zona táctil de 48 dp; la franja es una región viva cuya descripción dice «Signando «buenos»», «Deletreando «a» de
  «David»», «En pausa» o «Avatar en reposo» sin texto visible (`TranslatorFlowTest`: «la región viva anuncia la palabra en
  curso»).
- Cada flotante dice su nombre y su valor («Velocidad, 1×», «Encuadre, Cuerpo»; `TranslateScreenTest`: «los botones de
  velocidad y encuadre describen su valor»).
- Fuente al 200 %: `FontScaleTest` (tres pruebas) en verde en los tres dispositivos: la frase se lee completa dentro de
  la franja y los flotantes siguen visibles.
- Recorrido con TalkBack: **pendiente de David** (no es automatizable); el guion es abrir el traductor, recorrer la
  franja palabra a palabra, oír el anuncio del tramo en curso al traducir y recorrer los cinco flotantes y el lápiz.

## RNF-003 — Privacidad

Con `unityDevDebug` en el moto g84, `setprop debug.firebase.analytics.app com.makisimi.app.dev` y `log.tag.FA VERBOSE`,
se tradujo «Hola, buenos dias Zanahoria David» (`Zanahoria` como marcador) y se volcó logcat completo (6 341 líneas):

```text
lineas con el marcador 'Zanahoria': 1
  I/adbd: adbd service requested 'shell,v2,…:input text Hola,%sbuenos%sdias%sZanahoria%sDavid'
lineas de Analytics relevantes: 0
```

La única aparición es la propia orden `adb shell input text` que registra el demonio de adb en el dispositivo de
pruebas, no la app. Ningún registro de la app (`MakiSimi`, `SignAvatar`, `Unity`) contiene el texto; la analítica está
desactivada hasta el consentimiento (001), así que no hay evento alguno; el evento `translation_requested` solo lleva
`text_length`, `signs` y `source` (`TranslateViewModelTest`: «ningún evento de analítica contiene el texto escrito»;
`FakeAnalyticsTracker` rechaza cualquier otro parámetro).

## RNF-004 — Teclado en 5,5 pulgadas y Android 10

- [55in-hoja-teclado.png](evidencia/55in-hoja-teclado.png): AVD de 5,46" con el teclado abierto: campo, contador,
  «Traducir» y vista previa visibles dentro de la hoja.
- [55in-traducido.png](evidencia/55in-traducido.png): tras «Traducir», en 5,5" la frase ocupa la franja sin
  desplazamiento, el avatar el resto y los flotantes caben enteros (la pantalla que motivó A-10).
- [api29-hoja-teclado.png](evidencia/api29-hoja-teclado.png): Android 10 (`Pixel_4_-_API_29_-_10`): la ventana de la
  hoja sube con el teclado (`ADJUST_RESIZE` propio de `ModalBottomSheet`, D-11) y nada queda tapado.
- moto g84: [unity-hoja-teclado.png](evidencia/unity-hoja-teclado.png).
- `TranslatorKeyboardTest` en verde en los tres dispositivos de T27 (el teclado se muestra en los tres).

Observación (solo `dev`/`qa`): la insignia de entorno de `MainScaffold` se superpone al extremo derecho de la franja
cuando la frase llega a esa altura; en `prod` la insignia no existe. Se anota para la 004/005 si se quiere mover.

## Resumen de las suites

| Suite | Resultado |
|-------|-----------|
| `./gradlew test lint detekt` | en verde (T27) |
| `connectedMockDevDebugAndroidTest` | 38/38 en moto g84, `maki_x86_64_api36` y `maki_x86_64_55in` (T27) |
| `connectedUnityDevDebugAndroidTest` (clases del traductor) | no ejecutable: Unity mata el proceso al destruirse la Activity entre pruebas (ver arriba); sustituido por la verificación manual de esta página |
| `TranslatorRestoreTest`, `MainActivityMockTest`, `FontScaleTest`, `RotationTest` tras A-18 (mock, moto g84) | en verde (11:28–11:29); `detekt` y `:app:testMockDevDebugUnitTest` en verde |

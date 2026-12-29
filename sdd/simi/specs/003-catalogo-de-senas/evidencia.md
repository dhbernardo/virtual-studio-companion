# Evidencia de la 003: comprobaciones con el motor real y requisitos no funcionales

> **Dispositivo:** Motorola moto g84 5G (`bangkk`, Android 15, arm64, 1080 × 2400 a 400 dpi) · **Compilación:**
> `unityDevDebug` con el módulo Unity sincronizado (catálogo `dbc15dc9`); `mockDevDebug` solo donde se indica · Capturas,
> guiones y registros en [evidencia/](evidencia/). La fase 1 (T08) y la fase 5 (T30) tienen su sección.

## Fase 1 (T08): un único anfitrión del avatar y la superficie encima

**Fecha:** 2026-10-19. **Qué se comprueba:** con la superficie de Unity encima de la ventana y fondo transparente
(D-02) y un solo anfitrión del escenario bajo el gráfico de navegación (D-01), todo lo que debe verse y pulsarse
sobre el avatar va en `Popup` medidos con su contenido, no queda negro en las transiciones y el rectángulo mínimo de
Ajustes mantiene viva la superficie.

**Procedimiento:** [fase1-guion.py](evidencia/fase1-guion.py) conduce la app por `adb` (arranque, frase larga desde la
hoja, toques sobre los `Popup`, Ajustes y vuelta con grabación a 15 fotogramas por segundo) y deja el registro en
[fase1-guion.log](evidencia/fase1-guion.log). Un píxel se cuenta como negro cuando sus tres canales están por debajo de
40, como en la prueba de viabilidad. `uiautomator dump` solo vuelca la ventana activa, así que los `Popup` no aparecen
en él: sus rectángulos se leen de `dumpsys window windows` y se tocan por coordenadas, que es lo que haría un dedo.

| Comprobación («Hecho cuando») | Resultado | Evidencia |
|-------------------------------|-----------|-----------|
| Flotantes, lápiz e insignia visibles sobre el avatar y pulsables durante una frase | Cuatro ventanas `Popup` (`APPLICATION_SUB_PANEL`, `NOT_FOCUSABLE`) por encima de la ventana de la Activity: insignia (761,126)-(1060,183), columna de flotantes (40,753)-(160,1433) = 5 botones de 48 dp con 8 dp de separación, lápiz (920,1920)-(1040,2040) = 48 dp con 16 dp de margen al hueco, avisos 0 × 0 sin aviso. Con la frase «Hola buenos dias David Hola buenos dias David» en curso («Signando «buenos»»), un toque en el primer botón del `Popup` pausa («En pausa en «dias»»), otro reanuda («Deletreando «v» de «david»») y el segundo botón detiene («Avatar en reposo»); el lápiz del `Popup` abre la hoja. 0 % de negro en el escenario en reposo y durante la frase (las capturas 02 y 03 son justo después del toque de pausa en el `Popup`, con Lucía parada en «dias» y los seis botones y la insignia encima de ella) | [fase1-01-traductor-listo.png](evidencia/fase1-01-traductor-listo.png), [fase1-02-frase-flotantes-sobre-avatar.png](evidencia/fase1-02-frase-flotantes-sobre-avatar.png), [fase1-03-pausado-desde-popup.png](evidencia/fase1-03-pausado-desde-popup.png), registro 20:13:38 a 20:14:02 |
| La hoja de escritura encima de los `Popup` | Con la hoja abierta, `dumpsys window` lista de arriba abajo: teclado, la ventana de la hoja (`ComponentDialog`, mismo nombre que la Activity), los cuatro `Popup` y la Activity. En la captura los flotantes se ven atenuados bajo el velo de la hoja | [fase1-04-hoja-encima-de-los-popups.png](evidencia/fase1-04-hoja-encima-de-los-popups.png), registro 20:14:06 |
| Ajustes sin negro con el rectángulo mínimo | Al entrar en Ajustes el anfitrión deja el escenario en 1 dp (`strokeThin`) arriba a la izquierda; solo queda el `Popup` de la insignia. Captura del área de contenido: 0,0 % de negro. La superficie sigue viva: al volver, «Repetir» desde el `Popup` signa de nuevo («Signando «dias»») | [fase1-07-ajustes-rectangulo-minimo.png](evidencia/fase1-07-ajustes-rectangulo-minimo.png), [fase1-09-repetir-tras-la-vuelta.png](evidencia/fase1-09-repetir-tras-la-vuelta.png) |
| Vuelta al traductor sin negro (grabación a 15 fotogramas por segundo, 0 % de negro en la zona del avatar) | Traductor → Ajustes: 62 fotogramas, máximo 0,1 % de negro en la zona del avatar (el trazo del ícono de Ajustes), ninguno por encima del 5 %. Ajustes → Traductor: 62 fotogramas, máximo 0,0 %. El rectángulo crece desde la esquina en unos 250 ms (fotogramas f022 a f025 de la hoja de contactos) sin ningún fotograma negro; Lucía aparece entera en f026 | [fase1-transicion-traductor-a-ajustes.png](evidencia/fase1-transicion-traductor-a-ajustes.png), [fase1-transicion-ajustes-a-traductor.png](evidencia/fase1-transicion-ajustes-a-traductor.png), [fase1-08-vuelta-al-traductor.png](evidencia/fase1-08-vuelta-al-traductor.png) |
| Un aviso del traductor visible sin aviso duplicado | «!!! ???» con la hoja abierta: el aviso «No hay señas para este texto» aparece una sola vez (un nodo, dentro de la hoja) y el `Popup` de avisos sigue en 0 × 0: la condición de hoja cerrada evita el duplicado (D-02, D-19). El aviso con la hoja cerrada no se puede provocar por `adb` con el motor real: «!!!» no genera pieza y «123» se deletrea, y `input text` descarta el texto no ASCII («你好»); ese camino lo cubre `TranslateScreenTest.cadaPopupMideComoSuContenido` en este mismo teléfono con el motor simulado (el aviso se pinta en el `Popup` de avisos, que mide como el aviso) | [fase1-05-aviso-dentro-de-la-hoja.png](evidencia/fase1-05-aviso-dentro-de-la-hoja.png), registro 20:14:14; `TranslateScreenTest` 11/11 |
| TalkBack lee los flotantes | `PopupAccessibilityTest` (`UiAutomation` es un servicio de accesibilidad; con `FLAG_RETRIEVE_INTERACTIVE_WINDOWS` ve las mismas ventanas que TalkBack): «Pausar», «Detener», «Repetir», «Velocidad, 1×», «Encuadre, Cuerpo» y «Escribir» están en ventanas de accesibilidad de tipo aplicación distintas de la de la Activity, con sus descripciones, y la insignia en otra; columna, lápiz e insignia son tres ventanas. Pasa en el moto g84 (1/1). Activar TalkBack por `adb` abre su pantalla de presentación encima de la app y se queda con los toques, así que la escucha con TalkBack de verdad queda para David en la certificación (T30, junto con las acciones de la ventana del catálogo) | `app/src/androidTest/.../PopupAccessibilityTest.kt`; registro 20:10:02 (`dumpsys accessibility` con TalkBack activo lista las ventanas) |

**Observaciones**

- Android acepta la ventana `Popup` de 0 × 0 del anfitrión de avisos (`Requested w=0 h=0`, `isVisible=true`, sin
  excepción): el riesgo de §8 del plan queda cerrado y el `Popup` puede seguir compuesto siempre.
- Durante el crecimiento del rectángulo (Ajustes → Traductor) la zona que Unity aún no pintó se ve como un rectángulo
  claro, del color del fondo, no negro: es lo que midió la prueba de viabilidad con la superficie encima.
- `logcat` sin `E Unity`, `F libc`, `SIGSEGV` ni `FATAL EXCEPTION` en toda la sesión.
- Suite instrumentada con el motor simulado tras la fase: 46 pruebas, 0 fallos (`connectedMockDevDebugAndroidTest`,
  moto g84), más `PopupAccessibilityTest`.

## Fase 5 (T30): el catálogo con el motor real y los requisitos no funcionales

**Fecha:** 2026-10-19. **Qué se comprueba:** la ventana flotante con el avatar real sobre la lista, la reproducción
desde el catálogo (una seña y una categoría con «n de m»), la sincronización del catálogo con el motor, las
transiciones sin negro, el teclado, la accesibilidad, el tamaño del archivo empaquetado y la siembra inicial.

**Procedimiento:** [fase5-guion.py](evidencia/fase5-guion.py) conduce la app por `adb` y deja el registro en
[fase5-guion.log](evidencia/fase5-guion.log) (varias pasadas: las primeras sirvieron para corregir el guion y
descubrieron dos problemas reales, abajo). Para leer los eventos del motor y la duración de la siembra se compiló una
variante **sin commit** que escribe en logcat (`MakiEvidence`) el tipo de cada evento con la glosa y el índice de los
tramos —nunca el texto— y los milisegundos de `seedIfEmpty`; para la sincronización, dos compilaciones de prueba más
con `"version":"test-0000"` en `assets/catalog.json`, una de ellas descartando además los eventos `catalog` y
`catalogChunk`. El motor Unity solo escribe sus eventos en logcat dentro del editor (`AndroidReceiver.cs`, rama
`#else`), por eso hizo falta la instrumentación. La versión del catálogo guardado se lee sacando `maki.db` con
`run-as` (compilación de depuración) y consultando `catalog_meta` con `sqlite3`.

| Comprobación («Hecho cuando») | Resultado | Evidencia |
|-------------------------------|-----------|-----------|
| La lista visible detrás del avatar y la cara en la burbuja | Ventana media arriba a la izquierda (0,266)-(594,1008) = 237,6 × 296,8 dp (55 % de los 432 dp del área, alto 1,25 × ancho): 0,0 % de negro en su rectángulo, y las filas de la lista se leen a través de ella (solo el cuerpo de Lucía las tapa). Burbuja (900,1900)-(1040,2040) = 56 dp abajo a la derecha con la cara encuadrada, 0,1 % de negro | [fase5-01-lista-detras-del-avatar.png](evidencia/fase5-01-lista-detras-del-avatar.png), [fase5-02-burbuja-con-la-cara.png](evidencia/fase5-02-burbuja-con-la-cara.png), [fase5-02-burbuja-recorte.png](evidencia/fase5-02-burbuja-recorte.png) |
| Reproducir «mama» en el sitio (RF-003) | El motor recibe la palabra: `analysis signs=1 gloss=mama`, `started`, `span gloss=mama 1/1`, `completed`. La fila «mama» queda resaltada mientras Lucía la signa en la ventana, encima de la lista; al terminar se libera (el volcado de `uiautomator` tarda casi lo que dura la seña, 0,7 s, así que la captura va antes que cualquier volcado) | [fase5-03-mama-resaltada.png](evidencia/fase5-03-mama-resaltada.png), registro 22:50:41 |
| Deletreo legible en tamaño medio | «Reproducir todo» de Alfabeto (29 letras) en la ventana media: capturas en «6 de 29», «13 de 29» y «21 de 29» con la mano y la cara a la vista; «Detener» vacía la cola (el asa deja de mostrar «n de m») | [fase5-04-alfabeto-1-x.png](evidencia/fase5-04-alfabeto-1-x.png), [fase5-04-alfabeto-2-x.png](evidencia/fase5-04-alfabeto-2-x.png), [fase5-04-alfabeto-3-x.png](evidencia/fase5-04-alfabeto-3-x.png) |
| «Reproducir todo» de Colores con «n de m» y `span.gloss` frente a las glosas (RF-008) | Un solo `Play` con las 12 primeras palabras: `started signs=12`, 12 `span` y `completed`. Las glosas del motor, en orden, son exactamente las 12 glosas de la categoría tal como las lista la app (`amarillo, anaranjado, azul, blanco, celeste, marron, morado, negro, plomo, rojo, rosado, verde`). El asa muestra «n de 12» (muestras «2, 5, 7, 10, 12 de 12» por la latencia del volcado) y la fila en curso se resalta: «7 de 12» = morado; captura en «6 de 12» con «marron» resaltada | [fase5-05-colores-5-de-12.png](evidencia/fase5-05-colores-5-de-12.png), registro 22:51:19 |
| Sincronización con una versión distinta (RF-009, RF-010) | Compilación con `test-0000` empaquetado, `pm clear` y arranque: versión guardada `None` (0,3 s) → `test-0000` con 20 categorías y 859 señas (1,9 s, siembra) → `dbc15dc9` (4,2 s) tras `ready catalogVersion=dbc15dc9` y dos `catalogChunk` (0/2 y 1/2); sin errores en logcat. Con la respuesta a `GetCatalog` descartada: `test-0000` se conserva pasados 18 s, `E catalog: sync` a los 10 s del `ready` (22:53:45) y el catálogo sigue usable | registro 22:53:26 y 22:53:49, [fase5-09-catalogo-conservado-tras-el-fallo.png](evidencia/fase5-09-catalogo-conservado-tras-el-fallo.png) |
| Transiciones a 15 fotogramas por segundo sin negro (RNF-006) | Negro máximo en la zona del avatar: traductor → catálogo 0,2 %; catálogo → traductor 0,9 %; medio → grande 1,0 %; grande → medio 2,0 %; minimizar 0,1 %; restaurar 1,9 %. Ningún fotograma supera el 5 % (los 1-2 % son el pelo y los ojos de Lucía dentro del rectángulo medido, no fondo negro). Ventana grande (0,266)-(918,1414) = 367,2 dp = 85 % | [fase5-transicion-traductor-a-catalogo.png](evidencia/fase5-transicion-traductor-a-catalogo.png), [fase5-transicion-catalogo-a-traductor.png](evidencia/fase5-transicion-catalogo-a-traductor.png), [fase5-transicion-medio-a-grande.png](evidencia/fase5-transicion-medio-a-grande.png), [fase5-transicion-grande-a-medio.png](evidencia/fase5-transicion-grande-a-medio.png), [fase5-transicion-minimizar.png](evidencia/fase5-transicion-minimizar.png), [fase5-transicion-restaurar.png](evidencia/fase5-transicion-restaurar.png), [fase5-06-ventana-grande.png](evidencia/fase5-06-ventana-grande.png) |
| TalkBack con las acciones de la ventana y el orden de ventanas de los `Popup` (RNF-005) | Con TalkBack activo, `dumpsys accessibility` lista, de arriba abajo, el `Popup` de la insignia (761,126)-(1060,183), el teclado, y la ventana de la Activity (donde viven la lista y la ventana flotante); `dumpsys window` añade el `Popup` de avisos en 0 × 0. Las acciones del asa («Mover a la esquina…», «Tamaño grande/medio», «Minimizar») y el anuncio «Mostrar avatar» de la burbuja las ejercita `AvatarWindowTest` con el motor simulado en este teléfono y en el emulador; la escucha con TalkBack de verdad queda para David en la certificación | registro 22:19:21; `AvatarWindowTest` 7/7 |
| La ventana con el teclado abierto | Ventana arrastrada abajo a la derecha (486,1338)-(1080,2080); al abrir el teclado (0,1560)-(1080,2400) sube a (486,818)-(1080,1560): su borde inferior coincide con el borde del teclado y conserva los 296,8 dp (había sitio; A-15 solo la reduce si no cabe). Al cerrar el teclado vuelve a (486,1338)-(1080,2080) | [fase5-07-ventana-sobre-el-teclado.png](evidencia/fase5-07-ventana-sobre-el-teclado.png), registro 22:49:15 |
| La ventana en apaisado (A-15) | Con el motor real la Activity no gira: el reproductor de Unity le pide `SCREEN_ORIENTATION_PORTRAIT` (`dumpsys activity`: `requestedOrientation=SCREEN_ORIENTATION_PORTRAIT`, `manifest-orientation=UNSPECIFIED`; `ProjectSettings.asset` del proyecto Unity lleva `defaultScreenOrientation: 0`), así que `wm user-rotation lock 1` deja la pantalla en vertical; seguimiento para el repositorio Unity en [docs/unity.md](../../docs/unity.md). Con `mockDevDebug` en el mismo teléfono (`mLastOrientation=-1`) la pantalla gira y la ventana se reduce de los 237,6 dp nominales a (106,220)-(634,880) = 211,2 × 264,0 dp para caber en el alto disponible, con 0,0 % de negro; el margen superior de la lista (el alto de la ventana) deja las categorías por debajo del pliegue, alcanzables desplazando | [fase5-08-apaisado.png](evidencia/fase5-08-apaisado.png), registro 23:00:04 y 23:00:49 |
| Tamaño del archivo empaquetado (RNF-003) | `core/database/src/main/assets/catalog.json`: 81 855 bytes (80 KB), por debajo de 300 KB. `scripts/sync_catalog.py` con el repositorio Unity copia y confirma la versión `dbc15dc9` en `assets/bin/Data/2bd46f6b…` (código 0); apuntado a un módulo sin ella termina con 2 sin copiar | registro 22:27:02; salida del script en el registro de la sesión |
| Siembra inicial | `pm clear` y arranque, tres veces, con `unityDevDebug` (Unity cargando en paralelo): 1 459, 1 014 y 952 ms; en las pasadas de sincronización, 578 a 1 879 ms. Con `mockDevDebug` en el mismo teléfono (sin Unity): 620, 1 027 y 517 ms. Desglose con `mockDevDebug` (temporizadores temporales): leer y parsear el JSON 401, 509 y 527 ms; escribir en Room 364, 339 y 647 ms. **No cumple los 300 ms** que fijó la tarea: la siembra corre en segundo plano desde el arranque y la pantalla del catálogo muestra «Preparando el catálogo…» hasta que termina, así que el usuario solo la nota si entra al catálogo en el primer segundo; queda para David decidir si se relaja el criterio o se optimiza (parser a mano o base precompilada con `createFromAsset`) | registro 22:26:52 a 22:27:02 y 22:54:50 a 22:55:08 |

**Problemas encontrados y corregidos**

- **«Atrás» no hacía nada con el motor real.** El reproductor de Unity registra en la ventana de la Activity un
  `OnBackInvokedCallback` con prioridad 1 (`com.unity3d.player.a.c`; `dumpsys activity top` lo listaba como «Top
  Callback»), por encima del `OnBackPressedDispatcher` (prioridad 0) y del teclado: ni el `BackHandler` del catálogo ni
  el cierre del teclado recibían la pulsación. Corrección en `:core:signavatar`: `UnityBackBridge` registra por cada
  Activity otro callback con `PRIORITY_OVERLAY` que cierra el teclado si está abierto o llama a `onBackPressed()`;
  `UnityPlayerHolder.create` lo instala y `onDestroy` lo retira (`UnityPlayerHolderTest`, dos pruebas nuevas).
  Comprobado en el teléfono: desde Familia, «atrás» vuelve a las categorías y, con el teclado abierto, lo cierra y la
  ventana baja a su esquina (registro 22:49:15). Documentado en [docs/unity.md](../../docs/unity.md).
- **Con el motor simulado no se reproducía.** No es un fallo de la app: TalkBack, activado por `adb` en el paso de
  accesibilidad, no se desactivaba con `settings put … ""` y seguía interceptando toques y gestos; el guion ahora borra
  la clave y para el proceso. Con el teclado abierto, un `input swipe` sobre Gboard escribe por deslizamiento.

**Observaciones**

- Las ventanas de la app con el catálogo abierto (`dumpsys window`): el `Popup` de avisos (0 × 0), el de la insignia,
  el teclado cuando está y la Activity; la ventana flotante y la lista están en la misma ventana que la Activity, por lo
  que `uiautomator` sí las ve (al contrario que los `Popup`).
- Compose funde en la fila pulsable la descripción «Reproduciendo» de su icono: para `uiautomator` el nodo con esa
  descripción abarca la fila entera, no el icono.
- `logcat` sin `E Unity`, `F libc`, `SIGSEGV` ni `FATAL EXCEPTION` en toda la sesión.

## Fase 6 (T39): la cabecera del avatar con el motor real y en los AVD

**Fecha:** 2026-10-21. **Qué se comprueba:** la cabecera colapsable que sustituye a la ventana flotante (A-16, A-17,
D-07) con `unityDevDebug` en el moto g84 y, con `mockDevDebug`, cuántas filas deja ver en un teléfono bajo y cómo se
porta con el teclado en API 29.

**Corrección tras la revisión (2026-10-21).** La primera versión de esta sección afirmaba que la cabecera expandida
mostraba el torso y que al volver al traductor se veía el encuadre guardado, y sus propias capturas lo desmentían: al
entrar al catálogo se veía el cuerpo entero en pequeño en la cabecera y, al volver, el avatar salía cortado y estirado
en el traductor. La causa estaba en el motor: `AvatarFraming.Frame` (Rimaq) coloca la cámara con el aspecto
que tiene el visor al recibir `SetFraming` y no vuelve a encuadrar cuando el visor cambia de tamaño; la app pedía el
torso al entrar, todavía con el rectángulo del traductor, y restauraba el encuadre guardado al salir, todavía con el de
la cabecera. El adaptador de Unity vuelve ahora a pedir el último encuadre en cada cambio de tamaño de la superficie y
otra vez 150 ms después (`UnitySignAvatarGateway.refitFraming`, plan §8). Además, la píldora del menú de la 012 (su T27)
ya sustituye a la barra inferior, así que el área del catálogo es más alta. Lo de abajo con el motor real se grabó de
nuevo con ese código (`024abca` más el guion adaptado a la píldora); lo anterior queda solo en la historia de Git. Las
dos filas de los AVD **no**: son de la pasada de las 12:46 y las 12:52, anterior a `af33f6f` (márgenes), `81c24c9` (la
píldora) y `024abca`, y su registro se sobrescribió; se vuelven a grabar con el código de la certificación.

**Segunda revisión (2026-10-21).** Una verificación independiente de los arreglos encontró que esta tabla describía
mejor de lo que muestran sus hojas los cambios de encuadre, y tres defectos que se corrigieron en `2335c1e` y en el
commit del reajuste: salir del detalle escribiendo guardaba el expandido que el detalle fuerza; una orden repetida
reiniciaba la animación de la cabecera; y si el motor caía con la cabecera compacta nadie anunciaba el motivo. El
reajuste del encuadre pasa a `RefitOnResize`: como mucho una orden por fotograma del motor en reposo (100 ms; la escena
va a 10 por segundo) y otra 300 ms después del último cambio de tamaño, en lugar de una por fotograma de la pantalla y
otra a los 150 ms. Con el motor real en el moto g84 el encuadre sigue llegando al pedido: cuerpo entero en el
traductor, torso expandida, la cara compacta, el cuerpo entero al volver al traductor y la cara al volver compacta
([fase6-11-reajuste-traductor.png](evidencia/fase6-11-reajuste-traductor.png),
[fase6-12-reajuste-expandida.png](evidencia/fase6-12-reajuste-expandida.png),
[fase6-13-reajuste-compacta.png](evidencia/fase6-13-reajuste-compacta.png),
[fase6-14-reajuste-vuelta-al-traductor.png](evidencia/fase6-14-reajuste-vuelta-al-traductor.png),
[fase6-15-reajuste-vuelta-compacta.png](evidencia/fase6-15-reajuste-vuelta-compacta.png)).

**Procedimiento:** [fase6-guion.py](evidencia/fase6-guion.py) conduce la app por `adb` y deja el registro en
`fase6-guion.log` (no se versiona, como los registros de las fases anteriores): la pasada con el motor real es la de
14:46 a 14:52; las de los AVD (12:46 y 12:52) se sobrescribieron con ella, y en la certificación se grabaron de nuevo con el código de entonces (las dos filas de los AVD). El escenario se anuncia como «Avatar listo»
y su rectángulo es el del avatar; compacta, `uiautomator` lista en su lugar la cara, un botón «Mostrar avatar» que lo
cubre entero. El estado de la cabecera se lee del botón de la franja («Ocultar avatar» expandida, «Mostrar avatar»
compacta) y las secciones se eligen en la píldora (el ítem activo muestra su nombre; los demás, su descripción). Negro:
un píxel con los tres canales por debajo de 40, como en las fases anteriores; las grabaciones son a 15 fotogramas por
segundo y cada hoja empieza en el fotograma en que la imagen cambia.

| Comprobación («Hecho cuando») | Resultado | Evidencia |
|-------------------------------|-----------|-----------|
| La lista bajo la cabecera expandida y la cara en la franja compacta | La primera vez, expandida: avatar (0,266)-(1080,1072), 322 dp de alto (el 40 % del área, que ya llega hasta abajo, bajo la píldora), con el torso, de la cabeza a las caderas; franja (0,1106)-(1080,1198) y la primera fila («abuela») debajo de ella. Compacta: la cara en un círculo de 56 dp (140 px) en (10,276)-(150,416), encuadrada a la cara y los hombros, con la franja a su lado y la lista debajo. 0,1 % de negro (trazos de la lista) | [fase6-01-familia-expandida.png](evidencia/fase6-01-familia-expandida.png), [fase6-02-familia-compacta.png](evidencia/fase6-02-familia-compacta.png), [fase6-02-cara-recorte.png](evidencia/fase6-02-cara-recorte.png), registro 14:46:27 a 14:46:34 |
| La entrada al catálogo con la cabecera compacta guardada, sin pasar por expandida y sin negro | Reabierta la app, Traductor → Catálogo: desde el primer fotograma del catálogo la franja está compacta (f057) y el escenario va del rectángulo del traductor directamente al círculo de la cara (f061 a f064), sin detenerse en el rectángulo expandido; en el círculo, la cara. 107 fotogramas, negro máximo 0,5 % | [fase6-transicion-traductor-a-catalogo-compacta.png](evidencia/fase6-transicion-traductor-a-catalogo-compacta.png), [fase6-03-entrada-compacta.png](evidencia/fase6-03-entrada-compacta.png), registro 14:46:59 |
| «mama» resaltada mientras se signa en la cabecera | Con la cabecera compacta, «Reproducir seña mama»: la cabecera se expande antes de la seña (captura 1, aún creciendo) y en las capturas 2 y 3 Lucía signa con el torso en la cabecera expandida, con la fila «mama» en naranja, su icono «Reproduciendo» y «mama» en la franja; en la 4 y la 5 la seña terminó y la cabecera sigue expandida | [fase6-04-mama-1.png](evidencia/fase6-04-mama-1.png) a [fase6-04-mama-5.png](evidencia/fase6-04-mama-5.png), registro 14:47:20 a 14:47:25 |
| «Reproducir todo» de Colores con «n de m» en la franja | La franja dice «anaranjado» y «2 de 12» mientras suena la categoría, y la fila en curso se resalta | [fase6-05-colores-n-de-m.png](evidencia/fase6-05-colores-n-de-m.png), registro 14:47:52 |
| La vuelta al traductor mientras signa, sin perder la seña y con el encuadre guardado | Con Colores sonando, al pasar al traductor la cola sigue: el traductor muestra el texto de la categoría con la seña en curso resaltada y Lucía signa de cuerpo entero, de la cabeza a las botas, como en [fase1-01-traductor-listo.png](evidencia/fase1-01-traductor-listo.png): es el encuadre guardado del traductor (`Full`, el icono de cuerpo del botón de encuadre) | [fase6-06-traductor-mientras-signa.png](evidencia/fase6-06-traductor-mientras-signa.png), [fase6-06b-traductor-encuadre-guardado.png](evidencia/fase6-06b-traductor-encuadre-guardado.png), registro 14:48:09 a 14:48:15 |
| Grabaciones de traductor ↔ catálogo y expandida ↔ compacta por botón, por desplazamiento y soltando a medias, con 0 % de negro y sin tirones | Negro máximo en la zona del avatar: traductor → catálogo 0,3 %, catálogo → traductor 0,6 %, plegar con el botón 0,4 %, desplegar con el botón 0,8 %, plegar desplazando 0,5 %, desplegar desplazando 0,6 %, soltar al 30 % 0,1 % (vuelve a expandida), soltar al 70 % 0,5 % (se pega a compacta). Ningún fotograma pasa del 5 %; lo que cuenta como negro son los trazos oscuros de los textos y los iconos que entran en la zona. Al desplazar y al soltar a medias el avatar se encoge y crece fotograma a fotograma, sin saltos, y el encuadre cambia a la cara al pegarse a compacta. Con el botón el encuadre cambia al pulsar, como pide D-07: un fotograma con la cara grande en el rectángulo aún expandido (plegar, f053) antes de que encoja. **Hay tirones en los cambios de sección**, aunque el estado final es el pedido (torso en la cabecera, cuerpo entero en el traductor): el encuadre de la sección nueva llega antes de que el rectángulo se mueva, y después hay fotogramas con la escala oscilando o la imagen estirada. Catálogo → traductor: cuatro fotogramas con el cuerpo entero dentro de la cabecera (f053 a f056) y tres estirados (f058 a f060); traductor → catálogo: dos con el torso dentro del rectángulo del traductor (f055 y f056) y tres con la escala cambiando (f057 a f059). No es negro, no ocurre dentro de la cabecera y no lo cubre el plan B de §8, que es para el gesto; queda abierto (ver la observación sobre la espera al entrar) y lo juzga la certificación con la medición de transiciones de la 012 (su T53) | [fase6-transicion-traductor-a-catalogo.png](evidencia/fase6-transicion-traductor-a-catalogo.png), [fase6-transicion-catalogo-a-traductor.png](evidencia/fase6-transicion-catalogo-a-traductor.png), [fase6-transicion-boton-plegar.png](evidencia/fase6-transicion-boton-plegar.png), [fase6-transicion-boton-desplegar.png](evidencia/fase6-transicion-boton-desplegar.png), [fase6-transicion-desplazar-plegar.png](evidencia/fase6-transicion-desplazar-plegar.png), [fase6-transicion-desplazar-desplegar.png](evidencia/fase6-transicion-desplazar-desplegar.png), [fase6-transicion-soltar-cerca-de-expandida.png](evidencia/fase6-transicion-soltar-cerca-de-expandida.png), [fase6-transicion-soltar-cerca-de-compacta.png](evidencia/fase6-transicion-soltar-cerca-de-compacta.png), registro 14:49:15 a 14:51:14 |
| El teclado abierto con la cabecera compacta | Al tocar la búsqueda la cabecera se compacta; teclado (0,1560)-(1080,2400), franja (0,300)-(1080,392) y la cara por encima, y la píldora se queda bajo el teclado. Al cerrar el teclado la cabecera sigue compacta | [fase6-07-teclado-cabecera-compacta.png](evidencia/fase6-07-teclado-cabecera-compacta.png), registro 14:51:30 |
| Con TalkBack, el orden de ventanas y la franja con el título y «n de m» | Con TalkBack activo y Colores sonando (reproducir con doble toque), las ventanas de la app de arriba abajo son el `Popup` de avisos (0 × 0), el de la insignia, el teclado y la Activity: la cabecera, la franja y la píldora van en la ventana de la Activity. La franja expone «azul» y «3 de 12» como textos de un mismo nodo agrupado (`mergeDescendants`, región viva). La escucha con TalkBack de verdad queda para David en la certificación, como en las fases anteriores | registro 14:52:07 |
| Con `mockDevDebug`, filas visibles con la cabecera expandida en `maki_x86_64_55in` | Grabado de nuevo en la certificación (2026-10-22, `2ba8f1d`, con la píldora de la 012). 1080 × 2160 a 440 ppp: con la cabecera expandida (el guion la despliega con su botón, porque buscar Familia desplazando la cuadrícula la pliega), avatar (0,242)-(1080,956), 260 dp, y lista (0,1132)-(1080,1817) hasta la píldora: se ven 3 filas de Familia, una menos que con la barra inferior, porque el área es más alta y el avatar ocupa su 40 %. Es el riesgo de §8 («pocas filas sin plegar»): el primer desplazamiento pliega la cabecera | [fase6-08-55in-familia-expandida.png](evidencia/fase6-08-55in-familia-expandida.png), registro de la certificación 00:23:14 a 00:23:21 |
| Con `mockDevDebug`, el teclado en `Pixel_4_-_API_29_-_10` | Grabado de nuevo en la certificación (2026-10-22, `2e6aef7`). El teclado no encoge el área: el avatar mide lo mismo con y sin teclado ((0,259)-(1080,1015)). Con el teclado de la búsqueda la cabecera se compacta; desplegada con su botón, la franja (0,1054)-(1080,1152) queda por encima del teclado, que declara su contenido desde y = 1375 y se ve desde 1454. El final de la lista se alcanza con gestos rápidos: la última tarjeta, Verbos (130 señas), queda entera sobre el teclado ([captura](evidencia/fase6-10-api29-teclado-final-de-la-lista.png); su recuento, de y = 1361 a 1414, está por debajo de los 1375 que declara Gboard pero por encima de lo que pinta). Un arrastre lento y corto en la franja baja que deja el teclado pliega la cabecera menos de la mitad y, al soltarlo, vuelve a expandida, como pide el pegado de la cabecera; el guion usa gestos rápidos | [fase6-09-api29-teclado-expandida.png](evidencia/fase6-09-api29-teclado-expandida.png), [fase6-10-api29-teclado-final-de-la-lista.png](evidencia/fase6-10-api29-teclado-final-de-la-lista.png), registro de la certificación 00:04:52 a 00:05:18 |

**Observaciones**

- Al buscar una categoría lejana (Verbos) desplazando con el dedo la lista de categorías, la cabecera se pliega: es el
  comportamiento pedido (el gesto de la lista pliega la cabecera) y el guion la despliega con el botón antes de medir.
- Al entrar en el catálogo con el motor real, el escenario se queda unos 270 a 330 ms (cuatro o cinco fotogramas a
  15 fps) en el rectángulo del traductor, ya con el encuadre de la cabecera y tapando la lista, antes de encogerse en
  unos 200 ms (hoja de la entrada compacta, f056 a f063). El anfitrión no lo retiene: una sonda con el motor simulado
  y el reloj de pruebas en el moto g84 midió que el hueco del catálogo aparece en el fotograma 2 tras la pulsación, la
  superficie empieza a moverse en el 5 y llega a la cara en el 19 (unos 250 ms). La espera es del primer fotograma
  del catálogo con Unity en marcha; no deja negro ni incumple RF-016, y queda para la medición de transiciones de la
  012 (su T53). Las hojas apuntan a que toda la ventana espera, no solo el escenario: en esos fotogramas tampoco
  aparece la sección nueva. Una explicación que encaja, por comprobar en la T53, es que la `SurfaceView` espera a que
  Unity pinte con el tamaño nuevo antes de que la ventana muestre el fotograma, y Unity en reposo pinta a 10 por
  segundo (la tasa es de la 004); mientras tanto el motor ya pinta, con el tamaño viejo, el encuadre que pidió la
  sección nueva, que es el tirón de la fila de las grabaciones.
- En API 29 un arranque de la app tras `pm clear` terminó con un cierre nativo del `RenderThread` del emulador (`GL
  error 0x506` en `OpenGLRenderer`, `SIGABRT`), ajeno a la app: los arranques anteriores y el siguiente en el mismo AVD
  fueron normales.
- `logcat` sin `E Unity`, `F libc`, `SIGSEGV` ni `FATAL EXCEPTION` en toda la sesión del moto g84.
- Suites instrumentadas tras la revisión con el motor simulado: `AvatarHeaderTest` 18 de 18 y `CatalogFlowTest`,
  `CatalogEngineStatesTest`, `TranslatorAppendTest` y `MainActivityMockTest` en verde, en el moto g84 y en
  `maki_x86_64_api36`.

## Suite completa tras la fase 6 (T41)

**Fecha:** 2026-10-21, en `922f8ce` más la documentación de la T41. Todas terminan con 0:

| Comando | Resultado |
|---------|-----------|
| `./gradlew test lint detekt` | 396 pruebas JVM, 0 fallos; lint y detekt sin errores (los avisos de lint son los de versiones nuevas y orientación, anteriores) |
| `./gradlew -p build-logic test` | En verde |
| `./gradlew :core:database:connectedDebugAndroidTest` | 10 de 10 en el moto g84 y 10 de 10 en `maki_x86_64_api36` |
| `./gradlew :app:connectedMockDevDebugAndroidTest` | 120 de 120 en el moto g84 y 120 de 120 en `maki_x86_64_api36` (incluidas `AvatarHeaderTest`, 15, y las clases del catálogo adaptadas a la cabecera) |
| `python -m unittest discover -s tools/tests` | 29 pruebas, OK |
| `check_versions`, `check_design_tokens`, `check_remote_config`, `check_forbidden_imports` | 0 |
| `audit_modules.py` y `audit_security.py` | 21 módulos y 239 archivos, 0 errores y 0 avisos |

## Segunda ronda de la certificación (T56): la base de las versiones 1 y 2 sube a la 3

**Fecha:** 2026-10-22, en el moto g84 con `mockDevDebug`. Guion: [evidencia/t56-migracion.py](evidencia/t56-migracion.py)
(`t56-migracion.py ZT322JPN6C specs/003-catalogo-de-senas/evidencia <apk actual> <apk v1> <apk v2>`). Las APK
antiguas se compilaron en `e896ee6` (base de la versión 1, justo antes de `fe5aa25`) y en `96201e6` (versión 2). Para
cada una: instalación limpia, arranque hasta que la siembra llena la base, la app actual encima con `adb install -r`,
y la base leída con `run-as` (`PRAGMA user_version` y la columna `normalized`; el separador de entradas se imprime
como « | »).

| Base de partida | Antes | Después de actualizar |
|-----------------|-------|-----------------------|
| Versión 1 | versión 1, 859 señas; `dentifrico` = «dentifrico dentifrico pasta_dental», `frente_cuerpo` = «frente_cuerpo frente_cuerpo» | versión 3, 859 señas; «dentifrico \| dentifrico \| pasta dental», «frente cuerpo \| frente cuerpo» |
| Versión 2 | versión 2, 859 señas; «dentifrico \| dentifrico \| pasta_dental», «frente_cuerpo \| frente_cuerpo» | versión 3, 859 señas; las mismas columnas que desde la versión 1 |

Búsquedas en la pantalla tras actualizar, iguales desde las dos bases (capturas `evidencia/t56-v1-*.png` y
`evidencia/t56-v2-*.png`):

| Consulta | Resultado | A |
|----------|-----------|---|
| «frente cuerpo» | la fila «frente cuerpo» bajo «Cuerpo y salud» | A-26 |
| «pasta dental» | «dentifrico» bajo «Casa» | A-26 |
| «no se» | «No hay una seña para “no se”; el avatar la deletreará» (ya no cruza a «senos») | A-24 |
| «seno» | «senos» | A-24 |

En la captura de «frente cuerpo» la línea de palabras aún decía «frente_cuerpo»: de ahí A-29 y la T57, que muestran
con espacio las palabras con guion bajo.

## Segunda ronda de la certificación (T50): con el motor real, la palabra con la que el motor signa cada seña

**Fecha:** 2026-10-22, en el moto g84 con `unityDevDebug`. Guion:
[evidencia/t50-motor-real.py](evidencia/t50-motor-real.py) (`t50-motor-real.py ZT322JPN6C
specs/003-catalogo-de-senas/evidencia`). Unity solo escribe en logcat sus eventos dentro del editor, así que, como en
la fase 5, se compiló una variante **sin commit** cuyo `UnitySignAvatarGateway.dispatch` escribe con la etiqueta
`MakiEvidence` el tipo, la clase, la glosa y el índice de cada evento, nunca el texto; el adaptador se restauró
después (`git status` limpio en `core/signavatar`).

| Seña («Reproducir» en su fila) | Antes (hallazgo H-16) | Eventos tras A-25 |
|-------------------------------|------------------------|-------------------|
| `como` (Preguntas y pronombres) | signaba `comer` | un `span` `sign` con glosa `como` |
| `el` | se deletreaba | un `span` `sign` con glosa `el` |
| `que` | se deletreaba | un `span` `sign` con glosa `que` |
| `si` | se deletreaba | un `span` `sign` con glosa `si` |
| `tu` | se deletreaba | un `span` `sign` con glosa `tu` |
| `te` (Comida) | se deletreaba | un `span` `sign` con glosa `te` |
| «Reproducir todo» de Preguntas y pronombres | las cinco de arriba deletreadas o en `comer` | 42 tramos, las 42 glosas signadas, ninguna letra |

Capturas `evidencia/t50-como.png`, `t50-el.png` y `t50-te.png`, al terminar cada una (Lucía en reposo; la cabecera de
la lista ya muestra «Preguntas y pronombres 42» con «Reproducir todo» al lado, 012 A-12). `frente_cuerpo` sigue sin
signarse como seña propia: limitación conocida de A-25, con seguimiento en Rimaq.

## Revisión de H-34 de la certificación: «Atrás» con el motor real (`UnityBackBridge`)

**Fecha:** 2026-10-22, en el moto g84 con `unityDevDebug` (sin instrumentación). Guion:
[evidencia/h34-atras-motor-real.py](evidencia/h34-atras-motor-real.py) (`h34-atras-motor-real.py ZT322JPN6C
specs/003-catalogo-de-senas/evidencia`). `WindowUnityBackBridge` no tiene prueba automática (`UnityPlayerHolderTest`
solo comprueba que el holder instala y retira el puente con `FakeUnityBackBridge`), así que se comprueba a mano:

| Paso | Resultado |
|------|-----------|
| El motor real queda listo («Avatar listo») | bien |
| Catálogo › Familia › detalle de «abuela» | bien ([h34-detalle.png](evidencia/h34-detalle.png)) |
| «Atrás» desde el detalle vuelve a la lista de Familia (con «Reproducir todo») | bien ([h34-vuelta-a-la-lista.png](evidencia/h34-vuelta-a-la-lista.png)) |
| «Atrás» desde la lista vuelve a las categorías | bien |
| Con «mama» escrita en la búsqueda y el teclado abierto, «Atrás» cierra el teclado y deja la búsqueda | bien ([h34-teclado-abierto.png](evidencia/h34-teclado-abierto.png), [h34-teclado-cerrado.png](evidencia/h34-teclado-cerrado.png)) |

Completa la comprobación de la T30 (de Familia a las categorías y el cierre del teclado), que no recogía la vuelta del
detalle a la lista.

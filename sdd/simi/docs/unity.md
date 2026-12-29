# El módulo Unity en Maki Simi

Actualizado: 2026-10-19. El avatar de señas es un proyecto Unity aparte (Rimaq,
clonado en esta máquina en `C:/Users/david/unity/gesturetalk-unity`). Se exporta como módulo Gradle `unityLibrary` y
entra en esta app como `:core:unity`, detrás del puerto `SignAvatarGateway` que implementa `:core:signavatar`. El
contrato de órdenes y eventos es `docs/android/api-android.md` de ese repositorio.

## Exportar

En Unity 6000.6.2f1 con Android Build Support: menú **Rimaq > Exportar unityLibrary (Android)**. Deja la
exportación en `../makisimi-android-export` (al lado del repositorio Unity) con el módulo autocontenido en
`unityLibrary/`. Para producción, el proyecto Unity quita antes el paquete `com.unity.ai.assistant` (ahorra unos 25 MB).

## Traer el módulo

```bash
python scripts/sync_unity.py C:/Users/david/unity/makisimi-android-export
```

El script:

1. Comprueba que existe `unityLibrary/build.gradle`; si no, no toca nada.
2. Copia el módulo en espejo sobre `core/unity/unityLibrary/` (borra lo que sobra, conserva `build/`, que guarda la caché
   de IL2CPP: compilar `libil2cpp.so` desde cero tarda minutos).
3. Copia `libs/unity-classes.jar` a `core/signavatar/libs/`. Ese jar (183 KB) sí se versiona: es lo único que
   `:core:signavatar` necesita para compilar. Si cambió, commitéalo.
4. Comprueba que el `ndkPath` que el exportador escribió en `build.gradle` existe en esta máquina.

La carpeta `core/unity/unityLibrary/` está en `.gitignore`: no se edita ni se versiona.

## Qué hace Gradle con él

- `settings.gradle.kts` incluye `:core:unity` solo si existe `core/unity/unityLibrary/build.gradle`.
- Sin el módulo, las variantes `unity*` se deshabilitan; pedir una (`assembleUnityDevDebug`) falla al configurar con el
  mensaje que nombra este script. El trabajo diario es con la variante `mockDevDebug` (motor simulado).
- `:core:signavatar` compila contra el jar (`compileOnly`) y solo en ejecución usa `:core:unity` (`runtimeOnly`).
- Los `abiFilters` del flavor `unity` se calculan de las carpetas presentes en `unityLibrary/src/main/jniLibs`
  (hoy `arm64-v8a`; si exportas con `X86_64` para el emulador, aparece solo).
- `build.gradle.kts` (raíz) marca la tarea `buildIl2Cpp` del módulo como no compatible con la caché de configuración
  (usa `project` en tiempo de ejecución), así que solo las variantes `unity*` pierden la caché.
- `buildIl2Cpp` lee las propiedades `unity.androidSdkPath` y `unity.androidNdkPath` con `getProperty`. Si no las
  defines en `~/.gradle/gradle.properties` ni con `-P`, `build.gradle.kts` las deriva de `local.properties`
  (`sdk.dir`) y del `ndkPath` del propio `build.gradle` del módulo. No se versionan rutas de máquina.
- El manifiesto del módulo declara su propia `UnityPlayerActivity` como LAUNCHER con `hardwareAccelerated="false"`;
  `app/src/unity/AndroidManifest.xml` la elimina para que la app tenga un solo ícono y Compose acelerado.
- La versión de tienda optimiza también los recursos, y el reproductor busca los suyos por su nombre
  (`getIdentifier`), algo que el análisis no ve. `core/signavatar/src/main/res/raw/signavatar_keep.xml` conserva los
  que trae `unityLibrary` (textos, colores, el id de la superficie y los estilos); sin él, `unityDevRelease` se cierra
  al crear el reproductor (012, T53). Tras sincronizar una exportación nueva, arranca `unityDevRelease` y comprueba que
  llega a «Avatar listo»: si el módulo trae recursos nuevos, añádelos a ese archivo.

## Problemas típicos

| Síntoma | Causa y solución |
|---|---|
| `El módulo Unity no está en core/unity/unityLibrary` | No se ha sincronizado: ejecuta el script con la carpeta de exportación. |
| `Could not get unknown property 'unity.androidNdkPath'` | El módulo se incluyó fuera del flujo normal; `build.gradle.kts` la define al incluir `:core:unity`. Comprueba que `local.properties` tiene `sdk.dir`. |
| El `ndkPath` no existe en esta máquina | El exportador escribe la ruta del NDK de Unity de quien exportó. Instala el mismo módulo Android Build Support de Unity o reexporta aquí. |
| `Configuration cache problems` al compilar `unity*` | Esperado y degradado a aviso: `buildIl2Cpp` no es compatible con la caché. |
| Dos íconos de la app | Falta el manifiesto de `app/src/unity/` que quita `UnityPlayerActivity`. |
| `libc++_shared.so` duplicada | `packaging { jniLibs { pickFirsts } }` lo resuelve; lo configura el plugin de aplicación. |
| La versión de tienda se cierra al arrancar con `Resources$NotFoundException` desde `com.unity3d.player` | La optimización quitó un recurso que Unity busca por su nombre: añádelo a `core/signavatar/src/main/res/raw/signavatar_keep.xml` (ver arriba). |
| «Atrás» no hace nada con el motor real (ni cierra el teclado) | El reproductor registra en la ventana de la Activity un `OnBackInvokedCallback` con prioridad 1 que se queda con la pulsación. `UnityBackBridge` (`:core:signavatar`) registra otro con `PRIORITY_OVERLAY` por cada Activity que cierra el teclado o llama al `OnBackPressedDispatcher`; si vuelve a fallar, comprueba que `UnityPlayerHolder.create` sigue instalándolo. |
| El avatar no se ve o sale sobre gris o negro | Ver «Solución de problemas» en `docs/android/android-integration.md` del repositorio Unity. En esta app la `SurfaceView` va **encima** de la ventana con formato translúcido (`UnityAvatarView`, 003 D-02) y el escenario pide `SetBackgroundTransparent`: si sale negro, el motor no procesó la orden de fondo transparente; si sale gris, falta `Preserve framebuffer alpha` en la exportación. |
| Todo el escenario (la escena y el fondo de la sección, no el avatar) sale con un velo gris de un 16 % que no se va, y empieza al escribir con teclas | Es el resalte de foco de Android (`defaultFocusHighlightEnabled`), que la ventana pinta sobre la vista enfocada de Unity cuando el teléfono sale del modo táctil por un evento de tecla (`adb shell input text`, un teclado físico o Bluetooth, DeX) y que se ve por debajo de la superficie transparente. `UnityAvatarView` lo desactiva en la vista y en la superficie al adjuntarlas; si vuelve, comprueba que siga desactivado. |

## Mantener la referencia en el repositorio Unity

El repositorio Unity guarda un adaptador Kotlin de referencia y un comprobador (`tools/check_android_docs.py`) de que
el contrato y el adaptador coinciden. La fuente de verdad del adaptador es `:core:signavatar` de esta app; cuando el
puente cambie, se actualiza aquí primero y después la copia de referencia de aquel repositorio.

## La clase receptora de eventos

Unity llama por JNI al método estático `onEvent(String)` de la clase que configura el campo «Receiver Class» de
`SignBridge` en la escena `Menu.unity`: `com.makisimi.app.SignAvatarReceiver`, el valor por defecto que documenta
`api-android.md` y que `:core:signavatar` define con ese nombre fijo en todos los sabores. Si esa clase no existe, el
motor prueba `<applicationId>.SignAvatarReceiver` y, si tampoco, avisa una vez en logcat y deja de enviar eventos (el
avatar nunca llega a «listo»). Hasta el 2026-10-19 la escena apuntaba a `com.bernardo.talk.SignAvatarReceiver`
(corregido en el commit `886e271` de Rimaq) y `:app` necesitaba los puentes
`com.makisimi.app.dev.SignAvatarReceiver` y `com.makisimi.app.qa.SignAvatarReceiver`; la 002 los retiró.
`ReceiverClassTest` comprueba en cada variante `unity*` que la clase fija y su método estático existen, y
`scripts/sync_unity.py` avisa si la escena exportada aún nombra la clase antigua (el nombre va en claro en
`src/main/assets/bin/Data/level0`).

## Orden de la superficie y fondo transparente (003, D-02; revisa 002 D-21)

`UnityAvatarView` adjunta la `SurfaceView` de Unity con `setZOrderOnTop(true)` y formato translúcido, como en 001: la
superficie va **encima** de la ventana y el escenario pide al motor `SetBackgroundTransparent` una sola vez, al
componerse (`StageUiIntent.BackgroundRequested`). Por el rectángulo del avatar se ve su cuerpo y, detrás, el fondo
de la sección (en el catálogo, la cabecera no pinta nada bajo el avatar, 003 D-07). En la cabecera compacta el
rectángulo baja a 56 dp y Unity sigue pintando la cara en él, sin negro (comprobado con el motor real en la 003, T39).
Detrás del avatar, el escenario pinta la escena que publica cada sección (012, D-07): la forma turquesa clara del
traductor y la tarjeta de la familia en la cabecera del catálogo. Como el fondo del motor es transparente, la escena se
ve alrededor de Lucía sin que Unity sepa nada de ella. La zona del traductor termina encima de la píldora del menú
(012, D-12), así que ningún píxel de la superficie, que va encima de la ventana, cae sobre ella.

El motor encuadra con el aspecto que tiene el visor al recibir `SetFraming` (`AvatarFraming.Frame` en
`Assets/Scripts/Runtime/Bridge/AvatarFraming.cs` del repositorio Unity) y no vuelve a encuadrar cuando el visor cambia
de tamaño. Por eso `UnityAvatarView` pide al gateway `refitFraming()` mientras la superficie cambia de tamaño, como
mucho una vez cada 100 ms (un fotograma del motor en reposo, que va a 10 por segundo), y otra vez 300 ms después del
último cambio (`RefitOnResize`): el adaptador reenvía el último encuadre pedido. Sin ello, el torso pedido al
entrar al catálogo con el rectángulo del traductor se veía como el cuerpo entero en pequeño en la cabecera, y el
encuadre restaurado al volver quedaba cortado (revisión de la fase 6 de la 003). Queda propuesto a Rimaq
que el puente reencuadre solo al cambiar el aspecto. El escenario ya no manda el color de fondo del tema ni cubre la
superficie con un velo mientras carga (001 A-12 queda sin efecto): la zona que Unity aún no ha pintado es
transparente, así que en las transiciones entre secciones no hay fotogramas negros (003 RNF-006; prueba de viabilidad
en `specs/003-catalogo-de-senas/spike/avatar-flotante.md`). El coste es que lo que se pinte sobre el avatar en la
misma jerarquía queda bajo sus píxeles cuando se cruzan: los botones flotantes, el lápiz y los avisos del traductor,
el indicador de carga y el error del escenario y la insignia de entorno van en `Popup` (otra ventana) medidos con su
contenido. La 002 (D-21) había puesto la superficie bajo la ventana con `setZOrderMediaOverlay(true)` y el color del
tema por `SetBackground`; con un único anfitrión del avatar (003 D-01) ese modo mostraba una franja negra en cada
cambio de sección y no dejaba ver la lista detrás. La guía del repositorio Unity describe este modo transparente.

## El catálogo de señas (003, D-06 y D-10)

El motor lleva dentro el catálogo de señas (`docs/android/catalog.json` del repositorio Unity, incluido en el módulo
como `TextAsset` en claro) y lo entrega con la orden `GetCatalog` (evento `catalog`); su versión viaja con `ready`
(`catalogVersion`). La app lo guarda en Room (`:core:database`) y, para no esperar al motor en el primer arranque, lo
siembra desde `core/database/src/main/assets/catalog.json`, copia del mismo archivo:

```bash
python scripts/sync_catalog.py C:/Users/david/unity/gesturetalk-unity
```

El script busca la versión del archivo en `assets/bin/Data` del módulo sincronizado y termina con 2 sin copiar si no
está (el módulo es de otro commit, o la exportación comprimió los assets); avisa si el archivo pasa de 300 KB
(RNF-003). `sync_unity.py` avisa cuando el archivo empaquetado deja de coincidir con el módulo recién traído. Tras
cada exportación con cambios en el catálogo: sincronizar el módulo, correr el script y commitear el archivo. Si aun
así las versiones difieren al arrancar, `SyncCatalogUseCase` pide el catálogo al motor y reemplaza el guardado; el
archivo solo evita la espera.

## Ajustes del reproductor que deben seguir así

Resueltos en Rimaq el 2026-10-19 (commits `ef8c83d`, `b54528d`, `886e271` y `4543ab8`, certificación de
002):

- `SignBridge.Fail` no incluye el texto del usuario en el mensaje de `NO_SIGNS` (RNF-003 de 002: nada del texto va a
  logcat). Si se añaden mensajes nuevos, nunca con el texto.
- `SignIKPlayer.Replay` vuelve a reproducir `LastText` entero aunque lo último fuera un tramo (`PlayRange`). La app
  sigue reenviando la frase con `Play` (002, D-16); puede volver a `Replay` cuando le convenga.
- «Start in fullscreen» e «Is Game» desactivados **por el propio exportador** (`AndroidExportPipeline`), no solo en
  `ProjectSettings.asset`: el editor conserva esos ajustes en memoria y una exportación hecha con el editor abierto
  reescribía el valor antiguo. Así el módulo no oculta la barra de navegación del sistema ni hace que Android trate la
  app como un juego (la app ya fija `appCategory="productivity"`). La barra de estado sigue oculta con el motor real:
  el módulo exporta `<meta-data android:name="unity.requested-visible-insets" android:value="NavigationBars"/>`
  (ajuste `androidRequestedVisibleInsets`, que el exportador no fuerza). Lo resuelve la app (004, D-14): véase «La
  barra de estado con el motor real».
- La escena `Menu.unity` configura la clase receptora `com.makisimi.app.SignAvatarReceiver` (véase «La clase receptora
  de eventos»).

## La barra de estado con el motor real (004, D-14 y A-16)

El módulo exportado pide al reproductor solo la barra de navegación
(`<meta-data android:name="unity.requested-visible-insets" android:value="NavigationBars"/>`), y con el motor real la
barra de estado quedaba oculta en toda la app (001 A-11, 002 H-14). La app no espera a otro ciclo de exportación:
`app/src/unity/AndroidManifest.xml` sobrescribe ese meta-dato dentro de `<application>`:

```xml
<meta-data
    android:name="unity.requested-visible-insets"
    android:value="StatusBars|NavigationBars"
    tools:replace="android:value" />
```

El reproductor parte el valor por la barra vertical y compara cada parte, sin distinguir mayúsculas, con
`statusBars`, `navigationBars`, `captionBar`, `allBars` y `none` (clase `Q` de `unity-classes.jar`). Sin
`tools:replace` la fusión de manifiestos falla por el valor distinto. Solo afecta al flavor `unity`; con `mock` la
barra de estado ya se ve.

Cómo comprobarlo:

```bash
./gradlew :app:processUnityDevDebugMainManifest :app:processUnityProdReleaseMainManifest
grep requested-visible-insets app/build/intermediates/merged_manifest/unityDevDebug/processUnityDevDebugMainManifest/AndroidManifest.xml
adb shell dumpsys window | grep -iE "statusBars.*visible"   # con unityDevDebug, igual que con mockDevDebug
```

Si una exportación futura cambia el nombre del meta-dato, la sobrescritura deja de surtir efecto sin error: hay que
repetir la comprobación con `dumpsys` tras cada actualización mayor de Unity. Al tocar el manifiesto se corre
`python .claude/skills/android-security/scripts/audit_security.py .`.

## Seguimiento para el repositorio Unity

- **Petición de la 004 (A-22).** Actualizar §6 de `docs/android/api-android.md` con los cuatro avatares que ya trae
  la escena exportada, y decir en §1 qué hacen `SetIdleMotion`, `SetFrameRates` y `SetBrightness` al rechazar un
  valor (si emiten un error, cuál, y si conservan el valor anterior). Mientras no lo diga, la app guarda y envía una
  vez el valor de fábrica y no reintenta (004, D-03); los tipos impiden enviar valores fuera de rango.
- **Barra de estado.** Si el exportador llega a forzar `androidRequestedVisibleInsets` con `StatusBars`, la
  sobrescritura de la app sigue siendo inocua; no hace falta retirarla.

- **Orientación.** `ProjectSettings.asset` lleva `defaultScreenOrientation: 0` (Portrait) y el reproductor de Unity
  pide esa orientación a la Activity que lo aloja. Coincide con la app, que es solo vertical (constitución 1.1.0, §2;
  `MainActivity` bloqueada en el manifiesto desde la 003, A-17): nada que cambiar en la exportación.
- Al cambiar la API, actualizar `api-android.md` y esta página.

## Exportación de producción

Para la build de la tienda el módulo se genera con `.\tools\export_release.ps1` del repositorio Unity (PowerShell,
con Unity cerrado): quita el asistente de IA, Sentis y los módulos del motor no usados, exporta con IL2CPP Master y
deja la carpeta en `C:/Users/david/unity/makisimi-android-export-release`. Después:

```bash
python scripts/sync_unity.py C:/Users/david/unity/makisimi-android-export-release
./gradlew :app:bundleUnityProdRelease
```

Los ajustes de la exportación (desarrollo y producción) viven solo en `AndroidExportPipeline.cs` del repositorio
Unity; el script solo prepara los paquetes y lo invoca. Resumen de los dos caminos en `core/unity/README.md`.

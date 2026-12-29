# Evidencia de la funcionalidad 004: avatar y apariencia

Comprobaciones, capturas y medidas de las tareas de la fase 21 y de las revisiones que piden las tareas y el plan
(§8 y §9). Las capturas y los scripts que las sacan están en [`evidencia/`](evidencia/). Cada tarea escribe su propia
sección.

## Fase 12: contrato MVI

T57, sobre `a9727d5`. `python specs/004-avatar-y-apariencia/evidencia/nombres-de-pruebas.py AvatarSettingsViewModelTest feature/avatar/presentation/src/test/kotlin/com/makisimi/feature/avatar/presentation/AvatarSettingsViewModelTest.kt`
sale con 0 («24 nombres, 24 presentes»). Lista de comprobación de `.claude/skills/android-mvi-compose/SKILL.md`, con
las rutas relativas a `feature/avatar/presentation/src/main/kotlin/com/makisimi/feature/avatar/presentation/`:

| Punto | Resultado | Dónde se ve |
|-------|-----------|-------------|
| Contrato con `UiState` inmutable, `UiIntent` y `UiEffect` sellados | sí | `AvatarSettingsContract.kt:51-61` (`@Immutable data class` de `val`, listas `ImmutableList`), `:64` (`sealed interface AvatarSettingsUiIntent`), `:98` (`sealed interface AvatarSettingsUiEffect`) |
| Estados excluyentes modelados con tipos, no con booleanos | sí | `AvatarSettingsContract.kt:22-28` (`AvatarListUi`: `Waiting` o `Listed`) y `:32-48` (`AppearanceUi`: `Loading` o `Loaded`); `engineReady`, `playbackActive` y `confirmingReset` son independientes entre sí, y `engineReady` falso da la misma nota cargando o caído (D-16, A-27), así que no hay estados que se excluyan escondidos en booleanos |
| ViewModel con una sola entrada `onIntent`, estado por `StateFlow`, efectos por `Channel` | sí | `AvatarSettingsViewModel.kt:34-35` (`MutableStateFlow` expuesto con `asStateFlow()`), `:37-38` (`Channel.BUFFERED` con `receiveAsFlow()`), `:60` (`onIntent`, única función pública) |
| Route y Screen separadas; la Screen no conoce el ViewModel ni el `NavController` | sí | `AvatarSettingsRoute.kt:18-35` (único composable con `koinViewModel()`); `AvatarSettingsScreen.kt:47-51` recibe `state` y `onIntent`; ningún archivo del módulo importa `NavController` |
| `collectAsStateWithLifecycle` y efectos recolectados con ciclo de vida | sí | `AvatarSettingsRoute.kt:23` (`collectAsStateWithLifecycle()`), `:25-29` (`ObserveEffects`, que recoge con `repeatOnLifecycle(STARTED)` en `core/ui/src/main/kotlin/com/makisimi/core/ui/ObserveEffects.kt:23-28`) |
| Sin textos literales; errores como tipos traducidos en la pantalla | sí | todos los textos salen de `stringResource` (`AvatarSettingsScreen.kt:95`, `:128`, `:133`; `components/AppearanceControls.kt`, `components/AvatarList.kt`, `components/ResetAppearance.kt`), y los nombres de fondo de `SceneBackgroundLabels.kt`; la pantalla no muestra errores: un rechazo del motor o una escritura fallida devuelven el control al valor guardado (`AvatarSettingsViewModel.kt:120-141`, D-18) |
| Doble toque y rotación durante una petición no duplican la acción ni pierden el resultado | sí | doble toque: la fila que ya está cambiando no guarda nada (`AvatarSettingsViewModel.kt:215-224`), elegir lo ya guardado no guarda (`:179-193`, `takeIf`), y «Restablecer» solo actúa con el diálogo abierto, que se cierra al confirmar (`:87-92`); rotación: el estado vive en el ViewModel, las escrituras van en `viewModelScope`, y el borrador sin soltar se cierra sin guardar con `DraftAbandoned` desde el `onDispose` de la Route (`AvatarSettingsRoute.kt:30-32`, `AvatarSettingsViewModel.kt:149-158`, A-06) |
| Vistas previas de los estados principales | sí | `AvatarSettingsScreen.kt:146-151` (cargando) y `:154-172` (cargada, con el motor listo), con `@MakiPreviews` en claro y oscuro |
| Prueba de ViewModel por cada intent con lógica, usando fakes | sí | `feature/avatar/presentation/src/test/kotlin/com/makisimi/feature/avatar/presentation/AvatarSettingsViewModelTest.kt`, 30 pruebas con `FakeSignAvatarGateway`, `FakeUserPreferencesRepository`, `FakeAnalyticsTracker` y `FakeAppLogger`, sin mocks: `AvatarClicked` (`:168`, `:189`, `:205`), `FramingSelected` (`:262`), `BackgroundSelected` (`:276`), `PerformanceSelected` (`:292`), `IdleToggled` (`:303`), `IdleIntensityChanged` y `IdleIntensityCommitted` (`:323`), `BrightnessChanged` y `BrightnessCommitted` (`:345`, `:367`, `:417`, `:435`), `DraftAbandoned` (`:528`, `:543`, `:561`), `ResetClicked`, `ResetDismissed` y `ResetConfirmed` (`:597`, `:622`), `BackClicked` (`:158`) |

Ningún punto queda en «no».

## Exploración del bloque 2

Fase 8 de la fase 21, en el moto g84 (`ZT322JPN6C`), sobre `ac3fb69`. Las variantes sin commit de las T37, T38, T94, T95 y T96 son una sola, [`evidencia/variante-evidencia.patch`](evidencia/variante-evidencia.patch), compilada en un árbol de trabajo aparte (`git worktree add`, con `core/unity/unityLibrary` enlazado), así que el árbol principal nunca lleva cambios locales: escribe en logcat (`MakiEvidence`) cada orden que entrega `UnitySignAvatarGateway` (sin el texto de `Play*` ni de `Analyze`), cada `avatarChanged` y cada error, la duración de cada `edit` de DataStore y las marcas de `onPause` (antes y después de pausar el motor), `onResume` y `onStop` de `MainActivity`; y toma de propiedades `debug.maki.*` (`adb shell setprop`) el valor de fábrica del avatar, del encuadre y del modo, una elección 3 s después de listo, 30 escrituras del brillo y el consentimiento concedido. Sin propiedades se comporta como `develop`.

### T36: CPU en reposo con Normal

`unityDevDebug` de `ac3fb69` sin cambios (`./gradlew :app:installUnityDevDebug`), datos borrados (`pm clear`, así que Normal y la vida en reposo de fábrica), avatar quieto en el traductor; `python specs/004-avatar-y-apariencia/evidencia/cpu-reposo.py ZT322JPN6C com.makisimi.app.dev normal-debug` ([registro](evidencia/logs/cpu-normal-debug.txt)). El script sigue el protocolo con dos ajustes ya anotados en `a9727d5`: el moto g84 se carga como AC, así que usa `svc power stayon true` (con `usb` la pantalla se apagaba) y un apagado de pantalla de 30 min; y la pantalla se comprueba con `mWakefulness` de `dumpsys power` y `mScreenState` de `dumpsys display`, porque en este teléfono «Display Power: state=» no sale.

- Ajustes anotados: `stay_on_while_plugged_in` 7, `screen_brightness_mode` 1, `screen_brightness` 89, modo avión 0 y `screen_off_timeout` 60000; fijados: modo avión, `stayon true`, brillo manual 128. `CLK_TCK` 100.

| Tanda | Ticks (utime + stime) | CPU en 120 s | Pantalla antes y después |
|-------|-----------------------|--------------|--------------------------|
| 1 | 1985 → 6425 | 44,40 s | `Awake`, `ON` / `Awake`, `ON` |
| 2 | 6443 → 10847 | 44,04 s | `Awake`, `ON` / `Awake`, `ON` |
| 3 | 10889 → 15176 | 42,87 s | `Awake`, `ON` / `Awake`, `ON` |

Mediana de Normal: **44,04 s** de CPU por 2 minutos (el 37 % de un núcleo). Ajustes restaurados: `settings get` devuelve los cinco anotados (`iguales: True`) y el modo avión quitado.

### T94: CPU en reposo con Ahorro y, como dato, con `unityDevRelease`

Con la variante de evidencia y `adb shell setprop debug.maki.perf saver` (Ahorro como valor de fábrica del códec: el arranque entrega `SetFrameRates {"idle":5,"playing":30}`, visto en logcat), el mismo protocolo: `cpu-reposo.py ZT322JPN6C com.makisimi.app.dev saver-debug` ([registro](evidencia/logs/cpu-saver-debug.txt)).

| Tanda | Ticks | CPU en 120 s | Pantalla antes y después |
|-------|-------|--------------|--------------------------|
| 1 | 1392 → 4110 | 27,18 s | `Awake`, `ON` / `Awake`, `ON` |
| 2 | 4117 → 6844 | 27,27 s | `Awake`, `ON` / `Awake`, `ON` |
| 3 | 6855 → 9453 | 25,98 s | `Awake`, `ON` / `Awake`, `ON` |

Mediana de Ahorro: **27,18 s**, un **38,3 %** por debajo de la de Normal de la T36 (44,04 s): RNF-003 (al menos un 30 %) se cumple con `unityDevDebug`.

Como dato, `unityDevRelease` de la misma variante (`./gradlew :app:assembleUnityDevRelease` en el árbol aparte, firmada con `apksigner sign --ks ~/.android/debug.keystore …` e instalada con `adb install -r`), una tanda por modo (`cpu-reposo.py … normal-release 1` y, con `debug.maki.perf saver`, `… saver-release 1`): Normal **30,83 s** ([registro](evidencia/logs/cpu-normal-release.txt)) y Ahorro **15,07 s** ([registro](evidencia/logs/cpu-saver-release.txt)), un 51 % menos; pantalla `Awake` y `ON` en las dos. Ajustes del teléfono restaurados tras cada ejecución (`iguales: True`), la propiedad borrada (`setprop debug.maki.perf ''`) y el árbol principal sin cambios fuera de `specs/` (la variante vive en el árbol aparte).

### T37: primer `SetAvatar` a cada avatar inactivo

Variante de evidencia, sin `avatar_id` guardado (el script lo comprueba antes de cada arranque) y `debug.maki.avatar`
como valor por defecto del códec, así que la vía pide `SetAvatar` como orden de arranque;
`python specs/004-avatar-y-apariencia/evidencia/avatar-primero.py ZT322JPN6C`
([resumen](evidencia/logs/setavatar-resumen.txt)). Tiempo entre las dos marcas de `MakiEvidence` («deliver SetAvatar
<id>», en el vaciado de la cola al pasar a listo, y «avatarChanged <id>»), y los dos «Motor IK listo en X ms» de Unity
de cada arranque: el primero es el de Lucía, activa en `Menu.unity`; el segundo, el del avatar nuevo, que monta su
rig dentro de ese primer cambio.

| Avatar | Intento | Entrega → `avatarChanged` | «Motor IK listo» (Lucía, avatar) | Extracto |
|--------|---------|---------------------------|----------------------------------|----------|
| Valeria (`SignAvatarIK_Ch07`) | 1 | 151 ms | 71, 71 ms | [log](evidencia/logs/setavatar-SignAvatarIK_Ch07-1.txt) |
| Valeria | 2 | 149 ms | 81, 72 ms | [log](evidencia/logs/setavatar-SignAvatarIK_Ch07-2.txt) |
| Valeria | 3 | 141 ms | 75, 70 ms | [log](evidencia/logs/setavatar-SignAvatarIK_Ch07-3.txt) |
| Rosa (`SignAvatarIK_Ch26`) | 1 | 145 ms | 72, 71 ms | [log](evidencia/logs/setavatar-SignAvatarIK_Ch26-1.txt) |
| Rosa | 2 | 128 ms | 70, 81 ms | [log](evidencia/logs/setavatar-SignAvatarIK_Ch26-2.txt) |
| Rosa | 3 | 154 ms | 70, 74 ms | [log](evidencia/logs/setavatar-SignAvatarIK_Ch26-3.txt) |
| Mateo (`SignAvatarIK_Ch31`) | 1 | 152 ms | 75, 72 ms | [log](evidencia/logs/setavatar-SignAvatarIK_Ch31-1.txt) |
| Mateo | 2 | 126 ms | 71, 73 ms | [log](evidencia/logs/setavatar-SignAvatarIK_Ch31-2.txt) |
| Mateo | 3 | 172 ms | 70, 81 ms | [log](evidencia/logs/setavatar-SignAvatarIK_Ch31-3.txt) |

Peor caso: Valeria 151 ms, Rosa 154 ms, Mateo 172 ms; **en total, 172 ms**.

### T95: Unity en pausa con un `SetAvatar` pendiente

Variante de evidencia con `debug.maki.choose`: 3 s después de que la vía vea listo, `setAvatarId` guarda un avatar
inactivo (una elección de verdad, con su plazo, que aún es el provisional de 10 s). Cada intento borra los datos de la
app (ningún avatar guardado ni cargado), vacía el búfer de eventos (`adb logcat -b events -c`) y arranca en frío;
`python specs/004-avatar-y-apariencia/evidencia/avatar-pausa.py ZT322JPN6C a` y `… b`. Como el
mensaje «while trying to pause the Unity Engine» no sale en ningún intento, el bloqueo se mide entre las marcas
«onPause start» y «onPause end», que rodean `engineHost.onPause()` (`UnityPlayer.pause()`) en `MainActivity`.

(a) Inicio (`input keyevent KEYCODE_HOME`) en cuanto logcat muestra la entrega de `SetAvatar`:

| Avatar | Bloqueo de `onPause` | «while trying to pause» | `am_anr` | Extracto |
|--------|----------------------|-------------------------|----------|----------|
| Valeria | 0 ms (las dos marcas en el mismo milisegundo) | no sale | 0 | [log](evidencia/logs/pausa-a-SignAvatarIK_Ch07.txt) |
| Rosa | 0 ms | no sale | 0 | [log](evidencia/logs/pausa-a-SignAvatarIK_Ch26.txt) |
| Mateo | 0 ms | no sale | 0 | [log](evidencia/logs/pausa-a-SignAvatarIK_Ch31.txt) |

En los tres, `onPause` llega unos 100 ms después de la entrega y el motor contesta `avatarChanged` unos 60 ms después
de pausar: la carga del avatar (unos 150 ms, T37) ya estaba en marcha en el hilo de Unity y la pausa no espera por ella.

(b) Para que la orden llegue con la Activity ya en pausa, Inicio se pulsa nada más listo (tras la tanda del arranque) y
la elección sale 3 s después, en segundo plano ([log](evidencia/logs/pausa-b-SignAvatarIK_Ch31.txt), Mateo): «deliver
SetAvatar SignAvatarIK_Ch31» a los 2,3 s de `onStop`, sin respuesta; a los 10,03 s, un `edit` (el plazo vuelve a
guardar el valor confirmado, nulo); a los 12 s de la entrega, `run-as com.makisimi.app.dev strings
files/datastore/user_preferences.preferences_pb` ya no muestra el id; a los 15 s, `am start`: «onResume», el
«Motor IK listo» del avatar nuevo y `avatarChanged SignAvatarIK_Ch31` 0,3 s después de reanudar, seguido de otro
`edit`, y la misma lectura muestra `avatar_id` con `SignAvatarIK_Ch31` (la respuesta tardía lo vuelve a guardar, D-02 y
A-31). `am_anr` 0. Unity procesa al reanudar lo que recibió en pausa, como supone D-02.

### T38: escritura de DataStore

Variante de evidencia con `debug.maki.bright30=1`: 5 s después de listo, 30 escrituras del brillo (110 y 100
alternos), una por segundo, cada una con la duración de su `edit` en logcat;
`python specs/004-avatar-y-apariencia/evidencia/datastore-edit.py ZT322JPN6C`
([registro](evidencia/logs/datastore-edit.txt)).

Las 30 duraciones, ordenadas (ms): 14,7 · 14,8 · 15,1 · 15,5 · 15,8 · 16,1 · 16,3 · 16,9 · 17,0 · 17,0 · 17,1 · 17,3 ·
17,3 · 17,4 · 17,5 · 17,8 · 18,0 · 18,1 · 18,2 · 18,5 · 18,8 · 19,3 · 19,3 · 20,0 · 20,3 · 20,5 · 21,2 · 22,7 · 25,2 ·
27,7. **p95 por rango más cercano (la 29.ª): 25,2 ms**; mediana 17,5 ms, máximo 27,7 ms.

### T96: tono de las manos

Capturas en el traductor, en reposo, con encuadre torso (`debug.maki.framing=torso`), brillo 100 % y cada avatar como
valor por defecto (`debug.maki.avatar`), tras borrar los datos y 12 s de arranque:
[Lucía](evidencia/manos-lucia.png), [Valeria](evidencia/manos-valeria.png), [Rosa](evidencia/manos-rosa.png) y
[Mateo](evidencia/manos-mateo.png). `python -I specs/004-avatar-y-apariencia/evidencia/manos.py` toma la media de 3×3
píxeles en cinco puntos interiores de cada mano (dorso, iluminado y en sombra, sin los huecos entre dedos; tres puntos
de una primera pasada que caían en el hueco o en el borde se movieron al interior) y sale con 1 porque hay avatares
con menos de dos colores:

| Avatar | Mano | Punto | Color | Luminancia |
|--------|------|-------|-------|------------|
| Lucía (SignAvatarIK) | i | (485, 1464) | #FFC9CC | 0.674 |
| Lucía (SignAvatarIK) | i | (507, 1481) | #FFCACD | 0.679 |
| Lucía (SignAvatarIK) | i | (474, 1447) | #FFCACD | 0.679 |
| Lucía (SignAvatarIK) | i | (500, 1470) | #FFC8CB | 0.669 |
| Lucía (SignAvatarIK) | i | (496, 1492) | #FFC2C6 | 0.639 |
| Lucía (SignAvatarIK) | d | (619, 1464) | #FFC0C4 | 0.629 |
| Lucía (SignAvatarIK) | d | (608, 1492) | #FFC4C7 | 0.649 |
| Lucía (SignAvatarIK) | d | (636, 1481) | #FDBEC1 | 0.616 |
| Lucía (SignAvatarIK) | d | (597, 1520) | #F8BBBD | 0.592 |
| Lucía (SignAvatarIK) | d | (625, 1509) | #F1B3B4 | 0.542 |
| Valeria (SignAvatarIK_Ch07) | i | (456, 1498) | #BB9384 | 0.331 |
| Valeria (SignAvatarIK_Ch07) | i | (484, 1521) | #B58F80 | 0.310 |
| Valeria (SignAvatarIK_Ch07) | i | (467, 1543) | #AA8179 | 0.256 |
| Valeria (SignAvatarIK_Ch07) | i | (501, 1549) | #A2776D | 0.220 |
| Valeria (SignAvatarIK_Ch07) | i | (495, 1530) | #B17D79 | 0.254 |
| Valeria (SignAvatarIK_Ch07) | d | (624, 1521) | #BB9586 | 0.338 |
| Valeria (SignAvatarIK_Ch07) | d | (607, 1543) | #B7857F | 0.284 |
| Valeria (SignAvatarIK_Ch07) | d | (641, 1554) | #A17E71 | 0.237 |
| Valeria (SignAvatarIK_Ch07) | d | (615, 1530) | #BB9285 | 0.328 |
| Valeria (SignAvatarIK_Ch07) | d | (652, 1504) | #BC9381 | 0.331 |
| Rosa (SignAvatarIK_Ch26) | i | (465, 1512) | #AF785D | 0.233 |
| Rosa (SignAvatarIK_Ch26) | i | (487, 1534) | #AF785D | 0.233 |
| Rosa (SignAvatarIK_Ch26) | i | (454, 1495) | #AA745A | 0.218 |
| Rosa (SignAvatarIK_Ch26) | i | (504, 1557) | #8C5B49 | 0.135 |
| Rosa (SignAvatarIK_Ch26) | i | (476, 1568) | #A76858 | 0.188 |
| Rosa (SignAvatarIK_Ch26) | d | (633, 1523) | #B37B5D | 0.245 |
| Rosa (SignAvatarIK_Ch26) | d | (655, 1512) | #B47B5C | 0.246 |
| Rosa (SignAvatarIK_Ch26) | d | (616, 1546) | #B2775C | 0.234 |
| Rosa (SignAvatarIK_Ch26) | d | (644, 1557) | #AD7859 | 0.230 |
| Rosa (SignAvatarIK_Ch26) | d | (666, 1540) | #A57255 | 0.207 |
| Mateo (SignAvatarIK_Ch31) | i | (454, 1436) | #B1978D | 0.334 |
| Mateo (SignAvatarIK_Ch31) | i | (476, 1470) | #AC938B | 0.315 |
| Mateo (SignAvatarIK_Ch31) | i | (504, 1492) | #9A7D78 | 0.229 |
| Mateo (SignAvatarIK_Ch31) | i | (465, 1503) | #967B75 | 0.219 |
| Mateo (SignAvatarIK_Ch31) | i | (532, 1520) | #856B67 | 0.165 |
| Mateo (SignAvatarIK_Ch31) | d | (633, 1492) | #B3978E | 0.337 |
| Mateo (SignAvatarIK_Ch31) | d | (655, 1470) | #B0988D | 0.336 |
| Mateo (SignAvatarIK_Ch31) | d | (616, 1520) | #8F736E | 0.192 |
| Mateo (SignAvatarIK_Ch31) | d | (644, 1537) | #9B827C | 0.244 |
| Mateo (SignAvatarIK_Ch31) | d | (666, 1503) | #9D857C | 0.254 |

| Avatar | Mínima | Máxima | Claro (3 a 1) | Oscuro (3 a 1) |
|--------|--------|--------|---------------|----------------|
| Lucía (SignAvatarIK) | 0.542 | 0.679 | 2: Pizarra, Negro | 6: Arena, Crema, Lavanda, Aguamarina, Pizarra, Negro |
| Valeria (SignAvatarIK_Ch07) | 0.220 | 0.338 | 1: Negro | 2: Pizarra, Negro |
| Rosa (SignAvatarIK_Ch26) | 0.135 | 0.246 | 2: Crema, Negro | 1: Negro |
| Mateo (SignAvatarIK_Ch31) | 0.165 | 0.337 | 1: Negro | 1: Negro |


Con menos de dos colores: claro: Valeria (SignAvatarIK_Ch07); oscuro: Rosa (SignAvatarIK_Ch26); claro: Mateo (SignAvatarIK_Ch31); oscuro: Mateo (SignAvatarIK_Ch31)

Luminancia de los tintes (claro / oscuro): Arena 0,74 / 0,08; Crema 0,88 / 0,09; Lavanda 0,68 / 0,05; Aguamarina 0,65 / 0,08;
Pizarra 0,07 / 0,03; Negro 0,007 / 0. Lucía tiene las manos claras (0,54 a 0,68); Valeria y Mateo, de tono medio (0,17 a
0,34), y Rosa, más oscuras (0,14 a 0,25). Un tono medio no llega a 3 a 1 frente a ningún tinte claro (pediría un tinte
de luminancia mayor que 1) y, frente a uno oscuro, solo si el tinte baja de 0,02: en claro, Valeria y Mateo solo
tienen Negro; en oscuro, Rosa y Mateo solo Negro. La decisión la toma la T39.

### T39: cifras en el plan y decisiones

Sobre `b0fc0b0`. Lo que queda escrito en `plan.md`, `spec.md`, el código y `docs/diseno.md`:

- **Plazo de `SetAvatar` (D-02 y §5):** `AVATAR_CHANGE_TIMEOUT_MILLIS` pasa de 10 s provisionales a **2 s**, más de diez
  veces el peor primer cambio de la T37 (172 ms; el mínimo pedido, tres veces, eran 516 ms). Decidido por delegación
  de David, con su aprobación del 2026-10-24: deja margen para teléfonos más lentos y no deja la fila en «Cambiando…» 10 s.
  Las pruebas de la vía y del ViewModel usan la constante y pasan con el valor nuevo.
- **Pausa (D-02 y §8):** bloqueo de menos de 1 ms y `am_anr` 0 en los tres avatares (T95); lejos del umbral de 4 s,
  sin decisión.
- **RNF-003 (§8):** Ahorro un 38,3 % por debajo de Normal con `unityDevDebug` (T36 y T94); se cumple el 30 %.
- **DataStore (§8):** p95 de `edit` 25,2 ms (T38).
- **Manos (§5):** las luminancias de la T96 sustituyen las provisionales (0,35 a 0,55) en `HAND_LUMINANCE` de
  `MakiThemeContrastTest` y en `docs/diseno.md`. Valeria y Mateo en claro y Rosa y Mateo en oscuro solo tienen Negro,
  y ninguna de las dos alternativas preparadas en §8 basta (un tinte claro no da 3 a 1 con una mano de 0,34; uno
  oscuro tendría que bajar de 0,02 de luminancia). Decidido por delegación de David, con su aprobación del 2026-10-24: A-10 se
  enmienda en `spec.md` a «al menos uno» de los seis por avatar y tema, que Negro da a los cuatro en los dos, sin
  tocar los tonos ni el umbral de 3 a 1; la prueba pasa a «para cada avatar al menos un color de escena contrasta con
  sus manos en claro y en oscuro», con `MIN_SCENE_COLORS_PER_AVATAR = 1`. Su rojo: con los valores medidos y el mínimo
  de 2, falla con Valeria y Mateo en claro y Rosa y Mateo en oscuro (lo mismo que da `manos.py`).
- **Cambios locales:** ninguno en el árbol principal; la variante vive en un árbol aparte
  (`git worktree add` en el directorio temporal, que se quita al terminar la fase 21). Ajustes del teléfono
  restaurados en cada ejecución de `cpu-reposo.py`, y las propiedades `debug.maki.*` vacías al terminar cada script.
- `./gradlew test lint detekt` termina sin errores, `python tools/check_design_tokens.py` sin hallazgos y
  `validate.py --feature 004` con 0 errores.

## Arranque en frío

### T108: antes de la puerta con el fondo

La T108 pedía medir antes de empezar la T67 (`07e527e`), que ya está en `develop`; a petición de David, el «antes»
de esta tarea es **la compilación actual**: `mockDevDebug` de `2167991` (`./gradlew :app:installMockDevDebug`),
instalado en el moto g84 y abierto una vez; diez arranques en frío (`am force-stop` y
`am start -W -n com.makisimi.app.dev/com.makisimi.app.MainActivity`) con
`python specs/004-avatar-y-apariencia/evidencia/arranque-frio.py ZT322JPN6C t108-mock`
([registro](evidencia/logs/arranque-t108-mock.txt)). `TotalTime`, como en `specs/012-identidad-visual/evidencia.md`,
es el primer fotograma de la Activity, que coincide con la pantalla principal porque el splash espera al arranque.

| Commit | Mediana (ms) | Mínimo | Máximo |
|--------|--------------|--------|--------|
| `2167991` (actual, con la puerta) | 1928 | 1903 | 1971 |

Los diez: 1924, 1903, 1928, 1933, 1914, 1928, 1971, 1926, 1952 y 1954 ms. La comparación con el commit anterior a la
T67 la hace la T118.

### T118: después de la puerta con el fondo

El mismo método. Como la T108 se midió sobre la compilación actual, el «antes» de la puerta (T67, `07e527e`) se
compila de su commit anterior, `defa200`, en un árbol de trabajo aparte (`git worktree add`, con `local.properties` y
`app/google-services.json` copiados sin añadirlos al índice). `defa200` no compila solo (`MakiOptionRow` tenía el
`trailing` en el sitio equivocado, lo arregló `962aba6`, de una línea), así que se le aplica ese arreglo con
`git cherry-pick -n 962aba6`, que no toca el arranque. Las dos medidas, seguidas, en el moto g84:
`arranque-frio.py ZT322JPN6C t118-antes` ([registro](evidencia/logs/arranque-t118-antes.txt)) y, con el APK de
`c2a2a08`, `… t118-despues` ([registro](evidencia/logs/arranque-t118-despues.txt)).

| APK | Mediana (ms) | Mínimo | Máximo |
|-----|--------------|--------|--------|
| Antes de la puerta (`defa200` + `962aba6`) | 1913,5 | 1879 | 1946 |
| Después (`c2a2a08`), esta tanda | 1921 | 1878 | 1985 |
| Después (`2167991`), T108 | 1928 | 1903 | 1971 |

Las medianas quedan por debajo de 2 s (001). La puerta que espera al fondo guardado añade unos 7 ms de mediana (15 ms
frente a la tanda de la T108), dentro de la variación entre tandas (plan §8). El árbol aparte se quita al terminar.

## T73: barra de estado con el motor real

`./gradlew :app:processUnityDevDebugMainManifest :app:processUnityProdReleaseMainManifest` y
`grep requested-visible-insets -A1` en los dos manifiestos combinados
(`app/build/intermediates/merged_manifest/unityDevDebug/processUnityDevDebugMainManifest/AndroidManifest.xml` y
`…/unityProdRelease/processUnityProdReleaseMainManifest/AndroidManifest.xml`): los dos dan
`android:name="unity.requested-visible-insets"` con `android:value="StatusBars|NavigationBars"`.

En el moto g84, en el traductor, `adb shell dumpsys window | grep -iE "statusBars.*visible"`
con `mockDevDebug` ([salida](evidencia/logs/t73-barra-mock.txt)) y con `unityDevDebug` de `c2a2a08`
([salida](evidencia/logs/t73-barra-unity.txt)): las dos dan
`type=statusBars frame=[0,0][1080,106] visible=true`, `initiallyVisible` y `mInitiallyVisible=true`, iguales salvo los
identificadores de superficie. Capturas con el motor real, sin nada bajo la barra: [traductor](evidencia/t73-unity-traductor.png)
y [pantalla Avatar](evidencia/t73-unity-avatar.png); con el simulado, [traductor](evidencia/t73-mock-traductor.png).
`python .claude/skills/android-security/scripts/audit_security.py .` da 0 errores y 0 avisos. `docs/unity.md` ya
explica el meta-dato y recoge la petición de A-22 a Rimaq (desde `e8c5d48` y `5a571fb`).

## Fase 18: capturas y grabaciones con el motor real

`unityDevDebug` de `c2a2a08` en el moto g84, datos borrados al empezar.

### T76: los cuatro avatares, el brillo y la pantalla Avatar

`python specs/004-avatar-y-apariencia/evidencia/capturas-avatar.py ZT322JPN6C`, que elige en Ajustes > Avatar cada
avatar, pone el brillo con un toque en la pista, elige «Cara» y vuelve al traductor, y abre la pantalla en claro y en
oscuro (`cmd uimode night yes`, restaurado a `no` al terminar). En el camino se corrigió `dispositivo.py`: leía la
salida de `adb shell` con la codificación de Windows y no encontraba «Lucía»; ahora la lee en UTF-8.

- Avatares elegidos en la pantalla, cada uno marcado «Actual» y visto en el escenario:
  [Mateo](evidencia/t76-elegido-mateo.png), [Rosa](evidencia/t76-elegido-rosa.png),
  [Valeria](evidencia/t76-elegido-valeria.png) y [Lucía](evidencia/t76-elegido-lucia.png).
- Brillo: [50 %](evidencia/t76-brillo-50.png) (Lucía más oscura), [150 %](evidencia/t76-brillo-150.png) (más clara) y
  [100 %](evidencia/t76-brillo-100.png), con el valor en la fila del deslizador.
- Encuadre: tras elegir «Cara», [el traductor](evidencia/t76-traductor-cara.png) enseña a Lucía en cara y su botón de
  encuadre lleva el icono de la cara (RF-004).
- Pantalla Avatar [en claro](evidencia/t76-avatar-claro.png) y [en oscuro](evidencia/t76-avatar-oscuro.png): la
  insignia `dev · real · 1.0.0 (1)` queda a la derecha del título «Avatar», sin taparlo.

### T113: «Fondo de la app» y los seis colores en claro

`python specs/004-avatar-y-apariencia/evidencia/capturas-colores.py ZT322JPN6C specs/004-avatar-y-apariencia/evidencia claro`
(adaptado de `t51-capturas.py` y `t52-catalogo.py` de la 012): con el sistema en claro y los datos borrados (tema
«Sistema»), elige cada fondo en Ajustes > Avatar y captura el traductor, la cabecera de Familia expandida y compacta y
el indicador de carga del traductor en un arranque en frío con ese color guardado. El indicador dura menos de un
segundo y `uiautomator dump` no llega a verlo, así que el script hace una ráfaga de `screencap` tras `am start` y se
queda la última captura sin splash y sin el pelo de Lucía en el escenario; la primera pasada no lo capturó, y una
segunda con `--solo-carga` dejó las siete. 28 capturas, revisadas en una hoja de contactos: el escenario toma cada
color en las tres vistas, el círculo de la cabecera compacta también, y el anillo y «Preparando el avatar…» se leen
sobre los siete.

| Fondo | Traductor | Catálogo expandida | Catálogo compacta | Carga |
|-------|-----------|--------------------|-------------------|-------|
| Fondo de la app | [captura](evidencia/t113-claro-app-traductor.png) | [captura](evidencia/t113-claro-app-catalogo-expandida.png) | [captura](evidencia/t113-claro-app-catalogo-compacta.png) | [captura](evidencia/t113-claro-app-carga.png) |
| Arena | [captura](evidencia/t113-claro-arena-traductor.png) | [captura](evidencia/t113-claro-arena-catalogo-expandida.png) | [captura](evidencia/t113-claro-arena-catalogo-compacta.png) | [captura](evidencia/t113-claro-arena-carga.png) |
| Crema | [captura](evidencia/t113-claro-crema-traductor.png) | [captura](evidencia/t113-claro-crema-catalogo-expandida.png) | [captura](evidencia/t113-claro-crema-catalogo-compacta.png) | [captura](evidencia/t113-claro-crema-carga.png) |
| Lavanda | [captura](evidencia/t113-claro-lavanda-traductor.png) | [captura](evidencia/t113-claro-lavanda-catalogo-expandida.png) | [captura](evidencia/t113-claro-lavanda-catalogo-compacta.png) | [captura](evidencia/t113-claro-lavanda-carga.png) |
| Verde agua | [captura](evidencia/t113-claro-verde-agua-traductor.png) | [captura](evidencia/t113-claro-verde-agua-catalogo-expandida.png) | [captura](evidencia/t113-claro-verde-agua-catalogo-compacta.png) | [captura](evidencia/t113-claro-verde-agua-carga.png) |
| Pizarra | [captura](evidencia/t113-claro-pizarra-traductor.png) | [captura](evidencia/t113-claro-pizarra-catalogo-expandida.png) | [captura](evidencia/t113-claro-pizarra-catalogo-compacta.png) | [captura](evidencia/t113-claro-pizarra-carga.png) |
| Negro | [captura](evidencia/t113-claro-negro-traductor.png) | [captura](evidencia/t113-claro-negro-catalogo-expandida.png) | [captura](evidencia/t113-claro-negro-catalogo-compacta.png) | [captura](evidencia/t113-claro-negro-carga.png) |

## Suite en los emuladores: bloques 2 y 4 y fase 14

T35, T65, T70, T71, T112 y T72, el 2026-10-23, con `mockDevDebug` desde `ac3fb69`. En el moto g84 ya pasaban
(2026-10-22, reordenación de `tasks.md`); aquí, lo que piden en los emuladores.

| Comprobación | Resultado |
|--------------|-----------|
| `./gradlew test lint detekt :app:assembleMockDevDebug` | 0 |
| `maki_x86_64_api36` (gestos, `show_ime_with_hard_keyboard 1`): `ANDROID_SERIAL=emulator-5554 ./gradlew :app:connectedMockDevDebugAndroidTest` | 256 pruebas, 253 en verde a la primera, `CatalogEngineStatesTest` después de `AvatarEngineStatesTest` en la misma suite; fallaron `AvatarStartupTest.conArenaGuardadaElTraductorPintaArenaAlAbrir` (`ComposeNotIdleException`), `StageErrorPopupTest.reintentarEnElTraductorRespondeConElToqueInyectadoPorElSistemaYRegistraRequestStatus` (espera de 5 s) y `MakiComponentsTest.elIndicadorConColorDeContenidoPintaAnilloYTextoEnEseColor` (0 píxeles del anillo). Las dos primeras pasan al repetir su clase; la tercera falló también al repetirla porque el `system_server` del emulador había caído tras 26 minutos de suite (`cmd: Can't find service: settings`), y con el emulador reiniciado `MakiComponentsTest` pasa entera (35 de 35). Sin cambios de código ni de pruebas |
| `maki_x86_64_api36`: `AppNoticeHostTest` sola | 3 de 3: «elAvisoDelAvatarRetiradoSeVeEnteroEncimaDeLaPildoraEsRegionVivaEducadaYUnSoloNodo», «conElTecladoDeLaBusquedaAbiertoElAvisoQuedaEncimaDelTeclado» y «conElAvisoDeLaAppVisibleEntrarAlCatalogoYAvisarDejaLasDosRegionesVivas» |
| `maki_x86_64_55in` (letra grande): `FontScaleTest` | 18 de 18, con «alDoscientosLaPantallaAvatarNoDesbordaYNadaPasaBajoElEscenario» |
| `audit_modules.py`, `check_forbidden_imports.py`, `check_design_tokens.py` | sin hallazgos |

Capturas de la T72 en `maki_x86_64_api36`, sacadas con [t72-capturas.py](evidencia/t72-capturas.py), que deja el brillo
en 100 y el tema en claro: la pantalla Avatar en [claro](evidencia/t72-avatar-claro.png) y en
[oscuro](evidencia/t72-avatar-oscuro.png), y la superficie simulada con el brillo al
[50 %](evidencia/t72-brillo-50.png) (silueta rellena de gris oscuro, «Brillo 50 %») y al
[150 %](evidencia/t72-brillo-150.png) (silueta más clara, trazo atenuado, «Brillo 150 %»). Al 50 % el texto «En
reposo» de la superficie simulada apenas se lee sobre la silueta oscura; es la superficie de pruebas del flavor
`mock`, no la del motor real, y queda anotado para la revisión.

### T114: «Fondo de la app» y los seis colores en oscuro

Con el sistema en oscuro (`cmd uimode night yes`, restaurado a `no` al terminar: `Night mode: no`) y el tema de la
app en «Sistema» (datos borrados), `python specs/004-avatar-y-apariencia/evidencia/capturas-colores.py ZT322JPN6C
specs/004-avatar-y-apariencia/evidencia oscuro` ([registro](evidencia/logs/capturas-oscuro.txt)) deja las mismas 28
capturas en oscuro. La de carga con Negro cayó en los ~130 ms tras el splash en que la escena aún no ha entrado (su
animación de entrada, igual con todos los colores), sin anillo; se repitió la ráfaga con Negro guardado y se quedó la
primera que muestra el anillo y «Preparando el avatar…» sobre el negro. Revisadas en una hoja de contactos: cada
escena usa su variante oscura en las tres vistas y en el círculo compacto, y el indicador se lee sobre las siete.

| Fondo | Traductor | Catálogo expandida | Catálogo compacta | Carga |
|-------|-----------|--------------------|-------------------|-------|
| Fondo de la app | [captura](evidencia/t113-oscuro-app-traductor.png) | [captura](evidencia/t113-oscuro-app-catalogo-expandida.png) | [captura](evidencia/t113-oscuro-app-catalogo-compacta.png) | [captura](evidencia/t113-oscuro-app-carga.png) |
| Arena | [captura](evidencia/t113-oscuro-arena-traductor.png) | [captura](evidencia/t113-oscuro-arena-catalogo-expandida.png) | [captura](evidencia/t113-oscuro-arena-catalogo-compacta.png) | [captura](evidencia/t113-oscuro-arena-carga.png) |
| Crema | [captura](evidencia/t113-oscuro-crema-traductor.png) | [captura](evidencia/t113-oscuro-crema-catalogo-expandida.png) | [captura](evidencia/t113-oscuro-crema-catalogo-compacta.png) | [captura](evidencia/t113-oscuro-crema-carga.png) |
| Lavanda | [captura](evidencia/t113-oscuro-lavanda-traductor.png) | [captura](evidencia/t113-oscuro-lavanda-catalogo-expandida.png) | [captura](evidencia/t113-oscuro-lavanda-catalogo-compacta.png) | [captura](evidencia/t113-oscuro-lavanda-carga.png) |
| Verde agua | [captura](evidencia/t113-oscuro-verde-agua-traductor.png) | [captura](evidencia/t113-oscuro-verde-agua-catalogo-expandida.png) | [captura](evidencia/t113-oscuro-verde-agua-catalogo-compacta.png) | [captura](evidencia/t113-oscuro-verde-agua-carga.png) |
| Pizarra | [captura](evidencia/t113-oscuro-pizarra-traductor.png) | [captura](evidencia/t113-oscuro-pizarra-catalogo-expandida.png) | [captura](evidencia/t113-oscuro-pizarra-catalogo-compacta.png) | [captura](evidencia/t113-oscuro-pizarra-carga.png) |
| Negro | [captura](evidencia/t113-oscuro-negro-traductor.png) | [captura](evidencia/t113-oscuro-negro-catalogo-expandida.png) | [captura](evidencia/t113-oscuro-negro-catalogo-compacta.png) | [captura](evidencia/t113-oscuro-negro-carga.png) |

### T77: primer cambio a cada avatar sin fotogramas negros

`python specs/004-avatar-y-apariencia/evidencia/cambio-avatar.py ZT322JPN6C` (adaptado de `t53-transiciones.py` de la
012), con los datos borrados antes (escena de la app, Lucía actual). Por cada avatar inactivo, en un arranque en frío
distinto, abre Ajustes > Avatar, graba 9 s con `screenrecord` a 540 × 1200, elige el avatar, espera 3,5 s y vuelve a
Lucía; saca los fotogramas a 15 por segundo con ffmpeg y cuenta como negro un píxel con los tres canales por debajo de
40 en el rectángulo del escenario (`[0,246][1080,1116]`), con el umbral del 5 % de la 012
([registro](evidencia/logs/cambio-avatar.txt)):

| Transiciones | Fotogramas | Negro máximo en el escenario | Fotogramas con negro | Grabación | Hoja |
|--------------|------------|------------------------------|----------------------|-----------|------|
| Lucía → Mateo → Lucía | 136 | 2,6 % (el jersey oscuro de Mateo, quieto) | 0 | [mp4](evidencia/cambio-mateo.mp4) | [hoja](evidencia/cambio-mateo-hoja.png) |
| Lucía → Rosa → Lucía | 136 | 0,0 % | 0 | [mp4](evidencia/cambio-rosa.mp4) | [hoja](evidencia/cambio-rosa-hoja.png) |
| Lucía → Valeria → Lucía | 137 | 0,0 % | 0 | [mp4](evidencia/cambio-valeria.mp4) | [hoja](evidencia/cambio-valeria-hoja.png) |

0 fotogramas con negro en las seis transiciones (012 RNF-004). En las hojas, el avatar nuevo aparece entero en el
fotograma siguiente al de Lucía, sin escenario vacío.

### T115: reactividad en Normal

`python specs/004-avatar-y-apariencia/evidencia/reactividad.py ZT322JPN6C normal` en Ajustes > Avatar con Normal (de
fábrica), adaptado de `t53-transiciones.py` y `t53-resalte.py` de la 012 ([registro](evidencia/logs/reactividad-normal.txt)).
Con «Mostrar toques» (`settings put system show_touches 1`, restaurado a 0), por intento: `screenrecord` a 540 × 1200,
un toque a 1,3 s (encuadre: «Torso» y «Cuerpo» alternos; fondo: Arena y Crema; brillo: la pista en 110 y 100 %),
fotogramas a 60 por segundo con ffmpeg (`fps=60`) y la cuenta desde el fotograma en que aparece el círculo del toque
hasta el primero en que cambia el escenario (`[0,246][1080,1116]`). Notas del método:

- `input tap` baja y suelta en el mismo instante, así que la aparición del círculo es la suelta.
- El círculo de «Mostrar toques» se dibuja con uno o dos fotogramas de retraso: a menudo el escenario cambia en el
  mismo fotograma o antes; entonces cuenta 0 ms.
- Encuadre y fondo: un fotograma cambia si más del 2 % de los píxeles del escenario (o el triple del ruido en reposo)
  difiere en más de 24 niveles de uno de antes del toque. Un paso de brillo cambia el avatar unos 5 niveles (100 %:
  213,9 y 110 %: 219,4 de media en su zona, medido aparte), así que para el brillo cuenta el salto de la luminancia
  media del escenario por encima de 0,5 niveles (o el triple del ruido).
- Un primer intento con el umbral por píxel no veía el brillo y tocaba la pista bajo la píldora; se corrigió el script
  y se repitió entero.

| Ajuste | 10 intentos (ms) | Máximo |
|--------|------------------|--------|
| Encuadre | 17, 33, 0, 50, 0, 0, 17, 33, 0, 0 | 50 ms |
| Fondo | 0, 0, 0, 0, 0, 0, 0, 0, 0, 0 | 0 ms |
| Brillo | 0, 0, 0, 33, 33, 0, 33, 33, 50, 50 | 50 ms |

Con n = 10 el p95 por rango más cercano es el máximo: los 30 intentos quedan por debajo de 300 ms (RNF-001, A-17).

### T116: reactividad en Ahorro

El mismo método, con Ahorro elegido en la pantalla (el chip queda marcado; el motor recibe `SetFrameRates` 5 y 30):
`reactividad.py ZT322JPN6C ahorro` ([registro](evidencia/logs/reactividad-ahorro.txt)).

| Ajuste | 10 intentos (ms) | Máximo | Límite (A-17) |
|--------|------------------|--------|---------------|
| Encuadre | 67, 67, 67, 0, 50, 0, 0, 33, 17, 0 | 67 ms | 500 ms |
| Fondo | 0, 0, 0, 0, 0, 0, 0, 0, 0, 0 | 0 ms | 300 ms |
| Brillo | 83, 50, 50, 17, 17, 50, 33, 50, 33, 50 | 83 ms | 500 ms |

Los 30 por debajo de su límite. El encuadre y el brillo, que pasan por el motor, tardan algo más que en Normal (el
fotograma de reposo de Ahorro llega cada 200 ms); el fondo, que pinta Compose, no cambia.

### T117: cierre de la fase 18

- **Revisión de las capturas (A-24):** decidido por delegación de David, con su aprobación del 2026-10-24. El agente revisó las
  de las T76, T113 y T114 en hojas de contactos: los cuatro avatares y el brillo se ven como se eligen; cada color y
  su variante oscura recolorean la escena en el traductor, la cabecera expandida y el círculo compacto; el contenido
  (el anillo y «Preparando el avatar…») se lee sobre los catorce; la insignia no tapa el título. Lo único que llamó la
  atención, los ~130 ms tras el splash en que la escena aún entra, es la animación de entrada de la escena, igual con
  «Fondo de la app» y fuera del alcance de la 004.
- Cada captura, grabación y registro de la fase está enlazado en las secciones T76, T113, T114, T77, T115 y T116.
- Ajustes del teléfono restaurados: `cmd uimode night` da `Night mode: no` y `settings get system show_touches`, 0.
- `git status --short` no muestra nada fuera de `specs/004-avatar-y-apariencia/`, y `validate.py --feature 004` da 0
  errores.

## Fase 19: consumo, arranque, restauración y pausa con el motor real

### T78: Ahorro frente a Normal con los modos elegidos en la pantalla

Protocolo de CPU de la fase 8 con el modo elegido en Ajustes > Avatar y vuelta al traductor:
`python specs/004-avatar-y-apariencia/evidencia/cpu-modos.py ZT322JPN6C pantalla 3 Normal Ahorro`, que lanza
`cpu-reposo.py … --no-start` para cada modo. `unityDevDebug` de `c2a2a08`.

| Modo | Tandas (s de CPU en 120 s) | Mediana | Pantalla | Registro |
|------|----------------------------|---------|----------|----------|
| Normal | 45,80 · 44,05 · 43,66 | 44,05 s | `Awake`, `ON` en las seis lecturas | [log](evidencia/logs/cpu-normal-pantalla.txt) |
| Ahorro | 28,05 · 27,49 · 26,95 | 27,49 s | `Awake`, `ON` en las seis lecturas | [log](evidencia/logs/cpu-ahorro-pantalla.txt) |

Ahorro queda un **37,6 %** por debajo de Normal: RNF-003 se cumple (umbral del 30 %, que la T39 no cambió). Como dato,
`unityDevRelease` de `1897b92` firmada con la clave de depuración, una tanda por modo: Normal **31,47 s**
([log](evidencia/logs/cpu-normal-pantalla-release.txt)) y Ahorro **15,04 s**
([log](evidencia/logs/cpu-ahorro-pantalla-release.txt)), un 52 % menos. Ajustes del teléfono restaurados tras cada
ejecución (`iguales: True`, modo avión quitado).

Una primera tanda de Normal con `unityDevDebug` dio 29,32 s de mediana, casi lo mismo que Ahorro: el toque en el chip
«Normal» llegó mientras la lista aún se desplazaba y el modo siguió en Ahorro (el de la T116). Se descartó; el script
ahora comprueba que el chip queda marcado (`checked="true"` en `uiautomator dump`) antes de medir, y la tanda de la
tabla lo muestra («Normal marcado en la pantalla: True»).

### T123: P3 sin el módulo de Unity y la variante release

- **Sin Unity:** `git worktree add --detach <temporal> HEAD` (`1897b92`), con `local.properties`,
  `app/google-services.json` y `gradle/gradle-daemon-jvm.properties` copiados sin añadirlos al índice; en ese árbol
  `core/unity/` solo tiene `README.md` (el módulo no se versiona). `./gradlew :app:assembleMockDevDebug test` termina con
  `BUILD SUCCESSFUL` (55 tareas de prueba; [salida](evidencia/logs/t123-p3.txt)), y después
  `git worktree remove --force <temporal>`.
- **Bundle:** `./gradlew :app:bundleUnityProdRelease :app:assembleUnityDevRelease` termina con `BUILD SUCCESSFUL` y deja
  `app/build/outputs/bundle/unityProdRelease/app-unity-prod-release.aab`; `grep requested-visible-insets -A1
  app/build/intermediates/merged_manifest/unityProdRelease/processUnityProdReleaseMainManifest/AndroidManifest.xml` da
  `android:value="StatusBars|NavigationBars"`.
- **Release en el moto g84:** `unityDevRelease` firmada con `apksigner sign --ks ~/.android/debug.keystore …` e
  instalada con `adb install -r` (sin `DEBUGGABLE` en `dumpsys package`): arranca en frío en 992 ms con el motor
  listo ([traductor](evidencia/t123-release-traductor.png)), abre Ajustes > Avatar, cambia a Mateo
  ([captura](evidencia/t123-release-mateo.png)) y el brillo a 120 % ([captura](evidencia/t123-release-brillo.png)).

### T79: restauración del proceso en el catálogo

`unityDevDebug` de `c2a2a08`; `python specs/004-avatar-y-apariencia/evidencia/restauracion.py ZT322JPN6C catalogo
unity 6` ([registro](evidencia/logs/restauracion-catalogo-unity.txt)): abre Familia con la cabecera expandida y, en
cada vuelta, pulsa Inicio, `adb shell am kill com.makisimi.app.dev`, comprueba `pidof` y vuelve desde recientes
(`KEYCODE_APP_SWITCH` y un toque en la tarjeta).

En la primera vuelta de cada ejecución el sistema vuelve a crear el proceso al instante (`pidof` da un PID nuevo nada
más matarlo; pasó igual en tres ejecuciones, y no pasa si se mata desde el traductor), así que no cuenta; las cinco
siguientes sí:

| Vuelta | `pidof` tras `am kill` | PID al volver | Motor listo | Cabecera expandida | Captura |
|--------|------------------------|---------------|-------------|--------------------|---------|
| 2 | vacío | 19819 | sí | sí | [captura](evidencia/t79-unity-2.png) |
| 3 | vacío | 20162 | sí | sí | [captura](evidencia/t79-unity-3.png) |
| 4 | vacío | 20456 | sí | sí | [captura](evidencia/t79-unity-4.png) |
| 5 | vacío | 20683 | sí | sí | [captura](evidencia/t79-unity-5.png) |
| 6 | vacío | 20899 | sí | sí | [captura](evidencia/t79-unity-6.png) |

En las cinco Lucía vuelve en torso en la cabecera expandida (D-17).

### T119: restauración del proceso en la pantalla Avatar

`restauracion.py ZT322JPN6C avatar <variante>`: en Ajustes > Avatar, Inicio, `am kill` (`pidof` vacío), vuelta desde
recientes, que reabre la pantalla Avatar sin pasar por el traductor, y «Cara».

- `mockDevDebug` ([registro](evidencia/logs/restauracion-avatar-mock.txt)): la superficie simulada anuncia
  «Encuadre: cara» ([captura](evidencia/t119-mock.png)).
- `unityDevDebug` ([registro](evidencia/logs/restauracion-avatar-unity.txt)): Lucía en cara en el escenario
  ([captura](evidencia/t119-unity.png)) (RF-015).

### T120: orden del arranque y vuelta tras salir con Atrás

Variante de evidencia (marca cada orden entregada; árbol aparte, sin cambios en el principal) sobre `53516e5`;
`python specs/004-avatar-y-apariencia/evidencia/orden-arranque.py ZT322JPN6C` ([registro](evidencia/logs/orden-arranque.txt)):
datos borrados y, en la pantalla, Mateo, Torso, Arena, vida en reposo al 40 %, brillo al 120 % y Ahorro (DataStore:
`avatar_id` `SignAvatarIK_Ch31`, `scene_background` `sand`, `performance_mode` `saver`…). Arranque en frío; órdenes
entregadas por `UnitySignAvatarGateway`:

```text
10:16:06.862 deliver GetStatus
10:16:08.224 deliver SetAvatar SignAvatarIK_Ch31
10:16:08.224 deliver SetFraming torso
10:16:08.225 deliver SetIdleMotion {"enabled":true,"intensity":0.4}
10:16:08.225 deliver SetBrightness 1.20
10:16:08.225 deliver SetFrameRates {"idle":5,"playing":30}
10:16:08.225 deliver SetBackground {"transparent":true}
10:16:08.225 deliver SetSpeed 1.00
```

`SetAvatar`, `SetFraming`, `SetIdleMotion`, `SetBrightness` y `SetFrameRates` salen una vez cada una y en ese orden.
[Mateo sobre Arena](evidencia/t120-mateo-arena.png), en torso. Atrás desde el traductor: `pidof` 22493 antes, vacío
tras salir y 22696 al volver con `am start`, con Mateo sobre Arena ([captura](evidencia/t120-vuelta.png)). La variante
no está en el árbol principal (`git status --short` sin nada fuera de `specs/`).

### T80: pausa con un cambio pendiente elegido en la pantalla, Atrás y modo avión

Variante de evidencia; `python specs/004-avatar-y-apariencia/evidencia/pausa-pantalla.py ZT322JPN6C`
([registro](evidencia/logs/pausa-pantalla.txt), [logcat](evidencia/logs/pausa-pantalla-logcat.txt)), con los datos
borrados al empezar. Plazo de `SetAvatar`: 2 s (T39).

- **(a)** Mateo, nunca cargado, elegido en la pantalla con `input tap … && input keyevent KEYCODE_HOME` en el mismo
  comando: la entrega de `SetAvatar` sale 81 ms antes de «onPause start»; «onPause start» y «onPause end» caen en el
  mismo milisegundo (bloqueo de menos de 1 ms), «while trying to pause» no sale y `adb logcat -b events -d | grep -c
  am_anr` da 0. `avatarChanged` llega 158 ms después de pausar y antes de `onStop`.
- **(b)** Rosa, nunca cargada, elegida igual, 5 s fuera (más que el plazo) y vuelta desde recientes: no queda ninguna
  fila en «Cambiando…», la lista marca Rosa «Actual» ([captura](evidencia/t80-b-vuelta.png)) y `run-as … strings
  files/datastore/user_preferences.preferences_pb` muestra `SignAvatarIK_Ch26` en `avatar_id`. Pero, como en la T95
  (a), Unity contesta `avatarChanged` 136 ms después de pausar y antes de `onStop`, no después de reanudar: la carga
  del avatar ya había empezado en su hilo y la pausa no la detiene, y desde la pantalla no se puede entregar la orden
  con la Activity ya pausada (elegir exige tenerla delante). El camino de la respuesta tardía que pide la tarea (el
  plazo libera la elección y la respuesta, tras reanudar, la vuelve a guardar) es el mismo código y lo comprobó la T95
  (b) con una elección real (`setAvatarId`, lo que llama la pantalla) entregada en segundo plano.
- **Atrás:** el Atrás del sistema y el botón «Volver a Ajustes» de la barra vuelven a Ajustes
  ([captura](evidencia/t80-ajustes.png)).
- **Modo avión** (`airplane_mode_on` 1): la app arranca con el motor listo, la pantalla cambia a Valeria
  ([captura](evidencia/t80-avion-valeria.png), guardada en DataStore) y el brillo a 120 %
  ([captura](evidencia/t80-avion-brillo.png)); el modo avión, restaurado a 0.

La propiedad `debug.maki.framing` de la T96 se quedó en `torso` hasta aquí (por eso estas capturas salen en torso);
no cambia nada de lo que comprueban, y se borró al terminar.

### T121: cierre de la fase 19

- Cada medida, extracto y captura de la fase está enlazado en las secciones T78, T118 (en «Arranque en frío»), T79,
  T119, T120 y T80.
- La variante de evidencia solo existió en un árbol aparte; el principal no tiene cambios fuera de `specs/`.
- Ajustes del teléfono restaurados: `airplane_mode_on` 0, `show_touches` 0, `Night mode: no`, brillo 89 en
  automático (lo que anotó la T36), `debug.firebase.analytics.app` `.none.` y todas las `debug.maki.*` vacías.
- `git status --short` no muestra nada fuera de `specs/004-avatar-y-apariencia/` y `validate.py --feature 004` da 0
  errores.

## Fase 20: accesibilidad, analítica y comprobación final

### T122: analítica de los ajustes con y sin consentimiento

`python specs/004-avatar-y-apariencia/evidencia/analitica.py ZT322JPN6C <modo>` con la variante de evidencia: pone
`debug.firebase.analytics.app com.makisimi.app.dev`, `log.tag.FA VERBOSE` y `log.tag.FA-SVC VERBOSE`, borra los datos,
y en la pantalla cambia el avatar (Mateo), el encuadre (Torso), el fondo (Arena), la vida en reposo (la apaga), el
brillo (120 %) y el modo (Ahorro), y restablece; al terminar, `setprop debug.firebase.analytics.app .none.`.

(1) Con `debug.maki.consent=granted` (la variante llama a `setAnalyticsConsent(Granted)` al arrancar, porque hasta la
005 no hay interfaz para concederlo) ([registro](evidencia/logs/analitica-concedido.txt), 82 líneas relevantes de
5 779):

```text
Logging event: origin=app,name=setting_changed,params=Bundle[{setting_value=SignAvatarIK_Ch31, …, setting=avatar}]
Setting user property: avatar_id, SignAvatarIK_Ch31
Logging event: origin=app,name=setting_changed,params=Bundle[{setting_value=torso, …, setting=framing}]
Logging event: origin=app,name=setting_changed,params=Bundle[{setting_value=sand, …, setting=background}]
Logging event: origin=app,name=setting_changed,params=Bundle[{setting_value=off, …, setting=idle_motion}]
Logging event: origin=app,name=setting_changed,params=Bundle[{setting_value=120, …, setting=brightness}]
Logging event: origin=app,name=setting_changed,params=Bundle[{setting_value=saver, …, setting=performance}]
Logging event: origin=app,name=appearance_reset,params=Bundle[{ga_event_origin(_o)=app, …}]
Setting user property: avatar_id, SignAvatarIK
```

Un `setting_changed` con `setting` y `setting_value` por ajuste, un `appearance_reset` sin parámetros propios y la
propiedad `avatar_id` (con el predeterminado al arrancar y tras restablecer, y con Mateo al elegirlo). Los únicos
parámetros con «value» son los seis `setting_value`; ninguno se llama `value` y no hay texto del usuario (en estos
pasos no se escribe nada). Los parámetros `ga_*` los añade Firebase. Sin captura de DebugView (no está a mano en el
teléfono).

(2) Sin la propiedad y con los datos borrados (consentimiento `Unknown`), los mismos pasos
([registro](evidencia/logs/analitica-sin-consentimiento.txt)): **0 líneas de Analytics relevantes** de 4 545, 0
eventos y 0 propiedades, contadas como en `specs/002-traductor/evidencia.md` («RNF-003 — Privacidad»): líneas de `FA`
o `FA-SVC` con «Logging event», `setting_changed`, `appearance_reset`, `avatar_id`, «Setting user property», «Event
recorded» o «Upload». Al terminar, `getprop debug.firebase.analytics.app` da `.none.` y `git status --short` no
muestra nada fuera de `specs/`.

### T81: TalkBack y teclado físico (parcial; sigue abierta)

Ejecutado por el agente, por delegación, con `unityDevDebug` en el moto g84.

- **TalkBack, no se pudo guiar por adb.** Se activó con `settings put secure enabled_accessibility_services
  com.google.android.marvin.talkback/com.google.android.marvin.talkback.TalkBackService` y «Mostrar respuesta hablada»
  en sus ajustes (tocado con uiautomator antes de activarlo). Desde Ajustes, el toque en «Avatar» abrió la pantalla
  y TalkBack puso el foco en el escenario y lo anunció («Maki Simi Dev» en la respuesta hablada;
  [captura](evidencia/t81-talkback-avatar.png)). Pero el foco no avanza con nada de lo que adb puede inyectar: ni 14
  deslizamientos `input swipe` hacia la derecha ni 4 `input keycombination KEYCODE_ALT_LEFT KEYCODE_DPAD_RIGHT` (el
  atajo de teclado de TalkBack) lo movieron del escenario, y `uiautomator` (dump o events) suspende los servicios de
  accesibilidad mientras corre, así que no sirve para leer lo anunciado. Los pasos (2) a (6) del guion necesitan a una
  persona con el teléfono; TalkBack y «Mostrar respuesta hablada» quedaron desactivados como estaban.
- **Teclado físico (sin TalkBack):** en Ajustes > Avatar, `input keyevent KEYCODE_TAB` recorre los controles (los
  chips, las muestras, el interruptor y la intensidad) hasta poner el foco en el `SeekBar` del brillo
  (`[15,2170][1065,2280]`); `adb shell input keyevent KEYCODE_DPAD_RIGHT` lo sube un paso, de 100 % a 110 %, y Lucía se
  aclara: [antes](evidencia/t81-teclado-antes.png) y [después](evidencia/t81-teclado-despues.png).
- **Hallazgo para revisar:** con el foco del teclado, el deslizador del brillo queda medio tapado por la píldora de
  navegación (la píldora ocupa `y` 2110 a 2230 y el deslizador 2170 a 2280): el desplazamiento por foco lleva el control
  dentro del contenedor, que llega por debajo de la píldora. No se corrige aquí porque afecta a cómo todas las
  secciones se desplazan bajo la píldora (012); se anota para David.

### T82: suite completa y comprobaciones (en el moto g84; sigue abierta por la T81)

Sobre `2e97822`, con `ANDROID_SERIAL=ZT322JPN6C` ([registro](evidencia/logs/t82-comprobaciones.txt)):

| Comprobación | Resultado |
|--------------|-----------|
| `./gradlew test lint detekt` | 0 |
| `./gradlew -p build-logic test` | 0 |
| `./gradlew :core:database:connectedDebugAndroidTest` | 0 |
| `./gradlew :app:connectedMockDevDebugAndroidTest` (moto g84) | 256 pruebas: 254 en verde; `StageErrorPopupTest.laTarjetaQueApareceConElTecladoDeLaHojaAbiertoQuedaCentradaEnElEscenarioAlCerrarse` se salta por su `assumeTrue` (en el moto g84 la tarjeta centrada no baja del teclado, así que la prueba no aplica, y Gradle la da por buena al repetirla sola); `IdentityShadowsTest.pausarYEncuadreLlevanSuEsquinaPequenaYElLapizMide68ConLaSuya` falló una vez («lápiz, inferior derecha pequeña») y pasa al repetir su clase (3 de 3), sin cambios |
| `./gradlew :app:assembleUnityDevDebug` | 0 |
| `python -m unittest discover -s tools/tests` | 36 pruebas, OK |
| `check_versions.py`, `check_design_tokens.py`, `check_remote_config.py`, `check_forbidden_imports.py` | 0 los cuatro |
| `audit_modules.py .` | 23 módulos, 0 errores y 0 avisos |
| `audit_security.py .` | 287 archivos, 0 errores y 0 avisos |
| `gradle/verification-metadata.xml` | sin cambios en la 004 (el último, `024271c`, es de la 003) |
| `validate.py --feature 004` | 0 errores, 0 avisos |

La suite en `maki_x86_64_api36` y `FontScaleTest` en `maki_x86_64_55in` las ejecutó el agente de los emuladores
(«Suite en los emuladores», `4b9651a`, sobre `ac3fb69`); desde entonces el único cambio de código es el plazo de
`SetAvatar` y la tabla de las manos de la T39 (`2167991`), que no tocan las instrumentadas, y este agente no usa los
emuladores. Las comprobaciones de las T36 a T39, T94 a T96, T108, T73, T76 a T80 y T113 a T123 están enlazadas en
sus secciones. Queda abierta por la T81: los pasos de TalkBack necesitan a una persona.

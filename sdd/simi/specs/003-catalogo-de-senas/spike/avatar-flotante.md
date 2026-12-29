# Prueba de viabilidad: avatar flotante en el catálogo (003)

> **Fecha:** 2026-10-19 · **Rama:** `spike/avatar-flotante` (código de usar y tirar, no se fusiona) · **Dispositivo:**
> Motorola moto g84 5G, Android 15, `unityDevDebug` con la tercera exportación del motor.
> Pregunta de David: ¿puede el avatar ir en una ventana flotante que se arrastra, cambia de tamaño y se minimiza, y que se
> vea la lista a través de ella? Guiones y grabaciones en `C:/Users/david/.claude/projects/c--Users-david-AndroidStudioProjects-maki-simi/t28-scratch/spike003/`.

## Qué se montó

- Un catálogo falso de 80 filas con una ventana flotante que lleva el escenario real: asa para arrastrar, tres tamaños
  (S 30 %, M 55 % y L 85 % del ancho, alto 1,25 veces el ancho), cambio de encuadre, «Detener», minimizar a una burbuja y
  restaurar sola al reproducir una seña.
- Tres maneras de hospedar la superficie de Unity:
  - **A. Readjuntar:** cada sección adjunta la superficie a su propio hueco, como hoy (002, D-18).
  - **B. Anfitrión único, debajo:** un solo anfitrión bajo el gráfico de navegación coloca el escenario en el rectángulo
    que publica la sección activa; la superficie se crea una vez y solo cambia de tamaño y posición en el sitio, con
    animación de 250 ms. La superficie sigue bajo la ventana (002, D-21); la lista se recorta alrededor del avatar o se
    pinta al 25 % encima («fantasma»).
  - **C. Anfitrión único, encima:** como B, pero la superficie va encima de la ventana con el fondo del motor
    transparente (el modo de la 001).
- Medición: capturas tras cada operación (negro = píxeles con los tres canales por debajo de 40) y grabación de pantalla
  a 15 fotogramas por segundo en las transiciones entre secciones.

## Resultados

| Operación | A. Readjuntar | B. Único, debajo | C. Único, encima |
|-----------|---------------|------------------|------------------|
| Traductor → catálogo (ventana M) | 0 % de negro | 0 % | 0 % |
| Arrastrar, S/M/L, minimizar y restaurar, reproducir minimizado | 0 % en todas | 0 % en todas | 0 % (M; S y L no medidos) |
| Catálogo → traductor | **50–92 % de negro permanente**: Unity sigue pintando al tamaño de la ventana anterior ([readjuntar-negro.png](readjuntar-negro.png)). Un ciclo pausa/reanuda al readjuntar no lo cura; un empujón de 1 px cura solo al volver desde S o minimizado | 0 % | 0 % |
| Transición animada | — | Franja negra en L durante 2 o 3 fotogramas (unos 200 ms) dentro del rectángulo del avatar: Unity entrega un fotograma con el tamaño anterior ([transicion-debajo.png](transicion-debajo.png)). Un velo del color del fondo fuera del rectángulo no la tapa | Sin negro: la zona que Unity aún no pintó es transparente y deja ver la ventana ([transicion-encima.png](transicion-encima.png)) |
| Legibilidad | En M con encuadre de torso el deletreo se lee bien ([ventana-media-deletreo.png](ventana-media-deletreo.png)); S solo sirve como burbuja; L sobra | igual | igual |
| Ver la lista detrás del avatar | No: el hueco es opaco | No; el modo «fantasma» pinta la lista al 25 % **por encima** del avatar ([debajo-fantasma.png](debajo-fantasma.png)); el recorte deja un rectángulo vacío ([debajo-recorte-grande.png](debajo-recorte-grande.png)) | **Sí**, de verdad: la lista se ve por detrás y solo el cuerpo del avatar la tapa ([encima-transparente.png](encima-transparente.png)) |
| Controles pintados sobre el avatar (flotantes del traductor) | Normales | Normales | Se ven y responden a través del fondo transparente; si una mano del avatar pasa por encima, los tapa visualmente. Lo que deba quedar siempre encima va en un `Popup` (otra ventana) o fuera del rectángulo del avatar |
| Velo de carga (001, A-12) | Necesario | Necesario | Innecesario: la superficie sin pintar es transparente |

## Conclusiones

1. Readjuntar la superficie de Unity entre anfitriones de distinto tamaño no es fiable (confirma A-18 de la 002): la app
   necesita **un único anfitrión** del avatar que solo cambie de tamaño y posición en el sitio. Con él, todas las
   operaciones de la ventana funcionaron siempre.
2. Con la superficie **debajo** de la ventana (D-21 de la 002) la transición entre secciones muestra una franja negra
   breve y la lista no puede verse detrás del avatar; solo cabe un sucedáneo («fantasma»).
3. Con la superficie **encima** y fondo transparente (modo de la 001) no hay negro, la lista se ve detrás y el velo de
   carga sobra; el coste es que lo pintado sobre el avatar queda bajo sus píxeles cuando se cruzan, así que los flotantes
   del traductor deben ir en un `Popup` o en una columna fuera del rectángulo del avatar (lo que D-21 descartó).
4. Accesibilidad: con el anfitrión único, el hueco que publica cada sección no debe llevar semántica; si la lleva, Compose
   considera tapado al escenario y TalkBack deja de anunciar «Avatar listo».
5. La ventana en M tapa los botones de reproducir de las filas que quedan debajo: conviene que se pegue a la izquierda o a
   las esquinas y que la lista deje margen. Posición, tamaño y estado minimizado se guardan y se restauran al volver al
   catálogo (petición de David, A-08).

## Opciones para la especificación

| Opción | Qué implica | Para quién |
|--------|-------------|------------|
| **1. Anfitrión único con la superficie encima y fondo transparente** (recomendada) | Revisa D-21 de la 002: `UnityAvatarView` vuelve a `setZOrderOnTop(true)`, el escenario pide fondo transparente, A-12 de la 001 queda sin efecto y los flotantes del traductor pasan a un `Popup` o a una columna junto al avatar. Ventana flotante con lista visible detrás y transiciones limpias | Cumple la ventana movible y la transparencia que pidió David |
| 2. Anfitrión único con la superficie debajo | D-21 se mantiene; ventana flotante con recorte o «fantasma»; franja negra de 200 ms en cada cambio de sección (mitigable ocultando el avatar durante la animación) | Si se prefiere no tocar la 002 |
| 3. Avatar a pantalla completa y lista en una hoja inferior | Sin ventana flotante; la opción más simple y la que menos riesgo tiene | Si la ventana flotante deja de interesar |

## ¿Es la única forma de mostrar las escenas de `UnityPlayerForActivityOrService`?

- La vista del reproductor (`getView()`, con una `SurfaceView` dentro) es la vía oficial de «Unity como biblioteca». La
  libertad oficial está en el orden de esa superficie: debajo de la ventana con un hueco (002) o encima con fondo
  transparente («Render over native UI», 001).
- `displayChanged(1, surface)` permite entregar a Unity una segunda superficie (pantalla secundaria), que podría ser la de
  una `TextureView`; esa vista sí se compone como cualquier otra (alfa, esquinas redondeadas, animaciones y controles
  encima sin trucos). Exige que el proyecto Unity active `Display.displays[1]` y una cámara con `targetDisplay = 1`, y
  no está documentado para este uso: es una prueba aparte, con riesgo.
- Un plugin nativo que exporte la textura de Unity (`HardwareBuffer`) a una vista propia es lo más flexible y lo más caro.
- Señas pregrabadas en vídeo serían otro producto; quedan fuera.

# Evidencia de la funcionalidad 012: identidad visual

Capturas, medidas y comprobaciones manuales de las tareas T51 a T53, en los dispositivos que piden las tareas y el
plan (§8 y §9). Las
capturas están en [`evidencia/`](evidencia/); los bocetos renderizados con Chrome sin interfaz, a 390 × 844 y escala 2,
en [`evidencia/bocetos/`](evidencia/bocetos/).

## T51: la fuente y la letra grande en los dispositivos de prueba

APK `mockDevDebug`. En la cuadrícula del catálogo, los nombres de categoría van en Nunito Black (900) y los recuentos
y la ayuda de la búsqueda en SemiBold (600). Las capturas de API 26 y API 29 son de `6c72022`; las del moto g84 y las
del 5,5 pulgadas, de `2ba8f1d`, tomadas con [t51-capturas.py](evidencia/t51-capturas.py). La fuente y los estilos no
cambian entre esos dos commits.

| Dispositivo | Captura | Resultado |
|-------------|---------|-----------|
| `maki_x86_64_api26` (API 26, 1080 × 1920, 420 ppp), creado para esta tarea | [fuente-api26-catalogo.png](evidencia/fuente-api26-catalogo.png) | Nunito en los dos pesos; las sombras de `dropShadow` también se pintan en API 26 |
| `Pixel_4_-_API_29_-_10` (API 29) | [fuente-api29-catalogo.png](evidencia/fuente-api29-catalogo.png) | Nunito en los dos pesos |
| Moto g84 5G (Android 15) | [fuente-moto-catalogo.png](evidencia/fuente-moto-catalogo.png) | Nunito en los dos pesos |

**Sin la fuente.** Compilación de prueba de `6c72022` con `core/designsystem/src/main/res/font/nunito_wght.ttf` vacío
(0 bytes; el archivo de verdad, de 276 932 bytes, se restauró justo después y `git status` no lo marca), comprobada
dentro del APK:

| Dispositivo | Captura | Resultado |
|-------------|---------|-----------|
| `maki_x86_64_api26` | [fuente-vacia-api26-catalogo.png](evidencia/fuente-vacia-api26-catalogo.png) | Arranca sin fallar (el proceso sigue vivo; el registro solo dice `Minikin: addFont failed to create font`); los títulos salen en `sans-serif-black`, más gruesos que los recuentos en la negrita del sistema |
| Moto g84 5G | [fuente-vacia-moto-catalogo.png](evidencia/fuente-vacia-moto-catalogo.png) | Arranca sin fallar y sin excepciones en el registro; la fuente del sistema de Motorola, con el 900 más grueso que el 600 |

**Letra al 130 %** (`font_scale` 1,3 del sistema y la app vuelta a abrir, restaurado a 1,0 después):

| Dispositivo | Capturas | Resultado |
|-------------|----------|-----------|
| Moto g84 5G | [catálogo](evidencia/letra130-moto-catalogo.png), [traductor](evidencia/letra130-moto-traductor.png) | Sin recortes: «Preguntas y pronombres» en dos líneas, la píldora con «Catálogo» y los flotantes enteros |
| `maki_x86_64_55in` (1080 × 2160, 440 ppp) | [catálogo](evidencia/letra130-55in-catalogo.png), [traductor](evidencia/letra130-55in-traductor.png) | Sin recortes: «Preguntas y pronombres» en dos líneas, la píldora y los flotantes enteros; la segunda fila de tarjetas sigue bajo la píldora, como toda lista (D-12) |

## T52: la identidad con el motor real frente a los bocetos

APK `unityDevDebug` en el moto g84 5G, con Lucía (el motor de `core/unity/unityLibrary`), en claro (`cmd uimode night
no`) y en oscuro (`night yes`); la app sigue el tema del sistema. El traductor, Familia y el detalle salen de
`cbed070` más el arreglo del lápiz; la cuadrícula, Ajustes, la actualización obligatoria y la tarjeta de error, de
`6c72022`, que no cambia esas pantallas. La pantalla de actualización y la tarjeta de error salen de compilaciones
temporales que no se commitean: una con `min_version_code` por defecto a 2 (la app es la 1) y otra con
`ENGINE_READY_TIMEOUT_MILLIS` a 1 ms; los dos archivos se restauraron desde su copia. Las capturas del traductor
signando las toma [t52-traductor.py](evidencia/t52-traductor.py) (frase «hola mama papa abuela gracias», la seña en
curso en naranja) y las del catálogo [t52-catalogo.py](evidencia/t52-catalogo.py).

| Pantalla | Claro | Oscuro | Boceto |
|----------|-------|--------|--------|
| Traductor en reposo | [captura](evidencia/t52-claro-traductor-reposo.png) | [captura](evidencia/t52-oscuro-traductor-reposo.png) | [Main](evidencia/bocetos/boceto-main.png) |
| Traductor signando, encuadre cuerpo | [captura](evidencia/t52-claro-traductor-signando-cuerpo.png) | [captura](evidencia/t52-oscuro-traductor-signando-cuerpo.png) | [Main](evidencia/bocetos/boceto-main.png) |
| Traductor signando, encuadre torso | [captura](evidencia/t52-claro-traductor-signando-torso.png) | [captura](evidencia/t52-oscuro-traductor-signando-torso.png) | [Main](evidencia/bocetos/boceto-main.png) |
| Traductor signando, encuadre cara | [captura](evidencia/t52-claro-traductor-signando-cara.png) | [captura](evidencia/t52-oscuro-traductor-signando-cara.png) | [Main](evidencia/bocetos/boceto-main.png) |
| Cuadrícula del catálogo | [captura](evidencia/t52-claro-cuadricula.png) | [captura](evidencia/t52-oscuro-cuadricula.png) | [Catálogo](evidencia/bocetos/boceto-catalogo.png) |
| Familia, cabecera expandida | [captura](evidencia/t52-claro-familia-expandida.png) | [captura](evidencia/t52-oscuro-familia-expandida.png) | [Catálogo](evidencia/bocetos/boceto-catalogo.png) |
| Familia, cabecera compacta | [captura](evidencia/t52-claro-familia-compacta.png) | [captura](evidencia/t52-oscuro-familia-compacta.png) | [Familia](evidencia/bocetos/boceto-familia.png) |
| Familia compacta, sonando «Reproducir todo» | [captura](evidencia/t52-claro-familia-compacta-sonando.png) | [captura](evidencia/t52-oscuro-familia-compacta-sonando.png) | [Familia](evidencia/bocetos/boceto-familia.png) |
| Familia expandida, sonando | [captura](evidencia/t52-claro-familia-sonando.png) | [captura](evidencia/t52-oscuro-familia-sonando.png) | [Catálogo](evidencia/bocetos/boceto-catalogo.png) |
| Detalle de «abuela», arriba | [captura](evidencia/t52-claro-detalle.png) | [captura](evidencia/t52-oscuro-detalle.png) | [Detalle](evidencia/bocetos/boceto-detalle.png) |
| Detalle de «abuela», con sus botones | [captura](evidencia/t52-claro-detalle-botones.png) | [captura](evidencia/t52-oscuro-detalle-botones.png) | [Detalle](evidencia/bocetos/boceto-detalle.png) |
| Ajustes | [captura](evidencia/t52-claro-ajustes.png) | [captura](evidencia/t52-oscuro-ajustes.png) | [Ajustes](evidencia/bocetos/boceto-ajustes.png) |
| Actualización obligatoria | [captura](evidencia/t52-claro-actualizacion.png) | [captura](evidencia/t52-oscuro-actualizacion.png) | — |
| Error del motor | [captura](evidencia/t52-claro-error-motor.png) | [captura](evidencia/t52-oscuro-error-motor.png) | — |

**Lo que coincide con los bocetos.** Lucía delante de la escena: la forma orgánica en el traductor, de pie sobre su
suelo con el encuadre de cuerpo, y la tarjeta del color de la familia en el catálogo, que en compacta es el círculo de
la cara; los tres encuadres signando, con el lápiz y la píldora enteros; los flotantes con su sombra, pausar con la
esquina inferior izquierda pequeña y encuadre con la inferior derecha; el lápiz de 68 dp con su halo naranja; la
píldora con sombra; el buscador y «Atrás» con sombra y a 16 dp; las tarjetas de categoría del mismo alto por fila; la
fila que suena como pieza naranja clara con su punto y «Detener» en naranja; «Acerca de» plana; el detalle con
«Reproducir» como botón principal y «Usar en el traductor» de contorno, en una fila de ancho natural.

**Diferencias que quedan** (anotadas en D-07 y en la nota de la T52):
- La escena y la tarjeta de la franja del catálogo van de borde a borde y pegadas; el boceto las pone a 16 dp con 8 entre
  ellas.
- Con el motor listo, la franja de la cabecera no dice «Avatar listo», porque el escenario ya lo anuncia (003 D-01).
- La franja compacta que suena dice la seña y «n de m» («esposo», «6 de 22»; RF-015 de la 003) y la cara no lleva
  anillo; el boceto de Familia pone «mama» y «REPRODUCIENDO» con un anillo naranja alrededor de la cara. Ningún boceto
  muestra «n de m».
- El detalle apila el título y el chip de categoría, sin el punto de color.
- Los flotantes miden 48 dp (el boceto, 54) y el icono del lápiz va en tinta (A-07), no en blanco.

**Un defecto encontrado aquí y corregido.** Tras traducir desde la hoja, el lápiz se quedaba a media altura hasta el
siguiente cambio de sección, con el motor real y con el simulado: su `Popup` se acotaba a la parte visible de la
ventana, que encoge con el teclado de la hoja, y no se volvía a colocar al cerrarse. `AnchoredPositionProvider` ya no
acota la altura (`daa4644`, con la tarjeta de error del escenario, que tenía el mismo problema), y `DockKeyboardTest`
(«al traducir desde la hoja…») comprueba que el lápiz vuelve a su sitio.

**Observaciones del motor.**
- Con una frase de tres filas de chips el escenario es 220 px más bajo y, con el encuadre de cuerpo, Lucía queda con los
  pies fuera y bajo el suelo de la escena ([captura](evidencia/t52-claro-traductor-frase-larga.png)). No es que el
  encuadre se quede viejo: el pelo mide lo mismo (208 px) que con el escenario entero y lo mismo que tras pedir otra vez
  el encuadre a mano (957 frente a 958 px de alto). `AvatarFraming.Frame` (Rimaq) encaja el ancho del
  espacio de señas, 1,3 m, y centra el tramo de las caderas a la cabeza, sin contar los pies: con un visor más bajo,
  los pies quedan fuera.
- Una vez, tras la primera traducción después de instalar, el escenario de Unity quedó velado de gris; no se volvió a
  reproducir al repetir el mismo recorrido ni pasa con el motor simulado.

## T53: tamaño, arranque y transiciones

### Tamaño del APK

`apkanalyzer apk file-size` y `download-size` del APK `mockDevRelease` sin firmar. «Antes» es el commit `f7cb092`
(plan y tareas de la 012 aprobados, sin código de la 012), compilado en un árbol de trabajo aparte.

| APK | Archivo (bytes) | Descarga (bytes) |
|-----|-----------------|------------------|
| Antes (`f7cb092`) | 2 713 492 | 2 272 947 |
| Después (`6c72022`) | 2 884 188 | 2 447 660 |
| Diferencia | +170 696 (167 KB) | +174 713 (171 KB) |

Por debajo de los 400 KB que permite RNF-002, así que no hace falta recortar Nunito al subconjunto latino. Casi todo es
la fuente (276 932 bytes sin comprimir).

### Arranque en frío

Moto g84 5G, Android 15, APK `mockDevDebug` de antes (`f7cb092`) y de después (`fdb9475`): diez arranques en frío de
cada uno (`am force-stop` y `am start -W`), con la app ya instalada y abierta una vez. `TotalTime` es el tiempo hasta el
primer fotograma de la Activity; como el splash sigue en pantalla hasta que se resuelve el arranque, es también cuando
aparece la pantalla principal. La app no llama a `reportFullyDrawn`, así que no hay una segunda marca.

| APK | Mediana (ms) | Mínimo | Máximo | Media |
|-----|--------------|--------|--------|-------|
| Antes | 1856 | 1813 | 1881 | 1852 |
| Después | 1812 | 1795 | 1850 | 1815 |

Por debajo de 2 s en los dos casos y sin empeorar (44 ms menos de mediana; la diferencia está dentro de la variación
entre arranques). Son APK de depuración: miden lo mismo antes y después, no el arranque de la versión de tienda.

### Transiciones de traductor ↔ catálogo

[t53-transiciones.py](evidencia/t53-transiciones.py) graba con `screenrecord` el cambio de traductor a catálogo y de
vuelta, tocando la píldora, y cuenta el negro a 15 fotogramas por segundo; [t53-resalte.py](evidencia/t53-resalte.py)
sigue el resalte de la píldora en los mismos vídeos a 60 fotogramas por segundo: el toque es el primer fotograma en que
cambia el interior de la píldora (la onda y el nombre del ítem nuevo) y el resalte llega cuando sus dos bordes están a
1 px de los del final. Cada medida es la segunda pasada seguida, con la app ya caliente.

**Negro.** Ninguno: en `unityDevDebug` en el moto g84, a lo sumo el 0,1 % de la pantalla y el 0,1 % del rectángulo del
avatar en las dos direcciones (los trazos oscuros de textos e iconos), y lo mismo en las versiones de tienda y con el
motor simulado ([traductor a catálogo](evidencia/t53-claro-traductor-a-catalogo.png),
[catálogo a traductor](evidencia/t53-claro-catalogo-a-traductor.png), hojas desde el fotograma anterior al toque).

**El resalte, del toque a su sitio** (ms; las seis transiciones con el motor simulado, las dos que pide la tarea con
Lucía):

| APK | traductor → catálogo | catálogo → traductor | Las otras cuatro (con Ajustes) |
|-----|----------------------|----------------------|--------------------------------|
| `mockDevRelease`, antes del arreglo | 317 | 350 | 233 a 367 |
| `mockDevRelease`, con el arreglo | 217 | 200 | 233 a 250 |
| `unityDevRelease`, con el arreglo, tres pasadas | 250, 267, 267 | 333, 250, 283 | — |
| `unityDevDebug`, con el arreglo | 433 | 417 | — |

**Por qué tardaba y qué se arregló.** El deslizamiento dura los 250 ms de `MakiMotion.medium` (`MakiDockTest`), pero
no empezaba hasta 130 a 350 ms después del toque al entrar en el traductor o en el catálogo: la píldora cambiaba de
ítem en el mismo fotograma en que se componía la sección nueva, y ese fotograma es largo. Con `atrace` en el moto g84,
la entrada al traductor de la versión de tienda es un fotograma de unos 100 ms (unos 40 de componer la pantalla y unos
50 de crear las ventanas de sus tres `Popup`); en la de depuración, 224 ms. No son las sombras de A-10 (una compilación
de prueba sin `dropShadow` tarda lo mismo) ni la tasa de fotogramas de Unity en reposo (otra a 60 por segundo, tampoco).
Desde `2e6aef7` la píldora marca la sección tocada en el acto y la navegación sale dos fotogramas después, cuando el
resalte ya arrancó; como su animación va por tiempo, termina a los 250 ms aunque el fotograma largo caiga en medio. Con
el motor simulado en la versión de tienda llega en 200 a 250 ms en las seis transiciones. Con Lucía, la superficie de
Unity también cambia de tamaño en esos fotogramas y el primero de la sección nueva puede tapar el deslizamiento entero:
llega en 250 a 333 ms en la versión de tienda y en unos 420 en la de depuración, que es dos o tres veces más lenta.

**Lo que queda.** Bajar de los 250 ms con Lucía pide que la entrada al traductor no cree ventanas: conservar las de sus
tres `Popup` entre secciones, un cambio de diseño de la 003 (D-02) que se propone a David. Con eso se ahorrarían unos
50 ms; el resto es la superficie de Unity.

**Un defecto encontrado aquí y corregido.** Los `Popup` del traductor son otras ventanas y el fundido entre secciones
no los alcanzaba: al ir al catálogo, la columna de flotantes y el lápiz seguían opacos sobre él durante el fundido
(700 ms), y al volver aparecían sobre el catálogo antes que el traductor. Desde `2e6aef7` se ocultan en cuanto el
traductor empieza a irse y vuelven cuando ya se ve entero (`MainActivityMockTest`). Fundirlos con él volvía a pintar
sus tres ventanas en cada fotograma y retrasaba otra vez el resalte, así que no se funden.

**Otro, de la versión de tienda.** `unityDevRelease` se cerraba al arrancar (`Resources$NotFoundException` al crear el
reproductor): la optimización de recursos quitaba los que Unity busca por su nombre. `407934f` los conserva; arranca en
610 ms con «Avatar listo».

**Para la certificación de la 003** (sus tirones en los cambios de sección, ver su evidencia de la T39), con
`unityDevRelease`: el encuadre de la sección nueva llega unos 100 ms antes de que el rectángulo se mueva, y al volver al
traductor Lucía se ve estirada unos 470 ms, hasta que el motor pinta con el tamaño nuevo de la superficie y vuelve a
encuadrar; al ir al catálogo, aplastada unos 200 ms. No hay negro y la animación es corta, como pide RF-016.

## T54: la suite completa

2026-10-22, en `45f2a28` más la documentación de la T54. Todas terminan con 0:

| Comando | Resultado |
|---------|-----------|
| `./gradlew test lint detekt` | 431 pruebas JVM, 0 fallos; lint y detekt sin errores |
| `./gradlew -p build-logic test` | En verde |
| `./gradlew :core:database:connectedDebugAndroidTest` | 10 de 10 en el moto g84 y en `maki_x86_64_api36` |
| `./gradlew :app:connectedMockDevDebugAndroidTest` | Moto g84: 201 pruebas, 0 fallos, 1 omitida (la tarjeta del escenario con el teclado, que en su pantalla cabe sobre el teclado: la comprueban `CenteredInAnchorTest` y el AVD). `maki_x86_64_api36`: la suite entera llegó a las clases del traductor con el emulador degradado (47 minutos frente a 6, fallos por tiempo y «Failed waiting for PixelCopy»); tras un arranque en frío, las siete clases afectadas pasan una a una (`StageErrorPopupTest` 2 de 2, sin omitir, `ThemeIdentityTest` 3, `TranslateScreenTest` 23, `TranslatorControlsTest` 5, `TranslatorFlowTest` 9, `TranslatorPreviewTest` 3, `TranslatorRestoreTest` 1) y las demás pasaron en la suite |
| `python -m unittest discover -s tools/tests` | 30 pruebas, OK |
| `check_versions`, `check_design_tokens`, `check_remote_config`, `check_forbidden_imports` | 0 |
| `audit_modules.py` y `audit_security.py` | 21 módulos y 243 archivos, 0 errores y 0 avisos |
| `validate.py` | 0 errores |

`StageErrorPopupTest` espera ahora a que la ventana de la hoja reciba el alto del teclado antes de hacer caer el motor:
en el AVD recién arrancado, el sistema daba el teclado por abierto un momento antes, la tarjeta no llegaba a acotarse y
la prueba se omitía. Con la espera corre en el AVD y falla allí si se vuelve a acotar la altura.

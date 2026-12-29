# Especificación 012: Identidad visual

> **Estado:** Aprobado
> **Creada:** 2026-10-20 · **Carpeta:** `specs/012-identidad-visual/`

## 1. Contexto y objetivo

Hoy la app se ve como una app de Material 3 recién creada: tipografía del sistema, botones, campos y barra inferior de serie, listas planas; solo el splash y el logo tienen identidad. El 2026-10-20 David eligió, sobre una página de bocetos con el traductor, el catálogo, el detalle de una seña, los ajustes y dos menús, la dirección **B, expresiva y lúdica**: fondo menta claro, el turquesa del pelo de Lucía como color principal y un naranja cálido como acento, un color y un icono por categoría, tipografía redondeada con títulos de peso negro, esquinas grandes con una esquina menor en las piezas protagonistas, y el menú como una píldora que flota sobre el contenido.

Esta funcionalidad convierte esa dirección en la identidad de toda la app: se define una sola vez en el sistema de diseño (paleta clara y oscura, tipografía, formas, movimiento, componentes) y se aplica a las secciones que ya existen (traductor, catálogo con la cabecera colapsable de la 003, pantallas de arranque y el menú), de modo que las funcionalidades siguientes (004 a 011) la hereden sin rehacer nada. El splash y el logo no cambian.

## 2. Actores

- **Usuario:** persona que aprende Lengua de Señas Peruana con la app; quiere una interfaz amable, legible y reconocible que no estorbe al avatar.
- **David Bernardo:** dueño del producto; aprueba la dirección y revisa cada pantalla contra los bocetos.
- **Equipo de desarrollo (personas y agentes):** construye las pantallas solo con los tokens y los componentes del sistema de diseño.

## 3. Historias de usuario

- **HU-01 (P1):** Como usuario, quiero que la app tenga un aspecto propio, cálido y legible, para que aprender señas sea agradable y la reconozca de un vistazo.
- **HU-02 (P1):** Como usuario, quiero moverme entre Traductor, Catálogo y Ajustes con un menú claro que no me tape lo que estoy viendo, para cambiar de sección sin perder el sitio.
- **HU-03 (P2):** Como usuario, quiero reconocer cada categoría del catálogo por su color y su icono, para encontrarla sin leer la lista entera.
- **HU-04 (P2):** Como usuario con el tema oscuro del sistema, quiero la misma identidad en oscuro, para usar la app de noche sin deslumbrarme.
- **HU-05 (P1):** Como equipo de desarrollo, quiero que todo el aspecto salga del sistema de diseño, para que una pantalla nueva se vea bien sin decisiones visuales propias.

## 4. Requisitos funcionales

### RF-001: Paleta propia

- **Historia:** HU-01
- **Patrón EARS:** Universal
- **Requisito:** El sistema DEBE pintar toda la interfaz con una paleta propia de seis papeles: fondo menta claro, superficies blancas sobre él, tinta verde azulada oscura para textos e iconos, turquesa como color principal para lo seleccionado y lo secundario, naranja cálido como acento para la acción principal de cada pantalla y para lo que está sonando, y los colores de éxito, aviso y error solo en mensajes de ese tipo. Los tonos claros de turquesa y naranja sirven de fondo a chips, filas resaltadas y botones secundarios. El turquesa vivo del pelo de Lucía es decorativo (formas, anillos, adornos); los rellenos que llevan texto o icono en blanco usan el turquesa pleno, un punto más oscuro, y sobre el naranja el texto y los iconos van siempre en tinta (A-07).

```gherkin
Escenario: RF-001 — el traductor en reposo
  Dado que el usuario abre el traductor con el tema claro
  Cuando el avatar está listo y no suena nada
  Entonces el fondo es menta claro, el botón de escribir es naranja con el icono en tinta, el botón de pausa es turquesa pleno con el icono en blanco
  Y los botones de detener, repetir, velocidad y encuadre son blancos con los iconos en tinta
```

### RF-002: Tipografía redondeada

- **Historia:** HU-01
- **Patrón EARS:** Universal
- **Requisito:** El sistema DEBE componer todos los textos con la familia Nunito: títulos y nombres de seña en peso negro, textos de cuerpo y etiquetas en peso seminegro, y DEBE seguir el tamaño de letra del sistema en todos ellos.

```gherkin
Escenario: RF-002 — tamaño de letra del sistema al 130 %
  Dado que el usuario puso el tamaño de letra del sistema al 130 %
  Cuando abre la lista de Familia
  Entonces las glosas, las palabras y «Reproducir todo» se ven un 30 % más grandes, en Nunito, sin recortes
```

### RF-003: Formas con carácter

- **Historia:** HU-01
- **Patrón EARS:** Universal
- **Requisito:** El sistema DEBE usar esquinas redondeadas en cuatro tamaños (pequeña, media, grande y píldora) y, en las piezas protagonistas de cada pantalla (la cabecera del avatar, el botón de escribir, las tarjetas de sección y de categoría, el botón principal, la fila de la seña que suena y, entre los botones que flotan sobre el avatar, pausar y encuadre), una de las cuatro esquinas menor que las otras tres; los botones de icono DEBEN ser cuadrados de esquinas redondeadas, nunca círculos, y las etiquetas y campos de búsqueda, píldoras (A-10).

```gherkin
Escenario: RF-003 — la cabecera del catálogo
  Dado que el usuario abre el catálogo con la cabecera expandida
  Cuando mira la tarjeta del avatar
  Entonces tres esquinas son grandes y la inferior izquierda es pequeña
  Y el botón de plegar es un cuadrado redondeado de fondo turquesa claro
```

### RF-004: Menú en píldora flotante

- **Historia:** HU-02
- **Patrón EARS:** Estado
- **Requisito:** MIENTRAS el usuario está en una sección, el sistema DEBE mostrar el menú como una píldora blanca con sombra, flotando centrada sobre el borde inferior del contenido, con las tres secciones: la activa con su icono y su nombre en blanco sobre fondo turquesa pleno (solo el icono si su nombre no cabe en una línea, con su nombre para el lector de pantalla, A-15), las otras solo con el icono en tinta; CUANDO el usuario pulsa una sección, el sistema DEBE cambiar a ella como hasta ahora (restaurando lo que la sección guardaba) y mover el resalte con una animación corta; y las listas DEBEN terminar con un margen del alto de la píldora para que la última fila nunca quede debajo. CUANDO el teclado está abierto, el sistema DEBE ocultar la píldora y volver a mostrarla al cerrarse.

```gherkin
Escenario: RF-004 — cambiar de sección desde la píldora
  Dado que el usuario está en el traductor y la píldora muestra «Traductor» resaltado
  Cuando pulsa el icono del catálogo
  Entonces el resalte se desliza hasta «Catálogo», que pasa a mostrar su nombre, y el traductor queda solo con su icono
  Y la última categoría de la lista se puede pulsar sin que la píldora la tape
```

```gherkin
Escenario: RF-004 — el teclado oculta la píldora
  Dado que el usuario está en el catálogo
  Cuando enfoca el campo de búsqueda y aparece el teclado
  Entonces la píldora desaparece mientras el teclado está abierto y reaparece al cerrarlo
```

### RF-005: Botones

- **Historia:** HU-01
- **Patrón EARS:** Universal
- **Requisito:** El sistema DEBE ofrecer tres estilos de botón de texto, principal (relleno naranja con texto en tinta y sombra suave), secundario (relleno turquesa claro con texto turquesa pleno) y de contorno (borde turquesa pleno con fondo blanco), y un botón de icono cuadrado redondeado en cuatro variantes, neutro (blanco con icono en tinta), tonal (turquesa claro con icono turquesa pleno), relleno (turquesa pleno con icono en blanco) y de acento (naranja con icono en tinta); deshabilitado, un botón DEBE atenuarse sin cambiar de color. Las sombras DEBEN ser como las de los bocetos: difusas y desplazadas hacia abajo, en tinta muy transparente bajo las piezas blancas que flotan (los botones sobre el avatar, más marcada bajo pausar, la píldora del menú, el campo de búsqueda y su botón «Atrás», las tarjetas blancas) y en naranja bajo el botón principal y el lápiz; la escena del avatar, las tarjetas de categoría y la tarjeta «Acerca de» no llevan sombra (A-10), ni el botón principal donde su contenedor recortaría el halo: «Traducir» en la hoja de escritura y «Reintentar» en la tarjeta de error del escenario (A-14).

```gherkin
Escenario: RF-005 — el detalle de una seña
  Dado que el usuario abre el detalle de «mama»
  Cuando mira las acciones
  Entonces «Reproducir» es el botón principal naranja con el texto en tinta y «Usar en el traductor» el de contorno turquesa
```

### RF-006: Campos de texto

- **Historia:** HU-01
- **Patrón EARS:** Universal
- **Requisito:** El sistema DEBE mostrar el campo de búsqueda como una píldora blanca con sombra suave (A-10), icono de lupa y texto de ayuda en tinta atenuada, y el campo de escritura de la hoja del traductor con el mismo estilo, sin sombra; con el foco, el borde DEBE pasar a turquesa.

```gherkin
Escenario: RF-006 — enfocar la búsqueda
  Dado que el usuario está en el catálogo
  Cuando toca el campo de búsqueda
  Entonces el borde de la píldora pasa a turquesa y aparece el teclado
```

### RF-007: Color e icono por categoría

- **Historia:** HU-03
- **Patrón EARS:** Universal
- **Requisito:** El sistema DEBE mostrar las categorías del catálogo en una cuadrícula de dos columnas de tarjetas (de una sola cuando, con la letra y el ancho de ahora, algún nombre no cabe en dos líneas sin partir una palabra en media cuadrícula; A-11), cada una con el color y el icono fijos de la tabla siguiente, su nombre y su número de señas; una categoría que no esté en la tabla DEBE recibir el color turquesa claro y el icono genérico de seña. Los colores de categoría son cinco familias claras con su tono intenso para el icono: lila, cielo, sol, coral y lima, más rosa.

| Categoría | Color | Icono |
|-----------|-------|-------|
| Alfabeto | lila | «Aa» |
| Números | cielo | «12» |
| Saludos | sol | mano saludando |
| Preguntas y pronombres | lila | signo de interrogación |
| Familia | coral | dos personas |
| Cuerpo y salud | lima | corazón |
| Comida | rosa | cubiertos |
| Casa | sol | casa |
| Ropa | cielo | camiseta |
| Colores | coral | paleta de pintor |
| Animales | lima | huella |
| Naturaleza | lima | hoja |
| Tiempo | cielo | reloj |
| Lugares | sol | marcador de mapa |
| Colegio | lila | libro |
| Profesiones | rosa | maletín |
| Deportes y juegos | coral | balón |
| Religión | sol | estrella |
| Adjetivos | lila | chispa |
| Verbos | coral | flecha en movimiento |

```gherkin
Escenario: RF-007 — la cuadrícula de categorías
  Dado que el catálogo tiene las 20 categorías del motor
  Cuando el usuario abre el catálogo
  Entonces ve las tarjetas de dos en dos, Familia en coral con el icono de dos personas y «22 señas», y Alfabeto en lila con «Aa»
```

```gherkin
Escenario: RF-007 — una categoría nueva del motor
  Dado que el motor entrega un catálogo con la categoría «Transporte», que no está en la tabla
  Cuando el usuario abre el catálogo
  Entonces «Transporte» se muestra en turquesa claro con el icono genérico de seña
```

### RF-008: Filas y lo que suena

- **Historia:** HU-01
- **Patrón EARS:** Estado
- **Requisito:** MIENTRAS una seña suena, el sistema DEBE resaltar su fila con fondo naranja claro, un punto naranja y el botón de reproducir relleno de naranja con el icono en tinta; el resto de filas DEBEN llevar el botón de reproducir en turquesa claro y mostrar la glosa en peso negro con las palabras debajo en tinta atenuada.

```gherkin
Escenario: RF-008 — reproducir «mama»
  Dado que el usuario está en Familia
  Cuando pulsa reproducir en «mama»
  Entonces la fila de «mama» pasa a fondo naranja claro con el punto y el botón naranjas hasta que termina
```

### RF-009: Chips de palabras y de la frase

- **Historia:** HU-01
- **Patrón EARS:** Universal
- **Requisito:** El sistema DEBE mostrar las palabras que activan una seña como chips, la primera rellena de turquesa claro y las demás con borde; y las piezas de la frase del traductor como chips según su clase y, mientras la frase suena o está en pausa, según su avance: las palabras con seña ya signadas en turquesa claro, la que está sonando rellena de naranja con texto en tinta y las que aún no han sonado con borde; la deletreada siempre con borde discontinuo y las letras separadas por puntos, y la ignorada con borde y texto atenuado; sin una frase sonando ni en pausa, todas las palabras con seña van en turquesa claro; y mientras el avatar repite sola una palabra tocada (002 RF-012), sonando o en pausa, las demás DEBEN conservar el aspecto de la frase terminada y solo la repetida va como la que está sonando (A-13). Dentro de una palabra deletreada, la letra que está sonando DEBE resaltarse dentro del chip. El análisis previo de la hoja de escritura DEBE mostrar sus palabras con los mismos chips, según su clase (A-08).

```gherkin
Escenario: RF-009 — la franja del traductor durante una frase
  Dado que el usuario tradujo «Hola buenos días David»
  Cuando el avatar signa «buenos»
  Entonces «Hola» es un chip turquesa claro, «buenos» un chip naranja, «días» un chip con borde y «D·A·V·I·D» un chip de borde discontinuo
```

```gherkin
Escenario: RF-009 — repetir una palabra tocada
  Dado que el usuario tradujo «Hola buenos días David» y la frase terminó
  Cuando toca «buenos» y el avatar la signa
  Entonces «buenos» es un chip naranja, «Hola» y «días» siguen siendo chips turquesa claro y «D·A·V·I·D» un chip de borde discontinuo
  Y al terminar «buenos» vuelve a ser un chip turquesa claro
```

```gherkin
Escenario: RF-009 — el análisis previo de la hoja
  Dado que el usuario escribe «Hola David» en la hoja del traductor
  Cuando aparece el análisis previo
  Entonces «Hola» es un chip turquesa claro y «D·A·V·I·D» un chip de borde discontinuo
```

### RF-010: Escena del avatar

- **Historia:** HU-01
- **Patrón EARS:** Universal
- **Requisito:** El sistema DEBE pintar detrás del avatar una forma orgánica suave, turquesa clara en el traductor y del color claro de la sección en la cabecera del catálogo, que nunca tapa al avatar ni ocupa más que su rectángulo; en la franja compacta de la cabecera, la cara DEBE ir sobre un círculo turquesa claro.

```gherkin
Escenario: RF-010 — la escena en el traductor
  Dado que el avatar está listo en el traductor
  Cuando el usuario mira la pantalla
  Entonces detrás de Lucía hay una forma turquesa clara dentro del escenario y la lista o el fondo siguen viéndose alrededor
```

### RF-011: Tema oscuro con la misma identidad

- **Historia:** HU-04
- **Patrón EARS:** Estado
- **Requisito:** MIENTRAS el tema efectivo es oscuro, el sistema DEBE usar fondo verde azulado muy oscuro, superficies un tono más claras, textos en menta pálida, turquesa y naranja ajustados para mantener el contraste, y los colores de categoría atenuados sobre tarjetas oscuras con el icono en su tono claro. (A-03)

```gherkin
Escenario: RF-011 — el catálogo en oscuro
  Dado que el dispositivo está en tema oscuro y la app sigue al sistema
  Cuando el usuario abre el catálogo
  Entonces el fondo es verde azulado oscuro, las tarjetas de categoría conservan su color atenuado y los textos son menta pálida
```

### RF-012: Estados de carga, vacíos y avisos

- **Historia:** HU-01
- **Patrón EARS:** Universal
- **Requisito:** El sistema DEBE mostrar los indicadores de carga en turquesa, los mensajes de estado (sin resultados, motor no disponible, actualización obligatoria) con un icono grande, un título en peso negro y, cuando hay acción, el botón principal, y los avisos emergentes con fondo tinta y texto menta pálida.

```gherkin
Escenario: RF-012 — búsqueda sin resultados
  Dado que el usuario busca «xilófono»
  Cuando no hay ninguna seña
  Entonces ve el icono de lupa grande, el mensaje y el botón principal naranja «Traducir “xilófono”»
```

### RF-013: Pantallas de arranque

- **Historia:** HU-01
- **Patrón EARS:** Universal
- **Requisito:** El sistema DEBE mantener el splash y el logo tal como están, pintar la pantalla de actualización obligatoria y el error del motor con los componentes de esta identidad, y mostrar el marcador provisional de Ajustes como una pantalla con el título «Ajustes» y la tarjeta «Acerca de» de los bocetos (logo, nombre y versión de la app, y el aviso de que las señas están pendientes de validar con hablantes de LSP) hasta que la 005 construya la pantalla completa (A-06).

```gherkin
Escenario: RF-013 — actualización obligatoria
  Dado que la app arranca por debajo de la versión mínima
  Cuando se muestra la pantalla de actualización
  Entonces el logo es el de siempre y el botón de actualizar es el botón principal naranja
```

### RF-014: Iconografía

- **Historia:** HU-01
- **Patrón EARS:** Universal
- **Requisito:** El sistema DEBE usar iconos de trazo redondeado y grosor uniforme en toda la interfaz, en tinta sobre fondos claros y sobre naranja, y en blanco sobre turquesa pleno; los 20 iconos de categoría DEBEN ser propios, dibujados con ese mismo trazo y con la forma de la tabla de RF-007, y David los aprueba sobre una lámina antes de que entren en la app (A-05).

```gherkin
Escenario: RF-014 — los botones flotantes del traductor
  Dado que el usuario está en el traductor
  Cuando mira los botones de pausa, detener, repetir, velocidad y encuadre
  Entonces los cuatro iconos son de trazo redondeado del mismo grosor y la velocidad se lee como «1×»
```

### RF-015: Fuente que no carga

- **Historia:** HU-05
- **Patrón EARS:** No deseado
- **Requisito:** SI la tipografía propia no puede cargarse (archivo ausente o dañado), ENTONCES el sistema DEBE componer los textos con la familia sin remates del sistema conservando los mismos tamaños y pesos, sin fallar ni dejar textos en blanco.

```gherkin
Escenario: RF-015 — arranque sin la tipografía propia
  Dado que el archivo de la tipografía no se puede leer
  Cuando la app arranca
  Entonces todas las pantallas se muestran con la familia del sistema, con los mismos tamaños y pesos, y nada falla
```

## 5. Requisitos no funcionales

- **RNF-001 (Accesibilidad):** todo texto normal tiene un contraste de al menos 4,5:1 con su fondo y los textos grandes e iconos de al menos 3:1, en tema claro y oscuro (de ahí A-07: tinta sobre naranja y blanco solo sobre turquesa pleno); todo elemento pulsable mide al menos 48 dp; la píldora del menú anuncia cada sección con su nombre, su papel de pestaña y si está seleccionada.
- **RNF-002 (Tamaño):** la tipografía empaquetada (A-04) y los 20 iconos de categoría (A-05) añaden en conjunto menos de 400 KB al APK.
- **RNF-003 (Compatibilidad):** la identidad se ve completa en el moto g84 y en el teléfono de 5,5 pulgadas con el tamaño de letra del sistema al 130 %: ningún texto se recorta, la píldora cabe sin tocar los bordes y las tarjetas de categoría muestran el nombre en dos líneas como máximo.
- **RNF-004 (Transiciones):** el resalte de la píldora se mueve en 250 ms o menos y ningún cambio de aspecto añade fotogramas negros al avatar.

## 6. Casos límite

- Nombre de categoría largo («Preguntas y pronombres», «Deportes y juegos»): la tarjeta lo muestra en dos líneas sin recortar.
- Tamaño de letra del sistema al 200 %: los textos crecen, las píldoras y botones crecen con ellos y nada se superpone; la píldora del menú puede ocupar hasta el 90 % del ancho y, si el nombre de la sección activa no cabe en una línea, esta muestra solo su icono; los botones que flotan sobre el avatar pasan a una segunda columna si no caben en una (A-15); la cuadrícula de categorías pasa a una columna cuando un nombre no cabe en dos líneas en media cuadrícula (A-11); en la lista de una categoría, «Reproducir todo» baja bajo el título cuando a su lado no cabe la palabra más larga del título, y el recuento se ve siempre entero (A-12).
- Catálogo con más categorías que entradas en la tabla: las nuevas usan turquesa claro y el icono genérico.
- Tema oscuro con el avatar: la forma orgánica detrás de Lucía sigue siendo visible y el fondo transparente del motor deja ver la superficie oscura.
- Teclado abierto en el traductor con la hoja de escritura: la píldora no aparece encima de la hoja ni del teclado.
- Contraste en los tonos claros (turquesa claro, naranja claro, colores de categoría): el texto que va sobre ellos usa su tono oscuro, nunca blanco.

## 7. Fuera de alcance

- El splash y el logo, que se conservan sin cambios.
- Las pantallas de Ajustes, Acerca de, voz, imagen, historial, favoritos, práctica, primer arranque y consola (004 a 011): usarán estos componentes cuando se construyan.
- Ilustraciones o vídeos por seña; animaciones distintas de las especificadas.
- Un icono de la app nuevo.
- Disposiciones apaisadas o de tableta (constitución, solo vertical).

## 8. Aclaraciones

| ID | Pregunta | Decisión | Fecha |
|----|----------|----------|-------|
| A-01 | ¿Qué dirección visual sigue la app? | La B, «expresiva y lúdica», elegida por David entre tres propuestas sobre la página de bocetos del 2026-10-20 (traductor, catálogo con la cabecera expandida y compacta, detalle, ajustes y menús). | 2026-10-20 |
| A-02 | ¿Qué menú? | La píldora flotante (opción 1 de los bocetos): centrada sobre el borde inferior, la sección activa con icono y nombre sobre turquesa, las otras solo con icono (decisión de David, 2026-10-20). | 2026-10-20 |
| A-03 | ¿El tema oscuro entra en la 012? | Sí, con la misma identidad: paleta clara y oscura definidas a la vez y cada pantalla revisada en los dos temas (decisión de David, 2026-10-20). | 2026-10-20 |
| A-04 | ¿Cómo llega Nunito a la app? | Empaquetada en la app, con licencia abierta (OFL): funciona sin conexión y sin servicios de Google; si no carga, la familia del sistema (RF-015) (decisión de David, 2026-10-20). | 2026-10-20 |
| A-05 | ¿De dónde salen los iconos de las 20 categorías? | Se dibujan los 20 propios, de trazo redondeado y grosor uniforme, con las formas de la tabla de RF-007; David los aprobó sobre la lámina del lienzo de bocetos el 2026-10-20 (decisión de David, 2026-10-20). | 2026-10-20 |
| A-06 | ¿Qué pantallas restila la 012 además de componentes, traductor, catálogo y menú? | También las de arranque (actualización obligatoria y error del motor) y el marcador provisional de Ajustes con la tarjeta «Acerca de» de los bocetos; la pantalla completa de Ajustes llega con la 005 (decisión de David, 2026-10-20). | 2026-10-20 |
| A-07 | El naranja de los bocetos (#F2894A) con texto blanco da 2,5 a 1 y el turquesa del pelo de Lucía (#17B3A3) 2,6 a 1, por debajo del 4,5 a 1 de RNF-001. ¿Qué va encima de cada color? | Sobre el naranja vivo del boceto, el texto y los iconos van en tinta (6 a 1); se conserva el naranja. Los rellenos con texto o icono en blanco (botón de pausa, sección activa del menú, botón de icono relleno) usan el turquesa pleno (#0B7F74, 4,9 a 1) y el turquesa vivo queda decorativo (formas, anillos, adornos). RF-001, RF-004, RF-005, RF-008, RF-009 y RF-014 reescritos; hallazgo H-01 de la auditoría del plan; decisión de David, 2026-10-20. Cifras corregidas el 2026-10-22 con la fórmula de `MakiThemeContrastTest` (cuarta ronda de la certificación): el turquesa vivo con blanco da 2,6 a 1 y no 2,4, y la tinta sobre el naranja, 6 a 1 y no 7; la decisión no cambia. | 2026-10-20 |
| A-08 | El escenario de RF-009 pinta «días» con borde mientras suena «buenos», pero el requisito ponía toda palabra con seña en turquesa claro; y el análisis previo de la hoja pintaba las mismas clases con etiquetas. ¿El estilo depende solo de la clase? ¿El análisis previo usa chips? | Clase y avance, como el boceto: mientras la frase suena o está en pausa, lo ya signado en turquesa claro, lo que suena en naranja y lo que falta con borde; las deletreadas siempre con borde discontinuo y las ignoradas con borde y texto atenuado; sin frase sonando, todo lo que tiene seña en turquesa claro. El análisis previo usa los mismos chips, por clase. RF-009 reescrito, con un escenario nuevo; hallazgos de la segunda auditoría del plan; decisión de David, 2026-10-20. | 2026-10-20 |
| A-09 | El turquesa pleno de A-07 (#0B7F74) da 4,17 a 1 sobre el turquesa claro de los bocetos (#D7F3EF), y RF-005 pone texto turquesa pleno sobre turquesa claro (botón secundario y chips). ¿Qué cambia? | El turquesa pleno pasa a #0A766C, un punto más oscuro: 4,7 a 1 sobre el turquesa claro y 5,5 a 1 con blanco; el turquesa claro no cambia. Sustituye el valor que daba A-07; hallazgo de la segunda auditoría del plan; decisión de David, 2026-10-20. | 2026-10-20 |
| A-10 | Viendo la app junto a los bocetos, las sombras de los flotantes, la píldora y el buscador no se ven, pausar y encuadre no tienen esquina menor y el lápiz parece un círculo. ¿Cómo quedan? | Como los bocetos (`Main.dc.html`, `Catalogo.dc.html`, `Familia.dc.html`): sombra difusa desplazada hacia abajo, en tinta muy transparente, bajo los botones que flotan sobre el avatar (algo más marcada bajo pausar), la píldora del menú, el campo de búsqueda y su botón «Atrás» y las tarjetas blancas (la franja de la cabecera del catálogo); en naranja bajo el lápiz y el botón principal; sin sombra la escena, las tarjetas de categoría y la tarjeta «Acerca de». Pausar lleva pequeña la esquina inferior izquierda y encuadre la inferior derecha; el lápiz crece a 68 dp con la inferior derecha pequeña, para que no parezca un círculo. RF-003, RF-005 y RF-006 reescritos; decisión de David sobre capturas de los bocetos, 2026-10-21. | 2026-10-21 |
| A-11 | Al 200 % «Preguntas y pronombres» necesita tres líneas en media tarjeta (moto g84) y, en el teléfono de 5,5 pulgadas, «Profesiones» y «Naturaleza» no caben a lo ancho y se parten a media palabra; con dos líneas como máximo y puntos suspensivos, el nombre se recortaba. ¿Cómo queda la cuadrícula de categorías con la letra grande? | La cuadrícula pasa a una columna cuando, con la letra y el ancho de ahora, algún nombre no cabe en dos líneas sin partir una palabra en una tarjeta de media cuadrícula; al 100 % y al 130 % (RNF-003) siguen las dos columnas del boceto en el moto g84 y en el teléfono de 5,5 pulgadas. El nombre reserva siempre dos líneas, para que las tarjetas de una fila midan lo mismo, y nunca se recorta. Precisa RF-007 («dos columnas») y el caso límite de 200 %; hallazgo de la revisión del cierre; decidido por delegación de David, 2026-10-22, con su aprobación del 2026-10-24. | 2026-10-22 |
| A-12 | Con un nombre largo, la cabecera de la lista de una categoría perdía el recuento: el nombre ocupaba todo el ancho y el recuento se medía con 0 dp o se partía en vertical («Preguntas y pronombres», 42 señas, ya al 100 % en los dos teléfonos de referencia; hallazgo H-15 de la certificación). Al 200 %, junto a «Reproducir todo», el nombre se partiría a media palabra. ¿Cómo queda la cabecera? | Nombre y recuento van en un solo texto, como el `<h1>Familia <span>22</span></h1>` del boceto `Familia.dc.html`: el nombre en peso negro y, detrás, el recuento atenuado y más pequeño. Si el título no cabe en una línea, sigue en otra entre palabras, sin puntos suspensivos, y el recuento va tras la última palabra del nombre o en la línea siguiente, siempre entero. «Reproducir todo» va a la derecha del título mientras a su lado cabe la palabra más larga del título; si no, baja bajo el título, al principio. Medido con HarfBuzz, al 100 % y al 130 % el botón sigue al lado con las 20 categorías en el moto g84 y en el teléfono de 5,5 pulgadas; al 200 % baja en 8 categorías en el moto g84 y en 18 en el de 5,5 pulgadas. El lector sigue anunciando el título una sola vez («Preguntas y pronombres, 42 señas»). Precisa RNF-003 y el caso límite de 200 % en la cabecera de la lista. Decidido por delegación de David el 2026-10-22, con su aprobación del 2026-10-24. | 2026-10-22 |
| A-13 | Al tocar una palabra de la frase (002 RF-012), el motor responde a `PlaySpan` con el inicio de la frase entera y después el tramo de esa palabra, y la franja pintaba como ya signadas las palabras con seña anteriores y como pendientes (con borde) las posteriores, aunque solo suena la tocada; entre el inicio y el primer tramo, todas quedaban pendientes (hallazgo H-16 de la certificación). ¿Cómo se pinta la franja mientras se repite una palabra sola? | Mientras el avatar repite sola la palabra tocada, sonando o en pausa, las demás conservan el aspecto de la frase terminada (las de seña en turquesa claro, la deletreada con borde discontinuo, la ignorada atenuada) y solo la repetida va como la que suena, desde que el motor confirma su inicio y también antes de su primer tramo (naranja con texto en tinta; si es deletreada, sigue discontinua con su letra en curso resaltada). Al terminar, al detenerla, con «Repetir» o con «Traducir», todo vuelve al aspecto de siempre. También si el toque interrumpe una frase en curso (002 A-03): esa frase ya no sigue, así que lo que faltaba no se pinta pendiente. Si el motor rechaza la palabra tocada, lo que sonaba conserva su avance. Precisa RF-009, con un escenario nuevo. Decidido por delegación de David el 2026-10-22, con su aprobación del 2026-10-24. | 2026-10-22 |
| A-14 | RF-005 y A-10 ponen el halo naranja bajo el botón principal y solo dejan sin sombra la escena del avatar, las tarjetas de categoría y la tarjeta «Acerca de», pero el plan (D-04) se lo quita a dos botones principales: «Traducir», al final de la hoja de escritura del traductor, y «Reintentar», en la tarjeta de error del escenario (hallazgo de la tercera ronda de la certificación). ¿Llevan halo? | No, porque su contenedor lo recortaría: la hoja de escritura se desplaza y corta lo que se pinta fuera de su contenido, y la tarjeta de error recorta lo que lleva a su forma, así que del halo solo quedaría un borde naranja cortado en seco. Los dos conservan el resto del principal (relleno naranja, texto en tinta y esquina protagonista) y van sin halo (`elevated = false` en «Traducir» y `actionElevated = false` en la tarjeta de error); cualquier otro botón principal lo lleva. Precisa RF-005 y A-10. Decidido por delegación de David el 2026-10-22, con su aprobación del 2026-10-24. | 2026-10-22 |
| A-15 | Con la letra al 200 % en un teléfono estrecho y cinco secciones (009), el nombre de la sección activa no cabe en la píldora y los botones que flotan sobre el avatar se pisaban (009 A-16). ¿Qué muestra la píldora y dónde van los botones? | La sección activa muestra solo su icono cuando su nombre no cabe en una línea, y su nombre queda para el lector de pantalla; lo decide la medida del nombre en el ancho que dejan las demás, no un tamaño de letra. Los botones sobre el avatar conservan su tamaño y pasan a una segunda columna en vez de encogerse o pisarse. RF-004 y el caso límite del 200 % lo recogen. Decidido por David Bernardo el 2026-10-24. | 2026-10-24 |

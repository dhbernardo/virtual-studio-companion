# Especificación 003: Catálogo de señas

> **Estado:** Aprobado
> **Creada:** 2026-10-18 · **Carpeta:** `specs/003-catalogo-de-senas/`

## 1. Contexto y objetivo

El motor trae un catálogo de 859 señas en 20 categorías (alfabeto, números, saludos, familia, comida, verbos…), cada una con su glosa, las palabras que la activan y su duración, más una nota por categoría que recuerda que las señas están pendientes de validar con hablantes de LSP. La app lo expone como la sección Catálogo: categorías, listas, búsqueda y detalle, con el avatar en la cabecera de la lista para reproducir cualquier seña o una categoría entera en el sitio. El catálogo viaja empaquetado en la app y se sustituye por el del motor cuando este trae una versión distinta, sin publicar una app nueva.

Usa del motor las órdenes `Play`, `Stop`, `SetFraming`, `SetBackground` y `GetCatalog`, y los eventos `ready` (versión), `catalog`, `catalogChunk`, `started`, `span`, `completed`, `stopped` y `error`.

## 2. Actores

- **Usuario:** quiere saber qué señas existen y verlas una a una o por tema.
- **Motor del avatar:** reproduce señas y entrega el catálogo vigente y su versión.
- **Responsable del producto:** publica catálogos nuevos a través del proyecto Unity.

## 3. Historias de usuario

- **HU-01 (P1):** Como usuario, quiero ver las categorías y cuántas señas tiene cada una, para explorar el vocabulario.
- **HU-02 (P1):** Como usuario, quiero ver las señas de una categoría y reproducir una con el avatar sin salir de la lista, para aprenderlas en contexto.
- **HU-03 (P1):** Como usuario, quiero buscar una seña por una palabra, para saber si existe y cómo se hace.
- **HU-04 (P2):** Como usuario, quiero ver el detalle de una seña (glosa, palabras que la activan, duración, categoría y nota), para entender cuándo se usa.
- **HU-05 (P2):** Como usuario, quiero reproducir todas las señas de una categoría seguidas, para repasarlas.
- **HU-06 (P2):** Como usuario, quiero que el catálogo esté al día con el del motor, para no ver señas que faltan o que sobran.
- **HU-07 (P3):** Como usuario, quiero llevar una palabra del catálogo al traductor, para usarla en una frase.

## 4. Requisitos funcionales

### RF-001: Lista de categorías

- **Historia:** HU-01
- **Patrón EARS:** Universal
- **Requisito:** El sistema DEBE mostrar las categorías en su orden oficial con nombre y número de señas, disponibles sin red y antes de que el motor esté listo, a partir del catálogo guardado.

```gherkin
Escenario: RF-001 — categorías sin red y sin motor
  Dado que la app acaba de instalarse, el teléfono está en modo avión y el motor aún carga
  Cuando el usuario abre Catálogo
  Entonces ve 20 categorías, la primera «Alfabeto» con «29 señas» y la última «Verbos» con «130 señas»
```

### RF-002: Señas de una categoría

- **Historia:** HU-02
- **Patrón EARS:** Evento
- **Requisito:** CUANDO el usuario abre una categoría, el sistema DEBE listar sus señas ordenadas alfabéticamente por glosa, mostrando la glosa, hasta tres palabras que la activan (y «+n» si hay más) y un botón de reproducir.

```gherkin
Escenario: RF-002 — abrir Familia
  Dado el catálogo empaquetado
  Cuando el usuario abre «Familia»
  Entonces ve 22 señas ordenadas, y «mamá» muestra sus palabras y un botón «Reproducir»
```

### RF-003: Reproducir una seña en el sitio

- **Historia:** HU-02
- **Patrón EARS:** Evento
- **Requisito:** CUANDO el usuario pulsa reproducir en una seña y el motor está listo, el sistema DEBE enviar al motor la palabra de la seña con la que el motor la signa (la primera que no parte, con la tilde con la que la signa; A-25), resaltar esa fila como «reproduciendo» hasta que el motor avise el fin, y mantener visible el escenario del avatar. El escenario es la cabecera del avatar de RF-014.

```gherkin
Escenario: RF-003 — reproducir «mamá»
  Dado que el motor está listo y la lista de Familia está abierta
  Cuando el usuario pulsa reproducir en «mamá»
  Entonces el motor recibe la palabra «mamá», la fila queda resaltada y el avatar la signa en la cabecera, encima de la lista
  Y al terminar la fila deja de estar resaltada
```

### RF-004: Reproducción con el motor no disponible

- **Historia:** HU-02
- **Patrón EARS:** Estado
- **Requisito:** MIENTRAS el motor no esté listo o esté en error, el sistema DEBE mantener deshabilitados los botones de reproducir con el motivo visible y permitir navegar y buscar con normalidad.

```gherkin
Escenario: RF-004 — catálogo con el motor cargando
  Dado que el motor aún carga
  Cuando el usuario abre «Comida»
  Entonces ve las 75 señas, los botones de reproducir están deshabilitados y se lee «El avatar se está preparando»
```

### RF-005: Búsqueda

- **Historia:** HU-03
- **Patrón EARS:** Evento
- **Requisito:** CUANDO el usuario escribe al menos 2 caracteres en la búsqueda (contados en el texto que se busca, A-30), el sistema DEBE mostrar las señas cuya glosa o palabras contengan el texto, sin distinguir mayúsculas ni tildes, agrupadas por categoría, en menos de 200 ms.

```gherkin
Escenario: RF-005 — buscar «mama»
  Dado el catálogo empaquetado
  Cuando el usuario escribe «mama»
  Entonces aparece «mamá» bajo «Familia» en menos de 200 ms
```

### RF-006: Sin resultados

- **Historia:** HU-03
- **Patrón EARS:** No deseado
- **Requisito:** SI la búsqueda no encuentra ninguna seña, ENTONCES el sistema DEBE mostrar «No hay una seña llamada “texto” en el catálogo» y la acción «Traducir “texto”», que lleva el texto al traductor (A-31).

```gherkin
Escenario: RF-006 — buscar «xilófono»
  Dado el catálogo empaquetado
  Cuando el usuario escribe «xilófono»
  Entonces ve «No hay una seña llamada “xilófono” en el catálogo» y la acción «Traducir “xilófono”»
  Y al pulsarla el traductor se abre con «xilófono» en el campo
```

### RF-007: Detalle de una seña

- **Historia:** HU-04
- **Patrón EARS:** Evento
- **Requisito:** CUANDO el usuario abre una seña, el sistema DEBE mostrar su glosa, su categoría, todas las palabras que la activan, su duración a 1×, la nota de validación de su categoría y los botones «Reproducir» y «Usar en el traductor».

```gherkin
Escenario: RF-007 — detalle de «mucho»
  Dado la seña «mucho» de «Preguntas y pronombres»
  Cuando el usuario la abre
  Entonces ve la glosa, la categoría, las palabras «mucho, muchos, mucha, muchas, muy, bastante», «0,8 s» y la nota de la categoría
```

### RF-008: Reproducir una categoría entera

- **Historia:** HU-05
- **Patrón EARS:** Evento
- **Requisito:** CUANDO el usuario pulsa «Reproducir todo» en una categoría con el motor listo, el sistema DEBE encolar sus señas en orden, resaltar la que suena, mostrar «n de m» y ofrecer «Detener», que vacía la cola.

```gherkin
Escenario: RF-008 — reproducir Colores
  Dado que el motor está listo y la categoría Colores tiene 12 señas
  Cuando el usuario pulsa «Reproducir todo»
  Entonces el avatar signa las 12 seguidas, la fila en curso se resalta y se lee «3 de 12» al llegar a la tercera
  Y al pulsar «Detener» el avatar vuelve al reposo y no suena ninguna más
```

### RF-009: Sincronizar con la versión del motor

- **Historia:** HU-06
- **Patrón EARS:** Evento
- **Requisito:** CUANDO el motor avisa que está listo con una versión de catálogo distinta a la guardada, el sistema DEBE pedirle el catálogo completo, reemplazar el guardado al recibirlo, seguir mostrando el anterior mientras tanto y reflejar la versión nueva en «Acerca de».

```gherkin
Escenario: RF-009 — el motor trae una versión nueva
  Dado que el catálogo guardado es la versión «dbc15dc9» y el motor avisa listo con «e41a07b2»
  Cuando el motor entrega el catálogo nuevo
  Entonces las listas pasan a mostrar el catálogo «e41a07b2» y la versión guardada pasa a ser «e41a07b2», la que mostrará «Acerca de» (005 RF-004, A-20)
```

### RF-010: Fallo al sincronizar

- **Historia:** HU-06
- **Patrón EARS:** No deseado
- **Requisito:** SI el motor no entrega el catálogo o el contenido no se puede interpretar, ENTONCES el sistema DEBE conservar el catálogo anterior, registrar un error no fatal y volver a intentarlo en el siguiente arranque.

```gherkin
Escenario: RF-010 — catálogo ilegible
  Dado que el motor avisa una versión nueva y entrega un contenido inválido
  Cuando la app intenta aplicarlo
  Entonces el catálogo anterior sigue en uso, se registra un error no fatal y el usuario no ve ningún error
```

### RF-011: Catálogo empaquetado con la app

- **Historia:** HU-06
- **Patrón EARS:** Universal
- **Requisito:** El sistema DEBE incluir en la app el catálogo del motor con el que se compiló, de modo que la primera versión mostrada coincida con la del módulo Unity sincronizado, y DEBE existir un comando que lo copia desde el repositorio Unity y falla si la versión no coincide con la del módulo.

```gherkin
Escenario: RF-011 — primera apertura sin sincronizar
  Dado una instalación nueva con el módulo Unity de la versión «dbc15dc9»
  Cuando el usuario abre Catálogo antes de que el motor esté listo
  Entonces ve el catálogo «dbc15dc9» y, cuando el motor avisa listo, no hace falta sincronizar
```

### RF-012: Llevar una palabra al traductor

- **Historia:** HU-07
- **Patrón EARS:** Evento
- **Requisito:** CUANDO el usuario pulsa «Usar en el traductor» en una seña, el sistema DEBE abrir el traductor con la hoja de escritura abierta y la palabra que «Reproducir» envía al motor para esa seña (RF-003, A-25) añadida al final del borrador que hubiera, separada por un espacio, sin traducir todavía.

```gherkin
Escenario: RF-012 — añadir «mamá» al traductor
  Dado que el traductor contiene «Hola»
  Cuando el usuario pulsa «Usar en el traductor» en «mamá»
  Entonces el traductor se abre con la hoja de escritura abierta y «Hola mamá» en el campo, sin reproducir todavía
```

### RF-013: Medición de uso

- **Historia:** HU-02
- **Patrón EARS:** Evento
- **Requisito:** CUANDO se reproduce una seña o una categoría con la analítica activa, el sistema DEBE registrar el identificador de la seña o de la categoría y el origen (lista, detalle, todo), y CUANDO se busca (cada consulta asentada que llega al mínimo de RF-005, A-33 y A-34), solo la longitud del texto buscado.

```gherkin
Escenario: RF-013 — evento de seña reproducida
  Dado que la analítica está activa
  Cuando el usuario reproduce «mamá» desde la lista
  Entonces se registra un evento con sign_id «mama», category_id «family» y origen «list» (A-21)
```

### RF-014: Cabecera del avatar

- **Historia:** HU-02
- **Patrón EARS:** Estado
- **Requisito:** MIENTRAS el usuario está en el catálogo, el sistema DEBE mostrar el avatar como cabecera de la lista, sin superponerse a ninguna fila, con dos estados: expandida (el avatar a todo el ancho con el 40 % del alto del área del catálogo y encuadre de torso) y compacta (la cara del avatar en un círculo de 56 dp dentro de una franja de al menos 64 dp, que crece con la letra grande del sistema para que nada se recorte, A-19). Bajo el avatar, o como toda la cabecera en el estado compacto, va una franja con el estado del motor o la seña en curso, «n de m» cuando suena una categoría, «Detener» (A-07) y un botón para plegar o desplegar. La cabecera DEBE encogerse al desplazar la lista hacia arriba y crecer al desplazarla hacia abajo desde el principio, pegándose al estado más cercano al soltar, y cambiar también con el botón o tocando la cara.

```gherkin
Escenario: RF-014 — plegar la cabecera desplazando la lista
  Dado que el catálogo muestra Familia con la cabecera expandida
  Cuando el usuario desplaza la lista hacia arriba
  Entonces la cabecera se encoge hasta la franja con la cara del avatar, el estado y «Detener», y la lista ocupa el resto
  Y al desplazarla hacia abajo desde el principio la cabecera vuelve a expandirse con el avatar de torso
```

### RF-015: Expansión al reproducir y pliegue al buscar

- **Historia:** HU-02
- **Patrón EARS:** Evento
- **Requisito:** CUANDO se reproduce una seña o una categoría con la cabecera compacta, el sistema DEBE expandirla antes de que empiece la seña y dejarla expandida al terminar; y CUANDO el usuario enfoca el campo de búsqueda, el sistema DEBE compactarla para dejar sitio al teclado y a los resultados, sin volver a expandirla sola al cerrarse el teclado.

```gherkin
Escenario: RF-015 — reproducir con la cabecera compacta
  Dado que el usuario plegó la cabecera
  Cuando pulsa reproducir en «mamá»
  Entonces la cabecera se expande y el avatar signa «mamá» con la fila resaltada
  Y al terminar la cabecera sigue expandida
```

### RF-016: Memoria de la cabecera y continuidad del avatar

- **Historia:** HU-02
- **Patrón EARS:** Universal
- **Requisito:** El sistema DEBE recordar si la cabecera estaba expandida o compacta y restaurarlo al volver al catálogo y al reabrir la app (la primera vez, expandida); el detalle de una seña DEBE abrirse con la cabecera expandida y, al volver a la lista, recuperar el estado que esta tenía; el avatar DEBE ser el mismo en todas las secciones, de modo que al entrar al catálogo pase de la sección completa al rectángulo de la cabecera con una animación corta y sin fotogramas negros, y al volver al traductor haga el camino inverso sin perder lo que estaba signando.

```gherkin
Escenario: RF-016 — volver al catálogo tras reabrir la app
  Dado que el usuario dejó la cabecera compacta y cerró la app
  Cuando abre la app y entra al catálogo
  Entonces el avatar se desplaza desde la sección completa hasta la cara de la franja sin que se vea negro
  Y al abrir el detalle de «mamá» la cabecera se expande
```

## 5. Requisitos no funcionales

- **RNF-001 (Rendimiento):** la lista de la categoría más grande (130 señas) se desplaza sin saltos y la búsqueda responde en menos de 200 ms sobre 859 señas.
- **RNF-002 (Accesibilidad):** cada botón de reproducir anuncia «Reproducir seña X»; la fila en curso se distingue por color y por un punto que el lector anuncia como «Reproduciendo» (012 RF-008, A-22).
- **RNF-003 (Tamaño):** el catálogo empaquetado ocupa menos de 300 KB.
- **RNF-004 (Privacidad):** el texto buscado nunca se envía a analítica ni a registros.
- **RNF-005 (Accesibilidad):** el botón de la cabecera se anuncia como «Ocultar avatar» u «Mostrar avatar» según el estado, la franja anuncia la seña en curso y «n de m», y ningún botón de reproducir queda tapado por el avatar.
- **RNF-006 (Transiciones):** al cambiar de sección o de estado de la cabecera, una grabación de pantalla a 15 fotogramas por segundo no muestra ningún fotograma con negro en la zona del avatar.

## 6. Casos límite

- Seña sin palabras que la activen: se muestra pero su botón de reproducir queda deshabilitado.
- Glosas y palabras con guion bajo (`frente_cuerpo`, `mi_posesivo`, `pasta_dental`): se muestran con espacio en lugar de guion bajo, el título y también las palabras de la fila y del detalle (A-29); se reproduce una palabra de la seña, la primera que el motor no parte (A-25), no la glosa; la búsqueda las encuentra por el título que se ve (A-26); una palabra con guion bajo escrita en el traductor, con espacio o con guion bajo, no lleva a su seña porque el motor la parte (limitación conocida del motor, A-25 y A-32).
- Señas numéricas («0» a «9», «10»): se reproducen con su palabra («10» o «diez»).
- Categoría vacía en un catálogo nuevo: se muestra con «0 señas» y sin botón «Reproducir todo».
- El motor cambia de versión mientras suena una categoría: la cola termina con el catálogo viejo y el nuevo se aplica después.
- Búsqueda con tildes y mayúsculas («MAMÁ», «mama») devuelve lo mismo.
- Búsqueda de un carácter: no busca; de 2 caracteres o más: sí, contados en el texto que se busca, con el guion bajo como un espacio y sin los espacios de los extremos («m_», «_a» y «__» no buscan, como «m »; A-30).
- Detener desde otra sección (traductor) mientras suena la categoría: la cola se vacía igualmente.
- El catálogo del motor llega en varios trozos: se aplica solo cuando están todos.
- Un catálogo nuevo retira la seña abierta en el detalle: la pantalla vuelve a su categoría o, si también desapareció, a la lista; la búsqueda abierta se repite y lo retirado deja de aparecer y de poder reproducirse (A-23).
- La lista es más corta que la pantalla (Colores, 12 señas): la cabecera se pliega y despliega igualmente al desplazar.
- Un gesto deja la cabecera a medias: al soltar se pega al estado más cercano; el encuadre del motor solo cambia al llegar a un estado.
- El teclado de búsqueda se abre: la cabecera se compacta; el teclado tapa el final de la lista, nunca el avatar.
- El motor no está listo al entrar al catálogo: expandida, la cabecera muestra el indicador de carga de 001 en el rectángulo del avatar; compacta, la franja dice «El avatar se está preparando»; si el motor falla, la cabecera se expande para que quepa «Reintentar» (detalle fijado en la puerta 2 del 2026-10-20).

## 7. Fuera de alcance

- Favoritos de señas (008): el botón de favorito llega con esa funcionalidad.
- Práctica o cuestionarios (009).
- Imágenes o vídeos de cada seña: solo el avatar.
- Descargar catálogos desde internet: el único origen es el motor.
- Editar, proponer o reportar señas desde la app.
- Mostrar la descripción técnica de la seña (formas de mano, ubicaciones).
- Alturas intermedias o ajustables de la cabecera: solo dos estados.
- Ventana flotante del avatar, sobre la lista o sobre otras apps: la de la primera versión de esta especificación se retiró (A-16).

## 8. Aclaraciones

| ID | Pregunta | Decisión | Fecha |
|----|----------|----------|-------|
| A-01 | ¿Reproducir en el sitio o saltar al traductor? | En el sitio, con el escenario visible; «Usar en el traductor» es una acción aparte (decisión de David, 2026-10-18). | 2026-10-18 |
| A-02 | ¿Qué se envía al motor para reproducir una seña? | La primera palabra que la activa, no la glosa (hay glosas que no son palabras, como `mi_posesivo`). Revisada por A-25: la primera que el motor no parte, con la tilde con la que el motor la signa. | 2026-10-18 |
| A-03 | ¿Cómo llega el catálogo empaquetado a la app? | Un script de la app (`scripts/sync_catalog.py`) lo copia desde `docs/android/catalog.json` del repositorio Unity (ruta configurable) a los recursos de la app y comprueba que su versión coincide con la del módulo sincronizado; sin cambios en Unity (decisión de David, 2026-10-18). | 2026-10-18 |
| A-04 | ¿Tope al reproducir una categoría entera? | Sin tope: la cola admite las 130 señas de Verbos; «Detener» la vacía. | 2026-10-18 |
| A-05 | Con la hoja de escritura de 002, ¿qué hace «Usar en el traductor»? | Abre el traductor con la hoja abierta y la palabra añadida al final del borrador, sin traducir (decisión de David, 2026-10-19). «Traducir “texto”» de RF-006 hace lo mismo con el texto buscado: si el borrador tenía «Hola», queda «Hola xilófono». | 2026-10-19 |
| A-06 | Tras reproducir una seña en el catálogo, ¿qué frase muestra la franja del traductor al volver? | Lo último que signó el avatar (el motor es la fuente de verdad, como en 002 RF-017); «Repetir» repite esa seña. Sin cambios en 002 (decisión de David, 2026-10-19). | 2026-10-19 |
| A-07 | ¿Qué controles lleva el avatar en el catálogo? | Solo «Detener»; la velocidad y el encuadre se cambian en el traductor y se aplican también aquí (decisión de David, 2026-10-19). | 2026-10-19 |
| A-08 | ¿La ventana del avatar recuerda dónde se dejó? | Sí: posición, tamaño y si está minimizada se guardan en preferencias y se restauran al volver al catálogo y al reabrir la app; al cambiar de sección el avatar se anima hasta ese rectángulo (decisión de David, 2026-10-19). Sustituida por A-16. | 2026-10-19 |
| A-09 | ¿Cómo se dispone el avatar en el catálogo? | Ventana flotante sobre la lista con un único anfitrión del avatar para toda la app y la superficie de Unity encima de la ventana con fondo transparente, según la prueba de viabilidad `spike/avatar-flotante.md` (opción 1): readjuntar la superficie entre secciones deja el escenario negro y con la superficie debajo no se ve la lista detrás y hay franjas negras en la transición. Revisa D-18 y D-21 de la 002 (anotado allí como A-19); decisión de David, 2026-10-19. | 2026-10-19 |
| A-10 | Con la superficie encima, ¿dónde van los flotantes y el lápiz del traductor? | En un `Popup` sobre el avatar, en el mismo sitio y siempre visibles (decisión de David, 2026-10-19); el velo de carga de 001 A-12 deja de hacer falta porque la superficie sin pintar es transparente. | 2026-10-19 |
| A-11 | ¿Qué tamaños tiene la ventana? | Medio (55 % del ancho, torso) y grande (85 %, cuerpo entero), más la burbuja al minimizar; el pequeño del 30 % queda fuera (decisión de David, 2026-10-19). Sustituida por A-16. | 2026-10-19 |
| A-12 | RF-014 liga el encuadre al tamaño de la ventana y A-07 dice que el encuadre del traductor se aplica también en el catálogo: ¿cuál manda? | En el catálogo manda el tamaño: medio pide al motor encuadre de torso, grande cuerpo entero y la burbuja la cara, sin tocar la preferencia de encuadre de 002; al salir del catálogo se restaura el encuadre guardado. A-07 queda para la velocidad (la del traductor se aplica también aquí) y para que la ventana solo lleve «Detener». Hallazgo de la auditoría del plan; aprobada por David el 2026-10-19. Adaptada por A-16: la cabecera expandida pide torso y la compacta la cara. | 2026-10-19 |
| A-13 | ¿Qué muestra la burbuja de RF-015? | El avatar en vivo encuadrado a la cara dentro de un cuadrado de 56 dp sobre un círculo del color de superficie: la superficie del motor sigue viva (nunca se readjunta) y solo cambia de tamaño. Aprobada por David el 2026-10-19. Sustituida por A-16: la cara vive en la franja compacta con las mismas medidas. | 2026-10-19 |
| A-14 | Las glosas y las palabras del catálogo `dbc15dc9` no llevan tildes (`mama`, `madre`, `mami`), aunque el contrato del motor promete glosas con tildes. ¿Qué muestra la app? | Los textos tal cual llegan; la búsqueda normaliza tildes y mayúsculas, así que «mamá» encuentra `mama` (RF-005). Donde los escenarios dicen «mamá», el texto real hoy es «mama» y las pruebas usan el texto real. Seguimiento en Rimaq: que el generador del catálogo conserve las tildes; al llegar, la app las mostrará sin cambios. Aprobada por David el 2026-10-19. | 2026-10-19 |
| A-15 | ¿Qué pasa cuando la ventana no cabe en el área disponible (teclado de búsqueda abierto con el tamaño grande, o pantalla apaisada)? | Se reduce en proporción hasta caber (misma relación de 1,25 entre alto y ancho), nunca por debajo del tamaño de la burbuja, y recupera su tamaño al cerrarse el teclado o al volver a vertical; el encuadre sigue siendo el de su tamaño nominal. Hallazgo de la auditoría del plan; aprobada por David el 2026-10-19. Sustituida por A-16. | 2026-10-19 |
| A-16 | La ventana flotante aprobada en A-08, A-11, A-13 y A-15 resultó intrusiva en el teléfono: tapa filas, necesita asa, esquinas, tamaños y burbuja, y nada puede pintarse sobre ella. ¿Cómo se dispone el avatar? | Como cabecera colapsable de la lista (RF-014 a RF-016 reescritas): dos estados, expandida (40 % del alto del área, torso) y compacta (la cara en una franja de 64 dp), que cambian con el desplazamiento de la lista, con un botón o solos (se expande al reproducir, se compacta al buscar); al terminar una seña se queda expandida; se recuerda el último estado y la primera vez entra expandida; el detalle abre expandida. Sin superposición ninguna, el catálogo no necesita `Popup` ni acciones de accesibilidad a medida. A-09 y A-10 siguen vigentes (anfitrión único, superficie encima, `Popup` del traductor). Propuesta tras la evidencia de T30; decisiones de David del 2026-10-20 sobre alto, cierre, memoria y detalle; enmienda aprobada por David el 2026-10-20. | 2026-10-20 |
| A-17 | ¿Debe el catálogo (y la app) funcionar en apaisado? | No: la app se bloquea en vertical para todas las secciones (decisión de David, 2026-10-20, propuesta como regla de la constitución y límite de AGENTS.md; la 001 recibe la aclaración correspondiente). El catálogo no define disposición apaisada; lo medido en T30 sobre el apaisado queda como histórico. Aprobada por David el 2026-10-20. | 2026-10-20 |
| A-18 | La 012 (RF-007) pasa las categorías a tarjetas que muestran el recuento como «22 señas». ¿Cómo queda el recuento en la 003? | En la cuadrícula, «n señas» con plural («1 seña», «0 señas»); se reescriben el escenario de RF-001 y el caso límite de la categoría vacía. Lo construye el bloque 3 de la 012 (su T37), que adapta las pruebas que leen el formato anterior. Decisión de David, 2026-10-20. | 2026-10-20 |
| A-19 | La franja compacta mide 64 dp, y con la letra del sistema al 130 % un nombre de seña largo no cabe en una línea; al 200 % no caben ni el título ni «n de m», mientras la 012 (RNF-003 y caso límite del 200 %) pide que nada se recorte ni se superponga. ¿Crece la franja? | Sí: mide al menos 64 dp y crece con la letra grande para que nada se recorte; con la letra por defecto no cambia nada. RF-014 reescrito; hallazgo de la tercera auditoría del plan 012; decisión de David, 2026-10-20. | 2026-10-20 |
| A-20 | RF-009 pide reflejar la versión nueva del catálogo en «Acerca de», pero la 003 no tiene esa pantalla: el marcador provisional de Ajustes solo muestra el nombre y la versión de la app. ¿Quién muestra la versión del catálogo? | La 005 en su RF-004 («Catálogo de señas dbc15dc9»), leyendo `SignCatalogRepository.version` con un caso de uso, como ya preveía el plan (§4, RF-009). En la 003, RF-009 se cumple con la versión guardada: su escenario comprueba que pasa a ser la nueva en lugar de mirar «Acerca de», y esa parte del requisito queda para 005 RF-004. Decidido por delegación de David, 2026-10-22, con su aprobación del 2026-10-24. | 2026-10-22 |
| A-21 | RF-013 nombra el origen en español («lista, detalle, todo») y su escenario espera el origen «lista». ¿Qué valor se registra? | El identificador en inglés, como el resto de parámetros de analítica: en `sign_played`, `origin` es `list` (una fila de la lista de una categoría o de los resultados de búsqueda) o `detail` (el detalle). «Todo» no es un origen sino su propio evento, `category_played`, con `category_id`. El escenario de RF-013 pasa a esperar «list». Decidido por delegación de David, 2026-10-22, con su aprobación del 2026-10-24. | 2026-10-22 |
| A-22 | Desde 012 RF-008 la fila en curso lleva un punto naranja, no un icono, y RNF-002 sigue diciendo «por color y por un icono». ¿Qué distingue la fila en curso? | El color (fondo naranja claro y botón de reproducir naranja) y el punto, que el lector anuncia como «Reproduciendo»; RNF-002 se reescribe así. Decidido por delegación de David, 2026-10-22, con su aprobación del 2026-10-24. | 2026-10-22 |
| A-23 | ¿Qué pasa con la vista abierta cuando un catálogo nuevo (RF-009) retira la seña del detalle o su categoría, o con la búsqueda abierta? ¿Y adónde lleva «atrás» desde un detalle abierto desde la búsqueda si el usuario borró la consulta con la X? | El detalle de una seña retirada se cierra como con «atrás»: a su categoría o, si también desapareció, a la lista de categorías (también al restaurar un detalle guardado); con la base aún vacía se espera a la siembra. La búsqueda abierta se repite con el catálogo nuevo y una seña retirada deja de aparecer y de reproducirse. «Atrás» desde un detalle nunca lleva a una categoría retirada ni a una búsqueda sin consulta: lleva a las categorías. Caso límite nuevo en §6; hallazgo de la certificación. Decidido por delegación de David, 2026-10-22, con su aprobación del 2026-10-24. | 2026-10-22 |
| A-24 | Una búsqueda con espacio («no sé»), ¿puede casar con el final de una palabra y el principio de la siguiente de la misma seña? | No: el texto tiene que estar dentro de la glosa o de una sola palabra (RF-005 tal cual), y una glosa o palabra de varias palabras («por favor») se encuentra entera. Con el catálogo `dbc15dc9`, «no sé» encontraba `senos` por «seno seno», «lo sé» `facil` y «la escuela» `colegio`; ya no. Hallazgo de la certificación. Decidido por delegación de David, 2026-10-22, con su aprobación del 2026-10-24. | 2026-10-22 |
| A-25 | Con el motor real, 7 de las 859 señas del catálogo `dbc15dc9` no se signan al pulsar «Reproducir»: la app envía la primera palabra tal como la escribe el catálogo, sin tilde (A-02, A-14), y el lematizador del motor deletrea «el», «tu», «si», «que» (Preguntas y pronombres) y «te» (Comida) y lleva «como» a «comer», y su analizador parte `frente_cuerpo` (Cuerpo y salud) por el guion bajo; mientras tanto la fila dice «Reproduciendo» (hallazgo H-16 de la certificación). ¿Qué se envía? | Revisa A-02: la primera palabra de la seña que el motor no parte (sin espacios, signos ni guion bajo) o, si las parte todas, la primera; y si es una de las que el motor deletrea o lleva a otro lema sin tilde («el», «tu», «si», «mas», «se», «te», «de», «aun», «que», «como», sin distinguir mayúsculas), con la tilde con la que la signa («él», «tú», «sí», «más», «sé», «té», «dé», «aún», «qué», «cómo»), que el motor lleva a la seña de esa glosa. Vale también para «Reproducir todo» (RF-008) y para «Usar en el traductor» (RF-012), que añade esa misma palabra al borrador. Las reglas copian `SpanishLemmatizer.cs` y `SignTextParser.cs` de Rimaq, y una prueba recorre con ellas el catálogo empaquetado. `frente_cuerpo` queda como limitación conocida: su única palabra lleva guion bajo y ningún texto llega a ella; seguimiento en Rimaq. El traductor envía el texto del usuario tal cual («él» se signa y «el» se deletrea, como decide el motor). Decidido por delegación de David el 2026-10-22, con su aprobación del 2026-10-24. | 2026-10-22 |
| A-26 | La lista y el detalle muestran la glosa con el guion bajo como espacio («frente cuerpo» para `frente_cuerpo`), y el catálogo `dbc15dc9` escribe con guion bajo 19 entradas de 18 señas (la glosa `frente_cuerpo` y 18 palabras, como `pasta_dental`, `servicio_higienico` o `jardin_infancia`). Buscar «frente cuerpo» decía que no hay ninguna seña y que el avatar la deletrearía (hallazgo H-17 de la certificación). ¿Encuentra la búsqueda el título que se ve? | Sí: en la búsqueda el guion bajo vale un espacio, en el catálogo y en lo que escribe el usuario. «frente cuerpo» encuentra `frente_cuerpo` y «pasta dental» `dentifrico`; «pasta_dental» busca lo mismo que «pasta dental», un guion bajo al principio o al final se descarta como un espacio («frente_» busca «frente»), una consulta hecha solo de guiones bajos no encuentra nada y el guion bajo nunca actúa como comodín. La consulta sigue teniendo que caber en una sola entrada (A-24): «baños servicio» no encuentra `bano`. El orden de las listas no cambia. Las instalaciones existentes rehacen el catálogo guardado al actualizar (versión 3 de la base). Decidido por delegación de David el 2026-10-22, con su aprobación del 2026-10-24. | 2026-10-22 |
| A-27 | A-23 saca del detalle una seña retirada y, con la base vacía, espera a la siembra. Con Room, la versión del catálogo y la seña son dos consultas que se repiten por separado tras guardar un catálogo, así que un detalle restaurado sobre la base vacía podía ver la versión de la siembra con la seña aún vacía y salir a su categoría (hallazgo H-18 de la certificación). ¿Cuándo se da por retirada una seña si la versión nueva se ve antes que la seña? | Solo cuando el catálogo guardado con esa versión no la tiene: la app lo comprueba leyendo la seña de nuevo después de ver la versión. Un detalle restaurado sobre la base vacía sigue esperando aunque la versión de la siembra llegue primero, y sale como dice A-23 si la siembra no trae la seña. Precisa A-23. Decidido por delegación de David el 2026-10-22, con su aprobación del 2026-10-24. | 2026-10-22 |
| A-28 | RF-007 muestra la duración con un decimal («0,8 s») y 63 de las 859 duraciones del catálogo `dbc15dc9` tienen dos; al redondear el número binario con que se guardan, 0,55 y 0,65 se leían «0,6», 0,75 «0,8» y 1,55 «1,5» (hallazgo H-04 de la certificación). ¿Cómo se redondean? | La mitad hacia arriba sobre el valor decimal que trae el catálogo, no sobre el número binario: 0,55 s se lee «0,6 s», 0,65 s «0,7 s», 0,75 s «0,8 s» y 1,55 s «1,6 s», con coma decimal sea cual sea el idioma del sistema. Precisa RF-007. Decidido por delegación de David el 2026-10-22, con su aprobación del 2026-10-24. | 2026-10-22 |
| A-29 | La fila y el detalle muestran la glosa con espacio («frente cuerpo»), pero las palabras tal como las escribe el catálogo: la fila de `frente_cuerpo` dice debajo «frente_cuerpo» y la de `dentifrico`, «dentifrico · pasta_dental» (visto en la comprobación de la T56). ¿Cómo se muestran las palabras con guion bajo? | Como el título: con espacio en lugar de guion bajo, en la fila («dentifrico · pasta dental») y en el detalle. Solo cambia lo que se ve: al motor se envía la palabra de A-25 y la búsqueda sigue A-26. Decidido por delegación de David el 2026-10-22, con su aprobación del 2026-10-24. | 2026-10-22 |
| A-30 | El mínimo de 2 caracteres de RF-005 se contaba en lo escrito sin espacios en los extremos, que conserva el guion bajo, mientras la búsqueda lee el guion bajo como un espacio (A-26): «m_» y «_a» buscaban una sola letra y devolvían todas las señas que la contienen, mientras «m » no busca, y «__» llegaba a buscarse y mostraba «No hay una seña para “__”; el avatar la deletreará», aunque el motor toma el guion bajo como separador y no signa nada (tercera ronda de la certificación). ¿Cómo se cuentan los 2 caracteres? | En el texto que se busca (A-26): normalizado, con el guion bajo como un espacio y sin espacios en los extremos. «m_», «_a», «__» y « m _ » no buscan, como «m », y «_ma» busca «ma». El aviso de RF-006 y «Traducir “texto”» siguen llevando lo que escribió el usuario. Precisa RF-005, A-26 y el caso límite de un carácter. Decidido por delegación de David el 2026-10-22, con su aprobación del 2026-10-24. | 2026-10-22 |
| A-31 | El aviso de RF-006 decía «No hay una seña para “texto”; el avatar la deletreará», pero la búsqueda no sabe qué hará el motor con el texto: el motor real signa formas que su lematizador lleva a una seña del catálogo («quiero» a querer, «tengo» a tener, «caminando» a caminar), los id escritos sin ñ (`manana`, `senor`, `espana`), que también indexa, y cada palabra de una consulta de varias («hola mamá»), y no hace nada con un texto sin letras; la búsqueda no copia el lematizador ni busca por id (RF-005) y «Traducir» entrega el texto al motor, que decide (tercera ronda de la certificación). ¿Qué dice el aviso? | Solo lo que sabe el catálogo: «No hay una seña llamada “texto” en el catálogo», sin prometer qué hará el avatar. La acción «Traducir “texto”» no cambia, y lo que se signará, se deletreará o se ignorará lo dice el análisis previo del traductor (002). El aviso no crece (cabe como antes sobre el teclado y con la letra grande) y sigue empezando por «No hay una seña». La búsqueda no cambia: ni el lematizador ni los id entran en ella. Revisa RF-006 y su escenario. Decidido por delegación de David el 2026-10-22, con su aprobación del 2026-10-24. | 2026-10-22 |
| A-32 | La fila y el detalle muestran con espacio, como palabras que activan la seña (RF-007, A-29), las 18 palabras con guion bajo del catálogo `dbc15dc9`, una en cada una de 18 señas (`pasta_dental` en `dentifrico`, `hablar_decir` en `decir`, `cara_rostro` en `rostro`…), pero el motor parte el texto por el espacio y por el guion bajo, así que ninguna llega a su seña, la escriba el usuario con espacio o con guion bajo: en el traductor «pasta dental» se deletrea y «hablar decir» deletrea «hablar» y signa decir. A-25 solo recogía `frente_cuerpo` (tercera ronda de la certificación). ¿Se dejan de mostrar? | No: son las palabras del catálogo y la app las muestra tal cual llegan, con el guion bajo como espacio (RF-007, A-29). Queda como limitación conocida del motor, junto a `frente_cuerpo` (A-25) y con el mismo seguimiento en Rimaq: que su analizador no parta una palabra de varias que exista entera en el catálogo, escrita con espacio o con guion bajo, o que el catálogo deje de traerlas como palabras. Las otras 17 señas tienen además una palabra sin separadores y «Reproducir» la usa (A-25). Decidido por delegación de David el 2026-10-22, con su aprobación del 2026-10-24. | 2026-10-22 |
| A-33 | A-30 cuenta los 2 caracteres de RF-005 en el texto que se busca, pero el evento de búsqueda de RF-013 los seguía contando en lo escrito sin espacios en los extremos: «m_», «__» o « m _ », que no buscan, registraban una búsqueda de 2 o 3 caracteres que no hubo (revisión del arreglo de A-30 en la tercera ronda de la certificación). ¿Cuándo se registra una búsqueda? | Solo cuando la consulta busca según A-30, con la misma regla que la búsqueda: «m_», «__» y « m _ » no registran nada, como «m». El evento sigue esperando a que la consulta se asiente y lleva la longitud de lo escrito sin espacios en los extremos, como el aviso de RF-006 lleva lo escrito (A-30): «_ma» registra 3. Precisa RF-013 y A-30. Decidido por delegación de David el 2026-10-22, con su aprobación del 2026-10-24. | 2026-10-22 |
| A-34 | El evento de búsqueda de RF-013 quitaba los repetidos después de dejar pasar solo las consultas que buscan, así que comparaba cada búsqueda con la última registrada: «mama», la X y otra vez «mama» registraban una sola búsqueda aunque se buscó dos veces, y lo mismo con «m», que no busca, entre las dos (cuarta ronda de la certificación). ¿Se registra una búsqueda igual a la anterior? | Sí, si entre las dos se asentó otra consulta: cada consulta asentada que busca (A-33) es una búsqueda, también la misma de antes después de la vacía que deja la X o de una que no busca, como «m»; «mama», la X y «mama» registran dos búsquedas de 4. Dos consultas asentadas seguidas iguales sin los espacios de los extremos, como «mama» y «mama », cuentan una, porque la consulta no cambió; lo que se escribe y se borra antes de asentarse (D-04 del plan) tampoco cuenta. Precisa RF-013 y A-33. Decidido por delegación de David el 2026-10-22, con su aprobación del 2026-10-24. | 2026-10-22 |

# Especificación 020: Cámara inmersiva con carril lateral

> **Estado:** Aprobado
> **Creada:** 2026-10-26 · **Carpeta:** `specs/020-camera-immersive-rail/`
> **Origen:** rediseño 2.1 «Expedición, segunda pasada» (`docs/plan-2.0/redesign-2.1/CamaraB.dc.html`). El propietario eligió el 2026-10-26 la opción B para la cámara y descartó la opción A (`Main.dc.html`, `CamaraAPanel.dc.html`). Usa las piezas visuales de la especificación 019 y no quita ninguna función de las especificaciones 010 a 018: todo sigue existiendo, solo cambia de sitio o de aspecto.

## 1. Contexto y objetivo

Hoy la cámara apila tres filas de controles sobre la imagen: arriba, flash, cuadrícula, nivel, temporizador y Ajustes; debajo, los cuatro chips de relación de aspecto con su aviso de recorte; y debajo, los chips de perfil y nota. Las filas cambian de altura según la relación elegida (el aviso de recorte empuja a los chips), con el teléfono en horizontal giran y se amontonan, y a pleno sol tapan la imagen justo donde se encuadra.

Cuando esta funcionalidad esté hecha, la imagen ocupará la pantalla con solo tres elementos encima, en posiciones fijas: una píldora de contexto arriba a la izquierda (perfil activo · nota), el botón de Ajustes arriba a la derecha y, bajo él, un carril vertical con las cinco ayudas (flash, relación de aspecto, cuadrícula, nivel y temporizador), cada una mostrando si está activa. La relación de aspecto se elige en un selector que se abre junto a su botón; perfil y nota se cambian en una sola hoja. La parte baja (miniatura, disparador, cambio de cámara, accesos y dial de zoom), el enfoque, la exposición, el nivel, la cuenta regresiva y la marca de agua en vivo quedan como están, y siguen operativos aunque el selector de relación esté abierto.

Esta especificación sustituye a dos requisitos de la especificación 012 (`specs/012-camera-aspect-ratio-wysiwyg/spec.md`): su RF-001, en lo que toca al color de las bandas (pasan de negro a grafito, A-10), y su RF-005, en la ubicación y el momento del aviso de recorte (deja de ser permanente junto al selector y se muestra dentro del selector mientras está abierto, A-02). El resto de la 012 sigue vigente. La nota al pie de esos dos requisitos en la 012 queda pendiente de añadir al aprobar esta especificación.

## 2. Actores

- **Técnico de campo:** dispara con una mano, a menudo con guantes y a pleno sol; necesita ver el encuadre y cambiar una ayuda sin buscarla.
- **Supervisor:** alterna perfil y nota entre obras sin salir del visor.
- **Usuario con lector de pantalla:** necesita que cada botón anuncie qué ayuda es y en qué estado está.

## 3. Historias de usuario

- **HU-01 (P1):** Como técnico de campo, quiero la imagen despejada, con los controles en los bordes y en posiciones fijas, para encuadrar sin que nada tape la escena.
- **HU-02 (P1):** Como técnico de campo, quiero las cinco ayudas en un carril lateral con su estado a la vista, para activar o cambiar cualquiera con un toque.
- **HU-03 (P1):** Como técnico de campo, quiero elegir la relación de aspecto desde el carril en un selector que se abre al lado, para cambiarla sin perder el encuadre.
- **HU-04 (P2):** Como supervisor, quiero ver el perfil activo y su nota en una píldora y cambiarlos en una sola hoja, para alternar obra y nota sin salir del visor.
- **HU-05 (P2):** Como técnico de campo, quiero que la píldora, Ajustes, el carril y el selector giren en su sitio al girar el teléfono, para usar la cámara en horizontal sin que nada se mueva ni se reinicie.

## 4. Requisitos funcionales

### RF-001: Visor despejado

- **Historia:** HU-01
- **Patrón EARS:** Universal
- **Requisito:** El sistema DEBE mostrar sobre la vista previa únicamente la píldora de contexto, el botón de Ajustes, el carril de ayudas y el bloque inferior actual (miniatura, disparador, cambio de cámara, accesos y dial de zoom), y NO DEBE mostrar la fila de chips de relación con su aviso, los chips de perfil y nota ni la fila superior de ayudas.

```gherkin
Escenario: RF-001 — elementos sobre la imagen
  Dado que los permisos de cámara y ubicación están concedidos
  Cuando se abre la cámara
  Entonces sobre la imagen se ven la píldora de contexto, el botón de Ajustes, el carril con 5 botones y el bloque inferior
  Y no se ve ninguna fila de chips de relación, de perfil o de nota, ni botones de ayudas en la parte superior
```

### RF-002: Fondo grafito fuera de la vista previa

- **Historia:** HU-01
- **Patrón EARS:** Estado
- **Requisito:** MIENTRAS la relación elegida no llene la pantalla (4:3, 16:9 o 1:1), el sistema DEBE mantener la vista previa con esa proporción, centrada y fiel a lo que se guardará, y DEBE pintar de grafito (el fondo del tema oscuro) el área que queda fuera de ella.

```gherkin
Escenario: RF-002 — bandas con 4:3
  Dado que la relación aplicada es 4:3 en un teléfono de pantalla 20:9
  Cuando se mira el visor
  Entonces la vista previa ocupa el ancho completo con proporción 4:3, centrada
  Y las franjas superior e inferior son grafito, no negro puro

Escenario: RF-002 — sin bandas con Full
  Dado que la relación aplicada es Full
  Cuando se mira el visor
  Entonces la vista previa llena toda la pantalla y no hay franjas
```

### RF-003: Sin permisos no hay controles

- **Historia:** HU-01
- **Patrón EARS:** No deseado
- **Requisito:** SI los permisos de cámara o ubicación no están concedidos, ENTONCES el sistema NO DEBE mostrar la píldora, el botón de Ajustes ni el carril y DEBE mostrar los diálogos de permiso actuales.

```gherkin
Escenario: RF-003 — permiso de cámara denegado
  Dado que el usuario denegó el permiso de cámara
  Cuando se abre la cámara
  Entonces aparece el diálogo de permisos
  Y no se ve la píldora, ni el botón de Ajustes, ni el carril
```

### RF-004: Píldora de contexto

- **Historia:** HU-04
- **Patrón EARS:** Estado
- **Requisito:** MIENTRAS haya un perfil activo, el sistema DEBE mostrar arriba a la izquierda una píldora con el nombre del perfil activo seguido de su nota («Predeterminado · Obra Puente Norte»), o del texto «Añadir nota» si la nota está vacía, recortando la nota con puntos suspensivos cuando no quepa.

```gherkin
Escenario: RF-004 — perfil con nota
  Dado que el perfil activo es «Predeterminado» con la nota «Obra Puente Norte»
  Cuando se mira el visor
  Entonces la píldora dice «Predeterminado · Obra Puente Norte»

Escenario: RF-004 — perfil sin nota
  Dado que el perfil activo es «Obra Norte» con la nota vacía
  Cuando se mira el visor
  Entonces la píldora dice «Obra Norte · Añadir nota»
```

### RF-005: Hoja de contexto

- **Historia:** HU-04
- **Patrón EARS:** Evento
- **Requisito:** CUANDO el usuario toca la píldora de contexto, el sistema DEBE abrir una única hoja inferior con la lista de perfiles (cada uno con su nombre y su contador de fotos, el activo resaltado) y la nota rápida: campo con contador de caracteres según el límite remoto, botón «Guardar» y las notas fijadas y recientes.

```gherkin
Escenario: RF-005 — abrir la hoja
  Dado los perfiles «Predeterminado» (activo, contador en 37) y «Obra Norte» (contador en 2), la nota «Pilar 3» y 2 notas recientes
  Cuando el usuario toca la píldora
  Entonces se abre una hoja con los 2 perfiles, «Predeterminado» resaltado y los contadores «#0037» y «#0002»
  Y el campo de nota contiene «Pilar 3» con el contador «7 / 100»
  Y debajo aparecen las 2 notas recientes
```

### RF-006: Cambio de perfil desde la hoja

- **Historia:** HU-04
- **Patrón EARS:** Evento
- **Requisito:** CUANDO el usuario elige otro perfil en la hoja de contexto, el sistema DEBE activarlo (la marca, el contador y las opciones pasan a ser las de ese perfil, como en la especificación 016), mantener la hoja abierta y mostrar en el campo de nota la nota de ese perfil.

```gherkin
Escenario: RF-006 — de «Obra Norte» a «Personal»
  Dado los perfiles «Obra Norte» (activo, nota «Pilar 3») y «Personal» (nota vacía)
  Cuando el usuario elige «Personal» en la hoja
  Entonces «Personal» queda resaltado y la hoja sigue abierta
  Y el campo de nota queda vacío
  Y la píldora dice «Personal · Añadir nota»
```

### RF-007: Nota desde la hoja

- **Historia:** HU-04
- **Patrón EARS:** Evento
- **Requisito:** CUANDO el usuario guarda la nota escrita o toca una nota fijada o reciente en la hoja de contexto, el sistema DEBE aplicarla al perfil activo sin salir de la cámara y cerrar la hoja, con las mismas reglas de longitud, recientes y fijadas de la especificación 016.

```gherkin
Escenario: RF-007 — guardar una nota
  Dado que la hoja de contexto está abierta
  Cuando el usuario escribe «Inspección bloque B» y toca «Guardar»
  Entonces la hoja se cierra
  Y la píldora y la marca del visor muestran «Inspección bloque B»

Escenario: RF-007 — fijar una nota no cierra la hoja
  Dado que la hoja de contexto está abierta con la nota reciente «Muestreo»
  Cuando el usuario mantiene pulsada «Muestreo»
  Entonces «Muestreo» pasa a fijada
  Y la hoja sigue abierta
```

### RF-008: Botón de Ajustes

- **Historia:** HU-01
- **Patrón EARS:** Evento
- **Requisito:** CUANDO el usuario toca el botón redondo de Ajustes arriba a la derecha, el sistema DEBE abrir Ajustes (la pantalla de Ajustes que exista en ese momento: la actual hoy, el centro por secciones cuando se implemente la especificación 021).

```gherkin
Escenario: RF-008 — abrir Ajustes
  Dado que el usuario está en la cámara
  Cuando toca el botón de Ajustes arriba a la derecha
  Entonces se abre la pantalla de Ajustes
```

### RF-009: Carril de cinco ayudas

- **Historia:** HU-02
- **Patrón EARS:** Estado
- **Requisito:** MIENTRAS la cámara esté visible con permisos, el sistema DEBE mostrar en el borde derecho, bajo el botón de Ajustes, un carril vertical de cinco botones redondos translúcidos en este orden de arriba abajo: flash, relación de aspecto, cuadrícula, nivel y temporizador, cada uno con una descripción que indique la ayuda y su estado actual.

```gherkin
Escenario: RF-009 — orden y descripción
  Dado que la cuadrícula está en tercios y el temporizador apagado
  Cuando se mira el carril
  Entonces de arriba abajo aparecen flash, relación de aspecto, cuadrícula, nivel y temporizador
  Y la descripción del tercer botón es «Cuadrícula: tercios»
  Y la descripción del quinto botón es «Temporizador: apagado»
```

### RF-010: Estado activo de flash, cuadrícula, nivel y temporizador

- **Historia:** HU-02
- **Patrón EARS:** Estado
- **Requisito:** MIENTRAS una ayuda esté activa (flash en encendido, automático o linterna; cuadrícula distinta de ninguna; nivel activado y disponible; temporizador en 3 o 10 s), el sistema DEBE mostrar su botón relleno con el color de acento; en caso contrario DEBE mostrarlo translúcido (apagado).

```gherkin
Escenario: RF-010 — flash encendido
  Dado que el flash está apagado y el botón de flash se ve translúcido
  Cuando el usuario toca el botón de flash
  Entonces el flash pasa a encendido
  Y el botón de flash se ve relleno de acento

Escenario: RF-010 — cuadrícula y temporizador
  Dado que la cuadrícula está en tercios y el temporizador en 3 s
  Cuando se mira el carril
  Entonces los botones de cuadrícula y temporizador se ven rellenos de acento

Escenario: RF-010 — ayudas apagadas
  Dado que la cuadrícula es «ninguna», el nivel está desactivado y el temporizador apagado
  Cuando se mira el carril
  Entonces los botones de cuadrícula, nivel y temporizador se ven translúcidos
```

### RF-011: Nivel sin sensor

- **Historia:** HU-02
- **Patrón EARS:** No deseado
- **Requisito:** SI el dispositivo no tiene sensor de inclinación, ENTONCES el sistema DEBE dejar el botón del nivel apagado aunque la preferencia de nivel esté activada, tras informar una sola vez de que el nivel no está disponible (especificación 014).

```gherkin
Escenario: RF-011 — teléfono sin sensor
  Dado un teléfono sin sensor de inclinación y el nivel desactivado
  Cuando el usuario toca el botón del nivel
  Entonces aparece una vez «Nivel no disponible en este dispositivo»
  Y el botón del nivel queda translúcido
  Y su descripción anuncia el nivel como desactivado
  Y no se dibuja ninguna línea de horizonte
```

### RF-012: Toques en flash, cuadrícula, nivel y temporizador

- **Historia:** HU-02
- **Patrón EARS:** Evento
- **Requisito:** CUANDO el usuario toca el botón de flash, cuadrícula, nivel o temporizador del carril, el sistema DEBE aplicar el mismo cambio que hoy (flash apagado → encendido → automático → apagado; cuadrícula ninguna → tercios → áurea → diagonales → cruz central → ninguna; nivel activado ↔ desactivado; temporizador apagado → 3 s → 10 s → apagado) y recordar cuadrícula, nivel y temporizador entre sesiones.

```gherkin
Escenario: RF-012 — dos toques en cuadrícula
  Dado que la cuadrícula es «ninguna»
  Cuando el usuario toca el botón de cuadrícula 2 veces
  Entonces la guía del visor es la proporción áurea
  Y al cerrar y volver a abrir la cámara sigue siendo la proporción áurea

Escenario: RF-012 — ciclo del temporizador
  Dado que el temporizador está apagado
  Cuando el usuario toca el botón del temporizador 3 veces
  Entonces el temporizador pasa por 3 s, 10 s y vuelve a apagado
```

### RF-013: Fallo al cambiar el flash

- **Historia:** HU-02
- **Patrón EARS:** No deseado
- **Requisito:** SI la cámara rechaza el cambio de flash, ENTONCES el sistema DEBE mantener el botón de flash en el estado anterior, mostrar el mensaje de error y registrar el fallo.

```gherkin
Escenario: RF-013 — la cámara rechaza el flash
  Dado que el flash está apagado y la cámara rechaza cambiarlo
  Cuando el usuario toca el botón de flash
  Entonces el botón de flash sigue apagado y translúcido
  Y aparece un mensaje de error
  Y el fallo queda registrado
```

### RF-014: Botón de relación con la relación aplicada

- **Historia:** HU-03
- **Patrón EARS:** Universal
- **Requisito:** El sistema DEBE mostrar en el botón de relación del carril el texto de la relación aplicada («4:3», «16:9», «1:1» o «Full») en lugar de un icono.

```gherkin
Escenario: RF-014 — texto del botón
  Dado que la relación aplicada es 16:9
  Cuando se mira el carril
  Entonces el segundo botón muestra el texto «16:9»
  Y su descripción es «Relación de aspecto: 16:9. Toca para elegir»
```

### RF-015: Abrir el selector de relación

- **Historia:** HU-03
- **Patrón EARS:** Evento
- **Requisito:** CUANDO el usuario toca el botón de relación, el sistema DEBE abrir a la izquierda del botón, alineado con él, un selector horizontal con 4:3 · 16:9 · 1:1 · Full que resalta la relación aplicada, y DEBE marcar el botón con borde de acento mientras el selector esté abierto.

```gherkin
Escenario: RF-015 — abrir el selector
  Dado que la relación aplicada es 4:3 y el selector está cerrado
  Cuando el usuario toca el botón «4:3»
  Entonces a la izquierda del botón aparece un selector con 4:3, 16:9, 1:1 y Full
  Y «4:3» está resaltada en el selector
  Y el botón «4:3» muestra un borde de acento
```

### RF-016: Elegir una relación desde el selector

- **Historia:** HU-03
- **Patrón EARS:** Evento
- **Requisito:** CUANDO el usuario toca una relación en el selector, el sistema DEBE aplicarla igual que hoy (vista previa a esa proporción, última relación recordada) y cerrar el selector; tocar la relación ya aplicada solo DEBE cerrar el selector.

```gherkin
Escenario: RF-016 — elegir 16:9
  Dado que el selector está abierto con 4:3 aplicada
  Cuando el usuario toca «16:9»
  Entonces el selector se cierra
  Y la vista previa pasa a 16:9 y el botón muestra «16:9»
  Y al volver a abrir la cámara la relación sigue siendo 16:9

Escenario: RF-016 — tocar la relación aplicada
  Dado que el selector está abierto con 4:3 aplicada
  Cuando el usuario toca «4:3»
  Entonces el selector se cierra
  Y la relación sigue siendo 4:3
```

### RF-017: Aviso de recorte dentro del selector

- **Historia:** HU-03
- **Patrón EARS:** Estado
- **Requisito:** MIENTRAS el selector esté abierto y la relación aplicada no sea 4:3, el sistema DEBE mostrar dentro del selector, en una sola línea bajo las opciones, el aviso de recorte del sensor; con 4:3 aplicada NO DEBE mostrarlo.

```gherkin
Escenario: RF-017 — aviso con 1:1
  Dado que la relación aplicada es 1:1
  Cuando el usuario abre el selector
  Entonces bajo las opciones se lee «Recorte del sensor: menos megapíxeles que 4:3»

Escenario: RF-017 — sin aviso con 4:3
  Dado que la relación aplicada es 4:3
  Cuando el usuario abre el selector
  Entonces el selector no muestra ningún aviso
```

### RF-018: Cierre del selector al tocar fuera

- **Historia:** HU-03
- **Patrón EARS:** Compuesto
- **Requisito:** MIENTRAS el selector esté abierto, CUANDO el usuario toca fuera de él por encima del bloque inferior (la imagen, otro botón del carril, la píldora o el botón de Ajustes) o pulsa «Atrás», el sistema DEBE cerrarlo sin cambiar la relación y sin ejecutar la acción del punto tocado (ni enfocar, ni cambiar otra ayuda, ni abrir la hoja ni Ajustes).

```gherkin
Escenario: RF-018 — toque en la imagen con el selector abierto
  Dado que el selector está abierto con 4:3 aplicada
  Cuando el usuario toca la imagen fuera del selector
  Entonces el selector se cierra
  Y no aparece el anillo de enfoque
  Y la relación sigue siendo 4:3

Escenario: RF-018 — toque en el botón de flash con el selector abierto
  Dado que el selector está abierto y el flash apagado
  Cuando el usuario toca el botón de flash del carril
  Entonces el selector se cierra
  Y el flash sigue apagado
```

### RF-019: Fallo al aplicar la relación

- **Historia:** HU-03
- **Patrón EARS:** No deseado
- **Requisito:** SI la cámara no puede aplicar la relación elegida, ENTONCES el sistema DEBE mantener la relación anterior en la vista previa y en el texto del botón, informar con el mensaje actual y registrar el fallo (especificación 012, RF-006).

```gherkin
Escenario: RF-019 — la cámara rechaza 16:9
  Dado que la relación aplicada es 4:3 y la cámara rechaza 16:9
  Cuando el usuario elige «16:9» en el selector
  Entonces el selector se cierra
  Y la vista previa y el botón siguen en «4:3»
  Y aparece «No se pudo cambiar la relación de aspecto»
```

### RF-020: Giro de los controles en su sitio

- **Historia:** HU-05
- **Patrón EARS:** Evento
- **Requisito:** CUANDO el teléfono gira a 90°, 180° o 270°, el sistema DEBE mantener la píldora, el botón de Ajustes y el carril en la misma posición de la pantalla y girar su contenido al mismo ángulo que los demás controles, sin recrear la pantalla ni reiniciar la vista previa; en horizontal la píldora DEBE girar completa (icono y texto) con un ancho máximo de 200 dp, recortando la nota con puntos suspensivos.

```gherkin
Escenario: RF-020 — teléfono en horizontal
  Dado que el usuario sostiene el teléfono en vertical con el carril en el borde derecho y la píldora dice «Predeterminado · Obra Puente Norte»
  Cuando lo gira 90° a la izquierda
  Entonces el carril sigue en el borde derecho de la pantalla vertical
  Y los iconos y el texto «4:3» aparecen girados 90°
  Y la píldora gira completa, sigue diciendo «Predeterminado · Obra Puente Norte» y no supera 200 dp de largo
  Y la vista previa no se reinicia
```

### RF-021: Selector girado con su botón

- **Historia:** HU-05
- **Patrón EARS:** Estado
- **Requisito:** MIENTRAS el selector esté abierto, el sistema DEBE dibujarlo girado al mismo ángulo que su botón y anclado a su izquierda, con las opciones legibles en la orientación del teléfono.

```gherkin
Escenario: RF-021 — selector en horizontal
  Dado que el teléfono está en horizontal
  Cuando el usuario abre el selector de relación
  Entonces el selector aparece junto al botón de relación, girado 90°
  Y sus opciones se leen derechas para el usuario
```

### RF-022: Analítica de apertura del selector

- **Historia:** HU-03
- **Patrón EARS:** Evento
- **Requisito:** CUANDO el usuario abre el selector de relación, el sistema DEBE registrar el evento «aspect_ratio_picker_opened».

```gherkin
Escenario: RF-022 — apertura registrada
  Dado que el selector está cerrado
  Cuando el usuario toca el botón de relación
  Entonces se registra «aspect_ratio_picker_opened»
```

### RF-023: Analítica conservada

- **Historia:** HU-02
- **Patrón EARS:** Evento
- **Requisito:** CUANDO el usuario cambia flash, relación, cuadrícula o nivel, captura con temporizador, cambia de perfil o guarda una nota desde el carril o la hoja de contexto, el sistema DEBE registrar los mismos eventos que hoy («flash_mode_changed», «aspect_ratio_changed», «grid_mode_changed», «level_toggled», «timer_used», «profile_switched», «quick_note_saved»).

```gherkin
Escenario: RF-023 — cuadrícula desde el carril
  Dado que la cuadrícula es «ninguna»
  Cuando el usuario toca el botón de cuadrícula del carril
  Entonces se registra «grid_mode_changed» con «grid_mode» = «RULE_OF_THIRDS»

Escenario: RF-023 — relación desde el selector
  Dado que el selector está abierto con 4:3 aplicada
  Cuando el usuario toca «1:1»
  Entonces se registra «aspect_ratio_changed» con «ratio» = «RATIO_1_1»
```

### RF-024: Bloque inferior operativo con el selector abierto

- **Historia:** HU-03
- **Patrón EARS:** Compuesto
- **Requisito:** MIENTRAS el selector esté abierto, CUANDO el usuario toca el disparador en pantalla o pulsa la tecla de volumen, el sistema DEBE cerrar el selector e iniciar la captura como siempre (respetando el temporizador) sin cambiar la relación; los demás controles del bloque inferior (miniatura, cambio de cámara, accesos y dial de zoom) siguen respondiendo como siempre y no cierran el selector.

```gherkin
Escenario: RF-024 — disparador con el selector abierto
  Dado que el selector está abierto con 4:3 aplicada y el temporizador apagado
  Cuando el usuario toca el disparador en pantalla
  Entonces el selector se cierra
  Y se captura una foto en 4:3

Escenario: RF-024 — acceso de zoom con el selector abierto
  Dado que el selector está abierto y el zoom en 1×
  Cuando el usuario toca el acceso «2×» del dial de zoom
  Entonces el zoom pasa a 2×
  Y el selector sigue abierto
```

## 5. Requisitos no funcionales

- **RNF-001 (Accesibilidad):** la píldora, el botón de Ajustes y cada botón del carril tienen descripción con la ayuda y su estado actual («Relación de aspecto: 4:3. Toca para elegir») y un área táctil de al menos 48 dp aunque el botón mida 44 dp (la píldora, 40 dp); la hoja de contexto y el selector se cierran con «Atrás».
- **RNF-002 (Legibilidad):** el texto y los iconos de la píldora, Ajustes, el carril y el selector mantienen un contraste de al menos 4.5:1 con su fondo translúcido grafito incluso sobre una imagen blanca.
- **RNF-003 (Rendimiento):** abrir o cerrar el selector o la hoja y girar el teléfono no reinician la vista previa; el giro de los controles se anima en 300 ms como máximo y el cambio de relación sigue aplicándose en menos de 1 s (especificación 012, RNF-001).

## 6. Casos límite

- Sin perfiles cargados todavía (lista vacía al arrancar): la píldora muestra solo la parte de nota («Añadir nota» o la nota) hasta que llegue el perfil.
- Perfil sin nombre propio: la píldora muestra «Predeterminado» (texto localizado), como hoy el chip.
- Nota más larga que el ancho máximo de la píldora (260 dp en vertical, 200 dp en horizontal): se recorta con puntos suspensivos; la descripción accesible lleva la nota completa.
- Cambio de perfil con texto escrito y sin guardar en la hoja: el texto se descarta y el campo muestra la nota del perfil elegido.
- Pantalla oculta (otra app o pantalla apagada) con el selector abierto: se cierra; con la hoja abierta: se conserva al volver, como hoy.
- Captura con la tecla de volumen con el selector abierto: se captura (respetando el temporizador) y el selector se cierra (RF-024).
- Miniatura, cambio de cámara o dial de zoom con el selector abierto: actúan como siempre y el selector sigue abierto; abrir la galería lo cierra porque la cámara se oculta (RF-024, A-09).
- Toque en el botón de relación con el selector ya abierto: lo cierra (RF-018) sin reabrirlo.
- Relación Full con el selector abierto: el aviso de recorte sí se muestra (Full recorta frente a 4:3, especificación 012).
- Solo existe un selector desplegable (relación): flash, cuadrícula y temporizador ciclan al toque y nunca abren otro, así que nunca hay dos abiertos.
- Cámara frontal: el botón de flash sigue en el carril y el flash de pantalla se comporta como hoy.
- Orientación que el sensor no puede determinar: los controles se quedan a 0° (vertical).
- Marca de agua configurada arriba a la derecha: queda parcialmente bajo el carril translúcido; arriba a la izquierda con el teléfono en horizontal, parcialmente bajo la píldora girada (hasta 200 dp); la vista previa de la marca no se mueve (decisión del 2026-10-26).
- Cuenta regresiva en marcha: el carril sigue operativo y el disparador en pantalla la cancela como hoy.

## 7. Fuera de alcance

- Opción A de cámara (bandas oscuras y panel rápido, `Main.dc.html` y `CamaraAPanel.dc.html`): descartada por el propietario.
- Cambios en la parte baja (miniatura, disparador, cambio de cámara, accesos y dial de zoom), en el deslizador de exposición, el anillo de enfoque, la línea de nivel, la cuenta regresiva, la marca de agua en vivo, los permisos, el disparo con volumen, la háptica y el sonido: siguen como en las especificaciones 012 a 016. El botón de cambio de cámara solo cambia de pieza de dibujo, sin cambio de aspecto ni de geometría (A-14).
- Vista previa de la cámara (posición y proporciones) y vista previa de la marca: se dejan como están (decisión del 2026-10-26).
- Las piezas visuales compartidas (botón translúcido, píldora, fila de selector, interruptor, baldosas): especificación 019; aquí solo se usan.
- Centro de Ajustes por secciones (especificación 021) y galería (especificación 022): el botón de Ajustes solo abre Ajustes.
- Selectores desplegables para cuadrícula o temporizador: siguen ciclando al toque.
- Crear, renombrar o eliminar perfiles y reiniciar su contador desde la hoja de contexto: sigue en Ajustes (especificación 016); la hoja solo muestra el contador y permite activar un perfil.
- Campo de texto propio para la nota: hasta que el sistema de diseño ofrezca uno, el campo sigue siendo el de la plataforma con los colores del tema (A-13).
- Gestos (deslizar para abrir la hoja o el selector) y atajos de teclado.
- Nuevas ayudas de captura (HDR o Noche, Q-16 del plan 2.0).
- Pruebas de interfaz instrumentadas (F-43, rechazada para 2.0).

## 8. Aclaraciones

| ID | Pregunta | Decisión | Fecha |
|----|----------|----------|-------|
| A-01 | ¿Las pruebas van en cada tarea o al final? | Pruebas al final por decisión del propietario: las pruebas unitarias existen (estado del carril, selector, hoja y lógica de la pantalla) pero se escriben en la última fase «Pruebas y cierre» para avanzar rápido; cada tarea de implementación se cierra compilando y pasando el linter. | 2026-10-26 |
| A-02 | ¿Dónde queda el aviso de recorte de la especificación 012 (RF-005) si desaparece la fila de chips? | Dentro del selector de relación, en una línea bajo las opciones, solo mientras el selector está abierto; el botón del carril muestra siempre la relación aplicada. Sustituye a la 012 RF-005 en ubicación y momento del aviso (véase la sección 1). | 2026-10-26 |
| A-03 | ¿Elegir un perfil cierra la hoja de contexto? | No: la hoja sigue abierta y el campo de nota pasa a la nota del perfil elegido (el texto sin guardar se descarta). Guardar o tocar una nota sugerida sí la cierra. | 2026-10-26 |
| A-04 | ¿La hoja muestra el contador de cada perfil como la lista actual? | Sí: la hoja conserva el contador («#0037») como texto secundario de la fila de cada perfil, igual que la lista actual, para que no desaparezca ningún dato al fusionar las dos hojas (parte «NO cambia»); los perfiles se muestran como filas con baldosa de icono y el activo resaltado con la baldosa en acento y una marca de verificación. Revisado en la auditoría del 2026-10-26 (antes: píldoras solo con el nombre). | 2026-10-26 |
| A-05 | ¿Qué ocurre al tocar fuera del selector abierto? | Por encima del bloque inferior (imagen, píldora, Ajustes, otro botón del carril) se cierra y el toque no hace nada más: ni enfoca ni acciona lo tocado. El bloque inferior no queda cubierto: el disparador en pantalla cierra el selector y captura, igual que la tecla de volumen (RF-024), porque el disparador es parte «NO cambia». Revisado en la auditoría del 2026-10-26 (antes: el velo también tragaba el toque del disparador). | 2026-10-26 |
| A-06 | ¿Cómo se muestra el botón del nivel sin sensor de inclinación? | Apagado: su estado activo sigue a la visibilidad real del nivel (preferencia activada y sensor disponible), tras el aviso único de la especificación 014. | 2026-10-26 |
| A-07 | ¿Qué hace la píldora en horizontal? | Gira completa con su icono y su texto, como todos los controles, con el ancho limitado a 200 dp (260 dp en vertical) para no invadir el centro de la imagen; la descripción accesible no cambia. Es lo que muestra el lienzo («funciona igual en horizontal»); la reducción a icono de los chips actuales se descarta. Revisado en la auditoría del 2026-10-26. | 2026-10-26 |
| A-08 | ¿Se añade algún evento de analítica? | Uno: «aspect_ratio_picker_opened» al abrir el selector; el resto se conserva sin cambios. | 2026-10-26 |
| A-09 | ¿Qué pasa con el selector y la hoja al capturar o al ocultarse la cámara? | El selector se cierra al iniciar una captura (pantalla o volumen) y al ocultarse la cámara; la hoja se conserva como hoy. | 2026-10-26 |
| A-10 | ¿De qué color es el área fuera de la vista previa? | Grafito, el fondo del tema oscuro, en lugar del negro puro actual. Sustituye a la 012 RF-001 en el color de las bandas (véase la sección 1). | 2026-10-26 |
| A-11 | ¿Qué muestra la píldora si la nota está vacía? | «Añadir nota» en el lugar de la nota; la descripción accesible dice «sin nota». | 2026-10-26 |
| A-12 | ¿Flash, cuadrícula y temporizador abren selectores como la relación? | No: ciclan al toque como hoy; solo la relación abre un selector, así que nunca hay dos abiertos. | 2026-10-26 |
| A-13 | ¿El campo de la nota en la hoja de contexto usa un control propio? | No existe un campo de texto propio en la especificación 019: el campo sigue siendo el de la plataforma, con los colores y la forma de los tokens del tema (borde de contorno, acento al enfocar, esquinas de botón), hasta que el sistema de diseño ofrezca uno. Es la única pieza de Material 3 por defecto que queda en la cámara y se registra como excepción a «controles propios». | 2026-10-26 |
| A-14 | ¿Cambia el botón de cambio de cámara al unificar los botones redondos? | No cambia de aspecto ni de geometría (48 dp): solo se dibuja con el botón sobre imagen de la especificación 019, que marca el botón circular antiguo como sustituido por esta especificación (A-07 de la 019); al quedar sin usos, el botón circular se retira. | 2026-10-26 |
| A-15 | Revisión en dispositivo: con el aviso de recorte el selector dejaba de estar centrado en su botón (16 dp en vertical, unos 40 dp en horizontal) y en horizontal el aviso llegaba a la barra de estado; en español al 130 % el aviso se salía por la izquierda. ¿Dónde van la fila y el aviso? | La fila de opciones queda siempre centrada en el botón de relación, con o sin aviso (RF-015, RF-021). El aviso va bajo la fila en el sentido en que el usuario sostiene el teléfono (o sobre ella cuando, con el teléfono de lado, debajo taparía el carril), alineado a su final, y se desplaza a lo largo de esa línea lo justo para quedar dentro de la zona segura. Se muestra en una sola línea cuando cabe (RF-017); si con la fuente del sistema no cabe en el ancho disponible, se parte en varias líneas en lugar de salirse de la pantalla. | 2026-10-26 |

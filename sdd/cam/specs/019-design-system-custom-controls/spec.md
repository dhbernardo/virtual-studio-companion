# Especificación 019: Lenguaje visual 2.1: controles propios

> **Estado:** Aprobado
> **Creada:** 2026-10-26 · **Carpeta:** `specs/019-design-system-custom-controls/`
> **Origen:** decisiones del propietario del 2026-10-26 sobre el rediseño 2.1 (`docs/plan-2.0/redesign-2.1/`: lienzos `Lenguaje.dc.html`, `CamaraB.dc.html`, `AjustesA.dc.html`, `AjustesACampos.dc.html` y `Galeria.dc.html`). Es la primera de las cuatro especificaciones del rediseño: 019 (lenguaje visual) → 020 (cámara inmersiva con carril), 021 (centro de ajustes por secciones) y 022 (galería), que usan los controles definidos aquí.

## 1. Contexto y objetivo

La versión 2.0 trajo la dirección visual «Expedición» (grafito #0F1214, naranja señal #FF7A1A y #E8640F en claro, Archivo para la interfaz e IBM Plex Mono para los datos), pero la ejecución sigue pareciendo la de una app genérica: los interruptores, los selectores y los diálogos son los de la plataforma por defecto, las tarjetas tienen esquinas pequeñas y un relleno uniforme, los títulos son discretos y las ayudas de la cámara se reparten en botones y chips de aspecto distinto. Un usuario no distingue GeoNote Cam de cualquier otra app, y cada pantalla resuelve a su manera cosas que deberían verse igual (una fila con un valor, una opción activa, un botón sobre la foto).

Cuando esta funcionalidad esté hecha existirá un catálogo de controles propios con un único lenguaje: superficies separadas por contraste y un borde fino en lugar de sombras, interruptor y selector segmentado propios, chips en forma de píldora con tres estilos, baldosas de icono tintadas por sección, filas de lista con resumen del valor actual, grupos de lista, botones redondos (con estado activo y estado «selector abierto») y píldoras translúcidas para dibujar sobre la foto, una fila de opciones emergente para el carril de la cámara, etiquetas de sección, cabecera de pantalla con título grande y botones primario y secundario. Las pantallas actuales cambiarán de aspecto en todo lo que ya comparten (interruptores, segmentados, chips, tarjetas, cabeceras de sección, títulos y botones circulares de la cámara) sin tocarlas ni perder ninguna opción, y las especificaciones 020, 021 y 022 compondrán sus pantallas solo con estas piezas.

## 2. Actores

- **Usuario de la app (técnico de campo, supervisor, usuario general):** usa la cámara, los ajustes y la galería; percibe el aspecto y el estado de cada control y necesita manejarlos con guantes, al sol y con el lector de pantalla.
- **Autor de las pantallas 020, 021 y 022:** compone la cámara, el centro de ajustes y la galería con los controles de este catálogo; necesita nombres, estados y medidas fijos para no dibujar controles a mano.

## 3. Historias de usuario

- **HU-01 (P1):** Como usuario, quiero que interruptores, selectores, chips, tarjetas y títulos tengan un aspecto propio y coherente en toda la app, para reconocer GeoNote Cam y leer el estado de cada opción de un vistazo.
- **HU-02 (P1):** Como autor de las pantallas 020, 021 y 022, quiero un catálogo de controles con nombres, medidas y estados fijos (fila de lista con resumen, grupo de lista, baldosa de icono, cabecera de pantalla, botón y píldora sobre imagen, fila de opciones emergente, botones primario y secundario), para componer las pantallas sin inventar controles.
- **HU-03 (P1):** Como usuario, quiero que las pantallas actuales cambien de aspecto sin perder ninguna función ni opción, para que el paso a 2.1 no rompa nada de lo que ya uso.
- **HU-04 (P2):** Como usuario con guantes, al sol o con lector de pantalla, quiero que todos los controles tengan un área táctil de 48 dp, una descripción accesible y contraste suficiente en claro y en oscuro, para usarlos sin fallos en campo.

## 4. Requisitos funcionales

### RF-001: Interruptor propio

- **Historia:** HU-01
- **Patrón EARS:** Evento
- **Requisito:** CUANDO el usuario toca un interruptor habilitado, el sistema DEBE conmutar su estado y mostrarlo así: activado, pista de 46 × 26 dp en color de acento con el pulgar blanco de 20 dp a la derecha; desactivado, pista en color de borde con el pulgar blanco con borde fuerte a la izquierda; el pulgar DEBE desplazarse con una transición de 150 ms como máximo y el estado DEBE anunciarse al lector de pantalla.

```gherkin
Escenario: RF-001 — activar un interruptor en tema claro
  Dado un interruptor desactivado en tema claro, con la pista #D5DAE0 y el pulgar blanco con borde #B8C0C8 a la izquierda
  Cuando el usuario lo toca
  Entonces el interruptor queda activado con la pista #E8640F y el pulgar blanco a la derecha
  Y el lector de pantalla lo anuncia como interruptor activado

Escenario: RF-001 — desactivar un interruptor en tema oscuro
  Dado un interruptor activado en tema oscuro, con la pista #FF7A1A
  Cuando el usuario lo toca
  Entonces la pista pasa a blanco al 14 % sobre la superficie y el pulgar blanco con borde queda a la izquierda
  Y el lector de pantalla lo anuncia como interruptor desactivado
```

### RF-002: Baldosa de icono por sección

- **Historia:** HU-02
- **Patrón EARS:** Universal
- **Requisito:** El sistema DEBE ofrecer una baldosa de icono de 36 × 36 dp con esquinas de 10 dp, fondo del color del tinte al 12 % sobre la superficie e icono de 20 dp del color del tinte, en cuatro tintes: acento (marca de agua), información (cámara), éxito (general) y neutro; el tinte neutro DEBE usar la superficie secundaria como fondo y el texto secundario para el icono, y representa una opción apagada.

```gherkin
Escenario: RF-002 — baldosa de acento en tema claro
  Dado la fila «Campos» del grupo «Marca de agua» en tema claro
  Cuando se muestra su baldosa con tinte de acento
  Entonces el fondo es #E8640F al 12 % sobre blanco y el icono es #E8640F
  Y la baldosa mide 36 × 36 dp con esquinas de 10 dp

Escenario: RF-002 — baldosa neutra de una opción apagada
  Dado la fila «Coordenadas GPS» apagada en tema claro
  Cuando se muestra su baldosa con tinte neutro
  Entonces el fondo es #E9ECEF y el icono es #5B6670
```

### RF-003: Grupo de lista

- **Historia:** HU-02
- **Patrón EARS:** Universal
- **Requisito:** El sistema DEBE ofrecer un grupo de lista con fondo de superficie, esquinas de 16 dp, borde de 1 dp y sin sombra, que DEBE dibujar una línea de 1 dp del color de la superficie secundaria entre cada dos filas consecutivas y ninguna antes de la primera ni después de la última.

```gherkin
Escenario: RF-003 — grupo con tres filas
  Dado un grupo de lista con las filas «Campos», «Estilo» y «Perfiles» en tema claro
  Cuando se muestra
  Entonces el grupo tiene fondo blanco, esquinas de 16 dp y borde #D5DAE0 de 1 dp sin sombra
  Y hay exactamente 2 líneas separadoras #E9ECEF de 1 dp, una entre «Campos» y «Estilo» y otra entre «Estilo» y «Perfiles»

Escenario: RF-003 — grupo con una sola fila
  Dado un grupo de lista con la fila «Carpeta de guardado»
  Cuando se muestra
  Entonces no hay ninguna línea separadora
```

### RF-004: Fila de lista con resumen y remate

- **Historia:** HU-02
- **Patrón EARS:** Evento
- **Requisito:** CUANDO el usuario toca una fila de lista con acción, el sistema DEBE ejecutar la acción; la fila DEBE medir 56 dp de alto como mínimo, mostrar la baldosa a la izquierda, el título a 15 sp en seminegrita, el resumen opcional a 12 sp en texto secundario en una sola línea (en monoespaciada cuando es un nombre de archivo o una ruta) y el remate elegido a la derecha: flecha gris (#9BA4AC en ambos temas, A-17; abre otra pantalla), interruptor (conmuta la opción) o ninguno; CUANDO la fila lleva interruptor y no tiene acción propia, tocar cualquier punto de la fila DEBE conmutar el interruptor.

```gherkin
Escenario: RF-004 — fila con flecha
  Dado la fila «Estilo» con el resumen «Clásica · Mediana · Fondo al 50 %» y remate de flecha
  Cuando el usuario toca la fila
  Entonces se ejecuta la acción de abrir «Estilo»
  Y antes del toque la fila medía 56 dp, con el título a 15 sp y el resumen a 12 sp en #5B6670

Escenario: RF-004 — fila con resumen monoespaciado
  Dado la fila «Carpeta de guardado» con el resumen «DCIM/GeoNoteCam» y remate de flecha
  Cuando se muestra
  Entonces el resumen aparece en monoespaciada a 12 sp en #5B6670
  Y la flecha es #9BA4AC

Escenario: RF-004 — fila con interruptor sin acción propia
  Dado la fila «Fecha y hora» con interruptor activado y sin acción propia
  Cuando el usuario toca el título de la fila
  Entonces el interruptor pasa a desactivado

Escenario: RF-004 — fila con interruptor y acción propia
  Dado la fila «Nota» con el resumen «Obra Puente Norte · toca para editar», interruptor activado y acción de editar
  Cuando el usuario toca el título de la fila
  Entonces se abre la edición de la nota
  Y el interruptor sigue activado
```

### RF-005: Selector segmentado con aspecto propio

- **Historia:** HU-01
- **Patrón EARS:** Evento
- **Requisito:** CUANDO el usuario toca un segmento, el sistema DEBE seleccionarlo como única opción y mostrar el selector así: contenedor en superficie secundaria con esquinas de 12 dp y sin borde, segmentos de 36 dp de alto con esquinas de 9 dp; en tema claro el segmento seleccionado DEBE ser blanco con borde y texto en acento, y en tema oscuro o sobre la foto DEBE ser de acento con texto sobre acento.

```gherkin
Escenario: RF-005 — tema claro
  Dado el selector «Sistema · Claro · Oscuro» con «Sistema» seleccionado en tema claro
  Cuando el usuario toca «Claro»
  Entonces «Claro» queda seleccionado en blanco con borde #D5DAE0 y texto #E8640F
  Y «Sistema» vuelve a fondo transparente con texto #15181B
  Y el contenedor es #E9ECEF con esquinas de 12 dp y sin borde

Escenario: RF-005 — tema oscuro
  Dado el selector «S · M · L · XL» con «M» seleccionado en tema oscuro
  Cuando se muestra
  Entonces «M» tiene fondo #FF7A1A y texto #1A0E00
```

### RF-006: Chips en forma de píldora con tres estilos

- **Historia:** HU-01
- **Patrón EARS:** Evento
- **Requisito:** El sistema DEBE dibujar los chips como píldoras de 36 dp de alto en tres estilos, contorno (superficie con borde), relleno (superficie secundaria sin borde) y discontinuo (sin fondo, borde discontinuo fuerte y texto secundario, para «+ Nuevo»); CUANDO un chip pasa a seleccionado, en tema claro DEBE rellenarse con el color del texto principal e invertir el texto, y en tema oscuro o sobre la foto DEBE rellenarse de acento con texto sobre acento.

```gherkin
Escenario: RF-006 — perfil seleccionado en tema claro
  Dado los chips de perfil «Predeterminado» y «Obra Norte» en tema claro, con «Obra Norte» seleccionado
  Cuando el usuario toca «Predeterminado»
  Entonces «Predeterminado» se rellena de #15181B con texto blanco
  Y «Obra Norte» vuelve a fondo blanco con borde #D5DAE0 y texto #15181B
  Y ambos miden 36 dp de alto con esquinas de píldora

Escenario: RF-006 — chip discontinuo
  Dado el chip «+ Nuevo» con estilo discontinuo en tema claro
  Cuando se muestra
  Entonces no tiene fondo, su borde es discontinuo de 1 dp en #B8C0C8 y su texto es #5B6670

Escenario: RF-006 — chip seleccionado sobre la foto
  Dado los chips de relación de aspecto «4:3 · 16:9 · 1:1 · Full» de la cámara 2.0 sobre la foto, con «4:3» seleccionado
  Cuando se muestran
  Entonces «4:3» tiene fondo #FF7A1A y texto #1A0E00
  Y los demás tienen fondo grafito translúcido al 72 % con borde blanco al 14 % y texto #F2F4F5
  Y los preajustes del dial de zoom («0.6x · 1.0x · 2x · 5x») no son chips y no cambian de aspecto
```

### RF-007: Botón sobre imagen

- **Historia:** HU-02
- **Patrón EARS:** Evento
- **Requisito:** CUANDO el usuario toca un botón sobre imagen habilitado, el sistema DEBE ejecutar su acción; el botón DEBE ser redondo de 44 dp con fondo grafito translúcido al 72 % (#14181C), borde de 1 dp blanco al 14 % (borde sobre imagen, igual en claro y en oscuro, A-14) y contenido claro (un icono de 20 dp o un texto corto como «4:3», que se reduce hasta 10 sp antes de recortarse); con el selector abierto DEBE conservar el fondo translúcido y el contenido claro y cambiar el borde a 1 dp de acento (A-16); en estado activo DEBE rellenarse de acento con contenido sobre acento, y el estado activo prevalece sobre el de selector abierto; y DEBE aceptar un ángulo de giro de 0°, 90°, 180° o 270° que gira su contenido sin recrear la pantalla ni cambiar su área táctil.

```gherkin
Escenario: RF-007 — ayuda activa
  Dado el botón «Cuadrícula» del carril con la cuadrícula de tercios activa
  Cuando se muestra
  Entonces es redondo de 44 dp con fondo #FF7A1A e icono #1A0E00

Escenario: RF-007 — ayuda apagada con texto
  Dado el botón «Relación de aspecto» del carril con «4:3» elegido y sin selector abierto
  Cuando se muestra
  Entonces es redondo de 44 dp con fondo #14181C al 72 %, borde blanco al 14 % y el texto «4:3» en #F2F4F5

Escenario: RF-007 — relación de aspecto con el selector abierto
  Dado el botón «Relación de aspecto» del carril con «4:3» elegido y el selector abierto
  Cuando se muestra
  Entonces es redondo de 44 dp con fondo #14181C al 72 %, borde #FF7A1A de 1 dp y el texto «4:3» en #F2F4F5

Escenario: RF-007 — giro al poner el teléfono en horizontal
  Dado el botón «Flash» con ángulo 0°
  Cuando el teléfono pasa a horizontal y el botón recibe el ángulo 90°
  Entonces su icono aparece girado 90° en el mismo sitio
  Y la pantalla no se recrea ni se reinicia la vista de la cámara
```

### RF-008: Píldora sobre imagen

- **Historia:** HU-02
- **Patrón EARS:** Evento
- **Requisito:** CUANDO el usuario toca una píldora sobre imagen, el sistema DEBE ejecutar su acción; la píldora DEBE medir 40 dp de alto con fondo grafito translúcido al 72 %, borde blanco al 14 % (borde sobre imagen, igual bajo cualquier tema, A-14), un icono opcional de 16 dp a la izquierda y texto corto claro en una sola línea.

```gherkin
Escenario: RF-008 — píldora de perfil y nota
  Dado la píldora «Predeterminado · Obra Puente Norte» sobre la foto, con el icono de perfil en acento
  Cuando el usuario la toca
  Entonces se ejecuta la acción de cambiar perfil o nota
  Y antes del toque la píldora medía 40 dp de alto, con fondo #14181C al 72 %, borde blanco al 14 % y texto #F2F4F5
```

### RF-009: Fila de opciones emergente

- **Historia:** HU-02
- **Patrón EARS:** Evento
- **Requisito:** CUANDO se abre la fila de opciones junto a un botón del carril, el sistema DEBE mostrarla como una píldora de 48 dp de alto (A-02) con fondo de superficie oscura al 96 % (#1A1F23) y borde blanco al 14 % (A-14), con las opciones como píldoras de 36 dp y la opción vigente rellena de acento; CUANDO el usuario toca otra opción, el sistema DEBE marcarla como seleccionada y notificar la elección.

```gherkin
Escenario: RF-009 — elegir 16:9
  Dado la fila de opciones «4:3 · 16:9 · 1:1 · Full» abierta junto al botón de relación de aspecto, con «4:3» vigente en #FF7A1A
  Cuando el usuario toca «16:9»
  Entonces «16:9» pasa a estar rellena de #FF7A1A con texto #1A0E00
  Y se notifica la elección «16:9»
  Y la fila tenía 48 dp de alto, fondo #1A1F23 al 96 % y borde blanco al 14 %
```

### RF-010: Etiqueta de sección

- **Historia:** HU-01
- **Patrón EARS:** Universal
- **Requisito:** El sistema DEBE dibujar las etiquetas de sección a 11 sp en negrita, en mayúsculas, con un espaciado entre letras de 1,2 sp y en color de texto secundario; las cabeceras de sección que ya existen en Ajustes DEBEN adoptar este aspecto sin modificar las pantallas; la etiqueta DEBE admitir una acción de texto opcional alineada a la derecha, a 12 sp en negrita y color de acento, con área táctil de 48 dp, que ejecuta su acción al tocarla (A-15).

```gherkin
Escenario: RF-010 — cabecera existente de Ajustes
  Dado la pestaña Campos de Ajustes 2.0 con la cabecera «Campos adicionales»
  Cuando se muestra en tema claro
  Entonces la cabecera aparece como «CAMPOS ADICIONALES» a 11 sp en negrita con espaciado de 1,2 sp y color #5B6670
  Y ya no usa el color de acento

Escenario: RF-010 — etiqueta con acción de texto
  Dado la etiqueta «Campos visibles» de la subpantalla «Campos» con la acción «Reordenar»
  Cuando el usuario toca «Reordenar»
  Entonces se ejecuta la acción de reordenar
  Y antes del toque «CAMPOS VISIBLES» estaba a la izquierda a 11 sp y «Reordenar» a la derecha a 12 sp en negrita y #E8640F
```

### RF-011: Cabecera de pantalla

- **Historia:** HU-02
- **Patrón EARS:** Evento
- **Requisito:** CUANDO una pantalla tiene cabecera propia, el sistema DEBE mostrar una fila de 44 dp como mínimo, que crece con la etiqueta superior y con el tamaño de fuente del sistema sin recortar el título, con el botón «atrás» redondo de 44 dp (superficie con borde, centrado verticalmente) a la izquierda si la pantalla permite volver (el icono de «atrás» puede sustituirse por «cerrar» cuando la pantalla está en modo selección), el título a 28 sp en extranegrita con espaciado de −0,5 sp, una etiqueta de sección opcional sobre el título y las acciones a la derecha como botones redondos iguales al de «atrás», cada uno con su descripción accesible; CUANDO el usuario toca «atrás» o una acción, el sistema DEBE ejecutarla.

```gherkin
Escenario: RF-011 — galería con dos acciones
  Dado la cabecera «Galería» con «atrás» y las acciones «Estampar una foto existente» y «Seleccionar fotos»
  Cuando el usuario toca «Seleccionar fotos»
  Entonces se ejecuta la acción de seleccionar
  Y antes del toque la fila medía 44 dp, el título era «Galería» a 28 sp y los tres botones eran redondos de 44 dp con fondo blanco y borde #D5DAE0

Escenario: RF-011 — subpantalla con etiqueta superior
  Dado la cabecera de «Campos» con la etiqueta superior «Marca de agua»
  Cuando se muestra
  Entonces «MARCA DE AGUA» aparece a 11 sp sobre «Campos» a 28 sp
  Y la fila crece por encima de 44 dp sin recortar «Campos», con el botón «atrás» centrado verticalmente
```

### RF-012: Botones primario y secundario

- **Historia:** HU-02
- **Patrón EARS:** Evento
- **Requisito:** CUANDO el usuario toca un botón primario o secundario habilitado, el sistema DEBE ejecutar su acción; ambos DEBEN medir 40 dp de alto con esquinas de 12 dp; el primario DEBE ser de acento con texto claro en negrita y el secundario de superficie con borde y texto principal.

```gherkin
Escenario: RF-012 — guardar copia y cancelar
  Dado los botones «Guardar copia» (primario) y «Cancelar» (secundario) en tema claro
  Cuando el usuario toca «Guardar copia»
  Entonces se ejecuta la acción de guardar
  Y antes del toque «Guardar copia» era #E8640F con texto blanco y «Cancelar» blanco con borde #D5DAE0 y texto #15181B, ambos de 40 dp con esquinas de 12 dp
```

### RF-013: Tarjetas sin sombra

- **Historia:** HU-01
- **Patrón EARS:** Universal
- **Requisito:** El sistema DEBE dibujar la tarjeta de sección y la tarjeta de vista previa de la marca con esquinas de 16 dp, borde de 1 dp del color de borde y sin sombra; la tarjeta de vista previa DEBE tener siempre fondo de superficie oscura (#1A1F23), con independencia del tema.

```gherkin
Escenario: RF-013 — vista previa en tema claro
  Dado la pestaña Estilo de Ajustes 2.0 en tema claro
  Cuando se muestra la tarjeta de vista previa de la marca
  Entonces su fondo es #1A1F23, sus esquinas miden 16 dp, su borde es #D5DAE0 de 1 dp y no proyecta sombra

Escenario: RF-013 — tarjeta de sección
  Dado la tarjeta «Captura» de la pestaña Cámara de Ajustes 2.0 en tema claro
  Cuando se muestra
  Entonces tiene fondo blanco, esquinas de 16 dp, borde #D5DAE0 de 1 dp y ninguna sombra
```

### RF-014: Formas, títulos y elevaciones del lenguaje

- **Historia:** HU-01
- **Patrón EARS:** Universal
- **Requisito:** El sistema DEBE aplicar en toda la app las formas de grupo (16 dp), baldosa (10 dp) y píldora y los títulos de pantalla a 28 sp en extranegrita con espaciado de −0,5 sp (A-04), y DEBE dibujar los diálogos y las hojas inferiores del catálogo sin elevación tonal ni sombra propia, con el color de superficie puro y el título a 17 sp en seminegrita (proporción de diálogo, no la del título de pantalla).

```gherkin
Escenario: RF-014 — diálogo en tema oscuro
  Dado el diálogo «Restablecer ajustes» en tema oscuro
  Cuando se muestra
  Entonces su fondo es exactamente #1A1F23, sin aclarado por elevación
  Y su título «Restablecer ajustes» mide 17 sp en seminegrita

Escenario: RF-014 — título de Ajustes
  Dado la pantalla de Ajustes 2.0
  Cuando se muestra
  Entonces el título «Ajustes» mide 28 sp en extranegrita con espaciado de −0,5 sp
```

### RF-015: Las pantallas existentes cambian de aspecto sin tocarlas

- **Historia:** HU-03
- **Patrón EARS:** Estado
- **Requisito:** MIENTRAS las pantallas de 2.0 no se rediseñen (020, 021 y 022), el sistema DEBE mantenerlas funcionando con los controles compartidos ya reestilizados (interruptor propio en todas las filas con interruptor, selectores segmentados y chips nuevos, tarjetas sin sombra, cabeceras de sección nuevas, botón circular de la cámara con el aspecto del botón sobre imagen) sin modificar esas pantallas y sin perder ninguna opción ni comportamiento.

```gherkin
Escenario: RF-015 — fila con interruptor de Ajustes 2.0
  Dado la fila «Nivel de horizonte» de la pestaña Cámara de Ajustes 2.0
  Cuando el usuario la activa
  Entonces la fila muestra el interruptor propio activado con la pista en acento
  Y la preferencia se guarda y se aplica en la cámara igual que en 2.0

Escenario: RF-015 — botón circular de la cámara 2.0
  Dado la cámara 2.0 con el botón de flash
  Cuando el usuario lo toca
  Entonces el flash pasa al siguiente modo igual que en 2.0
  Y el botón tiene el fondo #14181C al 72 % y el borde blanco al 14 % del botón sobre imagen
  Y el botón de cambio de lente de la barra inferior tiene el mismo fondo al 72 % (única excepción registrada en A-07)

Escenario: RF-015 — diálogo de compartir de la galería 2.0
  Dado el diálogo de compartir con la opción «Quitar ubicación»
  Cuando se muestra
  Entonces la opción usa el interruptor propio y sigue conmutando el valor como en 2.0
```

### RF-016: Control deshabilitado

- **Historia:** HU-04
- **Patrón EARS:** No deseado
- **Requisito:** SI un control (interruptor, fila, chip, segmento, botón, botón o píldora sobre imagen) está deshabilitado, ENTONCES el sistema DEBE ignorar sus toques, mostrarlo al 45 % de opacidad sin cambiar sus colores y anunciarlo como deshabilitado al lector de pantalla.

```gherkin
Escenario: RF-016 — rumbo sin sensor
  Dado la fila «Rumbo» con el interruptor deshabilitado porque el teléfono no tiene brújula
  Cuando el usuario toca la fila y el interruptor
  Entonces el interruptor sigue desactivado y se muestra al 45 % de opacidad
  Y el lector de pantalla lo anuncia como deshabilitado
```

### RF-017: Texto que no cabe

- **Historia:** HU-04
- **Patrón EARS:** No deseado
- **Requisito:** SI el título de una fila, su resumen, el texto de una píldora sobre imagen o el título de una cabecera superan el ancho disponible, ENTONCES el sistema DEBE recortarlos con puntos suspensivos (en una línea el resumen de la fila de lista, la píldora y el título de cabecera; en dos líneas como máximo el título de fila y el subtítulo de la fila de ajustes existente, que conserva sus dos líneas de 2.0, A-05) sin desbordar la fila ni desplazar el remate ni los botones.

```gherkin
Escenario: RF-017 — resumen largo
  Dado la fila «Perfiles» con el resumen «Predeterminado, Obra Norte, Auditoría, Personal y Muestreo · hasta 5» en una pantalla de 360 dp de ancho
  Cuando se muestra
  Entonces el resumen ocupa una sola línea terminada en puntos suspensivos
  Y la flecha sigue alineada a la derecha dentro de la fila

Escenario: RF-017 — subtítulo de dos líneas en una fila existente
  Dado la opción «Quitar ubicación» del diálogo de compartir de la galería 2.0, cuyo subtítulo termina en «La marca visible no cambia», en una pantalla de 360 dp de ancho
  Cuando se muestra
  Entonces el subtítulo se ve completo en dos líneas
  Y el interruptor sigue alineado a la derecha
```

### RF-018: Colores del sistema

- **Historia:** HU-03
- **Patrón EARS:** Opcional
- **Requisito:** DONDE el usuario tenga activada la opción «Usar colores del sistema» (Android 12 o superior), el sistema DEBE usar el color de acento del sistema como acento de los controles propios (interruptores activados, segmentos seleccionados en oscuro, chips seleccionados en oscuro o sobre la foto, botones sobre imagen activos y botón primario), conservando el resto de reglas de este lenguaje.

```gherkin
Escenario: RF-018 — acento azul del sistema
  Dado un teléfono con Android 14, fondo de pantalla azul y la opción «Usar colores del sistema» activada
  Cuando el usuario activa un interruptor en Ajustes
  Entonces la pista del interruptor usa el azul del sistema en lugar de #E8640F
  Y las baldosas, las formas y los tamaños no cambian
```

## 5. Requisitos no funcionales

- **RNF-001 (Accesibilidad, área táctil):** todo control interactivo responde en un área de 48 × 48 dp como mínimo aunque su dibujo sea menor (interruptor 46 × 26 dp, botón sobre imagen 44 dp, píldora 40 dp, botón 40 dp, chip y segmento 36 dp); el área extra es invisible y no cambia la separación visual del lienzo.
- **RNF-002 (Accesibilidad, descripción):** ningún control sin texto visible se muestra sin descripción accesible; la descripción la aporta la pantalla que lo usa (el catálogo no contiene textos propios); los interruptores anuncian su estado y los chips y segmentos su selección.
- **RNF-003 (Contraste):** el texto de cada control mantiene un contraste de 4,5:1 o mayor frente al fondo del propio control en tema claro y oscuro, con dos excepciones registradas: el texto en acento del segmento seleccionado en tema claro (3,4:1, A-03) y los controles deshabilitados (opacidad 45 %).
- **RNF-004 (Compatibilidad):** los controles se ven y funcionan igual en Android 8.0 (API 26) a Android 16, en tema claro, oscuro y sistema, con y sin colores del sistema, y con el tamaño de fuente del sistema aumentado hasta el 130 % (los textos crecen; las medidas en dp no).
- **RNF-005 (Rendimiento):** cambiar el estado de un interruptor, una selección o un botón activo se refleja en el siguiente cuadro y su transición dura 200 ms como máximo; ningún control decodifica imágenes ni realiza trabajo fuera del hilo de interfaz.
- **RNF-006 (Mantenibilidad):** cada control nuevo tiene una vista previa en claro y en oscuro en el entorno de desarrollo, y toda regla de color o medida que pueda comprobarse sin pantalla (tintes de baldosa, colores de interruptor, chip y segmento por tema, formas, títulos, opacidad de deshabilitado) está cubierta por una prueba automática.

## 6. Casos límite

- Texto vacío en un chip o en una píldora sobre imagen: se muestra solo el icono, con el ancho mínimo de la forma.
- Fila sin resumen: el título se centra verticalmente en los 56 dp.
- Fila sin baldosa: el título empieza en el borde interior de la fila (12 dp).
- Grupo de lista sin filas: no se dibuja nada (ni borde ni alto).
- Fila con interruptor y acción propia: dos objetivos táctiles independientes (la fila abre, el interruptor conmuta); con lector de pantalla se anuncian como dos elementos. Sin acción propia, la fila y su interruptor son un único elemento para el lector de pantalla (se anuncia un solo interruptor).
- Fila de opciones emergente con más opciones de las que caben en el ancho: las opciones se desplazan horizontalmente dentro de la píldora sin crecer en alto.
- Botón sobre imagen con texto de más de 4 caracteres: el texto se reduce hasta 10 sp antes de recortarse (solo se esperan «4:3», «16:9», «1:1», «Full»).
- Título de cabecera largo («Contador y nombre de archivo»): una línea con puntos suspensivos; las acciones conservan su sitio.
- Cabecera con etiqueta superior y fuente del sistema al 130 %: la fila crece por encima de 44 dp; el título no se recorta en alto y los botones quedan centrados verticalmente.
- Título de diálogo o de hoja de más de una línea (incluidos los seis diálogos, la ficha del visor y el estado vacío de la galería que no usan los diálogos y hojas del catálogo y pasan a 28 sp, A-04): se parte en dos líneas; no se recorta.
- Tamaño de fuente del sistema al 130 %: las filas crecen en alto por encima de 56 dp sin recortar el texto; el interruptor y las baldosas no cambian de tamaño.
- Colores del sistema activados en tema claro: el chip seleccionado sigue usando el color del texto principal (no el acento) y el segmento seleccionado sigue siendo blanco con texto en el acento del sistema.
- Cámara, visor de fotos y vista previa de Ajustes: los controles sobre imagen (botón, píldora, fila emergente y chip sobre imagen) son siempre oscuros, con fondo al 72 % y borde blanco al 14 %, aunque el tema de la app sea claro (A-14).
- Interruptor tocado dos veces seguidas antes de terminar la transición: queda en el estado de la última pulsación; la transición no se encola.
- Giro de 180° de un botón sobre imagen: el contenido gira y el área táctil no cambia.
- Fila deshabilitada con interruptor deshabilitado: el 45 % de opacidad se aplica una sola vez (la fila atenúa baldosa, título y resumen; el remate se atenúa por su cuenta); no se acumula.

## 7. Fuera de alcance

- Cambiar las pantallas: la cámara (opción B, inmersiva con carril lateral) es la especificación 020; el centro de ajustes por secciones (opción A) es la 021; la galería es la 022. Aquí solo cambian los controles compartidos.
- Las opciones descartadas por el propietario: cámara A (bandas y panel rápido, lienzos `Main.dc.html` y `CamaraAPanel.dc.html`) y ajustes B (pestañas con iconos, `AjustesB.dc.html`).
- Nuevas funcionalidades o cambios de comportamiento de las especificaciones 010 a 018: todas las opciones siguen existiendo; solo cambian de aspecto.
- Lo que no cambia por decisión del propietario: la parte baja de la cámara (miniatura de galería, disparador, cambio de lente, preajustes y dial de zoom), el deslizador de exposición, el anillo de enfoque, la marca de agua en vivo, la vista previa de la marca en la cámara, el visor de fotos (su restyle de botones es de la 022) y la galería por días. Única excepción registrada: el fondo del botón de cambio de lente pasa del 78 % al 72 % al dibujarse con el botón sobre imagen, tal como lo dibuja el lienzo de la cámara B (A-07).
- Los seis diálogos, la ficha del visor y el estado vacío de la galería que no usan los diálogos y hojas del catálogo: sus títulos pasan a 28 sp por el cambio del estilo de título (A-04); pasarlos al catálogo corresponde a la especificación de su pantalla (020 cámara, 021 ajustes, 022 galería).
- La acción «Reordenar» de la subpantalla «Campos»: aquí solo existe la acción de texto de la etiqueta de sección (RF-010); abrir con ella el reordenado de campos lo compone la 021.
- La opción «Usar colores del sistema»: sigue funcionando igual; no se cambia su lógica ni su valor por defecto.
- Controles no incluidos en el catálogo: deslizador horizontal, indicador de carga, campos de texto, menús desplegables y botones de texto de los diálogos (siguen con el aspecto de la plataforma; la 021 decidirá sobre ellos).
- El interruptor crudo de la sección «Campos visibles» y las tres secciones de Ajustes con tarjeta de contorno de la plataforma (campos visibles, nota, posición): no pasan por el catálogo y se reescriben en la 021 (A-11).
- Retirar el botón circular antiguo de la cámara y la barra superior antigua: se retiran cuando la 020, la 021 y la 022 dejen de usarlos.
- Iconografía nueva: se usan los iconos de la biblioteca ya incluida.
- Animaciones más allá de la transición del pulgar del interruptor y del estado seleccionado.
- Pruebas de interfaz instrumentadas o de captura de pantalla (F-43, rechazada para 2.0).

## 8. Aclaraciones

| ID | Pregunta | Decisión | Fecha |
|----|----------|----------|-------|
| A-01 | ¿Se escriben las pruebas antes de cada tarea, como pide el flujo? | No en esta especificación: pruebas al final por decisión del propietario para avanzar rápido. Las pruebas existen (tintes, colores por tema, formas, títulos, opacidad y pruebas de tema existentes) pero se escriben en la última fase, «Pruebas y cierre»; cada tarea de implementación termina con la compilación del módulo y la verificación de estilo. Toda prueba existente que una tarea rompa se ajusta en esa misma tarea (la prueba de tipografía al cambiar los títulos), de modo que cada fase termina con la suite del módulo en verde. | 2026-10-26 |
| A-02 | El lienzo dibuja el selector segmentado y la fila de opciones emergente con 44 dp de alto (36 dp de opción + 4 dp de relleno). ¿Se respeta aunque el área táctil mínima sea 48 dp? | Los contenedores de opciones miden 48 dp de alto: 36 dp de opción con 6 dp de relleno arriba y abajo y 4 dp a los lados. Así cada opción responde en 48 dp sin inventar áreas invisibles que rompan la separación del lienzo. | 2026-10-26 |
| A-03 | El segmento seleccionado en tema claro lleva texto en acento sobre blanco (3,4:1), por debajo de 4,5:1. ¿Se cambia el color? | Se mantiene el lienzo: el estado seleccionado se distingue también por el relleno blanco y el borde, y el texto es corto y en negrita. Queda registrado como excepción de RNF-003. | 2026-10-26 |
| A-04 | El estilo de título de pantalla pasa a 28 sp en extranegrita y lo heredarían los títulos de diálogos, hojas inferiores y estados vacíos. ¿Se mantiene un estilo aparte para ellos? | El lienzo limita los 28 sp a «títulos de pantalla». Los diálogos y las hojas del catálogo no los heredan: usan el título medio existente (17 sp en seminegrita), proporcionado al tamaño del diálogo, sin añadir un estilo nuevo. El cambio del estilo de título alcanza de forma inevitable a los seis diálogos, a la ficha del visor y al estado vacío de la galería que no usan el catálogo; queda registrado como riesgo en el plan, se revisa en dispositivo y los títulos largos se parten en dos líneas. | 2026-10-26 |
| A-05 | La fila de ajustes existente (icono, título, subtítulo, control al final) y la fila de lista nueva se parecen. ¿Se mantienen las dos? | Sí, con un único dibujo interno: la fila existente conserva su forma de uso, su alto mínimo de 64 dp, su icono plano de 24 dp (sin baldosa: la baldosa neutra significa «apagado») y su subtítulo de hasta dos líneas, como en 2.0, para no perder texto en las pantallas que no se tocan; adopta el título a 15 sp, el resumen a 12 sp y el interruptor propio. La fila de lista es la variante con baldosa, remate fijo (flecha, interruptor o ninguno) y resumen de una línea, de 56 dp. Eliminar la fila existente tocaría cinco pantallas (fuera de alcance). | 2026-10-26 |
| A-06 | ¿La cabecera de sección existente en Ajustes (acento, 12 sp) se queda como está? | No: pasa a dibujarse con la etiqueta de sección nueva (11 sp, texto secundario). Así Ajustes 2.0 cambia de aspecto sin tocarlo y no hay dos etiquetas distintas. | 2026-10-26 |
| A-07 | ¿Qué pasa con el botón circular de la cámara 2.0 hasta que la 020 lo sustituya? | Se conserva con su forma de uso y se dibuja con el botón sobre imagen nuevo, así la cámara 2.0 cambia de aspecto sin tocarla. La 020 lo retira al sustituir sus usos. Única excepción al «no cambia» de la barra inferior: el botón de cambio de lente pasa del fondo al 78 % al 72 % del botón sobre imagen, como lo dibuja el lienzo de la cámara B; el cambio es imperceptible y queda registrado en «Fuera de alcance». | 2026-10-26 |
| A-08 | El lienzo usa #B8C0C8 para el borde del pulgar apagado y el chip discontinuo, distinto del borde normal #D5DAE0. ¿Se añade un color? | El «borde fuerte» en tema claro pasa de #D5DAE0 a #B8C0C8; en oscuro sigue siendo blanco al 14 %. Solo lo usan el pulgar apagado del interruptor y el chip discontinuo: la tarjeta de vista previa lleva el borde normal (inventario; el lienzo la dibuja sin borde) y los controles sobre imagen llevan su propio borde (A-14). Fuera del catálogo nuevo solo lo usa el deslizador vertical de exposición de la cámara, que sigue en blanco al 14 % por estar siempre en tema oscuro. | 2026-10-26 |
| A-09 | El inventario del botón sobre imagen no menciona el giro con el sensor, que la cámara necesita (0°, 90°, 180°, 270°). | El botón sobre imagen acepta un ángulo de giro, como el botón circular al que sustituye; la píldora sobre imagen gira desde fuera con la caja rotada que ya usan los chips de la cámara. | 2026-10-26 |
| A-10 | ¿Cómo se ve un chip seleccionado en tema oscuro, donde el lienzo solo muestra chips sobre la foto? | En tema oscuro y sobre la foto el chip seleccionado se rellena de acento con texto sobre acento (como el zoom y la relación de aspecto del lienzo de la cámara); en tema claro, relleno del color del texto principal con texto invertido. | 2026-10-26 |
| A-11 | Las tres secciones de Ajustes con controles crudos de la plataforma («Campos visibles», «Nota», «Posición») no comparten nada con el catálogo. ¿Se migran aquí? | No: son pantallas y las reescribe la 021. Hasta entonces, el interruptor de «Campos visibles» conserva el aspecto de la plataforma (riesgo documentado en el plan). | 2026-10-26 |
| A-12 | ¿Las acciones de la cabecera de pantalla se dibujan con un hueco libre o con una lista tipada? | Lista tipada (icono, descripción accesible y acción): la cabecera dibuja los botones redondos iguales y garantiza la descripción accesible; las pantallas no pueden poner ahí otra cosa. | 2026-10-26 |
| A-13 | ¿Se añaden textos al catálogo (p. ej. «Atrás»)? | No: ningún texto propio; títulos, etiquetas y descripciones accesibles llegan siempre de la pantalla que usa el control (regla de cero textos quemados, con cada pantalla dueña de sus recursos bilingües). | 2026-10-26 |
| A-14 | Los controles sobre imagen llevan «borde fuerte», que en tema claro pasa a #B8C0C8 opaco (A-08). La 021 pone la píldora de perfil sobre la vista previa de Ajustes en tema claro: ¿se vería con borde gris? | No: los controles sobre imagen (botón, píldora, fila emergente y chip sobre imagen) llevan un borde propio «sobre imagen», blanco al 14 % en ambos temas, distinto del borde fuerte. Así se ven igual bajo cualquier tema y las pruebas de color se cumplen en claro y en oscuro. | 2026-10-26 |
| A-15 | El lienzo de la subpantalla «Campos» muestra la acción «Reordenar» (12 sp, negrita, acento) en la línea de la etiqueta «Campos visibles». ¿Quién la dibuja? | La etiqueta de sección admite una acción de texto opcional (12 sp en negrita, acento, área táctil de 48 dp), tipada como las acciones de la cabecera, para que la 021 no la dibuje a mano ni use el botón de texto de la plataforma. | 2026-10-26 |
| A-16 | El lienzo de la cámara B dibuja el botón del carril con el selector abierto (fondo translúcido, borde de acento, texto claro). ¿Lo dibuja la 020 encima del botón? | No: el botón sobre imagen tiene el estado «selector abierto» (borde de acento de 1 dp sobre el fondo translúcido); si coincide con el estado activo, prevalece el activo. La 020 lo usa en lugar de dibujar un borde manual. | 2026-10-26 |
| A-17 | El lienzo de Ajustes dibuja la flecha de la fila en #9BA4AC también en tema claro, más clara que el texto secundario (#5B6670). ¿Qué color lleva? | #9BA4AC en ambos temas, como color propio de la flecha (es un adorno, no texto; no le aplica el contraste de 4,5:1). | 2026-10-26 |
| A-18 | Revisión en dispositivo: con cinco opciones en español («Ninguna · Tercios · Áurea · Diagonales · Cruz») los segmentos a partes iguales recortan «Diagonales» al 100 % y casi todas las etiquetas al 130 %. ¿Cómo reparte el ancho el selector segmentado (RF-005)? | Los segmentos miden lo mismo cuando cada etiqueta cabe en su parte; si alguna no cabe, cada segmento mide su etiqueta más una parte igual del espacio sobrante; si ni así caben en una fila (fuente grande), los segmentos pasan en orden a una segunda fila dentro del mismo contenedor, que crece en alto. Colores, alturas y esquinas de RF-005 no cambian. | 2026-10-26 |
| A-19 | Revisión en dispositivo: al 130 % «Contador y nombre de archivo» y «2 seleccionadas» se recortaban con puntos suspensivos. ¿Cómo cumple la cabecera «sin recortar el título» (RF-011)? | El título a 28 sp ocupa hasta tres líneas, partidas entre palabras; si una palabra no cabe entera en una línea o el título no entra en tres, baja de 1 en 1 sp hasta 18 sp (escalados con la fuente del sistema) y solo en ese mínimo se recorta. La cabecera respeta también la barra de navegación y el recorte de pantalla a los lados en horizontal. | 2026-10-26 |
| A-20 | El chip discontinuo («+ Nuevo») se anunciaba como opción marcable sin marcar. ¿Qué semántica tiene? | Es una acción: se expone como botón, sin estado de selección. Los chips de los otros dos estilos siguen siendo opciones seleccionables. | 2026-10-26 |

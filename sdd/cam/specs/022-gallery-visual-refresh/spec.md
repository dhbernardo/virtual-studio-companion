# Especificación 022: Galería y visor: refresco visual

> **Estado:** Aprobado
> **Creada:** 2026-10-26 · **Carpeta:** `specs/022-gallery-visual-refresh/`
> **Origen:** rediseño 2.1 decidido por el propietario el 2026-10-26 (lienzos `docs/plan-2.0/redesign-2.1/Galeria.dc.html` y `Lenguaje.dc.html`). Consume los controles propios de la especificación 019; es independiente de la 020 (cámara) y de la 021 (Ajustes).

## 1. Contexto y objetivo

La galería, el visor y la pantalla «Estampar foto» (especificaciones 017 y 018) funcionan bien, pero visten controles genéricos: barra superior estándar con iconos sueltos, botones genéricos en el estado vacío, en el error de importación y en la ficha, miniaturas cuadradas pegadas sin margen ni esquinas redondeadas, y cabeceras de día sin recuento. Con el rediseño 2.1 la cámara (020) y Ajustes (021) pasan al lenguaje «Expedición» ejecutado de otra forma: sin sombras, superficies separadas por contraste y un borde fino, botones redondos, títulos de pantalla de 28 sp y controles propios. Si la galería no cambia con ellas, parecerá de otra aplicación.

Cuando esta funcionalidad esté hecha, las tres pantallas de la galería hablarán el mismo lenguaje que el resto de la app: cabecera con botón redondo de volver, título «Galería» de 28 sp y dos acciones redondas (estampar una foto existente y seleccionar); cabeceras de día con el nombre del día y el número de fotos; rejilla de tres columnas con 5 dp de separación y miniaturas con esquinas de 8 dp; selección múltiple como hoy, con el borde de acento del nuevo lenguaje; visor con botones redondos translúcidos y el nombre de archivo; y «Estampar foto» con los botones y el selector propios (su barra superior se conserva, A-10); los tres títulos de la galería que el nuevo estilo de título de pantalla alcanzaría sin pasar por el catálogo (ficha del visor, diálogo de compartir y estado vacío) se quedan en la proporción de diálogo (RF-011, A-11). Ninguna función de las especificaciones 017 y 018 desaparece: las opciones siguen existiendo y solo cambian de aspecto, con una única novedad: la entrada al modo selección desde la cabecera, que termina como hoy.

## 2. Actores

- **Técnico de campo:** revisa, comparte y elimina las fotos del día; espera encontrar las acciones en el mismo sitio que en la cámara y en Ajustes.
- **Supervisor:** busca las fotos de un día concreto y necesita saber cuántas hay sin contarlas.
- **Propietario del producto:** decidió el lenguaje visual, los lienzos y que las pruebas se escriban al final (A-01).

## 3. Historias de usuario

- **HU-01 (P1):** Como técnico de campo, quiero que la galería tenga la cabecera, los botones y la rejilla del nuevo lenguaje visual, para reconocer la app como una sola y encontrar cada acción donde ya la busco en la cámara y en Ajustes.
- **HU-02 (P2):** Como supervisor, quiero ver cuántas fotos hay en cada día de la galería, para saber de un vistazo cuánto se documentó sin contar miniaturas.
- **HU-03 (P2):** Como usuario, quiero que el visor, «Estampar foto» y los diálogos y mensajes de la galería usen los mismos botones, selectores y tamaños de título que el resto de la app, para que ninguna pantalla parezca de otra aplicación.

## 4. Requisitos funcionales

### RF-001: Cabecera de la galería

- **Historia:** HU-01
- **Patrón EARS:** Evento
- **Requisito:** CUANDO el usuario abre la galería, el sistema DEBE mostrar una cabecera con un botón redondo para volver a la cámara, el título «Galería» con el tamaño de título de pantalla (28 sp) y, a la derecha, las acciones «Estampar foto existente» (solo si la importación está habilitada en remoto, especificación 018 RF-002) y «Seleccionar fotos» como botones redondos del mismo tamaño que el de volver.

```gherkin
Escenario: RF-001 — galería con fotos e importación habilitada
  Dado que el usuario tiene 10 fotos de la app y la importación está habilitada en remoto
  Cuando abre la galería
  Entonces ve un botón redondo para volver, el título «Galería» y dos botones redondos: «Estampar foto existente» y «Seleccionar fotos»

Escenario: RF-001 — importación desactivada en remoto
  Dado que el usuario tiene 10 fotos de la app y la importación está desactivada en remoto
  Cuando abre la galería
  Entonces ve el botón de volver, el título «Galería» y un solo botón redondo: «Seleccionar fotos»
```

### RF-002: «Seleccionar fotos» sin fotos

- **Historia:** HU-01
- **Patrón EARS:** No deseado
- **Requisito:** SI la galería no tiene fotos cargadas (está vacía o aún no llegó la primera página), ENTONCES el sistema NO DEBE mostrar la acción «Seleccionar fotos» y DEBE conservar el resto de la cabecera (volver, título y, si procede, «Estampar foto existente»).

```gherkin
Escenario: RF-002 — galería vacía
  Dado que el usuario aún no tomó fotos
  Cuando abre la galería
  Entonces ve el botón de volver y el título «Galería» sin la acción «Seleccionar fotos»
  Y ve el mensaje «Aún no hay fotos» con el botón «Ir a la cámara»
```

### RF-003: Entrar y salir del modo selección desde la cabecera

- **Historia:** HU-01
- **Patrón EARS:** Evento
- **Requisito:** CUANDO el usuario toca «Seleccionar fotos», el sistema DEBE entrar en modo selección sin ninguna foto marcada y mantenerlo hasta que marque alguna foto o toque «Cancelar selección»; una vez marcada alguna foto, el modo DEBE terminar como hoy: al desmarcar la última foto, al tocar «Cancelar selección», al compartir o al eliminar las fotos marcadas. La pulsación larga sigue siendo la entrada alternativa.

```gherkin
Escenario: RF-003 — entrar desde la cabecera
  Dado que el usuario está en la galería con 10 fotos
  Cuando toca «Seleccionar fotos»
  Entonces la galería entra en modo selección con 0 fotos marcadas
  Y al tocar una miniatura esa foto queda marcada en lugar de abrirse en el visor

Escenario: RF-003 — desmarcar la última foto vuelve a la cabecera normal
  Dado que el usuario entró en modo selección con una pulsación larga sobre «IMG_0001.jpg»
  Cuando toca «IMG_0001.jpg» para desmarcarla
  Entonces la galería vuelve a la cabecera normal sin ninguna foto marcada, como hoy
  Y al tocar una miniatura esta se abre en el visor

Escenario: RF-003 — salir con «Cancelar selección»
  Dado que el usuario está en modo selección con 2 fotos marcadas
  Cuando toca «Cancelar selección»
  Entonces la galería vuelve a la cabecera normal sin ninguna foto marcada
  Y las 2 fotos siguen en la galería
```

### RF-004: Cabecera y marca de selección

- **Historia:** HU-01
- **Patrón EARS:** Estado
- **Requisito:** MIENTRAS el modo selección esté activo, el sistema DEBE mostrar en la cabecera «N seleccionadas» (o «Selecciona fotos» si no hay ninguna marcada), el botón redondo «Cancelar selección» a la izquierda y las acciones Compartir y Eliminar como botones redondos habilitados solo con al menos una foto marcada, y DEBE resaltar cada foto marcada con un borde del color de acento y una marca de verificación.

```gherkin
Escenario: RF-004 — tres fotos marcadas
  Dado que el usuario está en modo selección
  Cuando marca 3 fotos
  Entonces la cabecera muestra «3 seleccionadas» con Compartir y Eliminar habilitados
  Y las 3 miniaturas tienen borde del color de acento y una marca de verificación

Escenario: RF-004 — ninguna foto marcada
  Dado que el usuario acaba de tocar «Seleccionar fotos»
  Cuando mira la cabecera
  Entonces lee «Selecciona fotos» y Compartir y Eliminar están deshabilitados
  Y ninguna miniatura tiene borde de acento
```

### RF-005: Cabeceras de día con recuento

- **Historia:** HU-02
- **Patrón EARS:** Evento
- **Requisito:** CUANDO la galería muestra las fotos de un día, el sistema DEBE encabezarlas con «Hoy», «Ayer» o la fecha en el formato del dispositivo (día y mes si la foto es del año en curso, como «23 de octubre»; con el año si es de otro año, como «15 de marzo de 2025») y, a continuación, el número de fotos de ese día en singular o plural («1 foto», «4 fotos») en el idioma del dispositivo.

```gherkin
Escenario: RF-005 — hoy y ayer
  Dado 4 fotos de hoy y 1 de ayer
  Cuando el usuario abre la galería
  Entonces ve la cabecera «Hoy» con «4 fotos» y debajo «Ayer» con «1 foto»

Escenario: RF-005 — día anterior a ayer
  Dado 3 fotos del 23 de octubre de 2026 y que hoy es 26 de octubre de 2026
  Cuando el usuario abre la galería
  Entonces ve la cabecera «23 de octubre» con «3 fotos», sin el año

Escenario: RF-005 — foto de otro año
  Dado 2 fotos del 15 de marzo de 2025 y que hoy es 26 de octubre de 2026
  Cuando el usuario abre la galería
  Entonces ve la cabecera «15 de marzo de 2025» con «2 fotos»

Escenario: RF-005 — cambio de año
  Dado 2 fotos del 31 de diciembre de 2026 y que hoy es 1 de enero de 2027
  Cuando el usuario abre la galería
  Entonces ve la cabecera «Ayer» con «2 fotos»
```

### RF-006: Rejilla de tres columnas

- **Historia:** HU-01
- **Patrón EARS:** Universal
- **Requisito:** El sistema DEBE disponer las miniaturas, cuadradas, en tres columnas en un teléfono en vertical, con 5 dp de separación entre miniaturas, 16 dp de margen a cada lado y esquinas redondeadas de 8 dp; en horizontal o en pantallas más anchas DEBE añadir columnas del mismo ancho mínimo en lugar de ensanchar las miniaturas.

```gherkin
Escenario: RF-006 — teléfono en vertical
  Dado un teléfono de 390 dp de ancho en vertical con 7 fotos de hoy
  Cuando el usuario abre la galería
  Entonces ve tres columnas de miniaturas cuadradas con esquinas redondeadas y 5 dp entre ellas
  Y la tercera fila tiene una sola miniatura alineada a la izquierda

Escenario: RF-006 — teléfono en horizontal
  Dado el mismo teléfono girado en horizontal (844 dp de ancho)
  Cuando el usuario mira la galería
  Entonces ve más de tres columnas de miniaturas del mismo tamaño que en vertical
  Y la separación sigue siendo de 5 dp
```

### RF-007: Botones propios donde había genéricos

- **Historia:** HU-03
- **Patrón EARS:** Universal
- **Requisito:** El sistema DEBE usar el botón principal propio de la app en «Ir a la cámara» (galería vacía) y «Guardar copia» (estampar foto), y el botón secundario propio en «Volver» (error de importación), «Abrir en mapa» y «Copiar coordenadas» (ficha), conservando sus textos, sus iconos, su estado habilitado o deshabilitado y sus acciones.

```gherkin
Escenario: RF-007 — galería vacía
  Dado que el usuario aún no tomó fotos
  Cuando toca el botón principal «Ir a la cámara»
  Entonces vuelve a la cámara

Escenario: RF-007 — ficha con coordenadas
  Dado una foto con coordenadas abierta en el visor
  Cuando el usuario abre la ficha
  Entonces ve «Abrir en mapa» y «Copiar coordenadas» como botones secundarios propios, con sus iconos, uno bajo otro
  Y al tocar «Copiar coordenadas» el portapapeles recibe las coordenadas (especificación 017 RF-010)

Escenario: RF-007 — guardar copia deshabilitado
  Dado la pantalla «Estampar foto» mientras aún se resuelven los datos
  Cuando el usuario mira el botón principal «Guardar copia»
  Entonces está deshabilitado hasta que los datos están resueltos
```

### RF-008: Barra del visor

- **Historia:** HU-03
- **Patrón EARS:** Evento
- **Requisito:** CUANDO el usuario abre una foto en el visor, el sistema DEBE mostrar en la franja superior oscura una barra sin fondo propio con botones redondos translúcidos para volver, ver la galería, compartir, ver la ficha y eliminar, y el nombre de archivo de la foto en la tipografía de datos entre el botón de volver y las acciones.

```gherkin
Escenario: RF-008 — abrir una foto
  Dado la foto «IMG_20261025_072927.jpg» en la galería
  Cuando el usuario la abre en el visor
  Entonces ve el nombre «IMG_20261025_072927.jpg» en tipografía de datos y cinco botones redondos translúcidos
  Y al tocar el botón de ficha se abre la ficha de la foto (especificación 017 RF-008)
```

### RF-009: Nombre de archivo largo en el visor

- **Historia:** HU-03
- **Patrón EARS:** No deseado
- **Requisito:** SI el nombre de archivo no cabe en el espacio entre los botones, ENTONCES el sistema DEBE recortarlo en una sola línea con puntos suspensivos sin ocultar, encoger ni desplazar ningún botón.

```gherkin
Escenario: RF-009 — nombre con proyecto largo en un teléfono estrecho
  Dado la foto «IMG_OBRA_PUENTE_NORTE_TRAMO_2_0001.jpg» y un teléfono de 360 dp de ancho en vertical
  Cuando el usuario la abre en el visor
  Entonces el nombre aparece recortado con puntos suspensivos en una línea
  Y los cinco botones redondos siguen completos y pulsables
```

### RF-010: Selector de origen y botones de «Estampar foto»

- **Historia:** HU-03
- **Patrón EARS:** Evento
- **Requisito:** CUANDO el usuario elige una foto para estampar, el sistema DEBE mostrar la pantalla de confirmación con su barra superior actual, el selector de origen «Datos de la foto · Datos actuales» con el aspecto del nuevo lenguaje y el botón principal propio «Guardar copia» (RF-007), sin cambiar la vista previa, los avisos ni el guardado (especificación 018).

```gherkin
Escenario: RF-010 — confirmación con el nuevo lenguaje
  Dado que la importación está habilitada y el usuario elige «IMG_2024.jpg»
  Cuando se abre la confirmación
  Entonces ve la barra superior «Estampar foto» como hoy, el selector «Datos de la foto · Datos actuales» con el aspecto nuevo y el botón principal «Guardar copia»
  Y al elegir «Datos actuales» la marca de la vista previa cambia a la hora y ubicación actuales (especificación 018 RF-003)
```

### RF-011: Títulos de la ficha, del diálogo de compartir y del estado vacío

- **Historia:** HU-03
- **Patrón EARS:** Universal
- **Requisito:** El sistema DEBE mostrar el título de la ficha del visor («Ficha Técnica»), el del diálogo de compartir («Compartir» o «N fotos») y el del estado vacío de la galería («Aún no hay fotos») con el tamaño de título de diálogo del lenguaje visual (17 sp en seminegrita, el mismo que los diálogos y hojas propios de la especificación 019), no con el tamaño de título de pantalla (28 sp), conservando sus textos y su posición.

```gherkin
Escenario: RF-011 — título de la ficha
  Dado una foto abierta en el visor
  Cuando el usuario abre la ficha
  Entonces el título «Ficha Técnica» mide 17 sp en seminegrita, en una línea, sobre los campos de siempre

Escenario: RF-011 — título del diálogo de compartir
  Dado que el usuario está en modo selección con 2 fotos marcadas
  Cuando toca Compartir
  Entonces el título «2 fotos» del diálogo mide 17 sp en seminegrita y el interruptor «Quitar ubicación» sigue debajo

Escenario: RF-011 — título del estado vacío
  Dado que el usuario aún no tomó fotos
  Cuando abre la galería
  Entonces «Aún no hay fotos» mide 17 sp en seminegrita bajo la cabecera «Galería» de 28 sp
```

## 5. Requisitos no funcionales

- **RNF-001 (Memoria):** las miniaturas se siguen decodificando a 128 px de lado como máximo con la misma caché acotada; las esquinas redondeadas y el borde de selección se aplican al dibujar, sin crear ningún bitmap adicional por miniatura.
- **RNF-002 (Accesibilidad):** todo botón redondo mide al menos 44 dp y tiene descripción de contenido; la miniatura marcada se anuncia como «Foto X, seleccionada» como hoy; el texto de títulos, cabeceras de día y recuentos mantiene un contraste de al menos 4,5:1 sobre su fondo en los temas claro y oscuro.
- **RNF-003 (Tema):** la galería y «Estampar foto» siguen el tema claro, oscuro o del sistema elegido en Ajustes; el visor es siempre oscuro; ninguna superficie nueva usa sombra: se separa por contraste y un borde de 1 dp.
- **RNF-004 (Rendimiento):** abrir la galería con 60 fotos no añade decodificaciones ni consultas respecto a hoy; entrar o salir del modo selección y marcar fotos no recarga la lista.

## 6. Casos límite

- Galería cargando la primera página: «Seleccionar fotos» no aparece hasta que llega la primera foto (RF-002); el estado vacío solo se muestra con la carga terminada, como hoy.
- Importación desactivada en remoto y galería vacía: la cabecera queda con el botón de volver y el título.
- Día con una sola foto: «1 foto» (RF-005); nunca «1 fotos».
- Medianoche con la galería abierta: las cabeceras se recalculan al volver a la pantalla (recarga al reanudar), «Hoy» pasa a «Ayer».
- Zona horaria: el día de cada foto se calcula con la zona del dispositivo, como hoy.
- Foto con fecha posterior a hoy (reloj mal ajustado): cabecera con la fecha (con año si es de otro año), nunca «Hoy» ni «Ayer».
- Compartir o eliminar sin ninguna foto marcada: las acciones están deshabilitadas y no abren ningún diálogo (RF-004).
- Volver del visor en modo selección: la lista no se recarga (como hoy); al salir del modo se recarga en la siguiente reanudación.
- Visor con la ficha aún sin cargar: la barra muestra «Previsualización» hasta que llega el nombre de archivo, como hoy.
- Giro del teléfono en el visor: la barra conserva los cinco botones y el nombre; la foto deslizada se conserva (especificación 017).
- Nombre de archivo con proyecto largo o pantalla de 360 dp: RF-009.
- Error al cargar la galería: el mensaje de error y la rejilla vacía se comportan como hoy; la cabecera no muestra «Seleccionar fotos».
- Rejilla con una sola foto: una miniatura alineada a la izquierda con el mismo tamaño que tendría en una fila llena.
- Títulos de la ficha, del diálogo de compartir y del estado vacío (RF-011) en inglés («Technical Details», «No photos yet») o con la fuente del sistema al 130 %: a 17 sp caben en una línea en un teléfono de 360 dp; si no caben, se parten en dos líneas sin recortarse.

## 7. Fuera de alcance

- Los controles compartidos (interruptor, baldosa, botones, cabecera, segmentado): los define la especificación 019; aquí solo se consumen.
- La cámara (opción B, especificación 020) y Ajustes (opción A, especificación 021).
- Las opciones descartadas por el propietario: cámara A («bandas y panel rápido») y Ajustes B («pestañas con iconos»).
- Cambiar el flujo de compartir, el contenido del diálogo «Quitar ubicación» (su interruptor cambia solo por la 019; su título, RF-011) o el límite de 100 fotos.
- Rediseñar la ficha técnica (hoja, campos, orden, iconos): solo cambian sus dos botones, que conservan sus iconos (RF-007), y el tamaño de su título (RF-011).
- Migrar la ficha, el diálogo de compartir o el estado vacío a la hoja y al diálogo propios de la 019: solo se fija el tamaño de sus títulos (RF-011, A-11).
- Cambiar la importación (origen de los datos, avisos, guardado) o la carga por páginas de 60 fotos.
- Cambiar el visor más allá de su barra: deslizamiento, zoom, decodificación, fondo negro y que la foto no pase bajo la barra se mantienen.
- La vista previa de la marca en la cámara (decisión del propietario, 2026-10-26).
- La barra superior de «Estampar foto»: se conserva la actual; la cabecera de 28 sp queda pendiente de que el propietario la apruebe (A-10).
- Selección por arrastre, «Seleccionar todo», búsqueda, filtros u ordenación.
- Pruebas de interfaz en emulador o de captura de pantalla (F-43, rechazada para 2.0).

## 8. Aclaraciones

| ID | Pregunta | Decisión | Fecha |
|----|----------|----------|-------|
| A-01 | ¿Las pruebas van en cada tarea (TDD) o al final? | Pruebas al final por decisión del propietario: las pruebas unitarias se escriben en la última fase («Pruebas y cierre») de `tasks.md`; cada tarea de implementación se cierra con la compilación del módulo y el linter. Excepción registrada también en el cumplimiento del principio P3 del plan. | 2026-10-26 |
| A-02 | ¿Qué hace la acción «Seleccionar fotos» de la cabecera? | Entra en modo selección sin ninguna foto marcada; la pulsación larga sigue funcionando como entrada alternativa. Solo se muestra con fotos cargadas. | 2026-10-26 |
| A-03 | ¿El modo selección termina al desmarcar la última foto, como hoy? | Sí, sin cambio respecto a la 017: desmarcar la última foto, «Cancelar selección», compartir y eliminar terminan el modo. «Seleccionar fotos» solo añade la entrada con cero marcadas (A-02) y, mientras no se marque ninguna, el modo dura hasta «Cancelar selección». El propietario pidió la selección múltiple «como hoy». | 2026-10-26 |
| A-04 | ¿Qué cambia en la ficha? | Sus dos botones, que pasan a ser botones secundarios propios con sus iconos actuales, uno bajo otro a ancho completo, y el tamaño de su título, que sin esta especificación heredaría los 28 sp del título de pantalla (019, A-04) y se queda en la proporción de hoja (17 sp en seminegrita) que la 019 fija para sus hojas (RF-011, A-11); hoja, campos, orden e iconos de los campos no cambian. | 2026-10-26 |
| A-05 | ¿Tres columnas también en horizontal? | Como hoy: la rejilla ya es adaptativa y en horizontal y en pantallas anchas muestra más columnas del mismo ancho mínimo (ensanchar las miniaturas de 128 px las emborronaría); el lienzo solo muestra la vista vertical. Decisión delegada al redactor: si el propietario prefiere tres columnas fijas en horizontal, lo indica al aprobar. | 2026-10-26 |
| A-06 | ¿La barra del visor lleva fondo? | No: la franja superior es la zona oscura del visor; los botones son redondos y translúcidos como en la cámara; el nombre de archivo va en la tipografía de datos (monoespaciada) según la lámina de lenguaje; la foto sigue sin pasar bajo la barra. | 2026-10-26 |
| A-07 | ¿Cambian los diálogos de compartir y de borrado? | No cambian de flujo ni de contenido: el interruptor «Quitar ubicación» cambia de aspecto por la 019 y el título del diálogo de compartir se fija en la proporción de diálogo (RF-011, A-11); el diálogo de borrado ya es el propio de la 019 y no se toca. | 2026-10-26 |
| A-08 | ¿La fecha va sin año como en el lienzo? | Sí: las fotos del año en curso se encabezan con día y mes en el formato del dispositivo («23 de octubre» / «October 23»), como el lienzo; las de otros años llevan el año con el formato largo del dispositivo para no confundir dos «23 de octubre». | 2026-10-26 |
| A-09 | ¿Qué dice la cabecera con cero fotos marcadas? | «Selecciona fotos»; con una o más, «N seleccionadas» como hoy. Compartir y Eliminar se deshabilitan con cero. | 2026-10-26 |
| A-10 | ¿«Estampar foto» cambia su barra superior por la cabecera de 28 sp? | No en esta especificación: el propietario limitó esa pantalla a sustituir los botones y el selector por los propios, así que la barra superior actual se conserva. Si el propietario aprueba la cabecera de 28 sp, se añade a RF-010 y a la tarea de «Estampar foto». | 2026-10-26 |
| A-11 | La 019 (su A-04 y su «Fuera de alcance») avisa de que el nuevo estilo de título de pantalla (28 sp) alcanza a tres títulos de la galería que no usan su catálogo (ficha del visor, diálogo de compartir y estado vacío) y de que decidirlo corresponde a esta especificación. ¿Se dejan a 28 sp o se corrigen aquí? | Se corrigen aquí (RF-011): los tres títulos se fijan en la proporción de diálogo (17 sp en seminegrita) que la 019 aplica a sus diálogos y hojas, en la misma tarea que ya toca cada pieza y sin migrar ninguna al catálogo: la ficha y el diálogo de compartir tienen contenido propio y el propietario los marcó «no cambia» salvo los botones, y el estado vacío convive en pantalla con «Galería» a 28 sp y no debe competir con él. Decisión delegada al redactor, como A-05 y A-10: si el propietario, al ver la 019 en dispositivo, prefiere los 28 sp, lo indica al aprobar y RF-011 se retira sin otro cambio. | 2026-10-26 |

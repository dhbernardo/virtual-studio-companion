# Especificación 006: Entrada por voz

> **Estado:** Aprobado
> **Creada:** 2026-10-18 · **Carpeta:** `specs/006-entrada-por-voz/`
> **Aprobada:** 2026-10-22, por delegación de David, con las aclaraciones A-04 a A-25 (A-21 a A-25, tras la segunda ronda de la puerta 2 del plan; A-26 y A-27, decididas por David el 2026-10-23 tras la exploración) y el parche 1.1.2 de la constitución (con su aprobación del 2026-10-24)

## 1. Contexto y objetivo

Una persona oyente que habla con una persona sorda no quiere teclear cada frase. Con esta funcionalidad el traductor tiene «Dictar» encima del lápiz y dentro de la hoja de escritura: el usuario dicta, ve lo que se va reconociendo y, al terminar, el avatar signa la frase automáticamente o la deja en el campo para corregirla, según elija en Ajustes. El reconocimiento lo hace el servicio de voz del propio teléfono en español, que según su configuración puede procesar el audio en los servidores de su proveedor; Maki Simi no graba, guarda ni envía audio. El permiso de micrófono se pide la primera vez que se toca «Dictar», con una explicación, nunca al arrancar.

## 2. Actores

- **Usuario:** quiere dictar en lugar de escribir.
- **Servicio de voz del teléfono:** sistema externo que convierte el audio en texto.
- **Responsable del producto:** puede apagar la entrada por voz con la bandera remota `feature_voice_input`.

## 3. Historias de usuario

- **HU-01 (P1):** Como usuario, quiero dictar una frase y que el avatar la signe, para comunicarme sin teclear.
- **HU-02 (P1):** Como usuario, quiero que el permiso de micrófono se me pida con una explicación cuando toque el micrófono, para entender por qué hace falta.
- **HU-03 (P2):** Como usuario, quiero ver lo que se va reconociendo mientras hablo, para saber si me está entendiendo.
- **HU-04 (P2):** Como usuario, quiero poder corregir el texto dictado antes de traducirlo, si así lo prefiero.
- **HU-05 (P3):** Como usuario, quiero saber cuándo el reconocimiento no está disponible, para no esperar en vano.

## 4. Requisitos funcionales

### RF-001: Botón «Dictar»

- **Historia:** HU-01
- **Patrón EARS:** Opcional
- **Requisito:** DONDE la bandera remota de voz está activa y el teléfono tiene un servicio de reconocimiento de voz, el sistema DEBE mostrar «Dictar» como botón flotante encima del lápiz y, dentro de la hoja de escritura, al principio de la fila de «Traducir»; en otro caso no DEBE mostrarlo en ninguno de los dos sitios (A-04, A-17).

```gherkin
Escenario: RF-001 — Dictar encima del lápiz
  Dado que la bandera de voz está activa y el teléfono tiene servicio de voz
  Cuando el usuario abre el traductor
  Entonces ve «Dictar» encima del lápiz, abajo a la derecha del avatar

Escenario: RF-001 — Dictar en la hoja
  Dado que la bandera de voz está activa y el teléfono tiene servicio de voz
  Cuando el usuario abre la hoja de escritura con el lápiz
  Entonces ve «Dictar» al principio de la fila de «Traducir»

Escenario: RF-001 — bandera apagada
  Dado que la bandera de voz está apagada
  Cuando el usuario abre el traductor y la hoja de escritura
  Entonces no ve «Dictar» en ninguno de los dos sitios

Escenario: RF-001 — sin servicio de voz
  Dado que el teléfono no tiene ningún servicio de reconocimiento de voz
  Cuando el usuario abre el traductor y la hoja de escritura
  Entonces no ve «Dictar» en ninguno de los dos sitios

Escenario: RF-001 — el servicio desaparece con la app en segundo plano
  Dado que el usuario veía «Dictar» y desactivó el servicio de voz en los ajustes del teléfono
  Cuando vuelve a Maki Simi
  Entonces «Dictar» ya no se ve
```

### RF-002: Explicación del permiso

- **Historia:** HU-02
- **Patrón EARS:** Evento
- **Requisito:** CUANDO el usuario toca «Dictar» sin el permiso de micrófono concedido y sin una denegación definitiva conocida (A-10), el sistema DEBE mostrar el diálogo «Dictar con el micrófono» con la explicación «Para dictar, Maki Simi necesita usar el micrófono. Lo que dices lo reconoce el servicio de voz del teléfono; Maki Simi no graba ni guarda el audio.» y las acciones «Continuar», que pide el permiso del sistema, y «Ahora no», que no pide nada.

```gherkin
Escenario: RF-002 — tocar Dictar sin permiso
  Dado que el permiso de micrófono no está concedido
  Cuando el usuario toca «Dictar»
  Entonces ve la explicación con «Continuar» y «Ahora no» y la escucha no empieza

Escenario: RF-002 — Continuar
  Dado que el usuario ve la explicación del micrófono
  Cuando pulsa «Continuar»
  Entonces aparece el diálogo de permiso del sistema

Escenario: RF-002 — Ahora no
  Dado que el campo contiene «Hola» y el usuario ve la explicación del micrófono
  Cuando pulsa «Ahora no»
  Entonces la explicación se cierra, no aparece el diálogo del sistema y el campo sigue con «Hola»
```

### RF-003: Permiso denegado

- **Historia:** HU-02
- **Patrón EARS:** No deseado
- **Requisito:** SI el usuario deniega el permiso en el diálogo del sistema y la denegación no es definitiva (A-10), ENTONCES el sistema DEBE avisar «Sin micrófono no se puede dictar», no empezar la escucha y dejar el borrador como estaba.

```gherkin
Escenario: RF-003 — denegar
  Dado que el campo contiene «Hola» y el usuario pulsó «Continuar» en la explicación
  Cuando deniega el permiso en el diálogo del sistema
  Entonces ve «Sin micrófono no se puede dictar», la escucha no empieza y el campo sigue con «Hola»

Escenario: RF-003 — volver a tocar tras denegar
  Dado que el usuario denegó el permiso una vez y la denegación no es definitiva
  Cuando vuelve a tocar «Dictar»
  Entonces ve otra vez la explicación
```

### RF-004: Resultados parciales

- **Historia:** HU-03
- **Patrón EARS:** Evento
- **Requisito:** CUANDO el servicio entrega un resultado parcial durante la escucha, el sistema DEBE mostrar en el campo el borrador de antes de dictar seguido, tras un espacio, de ese parcial (su texto estable seguido de la cola provisional, A-27), que sustituye al parcial anterior y nunca al borrador; sin parciales, el campo no cambia hasta el resultado final (A-08, A-11).

```gherkin
Escenario: RF-004 — ver el parcial
  Dado que el campo contenía «Hola» y la escucha está activa
  Cuando el servicio reconoce parcialmente «buenos» y después «buenos días»
  Entonces el campo muestra «Hola buenos» y después «Hola buenos días», y el estado sigue en «Escuchando…»
```

### RF-005: Resultado final en el campo

- **Historia:** HU-01
- **Patrón EARS:** Evento
- **Requisito:** CUANDO llega el resultado final con texto, el sistema DEBE dejar en el campo el borrador de antes de dictar seguido, tras un espacio, de ese resultado, enfocado con el cursor al final y sin abrir el teclado (A-04, A-08).

```gherkin
Escenario: RF-005 — el resultado se añade al borrador
  Dado que el campo contenía «Hola» y la escucha está activa
  Cuando el servicio entrega el resultado final «buenos días»
  Entonces el campo contiene «Hola buenos días» con el cursor al final y el teclado sigue cerrado
```

### RF-006: Corregir antes de traducir

- **Historia:** HU-04
- **Patrón EARS:** Opcional
- **Requisito:** DONDE la opción «Traducir al terminar de dictar» está desactivada (RF-012) o TalkBack está activo (A-24), el sistema DEBE dejar el resultado de RF-005 en el campo sin enviar nada hasta que el usuario pulse «Traducir», que lo envía con la fuente voz (A-08).

```gherkin
Escenario: RF-006 — revisar antes de traducir
  Dado que la opción está desactivada y el motor está listo
  Cuando el servicio entrega «hola buenos días»
  Entonces el campo muestra el texto, el avatar sigue en reposo y «Traducir» está habilitado

Escenario: RF-006 — corregir y traducir
  Dado que el usuario dictó «hola buenos días» con la opción desactivada y la analítica está activa
  Cuando cambia el texto a «hola, buenos días» y pulsa «Traducir»
  Entonces el avatar signa «hola, buenos días» y se registra la traducción con fuente «voz»

Escenario: RF-006 — con TalkBack
  Dado que la opción está activa, TalkBack está activo y el motor está listo
  Cuando el servicio entrega «hola buenos días»
  Entonces el campo muestra el texto, el avatar sigue en reposo y «Traducir» está habilitado
```

### RF-007: No se entendió

- **Historia:** HU-01
- **Patrón EARS:** No deseado
- **Requisito:** SI la escucha termina sin ningún texto reconocido, por silencio, porque el servicio no entendió nada o con un resultado final vacío sin ningún parcial, ENTONCES el sistema DEBE avisar «No te escuché bien, inténtalo de nuevo» y dejar el campo como estaba antes de dictar.

```gherkin
Escenario: RF-007 — silencio
  Dado que el campo contenía «Hola» y la escucha está activa sin ningún parcial
  Cuando el servicio termina por silencio
  Entonces aparece «No te escuché bien, inténtalo de nuevo» y el campo vuelve a contener «Hola»
```

### RF-008: Error del servicio

- **Historia:** HU-01
- **Patrón EARS:** No deseado
- **Requisito:** SI el servicio de voz informa un error durante la escucha, ENTONCES el sistema DEBE terminar la escucha, dejar el campo como estaba antes de dictar y avisar el motivo en lenguaje llano según la tabla de A-13.

```gherkin
Escenario esquema: RF-008 — error del servicio
  Dado que el campo contenía «Hola» y la escucha muestra el parcial «buenos»
  Cuando el servicio informa <error>
  Entonces ve «<aviso>», la escucha termina y el campo vuelve a contener «Hola»

  Ejemplos:
    | error                         | aviso                                                          |
    | un error de red               | El reconocimiento de voz necesita conexión en este teléfono    |
    | que el servidor no responde   | El servicio de voz no responde. Inténtalo más tarde.           |
    | que el micrófono está ocupado | El micrófono está ocupado. Inténtalo de nuevo.                 |
    | un error desconocido          | No se pudo usar el reconocimiento de voz. Inténtalo de nuevo.  |
```

### RF-009: Cancelar e interrupciones

- **Historia:** HU-03
- **Patrón EARS:** Evento
- **Requisito:** CUANDO el usuario pulsa «Cancelar», cierra la hoja de escritura (gesto, velo o Atrás) o cambia de sección, o la app deja de estar en primer plano (pantalla apagada, otra app o llamada), el sistema DEBE detener la escucha y dejar el campo como estaba antes de dictar (A-16).

```gherkin
Escenario: RF-009 — cancelar
  Dado que el campo contenía «Hola» y la escucha muestra el parcial «buenos»
  Cuando el usuario pulsa «Cancelar»
  Entonces la escucha termina y el campo vuelve a contener «Hola»

Escenario: RF-009 — la app pasa a segundo plano
  Dado que el campo contenía «Hola» y la escucha muestra el parcial «buenos»
  Cuando el usuario pulsa Inicio y vuelve a Maki Simi
  Entonces la escucha terminó, el campo contiene «Hola» y se ve «Dictar»

Escenario: RF-009 — cerrar la hoja
  Dado que el campo contenía «Hola» y la escucha muestra el parcial «buenos»
  Cuando el usuario cierra la hoja deslizándola y la vuelve a abrir con el lápiz
  Entonces la escucha terminó y el campo contiene «Hola»
```

### RF-010: Idioma del reconocimiento

- **Historia:** HU-01
- **Patrón EARS:** Universal
- **Requisito:** El sistema DEBE pedir el reconocimiento en español del Perú (`es-PE`), sin elegir el servicio ni descargar paquetes de idioma (A-12).

```gherkin
Escenario: RF-010 — idioma
  Dado que el servicio admite es-PE
  Cuando empieza la escucha
  Entonces la petición indica es-PE
```

### RF-011: Medición de uso

- **Historia:** HU-01
- **Patrón EARS:** Evento
- **Requisito:** CUANDO termina un dictado que llegó a pedir la escucha al servicio, el sistema DEBE registrar `voice_input_finished` con el tramo de su duración y su resultado según A-14, nunca el audio ni el texto.

```gherkin
Escenario esquema: RF-011 — tramos de la duración
  Dado que la analítica está activa
  Cuando un dictado de <duración> termina con texto
  Entonces se registra voice_input_finished con duration_range «<tramo>» y result «text»

  Ejemplos:
    | duración | tramo  |
    | 4,9 s    | lt_5s  |
    | 5 s      | 5_15s  |
    | 15 s     | 5_15s  |
    | 15,1 s   | gt_15s |

Escenario: RF-011 — cancelar
  Dado que la analítica está activa y la escucha empezó hace 3 s
  Cuando el usuario pulsa «Cancelar»
  Entonces se registra voice_input_finished con duration_range «lt_5s» y result «cancelled»
```

### RF-012: Opción en Ajustes

- **Historia:** HU-04
- **Patrón EARS:** Opcional
- **Requisito:** DONDE la entrada por voz está disponible (RF-001), el sistema DEBE mostrar en Ajustes, entre «Avatar» y «Privacidad», la tarjeta «Voz» con el interruptor «Traducir al terminar de dictar» y el texto de apoyo «Si lo desactivas, revisas el texto antes de traducirlo», activado mientras el usuario no lo cambie (A-05).

```gherkin
Escenario: RF-012 — instalación nueva
  Dado una instalación nueva con la bandera de voz activa y servicio de voz
  Cuando el usuario abre Ajustes
  Entonces ve, en este orden, «Apariencia», «Avatar», «Voz», «Privacidad» y «Acerca de», y «Traducir al terminar de dictar» está activado

Escenario: RF-012 — sin voz
  Dado que la bandera de voz está apagada o el teléfono no tiene servicio de voz
  Cuando el usuario abre Ajustes
  Entonces no ve la tarjeta «Voz» y ve, en este orden, «Apariencia», «Avatar», «Privacidad» y «Acerca de»
```

### RF-013: Guardar la opción

- **Historia:** HU-04
- **Patrón EARS:** Evento
- **Requisito:** CUANDO el usuario cambia «Traducir al terminar de dictar», el sistema DEBE guardarlo y registrar `setting_changed` con `setting` `voice_auto_translate` y `setting_value` `on` u `off` (A-05).

```gherkin
Escenario: RF-013 — desactivar
  Dado que «Traducir al terminar de dictar» está activado y la analítica está activa
  Cuando el usuario lo desactiva y reinicia la app
  Entonces el interruptor sigue desactivado y se registró setting_changed con setting «voice_auto_translate» y setting_value «off»
```

### RF-014: No se pudo guardar la opción

- **Historia:** HU-04
- **Patrón EARS:** No deseado
- **Requisito:** SI no se puede guardar el cambio de «Traducir al terminar de dictar», ENTONCES el sistema DEBE mostrar el interruptor con el valor que sigue guardado, no registrar el evento y avisar «No se pudo guardar el cambio. Inténtalo de nuevo.» (A-05).

```gherkin
Escenario: RF-014 — escritura fallida
  Dado que «Traducir al terminar de dictar» está activado y no se puede escribir en las preferencias
  Cuando el usuario lo desactiva
  Entonces el interruptor sigue activado y se ve «No se pudo guardar el cambio. Inténtalo de nuevo.»
```

### RF-015: Dictar con la hoja cerrada

- **Historia:** HU-01
- **Patrón EARS:** Evento
- **Requisito:** CUANDO el usuario toca el «Dictar» flotante con la hoja de escritura cerrada, el sistema DEBE abrir la hoja sin teclado y seguir como con el «Dictar» de la hoja (RF-002 o RF-022) (A-04).

```gherkin
Escenario: RF-015 — dictar desde el avatar
  Dado que la hoja está cerrada, el borrador es «Hola» y el permiso está concedido
  Cuando el usuario toca el «Dictar» flotante
  Entonces la hoja se abre con «Hola» en el campo y sin teclado, y se ve «Preparando…»
```

### RF-016: Denegación definitiva

- **Historia:** HU-02
- **Patrón EARS:** No deseado
- **Requisito:** SI el permiso está denegado de forma definitiva (A-10), ENTONCES el sistema DEBE mostrar, al conocerlo y en cada toque posterior de «Dictar» mientras no se conceda ni se abra la ficha de Maki Simi desde ese diálogo, el diálogo «Sin micrófono no se puede dictar» con el texto «Actívalo en los ajustes del teléfono, en los permisos de Maki Simi.» y las acciones «Abrir ajustes», que abre la ficha de Maki Simi en los ajustes del sistema, y «Cerrar», sin la explicación de RF-002 y sin empezar la escucha.

```gherkin
Escenario esquema: RF-016 — denegación definitiva según la versión de Android
  Dado un teléfono con <android> y el permiso de micrófono denegado una vez
  Cuando el usuario toca «Dictar», pulsa «Continuar» y <respuesta>
  Entonces ve el diálogo «Sin micrófono no se puede dictar» con «Abrir ajustes» y «Cerrar» y la escucha no empieza

  Ejemplos:
    | android           | respuesta                                                   |
    | Android 8, 9 o 10 | deniega el permiso marcando «No volver a preguntar»         |
    | Android 11 o más  | deniega el permiso otra vez                                 |

Escenario: RF-016 — tocar Dictar tras la denegación definitiva
  Dado que el usuario denegó el permiso de forma definitiva y cerró el diálogo
  Cuando vuelve a tocar «Dictar»
  Entonces ve el diálogo «Sin micrófono no se puede dictar» sin la explicación y no aparece el diálogo del sistema

Escenario: RF-016 — Abrir ajustes
  Dado que el usuario ve el diálogo «Sin micrófono no se puede dictar»
  Cuando pulsa «Abrir ajustes»
  Entonces se abre la ficha de Maki Simi en los ajustes del sistema

Escenario: RF-016 — volver de los ajustes sin conceder
  Dado que el usuario abrió la ficha de Maki Simi desde «Sin micrófono no se puede dictar» y volvió sin conceder el permiso
  Cuando vuelve a tocar «Dictar»
  Entonces ve otra vez la explicación del micrófono, y «Continuar» vuelve a preguntar al sistema
```

### RF-017: Traducir al terminar

- **Historia:** HU-01
- **Patrón EARS:** Opcional
- **Requisito:** DONDE la opción «Traducir al terminar de dictar» está activa (RF-012) y TalkBack no está activo (A-24), el sistema DEBE pedir la traducción del campo entero en cuanto RF-005 lo rellena, como lo haría «Traducir» (002 RF-001), con la fuente voz (A-09).

```gherkin
Escenario: RF-017 — dictar y signar
  Dado que la opción está activa, el motor está listo, el campo está vacío y la analítica está activa
  Cuando el servicio entrega el resultado final «hola buenos días»
  Entonces la franja muestra «hola buenos días» como frase confirmada, el avatar la signa y la hoja se cierra con el campo vacío
  Y se registra la traducción con fuente «voz»
```

### RF-018: Motor no listo al terminar

- **Historia:** HU-01
- **Patrón EARS:** No deseado
- **Requisito:** SI el motor no está listo cuando llega el resultado final con la opción activa, ENTONCES el sistema DEBE dejar el texto en el campo con la hoja abierta y el motivo de 002 RF-016, y no enviarlo después por su cuenta (A-09).

```gherkin
Escenario: RF-018 — el avatar aún se prepara
  Dado que la opción está activa y el motor aún carga
  Cuando el servicio entrega «hola buenos días»
  Entonces el campo contiene «hola buenos días» y la hoja sigue abierta con «El avatar se está preparando»

Escenario: RF-018 — el motor queda listo después
  Dado que la opción está activa y el resultado «hola buenos días» llegó con el motor cargando
  Cuando el motor queda listo
  Entonces no se envía nada: el avatar sigue en reposo y la hoja sigue abierta con «hola buenos días» en el campo
```

### RF-019: Escuchando

- **Historia:** HU-03
- **Patrón EARS:** Evento
- **Requisito:** CUANDO el servicio avisa de que está listo para escuchar, el sistema DEBE mostrar en la hoja «Escuchando…» con su animación, «Terminar» y «Cancelar» en lugar de «Dictar» y «Traducir», ocultar «Limpiar» y la vista previa y dejar el campo sin poder editarse (A-04, A-11).

```gherkin
Escenario: RF-019 — el servicio está listo
  Dado que se ve «Preparando…»
  Cuando el servicio avisa de que está listo
  Entonces se ve «Escuchando…» con «Terminar» y «Cancelar», sin «Limpiar» ni la vista previa
  Y tocar el campo no abre el teclado ni cambia su texto
```

### RF-020: Terminar

- **Historia:** HU-03
- **Patrón EARS:** Evento
- **Requisito:** CUANDO el usuario pulsa «Terminar» durante la escucha, el sistema DEBE pedir al servicio que termine y quedarse con lo reconocido, como si hubiera terminado por silencio (A-11).

```gherkin
Escenario: RF-020 — terminar con un parcial
  Dado que el campo contenía «Hola» y la escucha muestra el parcial «buenos»
  Cuando el usuario pulsa «Terminar» y el servicio no entrega más texto
  Entonces la escucha termina y el campo contiene «Hola buenos»
```

### RF-021: Idioma de respaldo

- **Historia:** HU-01
- **Patrón EARS:** No deseado
- **Requisito:** SI el servicio responde que no admite `es-PE` o que no lo tiene disponible y el teléfono tiene red, ENTONCES el sistema DEBE repetir la petición una sola vez con `es`, sin que el usuario haga nada y sin tocar el borrador, y, si tampoco lo admite, avisar «El servicio de voz de este teléfono no reconoce español»; sin red, ese rechazo es un error de red de RF-008 y no se repite (A-12, A-26).

```gherkin
Escenario: RF-021 — respaldo a es
  Dado un servicio de voz que rechaza es-PE y admite es
  Cuando el usuario toca «Dictar»
  Entonces la segunda petición indica es y se ve «Escuchando…»

Escenario: RF-021 — sin español
  Dado que el campo contenía «Hola» y el servicio de voz rechaza es-PE y es
  Cuando el usuario toca «Dictar»
  Entonces ve «El servicio de voz de este teléfono no reconoce español», el servicio recibió solo dos peticiones y el campo sigue con «Hola»

Escenario: RF-021 — rechazo del idioma sin red
  Dado que el campo contenía «Hola», el teléfono no tiene red y el servicio de voz rechaza es-PE
  Cuando el usuario toca «Dictar»
  Entonces ve «El reconocimiento de voz necesita conexión en este teléfono», el servicio recibió una sola petición y el campo sigue con «Hola»
```

### RF-022: Empezar la escucha

- **Historia:** HU-01
- **Patrón EARS:** Evento
- **Requisito:** CUANDO el usuario toca «Dictar» con el permiso de micrófono concedido, o lo concede en el diálogo del sistema abierto con «Continuar» sin que el sistema haya cerrado Maki Simi entretanto, el sistema DEBE cerrar el teclado, pedir la escucha al servicio de voz y mostrar «Preparando…» (A-10, A-11, A-20).

```gherkin
Escenario: RF-022 — con el permiso concedido
  Dado que el permiso de micrófono está concedido y la hoja está abierta con el teclado visible
  Cuando el usuario toca «Dictar»
  Entonces el teclado se cierra, el servicio recibe la petición de escucha y se ve «Preparando…»

Escenario: RF-022 — al conceder el permiso
  Dado que el usuario pulsó «Continuar» en la explicación
  Cuando concede el permiso en el diálogo del sistema
  Entonces la escucha se pide sin otro toque y se ve «Preparando…»

Escenario: RF-022 — conceder después de que el sistema cerrara la app
  Dado que el usuario pulsó «Continuar» y el sistema cerró Maki Simi con el diálogo de permiso abierto
  Cuando concede el permiso en ese diálogo
  Entonces Maki Simi vuelve sin «Preparando…» y la escucha no empieza hasta que el usuario toque «Dictar»

Escenario: RF-022 — de vuelta de los ajustes con el permiso concedido
  Dado que el usuario abrió los ajustes desde «Sin micrófono no se puede dictar» y concedió allí el permiso
  Cuando vuelve a Maki Simi y toca «Dictar»
  Entonces se ve «Preparando…» sin la explicación ni el diálogo del sistema
```

### RF-023: Dictado más largo que el límite

- **Historia:** HU-01
- **Patrón EARS:** No deseado
- **Requisito:** SI el borrador y lo dictado no caben en el máximo del traductor (002 RF-004), ENTONCES el sistema DEBE mostrar en el campo solo lo que cabe, avisar una vez al terminar «Se recortó el texto a N caracteres» y no traducirlo solo aunque la opción esté activa (A-08).

```gherkin
Escenario: RF-023 — dictado recortado
  Dado que el máximo es 300 caracteres, el campo tiene 280, la opción está activa y el motor está listo
  Cuando el servicio entrega un resultado final de 40 caracteres
  Entonces el campo conserva los primeros 300 caracteres, se ve «Se recortó el texto a 300 caracteres» una sola vez y el avatar no signa nada
```

### RF-024: Límite de 30 segundos

- **Historia:** HU-03
- **Patrón EARS:** Evento
- **Requisito:** CUANDO pasan 30 segundos desde que se muestra «Escuchando…» sin que la escucha haya terminado, el sistema DEBE terminarla como con «Terminar» (RF-020; A-03, A-11).

```gherkin
Escenario: RF-024 — habla más de 30 s
  Dado que se ve «Escuchando…» y el usuario sigue hablando
  Cuando pasan 30 s desde que se mostró «Escuchando…»
  Entonces la app pide al servicio que termine y el campo se queda con lo reconocido
```

### RF-025: Final sin texto tras un parcial

- **Historia:** HU-03
- **Patrón EARS:** No deseado
- **Requisito:** SI el servicio termina sin un resultado final con texto, por silencio o sin entender, después de haber entregado un parcial con texto, ENTONCES el sistema DEBE tomar el último parcial, con su cola provisional, como resultado final (RF-005; A-11, A-27).

```gherkin
Escenario: RF-025 — el parcial es el resultado
  Dado que el campo contenía «Hola» y el último parcial fue «buenos días»
  Cuando el servicio termina con un resultado final vacío
  Entonces el campo contiene «Hola buenos días» y no aparece «No te escuché bien»
```

### RF-026: Servicio ausente al dictar

- **Historia:** HU-05
- **Patrón EARS:** No deseado
- **Requisito:** SI al pedir la escucha el teléfono ya no tiene servicio de reconocimiento de voz, ENTONCES el sistema DEBE avisar «Este teléfono no tiene reconocimiento de voz», dejar el campo como estaba y dejar de mostrar «Dictar» (A-13, A-17).

```gherkin
Escenario: RF-026 — el servicio ya no está
  Dado que «Dictar» se ve y el servicio de voz se desactivó con la app abierta
  Cuando el usuario toca «Dictar»
  Entonces ve «Este teléfono no tiene reconocimiento de voz» y «Dictar» deja de verse
```

## 5. Requisitos no funcionales

- **RNF-001 (Privacidad):** el único permiso nuevo es `RECORD_AUDIO` y la única consulta nueva de `<queries>` es la del servicio de reconocimiento; el micrófono se declara como característica no obligatoria, porque sin voz la app funciona. La app no abre el micrófono por su cuenta (ni `AudioRecord` ni `MediaRecorder`, que vigila `tools/check_forbidden_imports.py`), no pide el audio al servicio, ignora el que este pudiera ofrecer y no guarda, registra ni envía lo dictado. Se revisa con `grep` en el manifiesto fusionado de release, frente a la lista de `docs/firebase.md` (A-06, A-17).
- **RNF-002 (Reactividad):** «Preparando…» se ve en menos de 100 ms desde el toque de «Dictar» de la hoja con el permiso concedido, y cada parcial en menos de 300 ms desde que el servicio lo entrega, en la mediana de cinco medidas tras una de calentamiento, medido en el moto g84 con el servicio simulado y sin contar lo que tarda el servicio (A-11).
- **RNF-003 (Accesibilidad):** los botones se llaman «Dictar» (flotante y hoja), «Terminar dictado» y «Cancelar dictado». Mientras se prepara o escucha, la app no habla: ni el estado, ni los parciales, ni la región viva de la palabra en curso (002 RNF-002), que calla hasta el final, ni los avisos del traductor, que se muestran al terminar; el estado se lee «Dictado en curso» al enfocarlo, igual al preparar y al escuchar, aunque el texto visible sea «Preparando…» o «Escuchando…» (A-25). Con TalkBack activo, la escucha se pide 700 ms después de mostrar «Preparando…», para que TalkBack termine de leer antes de abrir el micrófono (A-11), y el resultado no se traduce solo (A-24). Al terminar se anuncia una vez «Dictado terminado» o, si lo hay, solo el aviso. El estado se muestra en texto, no solo con la animación, que se detiene con «Quitar animaciones». Con la letra al 200 %, en el moto g84 y en el AVD de 5,5 pulgadas, el estado, «Terminar» y «Cancelar» se leen enteros dentro de la hoja; las zonas táctiles miden 48 dp; los diálogos del permiso cumplen 005 RNF-001. Se mide con la prueba de letra grande y con TalkBack en la certificación (A-15).
- **RNF-004 (Privacidad, documentos):** la copia de la política de privacidad gana una fecha nueva y dice que lo que se dicta lo reconoce el servicio de voz del teléfono y Maki Simi solo recibe el texto, que no sale del teléfono hacia Maki Simi ni va a la analítica ni a los informes de fallos (apartado 3); que Maki Simi no graba ni guarda el audio ni se lo pide al servicio, y que el proveedor del servicio puede guardarlo según la configuración de la cuenta (apartado 4); que envía «los dictados: cuánto duraron, en tramos, y cómo terminaron, nunca lo dicho» (apartado 6) y que guarda «Traducir al terminar de dictar» (apartado 9); su apartado de permisos coincide con el manifiesto fusionado. La página de esa fecha se publica con el bundle de tienda que la lleva (005 A-20), y el formulario de seguridad de los datos se revisa (A-07, A-21).

## 6. Casos límite

- Micrófono en uso por otra app: el aviso de ocupado si el servicio lo informa; si entrega silencio, RF-007 (A-13).
- Resultado final vacío con parciales previos: el último parcial es el resultado (RF-025).
- Dictado más largo que el límite del traductor, o «Dictar» con el borrador ya en el máximo: RF-023. Si el máximo bajó entre arranques y el borrador restaurado ya lo supera, el borrador no se recorta (002) y no cabe nada dictado (A-08).
- Bandera remota desactivada: se aplica en el primer arranque después de descargarla (001 D-07); hasta entonces «Dictar» sigue (A-17).
- Varios servicios de voz instalados: se usa el predeterminado del sistema.
- Texto reconocido con números («20») o puntuación: se envía tal cual; el motor decide. Desde Android 13 se pide al servicio que puntúe (A-32); la app nunca edita el texto, y sin puntuación del servicio llega igual.
- Muerte del proceso durante la escucha: al volver, el borrador es el de antes de dictar; los parciales nunca se guardan como borrador (002 RF-017 y A-13).
- Muerte del proceso con el diálogo de permiso del sistema abierto: la respuesta se pierde (A-10, A-31); el sistema guarda el permiso que elija el usuario, pero la app no la recibe y no empieza la escucha; el usuario vuelve a tocar «Dictar».
- Cambio del modo oscuro desde los ajustes rápidos durante la escucha: la escucha sigue, porque la Activity no se recrea.
- Segundo toque durante «Preparando…»: se ignora.
- Tocar el campo durante la escucha: no se edita ni abre el teclado.
- El servicio de voz sin permiso de micrófono, con el de Maki Simi concedido: su propio aviso, sin el diálogo de RF-016 (A-23).
- Un aviso del traductor que llega durante la escucha, por ejemplo de la frase que sonaba: se muestra al terminar (A-25).
- Dictado del propio teclado activo al tocar «Dictar»: el teclado se cierra primero; si aun así el servicio responde ocupado, RF-008.
- Una alarma u otra app que toma el audio durante la escucha: lo que informe el servicio (RF-008) o, si entrega silencio, RF-007.
- La vista previa del análisis (002 RF-014) no se pide hasta el resultado final.
- Lo que llega después de «Cancelar» se descarta.
- Varias alternativas en el resultado: se usa la primera.
- Palabras que el servicio tapa con asteriscos: se envían tal cual; la app no desactiva el filtro del servicio.
- Sonidos de inicio y fin, y el micrófono que se usa (también el de unos auriculares Bluetooth): los decide el servicio.
- «Solo esta vez» y el restablecimiento automático de permisos: cuentan como permiso no concedido, nunca como denegación definitiva (A-10).
- Cerrar el diálogo de permiso del sistema sin responder: la primera vez en el proceso cuenta como denegación no definitiva (RF-003); si ya hubo otra negativa en el proceso, se trata como definitiva (RF-016), porque la app no la distingue de una respuesta sin diálogo (A-10).
- Volver de la ficha de Maki Simi sin conceder el permiso tras «Abrir ajustes»: el siguiente toque vuelve a mostrar la explicación y a preguntar al sistema (A-10).
- El interruptor de privacidad del micrófono (Android 12 o más) bloqueado con el permiso concedido: el sistema muestra su diálogo de desbloqueo y la escucha sigue; se aplica lo que informe el servicio (RF-007 o RF-008), el borrador no cambia y, tras desbloquear, el usuario vuelve a tocar «Dictar» (A-16).
- El servicio desaparece entre la comprobación y el toque: RF-026.
- Otra frase se está signando cuando llega el resultado con la opción activa: la nueva la sustituye, como con «Traducir»; con un «Traducir» esperando el inicio, «Dictar» está deshabilitado (A-09).
- «Ahora no» con la hoja abierta por el «Dictar» flotante: la hoja queda abierta, sin teclado, con el borrador.
- Sin red (modo avión): «Dictar» sigue visible y el resultado depende del servicio; si responde que no admite el idioma, se avisa de la conexión (A-13, A-26).

## 7. Fuera de alcance

- Dictado continuo o manos libres.
- Comandos de voz para controlar la app.
- Reconocimiento propio dentro de la app (modelos embebidos) o en la nube.
- Texto a voz.
- Reconocimiento en otros idiomas.
- Dictar en la búsqueda del catálogo, en la práctica o en otras pantallas.
- Elegir desde la app el servicio de voz o el idioma.
- Descargar paquetes de idioma o forzar el reconocimiento dentro del teléfono.
- Mostrar o elegir alternativas del reconocimiento.
- Puntuación por voz («punto», «coma»).
- Pedir o guardar el audio del dictado.
- Que la opción «Traducir al terminar de dictar» gobierne la entrada por imagen (007 A-03, pendiente de revisar en la 007).

## 8. Aclaraciones

| ID | Pregunta | Decisión | Fecha |
|----|----------|----------|-------|
| A-01 | ¿Traducir automáticamente al terminar de dictar? | Sí, por defecto; opción en Ajustes para desactivarlo y corregir antes (decisión de David, 2026-10-18). | 2026-10-18 |
| A-02 | ¿Qué tecnología de reconocimiento? | El servicio de voz del sistema (sin dependencias nuevas ni envío de audio por parte de la app). | 2026-10-18 |
| A-03 | ¿Duración máxima? | 30 segundos por dictado. | 2026-10-18 |
| A-04 | ¿Dónde va el micrófono, si desde la 002 el campo solo existe en la hoja de escritura? (H-01) | Hay dos «Dictar». **Flotante:** un `MakiFloatingButton` neutro de 48 dp con el icono nuevo `mic`, apilado encima del lápiz en la columna de la derecha, como fija 002 A-16; la 007 apilará el suyo encima del de voz. Tocarlo abre la hoja de escritura sin teclado y sigue como el de la hoja (RF-015). **En la hoja:** un botón de icono al principio de la fila de «Traducir». **Mientras se prepara o escucha:** el teclado se cierra; el campo no se puede editar y muestra el borrador más el parcial; «Limpiar», la vista previa y la fila de «Dictar» y «Traducir» se ocultan, y en su lugar se ven el estado («Preparando…» o «Escuchando…» con su animación), «Terminar» y «Cancelar». **Al terminar:** el teclado no se abre solo; el campo queda enfocado con el cursor al final y el teclado se abre al tocarlo. Ningún boceto dibuja el micrófono: David revisa las capturas claras y oscuras en la certificación. Decidido por delegación de David, con su aprobación del 2026-10-24. | 2026-10-22 |
| A-05 | ¿Dónde se elige «Traducir al terminar de dictar» y cómo se guarda? (H-02) | En Ajustes, en la tarjeta «Voz», entre «Avatar» y «Privacidad» (005 A-04), con la esquina protagonista abajo a la izquierda, como «Apariencia». Lleva el interruptor «Traducir al terminar de dictar» con el texto de apoyo «Si lo desactivas, revisas el texto antes de traducirlo», activado mientras el usuario no lo cambie. La tarjeta solo aparece cuando la entrada por voz está disponible (RF-001) y se comprueba cada vez que Ajustes vuelve a primer plano (A-17); sin ella, el orden es el de la 005. Se guarda y se comprueba como el tema y el consentimiento de la 005 (005 A-08): la pantalla muestra lo guardado y, si no se pudo guardar, avisa «No se pudo guardar el cambio. Inténtalo de nuevo.». Cambiarla registra `setting_changed` con `setting` `voice_auto_translate` y `setting_value` `on` u `off` (004 A-20, 005 A-09). Entra en la copia de seguridad del teléfono como los demás ajustes. A la tarjeta se le aplica 005 RNF-001: letra al 200 % y, con TalkBack, el nombre, el texto de apoyo y el estado. La 006 enmienda 005 RF-019 y su escenario (Apariencia, Avatar, Voz, Privacidad y Acerca de) en el mismo commit que el código (P10). Decidido por delegación de David, con su aprobación del 2026-10-24. | 2026-10-22 |
| A-06 | ¿Sale del teléfono lo que se dicta? (H-04) | El audio lo recibe el servicio de voz del sistema, que según su configuración puede procesarlo en los servidores de su proveedor con sus propias condiciones (por ejemplo, el de Google sin un paquete de español sin conexión) y, según la cuenta del usuario, guardarlo. Maki Simi no abre el micrófono por su cuenta (ni `AudioRecord` ni `MediaRecorder`), no pide el audio al servicio, solo recibe el texto, y no guarda, registra ni envía ni el audio ni el texto. La constitución lo dice con el parche 1.1.2 de P8. La explicación de RF-002 no promete más de lo que la app puede cumplir. Forzar el reconocimiento dentro del teléfono queda fuera de alcance. Decidido por delegación de David, con su aprobación del 2026-10-24, también el parche. | 2026-10-22 |
| A-07 | ¿Qué cambia en la política de privacidad de la 005? (H-05) | La copia gana una fecha nueva, en sus dos formas (005 A-20), y estos cambios: en el apartado 3, lo que se dicta deja de estar entre lo que «no se guarda en ningún servidor» (A-21); en el apartado 4, «Maki Simi no graba ni guarda el audio y no se lo pide al servicio» y que el proveedor puede guardarlo según la cuenta (A-21); en el 6, «los dictados: cuánto duraron, en tramos, y cómo terminaron, nunca lo dicho»; en el 9, «Traducir al terminar de dictar» entre los ajustes guardados; el 10 se contrasta con el manifiesto fusionado, que ya incluye el micrófono. La página de esa fecha se publica con el bundle de tienda que la lleva (005 A-20), y se revisa el formulario de seguridad de los datos (A-21). La explicación de 005 A-15 añade «dictados» a la lista («traducciones, señas reproducidas, búsquedas, dictados y ajustes»), lo que enmienda 005 A-15, que 005 RF-003 cita sin repetirla, en el mismo commit que el código (A-22). `docs/firebase.md` añade el evento con sus valores, el ajuste nuevo, RECORD_AUDIO y el micrófono no obligatorio en «Permisos esperados», la consulta del servicio de reconocimiento y las respuestas del formulario de seguridad de los datos. Decidido por delegación de David, con su aprobación del 2026-10-24. | 2026-10-22 |
| A-08 | ¿El dictado sustituye el borrador o se añade? ¿Qué pasa con el límite y con la fuente? (H-07) | El dictado se añade al final del borrador, separado por un espacio, como el texto que llega del catálogo (002 A-20). Cada parcial sustituye al parcial anterior, nunca al borrador, y los parciales nunca se guardan como borrador. Lo dictado nunca hace que el campo supere el máximo (002 RF-004): lo que no cabe no se muestra y, al terminar, se avisa una sola vez «Se recortó el texto a N caracteres». Si el máximo bajó entre arranques y el borrador restaurado ya lo supera, el borrador se conserva entero, como en la 002, no cabe nada dictado y el aviso dice la longitud del borrador. Un dictado recortado no se traduce solo aunque la opción esté activa. La traducción automática envía el campo entero. La fuente de la traducción es `voice` si el campo recibió un dictado desde la última traducción, el último «Limpiar» o la última vez que quedó vacío, aunque después se editara; si no, `keyboard`. Decidido por delegación de David, con su aprobación del 2026-10-24. | 2026-10-22 |
| A-09 | ¿Qué hace el resultado final con la opción activa, según el estado del motor? (H-08) | Se pide la traducción del campo como lo haría «Traducir» (002 RF-001), con su espera del inicio: al confirmarse, la frase pasa a la franja y la hoja se cierra con el campo vacío (002 A-12). Si el motor no está listo, el texto se queda en el campo con la hoja abierta y el motivo de 002 RF-016, y no se envía después por su cuenta. «Dictar» está deshabilitado mientras se espera el inicio de una frase (002 D-15). Si otra frase se está signando, la nueva la sustituye, como con «Traducir». Si el motor responde que no hay señas, se aplica 002 RF-003. Decidido por delegación de David, con su aprobación del 2026-10-24. | 2026-10-22 |
| A-10 | ¿Cómo se pide el permiso y cómo se sabe que la denegación es definitiva? (H-09) | La explicación es un diálogo, «Dictar con el micrófono», con «Continuar» y «Ahora no». Aparece en cada toque de «Dictar» sin el permiso, salvo que ya se conozca la denegación definitiva; «Ahora no» no pide nada. Si el usuario concede el permiso, la escucha empieza sola. Una denegación es definitiva cuando el sistema ya no mostraría su diálogo: de Android 8 a 10, al marcar «No volver a preguntar»; desde Android 11, la segunda denegación o una respuesta sin diálogo después de otra negativa en el mismo proceso. La app lo deduce de la respuesta del sistema a su petición, lo recuerda solo mientras vive el proceso y en cada toque vuelve a comprobar el permiso real. «Solo esta vez» y el restablecimiento automático de los permisos cuentan como permiso no concedido, nunca como denegación definitiva; cerrar el diálogo del sistema sin responder cuenta como denegación no definitiva la primera vez; si ya hubo otra negativa en el proceso, se trata como definitiva, porque la app no la distingue de una respuesta sin diálogo. Ante la denegación definitiva se muestra el diálogo «Sin micrófono no se puede dictar», con «Actívalo en los ajustes del teléfono, en los permisos de Maki Simi.», «Abrir ajustes», que abre la ficha de Maki Simi en los ajustes del sistema con el lanzador de la 005, y «Cerrar»; si los ajustes no se abren, el diálogo sigue abierto. Si se abren, la app olvida la denegación definitiva: el siguiente toque sin permiso vuelve a mostrar la explicación y a preguntar al sistema, porque el usuario pudo elegir allí «Preguntar siempre»; si el sistema contesta sin mostrar su diálogo, vuelve a ser definitiva. Al volver de los ajustes no empieza nada solo: el siguiente toque comprueba el permiso. Si el proceso muere con el diálogo del sistema abierto, la respuesta se pierde: el sistema guarda lo que el usuario elija, pero la app no la recibe ni empieza la escucha, y el siguiente toque comprueba el permiso real (A-31). Decidido por delegación de David, con su aprobación del 2026-10-24. | 2026-10-22 |
| A-11 | ¿Qué ve el usuario desde el toque hasta el final, y qué pasa a los 30 s? (H-10) | Al tocar «Dictar» con el permiso, «Preparando…» en menos de 100 ms; cuando el servicio avisa de que está listo, o con el primer parcial si no avisa, «Escuchando…» con la animación. Con TalkBack activo, la escucha se pide 700 ms después de mostrar «Preparando…», para que TalkBack termine de leer antes de abrir el micrófono (A-15); el valor se comprueba con TalkBack y cambia si no basta (A-25). Mientras escucha, «Dictar» pasa a «Terminar», que termina la escucha y se queda con lo reconocido, igual que el silencio; «Cancelar» lo descarta. A los 30 s desde «Escuchando…», la app termina como con «Terminar». Si el servicio acaba sin texto final pero hubo un parcial con texto, ese parcial es el resultado; «No te escuché bien» solo sale cuando no hubo ninguno. Sin parciales, el campo no cambia hasta el final. Si el servicio no avisa de que está listo en 5 s, se trata como un error desconocido (A-13); si tras «Terminar» o los 30 s no entrega nada en 5 s, el resultado es el último parcial o, sin parcial, RF-007. Decidido por delegación de David, con su aprobación del 2026-10-24. | 2026-10-22 |
| A-12 | ¿Qué idioma se pide y qué pasa si el servicio no lo admite? (H-11) | Se pide `es-PE`. Si el servicio responde que no admite ese idioma o que no lo tiene disponible (solo lo informa desde Android 12), la app repite la petición una sola vez con `es`, sin que el usuario haga nada y sin tocar el borrador. Si el rechazo llega con «Escuchando…» ya visible pero sin ningún texto reconocido, se vuelve a «Preparando…» hasta que la segunda petición esté lista, y los 30 s empiezan de nuevo; si ya se había reconocido algún texto, no se repite y se avisa como cuando tampoco admite `es`. Si tampoco lo admite, avisa «El servicio de voz de este teléfono no reconoce español» (`error_language`). Si al llegar el rechazo el teléfono no tiene red, no se repite y se avisa como un error de red (A-26). De Android 8 a 11 se pide `es-PE` y el servicio decide. La app no consulta antes los idiomas, no elige el servicio y no descarga paquetes. Decidido por delegación de David, con su aprobación del 2026-10-24. | 2026-10-22 |
| A-13 | ¿Qué aviso corresponde a cada error del servicio? (H-12) | Red, red lenta o un rechazo del idioma sin red (A-26): «El reconocimiento de voz necesita conexión en este teléfono» (`error_network`). Servidor, servidor desconectado o demasiadas peticiones: «El servicio de voz no responde. Inténtalo más tarde.» (`error_network`). Ocupado o error de audio: «El micrófono está ocupado. Inténtalo de nuevo.» (`error_busy`). Idioma, tras el respaldo: A-12 (`error_language`). Sin permiso: si Maki Simi no tiene el permiso de micrófono, el aviso de RF-003; si lo tiene, quien no lo tiene es el servicio de voz: «El servicio de voz del teléfono no tiene permiso para usar el micrófono» (A-23); `error_permission` en los dos casos. Sin coincidencia, silencio o un final vacío sin parciales: RF-007 (`no_match`). Servicio ausente al pedir la escucha: «Este teléfono no tiene reconocimiento de voz», y «Dictar» deja de verse (`error_unavailable`, RF-026). Cliente, código desconocido, fallo al crear el reconocedor o ningún aviso de listo en 5 s: «No se pudo usar el reconocimiento de voz. Inténtalo de nuevo.» (`error_other`). Un «ocupado», un error del cliente o un código desconocido que llegan antes de que el servicio esté listo se reintentan una sola vez, unos cientos de milisegundos después, porque el servicio puede tardar en soltar la escucha anterior; si el error se repite, se avisa según esta tabla. En todos los casos el campo vuelve a estar como antes de dictar. La app no puede saber antes si el servicio necesita red: en modo avión «Dictar» sigue visible y el resultado depende del servicio. Desde Android 10, si otra app ya graba, el sistema puede entregar silencio en lugar de un error, y entonces se aplica RF-007. Decidido por delegación de David, con su aprobación del 2026-10-24. | 2026-10-22 |
| A-14 | ¿Qué registra la analítica de un dictado? (H-06) | Un evento `voice_input_finished` por cada dictado que llega a pedir la escucha al servicio (ni el respaldo de idioma de A-12 ni el reintento de A-13 cuentan como otro), que sale, como todos, solo con el consentimiento concedido. `duration_range`: `lt_5s` (de 0 a menos de 5 s), `5_15s` (de 5 a 15 s, ambos incluidos) o `gt_15s` (más de 15 s), medido desde la primera petición de escucha hasta el resultado final, el error o la cancelación. `result`: `text`, `no_match`, `cancelled`, `error_network`, `error_busy`, `error_language`, `error_unavailable`, `error_permission` o `error_other`; `cancelled` incluye las interrupciones de RF-009. No cuentan la explicación del permiso ni una denegación. Los errores esperados solo van en este evento; solo lo que da `error_other` va además como error no fatal a `AppLogger`, con el código numérico del servicio cuando lo hay y nunca texto; una excepción al crear o soltar el reconocedor se registra siempre, aunque el reintento de A-13 la supere. `translation_requested` sigue con `source` `voice` (002 RF-019, A-08). Decidido por delegación de David, con su aprobación del 2026-10-24. | 2026-10-22 |
| A-15 | ¿Cómo se usa el dictado con TalkBack y con letra grande? (H-13) | Lo fija RNF-003. TalkBack habla por el altavoz con el micrófono abierto, así que mientras se prepara o escucha la app no anuncia nada: el campo no se lee y la región viva de la franja calla. Con TalkBack activo, la escucha se pide 700 ms después de mostrar «Preparando…», para que TalkBack termine de leer lo que enfocó al cambiar la hoja (A-11). Lo que TalkBack lee porque el usuario enfoca algo durante la escucha, por ejemplo «Terminar» para pulsarlo, puede entrar en el dictado, y quien usa TalkBack no ve el campo mientras escucha; por eso, con TalkBack activo, el resultado no se traduce solo y queda en el campo, que TalkBack lee al enfocarlo, para corregirlo antes de traducir (A-24). Los avisos esperan al final y el estado se lee igual en las dos fases (A-25). Se mide con TalkBack en la certificación. Decidido por delegación de David, con su aprobación del 2026-10-24. | 2026-10-22 |
| A-16 | ¿Qué interrumpe la escucha y qué otros casos hay? (H-03, H-16) | La app es solo vertical y la Activity no se recrea por un cambio de configuración (constitución §2): no hay rotación durante la escucha, y «la pantalla se recrea» solo puede ser la muerte del proceso. La escucha se detiene, con el campo como antes de dictar, al pulsar «Cancelar», cerrar la hoja (gesto, velo o Atrás), cambiar de sección o cuando la app deja de estar en primer plano (pantalla apagada, otra app o llamada) (RF-009). Cambiar de sección exige cerrar antes la hoja, que ya detiene la escucha. El diálogo de desbloqueo del interruptor de privacidad del micrófono no la detiene, porque solo pausa la app: se aplica lo que informe el servicio. Los demás casos están en §6: entre otros, el segundo toque durante «Preparando…», el campo sin poder editarse, el teclado que se cierra primero, la vista previa solo con el resultado final, lo que llega tras «Cancelar», la primera alternativa, los asteriscos, y los sonidos y el micrófono, que decide el servicio. Decidido por delegación de David, con su aprobación del 2026-10-24. | 2026-10-22 |
| A-17 | ¿Cuándo se comprueba si hay servicio de voz y qué necesita el manifiesto? (H-15) | Desde Android 11 la app solo ve el servicio de reconocimiento si declara su consulta en `<queries>` (`android.speech.RecognitionService`): es la única consulta nueva, junto al micrófono declarado como característica no obligatoria, para que Google Play no deje fuera a los dispositivos sin micrófono. La certificación revisa con `grep` en el manifiesto fusionado RECORD_AUDIO, esa característica y esa consulta, frente a la lista de `docs/firebase.md`. La disponibilidad (bandera y servicio) se comprueba al abrir el traductor y Ajustes y cada vez que vuelven a primer plano. Si al pedir la escucha ya no hay servicio, se aplica la fila de servicio ausente de A-13. Un cambio de la bandera se aplica en el primer arranque después de descargarlo (001 D-07); en prod se descarga como mucho cada 12 h, y hasta entonces «Dictar» sigue. Decidido por delegación de David, con su aprobación del 2026-10-24. | 2026-10-22 |
| A-18 | ¿La opción gobierna también la entrada por imagen (007 A-03)? (H-14) | No. La opción de la 006 es solo de la voz (clave `voice_auto_translate`), y su tarjeta se oculta sin voz. La 007 revisa su A-03 en su propia spec: o una opción propia en su apartado, o una común con otro nombre fuera de «Voz». Decidido por delegación de David, con su aprobación del 2026-10-24. | 2026-10-22 |
| A-19 | ¿A qué historia pertenece cada requisito y cuántas obligaciones tiene cada uno? (H-17, H-18) | RF-007 y RF-008 pasan a HU-01, para que las P1 solas traten el silencio y los errores. HU-05 queda para el servicio ausente (RF-026). HU-03 gana como No deseado el final sin texto tras un parcial (RF-025). HU-04 gana el fallo al guardar la opción (RF-014). Los requisitos con varias obligaciones se parten: RF-003 y RF-016; RF-004, RF-019 y RF-022; RF-005 y RF-017; RF-010 y RF-021; RF-020 y RF-024. Los escenarios de RF-001 y RF-009 ganan sus casos negativos y de interrupción, y el de RF-002 se parte en tres. Decidido por delegación de David, con su aprobación del 2026-10-24. | 2026-10-22 |
| A-20 | ¿Empieza la escucha al conceder el permiso si el sistema cerró Maki Simi con su diálogo abierto? (revisión de la puerta 1) | No. RF-022 decía, sin excepción, que conceder el permiso en el diálogo abierto con «Continuar» pide la escucha sin otro toque, mientras que A-10 y §6 dicen que, si el proceso muere con ese diálogo abierto, la respuesta se recuerda pero concederla no empieza la escucha (H-62 del plan): abriría el micrófono sin un toque en una pantalla reconstruida. RF-022 recoge ahora esa excepción, con su escenario. Decidido por delegación de David, con su aprobación del 2026-10-24. | 2026-10-22 |
| A-21 | ¿Qué dice la política de lo que se dicta, si su apartado 3 promete que no se guarda en ningún servidor? (H-81 del plan) | La 006 reescribe también el apartado 3 de la política de la 005, que decía de «lo que escribes, dictas o fotografías» que «no se guarda en ningún servidor»: con el dictado, el servicio de voz puede procesar el audio en los servidores de su proveedor y, según la cuenta del usuario, guardarlo (A-06), y la transcripción se hace allí. El apartado 3 queda: «Lo que escribes o fotografías no sale del teléfono hacia Maki Simi, no se guarda en ningún servidor y nunca va a la analítica ni a los informes de fallos. Lo que dictas lo reconoce el servicio de voz del teléfono (apartado 4); Maki Simi solo recibe el texto, que no sale del teléfono hacia Maki Simi ni va a la analítica ni a los informes de fallos.» El apartado 4 añade, además de lo de A-07, que según la configuración de la cuenta con el proveedor, este puede guardar el audio. La respuesta del formulario de seguridad de los datos sobre el audio («no lo recoge ni lo transmite la app, sino el servicio del sistema») se contrasta con la definición de «recogida» de la ayuda de Google Play, y la fuente se cita en el commit. Decidido por delegación de David, con su aprobación del 2026-10-24. | 2026-10-22 |
| A-22 | ¿Qué texto de la 005 enmienda la explicación de la analítica con «dictados»? (H-87 del plan) | 005 A-15, que tiene el texto. 005 RF-003 lo cita sin repetirlo y su escenario solo mira el principio («Si lo activas, …»), así que su texto no cambia; A-07 decía por error que se enmendaba RF-003. Decidido por delegación de David, con su aprobación del 2026-10-24. | 2026-10-22 |
| A-23 | ¿Qué pasa si el servicio de voz no tiene permiso de micrófono y Maki Simi sí? (H-90 del plan) | Desde Android 12, el servicio responde «sin permiso» también cuando el permiso que falta es el suyo (por ejemplo, la app de Google sin micrófono). Si Maki Simi tiene el permiso concedido, el aviso es «El servicio de voz del teléfono no tiene permiso para usar el micrófono», sin el diálogo de RF-016 y sin contar como una denegación de Maki Simi (A-10), porque la ficha de Maki Simi diría que está concedido y cada toque repetiría «Sin micrófono no se puede dictar». Se registra como `error_permission` (A-14), y el campo vuelve a estar como antes de dictar. Decidido por delegación de David, con su aprobación del 2026-10-24. | 2026-10-22 |
| A-24 | ¿Se traduce solo el resultado con TalkBack activo? (H-91 del plan) | No, aunque «Traducir al terminar de dictar» esté activada. Mientras se escucha, el campo no se lee, y para pulsar «Terminar» o «Cancelar» el usuario de TalkBack tiene que llevar el foco hasta ellos; TalkBack los lee por el altavoz con el micrófono abierto, y eso puede entrar en el resultado, que se signaría sin que el usuario lo oyera. Con TalkBack activo, el resultado queda en el campo, como con la opción desactivada (RF-006), con «Dictado terminado» o el aviso (RNF-003), para oírlo al enfocar el campo, corregirlo y pulsar «Traducir». La opción no cambia y vuelve a aplicarse sin TalkBack. Decidido por delegación de David, con su aprobación del 2026-10-24. | 2026-10-22 |
| A-25 | ¿Qué calla la app mientras se dicta y cuánto espera con TalkBack? (H-70 y H-92 del plan) | Los avisos del traductor que llegan durante el dictado, por ejemplo que no se pudo signar la frase que sonaba (A-09), no se muestran mientras se prepara o escucha: se muestra el último al terminar, antes de lo que anuncia el final del dictado (RNF-003), que no cambia. El estado se lee al enfocarlo como «Dictado en curso» en las dos fases, aunque el texto visible pase de «Preparando…» a «Escuchando…», para que TalkBack no vuelva a leerlo con el micrófono ya abierto si tenía el foco en él. Los 700 ms de A-11 se comprueban con TalkBack, a su velocidad por defecto y con los dos «Dictar», antes de terminar la pantalla: si TalkBack sigue hablando al abrirse el micrófono, la espera pasa a la duración medida con un margen; y si «Dictado terminado» no se oye porque TalkBack calla mientras detecta la grabación, se anuncia medio segundo después de terminar. Decidido por delegación de David, con su aprobación del 2026-10-24. | 2026-10-22 |
| A-26 | ¿Qué aviso sale si el servicio rechaza el idioma sin red? (exploración de D-03, paso 5) | En el moto g84, el servicio de Google da «idioma no admitido» (`ERROR_LANGUAGE_NOT_SUPPORTED`, 12) en modo avión, con `es-PE` y con `es`; también sin permiso de micrófono para el servicio y con el servicio reasignado. Por eso, cuando el servicio rechaza el idioma (12 o 13), la app mira si el teléfono tiene una red activa con Internet: sin red, es un error de red y sale el aviso de conexión de A-13 (`error_network`), sin respaldo a `es`; con red, sigue A-12 (respaldo a `es` y, si tampoco, el aviso del idioma). Lo comprueba el adaptador al recibir el código, con el permiso del estado de la red que la app ya declaraba. Decidido por David Bernardo tras la exploración. | 2026-10-23 |
| A-27 | ¿Qué texto muestra cada parcial? (exploración de D-03, paso 13) | El servicio de Google manda en cada parcial el texto estable (`results_recognition`) y aparte la cola sin estabilizar (`android.speech.extra.UNSTABLE_TEXT`); los primeros parciales solo traen la cola. El parcial que se muestra es el texto estable seguido de la cola, con un solo espacio entre los dos si ambos tienen texto y sin espacios en los bordes. El resultado final no cambia: solo el texto estable de `results_recognition`. Un parcial con solo la cola ya tiene texto: cuenta como listo si el servicio no avisó (A-11) y, si el servicio termina sin final con texto, el último parcial con su cola es el resultado (RF-025). Decidido por David Bernardo tras la exploración. | 2026-10-23 |
| A-28 | ¿Qué ve el usuario si el servicio de voz no tiene permiso de micrófono? (certificación, T142) | En el moto g84, con el micrófono quitado a `com.google.android.tts` y el de Maki Simi concedido, el servicio de Google no da el error 9 sino el 12 (como en la exploración, T157), así que sale «El servicio de voz no responde» en lugar del aviso de A-23, sin «Abrir ajustes». Con este servicio no se llega a A-23; A-23 se mantiene para los servicios que sí den el 9. Comprobado en el moto g84; revisado por David el 2026-10-24. | 2026-10-23 |
| A-29 | ¿Qué pasa con el interruptor de privacidad del micrófono bloqueado? (certificación, T142) | Android no muestra su diálogo de desbloqueo, porque el micrófono lo abre el servicio de voz y no Maki Simi; el servicio entrega silencio y el usuario ve «No te escuché bien» (RF-007), con el borrador sin cambiar. Al desbloquearlo, «Dictar» funciona. Comprobado en el moto g84; revisado por David el 2026-10-24. | 2026-10-23 |
| A-30 | ¿Se puede cerrar el diálogo del permiso sin responder? (certificación, T147) | En Android 15 el diálogo del sistema no se cierra tocando fuera, solo con Atrás. Dos cierres seguidos con Atrás dan el diálogo de ajustes (A-10), aunque el sistema no lo cuenta como negativa (sin `USER_SET` ni `USER_FIXED`) y aún volvería a preguntar; es el caso aceptado en A-10 y en §8 del plan. Comprobado en el moto g84; revisado por David el 2026-10-24. | 2026-10-23 |
| A-31 | ¿Llega la respuesta del permiso si el sistema cerró Maki Simi con su diálogo abierto? (certificación, T148) | No. En el moto g84, con el proceso muerto y el diálogo abierto, conceder deja el permiso concedido en el sistema (`granted=true`, `USER_SET`), pero la app no se recrea, la respuesta se pierde y la escucha no empieza (RF-022 se cumple). Al abrir la app, «Dictar» escucha directamente. A-10, §6 y D-05 del plan pasan a «la respuesta se pierde», por la regla de la T148 y por delegación de David. Comprobado en el moto g84; revisado por David el 2026-10-24. | 2026-10-23 |
| A-32 | ¿Pone puntuación el servicio de voz? (certificación, T168) | Se le pide. Sin pedirlo, el servicio de Google del moto g84 entrega «20» en cifras, pero sin punto ni signos de interrogación («tengo 20 años. ¿Y tú?» llega como «tengo 20 años y tú»). Desde Android 13 (API 33) la petición lleva `EXTRA_ENABLE_FORMATTING` con `FORMATTING_OPTIMIZE_QUALITY`, que pide puntuación y mayúsculas a costa de algo más de espera; antes de Android 13 la petición no cambia. Que puntúe lo decide el servicio, que puede ignorarlo. La app nunca edita el texto: se envía tal cual llega, con o sin puntuación. Decidido por David el 2026-10-23 y hecho en `58deedc`. Comprobado el mismo día en el moto g84: el servicio de Google ignora la petición y sigue sin puntuar; la petición se mantiene para los servicios que la atiendan. | 2026-10-23 |
| A-33 | ¿Se abre el teclado al terminar un dictado que queda en el campo? (certificación, T138, T139 y T168) | No, ni un instante: corregido. Antes se abría y se cerraba cuando el resultado quedaba en el campo (opción desactivada, o un resultado recortado que no se traduce), porque `MakiTextField` lo cerraba un fotograma después de abrirse (arreglo de `4df650f`). Ahora el campo retiene su sesión de entrada mientras tiene el teclado quitado del foco o acaba de ser de solo lectura, y el teclado solo se pide cuando el usuario toca el campo (o con el doble toque de TalkBack). RF-005 y RF-015 no cambian. Corregido el 2026-10-23 en `1505a25`, decidido por David; lo prueban `MakiComponentsTest` y `TranslatorKeyboardTest` en el moto g84 mirando el teclado en cada fotograma. | 2026-10-23 |

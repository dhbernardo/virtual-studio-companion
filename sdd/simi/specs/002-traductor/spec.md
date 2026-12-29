# Especificación 002: Traductor

> **Estado:** Aprobado
> **Creada:** 2026-10-18 · **Carpeta:** `specs/002-traductor/`

## 1. Contexto y objetivo

La sección Traductor es la pantalla principal de Maki Simi y la razón de ser de la app: la persona escribe (o, con 006 y 007, dicta o fotografía) un texto en español y el avatar lo signa en Lengua de Señas Peruana. Hoy, tras 001, la sección existe como marcador con el escenario del avatar encima. Con esta funcionalidad el usuario escribe, pulsa «Traducir», ve al avatar signar palabra a palabra con la palabra o la letra en curso resaltada sobre su propio texto, controla la reproducción (pausar, reanudar, detener, repetir, velocidad), toca una palabra para que el avatar la repita, cambia el encuadre para ver mejor las manos y sabe de antemano qué palabras tienen seña, cuáles se deletrean y cuáles se ignoran.

La sección se presenta con el avatar a pantalla casi completa (A-10): la frase confirmada, resaltada y pulsable, ocupa una franja encima del avatar; pausar/reanudar, detener, repetir, velocidad y encuadre son botones flotantes en columna sobre el borde izquierdo del avatar; el texto se escribe en una hoja inferior que abre un botón de lápiz flotante abajo a la derecha, donde el dictado (006) y la imagen (007) apilarán los suyos. No hay encabezado, contador de señas ni línea de estado visibles: el estado lo cuentan el avatar, el resaltado y los propios botones.

Usa del motor las órdenes `Play`, `PlaySpan`, `Pause`, `Resume`, `Stop`, `Replay`, `Analyze`, `SetSpeed` y `SetFraming`, y los eventos `analysis`, `started`, `span`, `completed`, `paused`, `resumed`, `stopped` y `error`.

## 2. Actores

- **Usuario:** persona oyente o aprendiz de LSP que quiere ver cómo se signa un texto.
- **Motor del avatar:** sistema externo que recibe el texto, avisa de cada tramo que signa y de sus errores.
- **Responsable del producto:** ajusta desde la consola el límite de longitud del texto.

## 3. Historias de usuario

- **HU-01 (P1):** Como usuario, quiero escribir un texto y ver al avatar signarlo, para comunicarme o aprender una frase.
- **HU-02 (P1):** Como usuario, quiero ver resaltada sobre mi texto la palabra o la letra que el avatar está signando, para seguir la traducción.
- **HU-03 (P1):** Como usuario, quiero pausar, reanudar, detener y repetir la frase, para fijarme en una seña o volver a verla.
- **HU-04 (P1):** Como usuario, quiero cambiar la velocidad, para aprender despacio o ver la frase a ritmo natural.
- **HU-05 (P2):** Como usuario, quiero tocar una palabra del texto para que el avatar repita solo esa seña, para practicarla.
- **HU-06 (P2):** Como usuario, quiero saber antes de traducir qué palabras tienen seña, cuáles se deletrearán y cuáles se ignorarán, para reformular la frase si hace falta.
- **HU-07 (P2):** Como usuario, quiero cambiar el encuadre (cuerpo, torso o cara), para ver las manos o la expresión con detalle.
- **HU-08 (P3):** Como usuario, quiero que mi texto y la traducción en curso se conserven al girar el teléfono o volver de otra sección, para no perder lo que estaba viendo.

## 4. Requisitos funcionales

### RF-001: Traducir un texto

- **Historia:** HU-01
- **Patrón EARS:** Evento
- **Requisito:** CUANDO el usuario pulsa «Traducir» en la hoja de escritura con un texto que no está vacío y el motor está listo, el sistema DEBE enviar el texto al motor, mostrar el estado «reproduciendo», presentar como texto confirmado el que el motor devuelve al empezar en la franja sobre el avatar y, confirmado el inicio, cerrar la hoja y vaciar el campo (A-12).

```gherkin
Escenario: RF-001 — traducir una frase
  Dado que el motor está listo y la hoja de escritura contiene «Hola, buenos días David»
  Cuando el usuario pulsa «Traducir»
  Entonces el motor recibe el texto y el estado pasa a «reproduciendo»
  Y el texto confirmado «Hola, buenos días David» aparece en la franja sobre el avatar, la hoja se cierra y el campo queda vacío
```

### RF-002: Texto vacío

- **Historia:** HU-01
- **Patrón EARS:** Estado
- **Requisito:** MIENTRAS el campo de la hoja de escritura esté vacío o en blanco (solo espacios, tabulaciones o saltos de línea), el sistema DEBE mantener «Traducir» deshabilitado y no enviar nada al motor; un texto con solo signos de puntuación o emojis sí se envía y lo resuelve RF-003 (A-07).

```gherkin
Escenario: RF-002 — solo espacios
  Dado que el campo contiene «   »
  Cuando el usuario intenta traducir
  Entonces «Traducir» está deshabilitado y el motor no recibe ninguna orden
```

### RF-003: Texto sin señas

- **Historia:** HU-01
- **Patrón EARS:** No deseado
- **Requisito:** SI el motor responde que nada del texto se puede signar, ENTONCES el sistema DEBE mostrar el aviso «No hay señas para este texto», no empezar ninguna reproducción nueva (el avatar queda o sigue como estaba: en reposo, o signando la frase anterior si la había, A-09) y conservar el texto en el campo con la hoja de escritura abierta.

```gherkin
Escenario: RF-003 — texto sin nada signable
  Dado que el motor está listo y la hoja de escritura contiene «!!! ???»
  Cuando el usuario pulsa «Traducir»
  Entonces se muestra el aviso «No hay señas para este texto»
  Y la hoja sigue abierta con «!!! ???» en el campo y el avatar queda en reposo
```

### RF-004: Límite de longitud

- **Historia:** HU-01
- **Patrón EARS:** Universal
- **Requisito:** El sistema DEBE limitar el texto al máximo de caracteres que fija la configuración remota (`translate_max_chars`, por defecto 300), mostrar el contador «n / máximo» y, al pegar un texto más largo, recortarlo y avisar.

```gherkin
Escenario: RF-004 — pegar un texto demasiado largo
  Dado que el máximo es 300 caracteres
  Cuando el usuario pega un texto de 420 caracteres
  Entonces el campo conserva los primeros 300
  Y se muestra el aviso «Se recortó el texto a 300 caracteres» y el contador «300 / 300»
```

### RF-005: Resaltado de la palabra en curso

- **Historia:** HU-02
- **Patrón EARS:** Evento
- **Requisito:** CUANDO el motor avisa que empieza una palabra, el sistema DEBE resaltar ese tramo sobre el texto confirmado (no sobre lo que haya en el campo) y, CUANDO la frase termina, quitar el resaltado.

```gherkin
Escenario: RF-005 — resaltar «buenos»
  Dado que el motor reproduce «Hola, buenos días David»
  Cuando el motor avisa que empieza el tramo 6 a 12 («buenos»)
  Entonces «buenos» aparece resaltado y ninguna otra palabra lo está
  Y al llegar el aviso de fin de frase no queda ningún resaltado
```

### RF-006: Resaltado letra a letra

- **Historia:** HU-02
- **Patrón EARS:** Estado
- **Requisito:** MIENTRAS el motor deletrea una palabra, el sistema DEBE resaltar la letra en curso dentro de la palabra y mantener la palabra entera marcada como «deletreada».

```gherkin
Escenario: RF-006 — deletrear «David»
  Dado que el motor reproduce «Hola, buenos días David» y «David» se deletrea
  Cuando el motor avisa que empieza el tramo 19 a 20 («a»)
  Entonces la letra «a» de «David» está resaltada y la palabra «David» marcada como deletreada
```

### RF-007: Pausar y reanudar

- **Historia:** HU-03
- **Patrón EARS:** Evento
- **Requisito:** CUANDO el usuario pulsa «Pausar» durante la reproducción, el sistema DEBE pedir la pausa al motor y, confirmada, mostrar «Reanudar» manteniendo el resaltado del tramo en curso; CUANDO pulsa «Reanudar», la reproducción DEBE continuar desde ese tramo.

```gherkin
Escenario: RF-007 — pausar en «días»
  Dado que el motor reproduce y la palabra en curso es «días»
  Cuando el usuario pulsa «Pausar»
  Entonces el avatar se congela, «días» sigue resaltada y el botón flotante muestra «Reanudar»
  Y al pulsar «Reanudar» la frase continúa desde «días»
```

### RF-008: Detener

- **Historia:** HU-03
- **Patrón EARS:** Evento
- **Requisito:** CUANDO el usuario pulsa «Detener», el sistema DEBE pedir la detención al motor, quitar el resaltado y conservar el texto confirmado en su franja para poder repetirlo.

```gherkin
Escenario: RF-008 — detener a mitad
  Dado que el motor reproduce «Hola, buenos días David»
  Cuando el usuario pulsa «Detener»
  Entonces el avatar vuelve al reposo sin resaltado
  Y la frase sigue en su franja y «Repetir» está disponible
```

### RF-009: Repetir

- **Historia:** HU-03
- **Patrón EARS:** Evento
- **Requisito:** CUANDO el usuario pulsa «Repetir», el sistema DEBE pedir al motor que vuelva a signar la última frase confirmada; SI no hay frase anterior, «Repetir» DEBE estar deshabilitado.

```gherkin
Escenario: RF-009 — repetir la última frase
  Dado que la última frase confirmada fue «Hola» y el avatar está en reposo
  Cuando el usuario pulsa «Repetir»
  Entonces el motor vuelve a signar «Hola» y el resaltado recorre la palabra
```

### RF-010: Velocidad

- **Historia:** HU-04
- **Patrón EARS:** Evento
- **Requisito:** CUANDO el usuario pulsa el botón flotante de velocidad, el sistema DEBE pasar al siguiente paso de 0,5×, 0,75×, 1×, 1,25×, 1,5× y 2× (y de 2× volver a 0,5×), aplicarlo al motor de inmediato (también a la frase en curso), mostrarlo en el botón y recordarlo entre sesiones (A-11).

```gherkin
Escenario: RF-010 — subir un paso durante la frase
  Dado que el motor reproduce a 1×
  Cuando el usuario pulsa el botón de velocidad
  Entonces el motor recibe la velocidad 1,25 y el botón muestra «1.25×»
  Y al abrir la app al día siguiente la velocidad sigue en 1,25×
```

```gherkin
Escenario: RF-010 — de 2× vuelve a 0,5×
  Dado que el botón de velocidad muestra «2×»
  Cuando el usuario lo pulsa
  Entonces el motor recibe la velocidad 0,5 y el botón muestra «0.5×»
```

### RF-011: Velocidad rechazada

- **Historia:** HU-04
- **Patrón EARS:** No deseado
- **Requisito:** SI el motor rechaza la velocidad, ENTONCES el sistema DEBE conservar la anterior en el botón de velocidad, registrar un error no fatal y no mostrar ningún mensaje al usuario.

```gherkin
Escenario: RF-011 — el motor rechaza la velocidad
  Dado que el botón muestra «1×» y el motor responde INVALID_VALUE a un cambio
  Cuando llega la respuesta
  Entonces el botón sigue en «1×» y se registra un error no fatal sin texto del usuario
```

### RF-012: Tocar una palabra

- **Historia:** HU-05
- **Patrón EARS:** Evento
- **Requisito:** CUANDO el usuario toca una palabra con seña o deletreada del texto confirmado, el sistema DEBE pedir al motor que repita solo ese tramo, sustituyendo lo que estuviera en curso, y resaltarlo mientras suena.

```gherkin
Escenario: RF-012 — tocar «buenos»
  Dado que el texto confirmado es «Hola, buenos días David» y el avatar está en reposo
  Cuando el usuario toca «buenos»
  Entonces el motor signa solo «buenos» y la palabra queda resaltada hasta terminar
```

### RF-013: Tocar una palabra ignorada

- **Historia:** HU-05
- **Patrón EARS:** No deseado
- **Requisito:** SI la palabra tocada fue ignorada por el motor, ENTONCES el sistema DEBE mostrar el aviso breve «Esta palabra no se signa» sin cambiar la reproducción.

```gherkin
Escenario: RF-013 — tocar una palabra ignorada
  Dado que el texto confirmado es «Hola 你好» y «你好» está marcada como ignorada
  Cuando el usuario toca «你好»
  Entonces aparece «Esta palabra no se signa» y el motor no recibe ninguna orden
```

### RF-014: Vista previa del análisis

- **Historia:** HU-06
- **Patrón EARS:** Evento
- **Requisito:** CUANDO el usuario deja de escribir durante 600 ms con texto no vacío y el motor está listo, el sistema DEBE pedir el análisis y mostrar, dentro de la hoja de escritura y bajo el campo, cada palabra marcada como «con seña», «deletreada» o «ignorada» (con leyenda), junto con el número de señas y la duración estimada a la velocidad actual (A-14).

```gherkin
Escenario: RF-014 — vista previa de «Hola, buenos días David»
  Dado que el motor está listo y la hoja de escritura está abierta
  Cuando el usuario termina de escribir «Hola, buenos días David» y pasan 600 ms
  Entonces bajo el campo «Hola», «buenos» y «días» se marcan con seña y «David» como deletreada
  Y se muestra «8 señas · 4 s»
```

### RF-015: Encuadre rápido

- **Historia:** HU-07
- **Patrón EARS:** Evento
- **Requisito:** CUANDO el usuario pulsa el botón flotante de encuadre, el sistema DEBE pasar al siguiente encuadre de cuerpo, torso y cara (y de cara volver a cuerpo), pedirlo al motor, mostrar su icono en el botón y recordarlo como encuadre por defecto (A-11, A-15).

```gherkin
Escenario: RF-015 — pasar a torso
  Dado que el encuadre actual es cuerpo
  Cuando el usuario pulsa el botón de encuadre
  Entonces el motor recibe el encuadre torso, el botón muestra el icono de torso y la preferencia guardada pasa a torso
```

### RF-016: Motor no disponible

- **Historia:** HU-01
- **Patrón EARS:** Estado
- **Requisito:** MIENTRAS el motor no esté listo o esté en error, el sistema DEBE permitir escribir pero mantener deshabilitados «Traducir», los botones flotantes de reproducción, velocidad y encuadre y la vista previa, indicando el motivo en la hoja de escritura.

```gherkin
Escenario: RF-016 — escribir con el motor cargando
  Dado que el motor aún carga y la hoja de escritura está abierta
  Cuando el usuario escribe «Hola»
  Entonces el texto se acepta, «Traducir» está deshabilitado y en la hoja se lee «El avatar se está preparando»
```

### RF-017: Conservar el estado al recrear la pantalla

- **Historia:** HU-08
- **Patrón EARS:** Evento
- **Requisito:** CUANDO la pantalla se recrea por rotación, por volver desde otra sección o tras la muerte del proceso, el sistema DEBE restaurar el borrador de la hoja de escritura (el texto escrito y aún no traducido, A-13) y, si hay una frase en curso o pausada, el texto confirmado y el tramo resaltado según el estado que informa el motor.

```gherkin
Escenario: RF-017 — volver del catálogo durante una pausa
  Dado que el usuario pausó «Hola, buenos días David» en «días», dejó «Hasta luego» escrito en la hoja sin traducir y fue al catálogo
  Cuando vuelve al traductor
  Entonces «días» sigue resaltada, el botón flotante muestra «Reanudar» y al abrir la hoja el campo contiene «Hasta luego»
```

### RF-018: Limpiar el campo

- **Historia:** HU-01
- **Patrón EARS:** Evento
- **Requisito:** CUANDO el usuario pulsa «Limpiar» en la hoja de escritura, el sistema DEBE vaciar el campo y la vista previa sin interrumpir la reproducción en curso ni borrar el texto confirmado.

```gherkin
Escenario: RF-018 — limpiar mientras signa
  Dado que el motor reproduce «Hola» y el usuario escribió «Hola amigo» en la hoja
  Cuando el usuario pulsa «Limpiar»
  Entonces el campo queda vacío y el avatar sigue signando «Hola» con su resaltado
```

### RF-019: Medición de uso sin texto

- **Historia:** HU-01
- **Patrón EARS:** Evento
- **Requisito:** CUANDO se envía un texto al motor con la analítica activa, el sistema DEBE registrar un evento con la longitud del texto, el número de señas previstas y la fuente (teclado, voz o imagen), y nunca el texto.

```gherkin
Escenario: RF-019 — evento de traducción
  Dado que la analítica está activa
  Cuando el usuario traduce un texto de 23 caracteres y 8 señas escrito a mano
  Entonces se registra un evento con longitud 23, señas 8 y fuente «teclado», sin el texto
```

### RF-020: Hoja de escritura

- **Historia:** HU-01
- **Patrón EARS:** Evento
- **Requisito:** CUANDO el usuario pulsa el botón de escribir (lápiz) que flota sobre el avatar, el sistema DEBE abrir una hoja inferior superpuesta al avatar con el campo de texto (con su contador y «Limpiar»), la vista previa y «Traducir», con el campo enfocado y el teclado abierto; SI el usuario cierra la hoja sin traducir, ENTONCES el sistema DEBE conservar lo escrito como borrador para la próxima apertura (A-13).

```gherkin
Escenario: RF-020 — abrir la hoja, escribir y cerrarla sin traducir
  Dado que el avatar está en reposo y la hoja está cerrada
  Cuando el usuario pulsa el lápiz, escribe «Hola» y cierra la hoja deslizándola
  Entonces la hoja se abrió con el campo enfocado y el teclado visible
  Y al volver a pulsar el lápiz el campo contiene «Hola»
```

### RF-021: Disposición de la sección

- **Historia:** HU-01
- **Patrón EARS:** Universal
- **Requisito:** El sistema DEBE presentar la sección Traductor con el avatar ocupando toda la sección salvo una franja superior con la frase confirmada (visible solo cuando hay frase, de altura según su texto hasta tres líneas y desplazable después), los botones de pausar/reanudar, detener, repetir, velocidad y encuadre flotando en columna sobre el borde izquierdo del avatar y el botón de escribir flotando abajo a la derecha, sin encabezado, contador de señas ni línea de estado visibles (A-10, A-16), con los dos motores (A-17).

```gherkin
Escenario: RF-021 — la sección mientras signa
  Dado que el motor reproduce «Hola, buenos días David»
  Cuando el usuario mira la sección Traductor
  Entonces la frase está en la franja superior con «buenos» resaltada, el avatar ocupa el resto de la sección
  Y a la izquierda flotan pausar, detener, repetir, «1×» y el icono de encuadre, y abajo a la derecha el lápiz
```

## 5. Requisitos no funcionales

- **RNF-001 (Rendimiento):** el resaltado de un tramo aparece en menos de 100 ms desde el aviso del motor, y al cambiar de tramo solo se recompone el texto confirmado, no toda la pantalla.
- **RNF-002 (Accesibilidad):** el tramo en curso se distingue por color y por otro medio (subrayado o negrita); un lector de pantalla anuncia la palabra en curso (región viva sin texto visible), salvo mientras se dicta (spec 006, RNF-003), y cada botón flotante tiene nombre y dice su valor actual; el texto confirmado se lee completo con la fuente al 200 %.
- **RNF-003 (Privacidad):** el texto del usuario no sale del dispositivo salvo hacia el motor local, ni aparece en registros, analítica o informes de fallos.
- **RNF-004 (Usabilidad):** con la hoja de escritura abierta, el teclado no tapa el campo ni «Traducir» en un teléfono de 5,5 pulgadas en vertical; con la hoja cerrada, la frase y los botones flotantes caben sin desplazamiento.

## 6. Casos límite

- Doble toque en «Traducir»: la segunda pulsación se ignora mientras se espera el inicio de la frase.
- Texto con saltos de línea o tabulaciones: se envían como espacios y el resaltado respeta los índices del texto enviado.
- Texto con solo emojis o puntuación: RF-003.
- Palabra de más de 40 letras: se deletrea y el resaltado recorre cada letra; el texto confirmado hace salto de línea sin cortar la palabra en el resaltado.
- Cambio de velocidad en pausa: se aplica al reanudar.
- El motor avisa de error a mitad de la frase: vuelve al reposo, se quita el resaltado y se muestra «No se pudo completar la traducción».
- Tocar una palabra durante la reproducción: sustituye la frase en curso por esa palabra (RF-012).
- El usuario edita el campo mientras el avatar signa: el texto confirmado no cambia hasta la siguiente traducción.
- Cambio de encuadre o velocidad con el motor en error: se guarda la preferencia y se aplica cuando vuelva a estar listo (desde el traductor no puede ocurrir, porque RF-016 deshabilita los flotantes; cubre lo que guarden los ajustes de 004 o un cambio en curso cuando el motor cae).
- Límite remoto menor que el texto ya escrito: el contador se pone en rojo y «Traducir» se deshabilita hasta recortar.
- Velocidad en 2× o encuadre en cara: el botón vuelve al primer paso (0,5× o cuerpo).
- «Traducir» responde sin señas (RF-003): la hoja sigue abierta con el texto; solo se cierra y se vacía cuando el motor confirma el inicio.
- El usuario cierra la hoja mientras se espera el inicio: la espera sigue; si el motor confirma, el borrador se vacía igualmente.
- Rotación con la hoja abierta: la hoja sigue abierta con su texto.
- Frase de más de tres líneas en la franja: la franja no crece más y la frase se desplaza dentro de ella; el avatar conserva su altura.

## 7. Fuera de alcance

- Dictado por voz (006) y texto desde imagen (007): sus botones se apilarán sobre el lápiz cuando lleguen; aquí no existen.
- Guardar frases, favoritos e historial (008): aquí no se persiste ningún texto.
- Compartir la traducción, exportar vídeo o GIF del avatar.
- Elección de avatar, fondo, brillo, vida en reposo y ahorro de batería (004); aquí solo el encuadre rápido y la velocidad.
- Traducción inversa (de señas a texto) y corrección ortográfica.
- Encolar varias frases en el traductor (la cola se usa en el catálogo, 003).

## 8. Aclaraciones

| ID | Pregunta | Decisión | Fecha |
|----|----------|----------|-------|
| A-01 | ¿Control de velocidad continuo o por pasos? | Por pasos: 0,5×, 0,75×, 1×, 1,25×, 1,5× y 2× en un botón que muestra el valor y abre la lista; recordado entre sesiones. | 2026-10-18 |
| A-02 | ¿La vista previa del análisis se pide sola o a petición? | Sola, 600 ms después de dejar de escribir, solo con el motor listo; no bloquea «Traducir». | 2026-10-18 |
| A-03 | ¿Qué pasa al tocar una palabra mientras el avatar signa otra frase? | Sustituye la frase en curso por esa palabra. | 2026-10-18 |
| A-04 | ¿Límite de longitud? | Remoto (`translate_max_chars`), por defecto 300 caracteres; pegar recorta y avisa. | 2026-10-18 |
| A-05 | ¿Dónde se recuerdan velocidad y encuadre? | En las preferencias del usuario, compartidas con 004 (el encuadre también se edita allí). | 2026-10-18 |
| A-06 | ¿Se guarda algo de lo traducido? | No en esta funcionalidad; el historial llega con 008. | 2026-10-18 |
| A-07 | ¿«Traducir» se deshabilita también cuando el campo solo tiene signos de puntuación? | No: solo con el campo vacío o en blanco. Con el motor real cualquier letra se deletrea, así que la puntuación sola es el único caso en que el motor responde que no hay señas (RF-003) y debe llegarle. | 2026-10-18 |
| A-08 | ¿Qué palabra sirve de ejemplo de «ignorada» en RF-013? | Una cuyas letras no tienen seña del alfabeto manual, como «你好»: el motor parte el texto por signos de puntuación, así que «!!!» nunca es una palabra del análisis (sí es el caso de RF-003 cuando va solo). | 2026-10-18 |
| A-09 | Si el motor responde que no hay señas mientras otra frase se está signando, ¿la app la detiene? | No: el aviso no interrumpe la frase en curso; «volver al reposo» significa que no empieza nada nuevo. Es lo que hacen los dos motores y no añade órdenes. | 2026-10-18 |
| A-10 | Tras ver la sección en el AVD de 5,5" y en el moto g84 (frase cortada bajo el escenario al 45 %, vista previa recortada, demasiados textos), ¿cómo se presenta el traductor? | Rediseño pedido por David: el avatar ocupa casi toda la sección; la frase resaltada y pulsable va en una franja propia encima del avatar; sin encabezado «Frase», sin contador de señas ni línea de estado («Avatar en reposo», «Signando»); los controles son botones flotantes sobre el avatar; el texto se escribe en una hoja inferior. RF-001, RF-008, RF-010, RF-015, RF-016, RF-017, RF-018, RNF-002 y RNF-004 cambian; nacen RF-020 y RF-021. | 2026-10-18 |
| A-11 | ¿Cómo se eligen velocidad y encuadre sin lista ni chips? | Un botón flotante por cada uno que avanza un paso en cada pulsación y vuelve al primero tras el último: 0,5 → 0,75 → 1 → 1,25 → 1,5 → 2 → 0,5 y cuerpo → torso → cara → cuerpo. Sustituye la lista de A-01; los pasos y su persistencia no cambian. | 2026-10-18 |
| A-12 | ¿Cuándo se cierra la hoja de escritura y se vacía el campo? | Cuando el motor confirma el inicio de la frase pedida (la espera del inicio ya existe); mientras tanto «Traducir» queda deshabilitado. Si el motor responde que no hay señas, la hoja sigue abierta con el texto (RF-003 no cambia). | 2026-10-18 |
| A-13 | Si el usuario cierra la hoja sin traducir, ¿qué pasa con lo escrito? | Se conserva como borrador: reaparece al abrir la hoja, también tras rotar, volver de otra sección o la muerte del proceso (RF-017). Solo se vacía al traducir o con «Limpiar». | 2026-10-18 |
| A-14 | ¿Sigue existiendo la vista previa del análisis? | Sí, pero dentro de la hoja de escritura, bajo el campo (palabras marcadas, leyenda y resumen); fuera de la hoja no se muestra. | 2026-10-18 |
| A-15 | Los botones de velocidad y encuadre, ¿texto o icono? | Velocidad con su valor en texto («1×», «1.25×»); encuadre con un icono por valor (cuerpo, torso, cara) y su nombre como descripción accesible. | 2026-10-18 |
| A-16 | ¿Dónde van los botones flotantes? | Pausar/reanudar, detener, repetir, velocidad y encuadre en una columna centrada en vertical sobre el borde izquierdo del avatar; el lápiz abajo a la derecha, y voz (006) e imagen (007) se apilarán encima de él. | 2026-10-18 |
| A-18 | Con el motor real, ir al Catálogo (marcador con el escenario al 45 % desde 001) y volver dejaba la superficie de Unity pintada solo en la mitad superior (T28). ¿Qué se hace con el escenario del marcador del catálogo? | El marcador del catálogo deja de mostrar el escenario hasta que 003 lo coloque con el mismo hueco que el traductor; pasar la superficie entre anfitriones de distinto tamaño no se admite. No cambia ningún requisito de 001 (ninguno pedía el avatar en el catálogo; era la decisión D-05 de su plan). | 2026-10-19 |
| A-19 | Revisión del 2026-10-19 por la 003 (prueba de viabilidad `specs/003-catalogo-de-senas/spike/avatar-flotante.md`): readjuntar la superficie de Unity entre secciones de distinto tamaño la deja pintando al tamaño anterior (A-18), así que el avatar pasa a tener un único anfitrión en `:app` que solo cambia de tamaño y posición; cada sección publica el rectángulo donde quiere el avatar. Para que en el catálogo se vea la lista detrás del avatar sin fotogramas negros, la superficie vuelve encima de la ventana con fondo transparente (deshace A-17 y D-21) y los flotantes y el lápiz del traductor pasan a un `Popup` para seguir encima del avatar. Lo que ve el usuario en el traductor no cambia (RF-021). Se implementa en la 003; D-18 y D-21 se revisan en el plan de la 003 (decisión de David, 2026-10-19). | 2026-10-19 |
| A-17 | La superficie de Unity se dibuja hoy por encima de la ventana (`setZOrderOnTop(true)`, 001) para que su fondo transparente deje ver el de la app; con el motor real los botones flotantes y la hoja quedarían detrás del avatar. ¿Cómo se resuelve? | La superficie vuelve al orden normal (bajo la ventana, con hueco) y el escenario pide al motor pintar como fondo el color de fondo del tema, también al cambiar de tema: detrás del avatar se sigue viendo el fondo de la app (001 RF-016, «no un fondo gris») y todo lo que Compose pinta después queda encima. Con el motor simulado no cambia nada. | 2026-10-18 |
| A-20 | ¿Cómo entra un texto desde otra sección (el catálogo, 003 RF-006 y RF-012)? | Por la ruta tipada `TranslatorRoute(appendText, appendId)`: el texto se añade al final del borrador que hubiera, separado por un espacio, pasa por el límite de caracteres (aviso de recorte si no cabe), abre la hoja de escritura y no traduce; `appendId` es nuevo en cada navegación, así que la misma palabra pedida dos veces se añade dos veces y una recreación del proceso no la repite (003 D-08, intent `TextAppended`). Decisión de David del 2026-10-19 (003 A-05); implementada con la 003 (T26). | 2026-10-19 |
| A-21 | ¿Cómo se pinta la frase mientras el avatar repite sola una palabra tocada (RF-012)? | Las demás palabras conservan el aspecto de la frase terminada y solo la tocada se resalta como la que suena, desde que el motor confirma su inicio hasta que vuelve al reposo; también si el toque sustituye una frase en curso (A-03), cuyo resto ya no se pinta pendiente. Lo fija 012 A-13 (hallazgo H-16 de la certificación de la 012). Decidido por delegación de David el 2026-10-22, con su aprobación del 2026-10-24. | 2026-10-22 |

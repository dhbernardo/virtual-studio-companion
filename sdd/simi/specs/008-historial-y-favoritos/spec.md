# Especificación 008: Historial y favoritos

> **Estado:** Aprobado
> **Versión 2 (2026-10-24):** aclaraciones A-05 a A-11 y los retoques de RF-001, RF-002, RF-004, RF-006 y RF-007 que fijan, decididos por delegación de David Bernardo durante el plan, con su aprobación del 2026-10-24.
> **Creada:** 2026-10-18 · **Aprobada:** 2026-10-24, por David Bernardo · **Carpeta:** `specs/008-historial-y-favoritos/`

## 1. Contexto y objetivo

Las frases que alguien traduce se repiten: saludos, preguntas de cada día, señas que está aprendiendo. Esta funcionalidad guarda en el dispositivo las frases traducidas (historial), permite marcar frases y señas del catálogo como favoritas, y reproducirlas de nuevo con un toque. Todo queda en el teléfono: no se sincroniza ni se envía.

## 2. Actores

- **Usuario:** quiere volver a lo que ya tradujo y tener a mano lo que más usa.
- **Motor del avatar:** reproduce lo que el usuario elige.

## 3. Historias de usuario

- **HU-01 (P1):** Como usuario, quiero ver las últimas frases que traduje y repetirlas con un toque, para no escribirlas de nuevo.
- **HU-02 (P1):** Como usuario, quiero marcar una frase como favorita, para encontrarla rápido.
- **HU-03 (P1):** Como usuario, quiero marcar una seña del catálogo como favorita, para repasar las que estoy aprendiendo.
- **HU-04 (P2):** Como usuario, quiero borrar una entrada o todo el historial, para controlar lo que queda guardado.
- **HU-05 (P2):** Como usuario, quiero buscar en mi historial y mis favoritos, para encontrar una frase antigua.
- **HU-06 (P3):** Como usuario, quiero saber si una frase vino del teclado, la voz o una imagen, para recordar el contexto.

## 4. Requisitos funcionales

### RF-001: Guardar cada traducción

- **Historia:** HU-01
- **Patrón EARS:** Evento
- **Requisito:** CUANDO el motor confirma el inicio de una frase enviada desde el traductor con «Traducir», el sistema DEBE guardarla en el historial con la fecha y hora y la fuente (teclado, voz, imagen); SI ya existe una entrada con la misma frase (carácter a carácter), ENTONCES solo DEBE actualizar su fecha, de modo que sube al principio y conserva su fuente y su estrella (A-05).

```gherkin
Escenario: RF-001 — guardar «Hola, buenos días»
  Dado que el historial está vacío
  Cuando el usuario traduce «Hola, buenos días» y el motor confirma el inicio
  Entonces el historial tiene una entrada con ese texto, la hora actual y fuente «teclado»
```

### RF-002: Tope del historial

- **Historia:** HU-01
- **Patrón EARS:** Universal
- **Requisito:** El sistema DEBE conservar como máximo 200 entradas de historial que no sean favoritas y, al superar el tope, borrar las más antiguas de ellas; las favoritas no cuentan ni se borran (A-01, A-06).

```gherkin
Escenario: RF-002 — entrada 201
  Dado que el historial tiene 200 entradas y la más antigua no es favorita
  Cuando se guarda una nueva
  Entonces el historial sigue con 200 entradas y la más antigua desapareció
```

### RF-003: Lista del historial

- **Historia:** HU-01
- **Patrón EARS:** Universal
- **Requisito:** El sistema DEBE mostrar el historial de más reciente a más antiguo, agrupado por día («Hoy», «Ayer», fecha), con el texto, la hora, el icono de la fuente y los botones de reproducir y favorito.

```gherkin
Escenario: RF-003 — ver el historial
  Dado tres frases de hoy y dos de ayer
  Cuando el usuario abre Historial
  Entonces ve el grupo «Hoy» con tres frases y «Ayer» con dos, la más reciente primero
```

### RF-004: Repetir una frase

- **Historia:** HU-01
- **Patrón EARS:** Evento
- **Requisito:** CUANDO el usuario toca una frase del historial o de favoritos, el sistema DEBE abrir el traductor con esa frase en el campo y enviarla al motor, y, CUANDO el motor confirma el inicio, la entrada DEBE subir al principio del historial conservando su fuente (A-07).

```gherkin
Escenario: RF-004 — repetir desde el historial
  Dado la frase «¿Dónde está el baño?» de ayer
  Cuando el usuario la toca
  Entonces el traductor se abre con ella, el avatar la signa y la frase pasa a «Hoy»
```

### RF-005: Frase favorita

- **Historia:** HU-02
- **Patrón EARS:** Evento
- **Requisito:** CUANDO el usuario pulsa la estrella de una frase (en el traductor sobre el texto confirmado, en el historial o en favoritos), el sistema DEBE marcarla o desmarcarla como favorita de inmediato, y una favorita no DEBE borrarse por el tope del historial.

```gherkin
Escenario: RF-005 — marcar favorita
  Dado la frase «Gracias» en el historial
  Cuando el usuario pulsa su estrella
  Entonces aparece en Favoritos > Frases y la estrella queda marcada en el historial
```

### RF-006: Seña favorita

- **Historia:** HU-03
- **Patrón EARS:** Evento
- **Requisito:** CUANDO el usuario pulsa la estrella de una seña en el catálogo (lista o detalle), el sistema DEBE marcarla o desmarcarla como favorita y mostrarla en Favoritos > Señas con su glosa y categoría y el botón de reproducir, que abre el detalle de la seña en el catálogo y la reproduce (A-08).

```gherkin
Escenario: RF-006 — seña favorita
  Dado la seña «mamá» en Familia
  Cuando el usuario pulsa su estrella
  Entonces «mamá» aparece en Favoritos > Señas con «Familia» y se puede reproducir desde ahí
```

### RF-007: Borrar

- **Historia:** HU-04
- **Patrón EARS:** Evento
- **Requisito:** CUANDO el usuario desliza una entrada del historial, o elige «Borrar» en su menú, el sistema DEBE borrarla con opción de deshacer durante 5 segundos; CUANDO pulsa «Borrar historial» y confirma, DEBE borrar todas las entradas que no sean favoritas (A-09).

```gherkin
Escenario: RF-007 — borrar todo
  Dado 30 entradas, 4 de ellas favoritas
  Cuando el usuario pulsa «Borrar historial» y confirma
  Entonces quedan solo las 4 favoritas
```

### RF-008: Buscar

- **Historia:** HU-05
- **Patrón EARS:** Evento
- **Requisito:** CUANDO el usuario escribe al menos 2 caracteres en la búsqueda del historial o de favoritos, el sistema DEBE filtrar por texto sin distinguir mayúsculas ni tildes.

```gherkin
Escenario: RF-008 — buscar «baño»
  Dado la frase «¿Dónde está el baño?» en el historial
  Cuando el usuario escribe «bano»
  Entonces la lista muestra solo esa frase
```

### RF-009: Historial vacío

- **Historia:** HU-01
- **Patrón EARS:** Estado
- **Requisito:** MIENTRAS no haya entradas, el sistema DEBE mostrar un estado vacío que explique que las frases traducidas aparecerán ahí y un acceso al traductor.

```gherkin
Escenario: RF-009 — primera visita
  Dado una instalación nueva
  Cuando el usuario abre Historial
  Entonces ve el estado vacío con la acción «Ir al traductor»
```

### RF-010: Seña favorita que desaparece del catálogo

- **Historia:** HU-03
- **Patrón EARS:** No deseado
- **Requisito:** SI una seña favorita ya no existe en el catálogo tras una sincronización, ENTONCES el sistema DEBE mostrarla como «no disponible» sin botón de reproducir y permitir quitarla.

```gherkin
Escenario: RF-010 — seña retirada
  Dado la seña favorita «x» y un catálogo nuevo sin ella
  Cuando el usuario abre Favoritos > Señas
  Entonces ve «x» marcada como no disponible, sin reproducir y con la opción de quitarla
```

### RF-011: Datos locales y fuera de las copias en la nube

- **Historia:** HU-04
- **Patrón EARS:** Universal
- **Requisito:** El sistema DEBE guardar historial y favoritos solo en el dispositivo y excluirlos de las copias de seguridad en la nube y de la transferencia entre dispositivos.

```gherkin
Escenario: RF-011 — restaurar en otro teléfono
  Dado un usuario con 50 frases en el historial
  Cuando restaura la app en un teléfono nuevo desde la copia de seguridad
  Entonces el historial del teléfono nuevo está vacío
```

### RF-012: Medición de uso

- **Historia:** HU-01
- **Patrón EARS:** Evento
- **Requisito:** CUANDO el usuario repite una frase o marca un favorito con la analítica activa, el sistema DEBE registrar la acción y el tipo (frase o seña), y para las señas su identificador, nunca el texto de las frases.

```gherkin
Escenario: RF-012 — evento de repetición
  Dado que la analítica está activa
  Cuando el usuario repite una frase desde el historial
  Entonces se registra un evento «history_replay» sin el texto
```

## 5. Requisitos no funcionales

- **RNF-001 (Rendimiento):** la lista con 200 entradas se abre en menos de 300 ms y la búsqueda responde en menos de 100 ms.
- **RNF-002 (Privacidad):** el historial contiene lo que el usuario dijo o escribió: no sale del dispositivo, no va a analítica ni a registros y no entra en las copias en la nube.
- **RNF-003 (Accesibilidad):** borrar por deslizamiento tiene alternativa por menú; las estrellas anuncian «Favorito» o «No favorito».

## 6. Casos límite

- Misma frase con distinta capitalización («hola» y «Hola»): son entradas distintas.
- Frase traducida que el motor rechazó (sin señas): no se guarda.
- Repetir una frase con el motor no listo: se abre el traductor con el texto y no se envía.
- Marcar favorita una frase y luego editarla en el traductor: la favorita conserva el texto original; el texto editado, al traducirse, es otra entrada.
- «Repetir» del traductor (la misma frase confirmada): no es una traducción nueva y no toca el historial (A-07).
- Cambio de día mientras la pantalla está abierta: los grupos se recalculan al volver.
- Almacenamiento lleno: el guardado falla en silencio con un error no fatal y la traducción no se ve afectada.
- Deshacer tras cerrar la pantalla: ya no es posible; la entrada queda borrada.

## 7. Fuera de alcance

- Sincronización entre dispositivos o copia en la nube.
- Carpetas, etiquetas o reordenación manual.
- Exportar o compartir el historial.
- Historial de señas reproducidas desde el catálogo (solo frases del traductor).
- Estadísticas de uso para el usuario.

## 8. Aclaraciones

| ID | Pregunta | Decisión | Fecha |
|----|----------|----------|-------|
| A-01 | ¿Tope del historial? | 200 entradas; las favoritas no cuentan para el borrado automático. | 2026-10-18 |
| A-02 | ¿Se guardan las frases dictadas y fotografiadas? | Sí, son texto como cualquier otro, con su fuente. | 2026-10-18 |
| A-03 | ¿Copias de seguridad? | Excluidas: es contenido personal y la app no tiene cuentas. | 2026-10-18 |
| A-04 | ¿Dónde se entra? | Una sección «Guardado» con las pestañas Historial, Frases favoritas y Señas favoritas, accesible desde la barra inferior o desde el traductor. | 2026-10-18 |
| A-05 | ¿Qué pasa si se traduce una frase que ya está en el historial, aunque no sea la última? | Una frase solo tiene una entrada: se actualiza su fecha (sube al principio) y conserva su fuente y su estrella. Así la estrella del traductor y la de Guardado hablan de la misma entrada, y repetir desde Guardado no necesita otra regla. Decidido por delegación de David, con su aprobación del 2026-10-24. | 2026-10-24 |
| A-06 | ¿El tope de 200 cuenta las favoritas? | No: hay como máximo 200 entradas no favoritas; las favoritas se suman aparte y nunca se borran por el tope ni por «Borrar historial». Decidido por delegación de David, con su aprobación del 2026-10-24. | 2026-10-24 |
| A-07 | ¿Cómo llega una frase de Guardado al traductor y qué registra «Repetir»? | Guardado manda al traductor el identificador de la entrada (no el texto) por la ruta; el traductor la lee, la pone en el campo y la envía con su fuente original; al confirmar el inicio, la entrada sube al principio. Con el motor no listo, se queda en el campo sin enviarse. «Repetir» del propio traductor no toca el historial. Decidido por delegación de David, con su aprobación del 2026-10-24. | 2026-10-24 |
| A-08 | ¿Guardado reproduce con un avatar propio? | No: Guardado no compone el hueco del avatar. Una frase se repite en el traductor (RF-004) y «Reproducir» de una seña favorita abre el catálogo en el detalle de esa seña y la reproduce allí, con la cabecera y los estados del motor que el catálogo ya tiene. Decidido por delegación de David, con su aprobación del 2026-10-24. | 2026-10-24 |
| A-09 | ¿Cuál es la alternativa al deslizamiento para borrar (RNF-003)? | Una pulsación larga sobre la entrada abre una hoja con «Borrar», y la misma acción se ofrece a TalkBack como acción personalizada de la fila. Decidido por delegación de David, con su aprobación del 2026-10-24. | 2026-10-24 |
| A-10 | ¿Dónde va «Guardado» en la píldora y cómo se entra desde el traductor? | Cuarto ítem de la píldora: Traductor, Catálogo, Guardado, Ajustes (Práctica, 009, entrará entre Guardado y Ajustes cuando su bandera esté activa). Desde el traductor se entra por la píldora; la estrella sobre la frase confirmada es el único mando de Guardado dentro del traductor. Decidido por delegación de David, con su aprobación del 2026-10-24. | 2026-10-24 |
| A-11 | ¿En qué orden van las frases favoritas y qué se mide al desmarcar? | Favoritos > Frases ordena por la fecha en que se marcó la estrella, la más reciente primero; Favoritos > Señas, igual. Marcar y desmarcar registran el mismo evento con el estado nuevo (`on` u `off`). Decidido por delegación de David, con su aprobación del 2026-10-24. | 2026-10-24 |
| A-12 | La política de privacidad (005 RF-005) no decía en «Lo que se guarda en el teléfono» que el historial y los favoritos se guardan en el teléfono. ¿Qué dice? | Un párrafo nuevo en ese apartado: las frases traducidas (hasta 200, además de las favoritas, cada una con su fecha y su fuente), las frases y señas favoritas y el progreso de la práctica (009 A-12) se guardan solo en el teléfono y fuera de las copias de seguridad de Android (RF-011, D-11; 009 A-10); en Guardado se borra una frase o, con «Borrar historial», todas las no favoritas, y desinstalar la app o borrar sus datos lo borra todo. La fecha de la política sigue siendo el 2026-10-24, la de la 007 y la 010: ninguna versión con esa fecha se ha publicado (`docs/privacidad/` no existe). La referencia de las pruebas se regenera con `scripts/export_privacy_policy.py` y `LegalDocumentTest` busca el párrafo. Decidido por delegación de David, con su aprobación del 2026-10-24. | 2026-10-24 |
| A-13 | En el Samsung S24 Ultra (384 dp de ancho), con la letra al 200 % y Traductor activo, la píldora de cuatro ítems medía 984 px de 1080 (91 %), más que el 90 % que permite la spec 012; con cinco (009), pasaría del ancho. ¿Qué cede? | `MakiDock` ocupa como mucho el 90 % del ancho que recibe. Si el ítem activo no cabe, su relleno lateral baja de `spacing.medium` a `spacing.small`; si aun así no cabe, su nombre termina en elipsis en una línea. Los ítems inactivos conservan sus 48 dp y la píldora no cambia mientras cabe (cualquier ancho con la letra normal). En el S24, con la escala no lineal de Android 14 o posterior, el nombre se lee entero con cuatro ítems. Con la escala lineal de Android 13 o anterior, «Traductor» puede acabar en elipsis en un teléfono de 384 dp. Se rechazó encoger los ítems inactivos por debajo de 48 dp (P5, zona táctil). Decidido por delegación de David. Revisado por David Bernardo el 2026-10-24: en lugar de la elipsis, si el nombre no cabe, el ítem activo muestra solo su icono y su nombre queda para TalkBack (009 A-16). | 2026-10-24 |
| A-14 | La política, en «Estadísticas de uso», no nombra los eventos de Guardado (`history_replay`, `favorite_changed`) ni los de la práctica (009). El texto de Ajustes › Privacidad (`settings_analytics_explanation`) solo enumera traducciones, señas reproducidas, búsquedas, dictados y ajustes, y tampoco nombra la imagen (007), el historial, los favoritos ni la práctica. Lo vio David en la actualización de la 010 T33. ¿Se nombran? | Sin decidir. Ningún evento lleva texto, pero sí la seña o la categoría. Si se nombran, son una frase en ese apartado de la política, con fecha nueva y la referencia de las pruebas regenerada, y otra en el texto de Privacidad. Comprobado en el moto g84; decidido por David Bernardo el 2026-10-24: se nombran (A-15). | 2026-10-24 |
| A-15 | ¿Qué dicen la política, Ajustes › Privacidad y la introducción de lo que envían Guardado, la práctica y la imagen? (A-14, 009 A-13) | Lo que se envía de verdad, siempre sin el contenido. En «Estadísticas de uso», «Lo que envía la app» añade, tras los textos fotografiados: «las frases que repites desde el historial: solo que repetiste una, nunca cuál; los favoritos que marcas o desmarcas: si es una frase o una seña y, si es una seña, cuál, nunca el texto de la frase; las respuestas de la práctica: la categoría y si acertaste y, al terminar, los aciertos y los puntos de la sesión, nunca la seña preguntada». La explicación de Privacidad enumera «traducciones, señas reproducidas, búsquedas, dictados, fotos reconocidas, frases repetidas desde el historial, favoritos, respuestas de la práctica y ajustes» (005 A-25) y la página de analítica de la introducción, lo mismo (010 A-20). La fecha de la política sigue en el 2026-10-24, que no se ha publicado; la referencia de las pruebas se regenera, y `LegalDocumentTest` y `test_export_privacy_policy.py` buscan los fragmentos. La tabla de eventos de `docs/firebase.md` gana los de la 003, la 004, la 008 y la 009. Decidido por David Bernardo el 2026-10-24. | 2026-10-24 |

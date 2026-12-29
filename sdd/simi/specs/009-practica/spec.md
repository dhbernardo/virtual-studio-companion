# Especificación 009: Práctica

> **Estado:** Aprobado
> **Creada:** 2026-10-18 · **Aprobada:** 2026-10-24, por David Bernardo · **Carpeta:** `specs/009-practica/`

## 1. Contexto y objetivo

Ver señas no basta para aprenderlas: hay que reconocerlas. Esta funcionalidad añade la sección Práctica: el avatar signa una palabra y el usuario elige, entre cuatro opciones, cuál es. Las sesiones son de diez preguntas, por categoría o mezcladas; cada acierto suma puntos y mantiene la racha; al terminar se ve el resultado y el progreso por categoría se guarda en el dispositivo. Entra protegida por la bandera remota `feature_practice`, apagada hasta que el responsable del producto la active.

## 2. Actores

- **Usuario:** aprendiz de LSP que quiere comprobar qué señas reconoce.
- **Motor del avatar:** signa la palabra de cada pregunta.
- **Responsable del producto:** activa la práctica con la bandera remota.

## 3. Historias de usuario

- **HU-01 (P1):** Como usuario, quiero que el avatar signe una palabra y elegir cuál es entre cuatro, para practicar el reconocimiento de señas.
- **HU-02 (P1):** Como usuario, quiero practicar una categoría concreta o todas mezcladas, para centrarme en lo que estudio.
- **HU-03 (P2):** Como usuario, quiero ver mi puntuación y mi racha al terminar y acumular puntos, para motivarme.
- **HU-04 (P2):** Como usuario, quiero repetir la seña o verla más despacio durante la pregunta, para fijarme mejor.
- **HU-05 (P3):** Como usuario, quiero ver mi progreso por categoría, para saber qué repasar.

## 4. Requisitos funcionales

### RF-001: Sección disponible según la bandera

- **Historia:** HU-01
- **Patrón EARS:** Opcional
- **Requisito:** DONDE la bandera remota de práctica está activa, el sistema DEBE mostrar la sección Práctica; en otro caso no DEBE mostrarla ni en la navegación ni en Ajustes.

```gherkin
Escenario: RF-001 — bandera apagada
  Dado que la bandera de práctica está apagada
  Cuando el usuario abre la app
  Entonces la barra de navegación no muestra Práctica
```

### RF-002: Elegir categoría

- **Historia:** HU-02
- **Patrón EARS:** Universal
- **Requisito:** El sistema DEBE ofrecer «Todas las categorías» y cada categoría con al menos 4 señas jugables (con una palabra que el motor signe, A-08), mostrando su progreso (aciertos sobre preguntas respondidas); las categorías con menos de 4 señas jugables no DEBEN aparecer.

```gherkin
Escenario: RF-002 — lista de categorías
  Dado el catálogo con 20 categorías, todas con 4 señas o más
  Cuando el usuario abre Práctica
  Entonces ve «Todas» y las 20 categorías con su progreso
```

### RF-003: Pregunta

- **Historia:** HU-01
- **Patrón EARS:** Evento
- **Requisito:** CUANDO empieza una pregunta, el sistema DEBE pedir al motor que signe la palabra de una seña elegida al azar entre las no preguntadas en la sesión y mostrar cuatro opciones en orden aleatorio: la correcta y tres distractores de la misma categoría (o de cualquiera si no hay suficientes), sin repetir glosas.

```gherkin
Escenario: RF-003 — pregunta de Familia
  Dado una sesión de Familia
  Cuando empieza la pregunta 1 con la seña «mamá»
  Entonces el avatar signa «mamá» y se muestran cuatro opciones distintas de Familia, una de ellas «mamá»
```

### RF-004: Responder

- **Historia:** HU-01
- **Patrón EARS:** Evento
- **Requisito:** CUANDO el usuario elige una opción, el sistema DEBE bloquear las demás, marcar la elegida como correcta o incorrecta mostrando siempre la correcta, sumar 10 puntos si acertó, actualizar la racha (acierto suma, fallo la pone a cero) y ofrecer «Siguiente».

```gherkin
Escenario: RF-004 — acierto
  Dado la pregunta de «mamá» con racha 2
  Cuando el usuario elige «mamá»
  Entonces la opción se marca correcta, los puntos de la sesión suben 10 y la racha pasa a 3
```

### RF-005: Repetir y ver despacio

- **Historia:** HU-04
- **Patrón EARS:** Evento
- **Requisito:** CUANDO el usuario pulsa «Repetir», el sistema DEBE pedir al motor que repita la seña; CUANDO pulsa «Despacio», DEBE repetirla a 0,5× y restaurar la velocidad anterior al terminar.

```gherkin
Escenario: RF-005 — ver despacio
  Dado la velocidad del usuario en 1×
  Cuando pulsa «Despacio»
  Entonces el motor signa la seña a 0,5× y al terminar la velocidad vuelve a 1×
```

### RF-006: Resumen de la sesión

- **Historia:** HU-03
- **Patrón EARS:** Evento
- **Requisito:** CUANDO se responde la pregunta 10, el sistema DEBE mostrar el resumen con aciertos sobre 10, puntos de la sesión, mejor racha y las señas falladas con su botón de reproducir, y los botones «Otra vez» y «Volver».

```gherkin
Escenario: RF-006 — fin de sesión
  Dado una sesión con 7 aciertos, 70 puntos y mejor racha 4
  Cuando se responde la décima pregunta
  Entonces el resumen muestra «7 de 10», «70 puntos», «Racha 4» y las 3 señas falladas
```

### RF-007: Progreso acumulado

- **Historia:** HU-05
- **Patrón EARS:** Evento
- **Requisito:** CUANDO termina una sesión, el sistema DEBE sumar a los totales guardados en el dispositivo los puntos, las preguntas respondidas y los aciertos, por categoría y en total, y mostrarlos en la lista de categorías.

```gherkin
Escenario: RF-007 — progreso de Familia
  Dado que Familia tenía 12 aciertos de 20 preguntas
  Cuando termina una sesión de Familia con 7 de 10
  Entonces Familia muestra 19 aciertos de 30 y el total de puntos sube 70
```

### RF-008: Salir a mitad

- **Historia:** HU-01
- **Patrón EARS:** Evento
- **Requisito:** CUANDO el usuario intenta salir con una sesión a medias, el sistema DEBE pedir confirmación y, si confirma, descartar la sesión sin sumar nada al progreso.

```gherkin
Escenario: RF-008 — salir en la pregunta 4
  Dado una sesión en la pregunta 4 con 30 puntos
  Cuando el usuario pulsa atrás y confirma
  Entonces vuelve a la lista de categorías y el progreso guardado no cambia
```

### RF-009: Motor no disponible

- **Historia:** HU-01
- **Patrón EARS:** Estado
- **Requisito:** MIENTRAS el motor no esté listo, el sistema DEBE mostrar la lista de categorías con «Empezar» deshabilitado y el motivo; SI el motor falla durante una sesión, ENTONCES DEBE pausar la sesión y ofrecer reintentar.

```gherkin
Escenario: RF-009 — motor cargando
  Dado que el motor aún carga
  Cuando el usuario abre Práctica
  Entonces ve las categorías pero «Empezar» está deshabilitado con «El avatar se está preparando»
```

### RF-010: Conservar la sesión al recrear la pantalla

- **Historia:** HU-01
- **Patrón EARS:** Evento
- **Requisito:** CUANDO la Activity o el proceso se recrean con la sesión a medias (un cambio de configuración como el tamaño de letra, o el sistema que cierra la app en segundo plano y el usuario la reabre), el sistema DEBE conservar la pregunta, las opciones, la respuesta dada y la puntuación de la sesión (A-07; la app es solo vertical, constitución §2, así que no hay rotación).

```gherkin
Escenario: RF-010 — cambiar el tamaño de letra en la pregunta 5
  Dado la pregunta 5 respondida correctamente
  Cuando el tamaño de letra del sistema cambia y la pantalla se recompone
  Entonces sigue viendo la pregunta 5 con su respuesta marcada y los mismos puntos
```

### RF-011: Medición de uso

- **Historia:** HU-03
- **Patrón EARS:** Evento
- **Requisito:** CUANDO el usuario responde o termina una sesión con la analítica activa, el sistema DEBE registrar la categoría y si acertó, y al terminar los aciertos y los puntos de la sesión.

```gherkin
Escenario: RF-011 — evento de respuesta
  Dado que la analítica está activa
  Cuando el usuario acierta una pregunta de Familia
  Entonces se registra un evento con category_id «family» y correcto «sí»
```

## 5. Requisitos no funcionales

- **RNF-001 (Reactividad):** las opciones aparecen a la vez que empieza la seña, sin esperar a que termine.
- **RNF-002 (Accesibilidad):** las opciones son botones con nombre; el resultado de la respuesta se anuncia; acierto y fallo se distinguen por icono y texto, no solo por color.
- **RNF-003 (Equidad):** en una sesión no se repite una seña y los distractores no comparten palabras con la correcta.

## 6. Casos límite

- Categoría con exactamente 4 señas: todas las preguntas usan las mismas 4 señas en distinto orden; la sesión tiene 4 preguntas en lugar de 10.
- Señas que comparten una palabra (p. ej. «como» y «cual»): no pueden ser opción y distractor en la misma pregunta.
- Catálogo sincronizado a mitad de sesión: la sesión termina con el catálogo anterior.
- Respuesta mientras la seña aún se signa: se admite y el avatar termina la seña.
- Primera sesión sin progreso: las categorías muestran «Sin practicar».
- Motor simulado: funciona igual (las señas se simulan).

## 7. Fuera de alcance

- Modo de deletreo o de escritura de la respuesta (decisión de David, 2026-10-18).
- Lecciones, currículo o niveles.
- Clasificaciones, logros compartidos o cuentas.
- Recordatorios o notificaciones de práctica.
- Tiempo límite por pregunta.

## 8. Aclaraciones

| ID | Pregunta | Decisión | Fecha |
|----|----------|----------|-------|
| A-01 | ¿Qué modos? | Solo reconocer señas con 4 opciones (decisión de David, 2026-10-18). | 2026-10-18 |
| A-02 | ¿Puntuación? | 10 puntos por acierto, 0 por fallo; racha de aciertos seguidos; totales locales por categoría y globales. | 2026-10-18 |
| A-03 | ¿Longitud de la sesión? | 10 preguntas, o tantas como señas tenga la categoría si son menos de 10. | 2026-10-18 |
| A-04 | ¿Dónde aparece? | Como cuarta sección de la barra inferior solo cuando la bandera está activa; mientras tanto no existe en la interfaz. | 2026-10-18 |
| A-05 | En una sesión de «Todas las categorías», ¿a qué categoría se suma el progreso? | Cada respuesta se suma a la categoría de la seña preguntada; «Todas» muestra la suma de todas las categorías y no guarda totales propios. Decidido por delegación de David, con su aprobación del 2026-10-24. | 2026-10-24 |
| A-06 | ¿Cambiar de sección desde la píldora con una sesión a medias cuenta como «salir» (RF-008)? | No: la sesión se conserva y al volver sigue la misma pregunta («Repetir» vuelve a signarla si otra sección usó el avatar). Solo Atrás pide confirmación. Decidido por delegación de David, con su aprobación del 2026-10-24. | 2026-10-24 |
| A-07 | RF-010 hablaba de rotación, pero la app es solo vertical (constitución §2). ¿Qué se conserva y cuándo? | La sesión completa (pregunta, opciones, respuesta, puntos, racha) ante la recreación de la Activity (tamaño de letra) y del proceso (cerrado en segundo plano), guardada en el estado de la pantalla; RF-010 reescrito. Decidido por delegación de David, con su aprobación del 2026-10-24. | 2026-10-24 |
| A-08 | ¿Qué es una seña «jugable» y qué pasa si RF-003 (distractores de la misma categoría) y RNF-003 (sin palabras compartidas) no se pueden cumplir a la vez? | Jugable es una seña con una palabra que el motor signa (la misma regla con la que el catálogo la reproduce); las categorías cuentan solo esas. Los distractores se eligen primero de la misma categoría sin palabras compartidas ni glosas repetidas, después de cualquier categoría y, solo si aun así no hay tres, se admiten los que comparten palabra: nunca hay menos de cuatro opciones. RF-002 precisado. Decidido por delegación de David, con su aprobación del 2026-10-24. | 2026-10-24 |
| A-09 | ¿Qué `category_id` lleva la analítica de una sesión de «Todas»? | `practice_answered` lleva la categoría de la seña preguntada; `practice_finished` lleva `all`. Decidido por delegación de David, con su aprobación del 2026-10-24. | 2026-10-24 |
| A-10 | ¿El progreso entra en la copia de seguridad de Android? | Sigue la regla de la base de datos `maki.db`, que fija la 008 (hoy excluida de las copias por su RF-011); no se trata aparte. Decidido por delegación de David, con su aprobación del 2026-10-24. | 2026-10-24 |
| A-11 | A-04 la llama «cuarta sección», pero la 008 añade «Guardado» como cuarta (008 A-10). ¿Dónde va Práctica? | Entre «Guardado» y «Ajustes»: Traductor, Catálogo, Guardado, Práctica (solo con la bandera activa) y Ajustes. «Cuarta» en A-04 describía la píldora de tres ítems de entonces; manda este orden, el mismo que fija la 008 en su A-10. Decidido por delegación de David, con su aprobación del 2026-10-24. | 2026-10-24 |
| A-12 | ¿La política de privacidad dice que el progreso se guarda en el teléfono? | Sí: el párrafo nuevo de «Lo que se guarda en el teléfono» (008 A-12) nombra el progreso de la práctica (preguntas respondidas, aciertos y puntos de cada categoría) junto al historial y los favoritos: solo en el teléfono, fuera de las copias de seguridad de Android (A-10) y borrado al desinstalar la app o borrar sus datos. Sin fecha nueva de la política. Decidido por delegación de David, con su aprobación del 2026-10-24. | 2026-10-24 |
| A-13 | La política, en «Estadísticas de uso», y el texto de Ajustes › Privacidad no nombran `practice_answered` ni `practice_finished`. ¿Se nombran? | Sin decidir, junto con 008 A-14, que trata también Guardado y la imagen. Comprobado en el moto g84; decidido por David Bernardo el 2026-10-24: se nombran (A-15). | 2026-10-24 |
| A-14 | En Android Studio, las vistas previas «Oscuro» de `@MakiPreviews` salen con fondo blanco, porque la anotación usa `showBackground = true` (T30). Pasa en todas las del proyecto, no en la app. ¿Se corrige? | Sin decidir. La salida es quitar `showBackground` o darle a la vista previa oscura el fondo del tema, en `:core:designsystem`. Solo afecta a las vistas previas. Comprobado en Android Studio; pendiente de revisión de David. | 2026-10-24 |
| A-15 | ¿Cómo nombran la política, Ajustes › Privacidad y la introducción los eventos de la práctica? (A-13) | La política, en «Lo que envía la app»: «las respuestas de la práctica: la categoría y si acertaste y, al terminar, los aciertos y los puntos de la sesión, nunca la seña preguntada» (`practice_answered` y `practice_finished`, D-10). Ajustes › Privacidad y la página de analítica de la introducción la nombran como «respuestas de la práctica». Es la misma decisión que 008 A-15, que trata también Guardado y la imagen. Decidido por David Bernardo el 2026-10-24. | 2026-10-24 |
| A-16 | Con la bandera de la práctica activa y la letra al 200 %, en un teléfono de 384 dp de ancho (el S24), la píldora de cinco ítems no cabe: el nombre «Traductor» del ítem activo pasaba de su única línea y los flotantes Pausar y Detener del traductor se solapaban 45 px (`specs/010-primer-arranque/evidencia/t23-t32-suite-s24-limpio.txt`, §6). ¿Qué cede? (008 A-13) | Solo iconos cuando el nombre no cabe. Si el nombre del ítem activo no cabe en una línea ni con el relleno lateral menor, el ítem activo muestra solo su icono, como los demás, y su nombre queda como descripción de la pestaña seleccionada, que TalkBack lee. Lo decide una medida, la del nombre en su estilo frente al ancho que dejan los demás ítems, y no un umbral de tamaño de letra; la píldora sigue ocupando como mucho el 90 % del ancho y cada ítem conserva sus 48 dp. Los flotantes del traductor nunca se encogen ni se pisan: si su columna no cabe en el alto de su ventana, los que no caben pasan a una segunda columna a la derecha, en el mismo orden. Sustituye la elipsis de 008 A-13. Decidido por David Bernardo el 2026-10-24 (plan §8; 012 A-15). | 2026-10-24 |

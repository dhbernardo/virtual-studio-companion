# Especificación 004: Avatar y apariencia

> **Estado:** Aprobado
> **Aprobada:** 2026-10-22, por delegación de David; enmendada el mismo día con A-09 a A-25 y, tras la segunda ronda de la puerta 2, con A-26 a A-33, y el 2026-10-23 en A-10 con las manos medidas (T39) (A-05 a A-33 con su aprobación del 2026-10-24)
> **Creada:** 2026-10-18 · **Carpeta:** `specs/004-avatar-y-apariencia/`

## 1. Contexto y objetivo

El motor permite elegir avatar, encuadre, fondo, vida en reposo de la cara, brillo y tasas de fotogramas. Hoy nada de eso se puede cambiar desde la app. Esta funcionalidad añade la pantalla «Avatar» dentro de Ajustes, con el escenario visible para ver el efecto de cada cambio al instante, y guarda cada elección para aplicarla en cada arranque en cuanto el motor esté listo.

Usa del motor las órdenes `GetAvatars`, `SetAvatar`, `SetFraming`, `SetIdleMotion`, `SetBrightness` y `SetFrameRates`, y los eventos `ready`, `avatars`, `avatarChanged` y `error`. El fondo de color no se pide al motor: desde la 003 la superficie del avatar va encima de la ventana con fondo transparente y, desde la 012, cada sección pinta detrás de Lucía su escena; el color elegido es el de esa escena (A-05).

## 2. Actores

- **Usuario:** quiere un avatar y una apariencia con los que se vea cómodo, y ahorrar batería si lo necesita.
- **Motor del avatar:** informa de los avatares disponibles y aplica los ajustes.

## 3. Historias de usuario

- **HU-01 (P1):** Como usuario, quiero elegir entre los avatares disponibles y que la app lo recuerde, para ver siempre el que prefiero.
- **HU-02 (P1):** Como usuario, quiero fijar el encuadre por defecto (cuerpo, torso o cara), para ver las manos como me resulte más claro.
- **HU-03 (P2):** Como usuario, quiero elegir si el avatar se dibuja sobre el fondo de la app o sobre un color, para mejorar el contraste.
- **HU-04 (P2):** Como usuario, quiero activar o desactivar la vida en reposo de la cara y su intensidad, para que el avatar me resulte natural sin distraerme.
- **HU-05 (P2):** Como usuario, quiero ajustar el brillo del avatar, para verlo bien en mi pantalla.
- **HU-06 (P2):** Como usuario, quiero un modo de ahorro de batería, para usar la app mucho rato sin agotar el teléfono.
- **HU-07 (P3):** Como usuario, quiero restablecer la apariencia a los valores de fábrica, para deshacer mis pruebas.

## 4. Requisitos funcionales

### RF-001: Lista de avatares disponibles

- **Historia:** HU-01
- **Patrón EARS:** Universal
- **Requisito:** El sistema DEBE mostrar los avatares que informa el motor con su alias y descripción, marcando el predeterminado y el elegido actualmente, con el escenario visible en la misma pantalla.

```gherkin
Escenario: RF-001 — ver los avatares
  Dado que el motor informa Lucía (predeterminada), Valeria, Rosa y Mateo
  Cuando el usuario abre «Avatar»
  Entonces ve los cuatro con alias y descripción, Lucía marcada como predeterminada y como actual
```

### RF-002: Elegir avatar

- **Historia:** HU-01
- **Patrón EARS:** Evento
- **Requisito:** CUANDO el usuario elige un avatar, el sistema DEBE pedir el cambio al motor, marcarlo como actual cuando el motor lo confirme y guardar la elección para los siguientes arranques.

```gherkin
Escenario: RF-002 — elegir a Mateo
  Dado que el avatar actual es Lucía
  Cuando el usuario elige Mateo
  Entonces su fila dice «Cambiando…» hasta que el motor confirma el cambio y después la lista lo marca como actual y el escenario muestra a Mateo

Escenario: RF-002 — Mateo tras reiniciar
  Dado que el usuario eligió Mateo
  Cuando la app arranca otra vez
  Entonces el motor recibe SetAvatar con Mateo antes que los demás ajustes y el escenario muestra a Mateo
```

### RF-003: Avatar guardado que ya no existe

- **Historia:** HU-01
- **Patrón EARS:** No deseado
- **Requisito:** SI el avatar guardado no está entre los que informa el motor o el motor responde que no lo encuentra al aplicarlo al arrancar, ENTONCES el sistema DEBE usar el predeterminado del motor, devolver la preferencia a «el predeterminado del motor» (sin avatar elegido) y avisar una sola vez «Tu avatar ya no está disponible; se usará» seguido del alias del predeterminado.

```gherkin
Escenario: RF-003 — avatar retirado en una versión nueva
  Dado que la preferencia guardada es «SignAvatarIK_Ch31» y el motor ya no lo incluye
  Cuando la app arranca y el motor avisa listo
  Entonces se ve a Lucía, la preferencia pasa al predeterminado (sin id guardado) y aparece una sola vez «Tu avatar ya no está disponible; se usará Lucía» encima del menú
```

### RF-004: Encuadre por defecto

- **Historia:** HU-02
- **Patrón EARS:** Evento
- **Requisito:** CUANDO el usuario elige cuerpo, torso o cara, el sistema DEBE aplicarlo al motor y guardarlo como encuadre por defecto, el mismo que usa el control rápido del traductor.

```gherkin
Escenario: RF-004 — encuadre cara
  Dado que el encuadre guardado es cuerpo
  Cuando el usuario elige «Cara»
  Entonces el motor recibe el encuadre cara una sola vez
  Y el botón de encuadre del traductor muestra el icono de cara y se anuncia «Encuadre, Cara»
```

### RF-005: Fondo

- **Historia:** HU-03
- **Patrón EARS:** Evento
- **Requisito:** CUANDO el usuario elige «Fondo de la app» o uno de los seis colores del tema, el sistema DEBE pintar con ese color la escena que va detrás del avatar en todas las secciones y guardarlo; con «Fondo de la app» cada sección pinta su propia escena (012, RF-010).

```gherkin
Escenario: RF-005 — elegir Arena
  Dado que el fondo es el de la app
  Cuando el usuario elige el color «Arena»
  Entonces la escena detrás del avatar es arena en el traductor y en la cabecera del catálogo, expandida y compacta

Escenario: RF-005 — volver al fondo de la app
  Dado que el fondo es Arena
  Cuando el usuario elige «Fondo de la app»
  Entonces el traductor vuelve a su forma turquesa clara y, en la lista de Familia, la cabecera vuelve a la tarjeta coral
```

### RF-006: Vida en reposo de la cara

- **Historia:** HU-04
- **Patrón EARS:** Evento
- **Requisito:** CUANDO el usuario activa o desactiva la vida en reposo o mueve su intensidad entre 0 y 100 %, el sistema DEBE aplicarlo al motor en cada paso, con el motor listo, y guardarlo al soltar (A-15).

```gherkin
Escenario: RF-006 — bajar la intensidad
  Dado que la vida en reposo está activa al 100 %
  Cuando el usuario la baja al 40 %
  Entonces el motor recibe activada con intensidad 0,4 y la preferencia guarda 40 %
```

### RF-007: Brillo

- **Historia:** HU-05
- **Patrón EARS:** Evento
- **Requisito:** CUANDO el usuario mueve el brillo entre 50 % y 150 % (100 % es el valor de fábrica), el sistema DEBE aplicarlo al motor en cada paso, con el motor listo, y guardarlo al soltar (A-15).

```gherkin
Escenario: RF-007 — subir el brillo
  Dado que el brillo está al 100 %
  Cuando el usuario lo sube al 120 %
  Entonces el motor recibe 1,2 y el avatar se ve más claro
```

### RF-008: Ahorro de batería

- **Historia:** HU-06
- **Patrón EARS:** Evento
- **Requisito:** CUANDO el usuario elige un modo de rendimiento (Normal: 10 fps en reposo y 60 signando; Ahorro: 5 y 30; Fluido: 15 y 90), el sistema DEBE aplicar las tasas al motor y guardar el modo.

```gherkin
Escenario esquema: RF-008 — elegir un modo
  Dado que el modo es <anterior>
  Cuando el usuario elige «<modo>»
  Entonces el motor recibe reposo <reposo> y reproducción <reproduccion> una sola vez y el modo guardado es <modo>

  Ejemplos:
    | anterior | modo   | reposo | reproduccion |
    | Normal   | Ahorro | 5      | 30           |
    | Normal   | Fluido | 15     | 90           |
    | Ahorro   | Normal | 10     | 60           |
```

### RF-009: Aplicar los ajustes al arrancar

- **Historia:** HU-01 a HU-06
- **Patrón EARS:** Evento
- **Requisito:** CUANDO la app arranca, el sistema DEBE pedir al motor el avatar guardado (si el usuario eligió uno), el encuadre, la vida en reposo, el brillo y las tasas guardados, en ese orden, para que los aplique en cuanto avise que está listo; cada valor guardado se aplica una sola vez, sin intervención del usuario; el primer fotograma del contenido tras el splash ya pinta la escena con el fondo guardado, sin esperar al motor.

```gherkin
Escenario: RF-009 — arranque con ajustes guardados
  Dado que el usuario guardó Mateo, torso, fondo arena, vida en reposo al 40 %, brillo 120 % y modo Ahorro
  Cuando la app arranca y el motor avisa que está listo
  Entonces el motor recibe SetAvatar, SetFraming, SetIdleMotion, SetBrightness y SetFrameRates una sola vez cada una y en ese orden
  Y el escenario muestra a Mateo con esa apariencia sobre la escena arena
```

### RF-010: Valor rechazado por el motor

- **Historia:** HU-04 a HU-06
- **Patrón EARS:** No deseado
- **Requisito:** SI el motor rechaza un valor, ENTONCES el sistema DEBE devolver el control y la preferencia a un valor que el motor acepta, el avatar anterior (A-13) o, en el brillo, la vida en reposo y las tasas, el de fábrica, que aplica una vez (A-26), y registrar un error no fatal sin mostrar un mensaje.

```gherkin
Escenario: RF-010 — brillo rechazado
  Dado que el brillo guardado es 120 % y el usuario lo sube al 130 %
  Cuando el motor responde INVALID_VALUE a SetBrightness 1,3
  Entonces el control y la preferencia pasan al 100 % de fábrica, el motor recibe 1,0 una vez y se registra un error no fatal sin valores
  Y no aparece ningún aviso
```

### RF-011: Cambios con el motor no disponible

- **Historia:** HU-01 a HU-06
- **Patrón EARS:** Estado
- **Requisito:** MIENTRAS el motor no esté listo, el sistema DEBE permitir cambiar los ajustes, guardarlos y aplicarlos cuando el motor avise que está listo, indicando «Se aplicará cuando el avatar esté listo».

```gherkin
Escenario: RF-011 — subir el brillo con el motor cargando
  Dado que el motor aún carga
  Cuando el usuario sube el brillo al 120 % y suelta
  Entonces la preferencia se guarda y se ve la nota «Se aplicará cuando el avatar esté listo»
  Y al avisar el motor que está listo recibe 1,2 una sola vez
```

### RF-012: Restablecer

- **Historia:** HU-07
- **Patrón EARS:** Evento
- **Requisito:** CUANDO el usuario pulsa «Restablecer apariencia» y confirma en el diálogo «¿Restablecer la apariencia?», el sistema DEBE volver a los valores de fábrica (avatar predeterminado del motor, cuerpo, fondo de la app, vida en reposo activa al 100 %, brillo 100 % y modo Normal) y aplicarlos, con `SetAvatar` solo si el avatar cambia; la velocidad del traductor no cambia y «Cancelar» no toca nada.

```gherkin
Escenario esquema: RF-012 — restablecer
  Dado que el usuario eligió Mateo, cara, Pizarra, vida en reposo desactivada, brillo 140 %, modo Fluido y velocidad 1,5×
  Cuando pulsa «Restablecer apariencia» y confirma
  Entonces el control de <ajuste> muestra <valor> y el motor recibe <orden>
  Y la velocidad sigue en 1,5×

  Ejemplos:
    | ajuste         | valor           | orden                                        |
    | avatar         | Lucía           | SetAvatar SignAvatarIK                       |
    | encuadre       | Cuerpo          | SetFraming full                              |
    | fondo          | Fondo de la app | ninguna; la escena vuelve a la de su sección |
    | vida en reposo | activa al 100 % | SetIdleMotion activada con intensidad 1      |
    | brillo         | 100 %           | SetBrightness 1,0                            |
    | modo           | Normal          | SetFrameRates reposo 10 y reproducción 60    |

Escenario: RF-012 — cancelar
  Dado que el usuario puso el brillo al 140 %
  Cuando pulsa «Restablecer apariencia» y elige «Cancelar»
  Entonces el brillo sigue al 140 % y el motor no recibe ninguna orden
```

### RF-013: Medición de uso

- **Historia:** HU-01
- **Patrón EARS:** Evento
- **Requisito:** CUANDO el usuario cambia un ajuste con la analítica activa, el sistema DEBE registrar el nombre del ajuste y el valor nuevo, y el identificador del avatar como propiedad de uso.

```gherkin
Escenario: RF-013 — evento de cambio de avatar
  Dado que la analítica está activa
  Cuando el usuario elige Mateo
  Entonces se registra un evento con ajuste «avatar» y valor «SignAvatarIK_Ch31»
```

### RF-014: Entrar a «Avatar» desde Ajustes

- **Historia:** HU-01
- **Patrón EARS:** Evento
- **Requisito:** CUANDO el usuario pulsa «Avatar» en Ajustes, el sistema DEBE abrir la pantalla Avatar con el escenario visible dentro de la sección Ajustes, y Atrás DEBE volver a Ajustes.

```gherkin
Escenario: RF-014 — entrar a Avatar
  Dado que el usuario está en Ajustes
  Cuando pulsa «Avatar»
  Entonces ve la pantalla Avatar con el escenario arriba y la píldora sigue marcando Ajustes
  Y al pulsar Atrás vuelve a Ajustes
```

### RF-015: Aplicar al motor cada cambio guardado

- **Historia:** HU-01, HU-02
- **Patrón EARS:** Evento
- **Requisito:** CUANDO cambia un ajuste guardado de la apariencia (avatar, encuadre, vida en reposo, brillo o modo), el sistema DEBE aplicar al motor el valor guardado una sola vez, aunque el traductor no se haya abierto en ese proceso; los pasos de la vista previa de un deslizador (A-15) van aparte, y el valor que ya mostró no se vuelve a enviar al soltar.

```gherkin
Escenario: RF-015 — encuadre sin el traductor
  Dado que la app se restauró directamente en Ajustes y el traductor no se ha abierto
  Cuando el usuario elige «Cara» en Avatar
  Entonces el motor recibe el encuadre cara una sola vez
```

## 5. Requisitos no funcionales

- **RNF-001 (Reactividad):** un cambio de encuadre, fondo o brillo se ve en el escenario en menos de 300 ms, medido como dice A-17, con su límite propio en Ahorro.
- **RNF-002 (Accesibilidad):** cada control tiene nombre y valor anunciables; los deslizadores se ajustan con las acciones de TalkBack y con un teclado físico, en pasos del 10 %; los colores del fondo tienen nombre, no solo muestra.
- **RNF-003 (Batería):** en modo Ahorro el tiempo de CPU del proceso de la app en reposo, medido durante dos minutos con el avatar quieto en el traductor, baja al menos un 30 % respecto a Normal en el moto g84, con el protocolo de A-08 y A-17.

## 6. Casos límite

- Un solo avatar disponible: la lista lo muestra marcado como actual y pulsarlo no hace nada, sin aviso de error.
- Cambiar de avatar mientras signa: la nota «Lo que el avatar está signando se detendrá al cambiarlo» y el comportamiento de A-18.
- Pulsar el avatar actual, con otro cambiando o sin él; varias elecciones seguidas; la elección guardada al pedirla, «Cambiando…» y el plazo sin respuesta: como dice A-18.
- El motor informa avatares después de abrir la pantalla: la lista se actualiza sola.
- La pantalla se abre con el motor no disponible: se ve la misma nota que mientras carga y el escenario muestra su error con «Reintentar» (A-27).
- Motor simulado: ofrece los cuatro avatares y acepta todos los ajustes.
- Cualquier valor guardado ilegible, fuera de rango o fuera de paso, también la intensidad: vuelve al de fábrica sin aviso (A-18).
- Modo oscuro: con «Fondo de la app» la escena de cada sección usa sus tonos oscuros, y con un color, su variante oscura (A-10).
- Al arrancar con otro avatar guardado: puede verse el predeterminado unos instantes (A-18).
- Cambiar de avatar: no añade fotogramas negros (A-18).
- Restablecer con el motor sin listo: sigue RF-011; si había otro avatar guardado, al pasar a listo puede verse un instante antes del predeterminado, y no se avisa aunque ya no exista (A-29).
- Un gesto de un deslizador que el sistema interrumpe (la pantalla deja de verse) cuenta como soltar: se guarda el último paso mostrado (A-28).
- La Activity se recrea o el proceso muere con un deslizador a medias: al volver se ve el último valor guardado y el motor vuelve a él (A-06, A-15, A-28).
- Con el motor real: la barra de estado se ve igual que con el simulado (A-16).
- La tasa de reproducción puede quedar limitada por la frecuencia de la pantalla: Fluido no promete 90 fps efectivos (A-17).

## 7. Fuera de alcance

- Ropa, accesorios o colores del avatar (la camiseta de la app de referencia): el motor no lo expone.
- Descargar avatares adicionales.
- Selector de color libre: solo los colores del tema.
- Velocidad de reproducción: se ajusta en el traductor (002) y aquí no se repite.
- Tema claro u oscuro de la app (005).
- Un atajo a esta pantalla desde el escenario del traductor (A-07).
- Pedir al motor un fondo de color (A-05).

## 8. Aclaraciones

| ID | Pregunta | Decisión | Fecha |
|----|----------|----------|-------|
| A-01 | ¿Fondo con selector libre o colores fijos? | Seis colores del tema con nombre (p. ej. Arena, Pizarra, Verde agua, Lavanda, Crema, Negro) más «Fondo de la app». | 2026-10-18 |
| A-02 | ¿Rango del brillo expuesto al usuario? | 50 % a 150 % (el motor admite 0,2 a 3; fuera de ese tramo el avatar se ve lavado u oscuro). | 2026-10-18 |
| A-03 | ¿Modos de rendimiento? | Tres presets en lugar de dos deslizadores: Normal (10/60), Ahorro (5/30), Fluido (15/90). | 2026-10-18 |
| A-04 | ¿Dónde vive la pantalla? | En Ajustes > Avatar, con el escenario visible; también accesible desde un atajo en el escenario del traductor. La segunda parte la sustituye A-07. | 2026-10-18 |
| A-05 | Desde la 003 la superficie del avatar va encima de la ventana con fondo transparente (D-02) y desde la 012 cada sección pinta su escena detrás de Lucía, también el círculo de la cara compacta: un fondo de color del motor la taparía y pintaría un cuadrado en la cabecera compacta. ¿Cómo se aplica el fondo de color? | El color no se pide al motor, que sigue transparente: se pinta la escena de ese color, con su forma de siempre, en todas las secciones; «Fondo de la app» deja la escena de cada sección (la turquesa clara del traductor, la de la familia en la cabecera). Los seis colores son tokens del sistema de diseño en claro y en oscuro, con nombre y contraste comprobado frente al avatar. Decidido por delegación de David, con su aprobación del 2026-10-24. El contraste lo precisa A-10. | 2026-10-22 |
| A-06 | El caso límite hablaba de rotar, pero la app es solo vertical (constitución §2). ¿Qué se conserva? | El valor que el usuario soltó en un deslizador, si la Activity se recrea o el proceso muere en segundo plano: se guarda al soltar, no en cada paso. Decidido por delegación de David. | 2026-10-22 |
| A-07 | ¿Dónde va el atajo del traductor de A-04? | No hay atajo en esta funcionalidad: la columna de flotantes ya tiene cinco botones y el boceto de la 012 no tiene un sexto; Ajustes está a un toque en la píldora del menú. Queda fuera de alcance. Decidido por delegación de David, con su aprobación del 2026-10-24. | 2026-10-22 |
| A-08 | ¿Cómo se mide el consumo de RNF-003 sin perfilador en las pruebas? | Con el tiempo de CPU del proceso (`/proc/<pid>/stat`, utime más stime) durante dos minutos con el avatar quieto en el traductor, en Normal y en Ahorro, en el moto g84 con `unityDevDebug`: Ahorro gasta al menos un 30 % menos. Es la parte del consumo que la app decide. Decidido por delegación de David. Lo concreta A-17, que mantiene `unityDevDebug`. | 2026-10-22 |
| A-09 | La vía de la 002 vive en el ViewModel del traductor y los dos gateways vacían su cola antes de avisar listo: ¿por qué vía llegan al motor los ajustes guardados y cómo se evita que salgan dos veces? (H-01) | Una sola vía en el ámbito de la app para los ajustes de la apariencia: avatar, encuadre (que deja la vía del traductor; revisa 002 D-04), vida en reposo, brillo y tasas. La velocidad sigue en la vía de la 002, que la manda antes de pedir el análisis nuevo de la vista previa. Al arrancar la app la vía pide los valores guardados en el orden de RF-009 (el avatar solo si el usuario eligió uno), esté o no listo el motor; el adaptador los retiene hasta que el motor está listo, también si el paso a listo llega por `status`, y salen una sola vez. Después solo sale lo que cambia. No hay reenvío al avisar listo. Es la única que manda esas órdenes: las pantallas guardan, y los pasos de la vista previa de los deslizadores también pasan por ella (A-15). Aplica los ajustes aunque el traductor no se haya abierto en ese proceso (RF-015). El encuadre de la cabecera del catálogo sigue siendo de la 003 y no toca la preferencia; para que el encuadre guardado no lo pise al arrancar, el catálogo lo vuelve a pedir cuando el motor avisa listo. Decidido por delegación de David, con su aprobación del 2026-10-24. | 2026-10-22 |
| A-10 | A-01 daba los colores como ejemplo y una escena tiene dos tonos: ¿qué colores, qué se pinta, cómo se mide el contraste «frente al avatar»? (H-02, H-13) | Arena, Crema, Lavanda, Verde agua, Pizarra y Negro. Cada uno es un par de tonos (el de la forma o la tarjeta y el de la forma interior o el suelo) más el color de lo que se pinta encima (el texto y el anillo de «Preparando el avatar…» y la marca de la muestra elegida), con valor en claro y en oscuro, en `:core:designsystem` y en `docs/diseno.md`. Con un color elegido, el escenario sustituye los dos tonos de la escena que publica la sección y conserva su estilo, su esquina y su paso al círculo; el círculo de la cara compacta también toma el color, sin mezcla. Con «Fondo de la app», cada sección pinta su escena de siempre (012, RF-010, que esto no cambia); en oscuro, cada escena usa sus tonos oscuros y cada color su variante oscura. Contraste, que precisa el «contraste comprobado frente al avatar» de A-05: lo que se pinta encima de cada color llega a 4,5 a 1 como texto y a 3 a 1 como anillo o marca, en claro y en oscuro; y, como ningún color sirve a la vez para manos claras y oscuras, para cada uno de los cuatro avatares al menos uno de los seis da 3 a 1 o más entre el tono de las manos (muestreado con el motor real) y el tono principal de la escena, en claro y en oscuro (enmendado el 2026-10-23, T39: pedía dos, y con las manos medidas las de tono medio de Valeria, Rosa y Mateo solo llegan a 3 a 1 frente a un tinte casi negro; Negro sirve a los cuatro en los dos temas; decidido por delegación de David, con su aprobación del 2026-10-24). Las dos tablas van en `docs/diseno.md` y las comprueba la prueba de contraste. La muestra «Fondo de la app» enseña los tonos de la escena del traductor. Un color guardado que ya no existe vuelve a «Fondo de la app». Descartadas las familias de categoría: se confundirían con ellas en el catálogo y ninguna es oscura. Decidido por delegación de David, con su aprobación del 2026-10-24. | 2026-10-22 |
| A-11 | ¿Cómo se llega a «Avatar» antes de la 005 y cómo convive la pantalla con el anfitrión único del avatar? (H-03) | Hasta la 005, el marcador de Ajustes gana una fila «Avatar», con el subtítulo «Apariencia, brillo y batería», encima de «Acerca de»; la 005 la conserva con el mismo nombre (su RF-009). La pantalla es un destino dentro de la sección Ajustes: la píldora sigue marcando Ajustes, Atrás vuelve a Ajustes y volver a la sección la reabre donde estaba (RF-014). El escenario ocupa una zona fija arriba, el 40 % del alto de la sección, con la escena del traductor; los controles se desplazan debajo y nunca pasan bajo él, y las notas van fuera de su rectángulo. Al entrar, el escenario crece desde la esquina en 250 ms, como hoy al volver de Ajustes a otra sección: se acepta. Decidido por delegación de David, con su aprobación del 2026-10-24. | 2026-10-22 |
| A-12 | La lista solo existe con el motor listo: ¿qué se ve mientras carga o si no está disponible? (H-04) | Mientras el motor no está listo, en lugar de la lista se lee «Los avatares aparecerán cuando el avatar esté listo»; los demás controles siguen habilitados y guardan, con la nota «Se aplicará cuando el avatar esté listo». Con el motor no disponible (plazo de 15 s o fallo al arrancar), la nota dice «El avatar no está disponible; los cambios se aplicarán cuando vuelva» y el escenario conserva «Reintentar». El plazo cuenta desde el arranque de la app: si ya venció al abrir la pantalla, la nota de no disponible sale en el acto. Las notas son texto visible y persistente, no regiones vivas, porque el escenario ya anuncia su estado. Si el motor pasa a listo sin lista (camino de `status`), la app pide `GetAvatars`. Historias de RF-011: HU-01 a HU-06. Decidido por delegación de David, con su aprobación del 2026-10-24. La nota de no disponible y el plazo los sustituye A-27. | 2026-10-22 |
| A-13 | ¿Cómo se detecta el avatar retirado, dónde sale el aviso y qué lo distingue de RF-010? (H-05) | Se detecta al arrancar: cuando la app ya leyó el valor guardado y el motor está listo con su lista (al pasar a listo o, si ya lo estaba, en el acto), si la lista no lo incluye; o por el `AVATAR_NOT_FOUND` del `SetAvatar` que la app pide al arrancar con el valor guardado, llegue antes o después de que la app vea listo. Los dos caminos llevan al mismo resultado una sola vez. La preferencia vuelve a «el predeterminado del motor» (sin avatar elegido) y el aviso usa el alias del predeterminado: «Tu avatar ya no está disponible; se usará %s». Sale una vez, en un anfitrión de avisos de la app encima del menú (y encima del teclado si está abierto), que TalkBack anuncia de forma educada, en la sección donde esté el usuario; si coincide con un aviso de la sección, el de la app queda encima mientras dura. Un `AVATAR_NOT_FOUND` tras elegir en la lista sigue RF-010: vuelve al anterior, registra el error, pide la lista otra vez y no muestra este aviso. Decidido por delegación de David, con su aprobación del 2026-10-24. La convivencia con un aviso de la sección la precisa A-33. | 2026-10-22 |
| A-14 | El motor no confirma esas órdenes y el error no trae el valor: ¿qué es «el valor anterior»? (H-06) | Para el brillo, la vida en reposo y las tasas, el sistema recuerda el último valor que envió sin rechazo, contando los pasos de la vista previa (el que no recibió `INVALID_VALUE` antes de enviar otro de la misma orden). Ante `INVALID_VALUE` de esa orden vuelve a guardar ese valor (o el de fábrica si no hay ninguno), lo envía una vez y registra un error no fatal con la orden, sin valores; si el motor rechaza también ese reenvío, guarda el de fábrica y no reintenta. Si el rechazo llega durante un arrastre, el control lo refleja al soltar. La velocidad sigue la 002 (RF-011 de su spec). El avatar sigue A-13 y A-18. Ningún rechazo muestra un mensaje. Historias de RF-010: HU-04, HU-05 y HU-06. Decidido por delegación de David, con su aprobación del 2026-10-24. Lo sustituye A-26: un rechazo deja el valor de fábrica. | 2026-10-22 |
| A-15 | ¿Cuándo se envía, se guarda y se registra durante el arrastre, y en qué pasos? (H-07) | Los dos deslizadores van en pasos del 10 %: brillo de 50 a 150 e intensidad de 0 a 100 (once valores cada uno). Durante el arrastre, con el motor listo, cada paso nuevo llega al motor como vista previa, como mucho una orden por paso y por la misma vía que los valores guardados, sin guardar; con el motor sin listo el deslizador solo se mueve en pantalla. Al soltar se guarda y se registra en la analítica, y el valor que ya mostró la vista previa no se vuelve a enviar. Si el gesto se abandona sin soltar (la pantalla deja de verse), el motor vuelve al valor guardado. Cada ajuste con TalkBack (deslizar arriba o abajo) o con las flechas de un teclado físico es un paso completo: guarda y registra, y el motor recibe una sola orden. El interruptor de la vida en reposo deshabilita el deslizador de intensidad y conserva su valor; desactivada se envía `enabled` falso con la intensidad guardada, y activada al 0 % es válida. Decidido por delegación de David, con su aprobación del 2026-10-24. La frase del gesto abandonado la precisa A-28. | 2026-10-22 |
| A-16 | Con el motor real la barra de estado queda oculta en toda la app y 001 A-11 lo dejó a la 004: ¿quién lo resuelve? (H-08) | La app sobrescribe en `app/src/unity/AndroidManifest.xml` el meta-dato `unity.requested-visible-insets` para pedir la barra de estado y la de navegación (el reproductor admite varios valores separados por una barra vertical), porque no depende de otro ciclo de exportación de Unity. Caso límite nuevo: con el motor real la barra de estado se ve igual que con el simulado. Decidido por delegación de David, con su aprobación del 2026-10-24. | 2026-10-22 |
| A-17 | ¿Cómo se miden RNF-001 y RNF-003 de forma reproducible? (H-09, H-10) | RNF-001 se mide con `screenrecord` a 60 fps y «Mostrar toques», desde el fotograma del toque o de la suelta hasta el primero con el cambio, en 10 intentos por ajuste. En Normal el p95 queda por debajo de 300 ms. En Ahorro el motor dibuja en reposo a 5 fps y un cambio que pasa por él puede esperar un fotograma: el encuadre y el brillo admiten un p95 por debajo de 500 ms (los 300 más 200); el fondo no pasa por el motor y se queda en 300 ms. Se anota el p95 de la escritura de preferencias medido en el moto g84. El cambio de fondo se comprueba además con una prueba de Compose. RNF-003 sigue A-08, con `unityDevDebug`, y lo concreta: tres tandas de 2 minutos por modo tras 30 s en reposo, mismo brillo de pantalla, modo avión y vida en reposo de fábrica; cuenta la mediana de utime más stime; `unityDevRelease` se mide como dato. Antes de construir la pantalla se hace una medición de exploración; si Ahorro no llega al 30 %, David decide entre bajar el reposo de Ahorro (3 o 2 fps) o el umbral. RF-008 se verifica por las órdenes enviadas. Caso límite nuevo: la tasa de reproducción puede quedar limitada por la frecuencia de la pantalla; Fluido no promete 90 fps efectivos. Decidido por delegación de David, con su aprobación del 2026-10-24. | 2026-10-22 |
| A-18 | Faltan casos de la puerta 1: el avatar actual, varias pulsaciones, cuándo se guarda la elección, valores corruptos, el arranque y la frase en curso (H-11, H-12) | Pulsar el avatar actual no envía nada; si mientras tanto otro está cambiando, lo vuelve a elegir y cancela ese cambio. Varias elecciones seguidas: el motor recibe la primera y, cuando la confirma, solo la última. La elección se guarda al pedirla y se marca actual al llegar `avatarChanged`; mientras, su fila dice «Cambiando…». Si el motor no contesta en un plazo (al menos tres veces el primer cambio más lento medido con el motor real), la elección vuelve al avatar anterior sin aviso; si la confirmación llega después, ese avatar queda elegido. Todo valor guardado ilegible, fuera de rango o fuera de paso vuelve al de fábrica sin aviso. Al arrancar con otro avatar guardado puede verse el predeterminado hasta que el motor aplica el guardado: se acepta. Cambiar de avatar no añade fotogramas negros (grabación en la certificación). Restablecer con el motor sin listo sigue RF-011. Mientras el motor reproduce o está en pausa, la lista muestra la nota persistente «Lo que el avatar está signando se detendrá al cambiarlo»; elegir no pide confirmación, y el traductor y el catálogo reciben `stopped` como con «Detener». Decidido por delegación de David, con su aprobación del 2026-10-24. Lo precisan A-29 (restablecer con el motor sin listo) y A-31 (el plazo al arrancar y la confirmación tardía). | 2026-10-22 |
| A-19 | Varios escenarios juntan dos comportamientos o no dicen qué no cambia (H-13, H-14) | Se parten RF-002 y RF-005, RF-008 y RF-012 pasan a escenarios con ejemplos, RF-010 añade «Y no aparece ningún aviso» y RF-004 comprueba el icono y la descripción del botón del traductor (textos en §4). Decidido por delegación de David, con su aprobación del 2026-10-24. | 2026-10-22 |
| A-20 | ¿Qué se registra, cuándo y con qué valor, y qué es la «propiedad de uso»? (H-15) | Cada cambio que hace el usuario (selección, suelta de un deslizador o paso de accesibilidad) registra `setting_changed` con `setting` (`avatar`, `framing`, `background`, `idle_motion`, `brightness` o `performance`) y `setting_value` como identificador estable: el id del avatar, el encuadre en el formato del motor, el id del color o `app`, `off` o el porcentaje, el porcentaje, y `normal`, `saver` o `smooth`. No se usa el nombre `value`, que Firebase trata como el valor numérico del evento. Restablecer registra `appearance_reset`. La aplicación al arrancar, los rechazos y el paso al predeterminado de RF-003 no registran nada. La propiedad de usuario `avatar_id` se fija con el avatar que muestra el motor (al pasar a listo y con cada `avatarChanged`) mientras el consentimiento está concedido. La 005 reutiliza `setting_changed` para el tema, con `setting` `theme` y `setting_value` `light`, `dark` o `system`. Decidido por delegación de David, con su aprobación del 2026-10-24. | 2026-10-22 |
| A-21 | RF-012 no dice si la vida en reposo vuelve activa, qué pasa con la velocidad ni qué dice el diálogo (H-16) | Restablecer vuelve al avatar predeterminado del motor, cuerpo, fondo de la app, vida en reposo activa al 100 %, brillo 100 % y modo Normal; la velocidad del traductor no cambia. El diálogo «¿Restablecer la apariencia?» tiene «Restablecer» y «Cancelar»; cancelar no toca nada. Se aplica por la vía de A-09, con `SetAvatar` solo si el avatar cambia, y detiene la frase en curso igual que RF-002. Decidido por delegación de David, con su aprobación del 2026-10-24. Lo precisa A-30. | 2026-10-22 |
| A-22 | «El escenario muestra a Mateo» y «se ve más claro» no se pueden comprobar con el simulado (H-17) | En el simulado, la superficie muestra el alias del avatar actual y el brillo aplicado y los anuncia; el estado del motor guarda el brillo, la vida en reposo y las tasas (el simulado al aplicarlos, el motor real desde `status`). Con el motor real, el efecto visible se certifica con capturas de los cuatro avatares. Se pide a Rimaq actualizar §6 de `api-android.md` (los cuatro avatares están en la escena exportada) y decir en §1 qué hacen `SetIdleMotion`, `SetFrameRates` y `SetBrightness` al rechazar un valor. Decidido por delegación de David, con su aprobación del 2026-10-24. La parte del motor real la sustituye A-32. | 2026-10-22 |
| A-23 | ¿Primer fotograma de qué? (H-18) | El primer fotograma del contenido tras el splash ya pinta la escena con el fondo guardado: la puerta de arranque, que ya retiene el splash, lee también el fondo y no muestra el contenido sin él. Decidido por delegación de David, con su aprobación del 2026-10-24. | 2026-10-22 |
| A-24 | La pantalla necesita componentes que no existen y no tiene boceto (H-19) | El deslizador, la fila con interruptor, la fila de opción con marcas, las muestras de color con nombre, el diálogo de confirmación y la fila de navegación entran en `:core:designsystem` con tokens, 48 dp, contraste en claro y en oscuro y sus pruebas, documentados en `docs/diseno.md`. El encuadre y los modos usan los chips de elección existentes. Sin boceto previo: David revisa las capturas en claro y en oscuro en la certificación (por delegación). Decidido por delegación de David, con su aprobación del 2026-10-24. | 2026-10-22 |
| A-25 | La trazabilidad está corta y la cabecera no coincide con las filas (H-20) | RF-009 cita HU-01 a HU-06; RF-010, HU-04 a HU-06; RF-011, HU-01 a HU-06. La cabecera de la spec dice qué filas siguen pendientes de David. Los comentarios de `UserPreferencesRepository` que citan «004, A-05» pasan a «spec 002, A-05» (cosmético, en la tarea que añade las preferencias). Decidido por delegación de David, con su aprobación del 2026-10-24. | 2026-10-22 |
| A-26 | Ningún motor actual rechaza los valores que la app envía, y volver «al valor anterior» obliga a llevar la cuenta de lo aceptado también con la vista previa, que puede dejar guardado un valor que el usuario no soltó: ¿a qué valor se vuelve si el motor rechaza el brillo, la vida en reposo o las tasas? (H-62, H-72) | Al valor de fábrica de ese ajuste: el sistema lo guarda, lo envía una vez y registra un error no fatal con la orden, sin valores; si el motor vuelve a rechazar esa orden sin que se haya enviado después otro valor, no reintenta. Si el rechazo llega durante un arrastre, el gesto sigue y al soltar se aplica la misma regla. Ningún rechazo muestra un mensaje. El avatar sigue A-13 y A-18, y la velocidad, la 002. Sustituye la regla del «último valor enviado sin rechazo» de A-14; el escenario de RF-010 pasa a distinguir el valor anterior del de fábrica. Decidido por delegación de David, con su aprobación del 2026-10-24. | 2026-10-22 |
| A-27 | Con una nota para el motor cargando y otra para el no disponible, la pantalla cuenta un plazo que no coincide con el del escenario: tras «Reintentar» diría «no disponible» bajo un escenario que vuelve a preparar el avatar (H-64, H-71, H-81) | Una sola nota mientras el motor no está listo, esté cargando o no disponible: «Se aplicará cuando el avatar esté listo», como dice RF-011. Distinguir la carga del fallo y ofrecer «Reintentar» es del escenario, justo encima. La pantalla no cuenta ningún plazo: abierta con el motor ya caído, muestra esa nota y el escenario, su error. Sustituye la nota de no disponible y el plazo de A-12. Decidido por delegación de David, con su aprobación del 2026-10-24. | 2026-10-22 |
| A-28 | Cuando la pantalla deja de verse a mitad de un arrastre, el sistema cancela el toque y el deslizador lo recibe como si se soltara: ¿se guarda o se deshace? (H-69) | Un gesto que el sistema interrumpe cuenta como soltar: se guarda y se registra el último paso mostrado. Solo si la pantalla se cierra con el gesto a medias sin que el sistema lo interrumpa, el motor vuelve al valor guardado. Precisa la frase del gesto abandonado de A-15. Decidido por delegación de David, con su aprobación del 2026-10-24. | 2026-10-22 |
| A-29 | Con el motor cargando, la orden con el avatar guardado ya espera en el motor y no se puede retirar: ¿qué pasa si el usuario restablece antes de que esté listo? (H-60) | Restablecer guarda los valores de fábrica como siempre (RF-011). Al pasar a listo, el motor aplica primero el avatar que estaba guardado y después el predeterminado, así que puede verse un instante el anterior: se acepta. Si ese avatar ya no existe, no se avisa, porque la preferencia ya no lo contiene. Precisa A-18. Decidido por delegación de David, con su aprobación del 2026-10-24. | 2026-10-22 |
| A-30 | A-21 dice que restablecer detiene la frase en curso, pero solo el cambio de avatar la detiene: ¿y si el avatar no cambia? (H-65) | Restablecer detiene la frase en curso solo si cambia el avatar, como RF-002; los demás ajustes se aplican sin detenerla, igual que al cambiarlos uno a uno. Precisa A-21. Decidido por delegación de David, con su aprobación del 2026-10-24. | 2026-10-22 |
| A-31 | El plazo del cambio de avatar no decía qué pasa con el avatar guardado al arrancar ni con una confirmación tardía si el usuario ya eligió otro (H-66, H-79) | Al arrancar, si el motor no contesta a tiempo la orden con el avatar guardado, la elección guardada no cambia y no hay aviso; si después contesta que no lo encuentra, se sigue RF-003 una sola vez. La confirmación tardía de una elección solo la deja elegida si el usuario no eligió otro avatar entretanto; si lo eligió, manda la última elección. Precisa A-18. Decidido por delegación de David, con su aprobación del 2026-10-24. | 2026-10-22 |
| A-32 | Con el motor real, el brillo, la vida en reposo y las tasas del estado del motor solo reflejarían una consulta que nadie pide, y nadie los lee (H-76) | Solo el motor simulado guarda en su estado el brillo, la vida en reposo y las tasas que aplica, para que su superficie los muestre; con el motor real, el efecto se certifica con capturas. Sustituye «el motor real desde `status`» de A-22. Decidido por delegación de David, con su aprobación del 2026-10-24. | 2026-10-22 |
| A-33 | Los avisos se apilan según el orden en que se abren sus ventanas: si el usuario entra en el catálogo con el aviso de la app a la vista, un aviso del catálogo quedaría encima (H-84) | Si el aviso de la app coincide con uno de la sección, los dos se anuncian y queda encima el que se abrió después en pantalla: el de la app si aparece con la sección ya abierta, y el de la sección si el usuario entra en ella mientras se ve el de la app. El de la app sale una vez por instalación. Sustituye «el de la app queda encima mientras dura» de A-13. Decidido por delegación de David, con su aprobación del 2026-10-24. | 2026-10-22 |

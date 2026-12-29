# Especificación 010: Primer arranque

> **Estado:** Aprobado
> **Creada:** 2026-10-18 · **Aprobada:** 2026-10-24, por David Bernardo · **Carpeta:** `specs/010-primer-arranque/`
> **Aclaraciones del plan (2026-10-24):** A-04 a A-17, decididas al planificar por delegación de David Bernardo, con su aprobación del 2026-10-24; RF-007 se redactó de nuevo porque la app no gira (A-11). A-20 a A-22, decididas por David Bernardo el 2026-10-24.

## 1. Contexto y objetivo

La primera vez que alguien abre Maki Simi debe entender en tres pantallas qué hace la app, saber que las señas están pendientes de validar y decidir de forma explícita si acepta la analítica (que, por la constitución, está apagada hasta que lo haga). Esta funcionalidad añade esa introducción, que se muestra una sola vez y se puede volver a ver desde Ajustes. Los permisos de micrófono no se piden aquí: se piden en contexto (006).

## 2. Actores

- **Usuario:** abre la app por primera vez.
- **Responsable del producto:** necesita el consentimiento explícito para medir el uso.

## 3. Historias de usuario

- **HU-01 (P1):** Como usuario nuevo, quiero entender en pocas pantallas qué hace la app, para empezar a usarla con confianza.
- **HU-02 (P1):** Como usuario nuevo, quiero decidir sobre la analítica con una explicación clara, para controlar mis datos desde el principio.
- **HU-03 (P2):** Como usuario nuevo, quiero saber que las señas son aproximaciones pendientes de validación, para usarlas con criterio.
- **HU-04 (P3):** Como usuario, quiero volver a ver la introducción desde Ajustes, para recordarla o enseñársela a alguien.

## 4. Requisitos funcionales

### RF-001: Mostrar la introducción una sola vez

- **Historia:** HU-01
- **Patrón EARS:** Evento
- **Requisito:** CUANDO la app arranca y la introducción no se ha completado nunca, el sistema DEBE mostrarla antes de la pantalla principal; CUANDO ya se completó, DEBE ir directo a la pantalla principal.

```gherkin
Escenario: RF-001 — segunda apertura
  Dado que el usuario completó la introducción
  Cuando abre la app
  Entonces ve la pantalla principal sin la introducción
```

### RF-002: Páginas de presentación

- **Historia:** HU-01
- **Patrón EARS:** Universal
- **Requisito:** El sistema DEBE presentar tres páginas deslizables: qué es Maki Simi (traduce español a LSP con un avatar), cómo se usa (escribe, dicta o fotografía y el avatar signa; toca una palabra para repetirla) y el aviso de validación de las señas, con indicador de página y botones «Siguiente» y «Saltar».

```gherkin
Escenario: RF-002 — recorrer la introducción
  Dado la primera apertura
  Cuando el usuario pulsa «Siguiente» dos veces
  Entonces ve la tercera página con el aviso de validación y el indicador en la posición 3 de 3
```

### RF-003: Decisión sobre la analítica

- **Historia:** HU-02
- **Patrón EARS:** Evento
- **Requisito:** CUANDO el usuario termina las páginas o pulsa «Saltar», el sistema DEBE mostrar la página de analítica con la explicación de qué se mide y qué no, y dos botones de igual peso, «Aceptar» y «Ahora no», y no DEBE poder saltarse esta página.

```gherkin
Escenario: RF-003 — aceptar la analítica
  Dado la página de analítica
  Cuando el usuario pulsa «Aceptar»
  Entonces el consentimiento queda concedido, la analítica se activa y se abre la pantalla principal
```

### RF-004: Rechazar la analítica

- **Historia:** HU-02
- **Patrón EARS:** Evento
- **Requisito:** CUANDO el usuario pulsa «Ahora no», el sistema DEBE guardar el consentimiento como denegado, mantener la analítica apagada y abrir la pantalla principal, indicando que puede cambiarlo en Ajustes.

```gherkin
Escenario: RF-004 — ahora no
  Dado la página de analítica
  Cuando el usuario pulsa «Ahora no»
  Entonces el consentimiento queda denegado, no se envía nada y se abre la pantalla principal
```

### RF-005: Nada se mide antes de decidir

- **Historia:** HU-02
- **Patrón EARS:** Estado
- **Requisito:** MIENTRAS el usuario no haya decidido, el sistema DEBE mantener la analítica apagada, incluso durante la introducción.

```gherkin
Escenario: RF-005 — introducción sin eventos
  Dado la primera apertura
  Cuando el usuario recorre las tres páginas
  Entonces no se envía ningún evento de analítica
```

### RF-006: Volver a ver la introducción

- **Historia:** HU-04
- **Patrón EARS:** Evento
- **Requisito:** CUANDO el usuario pulsa «Ver introducción» en Ajustes, el sistema DEBE mostrar las tres páginas sin la página de analítica y volver a Ajustes al terminar.

```gherkin
Escenario: RF-006 — desde ajustes
  Dado que el usuario está en Ajustes
  Cuando pulsa «Ver introducción» y la recorre
  Entonces vuelve a Ajustes sin que se le pregunte por la analítica
```

### RF-007: Interrupciones

- **Historia:** HU-01
- **Patrón EARS:** Evento
- **Requisito:** CUANDO la Activity se recrea sin que muera el proceso (la app no gira, constitución §2; una recreación es rara pero posible), el sistema DEBE conservar la página actual; SI el proceso muere antes de completar la introducción, ENTONCES DEBE volver a mostrarla desde el principio en el siguiente arranque (A-11).

```gherkin
Escenario: RF-007 — proceso terminado en la página 2
  Dado que el usuario estaba en la página 2 y el sistema cerró la app
  Cuando la vuelve a abrir
  Entonces ve la introducción desde la página 1
```

### RF-008: Accesible y breve

- **Historia:** HU-01
- **Patrón EARS:** Universal
- **Requisito:** El sistema DEBE permitir completar la introducción en menos de 30 segundos sin leer textos de más de 60 palabras por página, con imágenes decorativas marcadas como tales y botones con nombre.

```gherkin
Escenario: RF-008 — textos cortos
  Dado las tres páginas y la de analítica
  Cuando se cuentan sus palabras
  Entonces ninguna supera las 60
```

## 5. Requisitos no funcionales

- **RNF-001 (Accesibilidad):** las páginas se recorren con gestos y con los botones; el indicador de página se anuncia («Página 2 de 3»); fuente al 200 % sin recortes.
- **RNF-002 (Privacidad):** la decisión de analítica es explícita (sin valor preseleccionado) y revocable en Ajustes.
- **RNF-003 (Rendimiento):** la introducción no retrasa la carga del motor: el avatar empieza a cargar en paralelo.

## 6. Casos límite

- La bandera de voz o imagen está apagada: la página «cómo se usa» omite esa vía de entrada.
- Actualización desde una versión sin introducción: no se muestra (se considera completada si la app ya tenía preferencias guardadas).
- Pulsar atrás en la primera página: cierra la app (no hay pantalla previa).
- Pulsar atrás en la página de analítica: vuelve a la página 3 sin decidir.
- Modo oscuro: las ilustraciones tienen versión para ambos temas.

## 7. Fuera de alcance

- Inicio de sesión o creación de cuenta.
- Tutorial interactivo dentro del traductor.
- Elección de avatar durante la introducción (se hace en 004).
- Petición de permisos (se piden en contexto).
- Encuesta o preguntas al usuario.

## 8. Aclaraciones

| ID | Pregunta | Decisión | Fecha |
|----|----------|----------|-------|
| A-01 | ¿Se puede saltar la decisión de analítica? | No: «Saltar» lleva a la página de analítica, que exige «Aceptar» o «Ahora no». | 2026-10-18 |
| A-02 | ¿Elegir avatar en la introducción? | No; se mantiene corta. | 2026-10-18 |
| A-03 | ¿Cuántas páginas? | Tres de presentación más la de analítica. | 2026-10-18 |
| A-04 | ¿Dónde vive la introducción? | En `:feature:launch` (la puerta de entrada), como una pantalla más: la puerta ya decide qué se compone primero y ya aplica el consentimiento. Sin módulo nuevo. Decidido por delegación de David, con su aprobación del 2026-10-24 (plan D-01). | 2026-10-24 |
| A-05 | ¿Cómo se reconoce a un usuario anterior a la 010 y qué pasa con una copia de seguridad restaurada? | La preferencia `onboarding_completed` manda si existe. Si no existe, la introducción se considera completada («heredada») cuando el archivo de preferencias tiene alguna clave que solo escribe una acción del usuario (tema, consentimiento, velocidad, encuadre, cabecera, avatar, fondo, «Traducir al terminar de dictar»); las que la vía del motor puede escribir sola al arrancar (brillo, vida en reposo, modo) no cuentan. La puerta la marca entonces como completada una sola vez. Una copia de seguridad restaurada trae esas claves y la marca, así que es el mismo usuario y no ve la introducción; el consentimiento restaurado manda, como ya aceptó la 005. A un usuario heredado con el consentimiento desconocido no se le pregunta (caso límite): puede activarlo en «Privacidad». Decidido por delegación de David, con su aprobación del 2026-10-24 (plan D-02). | 2026-10-24 |
| A-06 | ¿Dónde está «Ver introducción» en Ajustes? | Es la primera fila de «Más» en la pantalla «Acerca de», que es una pantalla de la sección Ajustes (005 A-04, que se enmienda en el commit del código). Sin tarjeta nueva en Ajustes: el boceto de cuatro tarjetas aprobado en la 012 no cambia. Decidido por delegación de David, con su aprobación del 2026-10-24 (plan D-06). | 2026-10-24 |
| A-07 | ¿Qué vías nombra la página «cómo se usa» y qué pasa si la 007 no está hecha? | El título tiene cuatro variantes: «Escribe», «Escribe o dicta», «Escribe o fotografía» y «Escribe, dicta o fotografía». La voz se nombra con la misma regla con que se ofrece «Dictar» (bandera `feature_voice_input` y servicio de reconocimiento, 006 D-13); la imagen, con la bandera `feature_image_input`. La hoja de ruta implementa la 007 antes que la 010; la primera tarea lo comprueba y se para si no está. Decidido por delegación de David, con su aprobación del 2026-10-24 (plan D-08). | 2026-10-24 |
| A-08 | ¿Qué hace Atrás en cada página y en el repaso? | En las páginas 2 y 3 vuelve a la anterior; en la de analítica vuelve a la 3 sin decidir; en la página 1 no se intercepta: en el primer arranque cierra la app y en el repaso vuelve a «Acerca de». Si el proceso muere durante el repaso, al volver se ve el repaso desde la página 1 dentro de Ajustes; se acepta. Decidido por delegación de David, con su aprobación del 2026-10-24 (plan D-05). | 2026-10-24 |
| A-09 | ¿Qué pasa si no se puede guardar? | Si el consentimiento no se guarda, la pantalla se queda en la página de analítica y avisa «No se pudo guardar tu elección. Inténtalo de nuevo». Si el consentimiento se guardó y la marca de la introducción no, se entra igual (la introducción puede volver a salir en el siguiente arranque) y el fallo se registra. Decidido por delegación de David, con su aprobación del 2026-10-24 (plan D-09). | 2026-10-24 |
| A-10 | ¿Qué texto lleva la página de analítica y cómo se indica que se puede cambiar en Ajustes? | Un texto propio de menos de 60 palabras, coherente con la explicación de «Privacidad» y con la política: qué se envía (qué funciones usas, con un identificador aleatorio de la instalación), qué no (nunca lo que escribes, dictas o fotografías), que los informes de fallos se envían siempre y sin tu texto, y que se puede cambiar cuando se quiera en Ajustes › Privacidad. Esa última frase es la indicación de RF-004: no hay aviso después de «Ahora no» ni enlace a la política desde la introducción. Decidido por delegación de David, con su aprobación del 2026-10-24 (plan D-08). La lista de funciones entró después (A-20). | 2026-10-24 |
| A-11 | RF-007 hablaba de rotación en una app solo vertical. | Se redacta como recreación de la Activity sin muerte del proceso. La página actual vive en el ViewModel, no en `SavedStateHandle`, para que una recreación la conserve y la muerte del proceso empiece de cero. Decidido por delegación de David, con su aprobación del 2026-10-24 (plan D-04). | 2026-10-24 |
| A-12 | ¿Cómo son las ilustraciones y su versión oscura? | Tres dibujos vectoriales con los papeles del tema, en `:core:designsystem` (`MakiIllustration`), decorativos (sin descripción); sin mapas de bits ni drawables por tema. Con la letra grande el texto se desplaza y la ilustración mantiene su tamaño. Decidido por delegación de David, con su aprobación del 2026-10-24 (plan D-07). | 2026-10-24 |
| A-13 | ¿Se ve la píldora del menú durante la introducción o el repaso? | No: la introducción ocupa toda la pantalla en los dos casos. La insignia de entorno sigue visible fuera de producción. El escenario del avatar sigue compuesto debajo en su hueco mínimo, cargando (RNF-003). Decidido por delegación de David, con su aprobación del 2026-10-24 (plan D-03). | 2026-10-24 |
| A-14 | ¿Cómo se prueba un primer arranque en el teléfono? | Con `adb shell pm clear com.makisimi.app.dev`, que entra en AGENTS.md. Las pruebas instrumentadas existentes dan la introducción por completada antes de lanzar la Activity, y las de la introducción usan preferencias falsas para no escribir en el teléfono. Decidido por delegación de David, con su aprobación del 2026-10-24 (plan D-10). | 2026-10-24 |
| A-15 | ¿Cambia la política de privacidad? | Su apartado 9 («Lo que se guarda en el teléfono») nombra que también se guarda si ya viste la introducción, con fecha nueva. Nada más cambia: la introducción no registra ni envía nada. Decidido por delegación de David, con su aprobación del 2026-10-24. | 2026-10-24 |
| A-16 | ¿Se registra `app_opened` cuando el usuario acepta en la introducción? | No en esa sesión: la app arrancó con la analítica apagada y la apertura solo se registra si estaba activa al arrancar (001, su requisito 20; 005 A-10). Se registra desde el siguiente arranque. Decidido por delegación de David, con su aprobación del 2026-10-24. | 2026-10-24 |
| A-17 | ¿Qué hace «Siguiente» en la tercera página del repaso y qué cuenta como página para RF-008? | En el repaso el botón dice «Listo» y vuelve a «Acerca de», y «Saltar» hace lo mismo. Para las 60 palabras se cuentan el título y el texto de cada página (la página 2 con cada variante de su título), no las etiquetas de los botones; lo comprueba una prueba JVM que lee los recursos. Decidido por delegación de David, con su aprobación del 2026-10-24 (plan D-05, D-08). | 2026-10-24 |
| A-18 | Con TalkBack en el moto g84, en las páginas de la introducción TalkBack dice «1 de 4 elementos» y no «Página 1 de 3», el anuncio del indicador que pide plan §9 (RF-008). Cuenta las páginas del carrusel, incluida la de la analítica. ¿Qué debe oír? | Sin decidir. Lo que se ve: TalkBack anuncia el recuento del carrusel (4 páginas, con la de la analítica), no el del indicador (3). `OnboardingTest` «elIndicadorAnunciaLaPagina» comprueba el nodo de `MakiAnnouncer`, no lo que dice TalkBack. Salidas posibles: quitar al carrusel su información de colección para que solo se oiga el indicador, o contar 4 páginas en el indicador. Comprobado en el moto g84; pendiente de revisión de David. Decidido por David Bernardo el 2026-10-24: quitar el recuento del carrusel (A-21). | 2026-10-24 |
| A-19 | La página 3 («Señas pendientes de validar») y la 4 («¿Compartir estadísticas de uso?») usan la misma ilustración, la mano con la interrogación (capturas de la T30). ¿Vale así? | Sin decidir. Si la página de la analítica necesita su propio dibujo, se añade uno a `MakiIllustration` en `:core:designsystem`. Comprobado en el moto g84; pendiente de revisión de David. Decidido por David Bernardo el 2026-10-24: la página 4 gana su propio dibujo (A-22). | 2026-10-24 |
| A-20 | ¿La página de analítica dice qué funciones se envían? (A-10; 008 A-14) | Sí, con la misma lista que Ajustes › Privacidad (005 A-25): «Si aceptas, enviamos qué funciones usas (traducciones, señas reproducidas, búsquedas, dictados, fotos reconocidas, frases del historial, favoritos, respuestas de la práctica y ajustes) con un identificador aleatorio de esta instalación, nunca lo que escribes, dictas o fotografías. Los informes de fallos se envían siempre, sin tu texto. Puedes cambiarlo cuando quieras en Ajustes › Privacidad.» Con el título son 59 palabras (RF-008, `OnboardingWordCountTest`) y la última frase sigue siendo la indicación de RF-004. Decidido por David Bernardo el 2026-10-24. | 2026-10-24 |
| A-21 | ¿Qué oye TalkBack en las páginas de la introducción? (A-18) | Solo el indicador da la posición, «Página n de 3». El carrusel no se anuncia como lista: sin información de colección, TalkBack ya no dice «En un carrusel horizontal» ni «1 de 4 elementos». La página de la analítica no lleva número y se anuncia por su título. Las páginas se siguen pasando con gestos, con las acciones del lector y con los botones (RNF-001). Decidido por David Bernardo el 2026-10-24 (plan D-05). | 2026-10-24 |
| A-22 | ¿Qué ilustración lleva la página de la analítica? (A-19) | La suya: una gráfica de barras con un escudo, «datos de uso, protegidos», con el estilo y los papeles del tema de las otras tres y su versión oscura (`MakiIllustrationKind.Analytics`, A-12). La página 3 conserva la mano con la interrogación. Decidido por David Bernardo el 2026-10-24 (plan D-07). | 2026-10-24 |

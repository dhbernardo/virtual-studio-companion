# Especificación 005: Ajustes y acerca de

> **Estado:** Aprobado
> **Aprobada:** 2026-10-22, por delegación de David, con A-02 reescrita y las aclaraciones A-04 a A-18 (con su aprobación del 2026-10-24; A-02 y A-17 esperaban además sus valores, y A-15, la edad del público). Tras la segunda ronda de la puerta 2 del plan, el mismo día y por la misma delegación, A-19 a A-21, también con su aprobación del 2026-10-24; el 2026-10-23, por la misma delegación, A-22, con su aprobación del 2026-10-24. El 2026-10-24 David Bernardo dio el correo de contacto (A-23) y la edad del público (A-24)
> **Creada:** 2026-10-18 · **Carpeta:** `specs/005-ajustes-y-acerca-de/`

## 1. Contexto y objetivo

Tras 001 la app lee el tema y el consentimiento de analítica guardados, pero no hay dónde cambiarlos. La tienda exige una política de privacidad accesible desde la app y, además, el usuario debe poder saber quién la hace y cómo contactar. Esta funcionalidad sustituye el marcador de Ajustes de la 012 por la sección completa: el tema, la analítica, la entrada a la pantalla Avatar (004) y la tarjeta «Acerca de». Esa tarjeta abre una pantalla con las versiones de la app y del catálogo, el aviso de validación de las señas, los créditos, la política de privacidad (que se lee dentro de la app), el contacto, valorar y compartir la app, y las licencias de terceros.

## 2. Actores

- **Usuario:** quiere adaptar la app y saber quién la hace y qué hace con sus datos.
- **Responsable del producto:** publica la política de privacidad y recibe los mensajes de contacto.

## 3. Historias de usuario

- **HU-01 (P1):** Como usuario, quiero elegir tema claro, oscuro o el del sistema, para leer cómodo.
- **HU-02 (P1):** Como usuario, quiero activar o desactivar la analítica y entender qué se mide, para decidir sobre mis datos.
- **HU-03 (P1):** Como usuario, quiero ver la versión de la app y del catálogo y el aviso sobre la validación de las señas, para saber qué estoy usando.
- **HU-04 (P2):** Como usuario, quiero leer la política de privacidad, también sin conexión, para confiar en la app.
- **HU-05 (P2):** Como usuario, quiero enviar una sugerencia o reportar un problema, para que la app mejore.
- **HU-06 (P3):** Como usuario, quiero valorar la app y compartirla, para recomendarla.
- **HU-07 (P3):** Como usuario, quiero ver las licencias de terceros, para conocer los créditos.
- **HU-08 (P1):** Como usuario, quiero llegar desde Ajustes a la apariencia del avatar, para cambiarla donde están los demás ajustes.

## 4. Requisitos funcionales

### RF-001: Tema

- **Historia:** HU-01
- **Patrón EARS:** Evento
- **Requisito:** CUANDO el usuario elige «Sistema», «Claro» u «Oscuro» y la elección es distinta del tema guardado, el sistema DEBE guardarla y aplicarla en toda la app, también en los iconos de las barras del sistema, en menos de 1 s y sin reiniciar (A-12).

```gherkin
Escenario: RF-001 — pasar a oscuro sin reiniciar
  Dado que el tema es «Sistema» y el teléfono está en claro
  Cuando el usuario elige «Oscuro»
  Entonces en menos de 1 s Ajustes y las demás secciones se muestran en oscuro, sin reiniciar la app
  Y «Oscuro» queda marcado

Escenario: RF-001 — sigue oscuro al reabrir
  Dado que el usuario eligió «Oscuro» con el teléfono en claro
  Cuando cierra la app y la vuelve a abrir
  Entonces la app se muestra en oscuro desde la primera pantalla

Escenario: RF-001 — barras del sistema legibles
  Dado que el teléfono está en claro
  Cuando el usuario elige «Oscuro»
  Entonces los iconos de la barra de estado y de la barra de navegación son claros
```

### RF-002: Consentimiento de analítica

- **Historia:** HU-02
- **Patrón EARS:** Evento
- **Requisito:** CUANDO el usuario activa o desactiva «Compartir estadísticas de uso», el sistema DEBE guardar el consentimiento como concedido o denegado y aplicarlo según 001 RF-021 (A-07).

```gherkin
Escenario: RF-002 — desactivar la analítica
  Dado que el consentimiento está concedido
  Cuando el usuario desactiva «Compartir estadísticas de uso»
  Entonces el consentimiento guardado es denegado y el control queda desactivado
  Y el servicio de analítica recibe la orden de apagar la recogida y de borrar los datos de analítica del teléfono

Escenario: RF-002 — consentimiento desconocido
  Dado que nadie ha preguntado por el consentimiento
  Cuando el usuario abre Ajustes
  Entonces «Compartir estadísticas de uso» se ve desactivado

Escenario: RF-002 — activar la analítica
  Dado que nadie ha preguntado por el consentimiento
  Cuando el usuario activa «Compartir estadísticas de uso»
  Entonces el consentimiento guardado es concedido y el control queda activado
  Y el servicio de analítica recibe la orden de encender la recogida
```

### RF-003: Explicación de la medición

- **Historia:** HU-02
- **Patrón EARS:** Universal
- **Requisito:** El sistema DEBE mostrar en la tarjeta «Privacidad» el control «Compartir estadísticas de uso», con su texto de apoyo «Nunca el texto que traduces», la explicación de A-15 y el enlace «Política de privacidad», que abre la política dentro de la app (RF-005).

```gherkin
Escenario: RF-003 — leer qué se mide
  Dado que el usuario abre Ajustes
  Cuando mira la tarjeta «Privacidad»
  Entonces lee «Compartir estadísticas de uso», «Nunca el texto que traduces» y la explicación que empieza «Si lo activas, Maki Simi envía a Google Analytics qué funciones usas»
  Y ve el enlace «Política de privacidad»

Escenario: RF-003 — abrir la política desde Privacidad
  Dado que el usuario está en Ajustes
  Cuando pulsa «Política de privacidad»
  Entonces se abre la política dentro de la app y la píldora sigue marcando Ajustes
```

### RF-004: Acerca de

- **Historia:** HU-03
- **Patrón EARS:** Universal
- **Requisito:** El sistema DEBE mostrar en la pantalla «Acerca de» «Maki Simi <versión> (<código>)», «Catálogo de señas <versión>» con la versión del catálogo guardado en el teléfono (la que muestran las listas del catálogo, 003 RF-009), el aviso «Las señas son aproximaciones pendientes de validar con hablantes de LSP» y los créditos de A-17 (A-11).

```gherkin
Escenario: RF-004 — ver acerca de
  Dado la app 1.0.0 (1) con el catálogo guardado dbc15dc9 y el motor sin arrancar
  Cuando el usuario abre «Acerca de»
  Entonces ve «Maki Simi 1.0.0 (1)», «Catálogo de señas dbc15dc9», «Las señas son aproximaciones pendientes de validar con hablantes de LSP» y los créditos

Escenario: RF-004 — el catálogo cambia con la pantalla abierta
  Dado que el usuario está en «Acerca de» con el catálogo dbc15dc9
  Cuando el motor sincroniza el catálogo e41a07b2
  Entonces la pantalla pasa a «Catálogo de señas e41a07b2» sin salir de ella
```

### RF-005: Política de privacidad

- **Historia:** HU-04
- **Patrón EARS:** Evento
- **Requisito:** CUANDO el usuario pulsa «Política de privacidad», el sistema DEBE mostrar dentro de la app el texto de la política con su fecha de versión y la acción «Ver la versión publicada», que pide al sistema abrir la dirección publicada del entorno (A-02, A-05).

```gherkin
Escenario: RF-005 — leer la política sin conexión
  Dado que el teléfono está en modo avión
  Cuando el usuario pulsa «Política de privacidad»
  Entonces lee el título «Política de privacidad», «Versión del» seguido de la fecha de la copia y el primer apartado

Escenario: RF-005 — ver la versión publicada
  Dado la variante de dev
  Cuando el usuario pulsa «Ver la versión publicada» al final de la política
  Entonces la app pide al sistema abrir https://example.com/maki-simi/privacidad
```

### RF-006: Contacto

- **Historia:** HU-05
- **Patrón EARS:** Evento
- **Requisito:** CUANDO el usuario pulsa «Enviar sugerencia o reportar un problema», el sistema DEBE pedir al sistema redactar un correo al destinatario de contacto del entorno (A-02) con el asunto de A-16 y el cuerpo vacío, sin ningún otro dato.

```gherkin
Escenario esquema: RF-006 — enviar sugerencia
  Dado la app 1.0.0 (1) en la variante <variante> en un moto g84
  Cuando el usuario pulsa «Enviar sugerencia o reportar un problema»
  Entonces la app pide redactar un correo a <destinatario> con el asunto «<asunto>» y el cuerpo vacío

  Ejemplos:
    | variante                  | destinatario                  | asunto                                                  |
    | prod con el motor real    | el correo de contacto de prod | Maki Simi 1.0.0 (1) · motorola moto g84 5G              |
    | dev con el motor simulado | makisimi.app@gmail.com        | Maki Simi 1.0.0 (1) · motorola moto g84 5G · dev · mock |
```

### RF-007: Valorar

- **Historia:** HU-06
- **Patrón EARS:** Evento
- **Requisito:** CUANDO el usuario pulsa «Valorar», el sistema DEBE pedir al sistema abrir la ficha de la app en la tienda, con el identificador de producción en todas las variantes (A-14).

```gherkin
Escenario: RF-007 — valorar la app
  Dado que el teléfono tiene tienda de aplicaciones
  Cuando el usuario pulsa «Valorar» en «Acerca de»
  Entonces la app pide al sistema abrir market://details?id=com.makisimi.app
```

### RF-008: Licencias de terceros

- **Historia:** HU-07
- **Patrón EARS:** Evento
- **Requisito:** CUANDO el usuario abre «Licencias», el sistema DEBE listar los componentes de terceros de A-13, A-21 y A-22 con su nombre, su autor y su licencia y, al pulsar uno cuya licencia exige acompañar su texto, mostrar ese texto completo dentro de la app.

```gherkin
Escenario: RF-008 — la lista
  Dado que el usuario abre «Licencias»
  Cuando la pantalla se muestra
  Entonces ve cada componente de A-13 con su autor y su licencia, entre ellos «Nunito», de The Nunito Project Authors, con «SIL Open Font License 1.1»

Escenario: RF-008 — ver una licencia
  Dado que el usuario está en «Licencias» con el teléfono en modo avión
  Cuando pulsa «Nunito»
  Entonces lee el aviso «Copyright 2014 The Nunito Project Authors» y el texto completo de la SIL Open Font License 1.1
```

### RF-009: Acceso a la apariencia del avatar

- **Historia:** HU-08
- **Patrón EARS:** Universal
- **Requisito:** El sistema DEBE mostrar en Ajustes la tarjeta «Avatar» con la fila «Avatar», con el subtítulo «Apariencia, brillo y batería», que abre la pantalla Avatar de la 004 (004 RF-014).

```gherkin
Escenario: RF-009 — entrar a Avatar
  Dado que el usuario está en Ajustes
  Cuando pulsa «Avatar»
  Entonces se abre la pantalla Avatar y la píldora sigue marcando Ajustes
```

### RF-010: Medición del tema

- **Historia:** HU-01
- **Patrón EARS:** Evento
- **Requisito:** CUANDO una elección del usuario cambia el tema guardado, el sistema DEBE registrar `setting_changed` con `setting` «theme» y `setting_value` «system», «light» o «dark» según la opción elegida (A-09).

```gherkin
Escenario esquema: RF-010 — evento de tema
  Dado que la analítica está activa y el tema guardado no es «<opción>»
  Cuando el usuario elige «<opción>»
  Entonces se registra `setting_changed` con `setting` «theme» y `setting_value` «<valor>»

  Ejemplos:
    | opción  | valor  |
    | Sistema | system |
    | Claro   | light  |
    | Oscuro  | dark   |

Escenario: RF-010 — la opción ya marcada
  Dado que la analítica está activa y el tema guardado es «Oscuro»
  Cuando el usuario pulsa «Oscuro»
  Entonces no se guarda nada y no se registra ningún evento
```

### RF-011: Compartir

- **Historia:** HU-06
- **Patrón EARS:** Evento
- **Requisito:** CUANDO el usuario pulsa «Compartir», el sistema DEBE entregar al selector del sistema el texto «Maki Simi: traduce a Lengua de Señas Peruana con un avatar» y, en la línea siguiente, el enlace web de la ficha con el identificador de producción (A-14).

```gherkin
Escenario: RF-011 — compartir la app
  Dado que el usuario está en «Acerca de»
  Cuando pulsa «Compartir»
  Entonces la app entrega al selector del sistema «Maki Simi: traduce a Lengua de Señas Peruana con un avatar» y, en la línea siguiente, https://play.google.com/store/apps/details?id=com.makisimi.app
```

### RF-012: Cambiar el consentimiento no genera eventos

- **Historia:** HU-02
- **Patrón EARS:** Evento
- **Requisito:** CUANDO el usuario cambia el consentimiento, el sistema no DEBE registrar ningún evento de la app por ese cambio: ni `setting_changed`, ni uno propio del consentimiento, ni `app_opened` (A-10).

```gherkin
Escenario: RF-012 — conceder con la app abierta
  Dado que el consentimiento es desconocido y la app está abierta
  Cuando el usuario activa «Compartir estadísticas de uso»
  Entonces la app no registra `setting_changed`, `app_opened` ni ningún otro evento propio

Escenario: RF-012 — retirar
  Dado que el consentimiento está concedido
  Cuando el usuario desactiva «Compartir estadísticas de uso»
  Entonces no se registra ningún evento
```

### RF-013: Tema que no se puede guardar

- **Historia:** HU-01
- **Patrón EARS:** No deseado
- **Requisito:** SI no se puede guardar el tema elegido, ENTONCES el sistema DEBE dejar el tema y la opción marcada como estaban, no registrar el evento y avisar «No se pudo guardar el cambio. Inténtalo de nuevo.» (A-08).

```gherkin
Escenario: RF-013 — el almacenamiento falla al elegir el tema
  Dado que el tema guardado es «Sistema» y el teléfono no puede escribir las preferencias
  Cuando el usuario elige «Oscuro»
  Entonces la app sigue con el tema de antes y «Sistema» marcado
  Y no se registra ningún evento
  Y aparece «No se pudo guardar el cambio. Inténtalo de nuevo.»
```

### RF-014: Consentimiento que no se puede guardar

- **Historia:** HU-02
- **Patrón EARS:** No deseado
- **Requisito:** SI no se puede guardar el cambio de «Compartir estadísticas de uso», ENTONCES el sistema DEBE mostrar el control con el valor que sigue guardado, mantener la recogida según ese valor y avisar «No se pudo guardar el cambio. Inténtalo de nuevo.» (A-08).

```gherkin
Escenario: RF-014 — el almacenamiento falla al desactivar
  Dado que el consentimiento está concedido y el teléfono no puede escribir las preferencias
  Cuando el usuario desactiva «Compartir estadísticas de uso»
  Entonces el control sigue activado y la recogida sigue encendida
  Y aparece «No se pudo guardar el cambio. Inténtalo de nuevo.»
```

### RF-015: Catálogo no disponible

- **Historia:** HU-03
- **Patrón EARS:** No deseado
- **Requisito:** SI aún no hay catálogo guardado o no se puede leer, ENTONCES el sistema DEBE mostrar «Catálogo de señas: no disponible» en «Acerca de» y «Catálogo no disponible» en su tarjeta de Ajustes, y cambiarlo por la versión en cuanto exista (A-11).

```gherkin
Escenario: RF-015 — antes de guardar el catálogo
  Dado que el catálogo aún no se ha guardado en el teléfono
  Cuando el usuario abre «Acerca de»
  Entonces ve «Catálogo de señas: no disponible»
  Y en cuanto se guarda el catálogo dbc15dc9 ve «Catálogo de señas dbc15dc9» sin salir
```

### RF-016: Sin navegador para la versión publicada

- **Historia:** HU-04
- **Patrón EARS:** No deseado
- **Requisito:** SI ninguna app abre la dirección publicada de la política, ENTONCES el sistema DEBE mostrar la dirección con las acciones «Copiar» y «Cerrar» (A-14).

```gherkin
Escenario: RF-016 — sin navegador
  Dado la variante de dev en un teléfono sin navegador
  Cuando el usuario pulsa «Ver la versión publicada»
  Entonces ve https://example.com/maki-simi/privacidad con «Copiar» y «Cerrar»
  Y al pulsar «Copiar» la dirección queda en el portapapeles
```

### RF-017: Sin app de correo

- **Historia:** HU-05
- **Patrón EARS:** No deseado
- **Requisito:** SI ninguna app puede redactar el correo de contacto, ENTONCES el sistema DEBE mostrar la dirección de contacto con las acciones «Copiar» y «Cerrar» (A-14, A-16).

```gherkin
Escenario: RF-017 — sin app de correo
  Dado la variante de dev en un teléfono sin app de correo
  Cuando el usuario pulsa «Enviar sugerencia o reportar un problema»
  Entonces ve makisimi.app@gmail.com con «Copiar» y «Cerrar»
  Y al pulsar «Copiar» la dirección queda en el portapapeles
```

### RF-018: Sin tienda

- **Historia:** HU-06
- **Patrón EARS:** No deseado
- **Requisito:** SI ninguna app abre la ficha en la tienda, ENTONCES el sistema DEBE pedir al sistema abrir el enlace web de la ficha (A-14).

```gherkin
Escenario: RF-018 — sin tienda
  Dado que el teléfono no tiene tienda de aplicaciones
  Cuando el usuario pulsa «Valorar»
  Entonces la app pide al sistema abrir https://play.google.com/store/apps/details?id=com.makisimi.app
```

### RF-019: Ajustes

- **Historia:** HU-01, HU-02, HU-03, HU-08
- **Patrón EARS:** Universal
- **Requisito:** El sistema DEBE mostrar en Ajustes el título «Ajustes» y, en este orden: la tarjeta «Apariencia» con el tema (Claro, Oscuro y Sistema); la tarjeta «Avatar» de RF-009; la tarjeta «Voz» de la spec 006, cuando la entrada por voz está disponible; la tarjeta «Privacidad» de RF-002 y RF-003; y la tarjeta «Acerca de», que muestra el logo, «Maki Simi <versión> (<código>)» y «Catálogo <versión> · señas pendientes de validar con hablantes de LSP» y abre la pantalla «Acerca de» (A-04).

```gherkin
Escenario: RF-019 — abrir Ajustes
  Dado la app 1.0.0 (1) con el catálogo guardado dbc15dc9 y la entrada por voz disponible
  Cuando el usuario toca Ajustes en la píldora
  Entonces ve «Ajustes» y, en este orden, «Apariencia», «Avatar», «Voz», «Privacidad» y la tarjeta «Acerca de» con «Maki Simi 1.0.0 (1)» y «Catálogo dbc15dc9 · señas pendientes de validar con hablantes de LSP»

Escenario: RF-019 — abrir Acerca de
  Dado que el usuario está en Ajustes
  Cuando pulsa la tarjeta «Acerca de»
  Entonces se abre la pantalla «Acerca de»
```

### RF-020: Pantallas dentro de Ajustes

- **Historia:** HU-03, HU-04, HU-07
- **Patrón EARS:** Evento
- **Requisito:** CUANDO el usuario abre «Acerca de», «Licencias», el texto de una licencia o la política, el sistema DEBE mostrarlos dentro de la sección Ajustes, como Avatar: la píldora sigue marcando Ajustes, Atrás vuelve a la pantalla anterior y volver a la sección reabre la última pantalla abierta (A-04).

```gherkin
Escenario: RF-020 — volver a Licencias
  Dado que el usuario abrió «Licencias» desde «Acerca de»
  Cuando toca Traductor en la píldora y después Ajustes
  Entonces ve «Licencias» con la píldora en Ajustes
  Y Atrás lleva a «Acerca de» y otra vez Atrás a Ajustes
```

### RF-021: Sin ninguna app para la ficha

- **Historia:** HU-06
- **Patrón EARS:** No deseado
- **Requisito:** SI al valorar no se puede abrir la ficha ni en la tienda ni en el navegador, ENTONCES el sistema DEBE mostrar el enlace web de la ficha con las acciones «Copiar» y «Cerrar» (A-14).

```gherkin
Escenario: RF-021 — sin tienda ni navegador
  Dado que el teléfono no tiene tienda de aplicaciones ni navegador
  Cuando el usuario pulsa «Valorar»
  Entonces ve https://play.google.com/store/apps/details?id=com.makisimi.app con «Copiar» y «Cerrar»
  Y al pulsar «Copiar» el enlace queda en el portapapeles
```

## 5. Requisitos no funcionales

- **RNF-001 (Accesibilidad):**
  - Ajustes, «Acerca de», «Licencias», el texto de cada licencia y la política se leen completos con la letra del sistema al 130 % y al 200 %, sin texto cortado ni superpuesto y por encima de la píldora. El selector de tema baja a otra línea antes que cortarse.
  - TalkBack anuncia los apartados como encabezados; el tema, como un grupo de tres opciones con la marcada («Oscuro, seleccionado»); el interruptor, con su nombre, su texto de apoyo y su estado; y la tarjeta «Acerca de» y las filas, como botones de un solo nodo. Las acciones que abren otra app lo dicen («Valorar, botón, toca dos veces para abrir la tienda»).
  - Se mide con la prueba de letra grande y con TalkBack en el moto g84 en la certificación.
- **RNF-002 (Privacidad):**
  - El correo de contacto no lleva más datos que la versión de la app, el fabricante y el modelo del teléfono y, fuera de prod, el entorno y el motor (A-16). No lleva identificadores del dispositivo ni de la instalación, ni el nombre que el usuario dio al teléfono, ni texto del usuario.
  - Las acciones que abren otra app y la lectura de los documentos no se registran en la analítica.
- **RNF-003 (Disponibilidad):** la política y las licencias se leen sin red, dentro de la app. La copia de la política lleva su fecha de versión y el mismo texto que la página publicada con esa fecha; la dirección publicada muestra la versión vigente y enlaza las anteriores, cada una con su fecha (A-05, A-20).
- **RNF-004 (Mantenimiento):** una comprobación automática falla si una librería de ejecución del catálogo de versiones no tiene su entrada en «Licencias» (A-13).
- **RNF-005 (Configuración):** la dirección publicada de la política y el correo de contacto son configuración por entorno (P9). Si en prod faltan o siguen siendo los marcadores, solo falla el empaquetado para la tienda, con un mensaje que nombra los valores que faltan. Compilar, probar y analizar cualquier variante sigue funcionando (A-02).

## 6. Casos límite

- Cambiar el tema mientras el avatar signa: la interfaz cambia, la reproducción no se interrumpe y el motor no recibe ninguna orden.
- El modo del teléfono cambia con «Sistema» elegido y un diálogo o un aviso abiertos: cambian de tema sin cerrarse.
- Pulsar la opción de tema ya marcada: no se guarda ni se registra nada (RF-010).
- Android 8 y 9: «Sistema» sigue el modo que informa el teléfono, que de serie es claro; con una capa de fabricante que informe oscuro, es oscuro. En todas las versiones, el splash sigue el modo del teléfono (A-12, A-19).
- Desactivar la analítica con eventos pendientes: se descartan, como dice la 001 (su RF-021 y su caso límite).
- Variantes sin servicio de analítica: el control guarda la elección y no envía nada (A-07).
- Sin catálogo guardado, o ilegible: RF-015.
- Sin navegador, sin correo o sin tienda: RF-016, RF-017, RF-018 y RF-021.
- Compartir sin ninguna app que pueda recibir el texto: lo dice el selector del sistema, y la app no añade nada (A-14).
- Dos pulsaciones seguidas en una acción que abre otra app: se abre una sola (A-14).
- Copiar en Android 12 o anterior: aviso «Dirección copiada» o «Enlace copiado». En Android 13 o superior, la confirmación del sistema (A-16).
- Volver de otra app, aunque haya girado la pantalla: Maki Simi sigue en vertical, en la misma pantalla y sin recargar el motor. Si el sistema cerró el proceso, vuelve a la misma pantalla de Ajustes. Ninguna pantalla nueva se diseña ni se prueba en apaisado (constitución §2).
- En dev y qa, «Valorar» y el enlace compartido llevan a la ficha de producción, que no existe hasta publicar: se acepta (A-14).
- Letra al 200 %: RNF-001.

## 7. Fuera de alcance

- Cambiar el idioma de la interfaz.
- Cuentas, cierre de sesión o borrado de cuenta.
- Borrar el historial y los favoritos (008 lo ofrece en su propia pantalla).
- Notificaciones.
- Términos de uso (A-06).
- La velocidad (traductor, 002) y el encuadre (pantalla Avatar, 004) dentro de Ajustes, aunque el boceto los dibuja.
- La valoración dentro de la app (In-App Review de Google Play): no está en el stack.
- Medir valorar, compartir, el contacto o la lectura de los documentos (P8).
- Consultar o borrar a petición lo ya enviado a la analítica o a los informes de fallos: exige backend (constitución §2) y los datos no se pueden asociar a una persona; se borran al vencer su plazo (A-07).
- La ficha de la tienda y el formulario de seguridad de los datos: se hacen al publicar, a partir de la política (A-15).
- Las opciones de voz («Traducir al terminar de dictar», 006), la práctica (009) y «Ver introducción» (010): cada una añade su apartado en su especificación, en el sitio que fija A-04. La 005 no crea sus preferencias.

## 8. Aclaraciones

| ID | Pregunta | Decisión | Fecha |
|----|----------|----------|-------|
| A-01 | ¿Quién redacta y dónde se publica la política de privacidad? | La redacta el equipo (contenido mínimo: datos que se recogen, analítica opt-in, voz procesada por el servicio del teléfono, imágenes procesadas en el dispositivo, sin cuentas) y se publica en una página estática del proyecto (decisión de David, 2026-10-18). | 2026-10-18 |
| A-02 | ¿Dirección de la política y correo de contacto? (H-15) | La dirección publicada de la política y el correo de contacto son configuración por entorno, no texto de la app (P9). Hasta que David dé los definitivos, dev y qa usan marcadores del dominio reservado `example.com` (`https://example.com/maki-simi/privacidad` y `contacto@example.com`). Si en prod faltan o siguen siendo los marcadores, solo falla el empaquetado para la tienda de prod, con un mensaje que nombra los valores que faltan. Compilar, probar y analizar cualquier variante, incluidas las de prod, sigue funcionando, y una prueba de build comprueba los dos casos. El correo de David no se escribe en la app sin que él lo pida. Decidido por delegación de David, pendiente de que dé los valores. El correo lo dio el 2026-10-24 (A-23); la dirección publicada sigue con el marcador. | 2026-10-22 |
| A-03 | ¿Licencias con una librería que las genere? | No: pantalla de texto mantenida a mano (sin añadir dependencias al stack). | 2026-10-18 |
| A-04 | ¿Qué va en Ajustes y qué en «Acerca de», y cómo se llega a cada pantalla? (H-07) | Ajustes tiene el título «Ajustes» y cuatro tarjetas, en este orden y con las esquinas del boceto de la 012. **«Apariencia»:** el tema, con Claro, Oscuro y Sistema, como el boceto. **«Avatar»:** solo la fila de la 004, que ya se llama así; sin la tarjeta «Lucía · Avatar actual · Cambiar», sin la velocidad y sin el encuadre del boceto, porque la velocidad es del traductor y el encuadre, de la pantalla Avatar. **«Privacidad»:** el interruptor, su texto de apoyo, la explicación y «Política de privacidad». **«Acerca de»:** la tarjeta de la 012, que gana la versión del catálogo y el chevrón y abre la pantalla «Acerca de». Esa pantalla tiene la versión de la app y la del catálogo, el aviso, los créditos y, como filas, «Política de privacidad», «Enviar sugerencia o reportar un problema», «Valorar», «Compartir» y «Licencias». **Enmienda de la 010 (2026-10-24, D-06, por delegación de David, con su aprobación del 2026-10-24):** «Ver introducción» es la primera fila de ese apartado, delante de «Política de privacidad», y abre el repaso de la introducción dentro de la sección Ajustes. «Acerca de», «Licencias», el texto de cada licencia y la política son pantallas de la sección Ajustes, como Avatar: la píldora sigue en Ajustes, Atrás vuelve a la anterior y volver a la sección reabre la última abierta. Los apartados de la 006 («Voz», entre «Avatar» y «Privacidad»), de la 009 y de la 010 entran sin reordenar estos. Solo Ajustes tiene boceto: David revisa las capturas claras y oscuras de las cuatro pantallas en la certificación. Decidido por delegación de David, con su aprobación del 2026-10-24. | 2026-10-22 |
| A-05 | ¿Cómo se lee la política sin red si RF-005 la abre en el navegador? (H-01, H-54) | La política se lee dentro de la app. «Política de privacidad» abre una pantalla con el título, la fecha de versión («Versión del» y la fecha en que se fijó el texto) y el texto, que se lee sin red y con la letra al 200 %. Al final, «Ver la versión publicada» pide al sistema abrir la dirección del entorno (A-02); si ninguna app la abre, se muestra la dirección con «Copiar» (RF-016). En cada versión de la app vale el texto de su copia. La página publicada sale del mismo texto: la dirección muestra la versión vigente y enlaza las anteriores, cada una con su fecha, y la de cada fecha tiene el mismo texto que la copia de la app de esa fecha. Cambiar el texto de una versión ya publicada exige una fecha nueva y publicar una versión nueva de la app. Cuándo queda publicada una versión, cómo se escribe la fecha y cómo se comprueba que la copia y la página coinciden lo dice A-20, que sustituye a «la certificación compara la copia con la publicada de su misma fecha». El texto va en los recursos (P5). Decidido por delegación de David, con su aprobación del 2026-10-24. | 2026-10-22 |
| A-06 | ¿Hacen falta unos términos de uso? (H-02) | No en la primera versión. La tienda exige la política, no unos términos, y la app no tiene cuentas, compras ni contenido de los usuarios. El aviso de que las señas son aproximaciones va en «Acerca de» y en la política. RF-005 queda solo para la política, A-02 pierde la dirección de los términos y los términos pasan a «Fuera de alcance». Decidido por delegación de David, con su aprobación del 2026-10-24. | 2026-10-22 |
| A-07 | ¿Qué muestra y qué escribe el control de la analítica, y qué quiere decir «borrar»? (H-05, H-37, H-68) | El control solo se ve activado con el consentimiento concedido. Desconocido (el de toda instalación hasta la 010) y denegado se ven desactivados. Activarlo guarda concedido y desactivarlo, denegado; lo aplica 001 RF-021. «Borrar» se refiere a los datos de analítica guardados en el teléfono y al identificador de la instalación, que es otro al volver a activarlo. Lo ya enviado no se borra desde la app ni a petición: no lleva nada que el equipo pueda asociar a una persona, y se borra al cumplirse su plazo de conservación (2 meses en Analytics y 90 días en los informes de fallos), que la política dice. El correo de contacto sirve para preguntas. En las variantes sin servicio de analítica el control guarda la elección y no envía nada. Se certifica con DebugView y `unityDevDebug` (tras desactivar no llega ningún evento) y con una prueba que lee el identificador de la instalación antes de desactivar y después de reactivar y comprueba que es otro. Decidido por delegación de David, con su aprobación del 2026-10-24. | 2026-10-22 |
| A-08 | ¿Qué pasa si no se puede guardar el tema o el consentimiento? (H-06) | Una escritura de preferencias que falla no cambia nada (004, D-18). Ajustes muestra siempre el valor guardado, no el pedido: si el tema o el consentimiento no se pueden guardar, la opción y el control quedan como estaban, no se registra ningún evento y se avisa «No se pudo guardar el cambio. Inténtalo de nuevo.». La recogida de analítica sigue siempre el valor guardado, nunca el de la pantalla. HU-03 y HU-06 tienen también sus requisitos No deseado (RF-015, RF-018 y RF-021). HU-07 y HU-08 no tienen un camino de error propio: los textos de las licencias van dentro de la app, y el motor sin listo de la pantalla Avatar lo trata 004 RF-011. Decidido por delegación de David, con su aprobación del 2026-10-24. | 2026-10-22 |
| A-09 | ¿Con qué evento y qué valor se registra el cambio de tema? (H-03) | Con el evento de ajustes de la 004 (su A-20): `setting_changed` con `setting` `theme` y `setting_value` `system`, `light` o `dark`. Es la preferencia elegida, no el tema efectivo que lleva `app_opened`. Solo se registra cuando una elección del usuario cambia el valor guardado: pulsar la opción ya marcada no guarda ni registra. Como todo evento, solo sale con el consentimiento concedido (001 RF-021). `docs/firebase.md` añade la fila. Decidido por delegación de David, con su aprobación del 2026-10-24. | 2026-10-22 |
| A-10 | ¿Qué se registra al cambiar el consentimiento? (H-04, H-38) | Ningún evento de la app: ni `setting_changed`, ni uno propio del consentimiento, ni `app_opened`, que solo se registra cuando la app arranca con la analítica activa (001 RF-020). Concederlo enciende la recogida desde el siguiente evento (001 RF-021). Desde ese momento el servicio de analítica envía por su cuenta sus eventos automáticos de sesión (`first_open` la primera vez, `session_start` y `user_engagement`) y la app fija la propiedad `avatar_id` (004 A-20); se acepta, porque ya hay permiso y no son eventos de la app. Retirarlo no registra nada antes de apagar la recogida. Decidido por delegación de David, con su aprobación del 2026-10-24. | 2026-10-22 |
| A-11 | ¿Qué versión del catálogo se muestra y qué se ve si no se conoce? (H-08) | La del catálogo guardado en el teléfono, la que muestran las listas del catálogo (003 RF-009). Con el motor caído o sin arrancar es la del catálogo empaquetado, que se siembra al arrancar (003 RF-011). Solo es desconocida si aún no hay catálogo guardado (siembra en curso o fallida) o si no se puede leer. Entonces se lee «Catálogo de señas: no disponible» («Catálogo no disponible» en la tarjeta), que cambia a la versión en cuanto exista (RF-015). Nunca se muestra la versión que informa el motor, ni la del empaquetado si no es la guardada. Sustituye al caso límite «Versión del catálogo desconocida». Decidido por delegación de David, con su aprobación del 2026-10-24. | 2026-10-22 |
| A-12 | ¿«Toda la app» incluye las barras del sistema, el splash y la ventana? ¿Y en Android 8 y 9? (H-09) | El tema elegido manda también en los iconos de las barras de estado y de navegación, que se leen bien en claro y en oscuro desde que se elige, y la primera pantalla de la app ya sale con él. El splash y el fondo de la ventana siguen el modo del teléfono en todas las versiones de Android, y se acepta; «Sistema» sigue el modo que informa el teléfono. Así lo precisa A-19, que sustituye a lo que esta aclaración decía del splash de Android 12 o superior y de «Sistema» en Android 8 y 9. Decidido por delegación de David, con su aprobación del 2026-10-24. | 2026-10-22 |
| A-13 | ¿Qué componentes lista «Licencias» y cómo se mantiene la lista? (H-11) | Cada componente con su nombre, su autor y su licencia, según el aviso o el POM del propio componente: AndroidX y Jetpack Compose (Google, Apache 2.0); Kotlin, kotlinx.coroutines, kotlinx.serialization y kotlinx.collections.immutable (JetBrains, Apache 2.0); Koin (Apache 2.0); Nunito (The Nunito Project Authors, SIL Open Font License 1.1, con su aviso de copyright); Firebase y Google Play services (Google, «Apache 2.0 y licencia del SDK de Android», A-21); Unity (Unity Technologies, condiciones de Unity) y los personajes de Mixamo (Adobe, condiciones de Adobe). Cada licencia que exige acompañar su texto (Apache 2.0, OFL 1.1 y, por A-22, BSD-3-Clause y MIT) se lee completa dentro de la app, sin red, al pulsar un componente que la usa. ML Kit lo añade la 007. La lista es igual en todas las variantes y sus textos van en los recursos (P5). Cada funcionalidad que añada una dependencia o un recurso de terceros actualiza la lista, y una comprobación falla si una librería de ejecución del catálogo de versiones no tiene entrada (RNF-004). Sigue sin una librería que la genere (A-03). Los componentes que no están en el catálogo de versiones y las licencias no previstas, en A-21; la BSD-3-Clause y la MIT que encontró su revisión, en A-22. Decidido por delegación de David, con su aprobación del 2026-10-24. | 2026-10-22 |
| A-14 | ¿Cómo se especifican y prueban las acciones que salen de la app, y qué pasa si falta la app? (H-12, H-21) | Por la petición que la app entrega al sistema: la dirección, el destinatario, el asunto o el texto. Se prueba en la JVM y en Compose con un lanzador falso, y la petición real, interceptándola en el teléfono; que la otra app la muestra se comprueba a mano en el moto g84 en la certificación. La falta de una app se detecta por el fallo al abrir, sin pedir visibilidad de paquetes para el correo ni para el navegador, y es un caso esperado que no se registra como error. Respaldos: «Valorar», la tienda, después la ficha web y después el enlace con «Copiar»; la versión publicada de la política, el navegador y después la dirección con «Copiar»; el correo, la app de correo y después la dirección con «Copiar». «Compartir» no tiene respaldo propio: el selector del sistema se abre siempre y él mismo dice si ninguna app puede recibir el texto. La ficha y el enlace usan siempre el identificador de producción (001 H-21), también en dev y qa; antes de publicar la ficha no existe, y se acepta. Una segunda pulsación de una acción que abre otra app, mientras la primera se abre, no hace nada. Decidido por delegación de David, con su aprobación del 2026-10-24. | 2026-10-22 |
| A-15 | ¿Qué textos lleva la tarjeta «Privacidad» y qué más dice la política? (H-13, H-36, H-37) | Título del control: «Compartir estadísticas de uso». Texto de apoyo: «Nunca el texto que traduces» (boceto). Explicación: «Si lo activas, Maki Simi envía a Google Analytics qué funciones usas (traducciones, señas reproducidas, búsquedas, dictados y ajustes) con un identificador aleatorio de esta instalación, que se borra del teléfono al desactivarlo. Google añade el modelo del teléfono, la versión de Android, el idioma y una región aproximada. Nunca envía lo que escribes, dictas o fotografías. Los informes de fallos se envían aunque lo desactives y tampoco incluyen tu texto.». Después, el enlace «Política de privacidad». El contenido mínimo de la política (A-01) gana: lo que el servicio de analítica añade por su cuenta (sus eventos de sesión, los datos del teléfono y de la app y la región aproximada) y que no se registran las pantallas visitadas, porque el registro automático de pantallas va apagado; qué envían los informes de fallos y que se envían siempre; la configuración remota que la app descarga; el identificador de la instalación y cuánto se conservan los datos (2 meses en Analytics y 90 días en los informes de fallos); que los ajustes entran en la copia de seguridad del teléfono; que lo enviado no se puede consultar ni borrar a petición y que el correo de contacto sirve para preguntas; y que la app no está dirigida a menores de 13 años. El formulario de seguridad de los datos de Google Play se rellena a partir de la política. Decidido por delegación de David, con su aprobación del 2026-10-24; la edad pasó a 14 años (A-24) y la lista de la explicación se completó (A-25). | 2026-10-22 |
| A-16 | ¿Qué formato tiene el asunto del correo y cómo se copia una dirección? (H-16, H-32) | Asunto: «Maki Simi <versionName> (<versionCode>) · <fabricante> <modelo>», con el fabricante y el modelo que informa el sistema, sin repetir el fabricante si el modelo ya empieza por él; fuera de prod se añade « · <entorno> · <motor>» (dev o qa; mock o unity). Cuerpo vacío. Destinatario: el de A-02. Nunca el nombre que el usuario dio al teléfono ni un identificador del dispositivo. Si ninguna app de correo lo redacta, un diálogo muestra la dirección con «Copiar» y «Cerrar»; lo mismo con la dirección publicada de la política y con el enlace de la ficha. En Android 12 o anterior, al copiar sale el aviso «Dirección copiada» (el correo y la dirección publicada de la política) o «Enlace copiado» (el enlace de la ficha); desde Android 13 confirma el sistema. La fila se llama «Enviar sugerencia o reportar un problema». Decidido por delegación de David, con su aprobación del 2026-10-24. | 2026-10-22 |
| A-17 | ¿Qué dicen el nombre, el aviso y los créditos de «Acerca de»? (H-17) | Nombre y versión: «Maki Simi 1.0.0 (1)» en todas las variantes; la insignia de entorno ya distingue dev y qa. Aviso en «Acerca de»: «Las señas son aproximaciones pendientes de validar con hablantes de LSP»; en la tarjeta de Ajustes sigue el texto corto de la 012, tras la versión del catálogo. Créditos: «Avatar y señas: motor Rimaq (Unity)», «Personajes: Adobe Mixamo», «Fuente de las señas: Lengua de señas peruana: guía para el aprendizaje, vocabulario básico (MINEDU, DIGEBE, 2015)» y «Hecho por el equipo de Maki Simi», hasta que David decida si quiere nombres. Sin logotipos de terceros ni enlaces. Decidido por delegación de David, con su aprobación del 2026-10-24, créditos incluidos. | 2026-10-22 |
| A-18 | Términos que no se pueden medir y requisitos con varias obligaciones (H-18, H-19, H-20) | «De inmediato» pasa a «en menos de 1 s, sin reiniciar», como en 001 RF-006. RF-001 se parte en tres escenarios. RF-002 queda en guardar y aplicar, porque la explicación es RF-003. RF-007 deja «Compartir» a RF-011. RF-009 pasa a HU-08. RF-010 deja el consentimiento a RF-012. Los casos límite y «Fuera de alcance» se completan, y el contexto dice lo que exige la tienda. Decidido por delegación de David, con su aprobación del 2026-10-24. | 2026-10-22 |
| A-19 | ¿Sigue el splash el tema elegido, y qué es «Sistema» en Android 8 y 9? (plan, H-94 y H-106) | La app no cambia el modo noche que ve el sistema. El color y el logo del splash son los mismos en claro y en oscuro, y el fondo de la ventana queda tapado por el splash hasta que la primera pantalla está lista, así que fijar ese modo solo cambiaba los iconos de las barras mientras dura el splash, y a cambio llevaba un cambio de configuración al motor del avatar con cada cambio de tema. En todas las versiones de Android, el splash y sus barras siguen el modo del teléfono; desde la primera pantalla de la app, la pantalla y los iconos de las barras siguen el tema elegido (RF-001). «Sistema» sigue el modo que informa el teléfono: en Android 8 y 9 de serie es claro, y con una capa de fabricante que informe oscuro, es oscuro. Sustituye a lo que A-12 decía del splash de Android 12 o superior y de «Sistema» en Android 8 y 9. Decidido por delegación de David, con su aprobación del 2026-10-24. | 2026-10-22 |
| A-20 | ¿Cuándo queda fijado el texto de una versión de la política, cómo se muestra su fecha y cómo se comprueba que la copia de la app y la página publicada coinciden? (plan, H-75, H-76, H-84, H-95, H-96 y H-100) | Una versión de la política es un borrador hasta que se publica con una versión de la app para la tienda: hasta entonces su texto puede cambiar sin cambiar la fecha. Desde que se publica, su texto, correo de contacto incluido, no cambia; cambiarlo exige una fecha nueva (A-05). La dirección publicada muestra la versión vigente y enlaza solo las versiones publicadas. La fecha se muestra en palabras: «Versión del 22 de octubre de 2026». Una prueba en el teléfono comprueba que el texto que muestra la app es el mismo del que sale la página publicada, y que los textos de las licencias son los originales; al publicar se comprueba que la página subida es la generada. La certificación de la 005 no necesita que la página esté ya publicada. Decidido por delegación de David, con su aprobación del 2026-10-24. | 2026-10-22 |
| A-21 | ¿Qué pasa con los componentes que no están en el catálogo de versiones y con las licencias que no sean Apache 2.0 ni OFL 1.1? (plan, H-72 y H-97) | «Licencias» cubre también los componentes que llegan a la app de tienda sin estar en el catálogo de versiones. Los que tienen el autor y la licencia de una entrada van en ella; los demás tienen la suya. La entrada de Firebase pasa a «Firebase y Google Play services», de Google, con «Apache 2.0 y licencia del SDK de Android», y cubre también Google Play services y el transporte de datos de Google, que trae Firebase. Ya se sabe de otros que llegan así, como Stately (Touchlab, Apache 2.0), que trae Koin, y Dagger y javax.inject (Apache 2.0), que trae Firebase; la revisión de las dependencias de las dos variantes de tienda, al escribir la lista, dice cuáles necesitan entrada propia. Si un componente trae un aviso NOTICE, el aviso se lee en la app con el texto de su licencia. Si la revisión encuentra una licencia distinta de Apache 2.0, de la OFL 1.1 o de las condiciones de un proveedor, la lista no se escribe hasta que una aclaración nueva decida cómo se muestra. La comprobación automática de RNF-004 sigue mirando solo el catálogo de versiones. Decidido por delegación de David, con su aprobación del 2026-10-24. | 2026-10-22 |
| A-22 | ¿Cómo se listan los dos componentes con licencias no previstas que encontró la revisión de A-21 (BSD-3-Clause y MIT) y qué texto se reproduce? (T127) | Las dos son permisivas y solo exigen acompañar su aviso, así que «Licencias» gana dos entradas propias, cada una con su texto completo dentro de la app, sin red, y que cubren solo esas coordenadas: «Protocol Buffers», de Google, con «BSD-3-Clause», que cubre `androidx.datastore:datastore-preferences-external-protobuf` (la copia de Protocol Buffers que incluye DataStore), y «Checker Framework qualifiers», de los autores del Checker Framework, con «MIT License», que cubre `org.checkerframework:checker-qual` (la trae Guava). El texto de cada una es el `LICENSE.txt` del `META-INF` de su artefacto, en inglés y tal cual: el de Checker Framework ya trae «Copyright 2004-present by the Checker Framework developers»; el de Protocol Buffers trae solo las condiciones, así que va precedido del aviso de copyright de la licencia de Protocol Buffers, «Copyright 2008 Google Inc. All rights reserved.». Como esos textos llevan el aviso de su componente, cada documento es de una sola entrada. Para la comprobación de RNF-004, el prefijo de una entrada propia es más específico que el de AndroidX y manda. Las entradas propias de A-21 y A-22 van tras Firebase y antes de Unity y Mixamo, por orden alfabético del nombre. Si una revisión futura encuentra otra licencia no prevista, sigue valiendo la parada de A-21. Decidido por delegación de David el 2026-10-23, con su aprobación del 2026-10-24. | 2026-10-23 |
| A-23 | ¿Qué correo de contacto llevan la política y «Acerca de»? (A-02) | `makisimi.app@gmail.com`, en `makisimi.dev.contactEmail`, `makisimi.qa.contactEmail` y `makisimi.prod.contactEmail` de `gradle.properties`: el mismo en los tres entornos, en el apartado 1 y en «Para preguntas» de la política y en «Enviar sugerencia o reportar un problema» de «Acerca de». Con él, `python scripts/export_privacy_policy.py` ya no termina con 2. Hasta que David dé la dirección publicada, `makisimi.prod.privacyPolicyUrl` sigue con el marcador y el bundle de tienda de prod no se empaqueta (A-02). Decidido por David Bernardo el 2026-10-24. | 2026-10-24 |
| A-24 | ¿A partir de qué edad va dirigida la app? (A-15, plan H-99) | A partir de 14 años: el apartado «Edad» de la política dice «Maki Simi no está dirigida a menores de 14 años.», y la declaración del público objetivo en Google Play debe coincidir. Motivo: el reglamento de la Ley 29733 de protección de datos personales del Perú pide el consentimiento de los padres para tratar los datos de los menores de 14 años, y la app pide el consentimiento de analítica a quien la usa; 14 cumple a la vez con Play (13) y con la norma peruana. La fecha de la política no cambia: la del 2026-10-24 no se ha publicado. Decidido por David Bernardo el 2026-10-24. | 2026-10-24 |
| A-25 | La explicación de «Privacidad» (A-15) solo enumera traducciones, señas reproducidas, búsquedas, dictados y ajustes, y no nombra la imagen (007), el historial y los favoritos (008) ni la práctica (009). ¿Se completa? | Sí: entre paréntesis enumera «traducciones, señas reproducidas, búsquedas, dictados, fotos reconocidas, frases repetidas desde el historial, favoritos, respuestas de la práctica y ajustes»; el resto del texto de A-15 no cambia. El apartado «Estadísticas de uso» de la política detalla cada una, siempre sin su contenido (008 A-15, 009 A-15), y la página de analítica de la introducción enumera lo mismo (010 A-20). `SettingsTest` comprueba la lista. Decidido por David Bernardo el 2026-10-24. | 2026-10-24 |
| A-26 | ¿Dónde se publica la política y cómo se forma lo publicado? (A-02, A-20) | En un gist público de GitHub que crea David; su dirección (`https://gist.github.com/dhbernardo/<id>`) va en `makisimi.prod.privacyPolicyUrl` cuando la dé, y hasta entonces sigue el marcador (A-02). El contenido es Markdown de GitHub que escribe `python scripts/export_privacy_policy.py --markdown <archivo>` a partir del mismo recurso que la app: el título, «Versión del <fecha legible>» y los mismos apartados, con el correo de prod y sin nada de la app; lo que Markdown interpretaría va escapado. La copia del repositorio es `docs/privacidad/politica-de-privacidad.md` y una prueba de `tools/tests` falla si no está al día. Cada versión nueva se pega en el gist como revisión, y la historia de revisiones del gist es la que enlaza las anteriores, cada una con su fecha («Cambios en esta política»). `--publish` sigue guardando la versión con su fecha en `docs/privacidad/` para que una versión publicada no cambie sin fecha nueva (A-20). Decidido por David Bernardo el 2026-10-24. | 2026-10-24 |

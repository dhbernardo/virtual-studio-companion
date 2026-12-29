# Especificación 007: Entrada por imagen

> **Estado:** Aprobado
> **Creada:** 2026-10-18 · **Aprobada:** 2026-10-24, por David Bernardo · **Carpeta:** `specs/007-entrada-por-imagen/`

## 1. Contexto y objetivo

Un cartel, un menú o una nota escrita se pueden signar sin copiarlos a mano. Con esta funcionalidad el traductor tiene un botón de imagen: el usuario toma una foto con la cámara del teléfono o elige una imagen de su galería, la app reconoce el texto en el propio dispositivo, el usuario elige qué líneas usar y el texto pasa al traductor. No hace falta permiso de cámara ni de almacenamiento: se usan la cámara del sistema y el selector de fotos del sistema. La imagen nunca sale del teléfono.

## 2. Actores

- **Usuario:** quiere signar un texto que tiene delante o en una imagen.
- **Cámara y selector de fotos del sistema:** sistemas externos que entregan la imagen.
- **Responsable del producto:** puede apagar la entrada por imagen con la bandera remota `feature_image_input`.

## 3. Historias de usuario

- **HU-01 (P1):** Como usuario, quiero fotografiar un texto y que el avatar lo signe, para entender carteles o notas.
- **HU-02 (P1):** Como usuario, quiero elegir una imagen de mi galería, para signar un texto que ya tengo guardado.
- **HU-03 (P2):** Como usuario, quiero elegir qué líneas del texto reconocido usar y corregirlas, para no signar lo que no me interesa.
- **HU-04 (P3):** Como usuario, quiero saber cuándo no se detectó texto, para repetir la foto.

## 4. Requisitos funcionales

### RF-001: Botón de imagen

- **Historia:** HU-01
- **Patrón EARS:** Opcional
- **Requisito:** DONDE la bandera remota de imagen está activa, el sistema DEBE mostrar el botón de imagen en el traductor con las opciones «Tomar foto» y «Elegir de la galería»; en otro caso no DEBE mostrarlo.

```gherkin
Escenario: RF-001 — abrir las opciones
  Dado que la bandera de imagen está activa
  Cuando el usuario toca el botón de imagen
  Entonces ve «Tomar foto» y «Elegir de la galería»
```

### RF-002: Tomar foto con la cámara del sistema

- **Historia:** HU-01
- **Patrón EARS:** Evento
- **Requisito:** CUANDO el usuario elige «Tomar foto», el sistema DEBE abrir la cámara del sistema sin pedir permiso de cámara y, al volver con una foto, reconocer el texto; SI no hay app de cámara, ENTONCES DEBE ocultar la opción.

```gherkin
Escenario: RF-002 — fotografiar un cartel
  Dado que el teléfono tiene app de cámara
  Cuando el usuario elige «Tomar foto» y acepta la foto
  Entonces la app reconoce el texto de la foto y muestra la pantalla de selección
```

### RF-003: Elegir de la galería

- **Historia:** HU-02
- **Patrón EARS:** Evento
- **Requisito:** CUANDO el usuario elige «Elegir de la galería», el sistema DEBE abrir el selector de fotos del sistema sin pedir permiso de almacenamiento y, al volver con una imagen, reconocer el texto.

```gherkin
Escenario: RF-003 — elegir una captura
  Dado que el usuario tiene una captura de pantalla con texto
  Cuando la elige en el selector de fotos
  Entonces la app reconoce el texto y muestra la pantalla de selección
```

### RF-004: Reconocimiento en el dispositivo

- **Historia:** HU-01
- **Patrón EARS:** Universal
- **Requisito:** El sistema DEBE reconocer el texto en el propio dispositivo (alfabeto latino), sin red, respetando la orientación de la imagen, y DEBE terminar en menos de 3 segundos para una foto de 12 megapíxeles en un teléfono de gama media.

```gherkin
Escenario: RF-004 — foto en modo avión
  Dado que el teléfono está en modo avión
  Cuando el usuario fotografía un cartel que dice «Salida de emergencia»
  Entonces el texto se reconoce en menos de 3 s
```

### RF-005: Selección de líneas

- **Historia:** HU-03
- **Patrón EARS:** Evento
- **Requisito:** CUANDO el reconocimiento termina con texto, el sistema DEBE mostrar las líneas reconocidas en su orden de lectura, todas seleccionadas y editables, con el contador de caracteres respecto al límite del traductor y el botón «Traducir».

```gherkin
Escenario: RF-005 — quitar una línea
  Dado que se reconocieron «Menú del día», «Sopa criolla» y «S/ 12»
  Cuando el usuario desmarca «S/ 12» y pulsa «Traducir»
  Entonces el traductor recibe «Menú del día Sopa criolla»
```

### RF-006: Traducir el texto elegido

- **Historia:** HU-01
- **Patrón EARS:** Evento
- **Requisito:** CUANDO el usuario pulsa «Traducir» en la selección, el sistema DEBE poner el texto elegido en el campo del traductor (sustituyendo lo que hubiera), con fuente «imagen», y DONDE la opción de traducir automáticamente está activa, enviarlo al motor.

```gherkin
Escenario: RF-006 — signar el menú
  Dado que la opción de traducir automáticamente está activa y el motor está listo
  Cuando el usuario pulsa «Traducir» con «Menú del día Sopa criolla»
  Entonces el campo muestra ese texto y el avatar empieza a signarlo
```

### RF-007: Sin texto detectado

- **Historia:** HU-04
- **Patrón EARS:** No deseado
- **Requisito:** SI el reconocimiento no detecta texto, ENTONCES el sistema DEBE mostrar «No se encontró texto en la imagen» con las acciones «Repetir foto» y «Elegir otra».

```gherkin
Escenario: RF-007 — foto de un paisaje
  Dado que el usuario fotografía un paisaje sin texto
  Cuando termina el reconocimiento
  Entonces ve el aviso y las dos acciones
```

### RF-008: Texto demasiado largo

- **Historia:** HU-03
- **Patrón EARS:** No deseado
- **Requisito:** SI el texto seleccionado supera el límite del traductor, ENTONCES el sistema DEBE mostrar el contador en rojo y deshabilitar «Traducir» hasta que el usuario desmarque líneas o edite.

```gherkin
Escenario: RF-008 — página completa
  Dado que el límite es 300 caracteres y se reconocieron 900
  Cuando se muestra la selección
  Entonces el contador marca «900 / 300» en rojo y «Traducir» está deshabilitado
  Y al desmarcar líneas hasta 280 «Traducir» se habilita
```

### RF-009: Imagen temporal

- **Historia:** HU-01
- **Patrón EARS:** Universal
- **Requisito:** El sistema DEBE guardar la foto tomada solo en el almacenamiento privado temporal de la app, borrarla al salir de la pantalla de selección y no añadirla a la galería del usuario.

```gherkin
Escenario: RF-009 — foto borrada
  Dado que el usuario tomó una foto y tradujo el texto
  Cuando vuelve al traductor
  Entonces el archivo temporal ya no existe y la galería no tiene una foto nueva
```

### RF-010: Cancelar

- **Historia:** HU-01
- **Patrón EARS:** Evento
- **Requisito:** CUANDO el usuario cancela la cámara, el selector o la pantalla de selección, el sistema DEBE volver al traductor sin cambiar el campo de texto.

```gherkin
Escenario: RF-010 — cancelar la cámara
  Dado que el campo contiene «Hola»
  Cuando el usuario abre la cámara y la cancela
  Entonces vuelve al traductor y el campo sigue con «Hola»
```

### RF-011: Medición de uso

- **Historia:** HU-01
- **Patrón EARS:** Evento
- **Requisito:** CUANDO termina un reconocimiento con la analítica activa, el sistema DEBE registrar el origen (cámara o galería), el número de líneas en tramos (0, 1 a 5, más de 5) y el resultado, nunca la imagen ni el texto.

```gherkin
Escenario: RF-011 — evento de imagen
  Dado que la analítica está activa
  Cuando un reconocimiento desde la galería devuelve 3 líneas
  Entonces se registra un evento con origen «galería», líneas «1-5» y resultado «texto»
```

## 5. Requisitos no funcionales

- **RNF-001 (Privacidad):** la imagen no sale del dispositivo ni se envía a ningún servicio; el modelo de reconocimiento va dentro de la app.
- **RNF-002 (Rendimiento):** las imágenes se reducen a un lado máximo de 2048 píxeles antes de reconocer; el reconocimiento no bloquea la interfaz.
- **RNF-003 (Tamaño):** el reconocimiento empaquetado (el modelo, su biblioteca nativa y su código) añade, por teléfono, menos de 8 MB a lo que se descarga de la tienda y menos de 16 MB a lo que ocupa la app instalada, medido por ABI en el bundle de la tienda; el APK universal, con las cuatro ABI, no llega a los usuarios de la tienda y no cuenta (A-12; antes, «menos de 5 MB al paquete»).
- **RNF-004 (Accesibilidad):** cada línea reconocida es una casilla con nombre; el resultado se anuncia («3 líneas reconocidas»).

## 6. Casos límite

- Imagen girada (orientación en los metadatos): se corrige antes de reconocer.
- Texto manuscrito o muy borroso: puede no reconocerse; aplica RF-007.
- Texto en alfabeto no latino: no se reconoce; se trata como sin texto, con el aviso «Solo se reconoce texto en alfabeto latino».
- Imagen muy grande (50 MP) o formato raro: se reduce; si no se puede abrir, aviso «No se pudo abrir la imagen».
- Líneas con números y símbolos («S/ 12»): se muestran; el motor decide qué signa.
- El usuario sale de la app con la cámara abierta: al volver, si hay foto se procesa; si no, se cancela.
- Memoria baja durante el reconocimiento: se muestra el aviso de error y se libera la imagen.

## 7. Fuera de alcance

- Vista de cámara dentro de la app con reconocimiento en vivo.
- Guardar fotos o un historial de imágenes.
- Traducir texto de un documento PDF o de la pantalla de otras apps.
- Reconocimiento de escritura a mano o de otros alfabetos.
- Recorte manual de la imagen.

## 8. Aclaraciones

| ID | Pregunta | Decisión | Fecha |
|----|----------|----------|-------|
| A-01 | ¿Cámara propia o la del sistema? | La del sistema y el selector de fotos del sistema: sin permisos de cámara ni almacenamiento, sin dependencias de cámara. | 2026-10-18 |
| A-02 | ¿Reconocimiento en el dispositivo o en la nube? | En el dispositivo, alfabeto latino, modelo incluido en la app. | 2026-10-18 |
| A-03 | ¿Traducir automáticamente tras elegir el texto? | Sigue la misma opción que la voz («Traducir al terminar»), activa por defecto. | 2026-10-18 |
| A-04 | ¿Cómo se detecta el alfabeto no latino? | No se puede: el modelo latino de ML Kit no informa del alfabeto. El aviso de «sin texto» lleva siempre la línea de apoyo «Solo se reconoce texto en alfabeto latino», así cubre ese caso sin detectarlo (plan, D-07). Decidido por delegación de David, con su aprobación del 2026-10-24. | 2026-10-24 |
| A-05 | ¿La «pantalla de selección» es un destino propio? | No: es una hoja inferior del traductor, como la hoja de escritura, con su estado en el mismo ViewModel (plan, D-04). Decidido por delegación de David, con su aprobación del 2026-10-24. | 2026-10-24 |
| A-06 | ¿Dónde está el botón de imagen? | Un solo flotante «Imagen» en la columna del lápiz, encima de «Dictar» (o del lápiz si no se ofrece la voz); no hay segundo botón en la hoja de escritura. Decidido por delegación de David, con su aprobación del 2026-10-24. | 2026-10-24 |
| A-07 | ¿TalkBack desactiva la traducción automática, como en la voz (006, A-24)? | No: aquella excepción protegía el micrófono abierto y aquí no hay micrófono. Con la opción activa y el motor listo, el texto elegido se traduce también con TalkBack. Decidido por delegación de David, con su aprobación del 2026-10-24. | 2026-10-24 |
| A-08 | ¿«Repetir foto» sin app de cámara? | Sin app de cámara solo se ofrece «Elegir otra», tanto en la hoja de origen (RF-002) como en el aviso de RF-007. Decidido por delegación de David, con su aprobación del 2026-10-24. | 2026-10-24 |
| A-09 | ¿Qué registra RF-011 si el usuario sale durante el reconocimiento? | Un `image_input_finished` con resultado `cancelled`, como `voice_input_finished` en la 006: un solo evento por reconocimiento, siempre. Decidido por delegación de David, con su aprobación del 2026-10-24. | 2026-10-24 |
| A-10 | ¿La fuente del campo si se combinan imagen, voz y teclado? | Gana la última entrada que llegó (imagen o voz), aunque después se edite, como decidió la 006 (A-08); vaciar el campo, «Limpiar» o traducir devuelven la fuente a teclado. Decidido por delegación de David, con su aprobación del 2026-10-24. | 2026-10-24 |
| A-11 | ¿Se recortan las líneas al editar en la selección? | No: las líneas conservan su texto completo; el límite lo hacen cumplir el contador en rojo y «Traducir» deshabilitado (RF-008). Decidido por delegación de David, con su aprobación del 2026-10-24. | 2026-10-24 |
| A-12 | El modelo empaquetado no cabe en los 5 MB de RNF-003: el APK universal `mockProdRelease` pasa de 3,1 MB a 45,9 MB, porque trae `libmlkit_google_ocr_pipeline.so` para cuatro ABI. ¿Modelo descargable o se acepta el tamaño? | Se acepta el modelo empaquetado y RNF-003 pasa a medirse por teléfono desde el bundle de la tienda: menos de 8 MB descargados y 16 MB instalados. Medido el 2026-10-24 en arm64-v8a: como mucho 6,2 MB descargados y 12,9 MB instalados (en armeabi-v7a, 5,3 y 8,6); detalle en `evidencia.md`. Así el reconocimiento funciona sin red desde el primer uso, sin descarga de Google Play Services, como piden A-02, RNF-001 y el arranque sin red de P9, y la imagen nunca depende de un servicio. Descartado: el modelo descargable de Google Play Services (`play-services-mlkit-text-recognition` sin el empaquetado), que no suma la biblioteca al APK pero la descarga la primera vez que se usa y, sin red o sin Google Play Services al día, el reconocimiento falla (plan, D-02). Decidido por delegación de David, con su aprobación del 2026-10-24. | 2026-10-24 |
| A-13 | Los POM de `com.google.mlkit` y de `com.google.android.gms:play-services-mlkit-text-recognition` declaran «ML Kit Terms of Service», no la licencia del SDK de Android que daba por hecha el plan (D-14); solo `com.google.android.odml:image` declara esa. ¿Qué dice «Licencias»? | La entrada «ML Kit» nombra las dos, «Condiciones del servicio de ML Kit y licencia del SDK de Android», como la de Firebase nombra las suyas (005 H-72), y cubre también `com.google.android.gms:play-services-mlkit-` (un prefijo más largo que el `com.google.android.gms:` de Firebase, así que manda). Las dos son condiciones del proveedor: no hay texto de licencia nuevo. `androidx.exifinterface` 1.0.0, que llega como transitiva de ML Kit, es AndroidX con Apache 2.0 y ya la cubre la entrada «AndroidX». Descartado: una entrada aparte para `com.google.android.odml:image`, un nombre que nadie reconoce, por una biblioteca de imagen de ML Kit (plan, D-14). Decidido por delegación de David, con su aprobación del 2026-10-24. | 2026-10-24 |
| A-14 | Con una foto de muchas líneas (unas 15 a 25), la hoja de selección crece hasta su alto y el contador y «Traducir» quedan por debajo de la pantalla (lo vio David en el moto g84). ¿Dónde van? | El contador y «Traducir» van siempre fijos al pie de la hoja, a la vista sin desplazar nada, por encima de la barra de navegación y del teclado, también con la letra al 200 %; solo la lista de líneas se desplaza dentro de la hoja, que crece con las líneas hasta su alto máximo (RF-005, RF-008, RNF-004; plan, D-04). Decidido por delegación de David, con su aprobación del 2026-10-24. | 2026-10-24 |
| A-15 | Con TalkBack en el moto g84, tras la foto se abre la hoja «Texto de la imagen» pero nunca se oye «3 líneas reconocidas» (lo vio David): el anunciador era el de la pantalla, detrás de la hoja, y TalkBack no lee las regiones vivas de una ventana que no tiene el foco. ¿Desde dónde se anuncia? | Desde la propia hoja de selección: una región viva educada dentro de su ventana, que existe desde «Reconociendo…» sin texto y recibe «n líneas reconocidas» al terminar, así TalkBack lo dice en cola tras el título de la hoja, sin cortarlo. «Dictado terminado» (006) sigue en el anunciador de la pantalla. Descartado: `announceForAccessibility` sobre la vista de la hoja (obsoleto desde Android 16 y sin región viva que probar) y llevar el número en el título de la hoja (TalkBack lo leería al abrirla, antes de terminar el reconocimiento) (RNF-004; plan, D-04). Decidido por delegación de David, con su aprobación del 2026-10-24. | 2026-10-24 |

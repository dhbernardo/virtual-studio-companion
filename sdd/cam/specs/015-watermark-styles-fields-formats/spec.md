# Especificación 015: Estilos, campos y formatos de la marca de agua

> **Estado:** Aprobado
> **Creada:** 2026-10-25 · **Carpeta:** `specs/015-watermark-styles-fields-formats/`
> **Aprobación:** por delegación expresa del propietario del producto (sesión del 2026-10-25). Origen: `docs/plan-2.0/README.md` (épica E3), funcionalidades F-15, F-17, F-18 (Q-12: DD + DMS + DDM + UTM), F-19, F-20, F-21, F-22 (Q-10: logo de empresa), F-23 y F-24. F-25 (mapa en la marca) rechazada (Q-11).

## 1. Contexto y objetivo

La marca de agua tiene un único estilo (tarjeta negra semitransparente con texto blanco), cuatro posiciones, coordenadas solo en grados decimales, altitud solo en metros, dirección siempre completa y etiquetas fijas en código («GPS», «Alt») sin traducir. Faltan campos que piden los usuarios profesionales (rumbo, precisión, proyecto, autor, contador, logo) y la ficha de la foto no puede mostrar dirección ni nota porque no se guardan en EXIF.

Cuando esta funcionalidad esté hecha, el usuario podrá elegir entre cuatro plantillas (Clásica, Banda, Mínima, Etiqueta), ajustar tamaño, opacidad, colores, iconos, posición (seis) y margen; elegir el formato de coordenadas (DD, DMS, DDM, UTM), de fecha, de unidades y de dirección; añadir rumbo, precisión, proyecto, autor, contador y el logo de su empresa; ordenar los campos; y todo quedará también en los metadatos EXIF de la foto.

## 2. Actores

- **Topógrafo o técnico de minería:** necesita UTM, rumbo y precisión.
- **Inspector o supervisor de obra:** necesita proyecto, autor, contador y logo de la empresa.
- **Usuario general:** quiere una marca bonita y legible, en su idioma y formato de fecha.
- **Otra app o galería:** lee los metadatos EXIF de la foto.

## 3. Historias de usuario

- **HU-01 (P1):** Como usuario, quiero elegir la plantilla y el estilo de la marca, para que se vea bien sobre mis fotos.
- **HU-02 (P1):** Como topógrafo, quiero coordenadas en UTM, DMS o DDM y altitud en metros o pies, para usar el sistema de mi trabajo.
- **HU-03 (P1):** Como usuario, quiero el formato de fecha, hora y zona horaria que uso, para que la evidencia sea clara.
- **HU-04 (P1):** Como inspector, quiero rumbo, precisión, proyecto, autor y contador en la marca, para identificar cada evidencia.
- **HU-05 (P2):** Como empresa, quiero mi logo en la marca, para dar identidad a los reportes.
- **HU-06 (P2):** Como usuario, quiero ordenar los campos y verlos en mi idioma, para leer primero lo que me importa.
- **HU-07 (P1):** Como usuario, quiero que la dirección, la nota, el proyecto, el autor y el rumbo queden en EXIF, para verlos en cualquier galería.

## 4. Requisitos funcionales

### RF-001: Plantillas de marca

- **Historia:** HU-01
- **Patrón EARS:** Evento
- **Requisito:** CUANDO el usuario elige una plantilla (Clásica, Banda, Mínima o Etiqueta), el sistema DEBE dibujar con ella la vista previa del visor, la de Ajustes y las fotos siguientes.

```gherkin
Escenario esquema: RF-001 — plantilla elegida
  Dado que el usuario elige la plantilla «<plantilla>»
  Cuando captura una foto
  Entonces la marca de la foto tiene <forma>
  Y la vista previa del visor muestra la misma forma

  Ejemplos:
    | plantilla | forma                                                      |
    | Clásica   | una tarjeta redondeada con fondo semitransparente          |
    | Banda     | una franja a todo el ancho con degradado                   |
    | Mínima    | solo texto con sombra, sin fondo                           |
    | Etiqueta  | un bloque compacto con barra de acento y título en acento  |
```

### RF-002: Límite de líneas de la Banda

- **Historia:** HU-01
- **Patrón EARS:** Estado
- **Requisito:** MIENTRAS la plantilla sea Banda, el sistema DEBE mostrar como máximo 4 líneas y DEBE acortar con «…» toda línea que no quepa en el ancho.

```gherkin
Escenario: RF-002 — dirección larga en Banda
  Dado que la plantilla es Banda y hay 6 campos activos
  Cuando se dibuja la marca
  Entonces solo aparecen las 4 primeras líneas según el orden de campos
  Y una dirección más larga que el ancho termina en «…»
```

### RF-003: Estilo de la marca

- **Historia:** HU-01
- **Patrón EARS:** Evento
- **Requisito:** CUANDO el usuario cambia el tamaño (S, M, L, XL), la opacidad del fondo (0–100 %), el color del texto, el color de acento o la visibilidad de los iconos, el sistema DEBE aplicarlo en la vista previa y en las fotos siguientes.

```gherkin
Escenario: RF-003 — tamaño XL y fondo opaco
  Dado que el tamaño es «XL» y la opacidad del fondo es 100 %
  Cuando se captura una foto
  Entonces el texto es 1.5 veces el tamaño «M»
  Y el fondo de la tarjeta es totalmente opaco
```

### RF-004: Seis posiciones y margen

- **Historia:** HU-01
- **Patrón EARS:** Evento
- **Requisito:** CUANDO el usuario elige una posición (arriba o abajo, a la izquierda, al centro o a la derecha) y un margen (S, M, L), el sistema DEBE colocar la marca en esa posición, separada del borde por ese margen.

```gherkin
Escenario: RF-004 — centro inferior con margen grande
  Dado que la posición es «abajo al centro» y el margen es «L»
  Cuando se dibuja la marca
  Entonces la marca queda centrada horizontalmente
  Y su borde inferior queda separado del borde de la foto por el margen «L»
```

### RF-005: Formato de coordenadas

- **Historia:** HU-02
- **Patrón EARS:** Evento
- **Requisito:** CUANDO el usuario elige el formato de coordenadas DD, DMS, DDM o UTM, el sistema DEBE escribir las coordenadas de la marca en ese formato con datum WGS84.

```gherkin
Escenario esquema: RF-005 — Lima en cada formato
  Dado las coordenadas -12.0464, -77.0428
  Cuando el formato es «<formato>»
  Entonces la línea de coordenadas es «<texto>»

  Ejemplos:
    | formato | texto                          |
    | DD      | -12.04640, -77.04280           |
    | DMS     | 12°02'47.0"S 77°02'34.1"W      |
    | DDM     | 12°02.784'S 77°02.568'W        |
    | UTM     | 18L 277617 E 8667488 N         |
```

### RF-006: UTM fuera de su rango

- **Historia:** HU-02
- **Patrón EARS:** No deseado
- **Requisito:** SI el formato es UTM y la latitud está fuera de 80° S a 84° N, ENTONCES el sistema DEBE escribir las coordenadas en DD.

```gherkin
Escenario: RF-006 — foto en la Antártida
  Dado el formato UTM y la latitud -85.0
  Cuando se dibuja la marca
  Entonces las coordenadas aparecen en grados decimales
```

### RF-007: Fecha, hora y zona horaria

- **Historia:** HU-03
- **Patrón EARS:** Evento
- **Requisito:** CUANDO el usuario elige un formato de fecha predefinido o propio, el reloj de 12 o 24 horas, la zona horaria (del dispositivo o UTC) y si se muestra la zona, el sistema DEBE escribir la fecha de la marca con esas opciones.

```gherkin
Escenario: RF-007 — 12 horas en UTC con zona
  Dado el formato «dd/MM/yyyy HH:mm», reloj de 12 horas, zona UTC y mostrar zona activado
  Cuando se captura a las 19:30 UTC del 25/10/2026
  Entonces la fecha de la marca es «25/10/2026 07:30 PM UTC»
```

### RF-008: Patrón de fecha propio no válido

- **Historia:** HU-03
- **Patrón EARS:** No deseado
- **Requisito:** SI el usuario escribe un patrón de fecha propio no válido, ENTONCES el sistema DEBE avisarlo en Ajustes, conservar el formato anterior y, si un patrón no válido llega al motor, DEBE usar el formato por defecto.

```gherkin
Escenario: RF-008 — patrón con letras no permitidas
  Dado que el usuario escribe el patrón «yyyy-bb»
  Cuando confirma el patrón
  Entonces aparece el aviso «Patrón de fecha no válido»
  Y la marca sigue usando el formato anterior
```

### RF-009: Unidades

- **Historia:** HU-02
- **Patrón EARS:** Evento
- **Requisito:** CUANDO el usuario elige el sistema de unidades métrico o imperial, el sistema DEBE escribir la altitud y la precisión en metros o en pies.

```gherkin
Escenario: RF-009 — altitud en pies
  Dado el sistema imperial y una altitud de 154.0 m
  Cuando se dibuja la marca
  Entonces la línea de altitud muestra «505 ft»
```

### RF-010: Formato de dirección

- **Historia:** HU-01
- **Patrón EARS:** Evento
- **Requisito:** CUANDO el usuario elige el formato de dirección Completa, Corta, Ciudad y país o Solo lugar, el sistema DEBE escribir la dirección con los componentes de ese formato y, si faltan, DEBE usar la dirección completa.

```gherkin
Escenario esquema: RF-010 — formatos de dirección
  Dado la dirección «Av. Arequipa 123», «Lima», región «Lima», país «Perú»
  Cuando el formato es «<formato>»
  Entonces la dirección de la marca es «<texto>»

  Ejemplos:
    | formato         | texto                                 |
    | Corta           | Av. Arequipa 123, Lima                |
    | Ciudad y país   | Lima, Perú                            |
    | Solo lugar      | Lima                                  |
```

### RF-011: Rumbo

- **Historia:** HU-04
- **Patrón EARS:** Compuesto
- **Requisito:** MIENTRAS el campo rumbo esté activo y haya sensor de orientación, CUANDO se captura una foto, el sistema DEBE escribir el rumbo hacia el que mira la cámara en grados (0–359) con su punto cardinal, respecto al norte verdadero si hay coordenadas y al magnético si no, y DEBE anteponer «~» si la precisión del sensor es baja.

```gherkin
Escenario: RF-011 — rumbo con declinación
  Dado el rumbo magnético 210° y una declinación de 4° en la ubicación
  Cuando se captura una foto
  Entonces la marca muestra «Rumbo: 214° SO»
```

### RF-012: Sin sensor de rumbo

- **Historia:** HU-04
- **Patrón EARS:** No deseado
- **Requisito:** SI el dispositivo no tiene sensor para calcular el rumbo, ENTONCES el sistema DEBE omitir la línea de rumbo, registrar la degradación y DEBE indicar en Ajustes que no está disponible.

```gherkin
Escenario: RF-012 — sin magnetómetro
  Dado un dispositivo sin magnetómetro y el campo rumbo activo
  Cuando se captura una foto
  Entonces la marca no tiene línea de rumbo
  Y la captura termina con éxito
```

### RF-013: Precisión GPS

- **Historia:** HU-04
- **Patrón EARS:** Opcional
- **Requisito:** DONDE el campo precisión esté activo, el sistema DEBE escribir la precisión horizontal de la ubicación como «±N m» (o pies) cuando se conozca.

```gherkin
Escenario: RF-013 — precisión de 4 m
  Dado el campo precisión activo y una ubicación con precisión de 4.2 m
  Cuando se captura una foto
  Entonces la marca muestra «Precisión: ±4 m»
```

### RF-014: Proyecto y autor

- **Historia:** HU-04
- **Patrón EARS:** Opcional
- **Requisito:** DONDE el proyecto o el autor estén activos y no vacíos, el sistema DEBE escribirlos en la marca y, con la plantilla Etiqueta, DEBE usar el proyecto como título.

```gherkin
Escenario: RF-014 — etiqueta con proyecto
  Dado la plantilla Etiqueta, el proyecto «Puente Chilina» y el autor «J. Pérez»
  Cuando se captura una foto
  Entonces el título de la marca es «Puente Chilina» en color de acento
  Y aparece la línea «Autor: J. Pérez»
```

### RF-015: Contador de fotos

- **Historia:** HU-04
- **Patrón EARS:** Opcional
- **Requisito:** DONDE el contador esté activo, el sistema DEBE incrementar el contador del perfil activo en cada captura y escribirlo en la marca con cuatro dígitos («#0042»).

```gherkin
Escenario: RF-015 — foto número 42
  Dado el contador activo con valor 41
  Cuando se captura una foto
  Entonces la marca muestra «#0042»
  Y el contador del perfil queda en 42
```

### RF-016: Logo de empresa

- **Historia:** HU-05
- **Patrón EARS:** Evento
- **Requisito:** CUANDO el usuario elige una imagen como logo, el sistema DEBE copiarla al almacenamiento privado de la app y, con el logo activo, DEBE dibujarla junto al texto de la marca con el tamaño elegido (S, M, L).

```gherkin
Escenario: RF-016 — logo PNG
  Dado que el usuario elige «logo.png» de su galería y activa el logo con tamaño «M»
  Cuando se captura una foto
  Entonces el logo aparece a la izquierda del texto con una altura de tres líneas
  Y sigue disponible aunque el usuario borre la imagen original
```

### RF-017: Logo ilegible

- **Historia:** HU-05
- **Patrón EARS:** No deseado
- **Requisito:** SI el logo no se puede copiar o decodificar, ENTONCES el sistema DEBE informarlo en Ajustes o estampar sin logo, y DEBE registrar la degradación.

```gherkin
Escenario: RF-017 — logo dañado
  Dado un logo guardado que ya no se puede decodificar
  Cuando se captura una foto
  Entonces la foto se guarda con la marca sin logo
```

### RF-018: Logo y plantillas por configuración remota

- **Historia:** HU-05
- **Patrón EARS:** Estado
- **Requisito:** MIENTRAS la configuración remota desactive el logo o una plantilla, el sistema DEBE ocultar esa opción en Ajustes y DEBE estampar sin logo o con la plantilla Clásica.

```gherkin
Escenario: RF-018 — plantilla Banda desactivada en remoto
  Dado que la configuración remota no habilita la plantilla Banda y el perfil la tenía elegida
  Cuando se captura una foto
  Entonces la marca usa la plantilla Clásica
```

### RF-019: Etiquetas en el idioma del usuario

- **Historia:** HU-06
- **Patrón EARS:** Ubicuo
- **Requisito:** El sistema DEBE escribir las etiquetas de la marca (coordenadas, altitud, rumbo, precisión, autor y puntos cardinales) en el idioma de la app (español o inglés).

```gherkin
Escenario: RF-019 — app en inglés
  Dado que la app está en inglés y el rumbo es 214°
  Cuando se captura una foto
  Entonces la marca muestra «Heading: 214° SW»
```

### RF-020: Orden de los campos

- **Historia:** HU-06
- **Patrón EARS:** Evento
- **Requisito:** CUANDO el usuario reordena los campos en Ajustes (arrastrando o con las acciones de accesibilidad subir y bajar), el sistema DEBE dibujar las líneas de la marca en ese orden.

```gherkin
Escenario: RF-020 — coordenadas primero
  Dado que el usuario mueve «Coordenadas» por encima de «Fecha y hora»
  Cuando se dibuja la marca
  Entonces la primera línea son las coordenadas
```

### RF-021: Metadatos EXIF ampliados

- **Historia:** HU-07
- **Patrón EARS:** Evento
- **Requisito:** CUANDO se guarda una foto, el sistema DEBE escribir en sus metadatos la dirección (ImageDescription), la nota (UserComment), el autor (Artist), el rumbo (GPSImgDirection) y el proyecto y la nota en XMP, y DEBE leerlos de vuelta para la ficha de la foto.

```gherkin
Escenario: RF-021 — EXIF completo
  Dado una foto con dirección, nota «Fisura en viga», proyecto, autor y rumbo 214°
  Cuando se guarda la foto
  Entonces ImageDescription contiene la dirección
  Y UserComment contiene «Fisura en viga»
  Y GPSImgDirection vale 214 con referencia «T»
  Y la ficha de la foto puede leer proyecto, autor, nota, dirección y rumbo
```

### RF-022: Analítica de estilo

- **Historia:** HU-01
- **Patrón EARS:** Evento
- **Requisito:** CUANDO el usuario cambia la plantilla, el formato de coordenadas o activa el logo, el sistema DEBE registrar el evento «setting_toggled» con la clave «template», «coordinate_format» o «logo» y el valor elegido.

```gherkin
Escenario: RF-022 — plantilla registrada
  Dado que el usuario está en Ajustes
  Cuando elige la plantilla Banda
  Entonces se registra «setting_toggled» con «setting_key» = «template» y «setting_value» = «BAND»
```

## 5. Requisitos no funcionales

- **RNF-001 (Fidelidad):** visor, Ajustes y motor comparten la misma spec de layout pura para las cuatro plantillas (diferencia ≤ 2 % por la medición de texto de cada plataforma).
- **RNF-002 (Rendimiento):** el estampado con logo y cualquier plantilla añade menos de 150 ms a la captura en un dispositivo de gama media; el logo se submuestrea a su tamaño de dibujo.
- **RNF-003 (Pureza):** formateadores de coordenadas, fecha, unidades, dirección y rumbo en Kotlin puro sin dependencias, probados contra valores de referencia (UTM contra PROJ).
- **RNF-004 (Compatibilidad):** los campos nuevos del esquema se añaden sin renumerar; un archivo de la spec 011 se lee con los valores por defecto de esta spec.
- **RNF-005 (Batería):** el sensor de rumbo solo se escucha con la cámara visible y el campo rumbo activo.

## 6. Casos límite

- Sin campos activos: no se dibuja marca en ninguna plantilla (ni el logo solo).
- Proyecto vacío con la plantilla Etiqueta: sin título; la barra de acento se mantiene.
- Longitud 180° / −180° y latitud ±90°: DD/DMS/DDM correctos; UTM degrada a DD fuera de 80° S–84° N.
- Zonas UTM especiales de Noruega (32V) y Svalbard (31X, 33X, 35X, 37X).
- Rumbo 359.6° se redondea a 0° N.
- Patrón propio vacío: se usa el formato por defecto.
- Logo muy ancho (p. ej. 8:1): se limita al 40 % del ancho del lienzo.
- Texto negro con opacidad 0 sobre foto oscura: se permite (decisión del usuario); la plantilla Mínima añade sombra siempre.
- Contador por encima de 9999: se muestra con todos sus dígitos («#10000»).

## 7. Fuera de alcance

- F-25 Miniatura de mapa en la marca (Q-11, rechazada).
- MGRS y UPS (regiones polares) en coordenadas.
- Rediseño de Ajustes en pestañas, vista previa fija, perfiles con nombre, reinicio del contador y nombre de archivo con contador: especificación 016 (aquí los controles nuevos se añaden a la pantalla actual).
- Ficha completa de la galería con estos datos y «copiar coordenadas»: especificación 017 (aquí se escriben y se leen los metadatos).
- Quitar el fondo blanco del logo automáticamente: se recomienda PNG transparente.

## 8. Aclaraciones

| ID | Pregunta | Decisión | Fecha |
|----|----------|----------|-------|
| A-01 | ¿Dónde se guardan proyecto y nota en EXIF si no hay etiqueta estándar para el proyecto? | XMP propio (`geonotecam:project`, `geonotecam:note`) además de UserComment para la nota. | 2026-10-25 |
| A-02 | ¿El logo es por perfil o global? | Un logo global en almacenamiento privado; activarlo y su tamaño son por perfil. | 2026-10-25 |
| A-03 | ¿Cómo se dibujan los «iconos»? | Marcador geométrico del color de acento al inicio de cada línea, igual en Canvas y Compose (sin depender de fuentes de iconos). | 2026-10-25 |
| A-04 | ¿De dónde sale la declinación magnética? | Del adaptador de sensores (`GeomagneticField`) con las coordenadas de la captura; sin coordenadas se usa el rumbo magnético. | 2026-10-25 |
| A-05 | ¿Dónde se configuran estas opciones hasta la 016? | En nuevas secciones de la pantalla de Ajustes actual; la 016 las reubica en pestañas. | 2026-10-25 |
| A-06 | ¿El contador se incrementa aunque falle el guardado? | No: se reserva el número antes de estampar y solo se confirma si el guardado termina bien. | 2026-10-25 |

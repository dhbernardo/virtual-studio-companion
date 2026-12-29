# Especificación 012: Relación de aspecto fiel (WYSIWYG), resolución real y vista previa de marca fiel

> **Estado:** Aprobado
> **Creada:** 2026-10-25 · **Carpeta:** `specs/012-camera-aspect-ratio-wysiwyg/`
> **Aprobación:** por delegación expresa del propietario del producto (sesión del 2026-10-25). Origen: `docs/plan-2.0/README.md` §2 (hallazgos 1, 3 y 4) y §6, funcionalidades F-05, F-13 y F-16.

## 1. Contexto y objetivo

Hoy **el visor no muestra lo que se guarda**: la vista previa ocupa toda la pantalla (≈20:9) recortando la imagen, mientras la foto sale en 4:3 con más campo visual. La marca de agua del visor se dibuja con otro tamaño y otros márgenes que la estampada, y el motor reduce en silencio toda foto de más de 4096 px, de modo que los teléfonos de 50 MP pierden tres cuartas partes de sus píxeles.

Cuando esta funcionalidad esté hecha, el usuario elegirá 4:3, 16:9, 1:1 o Full y verá exactamente el encuadre que se guardará, con la marca de agua en el mismo lugar y con las mismas proporciones; la foto se guardará a la resolución real elegida y con la calidad JPEG elegida, reduciéndose solo si falta memoria y avisando de ello.

## 2. Actores

- **Técnico de campo:** documenta evidencias y necesita que la foto contenga exactamente lo que encuadró.
- **Usuario con teléfono de gama alta:** espera aprovechar los megapíxeles de su sensor.
- **Usuario con teléfono de gama baja:** necesita que la app no se cierre por falta de memoria.

## 3. Historias de usuario

- **HU-01 (P1):** Como técnico de campo, quiero elegir la relación de aspecto y ver en el visor exactamente lo que se guardará, para no llevarme sorpresas al revisar las fotos.
- **HU-02 (P1):** Como usuario, quiero que la marca del visor sea idéntica a la que queda en la foto, para colocar el encuadre sin tapar lo importante.
- **HU-03 (P1):** Como usuario de gama alta, quiero que la foto use la resolución real elegida y la calidad JPEG elegida, para no perder detalle.
- **HU-04 (P2):** Como usuario de gama baja, quiero que la app guarde la foto aunque falte memoria, para no perder la evidencia.

## 4. Requisitos funcionales

### RF-001: Selección de la relación de aspecto

- **Historia:** HU-01
- **Patrón EARS:** Evento
- **Requisito:** CUANDO el usuario elige 4:3, 16:9, 1:1 o Full en la cámara, el sistema DEBE ajustar el visor a esa proporción y mostrar bandas negras en la zona que no se guardará.

```gherkin
Escenario: RF-001 — pasar a 1:1
  Dado que la cámara está en 4:3
  Cuando el usuario elige 1:1
  Entonces el visor muestra un cuadrado centrado con bandas negras arriba y abajo
```

### RF-002: Foto con el mismo encuadre que el visor

- **Historia:** HU-01
- **Patrón EARS:** Universal
- **Requisito:** El sistema DEBE guardar la foto con la misma proporción y el mismo campo visual que muestra el visor, con una diferencia de proporción no mayor del 1 %.

```gherkin
Escenario: RF-002 — 16:9 vertical
  Dado que la relación es 16:9 y el teléfono está en vertical
  Cuando el usuario captura una foto
  Entonces la foto guardada mide 9:16 (alto mayor que ancho) con un error de proporción menor del 1 %
  Y contiene el mismo campo visual que el visor
```

### RF-003: Modo Full

- **Historia:** HU-01
- **Patrón EARS:** Opcional
- **Requisito:** DONDE el usuario elija Full, el sistema DEBE usar como proporción de la foto la del área del visor en pantalla.

```gherkin
Escenario: RF-003 — Full en una pantalla 20:9
  Dado un teléfono cuyo visor ocupa 1080 × 2400 px
  Cuando el usuario elige Full y captura
  Entonces la foto tiene proporción 9:20 con un error menor del 1 %
```

### RF-004: Última relación recordada

- **Historia:** HU-01
- **Patrón EARS:** Evento
- **Requisito:** CUANDO se abre la cámara, el sistema DEBE aplicar la última relación de aspecto elegida por el usuario.

```gherkin
Escenario: RF-004 — reabrir la app
  Dado que el usuario eligió 16:9 y cerró la app
  Cuando vuelve a abrir la cámara
  Entonces el visor está en 16:9
```

### RF-005: Aviso de recorte

- **Historia:** HU-01
- **Patrón EARS:** Estado
- **Requisito:** MIENTRAS la relación elegida no sea 4:3, el sistema DEBE indicar junto al selector que es un recorte del sensor con menos megapíxeles que 4:3.

```gherkin
Escenario: RF-005 — aviso en 1:1
  Dado que la relación es 1:1
  Cuando el usuario mira el selector
  Entonces ve el aviso «Recorte del sensor: menos megapíxeles que 4:3»
```

### RF-006: Fallo al cambiar la relación

- **Historia:** HU-01
- **Patrón EARS:** No deseado
- **Requisito:** SI la cámara no puede aplicar la relación elegida, ENTONCES el sistema DEBE mantener la relación anterior en el visor, informar al usuario con un mensaje y registrar el fallo.

```gherkin
Escenario: RF-006 — dispositivo que rechaza 16:9
  Dado que la cámara está en 4:3
  Y el dispositivo rechaza la configuración 16:9
  Cuando el usuario elige 16:9
  Entonces el visor sigue en 4:3
  Y aparece el mensaje «No se pudo cambiar la relación de aspecto»
```

### RF-007: Resolución de captura elegida

- **Historia:** HU-03
- **Patrón EARS:** Universal
- **Requisito:** El sistema DEBE capturar con la resolución elegida en las preferencias de cámara (máxima real del sensor, alta ≈12 MP o media ≈8 MP) y DEBE conservarla al estampar, sin un tope fijo de tamaño.

```gherkin
Escenario: RF-007 — sensor de 50 MP en resolución máxima
  Dado un teléfono con sensor de 8160 × 6120 px y memoria suficiente
  Y la resolución está en «máxima» con relación 4:3
  Cuando el usuario captura
  Entonces la foto guardada mide 6120 × 8160 px en vertical
```

### RF-008: Calidad JPEG elegida

- **Historia:** HU-03
- **Patrón EARS:** Universal
- **Requisito:** El sistema DEBE comprimir la foto final con la calidad JPEG elegida en las preferencias de cámara (85, 92 o 97).

```gherkin
Escenario: RF-008 — calidad 97
  Dado que la calidad JPEG elegida es 97
  Cuando el usuario captura
  Entonces la foto se comprime con calidad 97
```

### RF-009: Memoria insuficiente para la resolución completa

- **Historia:** HU-04
- **Patrón EARS:** No deseado
- **Requisito:** SI la memoria disponible no alcanza para estampar la foto a resolución completa, ENTONCES el sistema DEBE reducir la resolución lo mínimo necesario, guardar la foto e informar al usuario una sola vez de que se redujo.

```gherkin
Escenario: RF-009 — gama baja con 50 MP
  Dado un teléfono con 256 MB de memoria disponible para la app y una foto de 50 MP
  Cuando el usuario captura por primera vez
  Entonces la foto se guarda a la mitad de lado
  Y aparece una vez el aviso «Foto guardada a menor resolución por memoria disponible»
  Y en la siguiente captura reducida no vuelve a aparecer
```

### RF-010: Fallo de memoria aun reduciendo

- **Historia:** HU-04
- **Patrón EARS:** No deseado
- **Requisito:** SI el estampado falla por memoria incluso tras reducir la resolución, ENTONCES el sistema DEBE mostrar un error de captura, registrar el fallo y seguir funcionando.

```gherkin
Escenario: RF-010 — memoria agotada
  Dado que el estampado lanza un error de memoria
  Cuando el usuario captura
  Entonces ve el mensaje de error de captura
  Y la cámara sigue disponible
```

### RF-011: Vista previa de marca fiel

- **Historia:** HU-02
- **Patrón EARS:** Universal
- **Requisito:** El sistema DEBE dibujar la marca de agua del visor con las mismas líneas, posición, márgenes y tamaño relativo al lado menor que la marca estampada, con una diferencia de tamaño no mayor del 2 %.

```gherkin
Escenario: RF-011 — mismas proporciones en visor y foto
  Dado una marca con fecha, coordenadas y nota en la esquina inferior izquierda
  Cuando se calcula la marca para el visor de 1080 × 1440 px y para la foto de 3000 × 4000 px
  Entonces ambas tienen las mismas tres líneas
  Y la tarjeta ocupa la misma fracción del ancho y del alto con un error menor del 2 %
```

### RF-012: Vista previa con el teléfono en horizontal

- **Historia:** HU-02
- **Patrón EARS:** Estado
- **Requisito:** MIENTRAS el teléfono esté en horizontal, el sistema DEBE dibujar la marca del visor girada y en la esquina en la que quedará en la foto horizontal.

```gherkin
Escenario: RF-012 — horizontal con marca inferior izquierda
  Dado que la marca está en la esquina inferior izquierda
  Cuando el usuario gira el teléfono a horizontal
  Entonces la marca del visor aparece en la esquina inferior izquierda tal como la ve el usuario, legible en horizontal
```

### RF-013: Analítica de la relación de aspecto

- **Historia:** HU-01
- **Patrón EARS:** Evento
- **Requisito:** CUANDO el usuario cambia la relación de aspecto, el sistema DEBE registrar el evento «aspect_ratio_changed» con la relación elegida.

```gherkin
Escenario: RF-013 — evento al elegir 16:9
  Dado que la cámara está en 4:3
  Cuando el usuario elige 16:9
  Entonces se registra «aspect_ratio_changed» con «ratio» = «RATIO_16_9»
```

## 5. Requisitos no funcionales

- **RNF-001 (Rendimiento):** el cambio de relación reconfigura la cámara en menos de 1 s en un dispositivo de gama media, sin recrear la pantalla.
- **RNF-002 (Memoria):** el estampado nunca reserva más del 80 % de la memoria disponible para la app.
- **RNF-003 (Rendimiento):** la vista previa de la marca no analiza fotogramas; solo se recalcula al cambiar la configuración, los datos o cada segundo por la hora.

## 6. Casos límite

- La cámara aún no está vinculada cuando se elige una relación: se guarda la preferencia y se aplica al vincular.
- Cambio de lente con una relación distinta de 4:3: se conserva la relación.
- Foto sin rectángulo de recorte (dispositivo que no lo informa): se usa la imagen completa.
- Rectángulo de recorte fuera de los límites de la imagen: se acota a la imagen.
- Visor de tamaño cero al elegir Full (aún sin medir): se usa 9:16 hasta que haya medida.
- Ninguna línea de marca activa: no se dibuja tarjeta ni en el visor ni en la foto.
- Memoria disponible desconocida (0): se asume que no hace falta reducir y se protege con la captura del error de memoria (RF-010).

## 7. Fuera de alcance

- Elegir la resolución y la calidad JPEG desde Ajustes > Cámara: especificación 016 (aquí se respetan los valores guardados en preferencias).
- Plantillas, estilos y campos nuevos de la marca: especificación 015.
- HDR y modo noche por extensiones de CameraX (Q-16): evaluación posterior a 2.0.
- Grabación de vídeo.
- Copia original sin marca (Q-05: no).

## 8. Aclaraciones

| ID | Pregunta | Decisión | Fecha |
|----|----------|----------|-------|
| A-01 | ¿Qué fuente usa la marca para que visor y foto coincidan? | La sans y la monoespaciada por defecto del sistema en negrita en ambos lados (Typeface por defecto en Canvas y `FontFamily.Default` en Compose), que en Android son la misma fuente. | 2026-10-25 |
| A-02 | ¿Dónde se calcula el «layout» de la marca? | En Kotlin puro en `:core:model` (líneas y geometría), compartido por el motor y el visor; cada lado aporta su medidor de texto. | 2026-10-25 |
| A-03 | ¿Qué es «resolución alta» y «media» para 16:9? | Alta: límite 4000×3000 (4:3) y 4608×2592 (16:9); media: 3264×2448 (4:3) y 3840×2160 (16:9); se toma la más cercana inferior. | 2026-10-25 |
| A-04 | ¿«Informar una vez» es por sesión o para siempre? | Para siempre: una bandera en las preferencias de cámara. | 2026-10-25 |
| A-05 | ¿Cómo viaja la calidad JPEG al motor sin acoplarlo a las preferencias? | Opciones de renderizado puras (`RenderOptions`) con valor por defecto, como parámetro opcional del puerto `WatermarkEngine`. | 2026-10-25 |

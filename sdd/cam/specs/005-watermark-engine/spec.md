# Especificación: 005-watermark-engine

## 1. Resumen Ejecutivo y Contexto
La funcionalidad **005-watermark-engine** constituye el núcleo de procesamiento visual de **GeoNote Cam**, encargado de recibir la imagen fotográfica capturada en memoria (`CapturedPhoto`) y estampar sobre sus píxeles una marca de agua gráfica vectorial nítida y profesional conteniendo metadatos contextuales (fecha/hora, dirección postal, coordenadas GPS desglosadas, altitud y notas personalizadas).

El motor se implementa en `:core:watermark` utilizando las APIs nativas de renderizado `android.graphics.Canvas` y `Paint`, ejecutándose estrictamente en hilos de cómputo dedicados (`Dispatchers.Default`) para evitar cualquier impacto en el hilo principal de la interfaz. Cuenta con un sistema de **escalado proporcional dinámico** que ajusta automáticamente los tamaños de fuente, paddings y radios de esquinas en función de los megapíxeles de la cámara, garantizando una estética uniforme tanto en sensores de 12 MP como de 50 MP, y encapsula la tarjeta de información con esquinas redondeadas y fondo semi-transparente para maximizar el contraste.

### Usuarios y Actores
- **Fotógrafo / Usuario en Terreno:** Requiere que sus fotos contengan evidencia inalterable y perfectamente legible sobre la imagen misma.
- **Caso de Uso de Captura y Guardado (Orquestador):** Pasa el `CapturedPhoto` junto con `WatermarkMetadata` y `WatermarkConfig`, y recibe un `WatermarkedPhoto` comprimido en JPEG al 95%.

### Historias de Usuario
- **HU-01:** Como usuario en terreno, quiero que los textos de fecha, dirección y notas sean perfectamente legibles sin importar si la foto es clara, oscura o con fondos complejos.
- **HU-02:** Como usuario con un teléfono de alta gama o gama media, quiero que la marca de agua mantenga el mismo tamaño visual relativo sin verse diminuta en fotos de 48 MP ni gigante en fotos de menor resolución.
- **HU-03:** Como usuario en terreno, quiero que la marca de agua se oriente correctamente según el ángulo en que sostuve el teléfono al tomar la foto (vertical u horizontal).

---

## 2. Requisitos Funcionales (EARS + Criterios de Aceptación)

### RF-001: Renderizado Matricial y Vectorial en Background (Canvas/Paint)
- **Tipo EARS:** State-driven
- **Definición:** MIENTRAS se procese una captura de foto, el sistema DEBE decodificar el buffer de imagen (`ByteArray`), instanciar un `Canvas` sobre una copia mutable del `Bitmap`, renderizar vectorialmente la tarjeta de marca de agua en `Dispatchers.Default`, y comprimir el resultado final a JPEG con calidad 95% sin bloquear el hilo principal de la interfaz.
- **Criterios de Aceptación (Gherkin):**
  - **DADO QUE** se recibe un `CapturedPhoto` válido y metadatos de contexto
  - **CUANDO** se invoca el motor de marca de agua
  - **ENTONCES** el procesamiento debe ejecutarse íntegramente en `Dispatchers.Default`
  - **Y** debe entregar un `WatermarkedPhoto` conteniendo los bytes JPEG de la imagen resultante con calidad de compresión del 95%
  - **Y** el tiempo de renderizado para una imagen de 12 MP no debe superar los 600 ms en dispositivos de gama media.

### RF-002: Escalado Tipográfico Proporcional según Resolución
- **Tipo EARS:** Ubiquitous
- **Definición:** El sistema DEBE calcular el tamaño de la tipografía, márgenes, interlineado y radio de curvatura de la tarjeta proporcionalmente al ancho de la imagen capturada (usando una resolución de referencia de 1080 px de ancho), garantizando idéntico impacto visual en cualquier resolución de sensor.
- **Criterios de Aceptación (Gherkin):**
  - **DADO QUE** se procesa una imagen A de 1080 px de ancho y una imagen B de 4320 px de ancho (4x)
  - **CUANDO** se calcula la escala de renderizado
  - **ENTONCES** el tamaño de texto (`Paint.textSize`) y paddings aplicados a la imagen B deben ser 4 veces mayores que en la imagen A
  - **Y** la proporción visual ocupada por la tarjeta respecto al lienzo total debe ser idéntica en ambas fotos.

### RF-003: Estampado Condicional y Formateo de Metadatos (con Altitud)
- **Tipo EARS:** Event-driven
- **Definición:** CUANDO se renderice la marca de agua, el sistema DEBE evaluar los flags de `WatermarkConfig` e incluir exclusivamente las líneas activadas:
  1. Fecha y hora formateada según el patrón configurado (ej. `yyyy-MM-dd HH:mm:ss`).
  2. Dirección resuelta (o coordenadas formateadas en caso de fallback).
  3. Coordenadas GPS numéricas (Latitud y Longitud, con precisión si está disponible).
  4. Altitud formateada (ej. `Alt: 154 m` o `154 msnm`) SI `isAltitudeEnabled = true` y las coordenadas contienen altitud no nula. Si no hay altitud o está deshabilitada, se omite limpiamente.
  5. Nota personalizada si no se encuentra en blanco.
- **Criterios de Aceptación (Gherkin):**
  - **DADO QUE** `isLocationEnabled = false`, `isAltitudeEnabled = false` e `isNoteEnabled = true` en la configuración
  - **CUANDO** el motor genera la marca de agua
  - **ENTONCES** la tarjeta debe contener únicamente la fecha/hora y la nota personalizada
  - **Y** la dirección, coordenadas GPS y altitud deben omitirse, reduciendo dinámicamente el alto del cuadro semi-transparente.

### RF-004: Estilo Visual de Contraste (Tarjeta con Esquinas Redondeadas y Sombra)
- **Tipo EARS:** Ubiquitous
- **Definición:** El sistema DEBE dibujar un fondo semi-transparente rectangular con esquinas redondeadas (`#80000000` por defecto) detrás de las líneas de texto, y aplicar una sombra sutil a la tipografía mediante `Paint.setShadowLayer`, asegurando legibilidad absoluta sobre cualquier fondo fotográfico.
- **Criterios de Aceptación (Gherkin):**
  - **DADO QUE** la imagen capturada contiene zonas blancas de alta luminosidad (ej. cielo nublado o nieve)
  - **CUANDO** se estampa la marca de agua
  - **ENTONCES** el texto blanco debe contrastar nítidamente gracias al fondo oscuro semi-transparente y su sombra perimetral.

### RF-005: Posicionamiento Configurable de Marca de Agua
- **Tipo EARS:** Event-driven
- **Definición:** CUANDO se configure la posición de la marca de agua (`WatermarkPosition`), el sistema DEBE posicionar la tarjeta en la esquina designada (`BOTTOM_LEFT`, `BOTTOM_RIGHT`, `TOP_LEFT`, `TOP_RIGHT`) aplicando los márgenes de seguridad respecto a los bordes de la imagen.
- **Criterios de Aceptación (Gherkin):**
  - **DADO QUE** la posición configurada es `BOTTOM_LEFT` (esquina inferior izquierda)
  - **CUANDO** se calcula la posición de dibujo
  - **ENTONCES** la tarjeta debe ubicarse en la coordenada `(margin, imageHeight - cardHeight - margin)`.

### RF-006: Orientación Coherente con Rotación Física
- **Tipo EARS:** State-driven
- **Definición:** MIENTRAS la foto haya sido capturada con un ángulo de rotación física (0°, 90°, 180°, 270°), el sistema DEBE orientar el lienzo o la tarjeta de modo que el texto quede alineado horizontalmente con la lectura humana natural según la postura en que se tomó la fotografía.
- **Criterios de Aceptación (Gherkin):**
  - **DADO QUE** el usuario tomó la foto en horizontal derecha (90°)
  - **CUANDO** se estampa la marca de agua
  - **ENTONCES** el texto debe leerse de izquierda a derecha al visualizar la foto en modo horizontal.

### RF-007: Manejo Seguro de Memoria y Prevención de OutOfMemoryError
- **Tipo EARS:** Unwanted event
- **Definición:** SI el sistema procesa una imagen de resolución extrema que exceda el umbral seguro de memoria, el sistema DEBE aplicar submuestreo preventivo (`inSampleSize`) acotando la dimensión máxima a 4096 px en el eje mayor, y SI ocurre un fallo residual de asignación (`OutOfMemoryError`), ENTONCES DEBE liberar bitmaps asignados (`bitmap.recycle()`) y retornar un `AppResult.Error(WatermarkError.OutOfMemory)` sin provocar el cierre forzado de la aplicación.
- **Criterios de Aceptación (Gherkin):**
  - **DADO QUE** se recibe una imagen de ultra alta resolución (ej. 48 MP o superior)
  - **CUANDO** se calcula la asignación de memoria para el Bitmap mutable
  - **ENTONCES** debe aplicarse decodificación eficiente y acotada previniendo el colapso del heap
  - **Y** en caso de `OutOfMemoryError` retornar `AppResult.Error(WatermarkError.OutOfMemory)` limpiando referencias a buffers de imagen.

### RF-008: Aislamiento de Dominio e Implementación de Adaptador `WatermarkEngine`
- **Tipo EARS:** Ubiquitous
- **Definición:** El sistema DEBE implementar en `:core:watermark` la interfaz abstracta `WatermarkEngine` (definida en el módulo puro `:core:model`), interactuando exclusivamente con los modelos y Value Objects de `:core:model` (`CapturedPhoto`, `WatermarkedPhoto`, `WatermarkConfig`, `WatermarkMetadata`) y confinando totalmente las APIs gráficas (`Bitmap`, `Canvas`, `Paint`) a `:core:watermark`.
- **Criterios de Aceptación (Gherkin):**
  - **DADO QUE** un caso de uso requiere estampar una imagen
  - **CUANDO** se compila el módulo de dominio
  - **ENTONCES** no debe existir ninguna dependencia de `android.graphics.*`
  - **Y** los datos de entrada y salida deben ser modelos inmutables basados en `ByteArray` (`CapturedPhoto` y `WatermarkedPhoto`).

---

## 3. Requisitos No Funcionales (RNF)

- **RNF-001 (Rendimiento de Procesamiento):** El tiempo total de estampado y compresión JPEG no debe superar los 800 ms para fotos de hasta 16 MP en dispositivos con procesadores Snapdragon de serie 6 o equivalente.
- **RNF-002 (Calidad de Compresión):** La compresión final debe mantener `quality = 95`, preservando la nitidez de los bordes del texto y la calidad fotográfica original sin artefactos de compresión perceptibles.
- **RNF-003 (Gestión de Recursos e Hilos):** Prohibido terminantemente ejecutar el dibujo o compresión de bitmaps en `Dispatchers.Main`. Todo el pipeline debe correr en `Dispatchers.Default` (para operaciones intensivas de CPU) o `Dispatchers.IO` (si involucra lectura/escritura de streams).

---

## 4. Casos Límite (Edge Cases)

- **Foto con relación de aspecto inusual:** Fotos ultra-panorámicas (21:9) o cuadradas (1:1); la tarjeta debe adaptarse sin desbordar los límites del lienzo.
- **Nota personalizada multi-línea o dirección extensa:** Si la nota o la dirección postal resuelta exceden el ancho disponible de la tarjeta, el motor debe aplicar salto de línea automático (*word wrap*) con una cota máxima de 3 líneas y truncamiento con elipsis si excede.
- **Desactivación de todos los campos visibles:** Si `isDateTimeEnabled`, `isLocationEnabled`, `isCoordinatesEnabled` e `isNoteEnabled` son todos `false`, el motor debe omitir completamente el renderizado de la tarjeta y entregar la imagen comprimida sin banner.
- **Normalización de lente frontal:** El buffer de imagen proveniente de cámara frontal debe compensar la inversión horizontal antes de estampar la marca para que los textos nunca se rendericen espejados.
- **Metadatos nulos:** Coordenadas o dirección nulos (ej. si el usuario no concedió permisos de GPS); el motor debe omitir los renglones correspondientes sin imprimir valores `"null"`.
- **Rotación invertida (180°):** Manejo adecuado de captura con el teléfono boca abajo (`CameraOrientation.PORTRAIT_180`).

---

## 5. Fuera de Alcance (No-Go Zones)

- **NO se incluye:** Inserción de códigos QR o logotipos vectoriales SVG personalizados (reservado para futuras versiones de GeoNote Cam).
- **NO se incluye:** Filtros de color fotográficos o edición de tono, brillo o saturación sobre la imagen.
- **NO se incluye:** Firma digital criptográfica sobre los píxeles de la foto.
- **NO se incluye:** Escritura directa en MediaStore (esto corresponde a `specs/006-photo-storage`).

---

## 6. Criterios de Finalización (Definition of Done)

- [ ] Modelos de dominio `WatermarkedPhoto`, `WatermarkPosition` y `WatermarkError` incorporados en `:core:model` sin dependencias de Android.
- [ ] Puerto `WatermarkEngine` definido en dominio operando sobre `CapturedPhoto` y `WatermarkedPhoto`.
- [ ] Módulo `:core:watermark` implementado con `Canvas` y `Paint` en `Dispatchers.Default`.
- [ ] Algoritmo de escalado proporcional por resolución validado con pruebas unitarias sobre múltiples anchos (1080p, 4K).
- [ ] Soporte de saltos de línea para notas largas validado.
- [ ] `FakeWatermarkEngine` creado en `:core:testing` para pruebas de integración de la cámara sin dependencias de Android Graphics.
- [ ] Suite de pruebas unitarias (`./gradlew :core:watermark:testDebugUnitTest`) pasando en verde.
- [ ] Verificación de linter (`./gradlew ktlintCheck`) limpia.

---

## 7. Registro de Dudas y Aclaraciones

| ID | Pregunta / Decisión | Alternativa Seleccionada | Justificación |
|---|---|---|---|
| A-01 | ¿Cómo calcular el tamaño tipográfico de la marca de agua? | **Escalado proporcional dinámico** basado en el ancho de la foto. | Garantiza idéntica proporción visual relativa en cualquier resolución de cámara (desde 1080p hasta 50 MP). |
| A-02 | ¿Qué estilo visual debe tener la caja de información? | **Tarjeta redondeada con fondo semi-transparente (#80000000) y sombra en texto**. | Ofrece legibilidad absoluta sobre cualquier fondo fotográfico (claro, oscuro o saturado). |
| A-03 | ¿Qué formato de entrega debe producir el motor? | **Modelo inmutable `WatermarkedPhoto` con `ByteArray` en JPEG (calidad 95%)**. | Desacopla el motor de la persistencia final y permite manipular los datos sin retener bitmaps en memoria gráfica. |

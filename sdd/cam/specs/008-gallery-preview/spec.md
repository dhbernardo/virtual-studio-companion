# Especificación: 008-gallery-preview

## 1. Resumen Ejecutivo y Contexto
La funcionalidad **008-gallery-preview** completa la experiencia integral de captura y verificación de **GeoNote Cam**, permitiendo al usuario inspeccionar de forma inmediata la calidad del estampado, los metadatos y el encuadre de sus fotografías sin abandonar la fluidez de la aplicación.

Se compone de un componente de acceso rápido reactivo (botón miniatura circular en la esquina inferior del visor de la cámara) y una pantalla dedicada de previsualización inmersiva a pantalla completa (`PhotoPreviewScreen`) construida en Jetpack Compose. Esta pantalla ofrece navegación fluida, gestos multitáctiles de pellizco para zoom (*pinch-to-zoom*) y desplazamiento (*pan*), visualización desglosada de metadatos mediante una hoja inferior modal (`ModalBottomSheet`), capacidad de compartir la fotografía directamente a través del selector nativo del sistema operativo (`Intent.ACTION_SEND`) y opción de eliminación física con diálogo de confirmación.

### Usuarios y Actores
- **Fotógrafo / Inspector en Terreno:** Necesita verificar que la dirección, fecha y coordenadas hayan quedado nítidas y correctas sobre la imagen antes de retirarse del lugar de la inspección.
- **Aplicaciones Externas (WhatsApp, Correo, Almacenamiento en la Nube):** Reciben la imagen mediante el selector estándar de compartir de Android.

### Historias de Usuario
- **HU-01:** Como usuario, quiero ver una miniatura de la última foto tomada en la esquina de la cámara para saber que se guardó correctamente sin salir del visor.
- **HU-02:** Como usuario, quiero tocar la miniatura para abrir la foto a pantalla completa y hacer zoom sobre la marca de agua para verificar los textos con detalle.
- **HU-03:** Como usuario, quiero compartir la foto directamente por correo o mensajería con un solo toque desde el visor de previsualización.
- **HU-04:** Como usuario, quiero ver una ficha técnica detallada con las coordenadas, dirección, fecha y peso en megabytes de la foto.
- **HU-05:** Como usuario, quiero poder borrar la foto si quedó movida o con datos incorrectos antes de continuar.

---

## 2. Requisitos Funcionales (EARS + Criterios de Aceptación)

### RF-001: Miniatura Reactiva en el Visor de Cámara
- **Tipo EARS:** State-driven
- **Definición:** MIENTRAS se complete el guardado de una fotografía, el sistema DEBE actualizar de manera reactiva la miniatura circular situada en la esquina inferior del visor de la cámara, mostrando la última foto capturada sin reiniciar el stream de CameraX.
- **Criterios de Aceptación (Gherkin):**
  - **DADO QUE** el usuario captura y guarda exitosamente una foto
  - **CUANDO** el flujo de guardado finaliza
  - **ENTONCES** el botón de miniatura en la pantalla de cámara debe actualizarse mostrando la imagen recién capturada
  - **Y** el visor de la cámara debe permanecer activo y listo para el siguiente disparo.

### RF-002: Previsualización a Pantalla Completa (PhotoPreviewScreen)
- **Tipo EARS:** Event-driven
- **Definición:** CUANDO el usuario presione la miniatura de la última foto capturada, el sistema DEBE navegar a la pantalla `PhotoPreviewScreen`, desplegando la imagen a pantalla completa con fondo negro inmersivo y barra de herramientas superior e inferior semitransparentes.
- **Criterios de Aceptación (Gherkin):**
  - **DADO QUE** existe al menos una foto capturada en la sesión
  - **CUANDO** el usuario toca la miniatura
  - **ENTONCES** se transiciona a `PhotoPreviewScreen` mostrando la fotografía completa en alta fidelidad
  - **Y** un botón de retorno en la barra superior o el botón físico/gesto de atrás del sistema Android (`BackHandler`) permite regresar al visor de la cámara sin salir de la aplicación.

### RF-003: Gestos Multitáctiles de Zoom y Paneo (Pinch-to-Zoom)
- **Tipo EARS:** State-driven
- **Definición:** MIENTRAS la fotografía esté visible en la pantalla de previsualización, el sistema DEBE responder a gestos multitáctiles de pellizco permitiendo ampliar la imagen desde 1.0x hasta un máximo de 4.0x, y permitir el paneo con arrastre dentro de los límites del factor de ampliación.
- **Criterios de Aceptación (Gherkin):**
  - **DADO QUE** la foto se muestra a escala original (1.0x)
  - **CUANDO** el usuario realiza un gesto de pellizco hacia afuera (*pinch-out*)
  - **ENTONCES** la imagen debe ampliarse suavemente siguiendo los dedos del usuario
  - **Y** un doble toque (*double-tap*) debe alternar entre 1.0x y 2.5x
  - **Y** al reducir a 1.0x la imagen debe reajustarse automáticamente al centro.

### RF-004: Compartir Fotografía mediante Intent Nativo (`ACTION_SEND`)
- **Tipo EARS:** Event-driven
- **Definición:** CUANDO el usuario presione el botón de compartir, el sistema DEBE crear e invocar un `Intent(Intent.ACTION_SEND)` con `type = "image/jpeg"` y la `Uri` pública o de `FileProvider`, abriendo la hoja de selección de aplicaciones de Android (*Android ShareSheet*).
- **Criterios de Aceptación (Gherkin):**
  - **DADO QUE** la foto está cargada en el visor
  - **CUANDO** se pulsa el icono de compartir
  - **ENTONCES** se despliega la ventana nativa de compartir del sistema operativo
  - **Y** la URI de la imagen cuenta con permisos temporales de lectura (`FLAG_GRANT_READ_URI_PERMISSION`).

### RF-005: Ficha de Detalles y Metadatos en Hoja Modal (ModalBottomSheet)
- **Tipo EARS:** Event-driven
- **Definición:** CUANDO el usuario presione el botón de información ("Detalles"), el sistema DEBE desplegar una hoja inferior modal (`ModalBottomSheet`) con los metadatos desglosados: Fecha y hora exacta, Dirección postal resuelta, Coordenadas GPS (Latitud, Longitud, Altitud y Precisión), Dimensiones en píxeles y tamaño en disco (MB/KB).
- **Criterios de Aceptación (Gherkin):**
  - **DADO QUE** la foto contiene metadatos registrados
  - **CUANDO** el usuario presiona el botón de información
  - **ENTONCES** se abre la hoja modal inferior con los datos estructurados en filas legibles con iconos temáticos M3
  - **Y** todos los textos provienen de `strings.xml`.

### RF-006: Eliminación Física de Fotografía con Diálogo de Confirmación y Scoped Storage
- **Tipo EARS:** Event-driven
- **Definición:** CUANDO el usuario presione el botón de eliminar, el sistema DEBE desplegar un diálogo modal de confirmación y, si el usuario confirma: en dispositivos con Android 10+ (API 29+) DEBE solicitar la autorización del sistema operativo mediante `IntentSender` (`RecoverableSecurityException` en API 29 o `MediaStore.createDeleteRequest` en API 30+) si la foto reside en MediaStore; y tras la aprobación del usuario (o de forma directa si es almacenamiento privado), eliminar físicamente el registro y el archivo en disco, retornando inmediatamente al visor de la cámara.
- **Criterios de Aceptación (Gherkin):**
  - **DADO QUE** el usuario está visualizando una foto guardada
  - **CUANDO** presiona el icono de papelera y confirma en el diálogo (incluyendo el diálogo nativo de sistema en API 29+)
  - **ENTONCES** el archivo debe borrarse del dispositivo
  - **Y** la interfaz debe regresar a la cámara actualizando la miniatura a la foto previa o vacía.

### RF-007: Observabilidad y Telemetría de Previsualización y Galería
- **Tipo EARS:** Ubiquitous
- **Definición:** El sistema DEBE registrar la visualización de la pantalla `photo_preview` mediante `AnalyticsTracker.trackScreenView("photo_preview")`, DEBE registrar eventos de analítica para compartir (`photo_shared`) y eliminación (`photo_deleted`), y DEBE registrar cualquier excepción no fatal en `CrashReporter.recordException` ante fallos de carga o eliminación.
- **Criterios de Aceptación (Gherkin):**
  - **DADO QUE** el usuario abre la pantalla de previsualización
  - **CUANDO** se compone e inicializa el ViewModel
  - **ENTONCES** se registra `trackScreenView("photo_preview")`
  - **Y** al compartir una foto se emite el evento `photo_shared` con el parámetro `photo_uri`
  - **Y** al confirmar y completar la eliminación se emite el evento `photo_deleted` con el parámetro `photo_uri`
  - **Y** si ocurre un fallo al eliminar o cargar la foto, se reporta la excepción a `CrashReporter.recordException`.

### RF-008: Decodificación Optimizada, Multi-Esquema y Robustez de Bitmaps en Componentes Visuales
- **Tipo EARS:** State-driven
- **Definición:** MIENTRAS el sistema cargue y renderice imágenes en componentes de interfaz de usuario (`PhotoThumbnailButton` y `ZoomableImage`), el sistema DEBE realizar una decodificación asíncrona optimizada en segundo plano (`Dispatchers.IO`) aplicando submuestreo (`inSampleSize`) calculado mediante lectura previa de límites (`inJustDecodeBounds = true`), garantizando compatibilidad total tanto con URIs de MediaStore (`content://` vía `FileDescriptor`) como con archivos locales y resguardo privado (`file://` o rutas absolutas vía `File`). SI la decodificación falla o el archivo no existe, el sistema DEBE manejar el error limpiamente sin colapsar la app y `ZoomableImage` DEBE mostrar un estado visual de error o reintento en lugar de un indicador de carga infinito.
- **Criterios de Aceptación (Gherkin):**
  - **DADO QUE** una foto capturada tiene alta resolución (ej. 12 MP o superior) y se almacena en MediaStore (`content://`) o almacenamiento privado (`file://`)
  - **CUANDO** el botón de miniatura `PhotoThumbnailButton` carga la imagen para mostrarse en 48.dp
  - **ENTONCES** debe decodificar la imagen utilizando `inSampleSize` calculado para no superar 128x128 píxeles
  - **Y** debe resolver exitosamente tanto esquemas `content://` como `file://` y rutas locales directas sin lanzar `FileNotFoundException`.
  - **DADO QUE** el usuario abre la pantalla `PhotoPreviewScreen`
  - **CUANDO** el composable `ZoomableImage` carga la imagen desde la URI
  - **ENTONCES** debe decodificar la imagen submuestreada a las dimensiones máximas del contenedor o pantalla
  - **Y** si la decodificación falla, debe desplegar un estado visual informativo de error en lugar de mantener el spinner de carga de forma indefinida.

---

## 3. Requisitos No Funcionales (RNF)

- **RNF-001 (Fluidez en Gestos de Zoom):** La animación y respuesta de gestos multitáctiles debe operar a 60 fps estables sin retrasos o congelamientos de UI.
- **RNF-002 (Carga Eficiente de Imágenes):** La carga de la fotografía de alta resolución debe utilizar decodificación asíncrona optimizada para evitar picos de memoria en la GPU.
- **RNF-003 (Cero Strings Quemados):** Todos los botones, títulos de diálogos, etiquetas de la ficha de detalles y descripciones de accesibilidad deben estar localizados en `values/strings.xml` y `values-en/strings.xml`.

---

## 4. Casos Límite (Edge Cases)

- **Archivo eliminado externamente:** Si el archivo fue borrado por el usuario desde otra aplicación de galería antes de abrir la previsualización, la pantalla debe notificar el error amigablemente y regresar a la cámara sin colapso.
- **Zoom fuera de límites:** Limitar estrictamente el factor de escala máximo a 4.0x y el mínimo a 1.0x para prevenir inversiones o distorsiones de la matriz gráfica.
- **Dispositivo sin aplicaciones receptoras de compartir:** Si el sistema no cuenta con ninguna app que reciba imágenes JPEG, el intent debe capturarse sin arrojar `ActivityNotFoundException`.

---

## 5. Fuera de Alcance (No-Go Zones)

- **NO se incluye:** Edición o recorte de imagen (crop) posterior a la captura.
- **NO se incluye:** Galería completa en cuadrícula con paginador de álbumes o carpetas del sistema.
- **NO se incluye:** Presentación de diapositivas automáticas (*slideshow*).

---

## 6. Criterios de Finalización (Definition of Done)

- [ ] Composables `PhotoPreviewScreen`, `ZoomableImage`, `PhotoDetailsBottomSheet` y `DeletePhotoConfirmDialog` implementados con Material Design 3.
- [ ] ViewModel `PhotoPreviewViewModel` testeado con `Turbine` y `MainDispatcherRule`.
- [ ] Caso de uso `DeletePhotoUseCase` implementado y testeado con fakes.
- [ ] Integración de la miniatura en `CameraScreen` y navegación entre cámara y previsualización.
- [ ] Cero strings quemados y verificación de linter (`ktlintCheck`) limpia.
- [ ] Suite de pruebas unitarias (`testDevDebugUnitTest`) pasando en verde.

---

## 7. Registro de Dudas y Aclaraciones

| ID | Pregunta / Decisión | Alternativa Seleccionada | Justificación |
|---|---|---|---|
| A-01 | ¿Comportamiento tras capturar foto? | **Actualizar miniatura en visor y permanecer en la cámara**. | Prioriza la velocidad de captura continua para trabajo en terreno, sin obligar al usuario a cerrar visores. |
| A-02 | ¿Acciones en el visor a pantalla completa? | **Compartir, Ficha de detalles EXIF y Eliminar con diálogo**. | Provee las herramientas esenciales de auditoría e inspección inmediata. |
| A-03 | ¿Gestos multitáctiles en la foto? | **Pinch-to-zoom (1.0x - 4.0x) y Pan**. | Permite validar la legibilidad de la marca de agua y los detalles de la escena con total precisión. |

# Especificación: 007-camera-capture-experience

## 1. Resumen Ejecutivo y Contexto
La funcionalidad **007-camera-capture-experience** provee el visor en vivo (*viewfinder*) y el mecanismo de captura fotográfica principal de **GeoNote Cam**, construido sobre CameraX desacoplado mediante arquitectura de Puertos y Adaptadores. Ofrece una experiencia de captura fluida, responsiva y confiable, permitiendo al usuario encuadrar la escena, previsualizar en tiempo real el diseño de la marca de agua superpuesta, ajustar controles de hardware (lente frontal/trasera, modos de flash), rotar los controles de la interfaz según la orientación física del dispositivo sin recrear la Activity ni interrumpir el preview, y orquestar el flujo end-to-end de captura, ubicación, marca de agua, guardado y telemetría mediante `CaptureAndSavePhotoUseCase`.

Esta especificación establece el adaptador en `:core:camera` implementando `CameraRepository` y `OrientationSensorPort`, los casos de uso en `feature:camera:domain`, y la capa de presentación Compose en `feature:camera:presentation` con gestión de permisos Just-In-Time y animaciones suaves de rotación.

### Usuarios y Actores
- **Fotógrafo / Usuario en Terreno:** Persona que necesita documentar evidencia visual con fecha, hora, ubicación, altitud y notas precisas de manera rápida y sin demoras de interfaz.
- **Orquestador Integral (`CaptureAndSavePhotoUseCase`):** Coordina los módulos ya construidos (`:core:location`, `:core:watermark`, `:core:datastore`, `:core:storage`, `:core:telemetry`) para transformar la captura en una foto persistida con analítica registrada.

### Historias de Usuario
- **HU-01:** Como usuario en terreno, quiero ver el visor de la cámara en vivo con una previsualización superpuesta de la marca de agua, para verificar el encuadre y los metadatos antes de disparar.
- **HU-02:** Como usuario en terreno, quiero rotar mi teléfono a orientación horizontal (landscape) o vertical (portrait) y que los botones de control giren suavemente sin reiniciar el visor, para disparar cómodamente en cualquier ángulo.
- **HU-03:** Como usuario en terreno, quiero conmutar entre la cámara trasera y frontal y alternar el flash, para adaptarme a las condiciones lumínicas del entorno.
- **HU-04:** Como usuario en terreno, quiero presionar el disparador y obtener una captura en alta resolución en memoria sin bloqueos en la interfaz.

---

## 2. Requisitos Funcionales (EARS + Criterios de Aceptación)

### RF-001: Visor en Vivo en Tiempo Real (CameraX Preview)
- **Tipo EARS:** State-driven
- **Definición:** MIENTRAS el permiso de cámara esté concedido y la pantalla esté visible, el sistema DEBE renderizar el stream del visor en vivo en pantalla completa adaptado al ciclo de vida del composable sin fugas de memoria.
- **Criterios de Aceptación (Gherkin):**
  - **DADO QUE** el usuario ha otorgado el permiso de cámara
  - **CUANDO** accede a la pantalla principal de captura
  - **ENTONCES** el visor CameraX debe inicializarse y desplegar el stream en vivo dentro de los primeros 500 ms
  - **Y** el ciclo de vida de la cámara debe enlazarse al `LifecycleOwner` activo, liberando recursos al pausar o destruir la pantalla.

### RF-002: Alternancia de Lente (Frontal / Trasera)
- **Tipo EARS:** Event-driven
- **Definición:** CUANDO el usuario presione el botón de conmutación de lente, el sistema DEBE alternar entre la cámara trasera (`LensFacing.BACK`) y frontal (`LensFacing.FRONT`) reconfigurando el caso de uso de CameraX sin recrear la pantalla.
- **Criterios de Aceptación (Gherkin):**
  - **DADO QUE** la cámara trasera está activa en el visor
  - **CUANDO** el usuario presiona el botón de cambio de cámara
  - **ENTONCES** el visor debe cambiar fluidamente a la cámara frontal
  - **Y** el estado de la UI debe reflejar la lente actual (`LensFacing.FRONT`).

### RF-003: Control de Modos de Flash
- **Tipo EARS:** Event-driven
- **Definición:** CUANDO el usuario presione el botón de flash, el sistema DEBE ciclar secuencialmente entre los modos disponibles (`OFF` -> `ON` -> `AUTO` -> `OFF`), actualizando la configuración de captura y el icono en pantalla.
- **Criterios de Aceptación (Gherkin):**
  - **DADO QUE** el modo de flash actual es `OFF`
  - **CUANDO** el usuario presiona el control de flash
  - **ENTONCES** el modo debe cambiar a `ON` y el icono debe actualizarse al símbolo de flash encendido
  - **Y** al volver a presionar debe ciclar a `AUTO`, y subsiguientemente a `OFF`.

### RF-004: Captura Fotográfica en Memoria
- **Tipo EARS:** Event-driven
- **Definición:** CUANDO el usuario presione el botón disparador (shutter), el sistema DEBE capturar la imagen en alta resolución mediante `ImageCapture`, extraer el buffer de imagen (`ByteArray`) con orientación física y dimensiones, y emitir un modelo `CapturedPhoto` en memoria evitando capturas concurrentes.
- **Criterios de Aceptación (Gherkin):**
  - **DADO QUE** el visor de la cámara está activo y no hay una captura en curso
  - **CUANDO** el usuario pulsa el disparador
  - **ENTONCES** el sistema debe emitir un estado de captura en curso (`isCapturing = true`), deshabilitando temporalmente el botón disparador
  - **Y** entregar un `AppResult.Success(CapturedPhoto)` conteniendo el arreglo de bytes JPEG, el ancho, alto y el ángulo de rotación física
  - **Y** restablecer `isCapturing = false` una vez finalizada la operación.

### RF-005: Rotación Dinámica de Controles por Sensor Físico
- **Tipo EARS:** State-driven
- **Definición:** MIENTRAS el sensor físico detecte un cambio en la orientación del dispositivo (0°, 90°, 180°, 270°), el sistema DEBE rotar con animación suave (`animateFloatAsState`) los iconos y botones de control visual sin recrear la Activity ni reiniciar el visor de CameraX.
- **Criterios de Aceptación (Gherkin):**
  - **DADO QUE** el dispositivo está en posición vertical estándar (0°)
  - **CUANDO** el usuario rota físicamente el teléfono a posición horizontal derecha (90°) o izquierda (270°)
  - **ENTONCES** los iconos de flash, cambio de lente, disparador y ajustes deben animar su rotación a la nueva orientación
  - **Y** la `Activity` de Android debe permanecer intacta sin ciclo `onDestroy`/`onCreate` y el preview de la cámara no debe reiniciarse.

### RF-006: Previsualización Superpuesta de Marca de Agua en Vivo (Overlay Preview)
- **Tipo EARS:** Ubiquitous
- **Definición:** El sistema DEBE superponer sobre el visor en vivo una vista composable semi-transparente que muestre el diseño de la marca de agua (fecha/hora actual formateada, datos de ubicación/coordenadas y notas) en la posición configurada, permitiendo al usuario anticipar el resultado final.
- **Criterios de Aceptación (Gherkin):**
  - **DADO QUE** el visor de la cámara está activo
  - **CUANDO** la pantalla se renderiza
  - **ENTONCES** debe mostrarse una capa superpuesta (*overlay*) con el texto de la marca de agua formateado
  - **Y** la hora debe actualizarse dinámicamente cada segundo en el overlay mientras la pantalla esté activa.

### RF-007: Gestión de Permisos Proactiva y Resiliente (Just-In-Time)
- **Tipo EARS:** Event-driven
- **Definición:** CUANDO se inicie la pantalla sin el permiso de cámara concedido, el sistema DEBE mostrar un diálogo explicativo previo (Rationale Dialog) antes de invocar la solicitud del sistema operativo, y SI el permiso es denegado permanentemente, ENTONCES el sistema DEBE mostrar un diálogo informativo con botón de redirección hacia los Ajustes de la App.
- **Criterios de Aceptación (Gherkin):**
  - **DADO QUE** la aplicación no tiene el permiso `android.permission.CAMERA` concedido
  - **CUANDO** se navega a la pantalla de captura
  - **ENTONCES** debe presentarse un diálogo explicativo con textos localizados desde `strings.xml` explicando por qué se necesita la cámara
  - **Y** si el usuario acepta, se invoca el diálogo de permisos del sistema operativo
  - **Y** si el usuario deniega de forma permanente, se muestra un diálogo con un botón para abrir la configuración del sistema (`ACTION_APPLICATION_DETAILS_SETTINGS`).

### RF-008: Manejo de Errores y Falla de Hardware de Cámara
- **Tipo EARS:** Unwanted event
- **Definición:** SI el dispositivo no cuenta con cámara compatible, la lente seleccionada falla o se produce un error durante la captura (`ImageCaptureException`), ENTONCES el sistema DEBE capturar la excepción, emitir un `CameraError` tipado y mostrar un mensaje amigable mediante un Snackbar o Banner sin detener la aplicación.
- **Criterios de Aceptación (Gherkin):**
  - **DADO QUE** ocurre un fallo en el hardware de la cámara o en el pipeline de captura de CameraX
  - **CUANDO** el caso de uso procesa el evento
  - **ENTONCES** debe retornar un `AppResult.Error(CameraError.CaptureFailed)`
  - **Y** la interfaz de usuario debe notificar el error con un mensaje obtenido de `strings.xml` y permitir reintentar la operación.

### RF-009: Observabilidad y Telemetría de la Experiencia de Cámara
- **Tipo EARS:** Event-driven
- **Definición:** CUANDO se acceda a la pantalla de cámara (`CameraScreen`), el sistema DEBE registrar el evento de vista de pantalla (`screen_view` con `screen_name = "camera"`). CUANDO el usuario conmute de lente o cambie el modo de flash, el sistema DEBE registrar los eventos de presentación correspondientes (`camera_switched`, `flash_mode_changed`). SI ocurre un fallo en la conmutación de lente, cambio de flash o durante el pipeline de captura, ENTONCES el sistema DEBE registrar la excepción en `CrashReporter.recordException`. Asimismo, SI la captura se ejecuta con degradación (sin GPS o en fallback de almacenamiento privado), el sistema DEBE registrar el diagnóstico mediante `CrashReporter.log`.
- **Criterios de Aceptación (Gherkin):**
  - **DADO QUE** `CameraViewModel` se inicializa
  - **CUANDO** se expone el estado inicial
  - **ENTONCES** debe registrar `screen_view` con `screen_name = "camera"` en `AnalyticsTracker`.
  - **DADO QUE** el usuario conmuta lente o cicla flash
  - **CUANDO** el ViewModel procesa el cambio exitoso
  - **ENTONCES** debe registrar `camera_switched` con `lens_facing` o `flash_mode_changed` con `flash_mode`.
  - **DADO QUE** ocurre un error en el cambio de cámara, flash o durante `captureAndSavePhotoUseCase`
  - **CUANDO** se detecta un `AppResult.Error`
  - **ENTONCES** la excepción debe reportarse a `CrashReporter.recordException`.
  - **DADO QUE** `CaptureAndSavePhotoUseCase` finaliza la captura sin GPS o en fallback privado
  - **CUANDO** se construye la persistencia
  - **ENTONCES** debe emitir un log de diagnóstico a `CrashReporter.log`.

### RF-010: Rotación y Posicionamiento Dinámico del Watermark Overlay
- **Tipo EARS:** State-driven
- **Definición:** MIENTRAS el sensor físico detecte una orientación (0°, 90°, 180°, 270°), el overlay del watermark DEBE rotar sus textos de forma coherente con la rotación de los controles y DEBE posicionarse en la esquina perceptual del usuario según `WatermarkPosition` (ej. `BOTTOM_RIGHT` permanece en la esquina inferior derecha percibida por el usuario en cualquier rotación sin desbordar los márgenes de la pantalla mediante intercambio de dimensiones en layout).
- **Criterios de Aceptación (Gherkin):**
  - **DADO QUE** `watermarkConfig.position` está configurado en `BOTTOM_RIGHT`
  - **CUANDO** el usuario gira físicamente el teléfono a Landscape 90°
  - **ENTONCES** el texto del watermark debe rotar 270° (o -90°) para leerse horizontalmente
  - **Y** el contenedor debe anclarse en la esquina inferior derecha relativa a la perspectiva del usuario (esquina superior derecha física del dispositivo) sin sufrir recorte o clipping.

### RF-011: Metadatos en Vivo Reactivos en el Overlay
- **Tipo EARS:** Ubiquitous
- **Definición:** MIENTRAS el visor esté activo y el preview esté habilitado, el sistema DEBE renderizar en tiempo real todos los campos que se encuentren activos en `WatermarkConfig` (fecha/hora segundo a segundo, dirección resuelta con debounce/caché, coordenadas latitud/longitud y altitud). SI todos los campos están inactivos, el sistema NO DEBE renderizar ningún contenedor ni fondo semi-transparente vacío.
- **Criterios de Aceptación (Gherkin):**
  - **DADO QUE** el usuario tiene activados los campos de fecha/hora, dirección, coordenadas y altitud
  - **CUANDO** el visor de la cámara está en pantalla
  - **ENTONCES** cada campo activo debe actualizarse reactivamente con los datos provistos por los repositorios de tiempo y ubicación
  - **Y** si todos los switches están apagados, el composable no debe renderizar ninguna caja vacía en pantalla.

### RF-012: Manejo de Zoom con Gesto de Pellizco y Botones Rápidos
- **Tipo EARS:** Event-driven
- **Definición:** CUANDO el usuario realice un gesto de pellizco (pinch-to-zoom) en el visor o presione un botón de acceso rápido (1x, 2x), el sistema DEBE ajustar el factor de zoom de CameraX dentro del rango soportado y desplegar un indicador numérico temporal con el multiplicador.
- **Criterios de Aceptación (Gherkin):**
  - **DADO QUE** el visor de la cámara está activo
  - **CUANDO** el usuario realiza un gesto de pellizco con dos dedos o toca el botón 2x
  - **ENTONCES** CameraX debe aplicar el zoom de forma fluida
  - **Y** debe desplegarse un indicador visual temporal (ej. "2.0x") que se desvanece tras 1.5 segundos de inactividad.

### RF-013: Gestión de Permisos Dual (Cámara y Ubicación) con Detección en onResume
- **Tipo EARS:** State-driven
- **Definición:** CUANDO la pantalla de cámara se inicie o reanude (`ON_RESUME`), el sistema DEBE verificar y solicitar los permisos de Cámara y Ubicación (`ACCESS_FINE_LOCATION`, `ACCESS_COARSE_LOCATION`). SI el usuario retorna desde los Ajustes del sistema habiendo concedido los permisos, el modal de permiso denegado DEBE ocultarse automáticamente. SI cualquiera de los permisos es denegado permanentemente, el sistema DEBE mostrar el diálogo informativo hacia Ajustes.
- **Criterios de Aceptación (Gherkin):**
  - **DADO QUE** el usuario denegó permanentemente el permiso de cámara o ubicación
  - **CUANDO** pulsa "Abrir Ajustes", concede los permisos en el sistema y vuelve a la app
  - **ENTONCES** en el evento `ON_RESUME` el diálogo debe cerrarse automáticamente y el visor/ubicación deben activarse de inmediato.

### RF-014: Modo Screen Flash en Cámara Frontal
- **Tipo EARS:** Event-driven
- **Definición:** CUANDO la cámara frontal esté activa y el flash esté configurado en `ON`, el sistema DEBE iluminar la pantalla en blanco brillante al 100% durante el disparo fotográfico para simular iluminación de flash.
- **Criterios de Aceptación (Gherkin):**
  - **DADO QUE** la cámara frontal está activa y el flash está en `ON`
  - **CUANDO** el usuario presiona el disparador
  - **ENTONCES** la pantalla debe mostrar un overlay blanco a brillo completo antes y durante la captura
  - **Y** retornar al visor normal una vez completada la captura.

### RF-015: Detección y Solicitud de Activación de Servicios de Ubicación (GPS Apagado)
- **Tipo EARS:** State-driven
- **Definición:** CUANDO los permisos de tiempo de ejecución de ubicación estén concedidos pero los servicios de ubicación (GPS) del sistema se encuentren apagados en el dispositivo, el sistema DEBE desplegar un diálogo modal informativo solicitando al usuario encender la ubicación. El diálogo DEBE ofrecer la acción "Activar ubicación" (redirigiendo a `Settings.ACTION_LOCATION_SOURCE_SETTINGS`) y la opción "Continuar sin GPS" (descartando el diálogo y permitiendo operar la cámara con degradación elegante de la marca de agua). CUANDO el usuario regrese a la aplicación en `ON_RESUME` tras haber activado el GPS en el sistema, el diálogo DEBE descartarse automáticamente y comenzar la observación continua de coordenadas.
- **Criterios de Aceptación (Gherkin):**
  - **DADO QUE** el usuario otorgó permisos de ubicación pero el interruptor de GPS del dispositivo está apagado
  - **Y** la marca de agua tiene habilitada la estampa de ubicación, coordenadas o altitud
  - **CUANDO** la pantalla de cámara se inicializa o reanuda
  - **ENTONCES** debe mostrarse el diálogo de GPS desactivado con las opciones de "Activar ubicación" y "Continuar sin GPS"
  - **Y** si el usuario enciende el GPS en los ajustes del sistema y regresa a la app, el diálogo debe cerrarse automáticamente y comenzar a recibir coordenadas en vivo.

### RF-016: Sincronización Unidireccional y Coherencia de Hardware para Flash, Lentes y Screen Flash
- **Tipo EARS:** Unwanted behavior
- **Definición:** SI el usuario presiona el botón de cambio de cámara o de ciclo de flash, el sistema NO DEBE ejecutar dobles saltos ni desincronizar el estado visual de la UI respecto a la configuración real de CameraX. El ViewModel DEBE delegar la transición del estado exclusivamente a los casos de uso correspondientes (`SwitchCameraUseCase`, `SetFlashModeUseCase`), actualizando la UI única y directamente con el resultado retornado (`result.data`). MIENTRAS la cámara trasera esté activa, el sistema NO DEBE activar el overlay de Screen Flash blanco bajo ninguna circunstancia.
- **Criterios de Aceptación (Gherkin):**
  - **DADO QUE** la cámara trasera está activa con flash en cualquier modo
  - **CUANDO** el usuario realiza una captura
  - **ENTONCES** el sistema no debe mostrar la pantalla blanca de Screen Flash
  - **Y** el cambio de flash y lente debe reflejar de forma 1 a 1 y sin desfases el estado físico de CameraX.

### RF-017: Optimización Contextual de Captura y Estampado Instantáneo (Zero-Delay WYSIWYG)
- **Tipo EARS:** Event-driven
- **Definición:** CUANDO el usuario presione el botón de captura, el caso de uso orquestador `CaptureAndSavePhotoUseCase` DEBE aceptar e incorporar prioritariamente las coordenadas geográficas (`cachedCoordinates`) y la dirección resuelta (`cachedAddress`) ya presentes en el estado del visor en vivo (`CameraUiState`), evitando realizar solicitudes bloqueantes síncronas de nuevo fix GPS o peticiones remotas redundantes al geocodificador. SI y solo si las coordenadas no están disponibles en memoria, el orquestador DEBE consultar el repositorio de ubicación como mecanismo de degradación y resguardo.
- **Criterios de Aceptación (Gherkin):**
  - **DADO QUE** el visor en vivo ya dispone de coordenadas y dirección resueltas (`liveCoordinates` y `liveAddress`)
  - **CUANDO** el usuario dispara la captura fotográfica
  - **ENTONCES** `CaptureAndSavePhotoUseCase` debe reutilizar inmediatamente dichos metadatos contextuales sin esperar peticiones de red o de satélites
  - **Y** el tiempo de completitud de la captura y guardado debe ser menor a 1 segundo
  - **Y** los metadatos estampados en el Bitmap deben coincidir de forma determinista (WYSIWYG) con los visualizados en el overlay en vivo al momento del disparo.

### RF-018: Mapeo Físico Canónico de Target Rotation en CameraX y Notificación Única de Captura Exitosa (One-Shot Snackbar)
- **Tipo EARS:** Event-driven / State-driven
- **Definición:** MIENTRAS el dispositivo rote físicamente, el adaptador `CameraRepositoryImpl` DEBE mapear la orientación de los sensores a las constantes canónicas de superficie de CameraX: `PORTRAIT` -> `Surface.ROTATION_0`, `LANDSCAPE_90` -> `Surface.ROTATION_270`, `PORTRAIT_180` -> `Surface.ROTATION_180`, y `LANDSCAPE_270` -> `Surface.ROTATION_90`, previniendo que la imagen capturada se estampe o guarde invertida a 180° ("patas arriba"). Asimismo, CUANDO una foto se capture y guarde exitosamente, la notificación visual ("Foto guardada") DEBE desplegarse como evento único (one-shot) mediante `showPhotoSavedSnackbar` y consumirse de inmediato con `onPhotoSavedSnackbarShown()`, impidiendo que el mensaje se repita al navegar a otras pantallas y regresar a la cámara, mientras se preserva intacta la URI de la miniatura en `lastSavedPhoto`.
- **Criterios de Aceptación (Gherkin):**
  - **DADO QUE** el usuario sostiene el dispositivo en horizontal (LANDSCAPE_90 o LANDSCAPE_270)
  - **CUANDO** se captura la fotografía
  - **ENTONCES** la orientación física en CameraX debe ser `Surface.ROTATION_270` y `Surface.ROTATION_90` respectivamente
  - **Y** la imagen guardada debe quedar orientada verticalmente derecha y la marca de agua en la posición correcta sin quedar patas arriba.
  - **DADO QUE** el usuario captura una foto y se muestra el Snackbar "Foto guardada"
  - **CUANDO** el usuario navega a los Ajustes o Galería y regresa a la cámara
  - **ENTONCES** el Snackbar no debe volver a mostrarse
  - **Y** el botón de miniatura debe continuar mostrando la última foto capturada.

---

## 3. Requisitos No Funcionales (RNF)

- **RNF-001 (Latencia de Visor e Inicio):** El visor CameraX debe comenzar a renderizar cuadros en menos de 500 ms tras obtener el permiso de cámara en dispositivos de gama media.
- **RNF-002 (Cero Bloqueo de UI en Captura):** El procesamiento de bytes y compresión de imagen durante la captura debe realizarse íntegramente en `Dispatchers.Default` o `Dispatchers.IO`, garantizando 60 fps estables en la interfaz gráfica.
- **RNF-003 (Fluidez de Rotación):** La animación de rotación de controles ante giros físicos debe transicionar a 60 fps mediante `animateFloatAsState` con duración no superior a 300 ms.
- **RNF-004 (Eficiencia de Memoria):** El buffer `ByteArray` de la captura no debe duplicarse innecesariamente en memoria, liberando referencias tras su entrega al caso de uso.
- **RNF-005 (Aislamiento de Dominio):** El submódulo `feature:camera:domain` no debe contener ninguna dependencia hacia `android.*`, `androidx.camera.*` ni Jetpack Compose.

---

## 4. Casos Límite (Edge Cases)

- **Dispositivo sin cámara frontal:** Si el hardware no posee cámara frontal, el botón de conmutación debe ocultarse o deshabilitarse elegantemente sin lanzar excepción.
- **Dispositivo sin flash de hardware en lente activa:** Si la cámara activa (ej. frontal) no cuenta con unidad de flash, el botón de flash activa el modo Screen Flash.
- **Compensación de espejado en lente frontal:** La imagen capturada con lente frontal debe normalizarse antes de entregar el `CapturedPhoto` para evitar que el renderizado de marca de agua quede invertido.
- **Ráfaga de pulsaciones en disparador (Debounce):** Si el usuario presiona repetidamente y con rapidez el botón de obturador, las pulsaciones posteriores deben ignorarse mientras `isCapturing == true`.
- **Rotación a 180° (Dispositivo invertido):** El sensor debe soportar orientación invertida (`PORTRAIT_180`) y rotar los controles 180° coherentemente.
- **Pausa de la aplicación durante la captura:** Si la aplicación pasa a segundo plano mientras se procesaba una captura, el flujo debe cancelar la corrutina limpiamente sin corrupción de memoria ni memory leaks.

---

## 5. Fuera de Alcance (No-Go Zones)

- **NO se incluye:** Estampado físico de la marca de agua sobre el Bitmap y guardado en MediaStore / disco (esto corresponde a `specs/004-watermark-engine` y `specs/006-photo-storage`).
- **NO se incluye:** Grabación de video o captura en ráfaga (burst capture).
- **NO se incluye:** Modos de cámara avanzados (HDR manual, modo noche, exposición manual, controles ISO profesionales).
- **NO se incluye:** Geocodificación inversa real por red (corresponde a `specs/003-location-geocoding`).
- **NO se incluye:** Pantalla de galería de fotos capturadas (corresponde a `specs/007-photo-preview-gallery`).

---

## 6. Criterios de Finalización (Definition of Done)

- [ ] Puerto `CameraRepository` y contratos de dominio definidos en `feature:camera:domain` y `:core:model` sin dependencias de Android.
- [ ] Adaptador CameraX implementado en `:core:camera` implementando `CameraRepository`.
- [ ] Casos de uso (`CapturePhotoUseCase`, `SwitchCameraUseCase`, `SetFlashModeUseCase`) testeados con fakes en memoria al 100% de cobertura.
- [ ] `CameraViewModel` testeado con `MainDispatcherRule` y Turbine para todos los eventos (captura, conmutación de lente, flash, rotación de sensor).
- [ ] Composables de `CameraScreen`, `CameraControls`, `WatermarkOverlayPreview` y diálogos de permisos implementados con cero strings quemados (recursos en `values/strings.xml` y `values-en/strings.xml`).
- [ ] Suite de pruebas unitarias (`testDevDebugUnitTest`) pasando en verde.
- [ ] Verificación de linter (`ktlintCheck`) pasando sin errores.
- [ ] Compilación del APK de desarrollo (`assembleDevDebug`) exitosa.

---

## 7. Registro de Dudas y Aclaraciones

| ID | Pregunta / Decisión | Alternativa Seleccionada | Justificación |
|---|---|---|---|
| A-01 | ¿Cómo gestionar el flujo de permisos de Cámara al iniciar la app? | **Diálogo explicativo previo (Rationale Dialog)** + diálogo de redirección a Ajustes si se deniega permanente. | Brinda la mejor experiencia de usuario (UX), cumpliendo las mejores prácticas de Android y previniendo bloqueos involuntarios. |
| A-02 | ¿Qué formato intermedio debe entregar el caso de uso de captura (`CapturePhotoUseCase`)? | **Modelo de dominio `CapturedPhoto` con `ByteArray` en memoria**, dimensiones y ángulo de rotación física. | Maximiza el desacoplamiento con el sistema de archivos y permite alimentar directamente al motor de marca de agua en memoria sin I/O innecesario a disco. |
| A-03 | ¿Cómo deben responder visualmente los controles ante el giro físico del dispositivo? | **Rotación animada suave (0°, 90°, 180°, 270°)** con sensor de orientación sin reiniciar CameraX ni recrear la Activity. | Cumple el Principio Constitucional 7 (Rotación sin Recreación), garantizando fluidez visual idéntica a las cámaras nativas premium. |
| A-04 | ¿Cómo actualizar ubicación y dirección en el visor en vivo? | **Actualización reactiva continua optimizada (Flow continuo con debounce y caché)**. | Mantiene los datos fieles en tiempo real protegiendo el rendimiento del sistema y batería. |
| A-05 | ¿Cómo debe comportarse el flash con la cámara frontal? | **Modo 'Screen Flash' (pantalla blanca al 100% de brillo durante la captura)**. | Permite iluminar autorretratos en entornos oscuros en ausencia de flash LED frontal. |
| A-06 | ¿Qué controles e indicadores usar para Zoom? | **Pinch-to-zoom + indicador flotante numérico + botones rápidos (1x, 2x)**. | Proporciona control táctil fino e intuitivo junto con accesos directos estándar de cámaras modernas. |
| A-07 | ¿Qué hacer ante denegación permanente de permisos? | **Diálogo bloqueante a Ajustes si falta cualquiera de los dos permisos (Cámara o Ubicación)**. | Garantiza que los metadatos requeridos por el usuario no queden truncados por falta de permisos. |

# Catálogo detallado de funcionalidades · GeoNote Cam 2.0

> Generado desde el plan del 2026-10-25. Cada entrada conserva el porqué, el encaje arquitectónico y los riesgos tal como se presentaron para decidir. La columna «Decisión» es la que manda; «Nota» matiza el alcance.

## E1 · Design System 2.0

Identidad visual nueva aplicada con tokens y componentes compartidos.

### F-01 · Tokens y tema 2.0 (color propio, fuentes, formas)

- **Prioridad:** P1 · **Esfuerzo:** M · **Decisión:** Aceptada
- **Spec:** `010-design-system-2`
- **Por qué:** Hoy la app nunca se ve como fue diseñada porque Material You sustituye el ámbar por los colores del fondo de pantalla. Un esquema propio claro/oscuro, tipografías empaquetadas y formas coherentes dan identidad reconocible en tienda y en campo.
- **Cómo encaja:** core/designsystem: Color.kt, Type.kt, Shape.kt, Spacing.kt y Theme.kt (dynamicColor=false por defecto). Fuentes OFL en res/font (Archivo + IBM Plex Mono o las de la dirección elegida). Se actualizan GeoNoteCamThemeTest y GeoNoteCamAdaptiveThemeTest.
- **Riesgos / notas:** Las fuentes empaquetadas añaden ~300 KB al APK. Sin descarga de fuentes para que funcione igual en HMS.

### F-02 · Biblioteca de componentes nuevos

- **Prioridad:** P1 · **Esfuerzo:** M · **Decisión:** Aceptada
- **Spec:** `010-design-system-2`
- **Por qué:** Las pantallas nuevas (selector de aspecto, dial de zoom, deslizadores, filas de ajustes, hojas inferiores) necesitan piezas reutilizables para no repetir estilos a mano en cada feature.
- **Cómo encaja:** core/designsystem/component: GeoNoteCamChip, GeoNoteCamSegmented, GeoNoteCamSlider, GeoNoteCamSettingsRow, GeoNoteCamSectionHeader, GeoNoteCamBottomSheet, GeoNoteCamZoomDial, FocusRing y WatermarkPreviewCard. Todos reciben textos por parámetro (cero strings quemados) y tienen @Preview claro/oscuro.
- **Riesgos / notas:** Ninguno relevante. Es trabajo de base que desbloquea E2, E3 y E6.

### F-03 · Tema claro / oscuro / sistema elegible; cámara siempre oscura

- **Prioridad:** P2 · **Esfuerzo:** S · **Decisión:** Aceptada
- **Spec:** `010-design-system-2`
- **Por qué:** En exteriores con sol muchos usuarios prefieren claro en Ajustes; la cámara debe ser oscura siempre para no deslumbrar ni restar contraste al visor.
- **Cómo encaja:** Preferencia en DataStore (mensaje AppPreferences, ver F-40) leída en MainActivity; GeoNoteCamTheme recibe el modo. Las pantallas de cámara y visor fuerzan el esquema oscuro con un CompositionLocal.
- **Riesgos / notas:** Ninguno.

### F-04 · Interruptor «Usar colores del sistema (Material You)» apagado por defecto

- **Prioridad:** P2 · **Esfuerzo:** S · **Decisión:** Aceptada · **Nota:** Material You apagado por defecto (Q-02).
- **Spec:** `010-design-system-2`
- **Por qué:** Quien quiera integración con el fondo de pantalla la puede activar; por defecto manda la marca.
- **Cómo encaja:** Flag en AppPreferences; Theme.kt ya soporta dynamicColor. Ver pregunta Q-02.
- **Riesgos / notas:** Ninguno.

## E2 · Cámara: encuadre y captura

Lo que pediste: relaciones de aspecto fieles, enfoque, brillo, cuadrícula, zoom mejor y más.

### F-05 · Relación de aspecto 4:3 · 16:9 · 1:1 · Full con visor fiel (WYSIWYG)

- **Prioridad:** P1 · **Esfuerzo:** L · **Decisión:** Aceptada · **Nota:** Relación por defecto 4:3 (Q-04).
- **Spec:** `012-camera-aspect-ratio-wysiwyg`
- **Por qué:** Corrige el problema que detectaste: lo que se ve no es lo que se guarda. Con un ViewPort compartido entre vista previa y captura, el visor muestra exactamente el encuadre final (con bandas negras en 4:3/16:9/1:1) y «Full» recorta a la proporción de la pantalla. Timestamp Camera y GPS Map Camera ofrecen ratios; pocas garantizan fidelidad exacta con la marca ya colocada.
- **Cómo encaja:** core:model: enum AspectRatioMode y campo cropRect en CapturedPhoto (Kotlin puro). CameraRepository.setAspectRatio(mode). core:camera: UseCaseGroup + ViewPort y ResolutionSelector con AspectRatioStrategy para Preview e ImageCapture; el visor usa FIT_CENTER dentro de un contenedor con aspectRatio del modo. core:watermark: DefaultWatermarkEngine recorta el bitmap por cropRect antes de estampar (tests con cropRect sintético). Última relación persistida en CameraPreferences.
- **Riesgos / notas:** 1:1 y Full son recortes del sensor: menos megapíxeles que 4:3. Hay que explicarlo en la UI («4:3 = máxima resolución»). Cambiar el ViewPort reinicia el binding de CameraX (sin recrear la Activity).

### F-06 · Enfoque táctil con anillo y bloqueo AE/AF

- **Prioridad:** P1 · **Esfuerzo:** M · **Decisión:** Aceptada
- **Spec:** `013-camera-focus-exposure-zoom`
- **Por qué:** Tocar para enfocar es lo que pediste («le tocas y se enfoca esa parte»). Mantener pulsado bloquea enfoque y exposición para documentar detalles (grietas, etiquetas, instrumentos) sin que la cámara «respire».
- **Cómo encaja:** CameraRepository.focusAt(xNorm, yNorm, lock: Boolean) con coordenadas normalizadas 0..1 (dominio sin Android). Adaptador: MeteringPointFactory del PreviewView + FocusMeteringAction (AF/AE/AWB) con auto-cancel 5 s; bloqueo con disableAutoCancel. FocusRing animado en designsystem; evento de telemetría focus_tapped.
- **Riesgos / notas:** Algunos dispositivos HMS antiguos no soportan medición; se degrada sin error (resultado isFocusSuccessful=false) y se registra con CrashReporter.log.

### F-07 · Compensación de exposición (subir/bajar brillo)

- **Prioridad:** P1 · **Esfuerzo:** M · **Decisión:** Aceptada
- **Spec:** `013-camera-focus-exposure-zoom`
- **Por qué:** Deslizador vertical con icono de sol junto al anillo de enfoque, como en la cámara nativa; también arrastre vertical tras tocar. Resuelve fotos oscuras en interiores y contraluces sin tocar flash.
- **Cómo encaja:** CameraRepository.setExposureCompensation(index) y observeExposureState() → rango, paso (EV) y valor actual desde ExposureState de CameraX. UiState: exposureIndex, exposureRange. Se reinicia a 0 al cambiar lente. GeoNoteCamSlider vertical en designsystem.
- **Riesgos / notas:** El rango varía por dispositivo (p. ej. −12..+12 en pasos de 1/6 EV); la UI muestra EV, no índices.

### F-08 · Cuadrículas de composición

- **Prioridad:** P1 · **Esfuerzo:** S · **Decisión:** Aceptada
- **Spec:** `014-camera-composition-aids`
- **Por qué:** Ninguna · 3×3 (regla de tercios) · proporción áurea · cuadrado con diagonales · cruz central. Es lo que pediste («guía de composición, línea de cuadrícula») y es estándar en cualquier cámara seria.
- **Cómo encaja:** enum GridMode en core:model; overlay Compose Canvas sobre el visor (se dibuja una vez por cambio de tamaño, sin análisis de frames: cumple el principio 7). Persistente en CameraPreferences. Botón en la barra superior del visor.
- **Riesgos / notas:** Ninguno.

### F-09 · Nivel de horizonte

- **Prioridad:** P2 · **Esfuerzo:** M · **Decisión:** Aceptada
- **Spec:** `014-camera-composition-aids`
- **Por qué:** Línea que se pone verde al nivelar el teléfono y muestra los grados de inclinación. Clave para fachadas, obra civil y evidencia fotográfica (Solocator lo vende como diferenciador).
- **Cómo encaja:** Nuevo puerto DeviceSensorPort en core:model (observeTilt(): Flow<TiltReading>) que absorbe también OrientationSensorPort; adaptador SensorManager (acelerómetro + gravedad) en core:camera; FakeDeviceSensorPort en core:testing. Overlay Compose.
- **Riesgos / notas:** Consumo de batería mínimo si se registra el sensor solo con la cámara visible (ciclo de vida).

### F-10 · Dial de zoom con rango real del dispositivo y 0.5x

- **Prioridad:** P1 · **Esfuerzo:** M · **Decisión:** Aceptada
- **Spec:** `013-camera-focus-exposure-zoom`
- **Por qué:** Mejor «scroll» del zoom: dial continuo deslizable + pellizco + presets calculados (0.5x si el teléfono tiene gran angular, 1x, 2x, 5x, 10x según el máximo real). Hoy el 8x fijo miente en teléfonos de 3x y limita a los de 30x.
- **Cómo encaja:** CameraRepository.observeZoomState(): Flow<ZoomState(min, max, ratio)> desde CameraInfo.zoomState; se eliminan las constantes MIN/MAX del ViewModel. GeoNoteCamZoomDial en designsystem con háptica en los presets.
- **Riesgos / notas:** 0.5x solo aparece cuando CameraX expone el gran angular dentro del mismo zoom lógico (la mayoría de Samsung/Pixel sí; algunos HMS no).

### F-11 · Temporizador 3 s / 10 s con cuenta regresiva

- **Prioridad:** P2 · **Esfuerzo:** S · **Decisión:** Aceptada
- **Spec:** `014-camera-composition-aids`
- **Por qué:** Para selfies de equipo, fotos con trípode y evitar trepidación en poca luz.
- **Cómo encaja:** Estado countdown en CameraUiState con Job cancelable; número grande en el visor; sonido opcional (F-12).
- **Riesgos / notas:** Ninguno.

### F-12 · Disparo con botones de volumen, háptica y sonido de obturador

- **Prioridad:** P2 · **Esfuerzo:** S · **Decisión:** Aceptada
- **Spec:** `014-camera-composition-aids`
- **Por qué:** Disparar con el volumen es más estable con una mano y con guantes; la háptica confirma la captura sin mirar.
- **Cómo encaja:** MainActivity reenvía KeyEvent de volumen a un callback de CameraScreen (solo cuando la cámara está visible). Háptica con LocalHapticFeedback (presentación) y sonido con MediaActionSound dentro del adaptador de cámara. Ajustes en CameraPreferences.
- **Riesgos / notas:** En algunos países el sonido de obturador es obligatorio; se respeta la política del sistema.

### F-13 · Resolución máxima real y calidad JPEG elegible

- **Prioridad:** P1 · **Esfuerzo:** M · **Decisión:** Aceptada · **Nota:** Quitar el tope de 4096 px con guardas de memoria (Q-06).
- **Spec:** `012-camera-aspect-ratio-wysiwyg`
- **Por qué:** Quitar el tope silencioso de 4096 px y ofrecer Máxima / Alta (≈12 MP) / Media (≈8 MP) y calidad 85 / 92 / 97. Los teléfonos de 50–200 MP hoy pierden la mayor parte de sus píxeles.
- **Cómo encaja:** ResolutionSelector con ResolutionStrategy en ImageCapture según CaptureQuality (CameraPreferences). DefaultWatermarkEngine calcula inSampleSize según memoria disponible (Runtime.maxMemory, ActivityManager.memoryClass vía puerto MemoryInfoPort o parámetro) en vez de un número fijo; mantiene el manejo de OutOfMemoryError y lo reporta.
- **Riesgos / notas:** Estampar un bitmap de 50 MP necesita ~200 MB; en gama baja se degrada automáticamente a Alta y se informa al usuario una vez.

### F-14 · Selfie espejada opcional y HDR / Noche por extensiones

- **Prioridad:** P3 · **Esfuerzo:** M · **Decisión:** Modificar · **Nota:** Solo selfie espejada en 2.0. HDR/Noche por extensiones se evalúa en 2.1 (Q-16).
- **Spec:** `014-camera-composition-aids`
- **Por qué:** Espejar la selfie como la ve el usuario es una expectativa común. HDR y Noche mejoran contraluces y poca luz, pero dependen de que el fabricante exponga CameraX Extensions.
- **Cómo encaja:** Espejo: transformación en el motor antes de estampar (flag en CameraPreferences). HDR/Noche: dependencia opcional camera-extensions (Apache 2.0), ExtensionsManager en core:camera, CaptureMode en el puerto; se muestra solo si el dispositivo lo soporta.
- **Riesgos / notas:** Soporte muy desigual entre fabricantes y nulo en varios HMS. Propuesta: solo el espejo en 2.0 y evaluar extensiones en 2.1 (Q-16).

## E3 · Marca de agua: estilo, campos y formatos

De un estilo fijo a plantillas, formatos de coordenadas, unidades, campos nuevos y logo.

### F-15 · Plantillas de marca: Clásica, Banda, Mínima, Etiqueta

- **Prioridad:** P1 · **Esfuerzo:** L · **Decisión:** Aceptada
- **Spec:** `015-watermark-styles-fields-formats`
- **Por qué:** Es la petición de «estilo de los metadatos». Clásica = tarjeta actual mejorada; Banda = franja inferior a todo el ancho con degradado (estilo GPS Map Camera); Mínima = texto con sombra sin fondo; Etiqueta = bloque compacto con barra de acento y título (proyecto). Más tamaño S/M/L/XL, opacidad, color de texto y acento.
- **Cómo encaja:** core:model: WatermarkTemplate (enum) y WatermarkStyle (size, backgroundOpacity, textColor, accentColor, showIcons) dentro de WatermarkConfig. core:watermark: un renderer por plantilla detrás de una interfaz interna, todos alimentados por WatermarkLayoutSpec (F-16). Tests de bounds por plantilla.
- **Riesgos / notas:** La plantilla Banda ocupa el ancho completo: hay que limitar líneas (máx. 4) y elidir direcciones largas.

### F-16 · Vista previa fiel: visor y Ajustes usan la misma spec que el motor

- **Prioridad:** P1 · **Esfuerzo:** M · **Decisión:** Aceptada
- **Spec:** `012-camera-aspect-ratio-wysiwyg`
- **Por qué:** Lo que ves en el visor y en la tarjeta de Ajustes debe ser lo que queda en la foto (fuente, tamaño relativo, saltos de línea). Hoy difieren.
- **Cómo encaja:** WatermarkLayoutSpec (líneas, tamaño de texto relativo al lado menor, padding, radio, margen) se calcula en Kotlin puro (core:model o core:common) a partir de config + metadatos. El overlay Compose (Canvas) y CanvasWatermarkRenderer consumen la misma spec escalada. Test: mismas líneas y proporciones en ambos.
- **Riesgos / notas:** Hay que medir texto en ambos mundos (Paint vs TextMeasurer); se acepta una tolerancia del 2 %.

### F-17 · Seis posiciones y margen configurable

- **Prioridad:** P2 · **Esfuerzo:** S · **Decisión:** Aceptada
- **Spec:** `015-watermark-styles-fields-formats`
- **Por qué:** Añade centro superior e inferior (ideal para Banda) y margen S/M/L para no tapar sujetos.
- **Cómo encaja:** Ampliar WatermarkPosition (TOP_CENTER, BOTTOM_CENTER) con fallback en el mapper de proto; margen en WatermarkStyle.
- **Riesgos / notas:** Ninguno.

### F-18 · Formatos de coordenadas: DD · DMS · DDM · UTM

- **Prioridad:** P1 · **Esfuerzo:** M · **Decisión:** Aceptada · **Nota:** DD + DMS + DDM + UTM (Q-12).
- **Spec:** `015-watermark-styles-fields-formats`
- **Por qué:** Topografía, agrimensura y minería trabajan en UTM (p. ej. 18L 314152 E 8891238 N); otros usuarios prefieren grados-minutos-segundos. Solocator cobra esto en su paquete Industry.
- **Cómo encaja:** CoordinateFormat + CoordinateFormatter en Kotlin puro (sin dependencias): conversión WGS84 → UTM con zona, banda y hemisferio; tests contra valores de referencia conocidos. Se aplica en marca, ficha y copiar coordenadas.
- **Riesgos / notas:** MGRS queda fuera de alcance (añadirlo después es trivial sobre UTM).

### F-19 · Fecha ampliada (presets, patrón propio, 12/24 h, zona horaria) y altitud en m / ft

- **Prioridad:** P1 · **Esfuerzo:** S · **Decisión:** Aceptada
- **Spec:** `015-watermark-styles-fields-formats`
- **Por qué:** Ocho presets de fecha, patrón personalizado validado, día de la semana, opción de zona horaria o UTC (evidencia internacional) y unidades de altitud.
- **Cómo encaja:** UnitSystem y DateStyle en WatermarkConfig; validación del patrón en dominio con fallback al formato por defecto (ya existe la base en TextLayoutHelper).
- **Riesgos / notas:** Ninguno.

### F-20 · Formato de dirección

- **Prioridad:** P2 · **Esfuerzo:** S · **Decisión:** Aceptada
- **Spec:** `015-watermark-styles-fields-formats`
- **Por qué:** Completa · Corta (calle y ciudad) · Ciudad y país · Solo lugar. Evita líneas kilométricas y permite privacidad parcial.
- **Cómo encaja:** AddressFormat + builder puro a partir de los campos ya existentes de LocationAddress (street, locality, adminArea, countryName).
- **Riesgos / notas:** Ninguno.

### F-21 · Campos nuevos: rumbo (brújula), precisión GPS, proyecto, autor, contador, zona horaria

- **Prioridad:** P1 · **Esfuerzo:** M · **Decisión:** Aceptada
- **Spec:** `015-watermark-styles-fields-formats`
- **Por qué:** El rumbo (214° SO) dice hacia dónde mira la foto: imprescindible en inspecciones y fachadas. La precisión (±4 m) da credibilidad legal. Proyecto y autor identifican la evidencia sin mezclarlo con la nota libre.
- **Cómo encaja:** DeviceSensorPort.observeHeading() (sensor de rotación, declinación magnética con GeomagneticField). WatermarkMetadata amplía heading, accuracy y sequence; WatermarkConfig añade projectName, authorName y toggles. Fakes y tests de formato (0°..359°, puntos cardinales).
- **Riesgos / notas:** La brújula necesita calibración; si la precisión del sensor es baja se muestra «~» delante del valor.

### F-22 · Logo de empresa en la marca

- **Prioridad:** P2 · **Esfuerzo:** M · **Decisión:** Aceptada · **Nota:** Logo de empresa confirmado (Q-10).
- **Spec:** `015-watermark-styles-fields-formats`
- **Por qué:** Función premium en todas las apps de la categoría; aquí incluida. El usuario elige una imagen, se copia al almacenamiento privado y se dibuja junto al texto con tamaño S/M/L.
- **Cómo encaja:** Puerto LogoRepository (save/get/clear) en core:model; adaptador en core:storage (copia a filesDir, PNG). Renderer dibuja el bitmap submuestreado según la escala. Ruta guardada en el proto.
- **Riesgos / notas:** Logos con fondo blanco quedan feos sobre fotos: se ofrece «quitar fondo blanco» como opción simple (umbral) o se recomienda PNG transparente.

### F-23 · Etiquetas localizables y orden de campos arrastrable

- **Prioridad:** P2 · **Esfuerzo:** S · **Decisión:** Aceptada
- **Spec:** `015-watermark-styles-fields-formats`
- **Por qué:** «GPS», «Alt», «Rumbo» hoy están fijos en código y no se traducen. El orden de las líneas debería ser del usuario.
- **Cómo encaja:** WatermarkLabels (data class) construida en presentación con stringResource e inyectada al caso de uso de captura; el dominio sigue sin Android. fieldOrder (lista) en WatermarkConfig; UI con arrastrar y soltar en Ajustes.
- **Riesgos / notas:** Ninguno.

### F-24 · Escribir dirección, nota, proyecto y rumbo en EXIF

- **Prioridad:** P1 · **Esfuerzo:** S · **Decisión:** Aceptada
- **Spec:** `015-watermark-styles-fields-formats`
- **Por qué:** Hoy la ficha técnica no puede mostrar dirección ni nota porque solo se guardan fecha y GPS. Con ImageDescription / UserComment / GPSImgDirection otras apps y la galería leen todo.
- **Cómo encaja:** ExifMetadataWriter y ExifMetadataReader en core:storage; PhotoDetailInfo completa. Cero cambios en dominio.
- **Riesgos / notas:** Ninguno.

### F-25 · Miniatura de mapa dentro de la marca

- **Prioridad:** P3 · **Esfuerzo:** L · **Decisión:** Rechazada · **Nota:** Descartado: miniatura de mapa fuera del producto (Q-11).
- **Spec:** ninguna (fuera de alcance)
- **Por qué:** GPS Map Camera la usa como gancho visual. Requiere un servicio de mapas estáticos (Google, Petal o tiles OSM) con clave, red y caché.
- **Cómo encaja:** Puerto StaticMapProvider en core:model; adaptadores por ecosistema; flag remoto para activarlo. Sin red se omite (degradación).
- **Riesgos / notas:** Coste por petición, dependencia de red en campo y nueva política de privacidad. Recomendación: posponer (Q-11).

## E4 · Notas, perfiles y productividad

Trabajar más rápido en campo sin abrir Ajustes.

### F-26 · Nota rápida desde la cámara

- **Prioridad:** P1 · **Esfuerzo:** S · **Decisión:** Aceptada
- **Spec:** `016-settings-redesign-notes-profiles`
- **Por qué:** Chip «+ Nota» abre una hoja inferior sin salir del visor; se guarda al instante y aparece en la marca. Hoy hay que ir a Ajustes por cada cambio.
- **Cómo encaja:** CameraViewModel reutiliza UpdateWatermarkConfigUseCase; GeoNoteCamBottomSheet con el campo y contador (límite desde Remote Config).
- **Riesgos / notas:** Ninguno.

### F-27 · Notas recientes y favoritas

- **Prioridad:** P2 · **Esfuerzo:** S · **Decisión:** Aceptada
- **Spec:** `016-settings-redesign-notes-profiles`
- **Por qué:** Fila de chips con las últimas notas y las fijadas («Obra», «Muestreo», «Inspección bloque B»). Un toque y listo.
- **Cómo encaja:** Campo recent_notes (repeated, máx. 10) y pinned_notes en el proto; caso de uso que mantiene la lista.
- **Riesgos / notas:** Ninguno.

### F-28 · Perfiles de marca con cambio rápido

- **Prioridad:** P2 · **Esfuerzo:** L · **Decisión:** Aceptada · **Nota:** Hasta 5 perfiles (Q-08).
- **Spec:** `016-settings-redesign-notes-profiles`
- **Por qué:** Varias configuraciones con nombre (campos, estilo, proyecto, autor) y un selector en el visor. Quien alterna entre obra, personal y auditoría no reconfigura nada.
- **Cómo encaja:** Proto v2: repeated WatermarkProfile + activeProfileId; SettingsRepository ampliado (observeProfiles, setActiveProfile, upsert, delete) o puerto ProfileRepository aparte; migración desde la configuración única (F-40). Límite según Q-08.
- **Riesgos / notas:** Es el cambio de datos más grande del plan; va en su propia spec.

### F-29 · Contador de fotos por proyecto

- **Prioridad:** P3 · **Esfuerzo:** S · **Decisión:** Aceptada
- **Spec:** `016-settings-redesign-notes-profiles`
- **Por qué:** «Foto #023» en la marca y en el nombre de archivo (IMG_UNHEVAL_023). Facilita informes.
- **Cómo encaja:** Contador persistente por perfil en CameraPreferences; patrón de nombre en core:storage.
- **Riesgos / notas:** Ninguno.

## E5 · Galería e importación

Ver, buscar y compartir las fotos de la app; estampar fotos existentes.

### F-30 · Carpeta propia DCIM/GeoNoteCam

- **Prioridad:** P1 · **Esfuerzo:** S · **Decisión:** Aceptada · **Nota:** Carpeta DCIM/GeoNoteCam (Q-03).
- **Spec:** `017-gallery-grid-details-sharing`
- **Por qué:** Permite listar las fotos de la app (por RELATIVE_PATH) y no mezclarlas con la cámara del sistema. Base de la galería.
- **Cómo encaja:** RELATIVE_PATH configurable en MediaStoreDataSource; fallback privado igual que hoy; preferencia en CameraPreferences (Q-03).
- **Riesgos / notas:** Las fotos anteriores en DCIM/Camera no aparecerán en la galería de la app (siguen en la galería del sistema).

### F-31 · Galería de la app: rejilla por día, selección múltiple, compartir y borrar en lote

- **Prioridad:** P2 · **Esfuerzo:** M · **Decisión:** Aceptada
- **Spec:** `017-gallery-grid-details-sharing`
- **Por qué:** Hoy solo se ve la última foto. Solocator y GPS Map Camera tienen galería propia con búsqueda por fecha.
- **Cómo encaja:** PhotoStorageRepository.listPhotos(page) en core:model; consulta MediaStore por carpeta en core:storage; nueva GalleryGridScreen en feature:gallery con miniaturas ≤128 px (constitución, Android Vitals). Borrado múltiple con createDeleteRequest en Android 11+.
- **Riesgos / notas:** Listas grandes: paginación por 60 elementos y caché de miniaturas de MediaStore (loadThumbnail).

### F-32 · Visor con deslizamiento entre fotos

- **Prioridad:** P2 · **Esfuerzo:** S · **Decisión:** Aceptada
- **Spec:** `017-gallery-grid-details-sharing`
- **Por qué:** Pasar de una foto a otra sin volver a la rejilla.
- **Cómo encaja:** HorizontalPager con carga diferida (2048 px) y liberación fuera de ventana; ZoomableImage reutilizado.
- **Riesgos / notas:** Ninguno.

### F-33 · Ficha completa: dirección, nota, abrir en mapa, copiar coordenadas

- **Prioridad:** P1 · **Esfuerzo:** S · **Decisión:** Aceptada
- **Spec:** `017-gallery-grid-details-sharing`
- **Por qué:** La ficha técnica pasa a ser útil: muestra todo lo estampado, abre la ubicación en cualquier app de mapas (intent geo:, sin API) y copia las coordenadas en el formato elegido.
- **Cómo encaja:** Depende de F-24 (EXIF). PhotoDetailInfo con address, note, project, heading; eventos OpenMap / CopyCoordinates en PhotoPreviewViewModel.
- **Riesgos / notas:** Ninguno.

### F-34 · Compartir sin ubicación (privacidad)

- **Prioridad:** P2 · **Esfuerzo:** S · **Decisión:** Aceptada
- **Spec:** `017-gallery-grid-details-sharing`
- **Por qué:** Al enviar una foto por WhatsApp o correo se puede quitar el GPS de EXIF manteniendo la marca visible. Diferenciador frente a la competencia.
- **Cómo encaja:** PhotoStorageRepository.createShareCopy(uri, stripLocation) → copia temporal en cacheDir compartida con FileProvider; limpieza automática.
- **Riesgos / notas:** Ninguno.

### F-35 · Estampar una foto existente (importar de la galería)

- **Prioridad:** P2 · **Esfuerzo:** L · **Decisión:** Aceptada · **Nota:** Importar fotos existentes en 2.0 (Q-09).
- **Spec:** `018-stamp-existing-photo`
- **Por qué:** Función que todas las apps de la categoría tienen: elegir una imagen, usar su fecha y GPS de EXIF (o los actuales) y aplicar la marca del perfil activo guardando una copia.
- **Cómo encaja:** PhotoStorageRepository.readPhoto(uri) → CapturedPhoto (con submuestreo seguro); StampExistingPhotoUseCase en feature:gallery:domain reutiliza WatermarkEngine y savePhoto; pantalla de confirmación con vista previa y selector de origen de datos (EXIF / ahora).
- **Riesgos / notas:** Imágenes sin EXIF o con GPS falso: se muestra claramente el origen de los datos antes de guardar.

## E6 · Ajustes y preferencias

Ajustes con vista previa en vivo, pestañas y preferencias de cámara y generales.

### F-36 · Ajustes rediseñados: vista previa fija y pestañas

- **Prioridad:** P1 · **Esfuerzo:** M · **Decisión:** Aceptada
- **Spec:** `016-settings-redesign-notes-profiles`
- **Por qué:** Mejor manejo del scroll: la vista previa de la marca queda fija arriba y cambia en vivo; pestañas Campos · Estilo · Cámara · General; filas con el valor actual como subtítulo. Mucho más rápido de recorrer que una columna larga.
- **Cómo encaja:** SettingsScreen con pestañas y LazyColumn por pestaña; SettingsUiState ampliado; WatermarkPreviewCard (F-16). Strings ES/EN para cada fila.
- **Riesgos / notas:** Ninguno.

### F-37 · Pestaña Cámara

- **Prioridad:** P1 · **Esfuerzo:** S · **Decisión:** Aceptada
- **Spec:** `016-settings-redesign-notes-profiles`
- **Por qué:** Relación de aspecto por defecto, cuadrícula, nivel, temporizador, volumen, sonido/háptica, selfie espejada, resolución y calidad, carpeta de guardado.
- **Cómo encaja:** Nuevo mensaje CameraPreferences (F-40) y puerto CameraPreferencesRepository en core:model con adaptador DataStore; casos de uso Observe/Update en feature:settings:domain; Fake en core:testing.
- **Riesgos / notas:** Ninguno.

### F-38 · Pestaña General

- **Prioridad:** P2 · **Esfuerzo:** S · **Decisión:** Aceptada
- **Spec:** `016-settings-redesign-notes-profiles`
- **Por qué:** Tema, colores del sistema, unidades, formato de coordenadas por defecto, idioma de la app (Android 13+), privacidad (compartir sin ubicación por defecto) y Acerca de (versión, política, licencias de fuentes).
- **Cómo encaja:** AppPreferences (F-40); LocaleManagerCompat para idioma; pantalla Acerca de con enlaces.
- **Riesgos / notas:** Ninguno.

## E7 · Arquitectura, calidad y entrega

Cimientos para que todo lo anterior entre limpio y se pueda probar.

### F-39 · Navigation Compose con rutas tipadas

- **Prioridad:** P1 · **Esfuerzo:** M · **Decisión:** Aceptada · **Nota:** Navigation Compose con rutas tipadas (Q-07).
- **Spec:** `011-app-navigation-preferences-v2`
- **Por qué:** Back-stack real, argumentos tipados (uri de la foto, pestaña de ajustes), transiciones coherentes y base para deep links. El when manual actual no escala a seis pantallas.
- **Cómo encaja:** androidx.navigation:navigation-compose 2.8+ (Apache 2.0) solo en app; rutas @Serializable; las pantallas de feature siguen recibiendo callbacks y no conocen el NavController.
- **Riesgos / notas:** Añade kotlinx-serialization (Apache 2.0) para rutas tipadas; alternativa: rutas de string.

### F-40 · Esquema de preferencias v2 con migración

- **Prioridad:** P1 · **Esfuerzo:** M · **Decisión:** Aceptada
- **Spec:** `011-app-navigation-preferences-v2`
- **Por qué:** Todo lo nuevo (estilo, perfiles, cámara, general) necesita campos nuevos en Proto DataStore sin perder la configuración de los usuarios actuales.
- **Cómo encaja:** core:datastore: WatermarkPreferences v2 (style, template, formats, fieldOrder, profiles), CameraPreferences y AppPreferences; mappers con valores por defecto; DataMigration desde v1 y test que lee un .pb de v1 real guardado en test/resources.
- **Riesgos / notas:** Un campo mal numerado rompe la compatibilidad: se reserva numeración y se documenta en el .proto.

### F-41 · Puertos nuevos, modelos puros y fakes

- **Prioridad:** P1 · **Esfuerzo:** M · **Decisión:** Aceptada
- **Spec:** `011-app-navigation-preferences-v2`
- **Por qué:** Mantiene el principio de puertos y adaptadores: nada de Android en dominio, todo probable sin dispositivo.
- **Cómo encaja:** core:model: DeviceSensorPort, CameraRepository ampliado (aspect ratio, focus, exposure, zoom state), CameraPreferencesRepository, LogoRepository, PhotoStorageRepository ampliado (list, read, shareCopy), modelos AspectRatioMode, GridMode, WatermarkTemplate, WatermarkStyle, CoordinateFormat, TiltReading, HeadingReading, ZoomState, ExposureState. core:testing: un Fake por puerto.
- **Riesgos / notas:** Ninguno; es la columna vertebral del plan.

### F-42 · Telemetría y Remote Config para 2.0

- **Prioridad:** P1 · **Esfuerzo:** S · **Decisión:** Aceptada
- **Spec:** `011-app-navigation-preferences-v2`
- **Por qué:** Saber qué se usa (plantillas, ratios, enfoque, perfiles) y poder apagar funciones remotamente si fallan en producción.
- **Cómo encaja:** Eventos por feature en telemetry/*Analytics.kt (aspect_ratio_changed, focus_tapped, exposure_changed, grid_mode_changed, template_selected, profile_switched, photo_imported, shared_without_location); RemoteAppConfig con flags (isLogoEnabled, isImportEnabled, enabledTemplates, isHdrEnabled); userProperty design_direction. docs/remote_config_template.json actualizado.
- **Riesgos / notas:** Ninguno.

### F-43 · Pruebas de UI Compose en emulador para flujos críticos

- **Prioridad:** P3 · **Esfuerzo:** M · **Decisión:** Rechazada · **Nota:** No ahora; revisar tras el lanzamiento 2.0.
- **Spec:** ninguna (fuera de alcance)
- **Por qué:** Captura WYSIWYG, cambio de perfil e importación son flujos de integración difíciles de cubrir solo con unitarios.
- **Cómo encaja:** ui-test-junit4 con fakes de Koin; job opcional en ci.yml con emulador (solo GMS). La puerta de release sigue siendo testDebugUnitTest + ktlint.
- **Riesgos / notas:** Tiempo de CI (+8–12 min). Propuesta: empezar con 3 pruebas y crecer.

### F-44 · Versión 2.0.0, notas de lanzamiento, capturas y privacidad

- **Prioridad:** P1 · **Esfuerzo:** S · **Decisión:** Aceptada · **Nota:** Todo en 2.0.0, sin lanzamiento 2.1 intermedio (Q-14). Icono recoloreado (Q-17).
- **Spec:** `018-stamp-existing-photo`
- **Por qué:** Un rediseño merece versión mayor en Play y AppGallery, capturas nuevas y la política de privacidad actualizada (brújula, importación de fotos, logo).
- **Cómo encaja:** versionName 2.0.0 en build-logic; metadata de release existente; docs/PRIVACY_POLICY.md; capturas desde los mockups finales.
- **Riesgos / notas:** Ninguno.


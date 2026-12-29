# GeoNote Cam 2.0 · Notas de implementación (specs 010–018)

> Bitácora de la implementación autónoma del 2026-10-25. Recoge, por especificación, **las decisiones tomadas** (cuando surgió una duda se eligió la mejor alternativa y se aprobó por delegación del propietario), **cómo se verificó** en el entorno remoto y **qué queda por validar en local** (Android Studio, emulador y dispositivos físicos GMS/HMS).

---

## 0. Cómo se verificó en el entorno remoto (léelo primero)

El contenedor remoto **no tiene Android SDK** y su red bloquea `dl.google.com` (Google Maven: AndroidX, AGP, Compose) y `developer.huawei.com`. Por eso **no se pudo ejecutar `./gradlew`** del proyecto. Se montó un *harness* de verificación equivalente fuera del repositorio (no se versiona):

| Qué | Cómo | Cobertura |
|-----|------|-----------|
| Módulos JVM puros (`core:common`, `core:model`, `core:testing`, `feature:*:domain`) | Compilación y pruebas con Kotlin 2.0.21 + JUnit/Turbine/MockK/Koin desde Maven Central | 100 % del código y de las pruebas |
| Módulos Android sin Compose (`core:watermark`, `core:storage`, `core:datastore`, `core:camera`, `core:location` (main), `core:telemetry` (main), ViewModels de `feature:*:presentation`) | Compilados y probados contra un `android.jar` *mockable* generado (como hace AGP con `isReturnDefaultValues = true`) a partir de `android-all` de Robolectric (API 35) + *stubs* firmados de AndroidX (CameraX, DataStore, ExifInterface, Lifecycle) + `R` generados desde `res/` + `protoc` 4.28.3 real | Compilación y pruebas unitarias |
| Código Compose (pantallas, componentes, `MainActivity`) | Compilado contra **Compose Multiplatform Desktop 1.7.1** (mismo código fuente que Compose 1.7 de Android) + *stubs* de las APIs exclusivas de Android (`stringResource`, `LocalContext`, `AndroidView`, Activity Result, Navigation…) | Solo compilación (sin ejecutar) |
| Estilo | `ktlint` 1.0.1 (el del plugin 12.1.2) sobre **todos** los `.kt` del repositorio | 100 % |
| i18n | Script que comprueba que cada `string` de `values/` existe en `values-en/` y viceversa | 100 % de `strings.xml` |
| SDD | `validate.py` y `status.py` | 100 % |

**Limitaciones conocidas del harness** (por eso hay que validar en local): las firmas de los *stubs* de AndroidX las escribí yo a partir de la API pública; un error de firma en un *stub* podría ocultar un error real de compilación. Las variantes `gms`/`hms` de `core:location` y `core:telemetry` no se compilaron (dependencias de Google/Huawei inaccesibles). `app/di/AppModule.kt` y las pruebas de grafo Koin de `app` tampoco.

### Validación local obligatoria antes de publicar

```powershell
./gradlew clean ktlintCheck testDebugUnitTest
./gradlew assembleDevGmsDebug assembleDevHmsDebug
./gradlew lintDebug
python .agents/skills/sdd-workflow/scripts/validate.py
```

---

## Spec 010 · Design System 2.0 «Expedición»

**Decisiones**

- `ExpeditionPalette` (Kotlin puro) contiene los hexadecimales del plan; `Color.kt` construye a partir de ahí los esquemas M3 y `GeoNoteCamColors` (éxito, aviso, info, peligro, overlay, acento). Así cada token se prueba en JVM.
- `ThemeMode` (SYSTEM/LIGHT/DARK) vive en `:core:model`; `core:designsystem` ahora depende de `:core:model` (JVM puro, sin coste).
- Color dinámico **apagado por defecto** (`dynamicColor = false`). Solo se aplica con la bandera activa **y** Android ≥ 12 (`shouldUseDynamicColor`).
- `GeoNoteCamCameraTheme { }` fuerza oscuro en cámara y visor de fotos conservando la bandera dinámica.
- Fuentes: **Archivo** subconjuntada a latín (≈35 KB por peso, 5 pesos) e **IBM Plex Mono completa** (≈170 KB por peso, 3 pesos): la OFL de Plex reserva el nombre «Plex» y subconjuntarla sería una versión modificada. Total ≈ 700 KB (el plan estimaba ~300 KB). Licencias en `core/designsystem/src/main/res/raw/ofl_*.txt` (se mostrarán en Ajustes > General > Acerca de, spec 016).
- Componentes nuevos: `GeoNoteCamChip`, `GeoNoteCamSegmented`, `GeoNoteCamSlider` y `GeoNoteCamVerticalSlider`, `GeoNoteCamSettingsRow` y `GeoNoteCamSwitchRow`, `GeoNoteCamSectionHeader`, `GeoNoteCamBottomSheet`, `GeoNoteCamZoomDial` (+ `ZoomPreset`), `FocusRing`, `WatermarkPreviewCard`. La matemática (acotado, escala logarítmica del zoom) está en `SliderMath` y `ZoomDialMath`, probada en JVM.
- Re-estilizados sin cambiar parámetros públicos: disparador (anillo de acento, núcleo que se contrae), botón circular (overlay + borde), tarjeta de sección (borde), diálogo (radio 16 dp, acento), barra superior.
- El icono recoloreado (Q-17) se trata en la spec 018.

**Validar en local**

- [ ] Vistas previas `@PreviewLightDark` de cada componente en Android Studio (aspecto y contraste).
- [ ] `GeoNoteCamThemeTest` y `GeoNoteCamAdaptiveThemeTest` (usan Compose `Color`/`dp`, no se ejecutaron en remoto).
- [ ] Tamaño del APK: comprobar que las fuentes suman ≈ 700 KB.
- [ ] En Android 12+ con colores del sistema activados (cuando exista el interruptor, spec 016) que el acento cambia; en Android 10/11 que no.

---

## Spec 011 · Navegación tipada, preferencias v2, puertos y telemetría

**Decisiones**

- **Navigation Compose 2.8.4** con rutas `@Serializable` (`CameraRoute`, `SettingsRoute(tab)`, `PhotoViewerRoute(photoUri)`) solo en `app` (`SettingsRoute(tab)` superada: ver «Spec 021» más abajo); las features siguen recibiendo callbacks. `launchSingleTop` y `navigateUpSafely()` evitan pilas duplicadas o vacías. Reglas R8 añadidas en `app/proguard-rules.pro` (§9).
- **Preferencias v2**: `watermark_preferences.proto` conserva los campos 1–9 de 1.x (solo lectura) y añade `schema_version`, `profiles`, `active_profile_id`, `recent_notes`, `pinned_notes`. La configuración vive en `WatermarkProfileProto.config` (`WatermarkConfigProto`, con 10–49 reservados para la spec 015). Perfil predeterminado: id `profile-default`, nombre vacío (la UI muestra el texto localizado).
- **Migración 1.x → 2** (`WatermarkPreferencesV1Migration`, `DataMigration` de DataStore): se ejecuta si `schema_version < 2`, copia los campos 1–9 al perfil predeterminado y escribe la versión en la misma transacción (atómica; si se interrumpe, se repite). Probada con un **`.pb` real** generado con `protoc --encode` sobre el esquema 1.x original (`core/datastore/src/test/resources/watermark_preferences_v1.pb`).
- Archivos nuevos `camera_preferences.pb` (`CameraPreferencesProto`) y `app_preferences.pb` (`AppPreferencesProto`). Enums por nombre con lectura tolerante (`EnumParsing`), `optional bool` para los booleanos cuyo default es `true` (volumen, sonido, háptica). Defaults: 4:3, sin cuadrícula, nivel off, sin temporizador, volumen on, sonido on, háptica on, espejo off, resolución máxima, JPEG 92, DCIM/GeoNoteCam; tema sistema, colores del sistema off, compartir sin ubicación off.
- **Puertos**: `DeviceSensorPort` sustituye a `OrientationSensorPort` (adaptador `DeviceSensorAdapter`, antes `DeviceOrientationSensor`); `CameraPreferencesRepository` y `AppPreferencesRepository` con actualización atómica por transformación. Fakes: `FakeDeviceSensorPort`, `FakeCameraPreferencesRepository`, `FakeAppPreferencesRepository`.
- **Desviación consciente del README §6**: las ampliaciones de `CameraRepository` (relación, enfoque, exposición, zoom), `PhotoStorageRepository` (listar, leer, copia para compartir), `LogoRepository` y los sensores de inclinación y rumbo se añaden en la spec que las implementa (012–018), para no dejar métodos de puerto sin adaptador real.
- **Unidades y formato de coordenadas** serán ajustes **de cada perfil** (spec 015), no generales: una sola fuente de verdad para marca, ficha y «copiar coordenadas».
- **Remote Config 2.0**: `is_logo_enabled` (true), `is_import_enabled` (true), `enabled_templates` (CSV, desconocidas ignoradas, vacía ⇒ las 4), `is_hdr_enabled` (false), `max_profiles` (5, acotado 1..5). Añadidos al `DEFAULTS_MAP` (GMS y HMS lo aplican) y a `docs/remote_config_template.json`.
- `design_direction = expedition` se registra al iniciar la app (`GeoNoteCamApplication`, protegido con `try/catch`).
- `MainActivity` aplica `themeMode` y `isDynamicColorEnabled` desde `ObserveAppPreferencesUseCase` (el interruptor visible llega en la spec 016).

**Validar en local**

- [ ] **Migración real**: instalar la 1.0.2 en un dispositivo, configurar (nota, posición, formato, campos apagados), actualizar con la build 2.0 y comprobar que todo se conserva.
- [ ] Navegación: cámara → ajustes → atrás; cámara → visor → atrás; doble toque rápido en Ajustes no apila dos veces.
- [ ] `./gradlew assembleProdGmsRelease` con R8 full mode: abrir el visor (ruta con argumento) en la build de release.
- [ ] Publicar las claves nuevas en Firebase Remote Config y AppGallery Connect (`docs/remote_config_template.json`).
- [ ] Pruebas de grafo Koin de `app` (`CameraKoinGraphTest`, `GalleryKoinGraphTest`) — no se pudieron ejecutar en remoto.

---

## Spec 012 · Relación de aspecto WYSIWYG, resolución real y vista previa fiel

**Decisiones**

- **ViewPort compartido**: `CameraXManager.rebind()` vincula `Preview` + `ImageCapture` en un `UseCaseGroup` con `ViewPort` (proporción en vertical: 3:4, 9:16, 1:1 o la medida del visor en Full) y `ResolutionSelector` por caso de uso. Todas las reconfiguraciones (vincular, lente, relación, resolución, tamaño Full) pasan por `rebind()`. Si la cámara rechaza una relación, se restaura la anterior y la preferencia vuelve a su valor (RF-006).
- **Resolución**: máxima = `HIGHEST_AVAILABLE_STRATEGY` + `PREFER_HIGHER_RESOLUTION_OVER_CAPTURE_RATE`; alta = límite 4000×3000 (4:3) / 4608×2592 (16:9); media = 3264×2448 / 3840×2160, regla «más cercana inferior».
- **Recorte en el motor**: la captura en memoria entrega el JPEG completo y `ImageProxy.cropRect` → `CapturedPhoto.cropRect` (`PixelRect`). `DefaultWatermarkEngine` decodifica solo esa región con `BitmapRegionDecoder` (si falla, decodifica completo y recorta).
- **Sin tope de 4096 px (Q-06)**: `MemoryBudget.sampleSizeFor` usa la memoria disponible (2.5 copias ARGB, ≤ 80 %). `android:largeHeap="true"` en el manifiesto. Si se reduce, `SavedPhoto.wasDownscaled = true`, `CrashReporter.log` y un aviso **una sola vez por instalación** (bandera `isResolutionNoticeShown`).
- **Calidad JPEG**: `RenderOptions(jpegQuality)` como parámetro opcional de `WatermarkEngine.applyWatermark` (firma compatible); el caso de uso la lee de las preferencias de cámara.
- **Vista previa fiel**: `WatermarkTextBuilder` (líneas) y `WatermarkLayoutCalculator` (geometría relativa al lado menor, referencia 1080 px) en `:core:model`. `CanvasWatermarkRenderer` y el nuevo `WatermarkSpecOverlay` (Compose, `TextMeasurer`) usan la misma spec y la misma fuente (sans del sistema en negrita). En horizontal la marca se dibuja girada con la transformación probada en `photoPointToContainer`.
- Se eliminaron `WatermarkOverlayPreview` y la alineación manual `resolveScreenAlignment` (sustituidos por el overlay basado en la spec). `WatermarkScaleCalculator` delega en el calculador puro.
- **Orientación (D-05)**: la Activity no estaba bloqueada; ahora `CameraScreen` fija vertical mientras la cámara está visible (los controles y la marca giran con el sensor) y lo restaura al salir. Ajustes y Galería pueden rotar.
- Selector de relación (chips 4:3 · 16:9 · 1:1 · Full) bajo la barra superior, con aviso «Recorte del sensor: menos megapíxeles que 4:3». Evento `aspect_ratio_changed` (`ratio`).

**Validar en local (dispositivo físico)**

- [ ] En cada relación (4:3, 16:9, 1:1, Full) y en vertical/horizontal: la foto guardada contiene exactamente lo que mostraba el visor y la marca está en la misma esquina y tamaño relativo.
- [ ] Teléfono de 50 MP en resolución máxima: dimensiones reales en la ficha; en un gama baja, que aparece el aviso de reducción una sola vez.
- [ ] Rendimiento del cambio de relación (< 1 s) y que no se recrea la pantalla.
- [ ] Cámara frontal con 1:1 y 16:9.
- [ ] Que al volver de la cámara a Ajustes en horizontal la pantalla rota correctamente.

---

## Spec 013 · Enfoque táctil, exposición y dial de zoom

**Decisiones**

- Puerto `CameraRepository` ampliado: `focusAt(x, y, lock)` con coordenadas **normalizadas** del encuadre, `cancelFocusLock()`, `setExposureCompensation(index)`, `observeZoomState()`, `observeExposureState()`. Modelos puros `ZoomState` (con `presets()`), `ExposureState` (con `evFor`, `isSupported`) y `FocusResult`.
- Adaptador: el visor registra su `PreviewView` (`attachPreviewView`, referencia débil) y el gestor crea el `MeteringPoint` con su `meteringPointFactory`. `FocusMeteringAction` AF+AE+AWB; sin bloqueo `setAutoCancelDuration(5 s)`, con bloqueo `disableAutoCancel()`. Sin soporte o ante excepción → `FocusResult(false)` (sin error visible; el ViewModel hace `CrashReporter.log`).
- `ZoomState` llega de la `LiveData` de CameraX republicada como `StateFlow` (observador retirado en cada re-vinculación); `ExposureState` se lee tras vincular y tras cada cambio.
- ViewModel: anillo optimista (aparece al tocar), se oculta a los 5 s si no hay bloqueo; un toque nuevo libera el bloqueo. Exposición acotada al rango; se reinicia a 0 EV al cambiar de lente (también el zoom a 1x). Eliminadas las constantes de zoom 1x–8x: se usa el rango real.
- UI: `FocusExposureOverlay` (anillo, deslizador vertical con «+0.7 EV», aviso «AE/AF bloqueado») dentro del contenedor del encuadre; `GeoNoteCamZoomDial` sustituye a los botones 1x/2x con accesos `[mín si < 1] + 1 + 2/5/10 ≤ máx`.
- Analítica: `focus_tapped` (`locked`) y `exposure_changed` (`ev`, al soltar el deslizador para no inundar eventos).

**Validar en local**

- [ ] Tocar para enfocar sobre objetos cercanos y lejanos; mantener pulsado y comprobar que el enfoque/exposición no cambian al mover el teléfono.
- [ ] Deslizador EV en interiores y contraluz; valor mostrado coherente con el dispositivo (pasos 1/2, 1/3 o 1/6 EV).
- [ ] Dial de zoom: aparece 0.5x/0.6x en teléfonos con gran angular lógico (Pixel/Samsung) y no en los que no; máximo real respetado.
- [ ] Dispositivo HMS antiguo: el toque no muestra errores aunque no haya medición.

---

## Spec 014 · Ayudas de composición y disparo

**Decisiones**

- **Inclinación pura**: `TiltReading`, `TiltCalculator.fromGravity` (`roll = atan2(x, y)`: 0 en vertical, +90 con el lado derecho arriba, −90 girado en sentido horario) y `LevelIndicator` (desviación respecto al múltiplo de 90° más cercano, nivelado con ≤ 1°, «plano» con |pitch| ≥ 70°) en `:core:model`. Se corrigió en el plan el signo de la rotación de la línea de horizonte.
- **Sensor**: `DeviceSensorPort.observeTilt()` → `callbackFlow` con `TYPE_GRAVITY` (respaldo `TYPE_ACCELEROMETER`) a `SENSOR_DELAY_UI`, `awaitClose` desregistra. Sin sensor el flujo termina vacío; el ViewModel lo detecta (flujo sin lecturas), oculta el nivel, muestra «Nivel no disponible…» **una vez por sesión de cámara** y hace `CrashReporter.log`.
- **RF-005**: la pantalla recoge `viewModel.levelState` con `collectAsStateWithLifecycle` solo mientras el nivel está activo; al salir de la cámara o pasar a segundo plano el sensor se desregistra.
- **Guías**: `CompositionGuides.linesFor(mode)` (coordenadas normalizadas; áurea 0.382/0.618; cruz central de ±6 %) dibujadas con `Canvas` dentro del contenedor del encuadre, así no entran en las bandas negras. El botón recorre ninguna → tercios → áurea → diagonales → cruz.
- **Temporizador**: cuenta regresiva en el ViewModel (`Job`), se cancela con otra pulsación (pantalla o volumen), al cambiar de lente y al ocultarse la cámara (`ON_STOP`). `timer_used` se registra al terminar la cuenta, justo antes de capturar.
- **Volumen (D-02)**: `VolumeShutterDispatcher` (Koin `single`, Kotlin puro) activo solo con la cámara visible (`ON_START`/`ON_STOP` + `onDispose`) y la preferencia encendida. `MainActivity.onKeyDown/onKeyUp` consume las teclas de volumen solo si está activo; las repeticiones de tecla se consumen sin disparar.
- **Háptica**: `CameraUiState.captureFeedbackTick` se incrementa al iniciar cada captura; la pantalla vibra (`HapticFeedbackType.LongPress`) si `isHapticsEnabled`.
- **Sonido**: `ShutterSoundPlayer` (`MediaActionSound.SHUTTER_CLICK`) suena justo antes de `takePicture` si la preferencia está activa o si `MediaActionSound.mustPlayShutterSound()` (API 33+) lo exige. En API < 33 no hay forma pública de saberlo: se respeta la preferencia. El ViewModel aplica la preferencia con `CameraRepository.setShutterSoundEnabled`.
- **Selfie espejada (D-03)**: `CapturedPhoto.lensFacing` (lo rellena `CameraXManager` con la lente activa al capturar) + `RenderOptions.mirrorHorizontally` (solo frontal y opción activa); el motor espeja tras rotar y antes de estampar (`BitmapDecoder.mirror`), por lo que la marca se lee bien.
- Botones nuevos en la barra superior (cuadrícula, nivel, temporizador) con descripción del estado actual; iconos de `material-icons-extended` (ya era dependencia). El harness quitó del stub de `ComponentActivity` las sobrecargas `onKeyDown/onKeyUp` para compilar `MainActivity` contra la firma real.

**Validar en local (dispositivo físico)**

- [ ] Nivel: línea verde al nivelar en vertical y en horizontal; atenuada con el teléfono plano; el valor gira con los controles. Comprobar que la línea se mantiene paralela al horizonte real (signo de la rotación).
- [ ] Nivel en un dispositivo/emulador sin acelerómetro: mensaje una vez y sin nivel.
- [ ] Batería: con el nivel activo, enviar la app a segundo plano y verificar con `adb shell dumpsys sensorservice` que el listener se desregistra.
- [ ] Temporizador 3 s/10 s, cancelar con el disparador y con volumen; cambiar de lente durante la cuenta.
- [ ] Volumen: dispara en la cámara (también con el temporizador) y no cambia el volumen; en Ajustes/Galería cambia el volumen; mantener pulsado = una sola foto. Probar en un Samsung/Xiaomi (algunos fabricantes interceptan teclas).
- [ ] Sonido: activado/desactivado; en un teléfono con región Japón/Corea (o `config_camera_sound_forced`) suena siempre. Comprobar que no suena doble en ningún fabricante (CameraX 1.4 no reproduce sonido por sí mismo).
- [ ] Háptica perceptible al disparar y desactivable (desde la preferencia; la UI de Ajustes > Cámara llega en 016).
- [ ] Selfie espejada: con la opción activa (hoy solo por preferencia; su interruptor llega en 016) un texto en la camiseta sale como en el visor y la marca se lee de izquierda a derecha; con la trasera nunca se espeja.

---

## Spec 015 · Estilos, campos y formatos de la marca

**Decisiones**

- **Una sola spec de layout para las cuatro plantillas (D-01)**: `WatermarkLayoutCalculator.compute(content, w, h, config, measure, logoAspect)` devuelve fondo (`CARD`, `GRADIENT_BAND`, `NONE`), barra de acento, marcadores, título, líneas (`TextRun`) y hueco del logo. `CanvasWatermarkRenderer` y `WatermarkSpecOverlay` solo pintan. Clásica = tarjeta r16; Banda = ancho completo pegada al borde con degradado, máx. 4 líneas, texto alineado según la posición; Mínima = sin fondo con sombra reforzada; Etiqueta = r4, barra de acento y título (proyecto) 1.2× en acento. Toda línea se acorta con «…» si no cabe.
- **Estilo**: tamaño S/M/L/XL (0.8/1/1.25/1.5), opacidad del fondo 0–100 % (negro), color de texto y acento (paleta en `StylePalette`), iconos = marcador circular de acento (A-03/D-04), margen S/M/L (16/32/56 px de referencia). Posiciones nuevas `TOP_CENTER` y `BOTTOM_CENTER`.
- **Formatos puros** en `core/model/format`: `CoordinateFormatter` (DD/DMS/DDM/UTM) con `Utm` propio (serie de Krüger, 4.º orden) validado contra **PROJ/pyproj** en 7 puntos (incl. 32V y 33X, error < 1 m); fuera de 80° S–84° N degrada a DD. `DateTimeTextFormatter` (8 presets + propio, 12/24 h respetando literales, zona del dispositivo o UTC, sufijo `UTC±hh:mm`), `DatePatternValidator`, `UnitFormatter` (m/ft), `AddressFormatter` (completa, corta, ciudad y país, solo lugar con respaldo a la completa), `HeadingFormatter`/`HeadingCalculator` (8 puntos cardinales, azimut del eje −Z de la cámara, declinación).
- **Contenido**: `WatermarkTextBuilder.buildContent` recorre `fieldOrder` (normalizado) y devuelve `WatermarkContent(title, lines)`. Cambio de comportamiento documentado: sin dirección, el campo dirección muestra ahora las coordenadas en el formato elegido (antes «Lat: …, Lon: …») y solo si las coordenadas no tienen su propia línea.
- **Etiquetas (D-05)**: `WatermarkLabels` pura; `rememberWatermarkLabels()` en `:core:designsystem` (strings ES/EN nuevas en ese módulo). La cámara las entrega al ViewModel (`onWatermarkLabelsResolved`) y viajan en `RenderOptions.labels`.
- **Rumbo**: `DeviceSensorPort.observeHeading()` (vector de rotación; respaldo acelerómetro + magnetómetro; `SENSOR_DELAY_UI`; «~» con precisión baja), `isHeadingAvailable()` y `declinationDegrees()` (`GeomagneticField`). El ViewModel solo lo escucha con la cámara visible y el campo activo; sin sensor lo registra una vez. En el visor el rumbo es magnético; al capturar se corrige con la declinación de las coordenadas.
- **Contador**: `SettingsRepository.getPhotoCounter()/commitPhotoCounter()` sobre `photo_counter` del perfil activo; se confirma solo si el guardado termina bien (A-06). La vista previa del visor aún no muestra el contador (no hay flujo observable del contador; llega con la 016).
- **Logo**: `LogoRepository` + `LogoRepositoryImpl` (`filesDir/watermark/logo.png`, reducido a ≤ 1024 px, PNG). Importarlo lo activa en el perfil (`ManageLogoUseCase`). El motor lo lee, decodifica submuestreado al tamaño de dibujo y, si falla, estampa sin logo (`WatermarkedPhoto.isLogoOmitted` → `CrashReporter.log`). Remoto: `config.effectiveFor(remote)` desactiva logo y plantillas no habilitadas (→ Clásica) en captura, visor y Ajustes.
- **EXIF/XMP (D-03)**: ImageDescription (dirección), UserComment (nota), Artist (autor) en ASCII legible (acentos plegados: ExifInterface guarda esas etiquetas en ASCII); GPSImgDirection + Ref `T`/`M`; XMP propio (`geonotecam:project|note|address|author`, Unicode con referencias numéricas) en `TAG_XMP`. El lector prefiere XMP y rellena `PhotoDetailInfo.address/note/project/author/headingDegrees` (la ficha visual llega en la 017).
- **Proto**: `WatermarkConfigProto` campos 10–33 (`optional` para opacidad, colores y reloj 24 h); `date_style` ausente se deriva del patrón (preset o `CUSTOM`). 34–49 reservados.
- **Ajustes**: secciones nuevas en la pantalla actual (vista previa con datos de ejemplo, estilo, posición, formatos, campos adicionales, logo, orden arrastrable con acciones de accesibilidad «Subir/Bajar»). Se quitó el desplegable de 3 patrones de fecha (sustituido por los presets). La 016 las reubica en pestañas.
- Nuevo caso de uso `ObserveHeadingUseCase` (añadido al plan). `CameraKoinGraphTest` enlaza `LogoRepository` y `RemoteConfigRepository` falsos.

**Validar en local (dispositivo físico)**

- [ ] Cada plantilla × posición (6) × tamaño en vertical y horizontal: la foto coincide con el visor y con la vista previa de Ajustes (tolerancia 2 %). Banda con dirección larga termina en «…».
- [ ] UTM/DMS/DDM en campo comparando con un GPS o app de referencia; zona correcta en Noruega/Svalbard si aplica.
- [ ] Fecha en español con presets largos («domingo, 25 octubre 2026») y 12 h («p. m.»); zona UTC y sufijo.
- [ ] Rumbo: calibrar brújula (ocho), comparar con una brújula real apuntando a N/E/S/O; «~» con interferencias; dispositivo sin magnetómetro → interruptor deshabilitado y foto sin rumbo.
- [ ] Logo PNG transparente, JPG grande (8 MP) y logo panorámico; borrar el original de la galería y seguir estampando; quitar logo.
- [ ] EXIF: abrir la foto en Google Fotos / exiftool y comprobar ImageDescription, UserComment, Artist, GPSImgDirection y el XMP (`exiftool -xmp:all`). **Verificar que `ExifInterface.setAttribute(TAG_XMP, String)` escribe el paquete en el dispositivo real** (en el harness se usa un stub en memoria).
- [ ] Contador: 3 fotos seguidas → #0001…#0003; forzar fallo de guardado (almacenamiento lleno) y comprobar que no salta el número.
- [ ] Remote Config: `enabled_templates=CLASSIC` y `is_logo_enabled=false` ocultan opciones y estampan Clásica sin logo.
- [ ] Accesibilidad: TalkBack en el orden de campos (acciones Subir/Bajar) y en las muestras de color.

---

## Spec 016 · Ajustes rediseñados, notas rápidas y perfiles

**Decisiones**

- **Puertos nuevos (D-01)**: `WatermarkProfileRepository` (crear como copia del activo con contador a 0 y activarlo, renombrar, eliminar —si era el activo se activa el primero; nunca el último—, activar) y `NoteHistoryRepository` (recientes/fijadas globales, A-04), ambos sobre el mismo `DataStore<WatermarkPreferences>` (campos 11–14 ya existentes; sin cambio de esquema). Un archivo 1.x se convierte al perfil predeterminado antes de operar. Ids nuevos = UUID.
- **Reglas puras**: `ProfileRules.limitFor(remote) = min(5, max(1, remoto))`, nombres 1–24 caracteres (recortados); `NoteHistory` (recientes ≤ 10 sin duplicados y la última primero; fijadas ≤ 10; sugerencias = fijadas + recientes no fijadas).
- **Casos de uso**: `ManageProfilesUseCase` (límite, nombre, último perfil, reinicio de contador con `commitPhotoCounter(0)`), `ManageNotesUseCase` (guardar/aplicar nota → nota del perfil activo, activa el campo nota si no está vacía, límite remoto, sube a recientes; fijar con tope), `ManageAppLanguageUseCase`.
- **Nombre de archivo (RF-011)**: `PhotoFileNamer` → `IMG_[PROYECTO_]NNN.jpg` con contador (proyecto en mayúsculas ASCII, `_`, ≤ 20; ≥ 3 dígitos) o `IMG_aaaammdd_hhmmss.jpg`. Colisiones de nombre: MediaStore añade sufijo automáticamente.
- **Idioma (D-03)**: `PlatformAppLanguageRepository` (en `app/…/app/locale/`, paquete `com.oqaris.geonotecam.locale`) con `LocaleManager` solo en Android 13+; `res/xml/locales_config.xml` (es, en) y `android:localeConfig` en el manifiesto. En Android ≤ 12 la opción no se muestra.
- **Ajustes (D-02)**: pestañas Campos · Estilo · Cámara · General (`SettingsTab`, índice = `SettingsRoute.tab`; superado, ver «Spec 021» más abajo); selector de perfil y vista previa fija (alto máx. 220 dp) solo en Campos y Estilo (A-02/A-05); una `LazyColumn` por pestaña. Tres ViewModels: `SettingsViewModel` (marca, perfiles, contador, pestaña), `CameraSettingsViewModel`, `GeneralSettingsViewModel`. El logo pasó a la pestaña Estilo (`LogoSection`). Al cambiar de perfil se recarga la nota en edición.
- **General**: tema (Sistema/Claro/Oscuro, ya aplicado por `MainActivity`), colores del sistema solo si SDK ≥ 31, idioma, «Compartir sin ubicación por defecto» (se usa en la 017), Acerca de: versión desde `PackageManager` (D-04), política de privacidad (`PRIVACY_POLICY_URL` apunta a `docs/PRIVACY_POLICY.md` del repositorio en GitHub — **sustituir por la URL pública definitiva si el repo es privado**), licencias OFL leídas de `res/raw` en `Dispatchers.IO`.
- **Cámara**: chips «perfil» y «Nota» bajo el selector de relación; `ProfileSwitcherSheet` (perfiles con su contador) y `QuickNoteSheet` (campo con contador y límite remoto, sugerencias: toque = aplicar, pulsación larga = fijar/desfijar, aviso si se superan 10 fijadas).
- **Analítica**: `quick_note_saved` (`from_suggestion`), `profile_switched` (`source` camera/settings), `profile_created`, `settings_tab_selected` (`tab`) (superado por `settings_section_opened`, ver «Spec 021» más abajo).
- La carpeta de guardado sigue fuera (la añade la 017 a la pestaña Cámara). `CameraKoinGraphTest` enlaza los repositorios falsos nuevos.

**Validar en local (dispositivo físico)**

- [ ] Ajustes: la vista previa y el selector de perfil quedan fijos al desplazar Campos/Estilo; Cámara y General sin vista previa; volver desde la cámara con `SettingsRoute(tab = n)` (superado, ver «Spec 021» más abajo).
- [ ] Perfiles: crear 5, ver el sexto deshabilitado; Remote Config `max_profiles=2`; renombrar; eliminar el activo; cambiar desde el visor y comprobar que logo/plantilla/contador cambian.
- [ ] Nota rápida: guardar desde el visor, aplicar reciente, fijar con pulsación larga (TalkBack: comprobar que la acción larga es accesible), límite remoto de caracteres.
- [ ] Contador: reiniciar y comprobar `#0001`; nombres de archivo `IMG_PROYECTO_001.jpg` en la galería del sistema; colisión de nombre tras reiniciar (MediaStore debe añadir sufijo).
- [ ] Idioma: Android 13/14 elegir English/Español/Sistema (la Activity se recrea; comprobar que la cámara no queda en mal estado). Android 12: la opción no aparece.
- [ ] Tema oscuro/claro y Material You (Android 12+) aplicados al instante en Ajustes y Galería.
- [ ] Acerca de: versión correcta por sabor (dev/qa/prod), enlace de privacidad abre el navegador, licencias legibles.

---

## Spec 017 · Galería propia, ficha completa y compartir sin ubicación

**Decisiones**

- **Carpeta propia (Q-03)**: `PhotoStorageRepository.savePhoto(…, saveLocation)`; `MediaStoreDataSource` usa `RELATIVE_PATH` (`DCIM/GeoNoteCam` por defecto o `Pictures/GeoNoteCam`, elegible en Ajustes > Cámara) en Android 10+ y la columna `DATA` en Android 8–9. En 8–9 se pide `WRITE_EXTERNAL_STORAGE` (ya declarado con `maxSdkVersion=28`) junto con la cámara (D-04); si se niega, sigue el respaldo privado. **Constitución P4 y AGENTS.md enmendados** (A-04).
- **Listado (D-01)**: consulta ligera de MediaStore (`_ID`, nombre, `DATE_TAKEN` con respaldo `DATE_ADDED`) en ambas carpetas propias + archivos `.jpg` del respaldo privado, ordenados por fecha y paginados en memoria (60 por página). Las fotos antiguas de `DCIM/Camera` no aparecen.
- **Galería**: `GalleryScreen` con `LazyVerticalGrid` adaptativa, cabeceras «Hoy/Ayer/fecha larga» (`GalleryGrouping` puro por día local), carga al acercarse a 12 elementos del final, estado vacío con «Ir a la cámara», selección múltiple (pulsación larga), compartir (`ACTION_SEND`/`SEND_MULTIPLE` con `ClipData` y permiso de lectura) y borrar con confirmación.
- **Consentimiento de borrado (D-02)**: el adaptador intenta borrar y devuelve en `needsConsent` las URIs que lanzan `RecoverableSecurityException`; la pantalla lanza `MediaStore.createDeleteRequest` (Android 11+) y el ViewModel solo las quita si el usuario acepta. En Android 10 se informa «Algunas fotos no se pudieron eliminar».
- **Miniaturas**: `ContentResolver.loadThumbnail(128×128)` en Android 10+, decodificación submuestreada RGB_565 en anteriores y archivos privados; caché LRU de 150 entradas (~5 MB).
- **Visor**: `HorizontalPager` (`beyondViewportPageCount = 1`) sobre la lista de la galería; `loadPhoto(uri)` ubica la foto recorriendo hasta 20 páginas (si no la encuentra, muestra solo esa foto) y precarga más cerca del final. Nuevo botón «Ver galería» en el visor; la miniatura de la cámara sigue abriendo el visor.
- **Ficha**: dirección, nota, proyecto, autor y rumbo (desde EXIF/XMP de la spec 015), coordenadas en el formato del perfil activo (`GetPhotoDetailsUseCase` + `CoordinateFormatter`), «Abrir en mapa» (`geo:lat,lon?q=lat,lon(nombre)`, aviso si no hay app) y «Copiar coordenadas» (portapapeles + aviso).
- **Compartir sin ubicación (D-03)**: diálogo con «Quitar ubicación» (valor inicial = Ajustes > General); `createShareCopies` vacía `cacheDir/share`, copia, quita etiquetas GPS + ImageDescription + dirección del XMP (`ExifLocationStripper`) y devuelve URIs de `FileProvider` (`${applicationId}.fileprovider`, declarado en el manifiesto de `:core:storage` con `res/xml/share_paths.xml`; `:core:storage` añade `androidx.core.ktx`, ya presente en el catálogo). Límite de 100 fotos por envío.
- **Analítica**: `screen_view` (`gallery`), `photos_shared` (`count`, `without_location`), `photos_deleted` (`count`), `map_opened`, `coordinates_copied`. Se retiraron los eventos antiguos `photo_shared`/`photo_deleted` con la URI como parámetro (dato innecesario en analítica).

**Validar en local (dispositivo físico)**

- [ ] Android 14: foto nueva en `DCIM/GeoNoteCam` (Google Fotos > Carpetas); cambiar a `Pictures/GeoNoteCam` y comprobar ambas en la galería de la app.
- [ ] Android 9 (o emulador API 28): aceptar el permiso de almacenamiento → foto en `DCIM/GeoNoteCam`; negarlo → foto en respaldo privado visible en la galería de la app.
- [ ] Galería con > 130 fotos: desplazamiento fluido, cabeceras por día, memoria estable (Android Studio Profiler).
- [ ] Selección múltiple: compartir 3 por WhatsApp/Gmail (con y sin ubicación) y verificar con exiftool que la copia no tiene GPS ni dirección y el original sí.
- [ ] Reinstalar la app y borrar fotos antiguas desde la galería: debe aparecer el diálogo del sistema; aceptar/rechazar. **Nota:** tras reinstalar, Android 13+ puede no listar fotos de instalaciones anteriores sin permiso de lectura de medios (la app no lo pide en 2.0).
- [ ] Visor: deslizar entre fotos desde la miniatura de la cámara y desde la rejilla; borrar la foto actual pasa a la siguiente.
- [ ] Ficha: «Abrir en mapa» con Google Maps/Petal Maps/OsmAnd; teléfono sin app de mapas → aviso; «Copiar coordenadas» en UTM/DMS según el perfil.

---

## Spec 018 · Estampar una foto existente y lanzamiento 1.0.3

**Decisiones**

- **Entrada (A-01, D-02)**: icono «Estampar foto existente» (`AddPhotoAlternate`) en la barra superior de la galería, visible solo si `RemoteAppConfig.isImportEnabled` (`ObserveImportAvailabilityUseCase`, RF-002). Abre `PickVisualMedia(ImageOnly)`: sin `READ_MEDIA_IMAGES` ni permiso de almacenamiento; la URI elegida se lee con el permiso temporal del selector mientras vive la Activity.
- **Lectura (`ImportedPhotoReader` en `:core:storage`)**: lee los bytes una vez, obtiene dimensiones con `inJustDecodeBounds` (si no hay dimensiones → `AppResult.Error` → «No se pudo abrir la imagen», RF-006, registrado con `CrashReporter.recordException`), y del EXIF la orientación (`rotationDegrees`), la fecha (`DateTimeOriginal` → `DateTime`) con desplazamiento (`OffsetTimeOriginal` → `OffsetTime`) y el GPS (`latLong` + altitud). `ExifDateParser` es puro: sin desplazamiento se interpreta en la zona del dispositivo; vacía, `0000:00:00 00:00:00` o mal formada → sin fecha.
- **Origen de los datos (`ImportDataResolver`, puro)**: por defecto «Datos de la foto» si hay fecha **o** ubicación EXIF; si no, «Datos actuales». Con «Datos de la foto» lo que falta se sustituye por la hora actual o se estampa sin ubicación, con aviso junto al dato (RF-004). Con «Datos actuales» la hora se toma **en el momento de guardar** y la ubicación con `LocationRepository.getCurrentCoordinates()` (sin permiso o GPS apagado → sin ubicación + aviso + `CrashReporter.log`).
- **Caso de uso propio (A-02, D-01)**: `StampExistingPhotoUseCase` en `:feature:gallery:domain` (la galería no depende de la feature de cámara). Aplica la configuración **efectiva** del perfil activo (`effectiveFor(remote)`: plantilla habilitada y logo), etiquetas localizadas, calidad JPEG y carpeta de Ajustes > Cámara, el logo si está activo, y el contador: el número es `contador + 1` y **solo se confirma si la copia se guardó**. Sin rumbo (no se conoce la orientación de la cámara que tomó la foto) ni espejo.
- **Copia, no edición (RF-005)**: el motor vuelve a codificar la imagen (sin el EXIF original; la orientación ya queda aplicada en píxeles) y `savePhoto` escribe el EXIF/XMP con los datos elegidos en la carpeta propia. El original no se toca. PNG/WebP/HEIF se guardan como JPEG; HEIF solo se decodifica en Android 9+ (en 8 se informa como ilegible).
- **Vista previa fiel (RNF-001, RNF-003)**: imagen decodificada desde los bytes con `inSampleSize` (lado mayor ≤ 1440 px) y girada según EXIF en `Dispatchers.Default`, dentro de un contenedor con la proporción final; encima `WatermarkSpecOverlay` con el contenido de `WatermarkTextBuilder` (fecha, coordenadas, dirección, nota, proyecto, autor y número del contador) y el logo submuestreado.
- **Navegación**: `ImportPhotoRoute(photoUri)`; al guardar se abre el visor con la copia y la pila vuelve a la galería (`popUpTo(GalleryRoute)`). La galería recarga al volver a primer plano (`onScreenResumed`, salvo la primera vez y en modo selección) para mostrar la copia nueva.
- **Analítica**: `screen_view` (`import_photo`) y `photo_imported` con `data_source` = `photo` | `current` (RF-007).
- **Versión (RF-008, A-04)**: `versionName` 1.0.3 y `versionCode` 5 en `AndroidBuildConfig` (aplica a todos los sabores). Era 2.0.0; el 2026-10-26 el propietario decidió publicar como 1.0.3 (spec 018, A-06).
- **Notas de tienda (RF-009)**: `distribution/whatsnew/whatsnew-es-419` (465 caracteres) y `whatsnew-en-US` (441). Resumen ampliado en [`release-notes-1.0.3.md`](release-notes-1.0.3.md).
- **Privacidad (RF-010)**: `docs/PRIVACY_POLICY.md` (fecha 25-10-2026) describe sensores de orientación (brújula, nivel, declinación), importación con el selector de fotos, logo en almacenamiento privado, copias para compartir sin ubicación, carpeta `DCIM/GeoNoteCam`/`Pictures/GeoNoteCam`, permiso de almacenamiento en Android 8–9, perfiles/notas locales y servicios de Huawei AppGallery Connect.
- **Icono (RF-011, A-03, D-03)**: vectores de fondo, primer plano y monocromo recoloreados en [`branding/`](branding/README.md) con vista previa y pasos para copiarlos al submódulo `app/src/prod/res` (repositorio `geonotecam-branding`, sin acceso desde esta sesión).

**Validar en local**

- [ ] Galería > «Estampar foto existente»: elegir una foto de la cámara del sistema **con** GPS → origen «Datos de la foto», marca con su fecha y coordenadas; guardar → la copia aparece en `DCIM/GeoNoteCam` y en la galería; el original sigue igual (comparar con exiftool).
- [ ] Foto **sin** GPS (o captura de pantalla) → aviso «La foto no tiene ubicación»; foto sin fecha EXIF (p. ej. descargada de WhatsApp) → aviso de hora actual o origen «Datos actuales» por defecto.
- [ ] Foto vertical con orientación EXIF 90°/270°: vista previa y copia derechas, marca en la esquina correcta.
- [ ] HEIF en Android 9+ y en Android 8 (debe decir «No se pudo abrir la imagen»); PNG y WebP.
- [ ] «Datos actuales» con el GPS apagado o sin permiso de ubicación → sin ubicación y aviso.
- [ ] Contador activo: importar dos veces la misma foto → dos copias con números consecutivos; forzar un error de guardado no consume número.
- [ ] Remote Config `is_import_enabled = false` (Firebase y AGC) → el icono desaparece de la galería. La clave es `is_import_enabled` (`RemoteConfigDefaults.KEY_IS_IMPORT_ENABLED`, valor por defecto `true`); darla de alta en ambas consolas.
- [ ] Foto de 50–100 MP: la vista previa no dispara la memoria (Profiler) y el motor avisa si reduce la resolución.
- [ ] `./gradlew assembleProdGmsRelease bundleProdGmsRelease` y `assembleProdHmsRelease`: `versionName` 1.0.3 / `versionCode` 5; Ajustes > General > Acerca de muestra «2.0.0».
- [ ] Copiar los vectores de `docs/plan-2.0/branding/` al submódulo y revisar el icono (claro, oscuro, temático, máscaras).
- [ ] Publicar la política actualizada en la URL pública y actualizar la sección de seguridad de datos de Google Play y AppGallery (sensores sin permiso, fotos elegidas por el usuario, sin datos compartidos con terceros salvo diagnósticos).
- [ ] Capturas de tienda y gráfico 1024×500 con la interfaz 2.0 (fuera de alcance de la spec).

---

## Spec 021 · Centro de ajustes y secciones (rediseño 2.1)

- Supera la parte de Ajustes de la 011 y la 016: ya no hay pestañas. `SettingsTab`, `SettingsRoute(tab)` y `settings_tab_selected` desaparecen.
- Navegación: `SettingsGraphRoute` → `SettingsHubRoute` (centro: tarjeta de vista previa + grupos con resumen) y `SettingsSectionRoute(key)` (una subpantalla por sección). La pantalla que registra `screen_view` es `SettingsHubScreen`.
- Analítica: `settings_section_opened` sustituye a `settings_tab_selected`; `quick_note_saved`, `profile_switched` y `profile_created` siguen vigentes.
- `PhotoFileNamer` pasa de `:core:storage` a `:core:model` (`naming`).
- Decisiones de la implementación: `docs/plan-2.0/redesign-2.1/decisions-log.md`.
- Comprobaciones en dispositivo de 019–022 (2026-10-26): ver la sección «Comprobaciones en dispositivo · specs 019–022» al final de este archivo.

## Resumen final · estado de 2.0 y qué hacer mañana

**Implementado en el repositorio (rama `docs/plan-2-0-handoff`)**: specs 010 a 018 con `spec.md`, `plan.md` y `tasks.md` aprobados por delegación y **todas las tareas marcadas `[x]`**. Una entrega por spec (commits `feat(...)`), más esta bitácora.

**Verificado en el entorno remoto** (ver §0): suite JVM completa en verde (módulos puros + ViewModels + adaptadores Android con `android.jar` *mockable*), compilación de todo el código Compose contra Compose Desktop, `ktlintCheck` sobre todos los `.kt`, paridad ES/EN de `strings.xml` y `validate.py --feature NNN` sin errores ni avisos en las specs 010 a 018 (el `validate.py` global sigue mostrando errores de formato **previos** en las specs 001–009, que no se tocaron).

**No verificable aquí** (hay que hacerlo en local, en este orden):

1. `./gradlew clean ktlintCheck testDebugUnitTest lintDebug` — confirma que los *stubs* del harness no ocultaron errores de firma (AndroidX, CameraX 1.4, Navigation tipada, Activity Result, `ExifInterface`).
2. `./gradlew assembleDevGmsDebug assembleDevHmsDebug` — variantes `gms`/`hms` de `core:location`/`core:telemetry` y grafo Koin de `app` (las pruebas del grafo Koin de `app` corren en este paso).
3. Recorrer las listas «Validar en local» de cada spec (010 → 018) en un teléfono Android 14 físico, uno Huawei/HMS y un emulador API 26/28.
4. Copiar el icono al submódulo de marca, generar capturas y publicar la política.
5. Etiquetar `v1.0.3` / `huawei-v1.0.3` para disparar `release-prod.yml` y `release-huawei.yml`.

**Riesgos que conviene mirar primero**: la vista previa fiel y el recorte por relación de aspecto (spec 012) en dispositivos con sensores 4:3 y 16:9 reales; el bloqueo AE/AF y el dial de zoom (spec 013) en cámaras con varias lentes; la carpeta propia y el borrado con consentimiento en Android 10/11+ (spec 017); y el listado de fotos de instalaciones anteriores en Android 13+ (la app no pide permiso de lectura de medios).

---

## Validación local · 2026-10-25 (Android Studio, moto g84 Android 15, Galaxy S24 Ultra Android 16, emulador API 26)

**Herramientas**: `./gradlew clean ktlintCheck testDebugUnitTest lintDebug`, `assembleDev{Gms,Hms}Debug`, `assembleProd{Gms,Hms}Release`, `bundleProdGmsRelease`, todo en verde tras las correcciones. Release: `versionName` 2.0.0, `versionCode` 5, R8 con `mapping.txt` (firma de debug en local; la real la pone CI).

**Fallos encontrados y corregidos** (cada uno con su commit `fix(...)` y, cuando era lógica, su prueba de regresión):

| # | Fallo | Causa | Corrección |
|---|-------|-------|------------|
| 1 | La 2.0 se cerraba al arrancar (`ClassCastException`) | Koin indexa por clase sin genéricos: los tres `DataStore<T>` se pisaban | Calificadores `named(...)` por DataStore + `DataStoreModuleTest` |
| 2 | Al actualizar desde 1.x se perdía el formato de fecha | `legacyToDomain` dejaba `dateStyle = ISO_SECONDS`, que manda sobre el patrón | `DateStyle.fromPattern(patrón)` + aserción en `WatermarkPreferencesV1MigrationTest` |
| 3 | El visor no deslizaba entre fotos (RF-007, spec 017) | `detectTransformGestures` consumía todo arrastre a 1x | Gesto propio: solo consume con pellizco o zoom |
| 4 | Al girar, el visor saltaba a otra foto | `loadPhoto` se repetía tras recrear la Activity | Idempotente por ruta + prueba |
| 5 | Sin foto en la sesión no se podía abrir la galería | Botón deshabilitado sin última foto (resto de 1.x) | Siempre habilitado; el `NavHost` ya enruta a la galería |
| 6 | Ajustes: la vista previa tapaba el selector de perfil y no mostraba la marca | Tarjeta 3:4 medida por ancho dentro de 220 dp | La tarjeta se ajusta al alto (spec 016, A-06) |
| 7 | Ajustes: la pestaña volvía a «Campos» al girar | `LaunchedEffect(initialTab)` se repetía | Se aplica una sola vez (A-07) |
| 8 | Ajustes y «Estampar foto» inutilizables en horizontal | Vista previa fija + contenido en una columna | Dos columnas en horizontal (A-06, decidido con el propietario) |
| 9 | Cámara en horizontal: chips solapados | `Modifier.rotate` no gira el espacio ocupado | `rotateWithBounds` + perfil/nota solo icono de lado |
| 10 | Ficha: fecha en formato EXIF crudo | Sin formatear desde 1.x | `ExifDateParser.formatForDisplay` |
| 11 | Enlace de política de privacidad 404 | Repositorio privado | Apunta al gist publicado en Google Play |
| 12 | Pruebas que solo pasaban con los *stubs* | Grafo Koin de galería incompleto; EXIF sobre archivo vacío | Fakes añadidos; JPEG mínimo válido |
| 13 | `lintDebug` fallaba (ya en 1.0.2) | Falso positivo `ProduceStateDoesNotAssignValue` con K2 | `lint.xml` lo ignora (reactivar al subir el BOM) |

**Verificado en dispositivo**: migración real 1.x → 2.0 (nota, posición, formato, campos); 4:3/16:9/1:1/Full con dimensiones correctas y marca en la misma esquina; EXIF con GPS, altitud y dirección; carpeta `DCIM/GeoNoteCam`; galería, visor, ficha, «Abrir en mapa» (Google Maps) y «Copiar coordenadas»; compartir sin ubicación (la copia sale sin GPS ni dirección, el original los conserva); idioma ES/EN en Android 15 sin dejar la cámara en mal estado; enlace de privacidad; 0.6x–10x en S24 Ultra; disparo con volumen en Samsung sin cambiar el volumen; variante HMS en un teléfono sin HMS (ubicación por el respaldo nativo, sin cierres); Android 8: permisos juntos, guardado en DCIM y respaldo privado al negar almacenamiento; icono nuevo en el lanzador; fuentes 675 KB.

**Pendiente (decisión o acción del propietario)**:

- **Ubicación al estampar una foto existente (spec 018)**: decidido el 2026-10-26 (A-05): se acepta que el selector de fotos retire el GPS; «Datos de la foto» aporta solo la fecha y «Datos actuales» cubre la ubicación. Sin `ACCESS_MEDIA_LOCATION`.
- Vista previa de la marca en la cámara: en posición «arriba» queda bajo los chips de perfil/nota (se deja así, decisión del propietario 2026-10-26).
- Publicar en el gist la política 2.0 (`docs/PRIVACY_POLICY.md`), dar de alta las claves de Remote Config (incluida `is_import_enabled`) en Firebase y AGC, y actualizar la seguridad de datos en las tiendas.
- Hacer *push* del submódulo `geonotecam-branding` (commit del icono 2.0) antes que la rama principal, o CI no podrá clonar el puntero nuevo.
- No probado con herramientas automáticas: TalkBack, brújula/rumbo frente a una brújula real, nivel y su desregistro (`dumpsys sensorservice`), sonido obligatorio por región, Remote Config con valores remotos, fotos de 50–100 MP en el Profiler y capturas de tienda.

---

## Comprobaciones en dispositivo · specs 019–022 (2026-10-26)

**Dispositivos**

- **E36**: emulador API 36 (1080×2400, 420 dpi, navegación de 3 botones). Vertical y las dos horizontales (giro de la cámara con el acelerómetro simulado), claro y oscuro, EN y ES, fuente 100 % y 130 %.
- **E26**: emulador API 26 (411×731 dp y ventana de 360 dp con `wm size 945x1680`), ES/EN, claro/oscuro, 100 % y 130 %. Su cámara emulada entrega JPEG inválidos, así que no se puede capturar.
- **moto**: moto g84 (Android 15, tema de la app «Oscuro», es-US). **S24**: Galaxy S24 Ultra (Android 16, tema «Sistema» = claro, colores del sistema apagados, es-PE). No se cambió ningún ajuste del sistema. Estaban tumbados con el giro automático activado: la cámara se vio con el contenido girado y el resto de pantallas en horizontal. Fuera de la cámara no se vio nada en vertical.

Leyenda: **OK** pasa · **F→C** fallaba y está corregido (verificado en E36) · **F** falla (corregido después, sin volver a probar en ese dispositivo) · **—** no probado · **n/p** no se puede en ese dispositivo.

Corrección final: `./gradlew ktlintFormat ktlintCheck testDebugUnitTest assembleDevGmsDebug assembleDevHmsDebug` en verde. Commits `a0e162e`, `c1d5d97`, `a277caa`, `b99f5cf` y `8f5b8eb`. El APK devGms nuevo está instalado en los dos teléfonos, pero en ellos no se ha vuelto a comprobar nada. Las tareas 019 T24, 020 T13, 021 T24 y 022 T15 **siguen sin marcar** porque les faltan las comprobaciones del propietario. Decisiones: [`redesign-2.1/decisions-log.md`](redesign-2.1/decisions-log.md).

## Spec 019 · T24 (controles del sistema de diseño)

| Punto | E36 | E26 | moto | S24 | Evidencia / corrección |
|---|---|---|---|---|---|
| (1) Botones de la cámara translúcidos con borde fino; giran con el sensor sin reiniciar la vista previa | OK | OK | OK | OK | 48 dp; logcat sin reapertura de Camera2 |
| (2) Filas con interruptor propio; «Nivel de horizonte» persiste | OK | OK | OK | OK | un nodo conmutable por fila |
| (2) Subtítulos de «Usar colores del sistema» y «Licencias» completos en 2 líneas | OK | OK | — | — | ES al 130 % |
| (2) «Tema» y «Tamaño» segmentados a lo ancho; chips de perfil y plantilla | OK | OK | OK | OK | segmento elegido con acento |
| Etiquetas del segmentado Captura › Cuadrícula legibles | F→C | — | F | — | «Diago…» al 100 % en ES (en el moto, 39 dp y cortado en horizontal). Ahora cada segmento se ajusta a su etiqueta y, si no caben, pasan a una segunda fila (A-18) |
| (2) Cabeceras de 11 sp en gris, título de 28 sp, tarjetas sin sombra | OK | OK | OK | OK | |
| (2) Diálogos del catálogo a 17 sp; diálogos propios a 28 sp en ≤ 2 líneas | OK | OK | — | — | |
| (3) Compartir: interruptor propio y subtítulo de «Quitar ubicación» completo | OK | OK | OK | OK | 4 líneas a 360 dp |
| Iconos de la barra de estado legibles en tema claro | F→C | — | — | F | iconos blancos sobre fondo claro. Ahora `enableEdgeToEdge()` + `SystemBarsAppearance` |
| Título de cabecera sin recortar al 130 % en ES | F→C | OK | — | — | «Contador y nombre d…», «2 selecciona…». Ahora ocupa hasta 3 líneas y baja hasta 18 sp (A-19) |
| Chip discontinuo «+ Nuevo» expuesto como botón | F→C | — | F | F | era `checkable`; ahora tiene rol Button (A-20) |
| Etiqueta «1,0x» del zoom dentro del círculo (360 dp, 130 %) | F→C | F | — | — | `ShrinkToFitText` |
| (4) Controles ≥ 48 dp | OK | OK | OK | OK | volcados de uiautomator |
| (2) «Rumbo» al 45 % sin brújula | n/p | n/p | n/p | n/p | todos tienen magnetómetro |
| (2) Vista previa #1A1F23 con borde #D5DAE0 | n/p | n/p | n/p | n/p | la sustituyó la tarjeta del centro de ajustes (021) |
| (4) TalkBack e inspector; (5) vistas previas de Studio; (7) ripple; (8) colores del sistema con dos fondos | — | — | — | — | necesitan a una persona |

**Pendiente del propietario**

- [ ] S24 con «Usar colores del sistema» y dos fondos distintos: el acento se lee bien.
- [ ] TalkBack real y Accessibility Scanner en Ajustes y en la cámara.
- [ ] Ripple al tocar cada control.
- [ ] Vistas previas de Android Studio de los 11 controles.
- [ ] En un teléfono, en vertical y con la fuente al 130 %: Captura › Cuadrícula y las cabeceras largas.

## Spec 020 · T13 (cámara inmersiva con carril)

| Punto | E36 | E26 | moto | S24 | Evidencia / corrección |
|---|---|---|---|---|---|
| Sobre la imagen solo hay píldora, Ajustes, carril y bloque inferior | OK | OK | OK | OK | |
| Franjas grafito con 4:3 y 16:9; ninguna con Full | OK | OK | OK | OK | |
| Sin permisos no hay controles y salen los diálogos de permiso | OK | OK | — | — | |
| Píldora «perfil · nota» o «Añadir nota»; girada, ≤ 200 dp | OK | OK | OK | OK | 48×200 dp con elipsis |
| La píldora abre una sola hoja (perfiles, #NNNN, nota) | OK | OK | OK | OK | |
| La hoja sigue abierta al cambiar de perfil y muestra su nota | OK | — | OK | — | |
| Guardar o tocar una sugerencia cierra la hoja; la píldora y la marca muestran la nota | OK | OK | OK | — | |
| La pulsación larga fija la nota sin cerrar la hoja | OK | — | — | — | no se tocaron las notas del propietario |
| Carril flash, relación, cuadrícula, nivel y temporizador con descripción de estado, 48 dp y acento si está activo | OK | OK | OK | OK | |
| Botón de relación con el texto dentro del círculo | OK | OK | OK | OK | |
| Selector alineado con su botón también con aviso de recorte (salvo 4:3, sin aviso) | F→C | OK | F | F | con aviso se desplazaba 16 dp (40 dp en horizontal) y en el moto invadía la barra de estado. Ahora la fila siempre se centra en el botón y el aviso queda dentro de la zona segura (A-15) |
| Aviso de recorte legible en ES al 130 % | F→C | — | — | — | se salía por la izquierda. Ahora tiene ancho máximo y hasta 3 líneas |
| Elegir una relación cierra el selector y la aplica | OK | OK | OK | OK | |
| Tocar la imagen, el flash, la píldora o Ajustes, o pulsar «Atrás», solo cierra el selector | OK | OK | OK | OK | |
| Disparador y volumen cierran el selector y capturan; 2x actúa y lo deja abierto | OK | n/p | — | OK (2x) | en los teléfonos no se hicieron fotos |
| Al girar, el contenido gira sin reiniciar la vista previa y el selector gira con su botón | OK | OK | OK (estático) | OK (estático) | |
| Disparador con descripción accesible | F→C | F | F | F | ahora «Capturar foto» |
| Error de captura con texto traducido (no «DecodeFailed») | — | F | — | — | ahora es un recurso de texto; lo cubre `CameraViewModelTest`, sin reproducir en dispositivo |
| Permiso: el aviso del sistema salía dos veces y «Cancelar» no hacía nada | F→C | F | — | — | ahora sale un solo aviso, y «Cancelar» deja un marcador con «Conceder permisos» o «Abrir Ajustes» |
| Zoom: 0.6x y 10x en el S24, 8x en el moto (013 A-05) | — | — | OK | OK | |
| Animación de 300 ms, contraste sobre pared blanca, TalkBack real | — | — | — | — | necesitan a una persona |

**Pendiente del propietario**

- [ ] Girar los teléfonos de verdad (vertical y las dos horizontales): el contenido gira en unos 300 ms sin reiniciar la vista previa.
- [ ] Contraste de la píldora, el carril y el selector apuntando a una pared blanca.
- [ ] Con TalkBack y el selector abierto, el foco solo llega al velo, a las opciones y al bloque inferior.
- [ ] En el moto, en horizontal con 16:9 o Full: el selector ya no invade la barra de estado.
- [ ] Con el selector abierto, el disparador y el botón de volumen lo cierran y hacen la foto.

## Spec 021 · T24 (centro de ajustes y secciones)

| Punto | E36 | E26 | moto | S24 | Evidencia / corrección |
|---|---|---|---|---|---|
| Cabecera «Ajustes» / «Settings» | OK | OK | OK | OK | |
| Centro con 4/3/3 filas, iconos y resúmenes coherentes; carpeta en Plex Mono | OK | OK | OK | OK | |
| Tarjeta 9:4 en vertical; píldora → Perfiles, «Editar marca» → Campos | OK | OK | — | — | en los teléfonos no se vio en vertical |
| En horizontal, la píldora y «Editar marca» quedan dentro de la tarjeta | F→C | F | F | F | sobresalían y tapaban la marca. Ahora están anclados a la tarjeta y en horizontal el botón va debajo (A-19). El caso estrecho de 731×411 dp no se volvió a probar |
| Cabecera de subpantalla con el grupo encima, sin recortar al 130 % | OK | OK | OK | OK | |
| El cambio de plantilla en Estilo se ve en la fila y en la tarjeta | OK | — | — | OK | |
| Atrás: sección → centro → cámara | OK | OK | OK | OK | |
| La sección se conserva al girar | OK | — | n/p | n/p | |
| Dos columnas en horizontal (centro, Campos, Estilo); ancho completo en el resto | OK | OK | OK | OK | |
| El mosaico pasa a acento o apagado al alternar un campo | OK | OK | — | — | no se tocaron los campos del propietario |
| «Reordenar» desplaza a «Orden de los campos» | OK | OK | OK | — | |
| Aviso de máximo de perfiles | OK | OK | — | — | |
| Un doble toque no apila pantallas | OK | OK | — | — | |
| Descripciones accesibles («Perfil de marca: X…», «Volver a la cámara») | OK | OK | OK | OK | solo vistas en los volcados |
| Icono «⋮» de Perfiles visible en tema oscuro | F→C | — | — | — | era negro sobre fondo oscuro; ahora `onSurface` |
| Contador al 130 % en ES («Siguiente foto: #0…») | F→C | — | — | — | «Reiniciar contador» va debajo del valor |
| «Rumbo» desactivado sin brújula | n/p | n/p | n/p | n/p | todos tienen brújula |

**Pendiente del propietario**

- [ ] En los dos teléfonos, en vertical y en horizontal: la píldora y «Editar marca» quedan dentro de la tarjeta del centro (en horizontal, el botón debajo).
- [ ] En los teléfonos, con tema claro y oscuro y fuente al 130 %: Contador, Perfiles («⋮» visible) y cabeceras largas.
- [ ] TalkBack real en el centro de ajustes y en una sección.

## Spec 022 · T15 (galería renovada)

| Punto | E36 | E26 | moto | S24 | Evidencia / corrección |
|---|---|---|---|---|---|
| (1) Botón redondo, «Galería» a 28 sp, «Estampar foto» con la config remota activa, «Seleccionar fotos» solo si hay fotos | OK | OK | OK | OK | el caso con la config remota apagada no se probó |
| (1)/(6) En horizontal, la cabecera y la barra del visor no quedan bajo la barra de navegación lateral | F→C | — | F | F | ignoraban el margen horizontal; ahora `safeDrawing.only(Top + Horizontal)` |
| (2) Modo selección: acciones deshabilitadas, «3 seleccionadas» con borde y marca, deseleccionar todo vuelve, Cancelar sale | OK | OK | OK | OK | |
| Singular «1 seleccionada» | F→C | F | — | — | ahora `<plurals>`; también «Se eliminará 1 foto» |
| Título de selección al 130 % en ES («2 selecciona…») | F→C | — | — | — | corregido con la cabecera de 019 A-19 |
| (3) Hoy · N / Ayer · 1 / día sin año / otro año con año, en ES y EN | OK | OK | OK (Hoy/Ayer) | OK (Hoy/Ayer) | |
| (4) 3 columnas, 5 dp, esquinas de 8 dp en vertical; más columnas en horizontal | OK | OK | OK (horiz.) | OK (horiz.) | 8 y 6 columnas en los teléfonos |
| (5) Galería vacía con «Ir a la cámara» | n/p | OK | n/p | n/p | no se borran fotos |
| (6) Visor: cinco botones redondos, nombre en fuente de datos, un nombre largo no mueve los botones (también a 360 dp en API 26) | OK | OK | OK | OK | |
| (7) Ficha con dos botones secundarios apilados con icono | OK | OK | OK | OK | «Abrir en mapa» abre Google Maps |
| (8) «Estampar foto»: barra actual, selector nuevo, «Guardar copia»; «Volver» si hay error | OK | OK | OK | OK | «Volver» solo se vio en E26 (JPEG corrupto) |
| (9) Sin sombras; botones ≥ 44 dp con descripción; «Foto X, seleccionada» | OK | OK | OK | OK | |
| (10) Títulos de diálogo a 17 sp en una línea, bien al 130 % | OK | OK | OK | OK | |
| Android 8: compartir sin ubicación, borrar y estampar una copia | — | OK | — | — | |

Observación sin cambio: en el S24, «Estampar foto» dice que una foto con GPS no tiene ubicación. Lo causa el selector de fotos y ya se aceptó en la 018 (A-05).

**Pendiente del propietario**

- [ ] En los dos teléfonos en horizontal: «Seleccionar fotos» o «Eliminar» de la galería y «Eliminar» del visor ya no quedan bajo la barra de navegación.
- [ ] Tema claro: iconos de la barra de estado legibles en Galería y en «Estampar foto».
- [ ] Fuente al 130 % en un teléfono: cabecera de selección y títulos de diálogo.

## Cierre de las comprobaciones en dispositivo de 019-022 (2026-10-26)

- El propietario dio por hechas las comprobaciones manuales que necesitan a una persona: giro real de los teléfonos, tema y fuente al 130 % en ellos, TalkBack real, ripple, S24 con colores del sistema y dos fondos, contraste sobre pared blanca y vistas previas de Android Studio.
- Los 14 defectos corregidos tras las comprobaciones automáticas se volvieron a comprobar en el emulador API 36. El que no se corrigió (el S24 no lee el GPS de una foto elegida en el selector) es la limitación ya aceptada en la spec 018, A-05.
- Estado final: `./gradlew ktlintCheck testDebugUnitTest lintDebug assembleDevGmsDebug assembleDevHmsDebug` → BUILD SUCCESSFUL; `validate.py --feature` 018-022 → 0 errores. Se marcan 019 T24, 020 T13, 021 T24 y 022 T15.

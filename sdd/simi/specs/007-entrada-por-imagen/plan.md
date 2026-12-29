# Plan técnico 007: Entrada por imagen

> **Estado:** Aprobado
> **Aprobado:** 2026-10-24, por delegación de David Bernardo, con su aprobación del 2026-10-24, tras la auditoría de la puerta 2 del mismo día (§11: 14 hallazgos, ninguno bloqueante tras incorporar sus resoluciones).
> **Especificación:** [spec.md](spec.md) · **Constitución:** `docs/constitution.md`
> **Desglose antes de implementar:** las tareas se desglosaron el mismo día, con la T01 como puerta de los nombres que la 007 toma de la 002, la 005 y la 006, como hizo la 006 con su T01.

## 1. Resumen del enfoque

La imagen es una vía de entrada más del traductor, como la voz de la 006, y se construye con la misma forma: un puerto en `:core:model` por cada cosa que el dominio necesita del teléfono (reconocer texto en una imagen y guardar una foto temporal), un adaptador nuevo `:core:ocr` que los implementa con ML Kit Text Recognition (modelo latino empaquetado, sin red) y con la caché privada de la app, casos de uso Kotlin puro en `:feature:translate:domain` (la disponibilidad por bandera, preparar y descartar la captura, reconocer con plazo y evento de analítica, y la selección de líneas como regla pura), y en `:feature:translate:presentation` un controlador `ImageInputController` que el `TranslateViewModel` crea con su `viewModelScope`, igual que `DictationController`. La cámara y el selector de fotos son los del sistema, lanzados desde la `TranslateRoute` con `rememberLauncherForActivityResult` (`TakePicture` sobre un `Uri` de `FileProvider` en `cacheDir`, y `PickVisualMedia`): sin permisos de cámara ni de almacenamiento (A-01). Lo reconocido se elige en una hoja inferior del propio traductor (`ImageTextSheet`): líneas con casilla y campo editable, contador contra el límite de la 002 y «Traducir», que deja el texto en el campo con fuente imagen y, con «Traducir al terminar» activa, lo manda al motor (A-03). La foto temporal se borra al cerrar la hoja (RF-009) y nunca entra en la galería. La analítica recibe un solo `image_input_finished` por reconocimiento, con el origen, el número de líneas en tramos y el resultado, nunca la imagen ni el texto (RF-011, P8).

## 2. Componentes existentes a reutilizar

| Componente existente | Ubicación | Para qué se usa aquí |
|----------------------|-----------|----------------------|
| `DictationController`, `DictationOutcome`, `DictationUseCases` (006, D-04) | `feature/translate/presentation/.../voice/`, `feature/translate/domain/.../DictationUseCases.kt` | El patrón del controlador de una vía de entrada con su `data class` de casos de uso: `ImageInputController` e `ImageInputUseCases` se escriben igual; el ViewModel solo cablea intenciones y resultados |
| `TranslateViewModel` (`applyDictation`, `request`, `DICTATED_KEY`, `setComposerOpen`) | `feature/translate/presentation/.../TranslateViewModel.kt` | Aplicar un texto de fuera al campo, traducir con fuente y cerrar la hoja al confirmarse el inicio; la clave `DICTATED_KEY` pasa a guardar la fuente (D-08) |
| `ComposerSheet`, `MakiBottomSheet`, `ComposerVisibility`, `FieldFocus.Quiet` (002 D-19, 006 D-10) | `feature/translate/presentation/.../components/ComposerSheet.kt`, `core/designsystem/.../MakiBottomSheet.kt` | La hoja de selección es otra `MakiBottomSheet` del traductor (D-04); tras «Traducir», la hoja de escritura se abre con foco sin teclado, como tras un dictado |
| `EntryButtons`, `EntryButtonsUi`, `MakiFloatingButton` (006, D-07) | `feature/translate/presentation/.../components/FloatingControls.kt` | El botón «Imagen» es otro flotante de la columna del lápiz, encima de «Dictar» (A-06) |
| `rememberMicrophonePermissionRequest`, `LocalMicrophoneRationale` (006, D-05, D-18) | `feature/translate/presentation/.../voice/MicrophoneRationale.kt` | El patrón de lanzar un contrato de resultado desde la Route con `rememberSaveable` para lo que debe sobrevivir a la recreación; `rememberImageLaunchers` lo sigue (D-05) |
| `FakePermissionDialog`, `VoiceTestSupport`, `PortOverrides`, `launchApp`, `SpeechGatewayRule` (006, D-18) | `app/src/androidTest/.../VoiceTestSupport.kt`, `SettingsTestSupport.kt` | El `ActivityResultRegistry` falso se generaliza a `FakeSystemDialogs`, que contesta también `TakePicture` y `PickVisualMedia`; `PortOverrides` gana los dos puertos nuevos (D-13) |
| `CheckVoiceInputUseCase`, `ObserveVoiceAutoTranslateUseCase` | `feature/translate/domain/` | `CheckImageInputUseCase` lee `imageInputEnabled` igual; «Traducir al terminar» se lee con el mismo caso de uso, sin copiarlo (A-03) |
| `AppConfig.imageInputEnabled`, `RemoteConfigKey.FEATURE_IMAGE_INPUT`, `remote_config_defaults.xml` (001) | `core/model/.../config/AppConfig.kt`, `core/remoteconfig/` | La bandera ya existe con su valor por defecto `true`; no hay clave nueva (P9) |
| `InputSource.Image`, `AnalyticsEvent.TranslationRequested` (002) | `core/model/.../analytics/` | La fuente «imagen» de la traducción ya está tipada; solo hay que producirla |
| `AnalyticsEvent`, `AnalyticsEventMapper`, `FakeAnalyticsTracker.ALLOWED_PARAMETERS`, `VoiceInput.kt` (006, D-14) | `core/model/.../analytics/`, `core/analytics/`, `core/testing/` | `ImageInputFinished` se añade con el mismo molde que `VoiceInputFinished`: enums cerrados y un `when` propio del mapper |
| `TextLimiter`, `ObserveTextLimitUseCase`, `TextForEngine` (002) | `feature/translate/domain/` | El límite remoto que mide el contador de la hoja de selección; la normalización del texto al traducir |
| `AppResult`, `AppLogger`, `DispatcherProvider` (001) | `core/common/`, `core/model/.../logging/` | Los fallos del adaptador son valores; lo inesperado se registra sin contenido (P6, P8) |
| `:core:speech` (`build.gradle.kts`, manifiesto propio, `speechModule`) (006, D-02) | `core/speech/` | El molde del adaptador Android con manifiesto fusionable y módulo Koin: `:core:ocr` lo copia |
| `ThirdPartyNotices`, `coveredCoordinates`, `tools/check_licenses.py`, `transitivas.py` (005, D-13) | `feature/settings/presentation/.../licenses/`, `specs/005-ajustes-y-acerca-de/evidencia/` | La dependencia nueva recibe su entrada de «Licencias» y sus prefijos |
| Política de privacidad (`legal_privacy_policy.xml`, `export_privacy_policy.py`, referencia de pruebas) (005 D-04, 006 D-16) | `feature/settings/presentation/src/main/res/values/`, `scripts/`, `app/src/androidTest/assets/legal/` | El apartado de permisos dice hoy que la app usa la cámara; se corrige: no pide el permiso, la foto la toma la app de cámara (D-14) |
| `MakiIcons.Ui` (`mic` de la 006), `MakiTextField`, `MakiButton`, `MakiStateMessage`, `MakiTag`, `MakiAnnouncer` | `core/designsystem/` | Los iconos `camera` e `image` se dibujan con el mismo trazo; la hoja de selección compone solo `Maki*`; el estado vacío es un `MakiStateMessage`; el resultado se anuncia con `MakiAnnouncer` (RNF-004) |
| `KoinGraphTest`, `TranslateDomainModuleTest`, `FakesTest` | `app/src/test/`, `feature/translate/domain/src/test/`, `core/testing/src/test/` | Se amplían con los tipos y módulos nuevos |

## 3. Diseño

```text
gradle/libs.versions.toml                                   (modificado: mlkitTextRecognition y mlkit-text-recognition)
gradle/verification-metadata.xml                            (modificado: artefactos de ML Kit y sus transitivas)
settings.gradle.kts                                         (modificado: include(":core:ocr"))

core/model/src/main/kotlin/com/makisimi/core/model/
├── ocr/TextRecognitionGateway.kt                           (nuevo: ImageRef, ImageSource, RecognizedText, RecognitionFailure, TextRecognitionGateway)
├── ocr/PhotoCaptureGateway.kt                              (nuevo: PhotoCaptureGateway)
├── analytics/ImageInput.kt                                 (nuevo: LineCountRange, ImageInputResult)
└── analytics/AnalyticsEvent.kt                             (modificado: ImageInputFinished)

core/testing/src/main/kotlin/com/makisimi/core/testing/
├── FakeTextRecognitionGateway.kt                           (nuevo)
├── FakePhotoCaptureGateway.kt                              (nuevo)
└── FakeAnalyticsTracker.kt                                 (modificado: image_source y lines)

core/analytics/src/main/kotlin/com/makisimi/core/analytics/AnalyticsEventMapper.kt   (modificado: image_input_finished)

core/ocr/                                                   (nuevo módulo, makisimi.android.library)
├── build.gradle.kts
├── src/main/AndroidManifest.xml                            (FileProvider con authority ${applicationId}.ocr; <queries> de IMAGE_CAPTURE)
├── src/main/res/xml/ocr_paths.xml                          (<cache-path name="ocr" path="ocr/"/>)
├── src/main/kotlin/com/makisimi/core/ocr/
│   ├── MlKitTextRecognitionGateway.kt                      (internal: decodifica, reduce, orienta y reconoce)
│   ├── ImageLoader.kt                                      (internal: Bitmap ≤ 2048 px con la orientación EXIF aplicada)
│   ├── CacheCaptureGateway.kt                              (internal: archivos en cacheDir/ocr y la app de cámara)
│   └── OcrModule.kt                                        (ocrModule)
└── src/androidTest/kotlin/com/makisimi/core/ocr/
    ├── ImageLoaderTest.kt
    ├── MlKitTextRecognitionGatewayTest.kt                  (bitmaps dibujados con Canvas.drawText)
    └── CacheCaptureGatewayTest.kt

feature/translate/domain/src/main/kotlin/com/makisimi/feature/translate/domain/
├── CheckImageInputUseCase.kt                               (nuevo)
├── CheckCameraUseCase.kt                                   (nuevo)
├── PrepareCaptureUseCase.kt                                (nuevo)
├── DiscardCaptureUseCase.kt                                (nuevo)
├── RecognizeImageUseCase.kt                                (nuevo: plazo, registro y evento)
├── LineSelection.kt                                        (nuevo: la selección de líneas, pura)
├── ImageInput.kt                                           (nuevo: IMAGE_RECOGNITION_TIMEOUT_MILLIS, RecognitionOutcome)
├── ImageInputUseCases.kt                                   (nuevo)
└── TranslateDomainModule.kt                                (modificado)

feature/translate/presentation/src/main/kotlin/com/makisimi/feature/translate/presentation/
├── TranslateContract.kt                                    (modificado: ImageInputUi, ImageUi, intents, efectos, ImageNotice)
├── TranslateViewModel.kt                                   (modificado: el controlador, applyImageText, FIELD_SOURCE_KEY)
├── TranslateRoute.kt                                       (modificado: rememberImageLaunchers y los dos efectos)
├── TranslateScreen.kt                                      (modificado: las dos hojas de la imagen)
├── TranslateTestTags.kt                                    (modificado)
├── components/FloatingControls.kt                          (modificado: «Imagen» en EntryButtons)
└── image/
    ├── ImageInputController.kt                             (nuevo, internal)
    ├── ImageLaunchers.kt                                    (nuevo: rememberImageLaunchers, LocalCameraAvailability)
    ├── ImageSourceSheet.kt                                  (nuevo: «Tomar foto» y «Elegir de la galería»)
    └── ImageTextSheet.kt                                    (nuevo: líneas, contador, «Traducir», vacío y error)
feature/translate/presentation/src/main/res/values/strings.xml   (modificado)

core/designsystem/src/main/kotlin/com/makisimi/core/designsystem/
├── icons/MakiIcons.kt                                      (modificado: Ui.camera, Ui.image)
└── components/MakiCheckbox.kt                              (nuevo)
docs/diseno.md                                              (modificado: fila de MakiCheckbox, los dos iconos, el flotante «Imagen»)

feature/settings/presentation/src/main/kotlin/.../licenses/ThirdPartyNotices.kt   (modificado: entrada mlkit y sus prefijos)
feature/settings/presentation/src/main/res/values/strings.xml                      (modificado: nombre y etiqueta de ML Kit)
feature/settings/presentation/src/main/res/values/legal_privacy_policy.xml         (modificado: permisos y fecha; D-14)
app/src/androidTest/assets/legal/privacy_policy.txt                                (regenerado)

app/
├── src/main/kotlin/com/makisimi/app/MakiSimiApplication.kt (modificado: ocrModule)
├── src/test/kotlin/com/makisimi/app/KoinGraphTest.kt       (modificado)
└── src/androidTest/kotlin/com/makisimi/app/
    ├── SettingsTestSupport.kt                              (modificado: PortOverrides con los dos puertos)
    ├── VoiceTestSupport.kt                                 (modificado: FakePermissionDialog pasa a FakeSystemDialogs)
    ├── ImageTestSupport.kt                                 (nuevo)
    ├── TranslatorImageTest.kt                              (nuevo)
    ├── TranslateScreenTest.kt, PopupAccessibilityTest.kt, FontScaleTest.kt, IdentityShadowsTest.kt (modificados)

docs/arquitectura.md, docs/firebase.md, AGENTS.md           (modificados)
```

**Puertos (`:core:model`).** `TextRecognitionGateway.recognize(image: ImageRef)` devuelve `AppResult<RecognizedText, RecognitionFailure>`: las líneas en orden de lectura (vacías si no hay texto) o un fallo tipado; nunca lanza. `PhotoCaptureGateway` dice si hay app de cámara, crea el destino de una foto (`ImageRef` con el `Uri` del `FileProvider` como texto) y lo descarta. `ImageRef` es una `data class` con un `String`, sin `Uri` (P1).

**Adaptador (`:core:ocr`).** `MlKitTextRecognitionGateway` carga la imagen con `ImageLoader` (muestreo a un lado máximo de 2048 px y orientación EXIF aplicada; `ImageDecoder` desde la API 28 y `BitmapFactory` más `android.media.ExifInterface` en 26 y 27, sin dependencias nuevas), la pasa a `TextRecognition.getClient(TextRecognizerOptions.DEFAULT_OPTIONS)` con `InputImage.fromBitmap(bitmap, 0)` y convierte `Text.textBlocks[].lines[].text` en la lista de líneas. Todo fuera del hilo principal (`dispatchers.io`); el `Bitmap` se recicla al terminar. `CacheCaptureGateway` crea `cacheDir/ocr/capture-<único>.jpg` con `File.createTempFile` (con el instante, dos destinos en el mismo milisegundo compartían archivo: lo destapó `CacheCaptureGatewayTest` en `maki_x86_64_api26` el 2026-10-24), barre lo que quedara de un proceso anterior, da su `Uri` con `FileProvider.getUriForFile` y lo borra en `discard`. Su manifiesto declara el `FileProvider` no exportado con `grantUriPermissions` y la consulta de `android.media.action.IMAGE_CAPTURE`, necesaria desde Android 11 para saber si hay app de cámara (RF-002). `ocrModule` expone los dos puertos como `single`.

**Dominio (`:feature:translate:domain`).** `CheckImageInputUseCase` lee `imageInputEnabled` del primer valor de la configuración (como la voz, D-12). `CheckCameraUseCase`, `PrepareCaptureUseCase` y `DiscardCaptureUseCase` envuelven el puerto de captura. `RecognizeImageUseCase(image, source)` reconoce con un plazo de `IMAGE_RECOGNITION_TIMEOUT_MILLIS` (10 s), registra en `AppLogger` solo lo inesperado (el plazo y `Unexpected`, sin texto) y emite un único `image_input_finished`, también `cancelled` si quien recoge cancela antes del final (A-09); devuelve un `RecognitionOutcome`: `Lines(lines)`, `NoText`, `CannotOpen` o `Failed`. `LineSelection` es la regla pura de la hoja: líneas con su texto editado y su marca, `toggle(index)`, `edit(index, text)`, `composed` (las marcadas, sin espacios de los extremos ni líneas vacías, unidas por un espacio) y `count`; el ViewModel decide con ella y el límite si «Traducir» se puede pulsar (RF-005, RF-008, A-11). `ImageInputUseCases` agrupa los cinco casos de uso nuevos y `ObserveVoiceAutoTranslateUseCase`.

**Presentación (`:feature:translate:presentation`).** `ImageInputUi` es un tipo sellado dentro de `TranslateUiState.image`: `Idle`, `Choosing(cameraAvailable)`, `Capturing(source)`, `Recognizing(source)`, `Selecting(source, lines, composedCount, canTranslate)` y `Empty(source, reason, cameraAvailable)`; `ImageUi(offered, input)` lleva además si la vía se ofrece (bandera). `ImageInputController` lleva la máquina: «Imagen» abre `Choosing`; «Tomar foto» pide el destino y manda el efecto `LaunchCamera(uri)`; «Elegir de la galería», `LaunchGallery`; la respuesta del sistema (`PhotoTaken(ok)`, `ImagePicked(uri?)`) reconoce o vuelve a reposo descartando la captura (RF-010); el final del reconocimiento pasa a `Selecting` o a `Empty`; «Traducir» entrega `ImageOutcome.TextChosen(text)` al ViewModel, que lo pone en el campo sustituyendo lo que hubiera, guarda la fuente imagen, abre la hoja de escritura con foco sin teclado y, con la opción activa y el motor listo, traduce con `InputSource.Image` (RF-006, A-07); cerrar cualquiera de las dos hojas o salir del primer plano cancela y descarta la captura (RF-009, RF-010). La Route crea los dos lanzadores con `rememberImageLaunchers` y guarda en `rememberSaveable` el `Uri` de la captura en vuelo, para que la respuesta de la cámara se procese aunque el proceso haya muerto mientras tanto (caso límite). La hoja de origen (`ImageSourceSheet`) y la de selección (`ImageTextSheet`) son `MakiBottomSheet`; `TranslateScreen` compone a lo sumo una de las tres hojas (D-04).

**Sistema de diseño.** `MakiIcons.Ui.camera` e `image`, con el trazo de la identidad; `MakiCheckbox`, el `Checkbox` de Material envuelto con la paleta, 48 dp y `Role.Checkbox`, cuya `contentDescription` es el texto de la línea (RNF-004).

**Licencias y política.** «Licencias» gana la entrada «ML Kit» (Google; condiciones del proveedor: los POM de `com.google.mlkit` y de `play-services-mlkit-text-recognition` declaran «ML Kit Terms of Service» y el de `com.google.android.odml:image`, la licencia del SDK de Android, así que la etiqueta nombra las dos; A-13) con los prefijos `com.google.mlkit:`, `com.google.android.gms:play-services-mlkit-` y `com.google.android.odml:`; el resto de `com.google.android.gms:` sigue en Firebase. La política corrige su apartado de permisos (D-14).

## 4. Trazabilidad

| Requisito | Componentes que lo implementan | Prueba que lo demuestra |
|-----------|--------------------------------|-------------------------|
| RF-001 | `CheckImageInputUseCase`, `ImageInputController.onStarted`, `ImageUi.offered`, `EntryButtons` («Imagen»), `ImageSourceSheet` | `CheckImageInputUseCaseTest`: «con la bandera apagada no se ofrece la imagen»; `ImageInputControllerTest`: «Imagen abre la elección con las dos opciones»; `TranslatorImageTest`: «conLaBanderaApagadaNoHayBotonDeImagen», «tocarImagenMuestraTomarFotoYElegirDeLaGaleria» |
| RF-002 | `CheckCameraUseCase`, `PrepareCaptureUseCase`, `CacheCaptureGateway`, `rememberImageLaunchers` (`TakePicture`), `ImageInputController.photoTaken` | `ImageInputControllerTest`: «tomar foto pide un destino y lanza la cámara», «sin app de cámara la opción no se ofrece»; `CacheCaptureGatewayTest`: «elDestinoEsUnUriDelFileProviderEnLaCache»; `TranslatorImageTest`: «tomarUnaFotoReconoceYMuestraLaSeleccion», «sinAppDeCamaraSoloSeOfreceLaGaleria» |
| RF-003 | `rememberImageLaunchers` (`PickVisualMedia`), `ImageInputController.imagePicked` | `ImageInputControllerTest`: «una imagen elegida se reconoce»; `TranslatorImageTest`: «elegirDeLaGaleriaReconoceYMuestraLaSeleccion» |
| RF-004 | `MlKitTextRecognitionGateway`, `ImageLoader`, modelo empaquetado, `dispatchers.io` | `MlKitTextRecognitionGatewayTest`: «reconoceElTextoDibujadoEnUnBitmap», «unaImagenGiradaPorExifSeReconoceIgual»; comprobación en el moto g84 en modo avión con una foto de 12 MP, mediana de cinco por debajo de 3 s (§9) |
| RF-005 | `LineSelection`, `ImageInputUi.Selecting`, `ImageTextSheet`, `MakiCheckbox` | `LineSelectionTest`: «todas las líneas empiezan marcadas y el texto las une con un espacio», «desmarcar una línea la quita del texto», «editar una línea cambia el texto»; `TranslatorImageTest`: «desmarcarUnaLineaYTraducirDejaLasOtrasEnElCampo» |
| RF-006 | `ImageOutcome.TextChosen`, `TranslateViewModel.applyImageText`, `FIELD_SOURCE_KEY`, `request(source = Image)` | `TranslateViewModelImageTest`: «el texto elegido sustituye el borrador y la fuente es imagen», «con la opción activa y el motor listo se traduce al elegir», «con la opción desactivada queda en el campo», «con el motor sin listo queda en el campo y no se envía»; `TranslatorImageTest`: «traducirDesdeLaSeleccionSignaElTexto» |
| RF-007 | `RecognitionOutcome.NoText`, `ImageInputUi.Empty`, `ImageTextSheet` (estado vacío con «Repetir foto» y «Elegir otra») | `ImageInputControllerTest`: «sin texto se muestra el aviso con las dos acciones», «repetir foto vuelve a lanzar la cámara»; `MlKitTextRecognitionGatewayTest`: «unBitmapSinTextoDaCeroLineas»; `TranslatorImageTest`: «unaFotoSinTextoMuestraElAvisoYLasDosAcciones» |
| RF-008 | `LineSelection.count`, `ImageInputUi.Selecting.canTranslate`, `ImageTextSheet` (contador en error) | `ImageInputControllerTest`: «por encima del límite Traducir se deshabilita y vuelve al desmarcar»; `TranslatorImageTest`: «conMasDe300CaracteresElContadorVaEnRojoYTraducirSeDeshabilita» |
| RF-009 | `CacheCaptureGateway` (`cacheDir/ocr`, sin `MediaStore`), `DiscardCaptureUseCase`, `ImageInputController` (descarta al cerrar, al traducir y al cancelar) | `CacheCaptureGatewayTest`: «descartarBorraElArchivo», «crearUnDestinoBarreLosAnteriores»; `ImageInputControllerTest`: «traducir y cerrar descartan la captura»; comprobación en el moto g84: el archivo no existe y la galería no tiene foto nueva (§9) |
| RF-010 | `ImageInputController.photoTaken(false)`, `imagePicked(null)`, `dismiss`, `cancel` | `ImageInputControllerTest`: «cancelar la cámara vuelve a reposo sin resultado», «cancelar el selector vuelve a reposo», «cerrar la selección no cambia nada»; `TranslateViewModelImageTest`: «cancelar no toca el campo»; `TranslatorImageTest`: «cancelarLaCamaraDejaElCampoComoEstaba» |
| RF-011 | `RecognizeImageUseCase`, `AnalyticsEvent.ImageInputFinished`, `LineCountRange`, `AnalyticsEventMapper` | `RecognizeImageUseCaseTest`: «tres líneas desde la galería registran gallery, 1_5 y text», «sin texto registra 0 y no_text», «cancelar antes del final registra cancelled», «no se registra nada del texto»; `AnalyticsEventMapperTest`: «el fin de un reconocimiento viaja como image_input_finished con image_source, lines y result»; `LineCountRangeTest` |
| RNF-001 | Modelo empaquetado (`com.google.mlkit:text-recognition`), sin `INTERNET` nuevo, `ImageRef` sin salir del adaptador | `audit_security.py`; el manifiesto fusionado sin permisos nuevos; en modo avión reconoce (§9) |
| RNF-002 | `ImageLoader` (muestreo a ≤ 2048 px), `dispatchers.io`, `ImageInputUi.Recognizing` con «Reconociendo…» | `ImageLoaderTest`: «unaImagenDe4000PorTresMilBajaA2048DeLadoMayor», «unaImagenPequeñaNoCrece»; `TranslateScreenTest`: «reconociendoMuestraElIndicador» |
| RNF-003 | Dependencia empaquetada única; medida del paquete por ABI (A-12) | Comprobación de cierre: lo que suma ML Kit a cada ABI del bundle, menos de 8 MB descargados y 16 MB instalados (§9, `evidencia.md`) |
| RNF-004 | `MakiCheckbox` con la línea como nombre, `MakiAnnouncer` de la hoja de selección («3 líneas reconocidas», A-15), botones con nombre | `MakiComponentsTest`: «laCasillaAnunciaSuNombreYSuEstado»; `TranslatorImageTest`: «elResultadoSeAnunciaConElNumeroDeLineas» (dentro de la ventana de la hoja); TalkBack en el moto g84 (§9) |

Casos límite: imagen girada (`ImageLoader`, RF-004); manuscrito o borroso (RF-007); alfabeto no latino (A-04: el aviso lleva siempre «Solo se reconoce texto en alfabeto latino»); imagen muy grande o formato raro (`ImageLoader` muestrea; `RecognitionFailure.CannotOpen` da «No se pudo abrir la imagen» con las dos acciones); números y símbolos (las líneas se muestran tal cual); salir de la app con la cámara abierta (el `Uri` en `rememberSaveable` y el registro de resultados entregan la respuesta al volver, con foto o sin ella); memoria baja (el muestreo acota el `Bitmap` a 16 MB; un `OutOfMemoryError` al decodificar se captura solo ahí, se registra sin datos y da `Failed`, con el aviso y la imagen liberada).

## 5. Contratos

```text
// :core:model — ocr/TextRecognitionGateway.kt
data class ImageRef(val uri: String)                 // un content:// del FileProvider o del selector; nunca un Uri de Android (P1)
enum class ImageSource { Camera, Gallery }
data class RecognizedText(val lines: List<String>)   // en orden de lectura; vacía si no hay texto
sealed interface RecognitionFailure {
    data object CannotOpen : RecognitionFailure      // no se pudo abrir o decodificar
    data object Unexpected : RecognitionFailure      // el adaptador ya lo registró
}
interface TextRecognitionGateway {
    suspend fun recognize(image: ImageRef): AppResult<RecognizedText, RecognitionFailure>   // nunca lanza; fuera del hilo principal
}

// :core:model — ocr/PhotoCaptureGateway.kt
interface PhotoCaptureGateway {
    suspend fun isCameraAvailable(): Boolean         // hay una app que atienda IMAGE_CAPTURE
    suspend fun createTarget(): ImageRef?            // el destino de la foto en la caché privada; nulo si no se pudo crear (ya registrado)
    suspend fun discard(image: ImageRef)             // borra el archivo si es nuestro; con uno ajeno (galería) no hace nada
}

// :core:model — analytics/ImageInput.kt
enum class LineCountRange { None, OneToFive, OverFive; companion object { fun of(count: Int): LineCountRange } }
enum class ImageInputResult { Text, NoText, CannotOpen, Cancelled, Error }
// analytics/AnalyticsEvent.kt
data class ImageInputFinished(val source: ImageSource, val lines: LineCountRange, val result: ImageInputResult) : AnalyticsEvent
// Mapper: nombre image_input_finished; image_source: camera | gallery; lines: 0 | 1_5 | gt_5; result: text | no_text | cannot_open | cancelled | error

// :feature:translate:domain
const val IMAGE_RECOGNITION_TIMEOUT_MILLIS: Long = 10_000L
class CheckImageInputUseCase(config: AppConfigRepository)            { suspend operator fun invoke(): Boolean }
class CheckCameraUseCase(capture: PhotoCaptureGateway)                { suspend operator fun invoke(): Boolean }
class PrepareCaptureUseCase(capture: PhotoCaptureGateway)             { suspend operator fun invoke(): ImageRef? }
class DiscardCaptureUseCase(capture: PhotoCaptureGateway)             { suspend operator fun invoke(image: ImageRef) }
sealed interface RecognitionOutcome {
    data class Lines(val lines: List<String>) : RecognitionOutcome
    data object NoText : RecognitionOutcome
    data object CannotOpen : RecognitionOutcome
    data object Failed : RecognitionOutcome                            // plazo o inesperado
}
class RecognizeImageUseCase(ocr: TextRecognitionGateway, analytics: AnalyticsTracker, logger: AppLogger) {
    suspend operator fun invoke(image: ImageRef, source: ImageSource): RecognitionOutcome   // un solo evento, también cancelled
}
data class SelectableLine(val text: String, val selected: Boolean)
data class LineSelection(val lines: List<SelectableLine>) {
    val composed: String                                               // marcadas, sin extremos ni vacías, unidas por un espacio
    val count: Int                                                     // composed.length
    fun toggle(index: Int): LineSelection
    fun edit(index: Int, text: String): LineSelection
    companion object { fun of(lines: List<String>): LineSelection }    // todas marcadas
}
data class ImageInputUseCases(checkImageInput, checkCamera, prepareCapture, discardCapture, recognizeImage, observeAutoTranslate)

// :feature:translate:presentation — TranslateContract.kt
sealed interface ImageInputUi {
    data object Idle : ImageInputUi
    data class Choosing(val cameraAvailable: Boolean) : ImageInputUi
    data class Capturing(val source: ImageSource) : ImageInputUi      // la cámara o el selector del sistema están abiertos
    data class Recognizing(val source: ImageSource) : ImageInputUi
    data class Selecting(val source: ImageSource, val lines: ImmutableList<LineUi>, val count: Int, val maxChars: Int,
                         val canTranslate: Boolean) : ImageInputUi
    data class Empty(val source: ImageSource, val reason: EmptyReason, val cameraAvailable: Boolean) : ImageInputUi
}
data class LineUi(val index: Int, val text: String, val selected: Boolean)
enum class EmptyReason { NoText, CannotOpen, Failed }
data class ImageUi(val offered: Boolean = false, val input: ImageInputUi = ImageInputUi.Idle)
// TranslateUiState gana `image: ImageUi`; canDictate y canTranslate exigen image.input == Idle; isChoosingImage, isSelectingImage derivados.

sealed interface TranslateUiIntent {  // nuevos
    data object ImageClicked; data object TakePhotoClicked; data object PickImageClicked; data object ImageSourceDismissed
    data class PhotoTaken(val saved: Boolean, val uri: String?); data class ImagePicked(val uri: String?)   // uri: el destino que la Route recuerda (D-05)
    data class LineToggled(val index: Int); data class LineEdited(val index: Int, val text: String)
    data object ImageTranslateClicked; data object ImageSheetDismissed; data object RetakePhotoClicked; data object PickAnotherClicked
}
sealed interface TranslateUiEffect {  // nuevos
    data class LaunchCamera(val uri: String); data object LaunchGallery
    data class AnnounceLinesRecognized(val count: Int)
}
sealed interface TranslateNotice { data class Image(val notice: ImageNotice) }   // ImageNotice: CaptureUnavailable (no se pudo preparar la foto)

// image/ImageInputController.kt (internal)
class ImageInputController(scope, useCases: ImageInputUseCases) {
    val state: StateFlow<ImageUi>; val outcomes: Flow<ImageOutcome>
    fun onStarted(); fun open(); fun takePhoto(); fun pickImage(); fun dismissSource()
    fun photoTaken(saved: Boolean, uri: String?); fun imagePicked(uri: String?)
    fun toggle(index: Int); fun edit(index: Int, text: String); fun limitChanged(maxChars: Int)
    fun translate(); fun retake(); fun pickAnother(); fun dismiss(); fun cancel()      // cancel: ON_STOP y salida de la composición
}
sealed interface ImageOutcome {
    data class LaunchCamera(val uri: String); data object LaunchGallery
    data class TextChosen(val text: String, val autoTranslate: Boolean)
    data class LinesRecognized(val count: Int)
    data class Notice(val notice: ImageNotice)
}

// image/ImageLaunchers.kt
// LocalCameraAvailability no existe: la cámara la fija el puerto de captura falso (D-13, ajuste al implementar)
@Composable fun rememberImageLaunchers(onIntent: (TranslateUiIntent) -> Unit): ImageLaunchers   // launchCamera(uri), launchGallery()

// :core:ocr — manifiesto
<provider android:name="androidx.core.content.FileProvider" android:authorities="${applicationId}.ocr"
          android:exported="false" android:grantUriPermissions="true">
    <meta-data android:name="android.support.FILE_PROVIDER_PATHS" android:resource="@xml/ocr_paths"/>
</provider>
<queries><intent><action android:name="android.media.action.IMAGE_CAPTURE"/></intent></queries>
// ocrModule: single<TextRecognitionGateway> { MlKitTextRecognitionGateway(androidContext(), get(), get()) }
//            single<PhotoCaptureGateway>    { CacheCaptureGateway(androidContext(), get(), get()) }
```

Textos (en `strings.xml`): «Imagen», «Tomar foto», «Elegir de la galería», «Reconociendo…», «Texto de la imagen», «%1$d / %2$d», «Traducir», «No se encontró texto en la imagen», «No se pudo abrir la imagen», «No se pudo reconocer el texto», «Solo se reconoce texto en alfabeto latino», «Repetir foto», «Elegir otra», «No se pudo preparar la foto», y el plural «%d línea reconocida / %d líneas reconocidas».

## 6. Modelo de datos

Sin tablas ni preferencias nuevas. La única persistencia es la foto temporal en `cacheDir/ocr/` (fuera de las copias de seguridad: `backup_rules.xml` y `data_extraction_rules.xml` solo incluyen `datastore/`), que se borra al cerrar la hoja y se barre al crear la siguiente. `SavedStateHandle` del traductor guarda `FIELD_SOURCE_KEY` (la fuente del borrador: `keyboard`, `voice`, `image`; D-08) y la Route guarda en `rememberSaveable` el `Uri` de la captura en vuelo. `AppConfig` no cambia.

## 7. Decisiones

### D-01: Dos puertos, `TextRecognitionGateway` y `PhotoCaptureGateway`, con tipos sin Android

- **Elegido:** reconocer y guardar la foto son responsabilidades distintas y se declaran aparte; `ImageRef` lleva el `Uri` como texto.
- **Descartado:** un solo puerto `ImageInputGateway`; o pasar `Uri` o `Bitmap` al dominio. Mezclaba la caché con ML Kit y metía Android en `:core:model`.
- **Motivo:** P1; los fakes son triviales y `RecognizeImageUseCase` se prueba en la JVM con líneas programadas.

### D-02: El adaptador `:core:ocr` con ML Kit empaquetado y la carga de la imagen propia

- **Elegido:** `com.google.mlkit:text-recognition` (el modelo latino dentro del APK), con `ImageLoader` propio que muestrea a 2048 px y aplica la orientación EXIF: `ImageDecoder` (API 28 o más) y `BitmapFactory` con `inSampleSize` más `android.media.ExifInterface` (26 y 27). `InputImage.fromBitmap(bitmap, 0)`.
- **Descartado:** `InputImage.fromFilePath`, que decodifica la imagen entera (una de 50 MP no cabe) y no deja muestrear; `androidx.exifinterface` como dependencia propia, que no está en el stack; el modelo descargable de Google Play (`play-services-mlkit-text-recognition` sin el empaquetado), que necesita red la primera vez y contradice RNF-001 y A-02.
- **Motivo:** RF-004, RNF-001 y RNF-002 sin dependencias fuera de la constitución (§3 autoriza ML Kit Text Recognition 16).
- **Enmienda (2026-10-24, A-12 y A-13; decidido por delegación de David, con su aprobación del 2026-10-24):**
  - **El tamaño.** El modelo empaquetado trae `libmlkit_google_ocr_pipeline.so` para cuatro ABI y 1,3 MB de modelo en `assets/`: el APK universal `mockProdRelease` pasa de 3,1 MB a 45,9 MB, pero un teléfono recibe del bundle solo su ABI, como mucho 6,2 MB descargados y 12,9 MB instalados en arm64-v8a (`evidencia.md`, T41). Se acepta: es lo que permite reconocer sin red desde el primer uso, sin esperar a que Google Play Services descargue el modelo (P9, el arranque sin red, y A-02), y sin que la imagen pase por ningún servicio (RNF-001). RNF-003 se reescribe con ese límite por teléfono. El modelo descargable, descartado arriba, ahorraría ese tamaño a cambio de que la primera foto sin red, o en un teléfono con Google Play Services desactualizado, fallara.
  - **Las transitivas.** `com.google.mlkit:text-recognition` 16.0.1 trae `com.google.android.gms:play-services-mlkit-text-recognition` 19.0.1 y su `-common`: son el código cliente de ML Kit, no el modelo descargable (el bundle lleva la biblioteca nativa y el modelo, y nada se descarga). Trae también `androidx.exifinterface` 1.0.0 (AndroidX, Apache 2.0): llega como transitiva y no se declara; `ImageLoader` sigue con `android.media.ExifInterface` del SDK, así que el stack no cambia. Las tres tienen su entrada en «Licencias» (D-14).

### D-03: La captura con la cámara del sistema sobre un `FileProvider` del adaptador, y la galería con el selector de fotos

- **Elegido:** `ActivityResultContracts.TakePicture` con un `Uri` de `FileProvider` (authority `${applicationId}.ocr`, carpeta `cacheDir/ocr/`), declarado en el manifiesto de `:core:ocr`; `PickVisualMedia(ImageOnly)` para la galería. Sin `CAMERA`, sin permisos de almacenamiento, sin `MediaStore`.
- **Descartado:** `TakePicturePreview` (devuelve una miniatura inútil para el OCR); declarar el proveedor en `:app` (la carpeta la conoce el adaptador); CameraX o una vista propia (fuera de alcance).
- **Motivo:** A-01, RF-009 y P8. El `FileProvider` viene con `androidx.core`, ya en el proyecto.

### D-04: La selección de líneas es una hoja del traductor, no un destino del grafo

- **Elegido:** `ImageTextSheet`, una `MakiBottomSheet` expandida con el estado en `TranslateUiState.image`; `TranslateScreen` compone a lo sumo una hoja: la de escritura, la de origen o la de selección. Abrir la imagen cierra la hoja de escritura; «Traducir» en la selección la vuelve a abrir con foco sin teclado, como tras un dictado.
- **Descartado:** un destino `ImageTextRoute` en `:app`. Obligaba a pasar el texto reconocido por argumentos de ruta, a un segundo ViewModel y a una navegación feature → app → feature, y dejaba la pantalla bajo la superficie de Unity (003 D-02), que solo las ventanas de `Popup` y de diálogo superan.
- **Motivo:** reutiliza el patrón probado de la hoja de escritura, mantiene un solo ViewModel y queda por encima del avatar sin trucos.
- **Ajuste (2026-10-24, A-14; decidido por delegación de David, con su aprobación del 2026-10-24):** en el moto g84, con 15 a 25 líneas, la columna desplazable de las líneas tomaba todo el alto de la hoja y dejaba el pie fuera de la pantalla. La lista va con `weight(1f, fill = false)` dentro de la columna del panel, y el panel con el mismo peso dentro del contenido de la hoja: con pocas líneas la hoja mide lo que su contenido; con muchas, crece hasta el alto de la ventana (menos la barra de navegación y el teclado de `MakiBottomSheet`) y solo la lista se desplaza, con el contador y «Traducir» fijos al pie. `TranslatorImageTest` lo comprueba con 25 líneas al 100 % y con el `font_scale` real del sistema al 200 %.
- **Ajuste (2026-10-24, A-15; decidido por delegación de David, con su aprobación del 2026-10-24):** en el moto g84 con TalkBack no se oía «3 líneas reconocidas»: lo decía el `MakiAnnouncer` de `TranslateScreen`, en la ventana principal, detrás de la hoja, que es otra ventana y tiene el foco de TalkBack. `TranslateRoute` lleva ahora dos anuncios temporizados: «Dictado terminado» sigue en el anunciador de la pantalla (006, D-11) y «n líneas reconocidas» va a `ImageTextSheet`, que lo pone en su propio `MakiAnnouncer` (región viva educada), superpuesto al título para no mover nada. Como la hoja se compone desde «Reconociendo…» con el anunciador vacío, el número llega como un cambio de la región viva, que TalkBack lee en cola tras el título. `TranslatorImageTest` («elResultadoSeAnunciaConElNumeroDeLineas») exige el nodo educado con «3 líneas reconocidas» dentro de la hoja y ninguno en la pantalla.

### D-05: La Route lanza la cámara y el selector, y recuerda la captura en vuelo

- **Elegido:** `rememberImageLaunchers` crea los dos lanzadores con `rememberLauncherForActivityResult`; el `Uri` de la captura en vuelo vive en `rememberSaveable`, de modo que si el sistema mata el proceso con la cámara abierta, al volver el registro de resultados entrega la respuesta y la Route manda `PhotoTaken(saved)` con ese `Uri` (caso límite). El controlador, al arrancar sin estado y recibir `PhotoTaken(true)` con un `Uri`, reconoce; con `false`, descarta.
- **Descartado:** lanzar desde el ViewModel con un `ActivityResultRegistry` inyectado (P4: el ViewModel no conoce Android); guardar el `Uri` en `SavedStateHandle` (lo necesita la Route, no el ViewModel, y el contrato se registra en la composición).
- **Motivo:** mismo molde que el permiso del micrófono de la 006 (D-05 y H-96 de la 006).
- **Ajustes al implementar (2026-10-24, por delegación de David, con su aprobación del 2026-10-24):** `PhotoTaken` lleva `saved` y el `uri` del destino que la Route recuerda, para que el controlador recién creado tras la muerte del proceso sepa qué foto reconocer y descartar. `cancel()` (`ON_STOP`) solo interrumpe un reconocimiento en curso: con la cámara o el selector delante la app sale del primer plano por diseño y debe seguir esperando la respuesta, y una selección abierta sobrevive a una salida breve al primer plano (volver con la hoja de líneas tal cual).

### D-06: La disponibilidad de la vía es la bandera; la de la cámara se mira al abrir las opciones

- **Elegido:** `CheckImageInputUseCase` lee `imageInputEnabled` al crear el controlador y en cada `ON_START` (como la voz); `CheckCameraUseCase` se consulta al tocar «Imagen», y sin app de cámara la hoja de origen solo ofrece la galería (RF-002) y el estado vacío solo «Elegir otra» (A-08).
- **Descartado:** ocultar «Imagen» sin cámara (la galería sigue valiendo); consultar la cámara al arrancar (cambia si el usuario instala una).
- **Motivo:** RF-001 y RF-002 con las consultas en el momento en que importan.

### D-07: Sin texto, sin poder abrir y con fallo, la misma hoja con el motivo y las dos acciones

- **Elegido:** `ImageInputUi.Empty(reason)` se pinta en `ImageTextSheet` con un `MakiStateMessage`: «No se encontró texto en la imagen» (siempre con «Solo se reconoce texto en alfabeto latino» de apoyo, A-04), «No se pudo abrir la imagen» o «No se pudo reconocer el texto», y los botones «Repetir foto» (con app de cámara) y «Elegir otra».
- **Descartado:** un aviso breve, que no deja las dos acciones; distinguir alfabetos, que ML Kit no permite con el modelo latino.
- **Motivo:** RF-007 y los casos límite de formato raro y de memoria baja con una sola pieza.

### D-08: La fuente del borrador es un valor, no una bandera (revisa 006 D-09)

- **Elegido:** `DICTATED_KEY` pasa a `FIELD_SOURCE_KEY` con `InputSource`; el texto elegido en la imagen lo pone en `image`, un dictado en `voice`, y vaciar el campo, «Limpiar» o traducir lo devuelven a `keyboard`. Gana la última entrada que llegó, aunque después se edite (A-10).
- **Descartado:** dos banderas booleanas; o la fuente imagen solo si el texto no se editó.
- **Motivo:** RF-006 pide la fuente «imagen» y la 006 ya decidió que editar no cambia la fuente.

### D-09: El texto elegido sustituye el borrador y se traduce solo con la opción activa, también con TalkBack (A-07)

- **Elegido:** `applyImageText` escribe `composed` en el campo (RF-006), abre la hoja de escritura con `FieldFocus.Quiet` y, con «Traducir al terminar» activa y el motor listo, pide la traducción con `InputSource.Image` y cierra la hoja al confirmarse el inicio; con el motor sin listo queda en el campo y nada lo reintenta. TalkBack no desactiva la traducción automática, a diferencia de la voz.
- **Descartado:** añadir al borrador (la spec dice sustituir); copiar la excepción de TalkBack de la 006 (su motivo era el micrófono abierto).
- **Motivo:** RF-006 y A-03; la excepción de la 006 (su A-24) no aplica.

### D-10: Un solo `image_input_finished`, también al cancelar, y nada del contenido

- **Elegido:** `RecognizeImageUseCase` emite el evento en un `finally`, como `DictateUseCase`: `text`, `no_text`, `cannot_open`, `error` o `cancelled` (A-09), con `image_source` y `lines` en tramos (`0`, `1_5`, `gt_5`). Ningún parámetro lleva texto, rutas ni tamaños de imagen.
- **Descartado:** registrar en el controlador (se perdería el `cancelled` y mezclaría presentación y analítica).
- **Motivo:** RF-011 y P8, con la misma garantía que la 006 (`FakeAnalyticsTracker` vigila los nombres).

### D-11: Plazo de 10 s y el reconocimiento fuera del hilo principal

- **Elegido:** `withTimeoutOrNull(IMAGE_RECOGNITION_TIMEOUT_MILLIS)` en el caso de uso, registrado como `recognizeTimeout`; el adaptador decodifica y reconoce en `dispatchers.io` y recicla el `Bitmap`.
- **Descartado:** sin plazo (un `Task` de ML Kit colgado dejaría «Reconociendo…» para siempre).
- **Motivo:** RF-004 y RNF-002 con una salida garantizada.

### D-12: `MakiCheckbox` y los iconos `camera` e `image` entran en el sistema de diseño

- **Elegido:** el `Checkbox` de Material envuelto con la paleta (`primary`, `outline`), 48 dp, `Role.Checkbox` y `contentDescription` obligatoria; cada línea de la hoja es una fila con la casilla y un `MakiTextField` con el texto editable. Los dos iconos se dibujan con el trazo de la 012.
- **Descartado:** `Checkbox` de Material en la pantalla (P5); un `MakiSwitchRow` por línea (una casilla no es un interruptor).
- **Motivo:** RF-005, RNF-004 y P5.

### D-13: Pruebas con los puertos falsos y los diálogos del sistema falsos; ML Kit real solo en el adaptador

- **Elegido:** `FakeTextRecognitionGateway` y `FakePhotoCaptureGateway` en `:core:testing`; `FakePermissionDialog` se generaliza a `FakeSystemDialogs`, que contesta `RequestPermission`, `TakePicture` y `PickVisualMedia` con lo programado; `PortOverrides` gana los dos puertos y `LocalCameraAvailability` fija si hay cámara. El adaptador real se prueba en `:core:ocr:connectedDebugAndroidTest` con bitmaps dibujados (`Canvas.drawText` en Nunito a 64 px) y un JPEG girado con `android.media.ExifInterface`, sin cámara ni galería.
- **Descartado:** instrumentadas que abran la cámara real (no se pueden automatizar de forma estable).
- **Motivo:** la suite de la app sigue corriendo en cualquier emulador; el OCR real se certifica en el adaptador y a mano.
- **Ajuste al implementar (2026-10-24, por delegación de David, con su aprobación del 2026-10-24):** `LocalCameraAvailability` no se escribe: la disponibilidad de la cámara llega al controlador por `CheckCameraUseCase` sobre el puerto de captura, así que `FakePhotoCaptureGateway.cameraAvailable` la fija en las instrumentadas sin un `CompositionLocal` aparte.

### D-14: La política corrige el apartado de permisos y «Licencias» gana ML Kit

- **Elegido:** el apartado de permisos deja de decir que la app usa la cámara: «La foto la toma la app de cámara del teléfono; Maki Simi no pide el permiso de cámara ni el de almacenamiento, guarda la foto solo en su almacenamiento privado temporal y la borra al cerrar la selección». El apartado de la analítica suma «los textos fotografiados: de dónde salió la imagen, cuántas líneas en tramos y cómo terminó, nunca la imagen ni el texto». Fecha nueva, página exportada y referencia de las pruebas regeneradas (005 D-04). «Licencias» gana «ML Kit» (Google, condiciones del proveedor), con `com.google.mlkit:` y `com.google.android.odml:`; la revisión de transitivas de `docs/arquitectura.md` se pasa y, si aparece una licencia no prevista, se abre una aclaración.
- **Descartado:** dejar la política como está (promete un uso de la cámara que no existe y omite el evento nuevo).
- **Motivo:** P8 y la regla de licencias de la 005 (RNF-004 de aquella).
- **Enmienda (2026-10-24, A-13; decidido por delegación de David, con su aprobación del 2026-10-24):** la T03 (`evidencia/t03-transitivas.txt`) encontró que los POM de `com.google.mlkit:*` y de `com.google.android.gms:play-services-mlkit-text-recognition*` declaran «ML Kit Terms of Service» y solo el de `com.google.android.odml:image` la licencia del SDK de Android, al revés de lo que suponía esta decisión. La entrada «ML Kit» lleva la etiqueta «Condiciones del servicio de ML Kit y licencia del SDK de Android» (`license_label_mlkit`), como la de Firebase nombra sus dos licencias (005 H-72), y gana el prefijo `com.google.android.gms:play-services-mlkit-`: un prefijo más largo manda sobre el `com.google.android.gms:` de Firebase, cuya etiqueta no habla de ML Kit. `androidx.exifinterface` 1.0.0 queda en «AndroidX» (Apache 2.0). Las dos licencias de ML Kit son condiciones del proveedor (`LicenseKind.ProviderTerms`): ningún texto nuevo. Descartado: una entrada aparte para `com.google.android.odml:image`, una biblioteca de imagen de ML Kit con un nombre que el usuario no reconoce. `ThirdPartyNoticesTest` comprueba con la regla del prefijo más largo que cada coordenada nueva de la T03 cae en su entrada.

## 8. Riesgos

| Riesgo | Impacto | Mitigación |
|--------|---------|------------|
| ML Kit tarda más de 3 s en una foto de 12 MP en gama media | RF-004 incumplido | El muestreo a 2048 px reduce la imagen 3 veces por lado antes de reconocer; se mide en el moto g84 con cinco fotos (§9); si falla, el lado máximo baja a 1600 px como decisión nueva |
| El modelo empaquetado suma más de 5 MB | RNF-003 incumplido | Medida del APK `mockProdRelease` antes y después (T41); pasó (45,9 MB el universal) y A-12 resolvió quedarse con el modelo empaquetado y medir por ABI desde el bundle (D-02, enmienda) |
| Una transitiva de ML Kit trae una licencia no prevista o un permiso nuevo | «Licencias» incompleta; P8 | `transitivas.py` y `check_licenses.py` en la T03; el manifiesto fusionado se revisa en la T13 y, si ML Kit añadiera un permiso, se quita con `tools:node="remove"` o se para |
| Sin `<queries>` de `IMAGE_CAPTURE`, Android 11 o más dice que no hay cámara | «Tomar foto» desaparece en todos los teléfonos modernos | La consulta va en el manifiesto de `:core:ocr` y `CacheCaptureGatewayTest` comprueba `isCameraAvailable()` en el dispositivo |
| El proceso muere con la cámara abierta y la respuesta se pierde | La foto queda huérfana y el usuario vuelve a un traductor vacío | El `Uri` en `rememberSaveable` y la respuesta del registro al recrear; `createTarget()` barre la carpeta; prueba manual con `am kill` (§9) |
| `OutOfMemoryError` al decodificar una imagen enorme | Cierre de la app | `inSampleSize` calculado desde `inJustDecodeBounds`; captura acotada del error en `ImageLoader`, registrada sin datos, que da `CannotOpen` |
| Las dos hojas del traductor y la de escritura se solapan | Dos ventanas de diálogo a la vez | `TranslateScreen` compone una sola hoja según el estado; `ImageInputControllerTest` y `TranslateViewModelImageTest` cubren las transiciones |
| El teclado dentro de la hoja de selección tapa el contador y «Traducir» | RF-008 ilegible al editar | La hoja sube con el teclado (`MakiBottomSheet`) y la lista va en una columna desplazable con el contador y el botón fijos abajo; comprobación con la letra al 200 % (§9) |
| La verificación de dependencias rechaza los artefactos nuevos | La compilación falla en CI | `--write-verification-metadata sha256` con el comando de `docs/arquitectura.md` en la T02, con el módulo Unity y el JSON de Firebase presentes |
| Los nombres de la 002, la 005 y la 006 que este plan cita cambian antes de implementar | Tareas que no compilan | La T01 los comprueba como palabras completas, como la T01 de la 006 |

## 9. Estrategia de pruebas

**Unitarias (JVM, `./gradlew test`).** Una clase sola: `./gradlew :feature:translate:domain:test --tests "*RecognizeImageUseCaseTest*"`.

- **`:core:model`:** `LineCountRangeTest`: «0 da 0, 1 y 5 dan 1_5, 6 da gt_5».
- **`:core:testing`:** `FakesTest`: «el reconocedor de imágenes falso entrega lo programado y anota las imágenes», «la captura falsa crea destinos distintos y anota los descartes».
- **`:core:analytics`:** `AnalyticsEventMapperTest`: «el fin de un reconocimiento viaja como image_input_finished con image_source, lines y result» (los dos orígenes, los tres tramos y los cinco resultados, con un `when` propio).
- **`:feature:translate:domain`** (`runTest`, Turbine, los fakes): `CheckImageInputUseCaseTest`, `CheckCameraUseCaseTest`, `PrepareCaptureUseCaseTest`, `DiscardCaptureUseCaseTest`, `RecognizeImageUseCaseTest` (los casos de §4 y «sin respuesta en 10 s termina con Failed y lo registra como recognizeTimeout», «un CannotOpen no se registra en el logger», «un Unexpected da Failed sin volver a registrarlo»), `LineSelectionTest` (los de §4 y «una línea editada a vacío no entra en el texto», «el texto quita los espacios de los extremos de cada línea»), `TranslateDomainModuleTest`: «cada caso de uso de la imagen se resuelve con el grafo real».
- **`:feature:translate:presentation`** (`MainDispatcherRule`, casos de uso reales sobre fakes): `ImageInputControllerTest` (los de §4 y «ON_STOP durante el reconocimiento cancela y descarta», «un segundo Imagen mientras se elige no hace nada», «el límite que baja deshabilita Traducir», «sin destino de captura avisa y vuelve a reposo»), `TranslateViewModelImageTest` (los de §4 y «abrir la imagen cierra la hoja de escritura», «tras elegir texto un dictado deja la fuente en voz», «Limpiar devuelve la fuente a teclado», «el número de líneas se anuncia una vez»), `TranslateViewModelTest` y `TranslateViewModelVoiceTest` adaptadas solo en el constructor.
- **`:app`:** `KoinGraphTest`: «el grafo resuelve el reconocimiento de imágenes en los dos motores»; `ThirdPartyNoticesTest` con la entrada nueva.

**Scripts (`python -m unittest discover -s tools/tests`).** `test_check_licenses.py` con el prefijo nuevo; `test_export_privacy_policy.py` con la política nueva.

**Integración del adaptador (dispositivo, `./gradlew :core:ocr:connectedDebugAndroidTest`).** `ImageLoaderTest`: «unaImagenDe4000PorTresMilBajaA2048DeLadoMayor», «unaImagenPequeñaNoCrece», «unJpegConOrientacion6SaleGiradoNoventaGrados», «unArchivoQueNoEsImagenDaCannotOpen». `MlKitTextRecognitionGatewayTest`: «reconoceElTextoDibujadoEnUnBitmap» («SALIDA DE EMERGENCIA» en dos líneas, en orden), «unaImagenGiradaPorExifSeReconoceIgual», «unBitmapSinTextoDaCeroLineas», «unUriInexistenteDaCannotOpen». `CacheCaptureGatewayTest`: «elDestinoEsUnUriDelFileProviderEnLaCache», «descartarBorraElArchivo», «crearUnDestinoBarreLosAnteriores», «descartarUnUriAjenoNoHaceNada», «hayAppDeCamaraSegunElPackageManager».

**Integración de la app (dispositivo, motor simulado, `./gradlew :app:connectedMockDevDebugAndroidTest`).** `TranslatorImageTest` con `launchApp` y `FakeSystemDialogs` (los casos de §4 más «elegirDeLaGaleriaYCancelarDejaElCampoComoEstaba», «cerrarLaSeleccionDescartaLaFoto», «abrirLaImagenCierraLaHojaDeEscritura», «conLaOpcionDesactivadaElTextoQuedaEnElCampoConFocoSinTeclado», y por A-14 «conMuchasLineasElContadorYTraducirSeVenSinDesplazar» y «conMuchasLineasYLaLetraAl200ElContadorYTraducirSeVenSinDesplazar», con 25 líneas, el pie con alto, dentro de la ventana de la hoja y por encima de la barra de navegación antes y después de desplazar hasta la última); `TranslateScreenTest` con los estados de la imagen (eligiendo, reconociendo, seleccionando con el contador en rojo, vacío con una y con dos acciones); `MakiComponentsTest` con `MakiCheckbox`; `PopupAccessibilityTest`, `IdentityShadowsTest`, `DockKeyboardTest` y `FontScaleTest` adaptadas a la columna con «Imagen» (y la hoja de selección al 200 %).

**De extremo a extremo y manual (moto g84 con `mockDevDebug` y `unityDevDebug`):** cartel real en modo avión, con la hora de «Reconociendo…» a la selección medida cinco veces con una foto de 12 MP (mediana por debajo de 3 s); foto borrosa y foto de un paisaje; captura de pantalla desde la galería; menú con «S/ 12»; 900 caracteres; cámara cancelada; `adb shell am kill com.makisimi.app.dev` con la cámara abierta y vuelta con foto; `adb shell run-as com.makisimi.app.dev ls cache/ocr` vacío tras traducir y la galería sin foto nueva (RF-009); TalkBack en las dos hojas; la letra al 200 %; DebugView con `image_input_finished` y `translation_requested` con `source=image`; el manifiesto fusionado de release sin permisos nuevos y con el proveedor y la consulta; lo que suma ML Kit a cada ABI del bundle (RNF-003, A-12); capturas claras y oscuras para David.

**Comprobaciones de cierre:** `./gradlew test lint detekt`, `python tools/check_design_tokens.py`, `check_forbidden_imports.py`, `check_versions.py`, `check_remote_config.py`, `check_licenses.py`, `python scripts/export_privacy_policy.py`, `audit_modules.py` (módulo nuevo), `audit_security.py` (manifiesto), `validate.py --feature 007`.

## 10. Cumplimiento de la constitución

| Principio | Cómo lo cumple este plan |
|-----------|--------------------------|
| P1 | Los dos puertos, `ImageRef`, los tipos del evento y `LineSelection` son Kotlin puro en `:core:model` y `:feature:translate:domain`; ML Kit, `Uri`, `Bitmap` y `FileProvider` solo existen en `:core:ocr` y en la Route |
| P2 | `:core:ocr` depende solo de `:core:model` y `:core:common`; el traductor no conoce el adaptador ni Ajustes; `:app` cablea `ocrModule`; `audit_modules.py` con el módulo nuevo |
| P3 | Nada de `com.unity3d`; `ocrModule` entra en los dos flavors y todas las instrumentadas corren en `mock` |
| P4 | `ImageUi` inmutable dentro de `TranslateUiState`, con la fase como tipo sellado; intents y efectos nuevos tipados; el ViewModel recibe `ImageInputUseCases` y crea el controlador; la Route lanza los contratos y la Screen sigue sin estado, con vistas previas de cada fase |
| P5 | Solo `Maki*`: `MakiBottomSheet`, `MakiButton`, `MakiTextField`, `MakiStateMessage`, `MakiFloatingButton`, `MakiAnnouncer` y el nuevo `MakiCheckbox`; los iconos nuevos en `MakiIcons`; textos en `strings.xml`; 48 dp; `check_design_tokens.py` |
| P6 | Los puertos nunca lanzan: `AppResult` con `RecognitionFailure`; `OutOfMemoryError` y las excepciones de decodificación se capturan solo en `ImageLoader`, se registran sin datos y dan `CannotOpen`; la cancelación se relanza |
| P7 | Una sola dependencia nueva, autorizada en §3 (ML Kit Text Recognition 16), con su versión solo en `libs.versions.toml` y sus sumas en `verification-metadata.xml`; `:core:ocr` aplica `makisimi.android.library` y solo declara `namespace` y dependencias |
| P8 | Sin `CAMERA` ni permisos de almacenamiento: la cámara y el selector del sistema; el proveedor no exportado con concesión por `Uri`; la imagen nunca sale del dispositivo ni va a la analítica ni a los registros; `image_input_finished` lleva tres categorías cerradas; la política dice la verdad sobre la cámara (D-14); `audit_security.py` y revisión del manifiesto fusionado |
| P9 | `feature_image_input` ya tiene su valor por defecto y se aplica en el arranque; sin claves nuevas; el plazo de 10 s y los 2048 px son decisiones técnicas, no configuración; la certificación incluye el modo avión |
| P10 | A-04 a A-11 entran en `spec.md` con este plan, por delegación de David y con su aprobación del 2026-10-24; la revisión de 006 D-09 se anota en su plan en la T01; tareas con la prueba primero; Conventional Commits con `build:`, `feat(model)`, `feat(ocr)`, `feat(translate)`, `feat(designsystem)`, `feat(settings)`, `feat(app)`, `test(app)`, `docs(specs)` |

## 11. Auditoría de consistencia

**Resultado:** APROBADA
**Fecha:** 2026-10-24

Auditoría hecha por delegación de David Bernardo, con su aprobación del 2026-10-24, releyendo la constitución, `spec.md` y este plan como revisor que busca motivos para rechazar. Hallazgos y su resolución, ya incorporada arriba:

| ID | Clase | Hallazgo | Resolución |
|----|-------|----------|------------|
| H-01 | mayor | La primera versión usaba `InputImage.fromFilePath`, que decodifica la imagen entera: una de 50 MP (caso límite) no cabe en memoria y RNF-002 pide reducir antes | D-02: `ImageLoader` propio con muestreo; `fromBitmap` |
| H-02 | mayor | La orientación EXIF necesitaba `androidx.exifinterface`, que no está en el stack (P7) | D-02: `ImageDecoder` en 28 o más y `android.media.ExifInterface` del SDK en 26 y 27 |
| H-03 | mayor | Sin `<queries>` de `IMAGE_CAPTURE`, `resolveActivity` da nulo desde Android 11 y RF-002 ocultaría «Tomar foto» en todos los teléfonos | Manifiesto de `:core:ocr` con la consulta; prueba en `CacheCaptureGatewayTest`; riesgo en §8 |
| H-04 | mayor | La spec pide distinguir el alfabeto no latino y ML Kit no lo informa: el plan no podía cumplirlo tal cual | A-04 en la spec: el aviso de «sin texto» lleva siempre la línea del alfabeto latino; D-07 |
| H-05 | mayor | Un destino del grafo para la selección quedaría bajo la superficie de Unity (003 D-02) y obligaba a pasar texto del usuario por la ruta | D-04: hoja del traductor; A-05 |
| H-06 | menor | `DICTATED_KEY` no podía expresar la fuente imagen y la 006 D-09 quedaba sin revisar | D-08 y A-10; la T01 anota la revisión en el plan de la 006 |
| H-07 | menor | La política de privacidad dice que la app usa la cámara, lo que P8 y A-01 contradicen; y no cuenta el evento nuevo | D-14 con la fecha nueva y la referencia regenerada |
| H-08 | menor | La dependencia nueva no tenía entrada en «Licencias» ni prefijos en `coveredCoordinates` (005 RNF-004) | D-14 y T03, con `transitivas.py` |
| H-09 | menor | El reconocimiento no tenía plazo: un `Task` colgado dejaba «Reconociendo…» sin salida | D-11, 10 s, registrado |
| H-10 | menor | Faltaba decidir si TalkBack desactiva la traducción automática, como en la voz | D-09 y A-07: no la desactiva; el motivo de la 006 era el micrófono |
| H-11 | menor | El proceso muerto con la cámara abierta no tenía respuesta en el diseño | D-05: `Uri` en `rememberSaveable`, barrido de la carpeta, prueba manual |
| H-12 | menor | «Repetir foto» sin app de cámara no tenía sentido | A-08 y D-06: solo «Elegir otra» |
| H-13 | menor | El `cancelled` de RF-011 no estaba definido: la spec dice «cuando termina» | A-09: salir durante el reconocimiento registra `cancelled`, como la voz |
| H-14 | menor | RNF-003 no tenía medida | §9 y T47: APK `mockProdRelease` antes y después; riesgo en §8 |

| Comprobación | Resultado | Observaciones |
|--------------|-----------|---------------|
| Cada requisito de spec.md tiene diseño y prueba | Sí | §4: RF-001 a RF-011 y los cuatro RNF, con prueba JVM, instrumentada o manual nombrada |
| Nada del plan excede el alcance de spec.md | Sí | Sin cámara propia, sin recorte, sin historial de imágenes; `MakiCheckbox` y los iconos son lo mínimo para RF-005 (P5) |
| Ningún principio de la constitución se incumple | Sí | §10; P7 y P8 revisados con H-02, H-03 y H-07 |
| El stack usado está autorizado | Sí | ML Kit Text Recognition 16 (§3 de la constitución); nada más nuevo |
| Se reutiliza lo existente; no hay abstracciones duplicadas | Sí | §2: controlador, hoja, lanzadores, fakes, analítica y licencias siguen el molde de la 006 y la 005; `ObserveVoiceAutoTranslateUseCase` se comparte |
| Cada caso límite y cada RNF tiene respuesta | Sí | Final de §4 y §8 |

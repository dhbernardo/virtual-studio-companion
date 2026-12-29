# Firebase en Maki Simi

Un solo proyecto de Firebase con tres apps Android, una por entorno (decisión de la constitución; spec 001, D-06):

| Entorno | applicationId | Flavor |
|---------|---------------|--------|
| dev | `com.makisimi.app.dev` | `*Dev*` |
| qa | `com.makisimi.app.qa` | `*Qa*` |
| prod | `com.makisimi.app` | `*Prod*` |

La app usa Analytics (opt-in), Crashlytics y Remote Config. No hay backend propio ni cuentas de usuario.

## El archivo `google-services.json`

1. En la consola de Firebase, registra las tres apps anteriores dentro del mismo proyecto y descarga **un único**
   `google-services.json` (la consola incluye los tres `client`).
2. Cópialo en `app/google-services.json`. Está en `.gitignore`: **nunca se commitea** (AGENTS.md, límites).
3. `app/google-services.json.example` muestra la forma esperada con valores de relleno; sirve para probar la
   compilación, no para hablar con Firebase.

Qué cambia según exista el archivo:

| | Con `app/google-services.json` | Sin el archivo (clon limpio, CI sin secretos) |
|---|---|---|
| Plugins de Gradle | `AndroidApplicationConventionPlugin` aplica `com.google.gms.google-services` y `com.google.firebase.crashlytics`; aparece la tarea `process<Variante>GoogleServices` | No se aplican; la tarea no existe |
| En ejecución | `FirebaseApp` se inicializa y `FirebaseAvailability(isConfigured = true)` elige `FirebaseAnalyticsTracker`, `CrashlyticsAppLogger` y `FirebaseAppConfigRepository` | `FirebaseAvailability(false)` elige `NoOpAnalyticsTracker`, `LogcatAppLogger` y `DefaultsAppConfigRepository` |
| Pruebas | Las mismas: nada de Firebase se toca en JVM | Las mismas |

Comprobación rápida:

```bash
./gradlew :app:tasks --all | grep GoogleServices    # con el archivo: processMockDevDebugGoogleServices, …; sin él: nada
```

## Remote Config (RF-022 a RF-026)

Las claves viven en `core/remoteconfig/.../RemoteConfigKey.kt` y sus valores por defecto locales se repiten en
`core/remoteconfig/src/main/res/xml/remote_config_defaults.xml`; `python tools/check_remote_config.py` falla si divergen.

| Clave | Tipo | Por defecto | Validación |
|-------|------|-------------|------------|
| `min_version_code` | entero | `1` | ≥ 0; si no es numérico, negativo o no cabe en un entero, se usa el valor por defecto y se registra un error no fatal con la clave |
| `feature_voice_input` | bandera | `true` | `true` o `false` (sin distinguir mayúsculas); otro valor → por defecto más error con la clave |
| `feature_image_input` | bandera | `true` | ídem |
| `feature_practice` | bandera | `false` | ídem |
| `translate_max_chars` | entero | `300` | de 1 a 5000 (máximo de caracteres del traductor, spec 002 RF-004); si no es numérico o está fuera del rango, se usa el valor por defecto y se registra un error no fatal con la clave |

Comportamiento: lo descargado se aplica en el **siguiente arranque** (`activatePending()` al arrancar; `fetch()` nunca
activa, D-07). El intervalo mínimo entre descargas depende del entorno: dev 0 s, qa 300 s, prod 43 200 s
(`BuildConfig.REMOTE_CONFIG_MIN_FETCH_SECONDS`). Si `min_version_code` supera el `versionCode` instalado, la app muestra
la pantalla de actualización obligatoria y, aun así, vuelve a descargar la configuración para desbloquearse cuando el
mínimo baje (D-19).

## Analytics (RF-019 a RF-021, P8)

- **Apagada por defecto.** El manifiesto declara `firebase_analytics_collection_enabled=false`,
  `google_analytics_adid_collection_enabled=false` y, desde la 005, `google_analytics_automatic_screen_reporting_enabled=false`
  (las pantallas visitadas no se registran, como dice la política; spec 005, D-19), y quita los permisos `com.google.android.gms.permission.AD_ID`,
  `ACCESS_ADSERVICES_AD_ID`, `ACCESS_ADSERVICES_ATTRIBUTION` y `BIND_GET_INSTALL_REFERRER_SERVICE` que fusiona el SDK.
- Solo `ApplyAnalyticsConsentUseCase` la enciende cuando el consentimiento guardado es `Granted`; al pasar a `Denied`
  se desactiva y se llama a `resetAnalyticsData()`.
- **Eventos** (lista cerrada en `AnalyticsEventMapper`; `FakeAnalyticsTracker` falla ante cualquier parámetro fuera de
  la lista):

| Evento | Parámetros | Valores |
|--------|------------|---------|
| `app_opened` | `environment` | `dev`, `qa`, `prod` |
| | `engine` | `mock`, `unity` |
| | `theme` | `light`, `dark` (tema efectivo) |
| `translation_requested` (spec 002 RF-019) | `text_length` | longitud del texto enviado al motor, en caracteres |
| | `signs` | número de señas previstas que informó el motor |
| | `source` | `keyboard`, `voice`, `image`; `voice` si el borrador enviado recibió un dictado (spec 006, A-08, D-09) |
| `sign_played` (spec 003 RF-013) | `sign_id` | identificador de la seña del catálogo |
| | `category_id` | identificador de su categoría |
| | `origin` | `list` o `detail` |
| `category_played` (spec 003 RF-013) | `category_id` | la categoría reproducida entera con «Reproducir todo» |
| `catalog_searched` (spec 003 RF-013) | `query_length` | longitud del texto buscado, en caracteres |
| `setting_changed` (spec 004 RF-013, spec 005 RF-010, spec 006 RF-013) | `setting` | `avatar`, `framing`, `background`, `idle_motion`, `brightness` y `performance` en la pantalla Avatar (004); `theme` al elegir el tema en «Apariencia»; `voice_auto_translate` al cambiar «Traducir al terminar de dictar» en «Voz» |
| | `setting_value` | con `avatar`, su identificador; con `framing`, `full`, `torso` o `face`; con `background`, el fondo; con `idle_motion`, la intensidad en % u `off`; con `brightness`, el %; con `performance`, `normal`, `saver` o `smooth`; con `theme`, `system`, `light` o `dark`: la preferencia elegida, no el tema efectivo; con `voice_auto_translate`, `on` u `off`; solo si quedó guardado y si cambió |
| `appearance_reset` (spec 004 RF-013) | — | sin parámetros |
| `voice_input_finished` (spec 006 RF-011, A-14) | `duration_range` | `lt_5s` (menos de 5 s), `5_15s` (de 5 a 15 s) o `gt_15s` (más de 15 s), desde la primera petición de escucha hasta el final, el error o la cancelación |
| | `result` | `text`, `no_match`, `cancelled`, `error_network`, `error_busy`, `error_language`, `error_unavailable`, `error_permission` o `error_other` |
| `image_input_finished` (spec 007 RF-011, D-10) | `image_source` | `camera` o `gallery` |
| | `lines` | `0`, `1_5` (de 1 a 5 líneas) o `gt_5` (más de 5) |
| | `result` | `text`, `no_text`, `cannot_open`, `cancelled` (se salió durante el reconocimiento) o `error` (plazo agotado o fallo del reconocedor) |
| `history_replay` (spec 008 RF-012, D-10) | — | sin parámetros: nunca la frase repetida |
| `favorite_changed` (spec 008 RF-012, A-11) | `item_type` | `phrase` o `sign` |
| | `state` | `on` u `off`, el estado nuevo |
| | `sign_id` | solo si es una seña; de una frase, ni el texto ni su longitud |
| `practice_answered` (spec 009 RF-011, D-10) | `category_id` | la categoría de la seña preguntada, también en «Todas»; nunca la seña |
| | `correct` | `yes` o `no` |
| `practice_finished` (spec 009 RF-011, A-09) | `category_id` | la categoría practicada, o `all` en «Todas» |
| | `correct_count` | aciertos de la sesión |
| | `points` | puntos de la sesión |

Y una propiedad de usuario, `avatar_id`, con el identificador del avatar en uso (spec 004, D-12).

El apartado «Estadísticas de uso» de la política detalla todo lo de esta tabla, y la explicación de Ajustes › Privacidad
y la página de analítica de la introducción enumeran las mismas funciones, siempre sin el contenido (spec 005, A-25;
spec 008, A-15; spec 009, A-15; spec 010, A-20). El evento de una función nueva cambia los tres textos en el mismo
commit.

Un dictado registra un solo `voice_input_finished` aunque pida `es` tras `es-PE` o repita una vez un micrófono ocupado
(spec 006, A-12, A-13); la explicación del permiso y una denegación no lo registran. Nunca lleva el audio ni el texto
dictado.

Un reconocimiento de imagen registra un solo `image_input_finished`, también si se cancela (spec 007, A-09); abrir las
opciones, cancelar la cámara o el selector y cerrar la selección no registran nada. Nunca lleva la imagen ni el texto.

Cambiar «Compartir estadísticas de uso» no registra ningún evento de la app (spec 005, RF-012, D-11).

La introducción del primer arranque (spec 010, RF-005, D-09) no registra nada: ni al ver sus páginas, ni al aceptar o
rechazar la analítica, ni al repasarla desde «Acerca de». Aceptar enciende la recogida desde el siguiente evento;
`app_opened` se registra desde el siguiente arranque (A-16).

Nunca se envía texto del usuario, nombres, correos, teléfonos ni imágenes (RNF-002).

## Crashlytics (RF-017, RF-018)

No depende del consentimiento de analítica (spec 001, A-08). `RegisterCrashContextUseCase` fija al arrancar estas
claves personalizadas en todos los informes:

| Clave | Valor |
|-------|-------|
| `environment` | `dev`, `qa` o `prod` |
| `engine` | `mock` o `unity` |
| `version_code` | el `versionCode` instalado |

Un error no fatal (`AppLogger.error(component, operation, cause)`) añade la miga `component.operation`, las claves
`last_error_component` y `last_error_operation`, y registra la causa; los mensajes nunca contienen el contenido de un
evento del motor ni texto del usuario.

## Permisos esperados en el manifiesto fusionado

```text
android.permission.INTERNET
android.permission.ACCESS_NETWORK_STATE
android.permission.WAKE_LOCK
android.permission.RECORD_AUDIO                            (spec 006, de :core:speech; se pide al tocar «Dictar»)
<applicationId>.DYNAMIC_RECEIVER_NOT_EXPORTED_PERMISSION   (lo genera AndroidX; no es un permiso de sistema)
```

Y, sin ser permisos (spec 006, D-02, A-17, H-42):

```text
<uses-feature android:name="android.hardware.microphone" android:required="false" />   (sin micrófono, la app se instala y funciona sin voz)
<queries> con la acción android.intent.action.VIEW y el esquema market                  (spec 005, RF-025)
<queries> con la acción android.speech.RecognitionService                               (spec 006: sin ella, desde Android 11 no se ve el servicio)
<queries> con la acción android.media.action.IMAGE_CAPTURE                              (spec 007: sin ella, desde Android 11 no se ve la app de cámara)
<provider> androidx.core.content.FileProvider, autoridad <applicationId>.ocr, no exportado, grantUriPermissions   (spec 007, D-03: la foto temporal)
```

En las variantes `unity*`, el módulo de Unity añade además estas tres, que necesita el avatar 3D desde la 001 (aceptadas por
David Bernardo el 2026-10-23, spec 006 T155). La primera es obligatoria: Google Play no ofrece la app a teléfonos sin
OpenGL ES 3.1, en los que el avatar no puede arrancar.

```text
<uses-feature android:glEsVersion="0x00030001" />                                        (Unity: OpenGL ES 3.1, obligatoria)
<uses-feature android:name="android.hardware.vulkan.version" android:required="false" />  (Unity)
<uses-feature android:name="android.hardware.touchscreen" android:required="false" />     (Unity)
```

Cualquier otro permiso que aparezca tras actualizar el BoM de Firebase se revisa y, si no hace falta, se quita en
`app/src/main/AndroidManifest.xml` con `tools:node="remove"`. Comprobación:

```bash
./gradlew :app:assembleMockDevDebug
grep -nE "uses-permission|uses-feature|<queries>" app/build/intermediates/merged_manifest/mockDevDebug/processMockDevDebugMainManifest/AndroidManifest.xml
python .claude/skills/android-security/scripts/audit_security.py .
```

El apartado «Permisos» de la política de privacidad (`legal_privacy_policy.xml`, spec 005, T69) nombra estos permisos.
La 006 contrastó el apartado con el manifiesto fusionado de release al añadir `RECORD_AUDIO` (spec 006, T132). La 007
no añade `CAMERA`: la foto la toma la app de cámara del sistema sobre un `Uri` del `FileProvider` y la galería la abre
el selector de fotos, así que la política dice desde su versión del 2026-10-24 que la app no pide el permiso de cámara
ni el de almacenamiento (spec 007, D-14). La funcionalidad que cambie lo que se envía actualiza el texto y la fecha de
la política en su propia spec.

## Lista de publicación

Antes de subir un bundle de tienda (`./gradlew :app:bundleUnityProdRelease`), en este orden (spec 005, A-02, A-15, A-20;
plan 005, D-04, D-08 y D-19):

1. Dar `makisimi.prod.privacyPolicyUrl` y `makisimi.prod.contactEmail` con valores reales en `gradle.properties` o con
   `-P`; `verifyProdStoreConfig` no deja empaquetar el bundle de prod con los marcadores de example.com. El correo ya
   está (`makisimi.app@gmail.com`, spec 005, A-23) y la dirección también: el gist
   `https://gist.github.com/dhbernardo/6f7742a94e52c9704256038a15cf8a1f` (A-26).
2. Fijar en la consola de Firebase 2 meses de conservación de los datos de eventos de Analytics, el plazo que dice la
   política.
3. Comprobar que la política describe exactamente las funciones de este bundle (voz, fotos y lo que se envía); si el
   bundle sale antes de la 006 o la 007, ajustar la versión antes de publicarla.
4. Ejecutar `python scripts/export_privacy_policy.py --publish --markdown docs/privacidad/politica-de-privacidad.md`:
   `--publish` guarda la versión con su fecha en `docs/privacidad/` y se niega si una versión ya publicada cambió sin
   fecha nueva (A-20). Si el `.md` cambió, pegarlo en el gist de la política como revisión nueva, sin borrar las
   anteriores: la historia de revisiones del gist guarda cada versión con su fecha (spec 005, A-26).
5. Rellenar el formulario de seguridad de los datos de Google Play a partir de la política, sin la solicitud de
   borrado: lo enviado no se puede asociar a nadie, así que no se puede consultar ni borrar a petición.
6. Declarar el público objetivo de acuerdo con el apartado «Edad» de la política (no dirigida a menores de 14 años; spec
   005, A-24).

Respuestas del formulario de seguridad de los datos para la voz (spec 006, RNF-004, A-07, A-21; contrastadas el
2026-10-23 con la ayuda de Play Console «Proporcionar información para la sección Seguridad de los datos» y «Permisos y
API que acceden a información sensible»):

- **Audio:** la app no lo recoge ni lo transmite. Play llama recogida a enviar datos desde la app fuera del teléfono, y
  la app no graba ni guarda el audio ni lo envía: lo capta y lo reconoce el servicio de voz del sistema, con las
  condiciones de su proveedor (A-21).
- **Texto dictado:** no sale del teléfono hacia Maki Simi ni va a Analytics ni a Crashlytics; se trata solo en el
  teléfono, así que no se declara como recogido.
- **`voice_input_finished`:** entra en las interacciones con la app, con los demás eventos de Analytics, y solo se envía
  con «Compartir estadísticas de uso» activado.
- **Declaración de permisos:** ni `RECORD_AUDIO` ni la consulta de `android.speech.RecognitionService` piden el
  formulario de declaración de permisos de Play Console: la lista de permisos restringidos no incluye el micrófono, y
  la visibilidad de paquetes solo lo pide para `QUERY_ALL_PACKAGES`, no para una consulta acotada con `<queries>`.

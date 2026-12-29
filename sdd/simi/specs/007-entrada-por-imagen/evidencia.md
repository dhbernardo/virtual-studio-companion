# Evidencia 007: Entrada por imagen

## Cómo se implementó (2026-10-24)

Por petición de David, la 007 se implementa en una sesión en la nube sin SDK de Android ni acceso al repositorio de
Google (`dl.google.com`), así que ningún `./gradlew` del proyecto pudo ejecutarse. Lo que sí se ejecutó: las pruebas
JVM de los módulos Kotlin puro (`:core:common`, `:core:model`, `:core:testing`, `:core:signavatar-mock` y
`:feature:*:domain`) con un build auxiliar sin AGP, y las comprobaciones Python de `AGENTS.md`. Las tareas cuyo
«Hecho cuando» exige Gradle, un emulador o un teléfono quedan sin marcar, con una nota con el comando pendiente; el
código y las pruebas están escritos.

## Fase 1

### T01: la base y los nombres de la 002, la 005 y la 006 (2026-10-24)

- **La base de la 007:** `55f60989da789200a3255a6839cee20fbc9e6bc2` (`Merge origin/develop into claude/loving-thompson-eagw10`, sobre `918aa94`).
- **Condición de entrada:** `test -d core/unity/unityLibrary && test -f app/google-services.json` termina con 1 en esta sesión (ni el módulo Unity ni el JSON de Firebase están en la nube): la T02 no puede regenerar la verificación de dependencias aquí y queda para la máquina de David.

Las dos comprobaciones que no deben imprimir nada (salida vacía):

```text
$ while read -r n; do git grep --untracked -qwF -e "$n" -- app core feature scripts tools || echo "FALTA $n"; done < specs/007-entrada-por-imagen/evidencia/t01-nombres.txt
$ test -f specs/005-ajustes-y-acerca-de/evidencia/transitivas.py && test -f app/src/androidTest/assets/legal/privacy_policy.txt; echo $?
0
```

Ningún nombre de §2 del plan cambió. La revisión de 006 D-09 queda anotada bajo esa decisión en `specs/006-entrada-por-voz/plan.md` («Revisada por la 007»).

## Fase 3

### T13: el manifiesto fusionado (pendiente)

Sin Gradle en esta sesión, el extracto de `processMockProdReleaseMainManifest` queda para la máquina de David. Frente a
«Permisos esperados en el manifiesto fusionado» de `docs/firebase.md` se esperan solo dos elementos nuevos, los dos del
manifiesto de `:core:ocr`: el `<provider>` `androidx.core.content.FileProvider` con autoridad `<applicationId>.ocr`, no
exportado y con `grantUriPermissions`, y la consulta `<queries>` de `android.media.action.IMAGE_CAPTURE`. Ningún
permiso nuevo: ML Kit con el modelo empaquetado no declara ninguno; si el manifiesto fusionado mostrara alguno, se
quita con `tools:node="remove"` en `core/ocr/src/main/AndroidManifest.xml` y se anota aquí.

`audit_security.py` deja un aviso SEC004 sobre el `<application>` de ese manifiesto («copias de seguridad sin reglas
de exclusión»): es el elemento que aloja el `<provider>` en una librería, y las reglas de copia las declara `:app`
(`backup_rules.xml` y `data_extraction_rules.xml`, que solo incluyen `datastore/`, así que `cache/ocr` queda fuera).

## Fases 4 a 9: lo ejecutado en la nube (2026-10-24)

- **Build auxiliar JVM** (`scratchpad/jvmcheck`, Gradle 9.6 con el plugin de Kotlin 2.2.10 sin AGP, sobre las fuentes
  reales de `:core:common`, `:core:model`, `:core:testing`, `:core:signavatar-mock`, `:feature:*:domain`, el
  `AnalyticsEventMapper` de `:core:analytics` y la lógica del traductor de `:feature:translate:presentation` con dobles
  de `androidx.lifecycle.ViewModel`, `SavedStateHandle` y `@Immutable`): todo en verde. De la 007: `LineCountRangeTest`
  (2), `FakesTest` (13, con las dos nuevas), `AnalyticsEventMapperTest` (14, con la nueva), `CheckImageInputUseCaseTest`
  (2), `CheckCameraUseCaseTest` (1), `PrepareCaptureUseCaseTest` (2), `DiscardCaptureUseCaseTest` (1),
  `LineSelectionTest` (7), `RecognizeImageUseCaseTest` (8), `TranslateDomainModuleTest` (3), `ImageInputControllerTest`
  (29), `TranslateViewModelImageTest` (15); y sin regresiones `TranslateViewModelTest` (63), `TranslateViewModelVoiceTest`
  (28, con `field_source`), `DictationControllerTest` (34) y `PhraseSegmentsTest` (22).
- **Comprobaciones Python:** `check_design_tokens.py`, `check_forbidden_imports.py`, `check_versions.py`,
  `check_remote_config.py`, `check_licenses.py`, `python -m unittest discover -s tools/tests` (63), `audit_modules.py`
  (0 errores, el aviso de siempre de `:core:unity`), `audit_security.py` (0 errores, el aviso SEC004 explicado en la
  fase 3) y `validate.py` (0 errores).
- **Sin ejecutar:** cualquier `./gradlew` del proyecto, las instrumentadas y las comprobaciones en el teléfono. El
  código Android y Compose (`:core:ocr`, la presentación del traductor, `MakiCheckbox`, los iconos y las instrumentadas)
  se escribió copiando los patrones de la 006 y releyendo el diff; puede traer errores de compilación que se corrigen
  en la primera pasada en la máquina de David.

### Los comandos para la máquina de David, en orden

```bash
# 1. Dependencias nuevas (T02), con core/unity/unityLibrary y app/google-services.json presentes
./gradlew --write-verification-metadata sha256 :app:assembleMockDevDebug :app:assembleUnityDevDebug :app:assembleMockDevDebugAndroidTest :core:database:assembleDebugAndroidTest :core:ocr:assembleDebugAndroidTest test lint detekt
git diff --stat gradle/verification-metadata.xml
./gradlew makisimiVariants
# 2. Licencias de las transitivas (T03)
./gradlew :app:dependencies --configuration mockProdReleaseRuntimeClasspath > /tmp/mock.txt
./gradlew :app:dependencies --configuration unityProdReleaseRuntimeClasspath > /tmp/unity.txt
python specs/005-ajustes-y-acerca-de/evidencia/transitivas.py /tmp/mock.txt /tmp/unity.txt | tee specs/007-entrada-por-imagen/evidencia/t03-transitivas.txt
# 3. Suite JVM, lint y detekt
./gradlew test lint detekt
python .claude/skills/android-architecture/scripts/audit_modules.py .
# 4. El adaptador en el teléfono y en los emuladores (T09 a T11, T13)
./gradlew :core:ocr:connectedDebugAndroidTest
# 5. La app (T21, T32, T34 a T38)
./gradlew :app:connectedMockDevDebugAndroidTest
# 6. El manifiesto fusionado y el tamaño (T13, T41)
./gradlew :app:assembleMockProdRelease
grep -o 'android:name="android.permission[^"]*"' app/build/intermediates/merged_manifests/mockProdRelease/*/AndroidManifest.xml | sort -u
# 7. Las pruebas manuales de T31 y T41, y después marcar las tareas y git push origin develop
```

## Pasada en la máquina de David (2026-10-24)

Primera compilación y primeras pruebas del código escrito en la nube, sobre `develop` tras la fusión `f2cc4027`, en el
moto g84 (`ZT322JPN6C`, Android 15). No se arrancó ningún emulador.

- `./gradlew test lint detekt` en verde (1398 pruebas JVM, 3 saltadas); `./gradlew -p build-logic test`, 9 de 9;
  `check_design_tokens.py`, `check_forbidden_imports.py`, `check_versions.py`, `check_remote_config.py`,
  `check_licenses.py`, `python -m unittest discover -s tools/tests` (63), `audit_modules.py` (31 módulos, 0 errores),
  `audit_security.py` (0 errores, el aviso SEC004 de `core/ocr/src/main/AndroidManifest.xml` de siempre) y
  `validate.py` terminan sin errores.
- `./gradlew :core:database:connectedDebugAndroidTest`: 32 de 32 (`MakiDatabaseMigrationTest` 6,
  `RoomFavoriteSignsRepositoryTest` 4, `RoomSignCatalogRepositoryTest` 13, `RoomTranslationHistoryRepositoryTest` 9).
- `./gradlew :core:ocr:connectedDebugAndroidTest`: 15 de 15 (`CacheCaptureGatewayTest` 5, `ImageLoaderTest` 6,
  `MlKitTextRecognitionGatewayTest` 4).
- `./gradlew :core:speech:connectedDebugAndroidTest`: 13 pasan y las 15 de `SpeechExplorationTest` se saltan por su
  `assume` (exploración con alguien que hable).
- `./gradlew :app:connectedMockDevDebugAndroidTest`: la primera vez, 22 fallos en 496; tras las correcciones, solo las
  clases que fallaron y al final la suite entera otra vez: 494 de 496, con dos saltadas por su `assume`
  (`StageErrorPopupTest`, sin teclado en pantalla en ese caso, y `VoicePermissionManualTest`, manual).
- Correcciones de código: `HistoryDao.record` pasa a transacción bloqueante (201 escrituras seguidas tardaban 2,2 s con
  la suspendida, por encima de los 2 s del plan de la 008) y la fila del resultado de la práctica fusiona sus hijos
  (RNF-002 de la 009). El resto, en las pruebas, sin cambiar lo que comprueban: fechas y textos de la política renovada,
  un solo `setContent` por prueba, la píldora del menú que tapa los botones del final, la cabecera del día en mayúsculas,
  la lista perezosa, la glosa `mama` del catálogo, la imagen girada por EXIF y la medida de Guardado con la sonda de la
  003 (commits `8f40e992` a `e8811d9c`).
- `./gradlew :app:installMockDevDebug` y `RECORD_AUDIO` concedido al terminar.
- Las tareas que piden emuladores, TalkBack, capturas, DebugView o pruebas a mano pasan a la última fase de `tasks.md`.

### T13: el manifiesto fusionado de `mockProdRelease`

`grep -o 'android:name="android.permission[^"]*"' app/build/intermediates/merged_manifests/mockProdRelease/*/AndroidManifest.xml | sort -u`
da `ACCESS_NETWORK_STATE`, `INTERNET`, `RECORD_AUDIO` y `WAKE_LOCK`, más el
`com.makisimi.app.DYNAMIC_RECEIVER_NOT_EXPORTED_PERMISSION` de AndroidX: la lista de `docs/firebase.md`, sin ningún
permiso nuevo. Están el `<provider>` `androidx.core.content.FileProvider` con `android:authorities="com.makisimi.app.ocr"`,
`exported="false"` y `grantUriPermissions="true"`, y la consulta de `android.media.action.IMAGE_CAPTURE` en `<queries>`.

### T41: el tamaño del APK, parado y resuelto con A-12

`app-mock-prod-release-unsigned.apk` mide 45,9 MB; el último `mockProdRelease` anterior a la 007 (2026-10-23) medía
3,1 MB. Casi todo es la biblioteca nativa del modelo empaquetado, `libmlkit_google_ocr_pipeline.so`, una por ABI:

| ABI | Tamaño en el APK (guardada sin comprimir) |
|---|---|
| `x86_64` | 11,6 MB |
| `x86` | 11,6 MB |
| `arm64-v8a` | 11,1 MB |
| `armeabi-v7a` | 6,8 MB |

Hay además 1,3 MB de modelo en `assets/mlkit-google-ocr-models`. Desde un bundle, un teléfono arm64 descarga unos 12 MB
más. La tarea pide parar si crece más de 5 MB: queda para que David decida (por ejemplo, el modelo de Google Play
Services, que no va en el APK pero se descarga la primera vez, o aceptar el tamaño y corregir RNF-003 y D-02).

**Medida por ABI desde el bundle (2026-10-24).** Decidido por delegación de David, con su aprobación del 2026-10-24 (spec A-12,
plan D-02): se acepta el modelo empaquetado y RNF-003 se mide por teléfono. `bundletool` 1.18.3 está en la caché de
Gradle, pero sin sus dependencias (no es un jar autónomo), así que la medida sale del propio bundle
`./gradlew :app:bundleMockDevRelease` (`app-mock-dev-release.aab`, 26,2 MB, las mismas dependencias que
`mockProdRelease`): el tamaño de cada entrada y, para la descarga, el de esa entrada comprimida con deflate de nivel 9
(Google Play comprime la descarga; el teléfono guarda la biblioteca sin comprimir, porque con `minSdk` 26 no se extrae).
El código de ML Kit se acota con el APK universal: fuera de las bibliotecas y el modelo, mide 3,6 MB frente a los 3,1 MB
de antes de la 007, y esos 0,5 MB incluyen también el código de la 007 a la 010.

| ABI | `libmlkit_google_ocr_pipeline.so` | comprimida | Descarga por teléfono | Instalado por teléfono |
|---|---|---|---|---|
| `arm64-v8a` | 11,06 MB | 4,37 MB | ≤ 6,2 MB | ≤ 12,9 MB |
| `armeabi-v7a` | 6,78 MB | 3,50 MB | ≤ 5,3 MB | ≤ 8,6 MB |
| `x86_64` | 11,63 MB | 4,44 MB | ≤ 6,2 MB | ≤ 13,4 MB |
| `x86` | 11,56 MB | 4,57 MB | ≤ 6,4 MB | ≤ 13,4 MB |

A cada fila se suman el modelo de `assets/mlkit-google-ocr-models` (1,49 MB sin comprimir en el bundle, 1,27 MB en el
APK) y como mucho 0,5 MB de código. Todas quedan por debajo del límite nuevo de RNF-003 (8 MB descargados y 16 MB
instalados): la parte del tamaño de la T41 se cumple. Lo demás de la T41 sigue pendiente en el moto g84.

`./gradlew makisimiVariants` lista las 12 variantes con `--no-configuration-cache`; con la caché de configuración,
la tarea de `build-logic` falla al leer los recursos que genera `google-services`, ajeno a la 007.

**Corregido el 2026-10-24.** En un worktree de `918aa945` (anterior a la 007, con `app/google-services.json` copiado)
falla igual: `Querying the mapped value of … processMockDevDebugGoogleServices … before task … has completed is not
supported`. La causa es que `registerVariantsTask` buscaba `app_name` en `variant.sources.res.all`, que incluye las
carpetas que generan `processXGoogleServices` y las dos tareas de Crashlytics; la caché de configuración no deja leer
la salida de una tarea antes de ejecutarla, y las pruebas de TestKit no lo veían porque corren sin el JSON de Firebase.
Ahora lee `variant.sources.res.static` (solo las carpetas de las fuentes, que son las que definen `app_name`):
`./gradlew makisimiVariants` imprime las 12 variantes y guarda la entrada de la caché, y `./gradlew -p build-logic test`
pasa 9 de 9.

## Comprobaciones en dispositivo sin persona (2026-10-24)

Las ejecutó el agente por delegación de David, de una en una y con `ANDROID_SERIAL`. A petición de David, el Samsung S24
Ultra (`RFCXB0V6W0M`, SM-S928B, Android 16, API 36, navegación por gestos, 384 × 832 dp) sustituye a
`maki_x86_64_api36`, igual que en la 005: donde una tarea dice `maki_x86_64_api36`, vale el S24. No se cambió ningún
ajuste del teléfono: `font_scale` 1.0, las tres escalas de animación 1.0, `show_touches` 0 y
`show_ime_with_hard_keyboard` 1, antes y después. El moto g84 no se usó.

### T10 y el arreglo para Android 8.0: `:core:ocr` en `maki_x86_64_api26`

En frío (`-no-snapshot-load`), `connectedAndroidTest` no instala en ese emulador. Por eso se usaron
`adb install -r -t` del APK de prueba de `:core:ocr` y `am instrument -w -r`. La pasada anterior había destapado dos
fallos, y los arregla `8b1e00c4`:

- **Error de la app.** `CacheCaptureGateway` nombraba el destino con el instante. Dos destinos creados en el mismo
  milisegundo compartían archivo, y lo vio `crearUnDestinoBarreLosAnteriores`. Ahora usa `File.createTempFile`, como
  dice el plan.
- **Error de la prueba.** `TestImages` guardaba la orientación con `android.media.ExifInterface`. En las API 26 y 27,
  esa clase lee 5000 bytes para reconocer el formato y no guarda nada en un JPEG más corto, y el bitmap liso de la
  prueba ocupa menos de 1 KB. Ahora la prueba escribe a mano el segmento APP1 con la orientación, más un comentario
  de relleno. El adaptador no cambia: una foto real siempre pasa de 5000 bytes.

Resultado: `OK (15 tests)`. Pasan `ImageLoaderTest` 6, con las cuatro de la T10, `CacheCaptureGatewayTest` 5 y
`MlKitTextRecognitionGatewayTest` 4. El detalle está en [ocr-api26.txt](evidencia/ocr-api26.txt).

### T11: `:core:ocr` en el S24

`OK (15 tests)`, con las cuatro de `MlKitTextRecognitionGatewayTest` que pide la T11. Corrió sobre el mismo arreglo de
`TestImages`. El detalle está en [ocr-s24-RFCXB0V6W0M.txt](evidencia/ocr-s24-RFCXB0V6W0M.txt).

### T37: la suite de la app en el S24

Primera pasada, sobre `b94cdb30` con el arreglo anterior: 497 pruebas, 492 pasan, 4 fallan y 1 se salta por su
`assume` (`VoicePermissionManualTest`, manual). El detalle por clases está en
[instrumentadas-s24-RFCXB0V6W0M.txt](evidencia/instrumentadas-s24-RFCXB0V6W0M.txt). Después se repitió solo lo que
falló:

- **Error de la app: la píldora al 200 % pasaba del 90 % del ancho.** Fallaban
  «al200LaPildoraConCuatroItemsCabeSinRecortarElNombreActivo» y
  «al200LaFranjaDelTraductorLaPildoraYLaFranjaDeLaCabeceraExpandidaYCompactaNoDesbordanNiSeSuperponen», de
  `FontScaleTest`, con «la píldora (984.0) ocupa menos del 90 % del ancho (1080)». El moto g84 mide 411 dp y no lo
  veía. Lo arregla `3ec6cb4e`, que se recoge como 008 A-13, decidida por delegación de David y pendiente de su
  revisión. `MakiDock` ocupa como mucho el 90 % del ancho que recibe. Si el ítem activo no cabe, su relleno lateral
  baja a `spacing.small` y, como último recurso, su nombre pasa a elipsis. La prueba nueva
  «alDoscientosEnUnAnchoDe384DpLaPildoraOcupaComoMuchoEl90PorCientoYCadaItemConservaSuZonaTactil», de `MakiDockTest`,
  usa la escala lineal y lo comprueba con cuatro y con cinco ítems. No se ejecutó contra el código anterior, que no
  tiene `MakiDockDefaults.MaxWidthShare`: el rojo es el de `FontScaleTest`.
- **Error de la prueba: la ilustración medida en dp.** «laIlustracionCambiaDeColoresConElTema», de
  `MakiComponentsTest` (010 T12), daba «expected:<200.0.dp> but was:<200.17778.dp>». A 450 ppp, 200 dp son 562,5 px y
  el nodo mide 563. Ahora compara píxeles (`84bcf43e`).
- **Lentitud, sin arreglo: «al200LaVelocidad125YLosFlotantesNoDesbordanNiSeSuperponen».** Dentro de la suite, «repetir»
  y la velocidad se solapaban 45 px. Pasa sola, y también con su clase entera: es una medida tomada antes de que la
  columna se recoloque tras recrear la Activity. La columna con «Imagen» cabe al 200 % en 832 dp de alto.

Con los dos arreglos, `am instrument -w -e class MakiDockTest,FontScaleTest,MakiComponentsTest,PracticeDockTest,MainActivityMockTest`
da 105 pruebas y 1 fallo: la prueba nueva pedía el nombre entero también con la escala lineal. Una vez corregida la
prueba, `MakiDockTest` da `OK (12 tests)`; las otras 93 ya pasaban, entre ellas las 23 de `FontScaleTest`, las 57 de
`MakiComponentsTest` y las 3 de `PracticeDockTest`. El S24 se queda con `mockDevDebug` instalado.

### T37: `FontScaleTest` en `maki_x86_64_55in`

Ese emulador tiene Android 16 y una pantalla de 1080 × 2160 a 440 ppp. Dentro de la suite entera de la app, recién
borrado y sobre `84bcf43e`, `FontScaleTest` pasa 23 de 23. Es la segunda pasada de la 010: ver su `evidencia.md` y
[instrumentadas-maki_x86_64_55in.xml](../010-primer-arranque/evidencia/instrumentadas-maki_x86_64_55in.xml).
Con esto, y con el S24, la T37 se cumple.

## Comprobaciones con David en el moto g84 (2026-10-24)

David hizo a mano las comprobaciones de la T31 y la T41 en el moto g84 (`ZT322JPN6C`, Android 15), entre las 12:30 y
las 13:40, y el agente anotó lo que vio y las salidas de `adb`. Se usaron dos compilaciones: `mockDevDebug` de las
11:49 (sobre `b94cdb30`) para los tiempos, y `unityDevDebug` de las 13:07 (sobre `143a3303`) para TalkBack, la letra al
200 % y la analítica. Las grabaciones de la cámara y de la galería **no se suben**: muestran el correo de David, datos
personales de una captura de pantalla y los de un recibo.

### T31: los lanzadores del sistema y la captura en vuelo

- «Tomar foto» abre la app de cámara y «Elegir de la galería» abre el selector de fotos, los dos **sin ningún diálogo
  de permiso**. Las dos imágenes vuelven con la selección de líneas.
- Captura en vuelo: con la cámara abierta, `adb shell am kill com.makisimi.app.dev` (pid 11482; ya muerto, con
  `com.motorola.camera3` delante). David aceptó la foto y la app volvió con las líneas reconocidas.

### T41: modo avión, tiempos, imagen temporal y casos

- **Tiempo (modo avión, `mockDevDebug`).** Cinco fotos de páginas de libro y de recibos con muchas líneas, más
  exigentes que un cartel. De «Reconociendo…» a la hoja de selección, medido en la grabación a 10 fps: 1,3 · 1,7 ·
  0,8 · 1,6 · 0,8 s. La **mediana es 1,3 s**, por debajo de 3 s (RNF-001). Con `unityDevDebug` no se cronometró: el
  reconocimiento es el mismo adaptador `:core:ocr` en los dos motores.
- **Imagen temporal (RF-009).** Tras cerrar las hojas, `adb shell run-as com.makisimi.app.dev ls cache/ocr` sale vacío.
  La última foto de `/sdcard/DCIM/Camera` es del 2026-10-08, así que la cámara no dejó ninguna foto nueva. Tras
  traducir con el arreglo `143a3303`, `cache/ocr` tiene 0 archivos.
- **Casos (RF-005, RF-007).** Una captura de pantalla desde la galería reconoce su texto. «S/ 12» se reconoce con el
  símbolo. Un paisaje y una foto borrosa dan «No se encontró texto en la imagen».
- **Muchas líneas (A-14).** Antes del arreglo, la hoja «Texto de la imagen» ocupaba toda la altura y el contador y
  «Traducir» quedaban fuera de la pantalla. Con `143a3303`, David vio el contador y «Traducir» fijos abajo y la lista
  desplazándose.
- **TalkBack y 200 % (`unityDevDebug`).** El botón se anuncia «Imagen, botón, ventana emergente»; «Tomar foto» y
  «Elegir de la galería», como botones. Al recorrer las casillas, TalkBack lee cada una con su línea. Al 200 % nada se
  recorta. En la galería, una imagen sin texto se lee «Hoja inferior, No se encontró texto en la imagen». El contador
  no se anotó aparte: es un texto suelto («26 / 300» en el volcado de `uiautomator` del S24), que TalkBack lee al
  recorrer la hoja.
- **El anuncio «3 líneas reconocidas» (A-15).** Con la compilación de las 13:07 TalkBack no lo decía: la región viva
  estaba en la ventana del traductor, detrás de la hoja. Con el arreglo `0aee5183` instalado en el moto y TalkBack
  activado, tras la foto de un papel con 3 líneas TalkBack dice «3 líneas reconocidas» después del título de la hoja
  (lo oyó David).
- **Analítica (`unityDevDebug`).** Con `adb shell setprop debug.firebase.analytics.app com.makisimi.app.dev` y
  `log.tag.FA VERBOSE`, y el consentimiento concedido por David en Ajustes, el registro `FA` de `adb logcat` (lo mismo
  que muestra DebugView) da:
  - `image_input_finished` `{image_source=camera, lines=1_5, result=text}`;
  - `image_input_finished` `{image_source=gallery, lines=0, result=no_text}`, dos veces;
  - `image_input_finished` `{image_source=gallery, lines=gt_5, result=text}`, seguido de `translation_requested`
    `{source=image, text_length=91, signs=38}`.

  Ningún parámetro lleva texto.
- **Tamaño.** Lo resolvió A-12 (más arriba, «T41: el tamaño del APK»).

### T41: las capturas claras y oscuras (S24)

Las tomó el agente en el S24 Ultra (`RFCXB0V6W0M`), con la `mockDevDebug` instalada para la suite de las 21:57, que
lleva `0aee5183`. Para las capturas se pusieron en la galería dos imágenes generadas, un cartel de tres líneas y un
degradado sin texto, y se borraron al terminar. El modo oscuro se cambió con `cmd uimode night` y se dejó en `yes`, como
estaba. Las capturas del selector de fotos no se guardaron porque muestran las fotos de David.

| | Claro | Oscuro |
|---|---|---|
| La columna con «Imagen» | [t41-claro-1-columna-s24.png](evidencia/t41-claro-1-columna-s24.png) | [t41-oscuro-1-columna-s24.png](evidencia/t41-oscuro-1-columna-s24.png) |
| La hoja de origen | [t41-claro-2-hoja-origen-s24.png](evidencia/t41-claro-2-hoja-origen-s24.png) | [t41-oscuro-2-hoja-origen-s24.png](evidencia/t41-oscuro-2-hoja-origen-s24.png) |
| La selección (3 líneas, «26 / 300») | [t41-claro-3-seleccion-s24.png](evidencia/t41-claro-3-seleccion-s24.png) | [t41-oscuro-3-seleccion-s24.png](evidencia/t41-oscuro-3-seleccion-s24.png) |
| Sin texto | [t41-claro-4-sin-texto-s24.png](evidencia/t41-claro-4-sin-texto-s24.png) | [t41-oscuro-4-sin-texto-s24.png](evidencia/t41-oscuro-4-sin-texto-s24.png) |

### T42: la verificación completa

- `./gradlew test lint detekt :app:assembleMockDevDebug :app:assembleUnityDevDebug`: `BUILD SUCCESSFUL` sobre
  `222714c5`, con `core/unity/unityLibrary` presente.
- `check_design_tokens.py`, `check_forbidden_imports.py`, `check_versions.py`, `check_remote_config.py` y
  `check_licenses.py` terminan con 0. `python -m unittest discover -s tools/tests` da `OK` (64). `audit_modules.py`
  da 31 módulos, 0 errores y 0 avisos. `audit_security.py` da 483 archivos, 0 errores y el aviso SEC004 de siempre.
  `validate.py` termina sin errores.
- Instrumentadas: en el moto g84, `:core:ocr` 15 de 15 y la app 494 de 496, con dos saltadas por su `assume` («Pasada
  en la máquina de David»). En el S24 limpio, sobre `0aee5183` y con el arreglo de prueba `d9ca5166`, la app da 499 de
  500, con 1 saltada por su `assume`
  ([../010-primer-arranque/evidencia/t23-t32-suite-s24-limpio.txt](../010-primer-arranque/evidencia/t23-t32-suite-s24-limpio.txt)).
  Los arreglos `143a3303` y `0aee5183` se probaron con sus clases en el S24 y a mano en el moto.

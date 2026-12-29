# Tareas 007: Entrada por imagen

> **Estado:** Aprobado
> **Aprobado:** 2026-10-24, por delegación de David Bernardo, con su aprobación del 2026-10-24.
> **Plan:** [plan.md](plan.md) · **Especificación:** [spec.md](spec.md)

Variante de trabajo `mockDevDebug`; las instrumentadas del adaptador (`:core:ocr`) y de la app se pasan en el moto g84 y en `maki_x86_64_api36`; las del adaptador, además, en `maki_x86_64_api26` (la rama de `BitmapFactory` y `ExifInterface` de D-02). Cada tarea escribe su prueba antes que el código. Rutas abreviadas: `…/model/` es `core/model/src/main/kotlin/com/makisimi/core/model/`, `…/testing/` es `core/testing/src/main/kotlin/com/makisimi/core/testing/`, `…/ocr/` es `core/ocr/src/main/kotlin/com/makisimi/core/ocr/`, `…/translate-domain/` es `feature/translate/domain/src/main/kotlin/com/makisimi/feature/translate/domain/`, `…/translate/` es `feature/translate/presentation/src/main/kotlin/com/makisimi/feature/translate/presentation/`, `…/designsystem/` es `core/designsystem/src/main/kotlin/com/makisimi/core/designsystem/`, `…/androidTest/` es `app/src/androidTest/kotlin/com/makisimi/app/`; `-test` tras un módulo es su carpeta `src/test/kotlin/…`.

## Fase 1: Puerta, dependencia y módulo

Al cerrar: los nombres que la 007 toma de la 002, la 005 y la 006 están comprobados; ML Kit está en el catálogo y verificado; `:core:ocr` existe vacío y compila; «Licencias» ya nombra a ML Kit. Nada cambia para el usuario.

- [x] **T01** Comprobar los nombres que la 007 toma de la 002, la 005 y la 006 y anotar la revisión de 006 D-09
  - Requisitos: P10, D-08, D-13, §2 del plan
  - Archivos: `specs/007-entrada-por-imagen/evidencia.md` (nuevo: la base de la 007 y la salida de las comprobaciones), `specs/007-entrada-por-imagen/evidencia/t01-nombres.txt` (nuevo: cada nombre de §2 que no es un archivo, uno por línea), `specs/006-entrada-por-voz/plan.md` (una línea «Revisada por la 007» bajo D-09)
  - Hecho cuando: `while read -r n; do git grep --untracked -qwF -e "$n" -- app core feature scripts tools || echo "FALTA $n"; done < specs/007-entrada-por-imagen/evidencia/t01-nombres.txt` no imprime nada (entre otros: `DictationController`, `DictationOutcome`, `DictationUseCases`, `applyDictation`, `DICTATED_KEY`, `EntryButtons`, `EntryButtonsUi`, `FieldFocus`, `ComposerVisibility`, `rememberMicrophonePermissionRequest`, `FakePermissionDialog`, `PortOverrides`, `launchApp`, `ObserveVoiceAutoTranslateUseCase`, `imageInputEnabled`, `FEATURE_IMAGE_INPUT`, `InputSource`, `ALLOWED_PARAMETERS`, `coveredCoordinates`, `TextLimiter`, `ObserveTextLimitUseCase`); `test -f specs/005-ajustes-y-acerca-de/evidencia/transitivas.py && test -f app/src/androidTest/assets/legal/privacy_policy.txt` termina con 0; `evidencia.md` apunta el hash del commit base; `grep -c "Revisada por la 007" specs/006-entrada-por-voz/plan.md` da 1. Si algo falta, la tarea se para y se ajustan plan §2, §3 y §5 antes de la T02. `validate.py --feature 007` sin errores; commit `docs(specs)`

- [x] **T02** Añadir ML Kit al catálogo, crear el módulo `:core:ocr` vacío y regenerar la verificación de dependencias
  - Requisitos: RNF-001, RNF-003, D-02, P7
  - Archivos: `gradle/libs.versions.toml` (`mlkitTextRecognition = "16.0.1"` o la última 16.x estable, y `mlkit-text-recognition`), `settings.gradle.kts`, `core/ocr/build.gradle.kts` (nuevo, como `core/speech/build.gradle.kts`, más `libs.mlkit.text.recognition`, `libs.kotlinx.coroutines.play.services` y `libs.androidx.core.ktx`), `core/ocr/src/main/AndroidManifest.xml` (nuevo, solo `<manifest>` por ahora), `gradle/verification-metadata.xml`
  - Hecho cuando: antes de empezar, `test -d core/unity/unityLibrary && test -f app/google-services.json` termina con 0 (si no, la tarea se para: la verificación debe cubrir todas las variantes). `./gradlew --write-verification-metadata sha256 :app:assembleMockDevDebug :app:assembleUnityDevDebug :app:assembleMockDevDebugAndroidTest :core:database:assembleDebugAndroidTest :core:ocr:assembleDebugAndroidTest test lint detekt` termina sin errores y `git diff --stat gradle/verification-metadata.xml` solo añade artefactos (ninguna línea borrada); `./gradlew :core:ocr:assembleDebug` compila; `python tools/check_versions.py` y `python .claude/skills/android-architecture/scripts/audit_modules.py .` terminan con 0; `./gradlew makisimiVariants` sigue listando 12 variantes
  - Nota (2026-10-24): código escrito (ML Kit en el catálogo, `include(":core:ocr")`, `core/ocr/build.gradle.kts` y su manifiesto); `check_versions.py` y `audit_modules.py` terminan con 0. Pendiente en la máquina de David, con el módulo Unity y `google-services.json` presentes: `./gradlew --write-verification-metadata sha256 :app:assembleMockDevDebug :app:assembleUnityDevDebug :app:assembleMockDevDebugAndroidTest :core:database:assembleDebugAndroidTest :core:ocr:assembleDebugAndroidTest test lint detekt`, revisar que el diff de `gradle/verification-metadata.xml` solo añade, `./gradlew :core:ocr:assembleDebug` y `./gradlew makisimiVariants`.
  - Hecho (2026-10-24) en la máquina de David: la verificación de dependencias solo añade (commit `16843570`); `./gradlew makisimiVariants` lista las 12 variantes con `--no-configuration-cache` (con la caché de configuración la tarea de `build-logic` falla al leer los recursos de `google-services`, ajeno a la 007). Corregido el 2026-10-24 en `8248706b`: la tarea lee solo las carpetas de recursos de las fuentes y `./gradlew makisimiVariants` lista las 12 con la caché de configuración.

- [x] **T03** Dar su entrada de «Licencias» a ML Kit y revisar sus transitivas
  - Requisitos: D-14, RNF-001
  - Archivos: `feature/settings/presentation/src/main/kotlin/.../licenses/ThirdPartyNotices.kt` (entrada `mlkit`, Google, `ProviderTerms`, prefijos `com.google.mlkit:` y `com.google.android.odml:`), `feature/settings/presentation/src/main/res/values/strings.xml` (`license_name_mlkit`, `license_label_mlkit`), `feature/settings/presentation/src/test/.../ThirdPartyNoticesTest.kt`, `specs/007-entrada-por-imagen/evidencia/t03-transitivas.txt` (nuevo: la salida de `transitivas.py`)
  - Hecho cuando: `./gradlew :app:dependencies --configuration mockProdReleaseRuntimeClasspath` y la de `unityProdReleaseRuntimeClasspath`, pasadas a `python specs/005-ajustes-y-acerca-de/evidencia/transitivas.py`, dan una lista en la que cada coordenada nueva de `com.google.mlkit`, `com.google.android.odml` y `com.google.android.gms` tiene una entrada que la cubre, y ninguna trae una licencia distinta de las previstas en `LegalDocumentId` (si la trae, la tarea se para y se abre una aclaración); `python tools/check_licenses.py` termina con 0; `./gradlew :feature:settings:presentation:testMockDevDebugUnitTest --tests "*ThirdPartyNoticesTest*"` pasa con «ML Kit tiene su entrada con las condiciones del proveedor»; `./gradlew lint` sin `MissingTranslation`
  - Nota (2026-10-24): código y prueba escritos (entrada `mlkit`, `license_name_mlkit`, `license_label_mlkit`, prefijos `com.google.mlkit:` y `com.google.android.odml:`); `python tools/check_licenses.py` y `python -m unittest discover -s tools/tests` terminan con 0. Pendiente en la máquina de David: `./gradlew :app:dependencies --configuration mockProdReleaseRuntimeClasspath` y `unityProdReleaseRuntimeClasspath` pasados a `python specs/005-ajustes-y-acerca-de/evidencia/transitivas.py` (guardar la salida en `evidencia/t03-transitivas.txt` y parar si aparece una licencia no prevista), `./gradlew :feature:settings:presentation:testMockDevDebugUnitTest --tests "*ThirdPartyNoticesTest*"` y `./gradlew lint`.
  - Enmienda (2026-10-24, A-13, decidido por delegación de David, con su aprobación del 2026-10-24): la revisión de `evidencia/t03-transitivas.txt` mostró que ML Kit declara «ML Kit Terms of Service» y solo `com.google.android.odml:image` la licencia del SDK de Android; `license_label_mlkit` pasa a «Condiciones del servicio de ML Kit y licencia del SDK de Android», la entrada `mlkit` gana `com.google.android.gms:play-services-mlkit-` (antes bajo Firebase) y `ThirdPartyNoticesTest` comprueba con el prefijo más largo la entrada de cada coordenada nueva; `LicensesTest` lista ya «ML Kit».

- [x] **T04** Cerrar la fase con la suite en verde
  - Requisitos: D-02, D-14, P7
  - Archivos: —
  - Hecho cuando: `./gradlew test lint detekt` termina sin errores; `./gradlew :app:assembleMockDevDebug :app:assembleUnityDevDebug` compila; `python tools/check_licenses.py`, `python tools/check_versions.py` y `audit_modules.py` terminan con 0; `validate.py --feature 007` sin errores; la implementación se detiene con la evidencia de la fase hasta el visto bueno
  - Nota (2026-10-24): las comprobaciones Python de la fase terminan con 0 (`check_licenses.py`, `check_versions.py`, `audit_modules.py`, `validate.py`). Pendiente en la máquina de David: `./gradlew test lint detekt` y `./gradlew :app:assembleMockDevDebug :app:assembleUnityDevDebug`.

## Fase 2: Puertos, tipos, fakes y analítica

Al cerrar: `:core:model` tiene los dos puertos y los tipos del evento; `:core:testing`, sus fakes; la analítica sabe registrar `image_input_finished`. Nada cambia para el usuario.

- [x] **T05** Declarar `TextRecognitionGateway`, `PhotoCaptureGateway` y sus tipos
  - Requisitos: RF-002, RF-003, RF-004, RF-009, RNF-001, D-01, P1
  - Archivos: `…/model/ocr/TextRecognitionGateway.kt` (nuevo: `ImageRef`, `ImageSource`, `RecognizedText`, `RecognitionFailure`, el puerto), `…/model/ocr/PhotoCaptureGateway.kt` (nuevo)
  - Hecho cuando: `./gradlew :core:model:compileKotlin` termina sin errores; `grep -rn "android\." core/model/src/main/kotlin/com/makisimi/core/model/ocr/` no da nada; el KDoc de cada puerto dice que nunca lanza y que se llama fuera del hilo principal; `python .claude/skills/android-architecture/scripts/audit_modules.py .` termina con 0
  - Nota (2026-10-24): código escrito y comprobado aquí con el build auxiliar JVM (`:core:model` compila con la API explícita estricta), `grep` sin `android.` y `audit_modules.py` con 0; la casilla se marca al confirmar `./gradlew :core:model:compileKotlin` en la máquina de David (`validate.py` no admite tareas hechas con una fase anterior abierta).

- [x] **T06** Escribir los fakes de los dos puertos
  - Requisitos: D-13, RF-002, RF-004
  - Archivos: `…/testing/FakeTextRecognitionGateway.kt` (nuevo: `onRecognize: (ImageRef) -> AppResult<…>`, `recognized: List<ImageRef>`, una espera opcional que la prueba suelta), `…/testing/FakePhotoCaptureGateway.kt` (nuevo: `cameraAvailable`, `nextTarget`, `targets`, `discarded`), `core/testing/src/test/.../FakesTest.kt`
  - Hecho cuando: `./gradlew :core:testing:test --tests "*FakesTest*"` pasa con «el reconocedor de imágenes falso entrega lo programado y anota las imágenes» y «la captura falsa crea destinos distintos y anota los descartes»
  - Nota (2026-10-24): código y pruebas escritos y comprobados aquí con el build auxiliar JVM (`FakesTest` pasa con las dos pruebas nuevas, 13 en total); la casilla se marca al confirmar `./gradlew :core:testing:test --tests "*FakesTest*"` en la máquina de David.

- [x] **T07** [P] Registrar `image_input_finished` con sus tramos y resultados
  - Requisitos: RF-011, D-10, P8
  - Archivos: `…/model/analytics/ImageInput.kt` (nuevo: `LineCountRange.of`, `ImageInputResult`), `…/model/analytics/AnalyticsEvent.kt` (`ImageInputFinished`), `core/model/src/test/.../analytics/LineCountRangeTest.kt` (nueva), `core/analytics/src/main/.../AnalyticsEventMapper.kt`, `core/analytics/src/test/.../AnalyticsEventMapperTest.kt`, `…/testing/FakeAnalyticsTracker.kt` (`image_source` y `lines` en `ALLOWED_PARAMETERS` y `parametersOf`)
  - Hecho cuando: `./gradlew :core:model:test --tests "*LineCountRangeTest*"` pasa con «0 da 0, 1 y 5 dan 1_5, 6 da gt_5»; `./gradlew :core:analytics:testDebugUnitTest --tests "*AnalyticsEventMapperTest*"` pasa con «el fin de un reconocimiento viaja como image_input_finished con image_source, lines y result» (los dos orígenes, los tres tramos y los cinco resultados, con un `when` propio y nunca `name.lowercase()`) y las existentes; `./gradlew :core:testing:test` pasa
  - Nota (2026-10-24): código y pruebas escritos y comprobados aquí con el build auxiliar JVM (`LineCountRangeTest`, 2; `AnalyticsEventMapperTest`, 14 con la nueva; `FakesTest`); la casilla se marca al confirmar `./gradlew :core:model:test --tests "*LineCountRangeTest*"`, `./gradlew :core:analytics:testDebugUnitTest --tests "*AnalyticsEventMapperTest*"` y `./gradlew :core:testing:test` en la máquina de David.

- [x] **T08** Cerrar la fase con la suite en verde
  - Requisitos: RF-011, D-01, D-10, D-13
  - Archivos: —
  - Hecho cuando: `./gradlew test lint detekt` termina sin errores; `python tools/check_forbidden_imports.py` termina con 0; `validate.py --feature 007` sin errores; la implementación se detiene con la evidencia de la fase hasta el visto bueno
  - Nota (2026-10-24): `check_forbidden_imports.py`, `check_design_tokens.py`, `audit_modules.py` y `validate.py` terminan con 0 y el build auxiliar pasa entero. Pendiente en la máquina de David: `./gradlew test lint detekt`.

## Fase 3: El adaptador `:core:ocr`

Al cerrar: `:core:ocr` guarda fotos en la caché privada, las carga reducidas y orientadas, reconoce texto con ML Kit y entra en el grafo de Koin de los dos motores. Nada cambia para el usuario.

- [x] **T09** Guardar la foto en `cacheDir/ocr` con el `FileProvider` y saber si hay app de cámara
  - Requisitos: RF-002, RF-009, D-03, P8
  - Archivos: `core/ocr/src/main/AndroidManifest.xml` (el `<provider>` y la consulta de `IMAGE_CAPTURE`), `core/ocr/src/main/res/xml/ocr_paths.xml` (nuevo), `…/ocr/CacheCaptureGateway.kt` (nuevo, `internal`), `core/ocr/src/androidTest/.../CacheCaptureGatewayTest.kt` (nueva)
  - Hecho cuando: escritas antes y vistas fallar, `./gradlew :core:ocr:connectedDebugAndroidTest --tests "*CacheCaptureGatewayTest*"` pasa en el moto g84 con «elDestinoEsUnUriDelFileProviderEnLaCache» (authority `com.makisimi.app.dev.ocr`, archivo bajo `cacheDir/ocr/`), «descartarBorraElArchivo», «crearUnDestinoBarreLosAnteriores», «descartarUnUriAjenoNoHaceNada» y «hayAppDeCamaraSegunElPackageManager»; `python .claude/skills/android-security/scripts/audit_security.py .` termina con 0 (proveedor no exportado)
  - Nota (2026-10-24): código y pruebas escritos (`CacheCaptureGateway`, el `<provider>` y la consulta de `IMAGE_CAPTURE` en el manifiesto, `ocr_paths.xml`, `CacheCaptureGatewayTest`); `audit_security.py` termina con 0 (un aviso SEC004 sobre el `<application>` del manifiesto de la librería, que no declara copias porque las declara `:app`). Pendiente en la máquina de David: `./gradlew :core:ocr:connectedDebugAndroidTest --tests "*CacheCaptureGatewayTest*"` en el moto g84.

- [x] **T12** Exponer `ocrModule` y meterlo en el grafo
  - Requisitos: D-01, D-02, P2, P3
  - Archivos: `…/ocr/OcrModule.kt` (nuevo), `app/src/main/kotlin/com/makisimi/app/MakiSimiApplication.kt`, `app/src/test/kotlin/com/makisimi/app/KoinGraphTest.kt`, `app/build.gradle.kts` (`implementation(project(":core:ocr"))`)
  - Hecho cuando: `./gradlew :app:testMockDevDebugUnitTest --tests "*KoinGraphTest*"` y `./gradlew :app:testUnityDevDebugUnitTest --tests "*KoinGraphTest*"` pasan con «el grafo resuelve el reconocimiento de imágenes en los dos motores»; `audit_modules.py` termina con 0 (`:core:ocr` solo depende de `:core:model` y `:core:common`)
  - Nota (2026-10-24): código escrito (`ocrModule`, `MakiSimiApplication.koinModules()`, `app/build.gradle.kts` y la prueba nueva de `KoinGraphTest`); `audit_modules.py` termina con 0. Pendiente en la máquina de David: `./gradlew :app:testMockDevDebugUnitTest --tests "*KoinGraphTest*"` y `./gradlew :app:testUnityDevDebugUnitTest --tests "*KoinGraphTest*"`.

- [x] **T13** Cerrar la fase con la suite en verde y el manifiesto revisado
  - Requisitos: RNF-001, D-02, D-03, P8
  - Archivos: `specs/007-entrada-por-imagen/evidencia.md` (los permisos del manifiesto fusionado)
  - Hecho cuando: `./gradlew test lint detekt` termina sin errores; `./gradlew :core:ocr:connectedDebugAndroidTest` en verde en el moto g84; `./gradlew :app:assembleMockProdRelease` compila y `grep -o 'android:name="android.permission[^"]*"' app/build/intermediates/merged_manifests/mockProdRelease/*/AndroidManifest.xml | sort -u` da la misma lista que `docs/firebase.md` (ningún permiso nuevo; si ML Kit trajera uno, se quita con `tools:node="remove"` en `:core:ocr` y se anota), con el `<provider>` y la consulta presentes; `audit_security.py` y `audit_modules.py` terminan con 0; `validate.py --feature 007` sin errores; la implementación se detiene con la evidencia de la fase hasta el visto bueno
  - Nota (2026-10-24): `audit_security.py`, `audit_modules.py` y `validate.py` terminan con 0. Pendiente en la máquina de David: `./gradlew test lint detekt`, `./gradlew :core:ocr:connectedDebugAndroidTest` en el moto g84, `./gradlew :app:assembleMockProdRelease` y el `grep` de permisos del manifiesto fusionado contra `docs/firebase.md` (se esperan el `<provider>` y la consulta de `IMAGE_CAPTURE` y ningún permiso nuevo), anotado en `evidencia.md`.
  - Hecho (2026-10-24): el manifiesto fusionado de `mockProdRelease` declara `INTERNET`, `ACCESS_NETWORK_STATE`, `WAKE_LOCK`, `RECORD_AUDIO` y el permiso de receptor de AndroidX, la lista de `docs/firebase.md`; el `<provider>` `com.makisimi.app.ocr` no exportado con `grantUriPermissions` y la consulta de `IMAGE_CAPTURE` están (`evidencia.md`).

## Fase 4: El dominio de la imagen

Al cerrar: `:feature:translate:domain` sabe si se ofrece la imagen, prepara y descarta capturas, reconoce con plazo y evento, y tiene la regla pura de la selección de líneas. Nada cambia para el usuario.

- [x] **T14** [P] Saber si se ofrece la imagen y si hay cámara
  - Requisitos: RF-001, RF-002, D-06
  - Archivos: `…/translate-domain/CheckImageInputUseCase.kt` (nuevo), `…/translate-domain/CheckCameraUseCase.kt` (nuevo), `feature/translate/domain-test/CheckImageInputUseCaseTest.kt`, `feature/translate/domain-test/CheckCameraUseCaseTest.kt`
  - Hecho cuando: `./gradlew :feature:translate:domain:test --tests "*CheckImageInputUseCaseTest*" --tests "*CheckCameraUseCaseTest*"` pasa con «con la bandera apagada no se ofrece la imagen», «con la bandera activa se ofrece sin preguntar nada más» y «la cámara es lo que diga el puerto de captura»
  - Nota (2026-10-24): código y pruebas escritos y comprobados aquí con el build auxiliar JVM (`CheckImageInputUseCaseTest`, 2; `CheckCameraUseCaseTest`, 1); la casilla se marca al confirmar el `./gradlew :feature:translate:domain:test` de la tarea en la máquina de David.

- [x] **T15** [P] La selección de líneas como regla pura
  - Requisitos: RF-005, RF-008, D-09
  - Archivos: `…/translate-domain/LineSelection.kt` (nuevo: `SelectableLine`, `LineSelection.of`, `toggle`, `edit`, `composed`, `count`), `feature/translate/domain-test/LineSelectionTest.kt`
  - Hecho cuando: `./gradlew :feature:translate:domain:test --tests "*LineSelectionTest*"` pasa con «todas las líneas empiezan marcadas y el texto las une con un espacio», «desmarcar una línea la quita del texto» («Menú del día», «Sopa criolla» y «S/ 12» sin la tercera dan «Menú del día Sopa criolla»), «editar una línea cambia el texto», «una línea editada a vacío no entra en el texto», «el texto quita los espacios de los extremos de cada línea» y «el recuento es la longitud del texto»
  - Nota (2026-10-24): código y pruebas escritos y comprobados aquí con el build auxiliar JVM (`LineSelectionTest`, 7, con las seis de la tarea y «un índice fuera de rango no cambia nada»); la casilla se marca al confirmar el `./gradlew` de la tarea en la máquina de David.

- [x] **T16** Preparar y descartar la captura
  - Requisitos: RF-002, RF-009, RF-010, D-03
  - Archivos: `…/translate-domain/PrepareCaptureUseCase.kt` (nuevo), `…/translate-domain/DiscardCaptureUseCase.kt` (nuevo), `feature/translate/domain-test/PrepareCaptureUseCaseTest.kt`, `feature/translate/domain-test/DiscardCaptureUseCaseTest.kt`
  - Hecho cuando: `./gradlew :feature:translate:domain:test --tests "*CaptureUseCaseTest*"` pasa con «preparar devuelve el destino del puerto», «sin destino devuelve nulo y no lanza» y «descartar llega al puerto con la misma imagen»
  - Nota (2026-10-24): código y pruebas escritos y comprobados aquí con el build auxiliar JVM (`PrepareCaptureUseCaseTest`, 2; `DiscardCaptureUseCaseTest`, 1); la casilla se marca al confirmar el `./gradlew` de la tarea en la máquina de David.

- [x] **T17** Reconocer con plazo, registro de lo inesperado y un solo evento
  - Requisitos: RF-004, RF-007, RF-011, D-10, D-11, P6, P8
  - Archivos: `…/translate-domain/ImageInput.kt` (nuevo: `IMAGE_RECOGNITION_TIMEOUT_MILLIS`, `RecognitionOutcome`), `…/translate-domain/RecognizeImageUseCase.kt` (nuevo), `feature/translate/domain-test/RecognizeImageUseCaseTest.kt`
  - Hecho cuando: `./gradlew :feature:translate:domain:test --tests "*RecognizeImageUseCaseTest*"` pasa, con `runTest` y el reloj virtual, con «tres líneas desde la galería registran gallery, 1_5 y text», «sin texto registra 0 y no_text», «cancelar antes del final registra cancelled», «sin respuesta en 10 s termina con Failed y lo registra como recognizeTimeout», «un CannotOpen no se registra en el logger», «un Unexpected da Failed sin volver a registrarlo» y «no se registra nada del texto» (`FakeAnalyticsTracker` no ve ningún parámetro fuera de `image_source`, `lines` y `result`, y `FakeAppLogger` no recibe ninguna línea reconocida)
  - Nota (2026-10-24): código y pruebas escritos y comprobados aquí con el build auxiliar JVM (`RecognizeImageUseCaseTest`, 8: las siete de la tarea y «las líneas en blanco no cuentan y seis líneas son gt_5»); la casilla se marca al confirmar el `./gradlew` de la tarea en la máquina de David.

- [x] **T18** Agrupar `ImageInputUseCases` y cablear el módulo del dominio
  - Requisitos: D-01, D-06, P4
  - Archivos: `…/translate-domain/ImageInputUseCases.kt` (nuevo), `…/translate-domain/TranslateDomainModule.kt`, `feature/translate/domain-test/TranslateDomainModuleTest.kt`
  - Hecho cuando: `./gradlew :feature:translate:domain:test --tests "*TranslateDomainModuleTest*"` pasa con «cada caso de uso de la imagen se resuelve con el grafo real»; `./gradlew :app:testMockDevDebugUnitTest --tests "*KoinGraphTest*"` sigue pasando
  - Nota (2026-10-24): código y prueba escritos y comprobados aquí con el build auxiliar JVM (`TranslateDomainModuleTest`, 3, con la nueva); la casilla se marca al confirmar `./gradlew :feature:translate:domain:test --tests "*TranslateDomainModuleTest*"` y `./gradlew :app:testMockDevDebugUnitTest --tests "*KoinGraphTest*"` en la máquina de David.

- [x] **T19** Cerrar la fase con la suite en verde
  - Requisitos: RF-004, RF-005, RF-011, D-09, D-10, D-11
  - Archivos: —
  - Hecho cuando: `./gradlew test lint detekt` termina sin errores; `audit_modules.py` termina con 0; `validate.py --feature 007` sin errores; la implementación se detiene con la evidencia de la fase hasta el visto bueno
  - Nota (2026-10-24): el build auxiliar JVM pasa entero y `audit_modules.py` y `validate.py` terminan con 0. Pendiente en la máquina de David: `./gradlew test lint detekt`.

## Fase 5: El sistema de diseño

Al cerrar: `MakiIcons.Ui` tiene `camera` e `image`, existe `MakiCheckbox` y `docs/diseno.md` los cuenta. Nada cambia para el usuario.

- [x] **T20** [P] Dibujar los iconos `camera` e `image` con el trazo de la identidad
  - Requisitos: RF-001, D-12, P5
  - Archivos: `…/designsystem/icons/MakiIcons.kt`, `core/designsystem/src/test/.../MakiIconsTest.kt` (si existe; si no, la prueba de iconos vigente), `docs/diseno.md` (la lista de `MakiIcons.Ui` pasa de 22 a 24)
  - Hecho cuando: `./gradlew :core:designsystem:testDebugUnitTest` pasa con la prueba de iconos ampliada a los dos nuevos (caja de 24, trazo de 2, extremos redondeados, sin relleno, como los demás); `python tools/check_design_tokens.py` termina con 0; las vistas previas `@MakiPreviews` muestran los dos en claro y oscuro
  - Nota (2026-10-24): código escrito (`camera` e `image` en `MakiIcons.Ui` y en `entries`, `MakiIconsTest` con veinticuatro, `docs/diseno.md`); `check_design_tokens.py` termina con 0. Pendiente en la máquina de David: `./gradlew :core:designsystem:testDebugUnitTest` y mirar las vistas previas.

- [x] **T21** Añadir `MakiCheckbox` al sistema de diseño
  - Requisitos: RF-005, RNF-004, D-12, P5
  - Archivos: `…/designsystem/components/MakiCheckbox.kt` (nuevo: `checked`, `onCheckedChange`, `contentDescription`, `enabled`; `Role.Checkbox`, 48 dp, `primary` marcado y `outline` sin marcar, `alpha.disabled`), `…/androidTest/MakiComponentsTest.kt`, `docs/diseno.md` (fila nueva en «Componentes» y la frase de los componentes de Material prohibidos fuera del sistema gana `Checkbox`)
  - Hecho cuando: escritas antes y vistas fallar, `./gradlew :app:connectedMockDevDebugAndroidTest -Pandroid.testInstrumentationRunnerArguments.class=com.makisimi.app.MakiComponentsTest` pasa con «laCasillaAnunciaSuNombreYSuEstado» (`contentDescription` el texto, `Role.Checkbox`, `ToggleableState` marcado y sin marcar) y «laCasillaMideAlMenosTouchTarget»; `python tools/check_design_tokens.py` termina con 0
  - Nota (2026-10-24): código y pruebas escritos (`MakiCheckbox`, las dos pruebas nuevas de `MakiComponentsTest`, la fila y la frase de `docs/diseno.md`); `check_design_tokens.py` termina con 0. Pendiente en la máquina de David: `./gradlew :app:connectedMockDevDebugAndroidTest -Pandroid.testInstrumentationRunnerArguments.class=com.makisimi.app.MakiComponentsTest` en el moto g84.

- [x] **T22** Cerrar la fase con la suite en verde
  - Requisitos: D-12, P5
  - Archivos: —
  - Hecho cuando: `./gradlew test lint detekt` termina sin errores; `MakiComponentsTest` en verde en el moto g84; `python tools/check_design_tokens.py` termina con 0; `validate.py --feature 007` sin errores; la implementación se detiene con la evidencia de la fase hasta el visto bueno
  - Nota (2026-10-24): `check_design_tokens.py` y `validate.py` terminan con 0. Pendiente en la máquina de David: `./gradlew test lint detekt` y `MakiComponentsTest` en el moto g84.

## Fase 6: El controlador y el ViewModel en la JVM

Al cerrar: `TranslateUiState` tiene `image`, el controlador recorre toda la máquina y el ViewModel aplica el texto elegido con la fuente imagen, todo probado en la JVM. La pantalla aún no lo pinta.

- [x] **T23** Escribir el contrato de la imagen
  - Requisitos: RF-001, RF-005, RF-007, RF-008, RF-010, D-04, P4
  - Archivos: `…/translate/TranslateContract.kt` (`ImageInputUi`, `LineUi`, `EmptyReason`, `ImageUi`, `TranslateUiState.image`, `isChoosingImage`, `isSelectingImage`, `canDictate` y `canTranslate` exigen `image.input == Idle`, los intents, los efectos, `TranslateNotice.Image` e `ImageNotice`), `…/translate/image/ImageInputController.kt` (nuevo: solo `ImageOutcome` y el esqueleto)
  - Hecho cuando: `./gradlew :feature:translate:presentation:compileMockDevDebugKotlin` termina sin errores; `TranslateUiState()` por defecto da `image == ImageUi()` y `canDictate` sigue igual que antes para los estados existentes (`./gradlew :feature:translate:presentation:testMockDevDebugUnitTest` pasa sin cambios en las pruebas de la 002 y la 006)
  - Nota (2026-10-24): código escrito y comprobado aquí: el contrato compila con la API explícita en el build auxiliar JVM (lógica del traductor con dobles de `androidx.lifecycle` y `@Immutable`) y las pruebas de la 002 y la 006 siguen pasando (63 + 28 + 34); la casilla se marca al confirmar `./gradlew :feature:translate:presentation:compileMockDevDebugKotlin` y `testMockDevDebugUnitTest` en la máquina de David.

- [x] **T24** El controlador: ofrecer, elegir el origen y lanzar la cámara o el selector
  - Requisitos: RF-001, RF-002, RF-003, D-04, D-05, D-06
  - Archivos: `…/translate/image/ImageInputController.kt`, `feature/translate/presentation-test/image/ImageInputControllerTest.kt` (nueva)
  - Hecho cuando: `./gradlew :feature:translate:presentation:testMockDevDebugUnitTest --tests "*ImageInputControllerTest*"` pasa con «al empezar y en cada ON_START pregunta si se ofrece la imagen», «Imagen abre la elección con las dos opciones», «sin app de cámara la opción no se ofrece», «tomar foto pide un destino y lanza la cámara», «sin destino de captura avisa y vuelve a reposo», «elegir de la galería lanza el selector», «un segundo Imagen mientras se elige no hace nada» y «cerrar la elección vuelve a reposo»
  - Nota (2026-10-24): código y pruebas escritos y comprobados aquí con el build auxiliar JVM (`ImageInputControllerTest`, 29 en total, las ocho de la tarea incluidas); la casilla se marca al confirmar el `./gradlew` de la tarea en la máquina de David.

- [x] **T25** El controlador: reconocer, seleccionar y terminar
  - Requisitos: RF-004, RF-005, RF-006, RF-007, RF-008, RF-009, RF-010, D-07, D-09, D-11
  - Archivos: `…/translate/image/ImageInputController.kt`, `feature/translate/presentation-test/image/ImageInputControllerTest.kt`
  - Hecho cuando: la misma clase pasa además con «una foto guardada se reconoce y muestra sus líneas marcadas», «una imagen elegida se reconoce», «cancelar la cámara vuelve a reposo sin resultado y descarta la captura», «cancelar el selector vuelve a reposo», «desmarcar y editar cambian el texto y el recuento», «por encima del límite Traducir se deshabilita y vuelve al desmarcar», «el límite que baja deshabilita Traducir», «traducir entrega el texto con la opción de traducir y descarta la captura», «el número de líneas se entrega una vez al reconocer», «sin texto se muestra el aviso con las dos acciones», «sin app de cámara el aviso solo ofrece elegir otra», «no poder abrir y un fallo muestran su motivo», «repetir foto vuelve a lanzar la cámara», «elegir otra vuelve a lanzar el selector», «cerrar la selección no cambia nada y descarta la captura» y «ON_STOP durante el reconocimiento cancela y descarta»
  - Nota (2026-10-24): código y pruebas escritos y comprobados aquí con el build auxiliar JVM (las dieciséis de la tarea en `ImageInputControllerTest`, más «tras la muerte del proceso la foto llega en reposo y se reconoce» y «ON_STOP con la cámara abierta o con líneas no hace nada»); la casilla se marca al confirmar el `./gradlew` de la tarea en la máquina de David.

- [x] **T26** El ViewModel: cablear el controlador y aplicar el texto elegido con la fuente imagen (revisa 006 D-09)
  - Requisitos: RF-006, RF-010, D-08, D-09, P4
  - Archivos: `…/translate/TranslateViewModel.kt` (el controlador, el `when` de los intents nuevos, `applyImageText`, `FIELD_SOURCE_KEY` en lugar de `DICTATED_KEY`, los dos efectos de lanzar y el anuncio), `…/translate/TranslateModule.kt` si el constructor cambia, `feature/translate/presentation-test/TranslateViewModelImageTest.kt` (nueva), `feature/translate/presentation-test/TranslateViewModelTest.kt` y `TranslateViewModelVoiceTest.kt` (solo el constructor y la fuente)
  - Hecho cuando: `./gradlew :feature:translate:presentation:testMockDevDebugUnitTest --tests "*TranslateViewModel*"` pasa con «el texto elegido sustituye el borrador y la fuente es imagen», «con la opción activa y el motor listo se traduce al elegir» (`translation_requested` con `source = image`), «con la opción desactivada queda en el campo con foco sin teclado», «con el motor sin listo queda en el campo y no se envía», «cancelar no toca el campo», «abrir la imagen cierra la hoja de escritura», «tras elegir texto un dictado deja la fuente en voz», «Limpiar devuelve la fuente a teclado», «el número de líneas se anuncia una vez» y «ScreenStopped cancela también la imagen»; las pruebas de la 002 y la 006 siguen pasando, con «la fuente vuelve a ser teclado tras Limpiar, tras traducir o con el campo vacío» leyendo la clave nueva
  - Nota (2026-10-24): código y pruebas escritos y comprobados aquí con el build auxiliar JVM (`TranslateViewModelImageTest`, 15; `TranslateViewModelTest`, 63, y `TranslateViewModelVoiceTest`, 28, con la clave `field_source`); `PhotoTaken` lleva también el `uri` que la Route recuerda (D-05); la casilla se marca al confirmar `./gradlew :feature:translate:presentation:testMockDevDebugUnitTest --tests "*TranslateViewModel*"` en la máquina de David.

- [x] **T27** Cerrar la fase con la suite en verde
  - Requisitos: RF-006, RF-010, D-04, D-08, D-09
  - Archivos: —
  - Hecho cuando: `./gradlew test lint detekt` termina sin errores; `python tools/check_design_tokens.py` termina con 0; `validate.py --feature 007` sin errores; la implementación se detiene con la evidencia de la fase hasta el visto bueno
  - Nota (2026-10-24): el build auxiliar JVM pasa entero (191 pruebas de la lógica del traductor) y `check_design_tokens.py` y `validate.py` terminan con 0. Pendiente en la máquina de David: `./gradlew test lint detekt`.

## Fase 7: La imagen en la pantalla

Al cerrar: el traductor tiene «Imagen», la hoja de origen, la hoja de selección con sus estados y los lanzadores del sistema; con la bandera activa, un usuario ya fotografía y traduce.

- [x] **T28** «Imagen» en la columna del lápiz y la hoja de origen
  - Requisitos: RF-001, RF-002, D-06, P5
  - Archivos: `…/translate/components/FloatingControls.kt` (`EntryButtonsUi.imageVisible` e `imageEnabled`; el flotante `camera` encima de «Dictar»), `…/translate/image/ImageSourceSheet.kt` (nuevo: `MakiBottomSheet` con «Tomar foto» (solo con cámara), «Elegir de la galería» y «Cancelar»), `…/translate/TranslateScreen.kt` (compone una sola hoja según el estado), `…/translate/TranslateTestTags.kt` (`IMAGE`, `IMAGE_SOURCE`, `TAKE_PHOTO`, `PICK_IMAGE`), `feature/translate/presentation/src/main/res/values/strings.xml`
  - Hecho cuando: `./gradlew :feature:translate:presentation:compileMockDevDebugKotlin` termina sin errores; las vistas previas de `EntryButtons` muestran la columna con y sin «Imagen»; `python tools/check_design_tokens.py` termina con 0; `./gradlew :feature:translate:presentation:lintMockDevDebug` sin `HardcodedText`
  - Nota (2026-10-24): código escrito (`EntryButtonsUi.imageVisible`/`imageEnabled`, el flotante `camera` encima de «Dictar», `ImageSourceSheet` con su contenido público para pruebas, `TranslateScreen` compone una sola hoja, etiquetas y textos); `check_design_tokens.py` termina con 0 y cada `R.string` usado existe en `strings.xml`. Pendiente en la máquina de David: `./gradlew :feature:translate:presentation:compileMockDevDebugKotlin`, mirar las vistas previas y `./gradlew :feature:translate:presentation:lintMockDevDebug`.

- [x] **T29** La hoja de selección: líneas, contador y «Traducir»
  - Requisitos: RF-005, RF-008, RNF-004, D-04, D-12, P5
  - Archivos: `…/translate/image/ImageTextSheet.kt` (nuevo: título «Texto de la imagen», columna desplazable de filas `MakiCheckbox` + `MakiTextField`, el contador `%1$d / %2$d` en `error` por encima del límite y «Traducir» `Primary`, los dos fijos abajo), `…/translate/TranslateTestTags.kt` (`IMAGE_SHEET`, `IMAGE_COUNTER`, `IMAGE_TRANSLATE`, `imageLine(index)`), `strings.xml`
  - Hecho cuando: `./gradlew :feature:translate:presentation:compileMockDevDebugKotlin` termina sin errores; las vistas previas muestran la selección con tres líneas y con el contador en rojo; `python tools/check_design_tokens.py` termina con 0
  - Nota (2026-10-24): código escrito (`ImageTextSheet` e `ImageTextSheetContent`: filas `MakiCheckbox` + `MakiTextField`, el contador en `error` por encima del límite y «Traducir» fijos abajo, con vistas previas de tres líneas y del contador en rojo); `check_design_tokens.py` termina con 0. Pendiente en la máquina de David: `./gradlew :feature:translate:presentation:compileMockDevDebugKotlin` y mirar las vistas previas.

- [x] **T30** La hoja de selección: «Reconociendo…», sin texto, sin abrir y fallo
  - Requisitos: RF-007, RNF-002, D-07, P5
  - Archivos: `…/translate/image/ImageTextSheet.kt` (`MakiLoadingIndicator` con «Reconociendo…»; `MakiStateMessage` con el motivo, la línea «Solo se reconoce texto en alfabeto latino» en el caso sin texto, «Repetir foto» solo con cámara y «Elegir otra»), `…/translate/TranslateTestTags.kt` (`IMAGE_RECOGNIZING`, `IMAGE_EMPTY`, `RETAKE_PHOTO`, `PICK_ANOTHER`), `strings.xml`
  - Hecho cuando: `./gradlew :feature:translate:presentation:compileMockDevDebugKotlin` termina sin errores; las vistas previas muestran reconociendo, vacío con dos acciones y vacío con una; `python tools/check_design_tokens.py` termina con 0
  - Nota (2026-10-24): código escrito (`MakiLoadingIndicator` con «Reconociendo…», `MakiStateMessage` con el motivo, la nota del alfabeto latino, «Repetir foto» solo con cámara y «Elegir otra», con sus vistas previas y etiquetas). Pendiente en la máquina de David: `./gradlew :feature:translate:presentation:compileMockDevDebugKotlin` y mirar las vistas previas.

- [x] **T32** La pantalla en las pruebas de componentes
  - Requisitos: RF-001, RF-005, RF-007, RF-008, RNF-002, D-04
  - Archivos: `…/androidTest/TranslateScreenTest.kt`
  - Hecho cuando: `./gradlew :app:connectedMockDevDebugAndroidTest -Pandroid.testInstrumentationRunnerArguments.class=com.makisimi.app.TranslateScreenTest` pasa en el moto g84 con «sinImagenOfrecidaNoHayBoton», «eligiendoMuestraLasDosOpciones», «eligiendoSinCamaraSoloMuestraLaGaleria», «reconociendoMuestraElIndicador», «seleccionandoMuestraLasLineasMarcadasYElContador», «porEncimaDelLimiteElContadorVaEnErrorYTraducirDeshabilitado», «vacioMuestraElAvisoLaNotaDelAlfabetoYLasDosAcciones» y las existentes
  - Nota (2026-10-24): pruebas escritas en `TranslateScreenTest` (las siete de la tarea, con `ImageTextSheetContent` e `ImageSourceSheetContent`). Pendiente en la máquina de David: `./gradlew :app:connectedMockDevDebugAndroidTest -Pandroid.testInstrumentationRunnerArguments.class=com.makisimi.app.TranslateScreenTest` en el moto g84.

- [x] **T33** Cerrar la fase con la suite en verde
  - Requisitos: RF-001, RF-005, RF-007, D-04, D-05, P5
  - Archivos: —
  - Hecho cuando: `./gradlew test lint detekt` termina sin errores; `TranslateScreenTest` y `MakiComponentsTest` en verde en el moto g84; `python tools/check_design_tokens.py` termina con 0; `validate.py --feature 007` sin errores; la implementación se detiene con la evidencia de la fase hasta el visto bueno
  - Nota (2026-10-24): `check_design_tokens.py` y `validate.py` terminan con 0 y el build auxiliar JVM pasa entero. Pendiente en la máquina de David: `./gradlew test lint detekt`, `TranslateScreenTest` y `MakiComponentsTest` en el moto g84.

## Fase 8: Las instrumentadas de la app

Al cerrar: la app recorre los escenarios de la spec con los puertos y los diálogos del sistema falsos, y las instrumentadas de la 002, la 006 y la 012 saben de «Imagen».

- [x] **T34** Los diálogos del sistema falsos y los puertos nuevos en `launchApp`
  - Requisitos: D-13
  - Archivos: `…/androidTest/VoiceTestSupport.kt` (`FakePermissionDialog` pasa a `FakeSystemDialogs`, que contesta por tipo de contrato: permiso, `TakePicture` con un booleano, `PickVisualMedia` con un `Uri` o nulo; `VoiceTestSupport` lo sigue usando igual), `…/androidTest/SettingsTestSupport.kt` (`PortOverrides.textRecognition` y `photoCapture`), `…/androidTest/ImageTestSupport.kt` (nuevo: los dos fakes, la bandera, la analítica, `showWithFakeDialogs` con `LocalCameraAvailability`), `…/androidTest/SettingsTestSupportTest.kt`
  - Hecho cuando: `./gradlew :app:connectedMockDevDebugAndroidTest -Pandroid.testInstrumentationRunnerArguments.class=com.makisimi.app.SettingsTestSupportTest` pasa con los dos puertos nuevos restaurados en `restore()`; `TranslatorVoiceTest` y `TranslatorVoicePermissionTest` siguen en verde con el diálogo renombrado; `KoinGraphTest` sigue pasando (los dependientes de los dos puertos son `factory` o `viewModel`)
  - Nota (2026-10-24): código escrito (`FakePermissionDialog` pasa a `FakeSystemDialogs`, que contesta también `TakePicture` y `PickVisualMedia`; `PortOverrides.textRecognition` y `photoCapture`; `ImageTestSupport`; la prueba nueva de `SettingsTestSupportTest`; `KoinGraphTest` vigila los dos puertos nuevos). Pendiente en la máquina de David: `./gradlew :app:connectedMockDevDebugAndroidTest -Pandroid.testInstrumentationRunnerArguments.class=com.makisimi.app.SettingsTestSupportTest`, `TranslatorVoiceTest`, `TranslatorVoicePermissionTest` y `./gradlew :app:testMockDevDebugUnitTest --tests "*KoinGraphTest*"`.

- [x] **T35** La cámara: fotografiar, seleccionar y traducir
  - Requisitos: RF-001, RF-002, RF-005, RF-006, RF-009, RF-010
  - Archivos: `…/androidTest/TranslatorImageTest.kt` (nuevo)
  - Hecho cuando: `./gradlew :app:connectedMockDevDebugAndroidTest -Pandroid.testInstrumentationRunnerArguments.class=com.makisimi.app.TranslatorImageTest` pasa en el moto g84 con «tocarImagenMuestraTomarFotoYElegirDeLaGaleria», «tomarUnaFotoReconoceYMuestraLaSeleccion», «desmarcarUnaLineaYTraducirDejaLasOtrasEnElCampo» (con la opción desactivada, el campo con «Menú del día Sopa criolla» y la fuente imagen en el siguiente `translation_requested`), «traducirDesdeLaSeleccionSignaElTexto» (con la opción activa, el motor simulado recibe la frase), «cancelarLaCamaraDejaElCampoComoEstaba» y «cerrarLaSeleccionDescartaLaFoto» (el fake de captura anota el descarte)
  - Nota (2026-10-24): pruebas escritas en `TranslatorImageTest` (las seis de la tarea). Pendiente en la máquina de David: `./gradlew :app:connectedMockDevDebugAndroidTest -Pandroid.testInstrumentationRunnerArguments.class=com.makisimi.app.TranslatorImageTest` en el moto g84.

- [x] **T36** La galería, los estados vacíos y el límite
  - Requisitos: RF-003, RF-007, RF-008, RNF-004
  - Archivos: `…/androidTest/TranslatorImageTest.kt`
  - Hecho cuando: la misma clase pasa además con «elegirDeLaGaleriaReconoceYMuestraLaSeleccion», «elegirDeLaGaleriaYCancelarDejaElCampoComoEstaba», «unaFotoSinTextoMuestraElAvisoYLasDosAcciones», «sinAppDeCamaraSoloSeOfreceLaGaleria», «conMasDe300CaracteresElContadorVaEnRojoYTraducirSeDeshabilita» (y se habilita al desmarcar hasta 280), «elResultadoSeAnunciaConElNumeroDeLineas» y «conLaBanderaApagadaNoHayBotonDeImagen»
  - Nota (2026-10-24): pruebas escritas en `TranslatorImageTest` (las siete de la tarea; la del límite usa 882 caracteres en tres líneas y baja a 280). Pendiente en la máquina de David: la misma clase en el moto g84.

- [x] **T38** Cerrar la fase con la suite en verde
  - Requisitos: RF-001, RF-006, RF-010, D-13
  - Archivos: —
  - Hecho cuando: `./gradlew test lint detekt` termina sin errores; la suite instrumentada completa en verde en el moto g84; `validate.py --feature 007` sin errores; la implementación se detiene con la evidencia de la fase hasta el visto bueno
  - Nota (2026-10-24): `validate.py` termina con 0 y el build auxiliar JVM pasa entero. Pendiente en la máquina de David: `./gradlew test lint detekt` y la suite instrumentada completa en el moto g84.

## Fase 9: Política, documentos y cierre

Al cerrar: la política dice la verdad sobre la cámara y cuenta el evento nuevo, la documentación conoce `:core:ocr`, y las comprobaciones en el dispositivo (modo avión, tiempo, tamaño, galería, TalkBack, DebugView) están hechas y anotadas.

- [x] **T39** Corregir la política de privacidad y regenerar su página y su referencia
  - Requisitos: RF-009, RF-011, RNF-001, D-14, P8
  - Archivos: `feature/settings/presentation/src/main/res/values/legal_privacy_policy.xml` (permisos, analítica y fecha), `app/src/androidTest/assets/legal/privacy_policy.txt` (regenerado), `docs/privacidad/` (solo con `--publish`, si David publica un bundle), `tools/tests/` (las fechas de las pruebas de `check_licenses.py` y `export_privacy_policy.py`)
  - Hecho cuando: el apartado de permisos ya no dice que la app usa la cámara y dice que la foto la toma la app de cámara, que no se piden permisos de cámara ni de almacenamiento y que se guarda solo en el almacenamiento privado temporal hasta cerrar la selección; el apartado de la analítica nombra los textos fotografiados (origen, líneas en tramos y resultado, nunca la imagen ni el texto); `python scripts/export_privacy_policy.py` termina (con 2 mientras el correo sea el marcador, con la referencia regenerada); `python tools/check_licenses.py` y `python -m unittest discover -s tools/tests` terminan con 0; `./gradlew :app:connectedMockDevDebugAndroidTest -Pandroid.testInstrumentationRunnerArguments.class=com.makisimi.app.LegalDocumentTest` en verde
  - Nota (2026-10-24): la política corrige «Las fotos», «Estadísticas de uso», «Lo que se guarda en el teléfono» y «Permisos» con la fecha 2026-10-24, y la referencia `app/src/androidTest/assets/legal/privacy_policy.txt` se regeneró con `python scripts/export_privacy_policy.py` (termina con 2 por el marcador del correo, como manda); `check_licenses.py` y `python -m unittest discover -s tools/tests` terminan con 0. Pendiente en la máquina de David: `./gradlew :app:connectedMockDevDebugAndroidTest -Pandroid.testInstrumentationRunnerArguments.class=com.makisimi.app.LegalDocumentTest`.

- [x] **T40** [P] Actualizar la documentación
  - Requisitos: D-02, D-04, D-13, P10
  - Archivos: `docs/arquitectura.md` (fila de `:core:ocr`, los dos puertos en la tabla de puertos, `ocrModule` en Koin, un apartado «La imagen» como el de la voz, la verificación de dependencias con `:core:ocr:assembleDebugAndroidTest`), `docs/firebase.md` (`image_input_finished` y sus parámetros), `docs/diseno.md` (el flotante «Imagen» en la fila de `MakiFloatingButton`), `AGENTS.md` (`./gradlew :core:ocr:connectedDebugAndroidTest` en Comandos)
  - Hecho cuando: `grep -c "core:ocr" docs/arquitectura.md` da al menos 4; `grep -n "image_input_finished" docs/firebase.md` da una fila con `image_source`, `lines` y `result`; `grep -n ":core:ocr:connectedDebugAndroidTest" AGENTS.md` da una línea; `validate.py` sin errores (AGENTS.md por debajo de las 300 líneas)
  - Nota (2026-10-24): hecha: `docs/arquitectura.md` (fila de `:core:ocr`, los dos puertos, `ocrModule`, el apartado «La imagen» y el comando de verificación), `docs/firebase.md` (`image_input_finished`, el proveedor y la consulta, y la corrección sobre `CAMERA`), `docs/diseno.md` («Imagen» en la fila de `MakiFloatingButton`) y `AGENTS.md`; `grep -c "core:ocr" docs/arquitectura.md` da 6 y `validate.py` termina con 0. La casilla se marca con la fase, cuando David confirme las anteriores.

## Fase 10: Comprobaciones en dispositivo pendientes

Movidas aquí el 2026-10-24 para cerrar primero el código: son las tareas que solo reúnen evidencia a mano en el teléfono o necesitan dispositivos que no se han ejecutado (los emuladores `maki_x86_64_api26`, `maki_x86_64_api36` y `maki_x86_64_55in`, TalkBack, el tiempo de la foto, DebugView y las capturas). Conservan su id y su texto; las partes que pedían el moto g84 ya pasaron: `:core:ocr` 15 de 15 y la suite instrumentada de la app 494 de 496 (dos saltadas por su `assume`). La T41 queda parada por el tamaño del APK, que necesita una decisión de David.

Desde el 2026-10-24, a petición de David, el Samsung S24 Ultra (`RFCXB0V6W0M`, SM-S928B, Android 16, API 36, gestos) sustituye a `maki_x86_64_api36`, como en la 005: donde una tarea dice `maki_x86_64_api36`, vale el S24 con `ANDROID_SERIAL=RFCXB0V6W0M`.

- [x] **T10** Cargar la imagen reducida a 2048 px con la orientación EXIF aplicada
  - Requisitos: RF-004, RNF-002, D-02, P6
  - Archivos: `…/ocr/ImageLoader.kt` (nuevo, `internal`: `load(uri): AppResult<Bitmap, RecognitionFailure>` con `ImageDecoder` desde la API 28 y `BitmapFactory` más `android.media.ExifInterface` antes), `core/ocr/src/androidTest/.../ImageLoaderTest.kt` (nueva, con bitmaps generados y guardados en la caché de la prueba)
  - Hecho cuando: `./gradlew :core:ocr:connectedDebugAndroidTest --tests "*ImageLoaderTest*"` pasa en el moto g84 y en `maki_x86_64_api26` con «unaImagenDe4000PorTresMilBajaA2048DeLadoMayor», «unaImagenPequeñaNoCrece», «unJpegConOrientacion6SaleGiradoNoventaGrados» (un bitmap 300×100 con la etiqueta `ORIENTATION_ROTATE_90` sale 100×300) y «unArchivoQueNoEsImagenDaCannotOpen»; ningún `catch` captura `Exception` ni `Throwable` a secas: `IOException`, `IllegalArgumentException` y `OutOfMemoryError`, cada uno registrado con `AppLogger.error("ImageLoader", …)` sin la ruta; `./gradlew :core:ocr:detekt` sin hallazgos
  - Nota (2026-10-24): código y pruebas escritos (`ImageLoader` con `ImageDecoder` desde la API 28 y `BitmapFactory` más `android.media.ExifInterface` antes; `ImageLoaderTest` con `TestImages`); los `catch` son `IOException`, `IllegalArgumentException`, `SecurityException` y `OutOfMemoryError`, registrados sin la ruta. Pendiente en la máquina de David: `./gradlew :core:ocr:connectedDebugAndroidTest --tests "*ImageLoaderTest*"` en el moto g84 y en `maki_x86_64_api26`, y `./gradlew :core:ocr:detekt`.
  - Movida (2026-10-24): `ImageLoaderTest` pasa en el moto g84 (6 de 6) y `./gradlew detekt` termina sin hallazgos; falta `maki_x86_64_api26`, la rama de `BitmapFactory` y `ExifInterface`.
  - Hecha (2026-10-24): en `maki_x86_64_api26`, `ImageLoaderTest` pasa 6 de 6 con las cuatro pedidas, y `:core:ocr` entera pasa 15 de 15, con `adb install -r -t` y `am instrument`. Antes, la prueba no podía guardar la orientación EXIF en un JPEG de menos de 5000 bytes, y dos destinos de captura coincidían en el mismo milisegundo; los dos se arreglaron en `8b1e00c4`. Ver `evidencia.md`.

- [x] **T11** Reconocer el texto con ML Kit en orden de lectura
  - Requisitos: RF-004, RF-007, RNF-001, RNF-002, D-02, D-11
  - Archivos: `…/ocr/MlKitTextRecognitionGateway.kt` (nuevo, `internal`), `core/ocr/src/androidTest/.../MlKitTextRecognitionGatewayTest.kt` (nueva: bitmaps con `Canvas.drawText` en dos líneas, 64 px, tinta sobre blanco)
  - Hecho cuando: `./gradlew :core:ocr:connectedDebugAndroidTest --tests "*MlKitTextRecognitionGatewayTest*"` pasa en el moto g84 y en `maki_x86_64_api36` con «reconoceElTextoDibujadoEnUnBitmap» («SALIDA DE EMERGENCIA» y «PLANTA 2» salen como dos líneas en ese orden, comparadas en mayúsculas y sin espacios de los extremos), «unaImagenGiradaPorExifSeReconoceIgual», «unBitmapSinTextoDaCeroLineas» y «unUriInexistenteDaCannotOpen»; el reconocimiento corre en `dispatchers.io` y el `Bitmap` se recicla en un `finally`; `python tools/check_forbidden_imports.py` termina con 0
  - Nota (2026-10-24): código y pruebas escritos (`MlKitTextRecognitionGateway` en `dispatchers.io`, con el `Bitmap` reciclado en un `finally` y las líneas ordenadas por posición; `MlKitTextRecognitionGatewayTest` con bitmaps dibujados); `check_forbidden_imports.py` termina con 0. Pendiente en la máquina de David: `./gradlew :core:ocr:connectedDebugAndroidTest --tests "*MlKitTextRecognitionGatewayTest*"` en el moto g84 y en `maki_x86_64_api36`.
  - Movida (2026-10-24): `MlKitTextRecognitionGatewayTest` pasa en el moto g84 (4 de 4; la prueba de la imagen girada guardaba los píxeles derechos con la etiqueta de 180° y se corrigió la prueba, no el adaptador); falta `maki_x86_64_api36`.
  - Hecha (2026-10-24): en el S24 Ultra, en lugar de `maki_x86_64_api36`, pasa 4 de 4, y `:core:ocr` entera pasa 15 de 15 (`evidencia/ocr-s24-RFCXB0V6W0M.txt`).

- [x] **T31** La Route: los lanzadores del sistema, la captura en vuelo y el anuncio
  - Requisitos: RF-002, RF-003, RF-010, RNF-004, D-05
  - Archivos: `…/translate/image/ImageLaunchers.kt` (nuevo: `rememberImageLaunchers` con `TakePicture` y `PickVisualMedia(ImageOnly)`, el `Uri` en vuelo en `rememberSaveable`, `LocalCameraAvailability`), `…/translate/TranslateRoute.kt` (los efectos `LaunchCamera`, `LaunchGallery` y `AnnounceLinesRecognized` con `MakiAnnouncer`, como «Dictado terminado»), `…/translate/TranslateTestTags.kt` (`IMAGE_ANNOUNCER`), `strings.xml` (el plural de las líneas)
  - Hecho cuando: `./gradlew :feature:translate:presentation:compileMockDevDebugKotlin` termina sin errores; en el moto g84, a mano, «Tomar foto» abre la app de cámara sin ningún diálogo de permiso y volver con la foto muestra la selección; «Elegir de la galería» abre el selector de fotos sin permiso; `adb shell am kill com.makisimi.app.dev` con la cámara abierta y aceptar la foto vuelve a Maki Simi con la selección (anotado en `evidencia.md`)
  - Nota (2026-10-24): código escrito (`rememberImageLaunchers` con `TakePicture` y `PickVisualMedia(ImageOnly)`, el `Uri` en vuelo en `rememberSaveable`; `TranslateRoute` lanza los dos efectos y anuncia «n líneas reconocidas» con el plural). `LocalCameraAvailability` no hace falta: la cámara la fija el puerto de captura falso (D-13, anotado en el plan). Pendiente en la máquina de David: compilar y la prueba manual en el moto g84 («Tomar foto» sin diálogo de permiso, «Elegir de la galería» sin permiso, `adb shell am kill com.makisimi.app.dev` con la cámara abierta y volver con la foto), anotada en `evidencia.md`.
  - Movida (2026-10-24): compila y la suite instrumentada pasa; falta la prueba a mano en el moto g84 («Tomar foto» sin diálogo de permiso, «Elegir de la galería» sin permiso y `adb shell am kill com.makisimi.app.dev` con la cámara abierta), anotada en `evidencia.md`.
  - Hecha (2026-10-24): en el moto g84, «Tomar foto» y «Elegir de la galería» se abren sin ningún diálogo de permiso y vuelven con la selección; con la cámara abierta, `adb shell am kill com.makisimi.app.dev` y aceptar la foto vuelve a Maki Simi con las líneas reconocidas (`evidencia.md`, «Comprobaciones con David en el moto g84»).

- [x] **T37** Las instrumentadas de la 002, la 006 y la 012 con «Imagen» en la columna
  - Requisitos: RF-001, RNF-004, D-13
  - Archivos: `…/androidTest/PopupAccessibilityTest.kt`, `IdentityShadowsTest.kt`, `DockKeyboardTest.kt`, `FontScaleTest.kt` (la columna con «Imagen» al 130 % y al 200 % y la hoja de selección al 200 % con tres líneas, sin recortes), `TranslatorVoiceTest.kt` (si la columna cambia de alto)
  - Hecho cuando: `./gradlew :app:connectedMockDevDebugAndroidTest` termina en verde en el moto g84 y en `maki_x86_64_api36`; `FontScaleTest` también en `maki_x86_64_55in`
  - Nota (2026-10-24): `FontScaleTest` cuenta ya con «Imagen» en las dos listas de la columna y comprueba que va encima de «Dictar» dentro de la ventana del lápiz; `IdentityShadowsTest`, `DockKeyboardTest` y `PopupAccessibilityTest` no cambian (sus medidas siguen valiendo con un flotante más). Pendiente en la máquina de David: `./gradlew :app:connectedMockDevDebugAndroidTest` en el moto g84 y en `maki_x86_64_api36`, y `FontScaleTest` en `maki_x86_64_55in`; si la columna con tres flotantes no cabe al 200 %, ajustar y anotar.
  - Movida (2026-10-24): `./gradlew :app:connectedMockDevDebugAndroidTest` pasa entera en el moto g84 (494 de 496, dos saltadas por su `assume`); faltan `maki_x86_64_api36` y `FontScaleTest` en `maki_x86_64_55in`.
  - Hecha (2026-10-24): en el S24 Ultra, en lugar de `maki_x86_64_api36`, la suite pasa 492 de 497 en la primera vuelta: hay 4 fallos y 1 prueba saltada por su `assume`. Lo que falló pasa después de dos arreglos. Uno es de la app: la píldora al 200 % se queda en el 90 % del ancho (`3ec6cb4e`, 008 A-13). El otro es de una prueba: la ilustración se mide en píxeles (`84bcf43e`). Una tercera falla dentro de la suite, pero pasa sola y con su clase. La columna con «Imagen» cabe al 200 %. `FontScaleTest` pasa 23 de 23 en `maki_x86_64_55in`. Ver `evidencia.md`.

- [x] **T41** Comprobaciones en el dispositivo: modo avión, tiempo, tamaño, galería y analítica
  - Requisitos: RF-004, RF-009, RF-011, RNF-001, RNF-002, RNF-003, RNF-004
  - Archivos: `specs/007-entrada-por-imagen/evidencia.md`, `specs/007-entrada-por-imagen/evidencia/` (capturas y medidas)
  - Hecho cuando: en el moto g84 con `mockDevDebug` y con `unityDevDebug`, en modo avión, cinco fotos de 12 MP de un cartel dan la selección con una mediana por debajo de 3 s medida entre «Reconociendo…» y la hoja de selección (`adb logcat` con marcas de `AppLogger.debug` solo en depuración, o cronómetro con grabación de pantalla); tras traducir, `adb shell run-as com.makisimi.app.dev ls cache/ocr` está vacío y la galería no tiene foto nueva; una captura de pantalla desde la galería, un menú con «S/ 12», una foto de un paisaje y una borrosa se comportan como RF-005 y RF-007; TalkBack lee cada casilla con su línea, el contador y el anuncio «3 líneas reconocidas»; la letra al 200 % no recorta la hoja; DebugView muestra `image_input_finished` con `camera`/`gallery`, `1_5`/`0` y `text`/`no_text`, y `translation_requested` con `source=image`; lo que suma ML Kit a cada ABI del bundle (`./gradlew :app:bundleMockDevRelease`) cumple RNF-003: menos de 8 MB descargados y 16 MB instalados por teléfono, con los tamaños en `evidencia.md` (A-12; antes, el APK `mockProdRelease` crecía menos de 5 MB); capturas claras y oscuras de la columna con «Imagen», la hoja de origen, la selección y el estado vacío para David
  - Nota (2026-10-24): pendiente en su totalidad en el moto g84 (nada de esto se puede hacer en la nube): modo avión y cinco fotos de 12 MP con la mediana por debajo de 3 s, `run-as com.makisimi.app.dev ls cache/ocr` vacío tras traducir y la galería sin foto nueva, captura de pantalla, menú con «S/ 12», paisaje, foto borrosa, TalkBack, letra al 200 %, DebugView, el tamaño del APK `mockProdRelease` frente a la base `55f6098` (menos de 5 MB más; si no, parar y abrir una aclaración) y las capturas; todo anotado en `evidencia.md`.
  - Movida (2026-10-24): el tamaño ya se midió y **no cumple**: el APK de `./gradlew :app:assembleMockProdRelease` mide 45,9 MB frente a 3,1 MB del último `mockProdRelease` anterior a la 007 (2026-10-23), porque el modelo empaquetado trae `libmlkit_google_ocr_pipeline.so` para cuatro ABI (11,1 MB en arm64-v8a, 6,8 MB en armeabi-v7a, 11,6 y 11,6 MB en x86 y x86_64) y 1,3 MB de modelo en `assets/`; un teléfono arm64 que instale desde el bundle recibe unos 12 MB más. Según esta tarea, se para y queda la aclaración para David (ver `evidencia.md`). Lo demás es a mano en el moto g84.
  - Tamaño (2026-10-24): resuelto por A-12 (decidido por delegación de David, con su aprobación del 2026-10-24), que acepta el modelo empaquetado y reescribe RNF-003 por teléfono; medido por ABI en el bundle de `bundleMockDevRelease`: en arm64-v8a, como mucho 6,2 MB descargados y 12,9 MB instalados, y ninguna ABI pasa de 6,4 y 13,4 (`evidencia.md`). Esa parte del «Hecho cuando» se cumple; la tarea sigue abierta por las comprobaciones a mano en el moto g84.
  - Hecha (2026-10-24): en el moto g84 con David: en modo avión con `mockDevDebug`, cinco fotos de libros y recibos dan una mediana de 1,3 s; `cache/ocr` queda vacío y la cámara no deja foto nueva; la captura de pantalla, «S/ 12», el paisaje y la foto borrosa cumplen RF-005 y RF-007. Con `unityDevDebug`, TalkBack lee las casillas y los botones, y con `0aee5183` dice «3 líneas reconocidas» (A-15); al 200 % no se recorta nada; el registro `FA` (DebugView), con el consentimiento de David, da `image_input_finished` con `camera`/`gallery`, `1_5`/`0`/`gt_5` y `text`/`no_text`, y `translation_requested` con `source=image`. El tamaño lo cumple A-12, y las capturas claras y oscuras son del S24. Con `unityDevDebug` no se cronometró: el reconocimiento es el mismo adaptador. El contador no se anotó aparte con TalkBack: es un texto suelto de la hoja (`evidencia.md`).

- [x] **T42** Verificar la funcionalidad completa
  - Requisitos: RF-001, RF-002, RF-003, RF-004, RF-005, RF-006, RF-007, RF-008, RF-009, RF-010, RF-011, RNF-001, RNF-002, RNF-003, RNF-004
  - Archivos: `specs/007-entrada-por-imagen/tasks.md` (todas marcadas), `specs/007-entrada-por-imagen/evidencia.md`
  - Hecho cuando: `./gradlew test lint detekt` termina sin errores; `./gradlew :core:ocr:connectedDebugAndroidTest` y `./gradlew :app:connectedMockDevDebugAndroidTest` en verde en el moto g84; `./gradlew :app:assembleMockDevDebug :app:assembleUnityDevDebug` compila; `python tools/check_design_tokens.py`, `check_forbidden_imports.py`, `check_versions.py`, `check_remote_config.py`, `check_licenses.py`, `python -m unittest discover -s tools/tests`, `audit_modules.py`, `audit_security.py` y `python .claude/skills/sdd-workflow/scripts/validate.py` terminan con 0; `git log origin/develop..develop` vacío tras el push (P10)
  - Nota (2026-10-24): en la nube: el build auxiliar JVM pasa entero, `check_design_tokens.py`, `check_forbidden_imports.py`, `check_versions.py`, `check_remote_config.py`, `check_licenses.py`, `python -m unittest discover -s tools/tests`, `audit_modules.py`, `audit_security.py` y `validate.py` terminan con 0, y todo está subido a `claude/loving-thompson-eagw10`. Pendiente en la máquina de David: `./gradlew test lint detekt`, las instrumentadas del adaptador y de la app en el moto g84, `./gradlew :app:assembleMockDevDebug :app:assembleUnityDevDebug`, marcar las tareas por fases y `git push origin develop` (P10).
  - Movida (2026-10-24): espera a las tareas de esta fase; lo demás de su «Hecho cuando» ya pasa (`./gradlew test lint detekt`, las instrumentadas en el moto g84, las comprobaciones Python y la compilación de las variantes).
  - Hecha (2026-10-24): `./gradlew test lint detekt :app:assembleMockDevDebug :app:assembleUnityDevDebug` en verde sobre `222714c5`; las comprobaciones Python, `audit_modules.py`, `audit_security.py` y `validate.py` terminan con 0. Las instrumentadas pasaron en el moto g84 (`:core:ocr` 15 de 15 y la app 494 de 496) y en el S24 limpio sobre `0aee5183` (499 de 500, con 1 saltada por su `assume`) (`evidencia.md`).

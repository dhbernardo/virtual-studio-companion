# Maki Simi

App Android (Kotlin + Jetpack Compose) que traduce español a Lengua de Señas Peruana con un avatar 3D (módulo Unity `unityLibrary`, API v2) y ofrece un catálogo de señas por categorías. applicationId `com.makisimi.app`; paquete base `com.makisimi`.

## Stack

- Kotlin 2.2.10 (JVM 17), AGP 9.4.1 con Kotlin integrado, Gradle 9.6.0; compileSdk y targetSdk 37, minSdk 26.
- Compose (BOM 2026.02.01, Material 3), Navigation Compose con rutas tipadas, Koin 4.2, Room, Preferences DataStore, kotlinx.serialization.
- Firebase (Analytics, Crashlytics, Remote Config), ML Kit Text Recognition, `SpeechRecognizer` del sistema.
- Multimódulo con puertos y adaptadores y MVI; plugins de convención `makisimi.*` en `build-logic`; versiones solo en `gradle/libs.versions.toml`.
- Flavors: `engine` (`mock`, `unity`) × `environment` (`dev`, `qa`, `prod`). Variante de trabajo diario: `mockDevDebug`.

## Comandos

Todos comprobados en la funcionalidad 001 (T40). Variante de trabajo: `mockDevDebug`; las `unity*` necesitan el módulo sincronizado.

- Pruebas JVM de todo el proyecto: `./gradlew test`
- Una sola clase de prueba: `./gradlew :feature:launch:domain:test --tests "*ResolveStartupUseCaseTest*"`
- Lint y análisis estático: `./gradlew lint detekt`
- Compilar sin Unity: `./gradlew :app:assembleMockDevDebug`
- Compilar con el avatar real: `./gradlew :app:assembleUnityDevDebug` (necesita `core/unity/unityLibrary`; ver `docs/unity.md`)
- Bundle de tienda: `./gradlew :app:bundleUnityProdRelease`
- Variantes, ids y BuildConfig sin compilar: `./gradlew makisimiVariants`
- Pruebas de build (TestKit, unos 3 minutos): `./gradlew -p build-logic test`
- Pruebas instrumentadas (emulador o teléfono conectado): `./gradlew :app:connectedMockDevDebugAndroidTest`; las del adaptador Room: `./gradlew :core:database:connectedDebugAndroidTest`; las del reconocimiento de voz: `./gradlew :core:speech:connectedDebugAndroidTest`; las del reconocimiento de texto en imágenes (ML Kit real con bitmaps dibujados): `./gradlew :core:ocr:connectedDebugAndroidTest`
- Exploración del servicio de voz real, con alguien que hable: `./gradlew :core:speech:connectedDebugAndroidTest -Pandroid.testInstrumentationRunnerArguments.class=com.makisimi.core.speech.SpeechExplorationTest#<método> -Pandroid.testInstrumentationRunnerArguments.speechExploration=true` (sin el argumento, se salta)
- Permiso de micrófono a su estado inicial (API 30 o más; en Android 8, desinstalar e instalar): `adb shell pm revoke com.makisimi.app.dev android.permission.RECORD_AUDIO` y `adb shell pm clear-permission-flags com.makisimi.app.dev android.permission.RECORD_AUDIO user-set user-fixed`
- Primer arranque limpio en el teléfono (la introducción de la 010 y DataStore vacío): `adb shell pm clear com.makisimi.app.dev` y abrir la app
- Prueba manual del permiso con su diálogo real, sin `connectedAndroidTest`: `./gradlew :app:installMockDevDebug :app:installMockDevDebugAndroidTest`, el permiso a su estado inicial y `adb shell am instrument -w -e class com.makisimi.app.VoicePermissionManualTest -e permissionExploration true com.makisimi.app.dev.test/androidx.test.runner.AndroidJUnitRunner`
- Traer el módulo exportado por Unity: `python scripts/sync_unity.py <carpeta-de-exportación>`
- Copiar el catálogo de señas del repositorio Unity a la app (falla con 2 si no es el del módulo sincronizado): `python scripts/sync_catalog.py C:/Users/david/unity/gesturetalk-unity`
- Activar el gancho de commits: `python scripts/install_hooks.py`
- Página de la política de privacidad y referencia de sus pruebas: `python scripts/export_privacy_policy.py` (termina con 2 si `makisimi.prod.contactEmail` es un marcador); al publicar un bundle de tienda, `python scripts/export_privacy_policy.py --publish`, que guarda la versión con su fecha en `docs/privacidad/`
- Markdown de la política para el gist donde se publica: `python scripts/export_privacy_policy.py --markdown docs/privacidad/politica-de-privacidad.md`, y pegar ese archivo en el gist como revisión nueva cuando cambie (una prueba de `tools/tests` falla si la copia del repositorio no está al día)
- Auditorías: `python .claude/skills/android-architecture/scripts/audit_modules.py .`, `python .claude/skills/android-security/scripts/audit_security.py .` y las propias `python tools/check_versions.py`, `python tools/check_design_tokens.py`, `python tools/check_remote_config.py`, `python tools/check_forbidden_imports.py`, `python tools/check_licenses.py`; sus pruebas: `python -m unittest discover -s tools/tests`
- SDD: `python .claude/skills/sdd-workflow/scripts/status.py` y `python .claude/skills/sdd-workflow/scripts/validate.py`

## Flujo de trabajo

- Las leyes del proyecto están en `docs/constitution.md`; el flujo, en `.claude/skills/sdd-workflow/SKILL.md`. Léelos antes de proponer un diseño.
- Todo cambio de comportamiento, contrato, datos o reglas de negocio parte de una especificación aprobada en `specs/NNN-nombre/` (`spec.md`, `plan.md`, `tasks.md`). Solo David Bernardo aprueba.
- Si cambia un requisito, primero se actualiza `spec.md`; después, el código, en el mismo commit.
- Solo los cambios cosméticos o internos de un archivo pueden hacerse sin especificación.
- Lo que queda por decidir, revisar o completar antes de terminar el desarrollo está en `docs/pendientes.md`: al cerrar una funcionalidad se añade lo suyo y se borra lo resuelto.
- Se trabaja sobre `develop`: tras cada tarea o fase terminada, con `./gradlew test lint detekt` en verde, commit y `git push origin develop` (constitución P10, 1.2.0). `main` es producción y solo recibe cambios por PR desde `develop`.

## Límites

- NUNCA edites `core/unity/unityLibrary/`: lo genera Unity, no se versiona y se reemplaza entero con `scripts/sync_unity.py`.
- NUNCA importes `com.unity3d.*` fuera de `core/signavatar/`, ni una feature desde otra feature o desde un adaptador (`:core:signavatar`, `:core:database`, `:core:datastore`, `:core:analytics`, `:core:remoteconfig`, `:core:speech`, `:core:ocr`).
- NUNCA importes `android.speech.*` fuera de `core/speech/`, ni uses `AudioRecord` ni `MediaRecorder` en ningún sitio: la app no graba audio.
- NUNCA escribas un número de versión fuera de `gradle/libs.versions.toml` ni añadas una dependencia que no esté en el stack de la constitución.
- NUNCA incluyas en un commit `google-services.json`, keystores, contraseñas ni `local.properties`.
- NUNCA registres ni envíes a analítica el texto que el usuario traduce, dicta o fotografía; solo longitudes, identificadores de seña, categorías y ajustes.
- NUNCA uses `Color(0x…)`, `.dp` ni `.sp` literales fuera de `core/designsystem/` (salvo vistas previas); usa `MakiTheme` y los componentes `Maki*`.
- NUNCA uses Hilt, Dagger, Retrofit, SharedPreferences ni `GlobalScope`.
- NUNCA diseñes ni pruebes una disposición apaisada: la app es solo vertical (constitución §2) y `MainActivity` va bloqueada en esa orientación.

## Convenciones

- Código, nombres y commits en inglés; documentación, especificaciones y comentarios en español.
- Conventional Commits con el módulo como scope (`feat(translate): …`, `fix(signavatar): …`, `build: …`, `docs(specs): …`); detalle en `.claude/skills/git-conventions/SKILL.md`. Los commits hechos con Claude terminan en `Co-Authored-By: Claude Fable 5.1 <noreply@anthropic.com>`.
- Puertos en `:core:model`, nombrados por rol (`SignAvatarGateway`, `SignCatalogRepository`, `TranslationHistoryRepository`); adaptadores `internal`, nombrados por tecnología (`UnitySignAvatarGateway`, `RoomSignCatalogRepository`, `RoomTranslationHistoryRepository`), expuestos por su módulo Koin. `:core:database` es el adaptador del catálogo, de Guardado (historial y favoritos) y del progreso de la práctica (`MakiDatabase` versión 5). Casos de uso con `operator fun invoke` en `:feature:<x>:domain`. Detalle: `docs/arquitectura.md`.
- El contrato del avatar (órdenes, eventos JSON, errores) es `docs/android/api-android.md` del repositorio Rimaq; `docs/unity.md` dice dónde está clonado y cómo exportar.
- Pruebas con nombres en español entre comillas invertidas; fakes de los puertos en `:core:testing`, nunca mocks.
- La identidad visual (tokens, componentes `Maki*`, contraste, esquina protagonista, el hueco del avatar y cómo añadir una categoría o un icono) está en `docs/diseno.md`.

## Antes de terminar una tarea

1. `./gradlew test` y `./gradlew lint detekt` terminan sin errores.
2. `python .claude/skills/sdd-workflow/scripts/validate.py` sin errores; la tarea cumple su «Hecho cuando» y queda marcada en `tasks.md`.
3. Si tocaste módulos o dependencias, `audit_modules.py`; si tocaste manifiesto, permisos, red o R8, `audit_security.py`.

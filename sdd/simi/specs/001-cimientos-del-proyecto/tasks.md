# Tareas 001: Cimientos del proyecto

> **Estado:** Aprobado
> **Plan:** [plan.md](plan.md) · **Especificación:** [spec.md](spec.md)

Convenciones de este desglose: los comandos se ejecutan desde la raíz del repositorio con el JDK de Android Studio; `./gradlew` es `.\gradlew` en PowerShell. El paquete base es `com.makisimi` y las rutas de Kotlin siguen el patrón `<módulo>/src/main/kotlin/com/makisimi/<módulo>/`. Cada tarea que añade comportamiento escribe primero su prueba. Las tareas de preparación citan la decisión (`D-NN`) o el principio (`PN`) que las motiva.

## Fase 1: Espiga y esqueleto de compilación

- [x] **T01** Crear el proyecto Gradle con catálogo, settings y propiedades
  - Requisitos: RF-012, P7, D-11, D-12
  - Archivos: `gradle/wrapper/gradle-wrapper.properties`, `gradle/wrapper/gradle-wrapper.jar`, `gradlew`, `gradlew.bat`, `settings.gradle.kts`, `build.gradle.kts`, `gradle.properties`, `gradle/libs.versions.toml`, `.gitignore`
  - Hecho cuando: `./gradlew help` termina sin errores con Gradle 9.6.0, `org.gradle.configuration-cache=true` y el catálogo con las versiones de D-12 (sin Room ni KSP); `settings.gradle.kts` incluye `:core:unity` solo si existe `core/unity/unityLibrary/build.gradle`; el comentario de `.gitignore` cita `scripts/sync_unity.py`

- [x] **T02** Crear build-logic con los plugins de librería y un módulo de cada tipo
  - Requisitos: P1, P7, D-11, H-44
  - Archivos: `build-logic/settings.gradle.kts`, `build-logic/convention/build.gradle.kts`, `build-logic/convention/src/main/kotlin/com/makisimi/buildlogic/ProjectExtensions.kt`, `build-logic/convention/src/main/kotlin/JvmLibraryConventionPlugin.kt`, `build-logic/convention/src/main/kotlin/AndroidLibraryConventionPlugin.kt`, `build-logic/convention/src/main/kotlin/AndroidLibraryComposeConventionPlugin.kt`, `build-logic/convention/src/main/kotlin/AndroidFeatureConventionPlugin.kt`, `core/common/build.gradle.kts`, `core/designsystem/build.gradle.kts`
  - Hecho cuando: `./gradlew :core:common:compileKotlin :core:designsystem:compileDebugKotlin` pasa con `:core:common` como `makisimi.jvm.library` (JVM 17, `explicitApi`) y `:core:designsystem` como `makisimi.android.library.compose` (plugin de serialización aplicado, BOM de Compose), cada uno con un archivo Kotlin mínimo

- [x] **T03** Crear el plugin de aplicación con flavors, BuildConfig, R8 y la tarea de diagnóstico
  - Requisitos: RF-010, P7, D-01, D-13
  - Archivos: `build-logic/convention/src/main/kotlin/AndroidApplicationConventionPlugin.kt`, `app/build.gradle.kts`, `app/src/main/AndroidManifest.xml`, `app/src/main/keepRules/makisimi.keep`, `app/src/main/kotlin/com/makisimi/app/MainActivity.kt`, `app/src/main/res/values/strings.xml`, `app/src/dev/res/values/strings.xml`, `app/src/qa/res/values/strings.xml`, `app/src/prod/res/values/strings.xml`
  - Hecho cuando: `./gradlew :app:makisimiVariants` imprime las 12 variantes con `com.makisimi.app`, `com.makisimi.app.dev` y `com.makisimi.app.qa`, `versionName 1.0.0 (1)`, `ENVIRONMENT`, `ENGINE` y `REMOTE_CONFIG_MIN_FETCH_SECONDS` (0, 300, 43200), y `./gradlew :app:assembleMockDevDebug` genera el APK con `app_name` «Maki Simi Dev»

- [x] **T04** Añadir la guardia del módulo Unity
  - Requisitos: RF-015, RF-012, P3
  - Archivos: `build-logic/convention/src/main/kotlin/com/makisimi/buildlogic/ProjectExtensions.kt`, `build-logic/convention/src/main/kotlin/AndroidApplicationConventionPlugin.kt`, `core/unity/README.md`
  - Hecho cuando: sin la carpeta `core/unity/unityLibrary`, `./gradlew :app:assembleUnityDevDebug` falla al configurar con el mensaje `El módulo Unity no está en core/unity/unityLibrary. Ejecuta: python scripts/sync_unity.py <carpeta-de-exportación>`, `./gradlew :app:tasks --all` no lista tareas `unity*` y `./gradlew :app:assembleMockDevDebug` sigue pasando

- [x] **T05** [P] Configurar detekt y crear check_versions.py con su prueba
  - Requisitos: RF-013, P6, P7, D-22
  - Archivos: `config/detekt/detekt.yml`, `build.gradle.kts`, `tools/check_versions.py`, `tools/tests/test_checks.py`, `tools/tests/fixtures/versions/`
  - Hecho cuando: `./gradlew detekt` pasa con `TooGenericExceptionCaught`, `SwallowedException` y `PrintStackTrace` activas; `python tools/check_versions.py` termina con 0; `python -m unittest discover -s tools/tests -p "test_checks.py"` pasa con la prueba «una versión literal fuera del catálogo termina con 1 y nombra el archivo», que excluye `src/test`

- [x] **T06** Espiga de dependencias del catálogo sobre la variante simulada
  - Requisitos: RF-012, RNF-005, D-12
  - Archivos: `app/build.gradle.kts`, `app/src/main/kotlin/com/makisimi/app/SpikeDependencies.kt` (temporal, se borra en T30), `gradle/libs.versions.toml`
  - Hecho cuando: `./gradlew :app:assembleMockDevDebug` compila un archivo que usa Koin (`module { }`), Navigation Compose (`NavHost` con ruta `@Serializable`), Lifecycle, DataStore, `kotlinx.serialization.json.Json`, `FirebaseApp.getApps`, Remote Config y Core SplashScreen con las versiones de D-12, y el tamaño del APK queda anotado en el commit (umbral de RNF-005: 25 MB)

- [x] **T07** [P] Crear sync_unity.py con sus pruebas y sincronizar la exportación actual
  - Requisitos: RF-014, D-02, D-09
  - Archivos: `scripts/sync_unity.py`, `tools/tests/test_sync_unity.py`, `core/signavatar/libs/unity-classes.jar`, `docs/unity.md`
  - Hecho cuando: `python -m unittest discover -s tools/tests -p "test_sync_unity.py"` pasa con «reemplaza entero y conserva build/», «refresca el jar y avisa si cambió» y «falla sin tocar nada si falta unityLibrary»; `python scripts/sync_unity.py C:/Users/david/unity/makisimi-android-export` deja el módulo en `core/unity/unityLibrary`, el jar en `core/signavatar/libs/` y comprueba el `ndkPath` y las propiedades `unity.*`

- [x] **T08** Espiga de la variante unity real con la caché de configuración activa
  - Requisitos: RF-016, RF-012, D-08, D-21
  - Archivos: `build.gradle.kts`, `core/signavatar/build.gradle.kts`, `core/signavatar/consumer-rules.pro`, `app/src/unity/AndroidManifest.xml`, `build-logic/convention/src/main/kotlin/AndroidApplicationConventionPlugin.kt`
  - Hecho cuando: con el módulo sincronizado, `./gradlew :app:assembleUnityDevDebug` termina (con el aviso de caché degradada solo por `buildIl2Cpp`), `:core:signavatar` compila con `compileOnly(files("libs/unity-classes.jar"))` y `runtimeOnly(project(":core:unity"))`, los `abiFilters` salen de las carpetas de `jniLibs`, y `app/build/intermediates/merged_manifests/unityDevDebug/AndroidManifest.xml` tiene un solo `LAUNCHER` y ningún `hardwareAccelerated="false"`

## Fase 2: Dominio y fakes

- [x] **T09** [P] Crear core:common con AppResult y DispatcherProvider
  - Requisitos: P1, P6
  - Archivos: `core/common/src/main/kotlin/com/makisimi/core/common/AppResult.kt`, `core/common/src/main/kotlin/com/makisimi/core/common/DispatcherProvider.kt`, `core/common/src/test/kotlin/com/makisimi/core/common/AppResultTest.kt`
  - Hecho cuando: `./gradlew :core:common:test` pasa con las pruebas de `map`, `mapError`, `flatMap` y `getOrNull`

- [x] **T10** [P] Portar los modelos y el puerto del avatar a core:model
  - Requisitos: RF-001, RF-008, RF-016, P1
  - Archivos: `core/model/build.gradle.kts`, `core/model/src/main/kotlin/com/makisimi/core/model/signavatar/SignAvatarModels.kt`, `core/model/src/main/kotlin/com/makisimi/core/model/signavatar/SignAvatarGateway.kt`
  - Hecho cuando: `./gradlew :core:model:compileKotlin` pasa con `state: StateFlow<SignAvatarState>`, `SignAvatarState` con `framing` y `background` (`AvatarBackground` sellado) y sin imports de Android, y `python .claude/skills/android-architecture/scripts/audit_modules.py .` no da errores en `:core:model`

- [x] **T11** Añadir a core:model los puertos de preferencias, analítica, registro, configuración e identidad
  - Requisitos: RF-006, RF-017, RF-019, RF-020, RF-022, P1, D-15
  - Archivos: `core/model/src/main/kotlin/com/makisimi/core/model/preferences/UserPreferencesRepository.kt`, `core/model/src/main/kotlin/com/makisimi/core/model/preferences/ThemePreference.kt`, `core/model/src/main/kotlin/com/makisimi/core/model/analytics/AnalyticsTracker.kt`, `core/model/src/main/kotlin/com/makisimi/core/model/analytics/AnalyticsEvent.kt`, `core/model/src/main/kotlin/com/makisimi/core/model/logging/AppLogger.kt`, `core/model/src/main/kotlin/com/makisimi/core/model/config/AppConfig.kt`, `core/model/src/main/kotlin/com/makisimi/core/model/config/AppConfigRepository.kt`, `core/model/src/main/kotlin/com/makisimi/core/model/app/AppInfo.kt`
  - Hecho cuando: `./gradlew :core:model:compileKotlin` pasa con los contratos de §5 del plan (`ThemePreference`, `ResolvedTheme`, `AnalyticsConsent`, `AnalyticsEvent.AppOpened`, `AppLogger` con `debug`/`error`/`setContext`, `AppConfig.DEFAULTS`, `ConfigFetchFailure`, `Environment`, `Engine`, `AppInfo.storeApplicationId`)

- [x] **T12** Crear core:testing con los fakes y las reglas de prueba
  - Requisitos: RNF-006, P1
  - Archivos: `core/testing/build.gradle.kts`, `core/testing/src/main/kotlin/com/makisimi/core/testing/FakeSignAvatarGateway.kt`, `core/testing/src/main/kotlin/com/makisimi/core/testing/FakeUserPreferencesRepository.kt`, `core/testing/src/main/kotlin/com/makisimi/core/testing/FakeAnalyticsTracker.kt`, `core/testing/src/main/kotlin/com/makisimi/core/testing/FakeAppLogger.kt`, `core/testing/src/main/kotlin/com/makisimi/core/testing/FakeAppConfigRepository.kt`, `core/testing/src/main/kotlin/com/makisimi/core/testing/TestDispatcherProvider.kt`, `core/testing/src/main/kotlin/com/makisimi/core/testing/MainDispatcherRule.kt`, `core/testing/src/test/kotlin/com/makisimi/core/testing/FakeSignAvatarGatewayTest.kt`
  - Hecho cuando: `./gradlew :core:testing:test` pasa con «el fake registra las órdenes recibidas y emite los eventos que se le piden», y `FakeAnalyticsTracker` rechaza parámetros fuera de la lista permitida (`environment`, `engine`, `theme`)

## Fase 3: Casos de uso

- [x] **T13** [P] Casos de uso del escenario del avatar
  - Requisitos: RF-001, RF-002, RF-003
  - Archivos: `feature/stage/domain/build.gradle.kts`, `feature/stage/domain/src/main/kotlin/com/makisimi/feature/stage/domain/EngineStatus.kt`, `feature/stage/domain/src/main/kotlin/com/makisimi/feature/stage/domain/ObserveEngineStatusUseCase.kt`, `feature/stage/domain/src/main/kotlin/com/makisimi/feature/stage/domain/RetryEngineUseCase.kt`, `feature/stage/domain/src/main/kotlin/com/makisimi/feature/stage/domain/StageDomainModule.kt`, `feature/stage/domain/src/test/kotlin/com/makisimi/feature/stage/domain/ObserveEngineStatusUseCaseTest.kt`
  - Hecho cuando: `./gradlew :feature:stage:domain:test` pasa con «emite cargando hasta el aviso de listo», «falla a los 15 s sin aviso», «un error antes de listo emite fallo», «si ya estaba listo emite listo sin plazo» y «reintentar vuelve a pedir el estado» (tiempo virtual con `runTest`)

- [x] **T14** [P] Casos de uso de tema y puerta de arranque
  - Requisitos: RF-006, RF-007, RF-022, RF-023, RF-025
  - Archivos: `feature/launch/domain/build.gradle.kts`, `feature/launch/domain/src/main/kotlin/com/makisimi/feature/launch/domain/ObserveThemeUseCase.kt`, `feature/launch/domain/src/main/kotlin/com/makisimi/feature/launch/domain/ResolveStartupUseCase.kt`, `feature/launch/domain/src/main/kotlin/com/makisimi/feature/launch/domain/StartupGate.kt`, `feature/launch/domain/src/test/kotlin/com/makisimi/feature/launch/domain/ResolveStartupUseCaseTest.kt`, `feature/launch/domain/src/test/kotlin/com/makisimi/feature/launch/domain/ObserveThemeUseCaseTest.kt`
  - Hecho cuando: `./gradlew :feature:launch:domain:test` pasa con «mínima 4 con instalada 3 exige actualizar», «mínima 3 con instalada 3 no bloquea», «lo descargado se aplica en el siguiente arranque», «bloqueada con mínima 4 y pendiente 3, el siguiente arranque abre» y «emite la preferencia guardada»

- [x] **T15** Casos de uso de configuración remota y consentimiento
  - Requisitos: RF-019, RF-021, RF-024
  - Archivos: `feature/launch/domain/src/main/kotlin/com/makisimi/feature/launch/domain/RefreshAppConfigUseCase.kt`, `feature/launch/domain/src/main/kotlin/com/makisimi/feature/launch/domain/ApplyAnalyticsConsentUseCase.kt`, `feature/launch/domain/src/test/kotlin/com/makisimi/feature/launch/domain/RefreshAppConfigUseCaseTest.kt`, `feature/launch/domain/src/test/kotlin/com/makisimi/feature/launch/domain/ApplyAnalyticsConsentUseCaseTest.kt`
  - Hecho cuando: `./gradlew :feature:launch:domain:test` pasa además con «un fallo de red no cambia la configuración ni lanza», «sin consentimiento desactiva la recogida y no registra», «retirar desactiva y borra» y «conceder activa desde el siguiente evento»

- [x] **T16** Casos de uso de apertura y contexto de fallos, y módulos Koin de dominio
  - Requisitos: RF-017, RF-020
  - Archivos: `feature/launch/domain/src/main/kotlin/com/makisimi/feature/launch/domain/TrackAppOpenedUseCase.kt`, `feature/launch/domain/src/main/kotlin/com/makisimi/feature/launch/domain/RegisterCrashContextUseCase.kt`, `feature/launch/domain/src/main/kotlin/com/makisimi/feature/launch/domain/LaunchDomainModule.kt`, `feature/launch/domain/src/test/kotlin/com/makisimi/feature/launch/domain/TrackAppOpenedUseCaseTest.kt`, `feature/launch/domain/src/test/kotlin/com/makisimi/feature/launch/domain/RegisterCrashContextUseCaseTest.kt`
  - Hecho cuando: `./gradlew :feature:launch:domain:test` pasa además con «registra apertura con entorno, motor y tema efectivo» y «fija entorno, motor y versión al arrancar», y `python .claude/skills/android-architecture/scripts/audit_modules.py .` sigue sin errores

## Fase 4: Adaptadores

- [x] **T17** Protocolo del puente Unity: órdenes, eventos JSON y reductor de estado
  - Requisitos: RF-016, RF-018
  - Archivos: `core/signavatar/src/main/kotlin/com/makisimi/core/signavatar/protocol/SignAvatarCommand.kt`, `core/signavatar/src/main/kotlin/com/makisimi/core/signavatar/protocol/SignAvatarEventJson.kt`, `core/signavatar/src/main/kotlin/com/makisimi/core/signavatar/protocol/SignAvatarStateReducer.kt`, `core/signavatar/src/test/kotlin/com/makisimi/core/signavatar/protocol/SignAvatarEventJsonTest.kt`, `core/signavatar/src/test/kotlin/com/makisimi/core/signavatar/protocol/SignAvatarStateReducerTest.kt`
  - Hecho cuando: `./gradlew :core:signavatar:test --tests "*protocol*"` pasa con una prueba por tipo de evento de `api-android.md` (`ready`, `analysis`, `started`, `span`, `completed`, `paused`, `resumed`, `stopped`, `avatarChanged`, `avatars`, `catalogVersion`, `catalog`, `catalogChunk` ensamblado, `status` con `framing` y `background`, `error` con los cinco códigos) y la codificación de cada orden del puerto

- [x] **T18** Gateway Unity con mensajero inyectable y receptor JNI
  - Requisitos: RF-016, RF-018
  - Archivos: `core/signavatar/src/main/kotlin/com/makisimi/core/signavatar/UnityMessenger.kt`, `core/signavatar/src/main/kotlin/com/makisimi/core/signavatar/UnitySignAvatarGateway.kt`, `core/signavatar/src/main/kotlin/com/makisimi/app/SignAvatarReceiver.kt`, `core/signavatar/consumer-rules.pro`, `core/signavatar/src/test/kotlin/com/makisimi/core/signavatar/UnitySignAvatarGatewayTest.kt`
  - Hecho cuando: `./gradlew :core:signavatar:test --tests "*UnitySignAvatarGatewayTest*"` pasa con «encola las órdenes hasta ready y las envía en orden», «el evento ready pone ready y vacía la cola», «un evento ilegible registra un error con el tipo y no interrumpe» (el `FakeAppLogger` no recibe el contenido) y «los eventos recibidos antes de registrarse se entregan al registrarse»

- [x] **T19** Holder del reproductor, vista del avatar y módulo Koin de Unity
  - Requisitos: RF-004, RF-005, RF-016
  - Archivos: `core/signavatar/src/main/kotlin/com/makisimi/core/signavatar/UnityPlayerHandle.kt`, `core/signavatar/src/main/kotlin/com/makisimi/core/signavatar/UnityPlayerFactory.kt`, `core/signavatar/src/main/kotlin/com/makisimi/core/signavatar/UnityPlayerHolder.kt`, `core/signavatar/src/main/kotlin/com/makisimi/core/signavatar/UnityAvatarView.kt`, `core/signavatar/src/main/kotlin/com/makisimi/core/signavatar/UnityEngineModule.kt`, `core/signavatar/src/test/kotlin/com/makisimi/core/signavatar/UnityPlayerHolderTest.kt`
  - Hecho cuando: `./gradlew :core:signavatar:test --tests "*UnityPlayerHolderTest*"` pasa con «pausa y reanuda sin destruir», «destruir libera el handle» y «no destruye en un cambio de configuración»; `./gradlew :core:signavatar:assembleDebug` pasa con `UnityPlayerHolder` de constructor `internal` y sin tipos de Unity en su API pública

- [x] **T20** [P] Motor simulado con vocabulario mínimo y sus pruebas
  - Requisitos: RF-008, RF-009
  - Archivos: `core/signavatar-mock/build.gradle.kts`, `core/signavatar-mock/src/main/kotlin/com/makisimi/core/signavatar/mock/SimulatedSignAvatarGateway.kt`, `core/signavatar-mock/src/main/kotlin/com/makisimi/core/signavatar/mock/MockVocabulary.kt`, `core/signavatar-mock/src/main/kotlin/com/makisimi/core/signavatar/mock/MockEngineModule.kt`, `core/signavatar-mock/src/test/kotlin/com/makisimi/core/signavatar/mock/SimulatedSignAvatarGatewayTest.kt`
  - Hecho cuando: `./gradlew :core:signavatar-mock:test` pasa con «hola david emite análisis, inicio, 6 tramos y fin en 3 s», «avisa listo en menos de 1 s», «el estado refleja velocidad, encuadre y fondo», «playAppend encola y sale tras completar», «stop emite Stopped y vacía la cola», «replay sin frase responde NO_SIGNS», «analyze solo emite análisis», «setAvatar conocido emite AvatarChanged», «velocidad 3,0 responde INVALID_VALUE y conserva 1», «texto vacío responde EMPTY_TEXT» y «avatar desconocido responde AVATAR_NOT_FOUND»

- [x] **T21** [P] Adaptador DataStore de preferencias
  - Requisitos: RF-007, RF-019, RF-021
  - Archivos: `core/datastore/build.gradle.kts`, `core/datastore/src/main/kotlin/com/makisimi/core/datastore/DataStoreUserPreferencesRepository.kt`, `core/datastore/src/main/kotlin/com/makisimi/core/datastore/PreferenceCodecs.kt`, `core/datastore/src/main/kotlin/com/makisimi/core/datastore/DatastoreModule.kt`, `core/datastore/src/test/kotlin/com/makisimi/core/datastore/PreferenceCodecsTest.kt`
  - Hecho cuando: `./gradlew :core:datastore:test` pasa con «tema y consentimiento se codifican y decodifican con sus valores por defecto ausentes» y `./gradlew :core:datastore:assembleDebug` pasa (archivo `user_preferences.preferences_pb`)

- [x] **T22** [P] Adaptadores de analítica y registro, reales y nulos
  - Requisitos: RF-017, RF-018, RF-019, RF-020, RF-021
  - Archivos: `core/analytics/build.gradle.kts`, `core/analytics/src/main/kotlin/com/makisimi/core/analytics/FirebaseAnalyticsTracker.kt`, `core/analytics/src/main/kotlin/com/makisimi/core/analytics/NoOpAnalyticsTracker.kt`, `core/analytics/src/main/kotlin/com/makisimi/core/analytics/CrashlyticsAppLogger.kt`, `core/analytics/src/main/kotlin/com/makisimi/core/analytics/LogcatAppLogger.kt`, `core/analytics/src/main/kotlin/com/makisimi/core/analytics/AnalyticsEventMapper.kt`, `core/analytics/src/main/kotlin/com/makisimi/core/analytics/AnalyticsModule.kt`, `core/analytics/src/test/kotlin/com/makisimi/core/analytics/AnalyticsEventMapperTest.kt`
  - Hecho cuando: `./gradlew :core:analytics:test` pasa con «AppOpened se convierte en app_opened con environment, engine y theme como únicos parámetros» y `./gradlew :core:analytics:assembleDebug` pasa; `android.util.Log` solo aparece en `LogcatAppLogger.kt`

- [x] **T23** Adaptador de configuración remota, valores por defecto y check_remote_config.py
  - Requisitos: RF-022, RF-023, RF-024, RF-025, RF-026, RF-013, P9
  - Archivos: `core/remoteconfig/build.gradle.kts`, `core/remoteconfig/src/main/kotlin/com/makisimi/core/remoteconfig/RemoteConfigKey.kt`, `core/remoteconfig/src/main/kotlin/com/makisimi/core/remoteconfig/AppConfigParser.kt`, `core/remoteconfig/src/main/kotlin/com/makisimi/core/remoteconfig/FirebaseAppConfigRepository.kt`, `core/remoteconfig/src/main/kotlin/com/makisimi/core/remoteconfig/DefaultsAppConfigRepository.kt`, `core/remoteconfig/src/main/kotlin/com/makisimi/core/remoteconfig/RemoteConfigModule.kt`, `core/remoteconfig/src/main/res/xml/remote_config_defaults.xml`, `core/remoteconfig/src/test/kotlin/com/makisimi/core/remoteconfig/AppConfigParserTest.kt`, `tools/check_remote_config.py`, `tools/tests/test_checks.py`, `tools/tests/fixtures/remoteconfig/`
  - Hecho cuando: `./gradlew :core:remoteconfig:test` pasa con «sin valores remotos devuelve los por defecto», «clave ausente → por defecto sin registrar error», «versión mínima “cuatro” → 1 y error con la clave», «versión mínima negativa → 1» y «bandera “maybe” → por defecto»; `python tools/check_remote_config.py` termina con 0 y su fixture «clave sin valor por defecto termina con 1» pasa

## Fase 5: Sistema de diseño y UI compartida

- [x] **T24** Tokens, tema claro y oscuro y prueba de contraste
  - Requisitos: RF-006, P5
  - Archivos: `core/designsystem/src/main/kotlin/com/makisimi/core/designsystem/theme/Palette.kt`, `core/designsystem/src/main/kotlin/com/makisimi/core/designsystem/theme/ColorSchemes.kt`, `core/designsystem/src/main/kotlin/com/makisimi/core/designsystem/theme/Tokens.kt`, `core/designsystem/src/main/kotlin/com/makisimi/core/designsystem/theme/Typography.kt`, `core/designsystem/src/main/kotlin/com/makisimi/core/designsystem/theme/Shapes.kt`, `core/designsystem/src/main/kotlin/com/makisimi/core/designsystem/theme/MakiTheme.kt`, `core/designsystem/src/main/kotlin/com/makisimi/core/designsystem/MakiPreviews.kt`, `core/designsystem/src/test/kotlin/com/makisimi/core/designsystem/theme/MakiThemeContrastTest.kt`
  - Hecho cuando: `./gradlew :core:designsystem:test` pasa con «cada par de color y su on-color cumple 4,5:1 en claro y en oscuro» sobre la paleta turquesa y naranja (primario, acento, superficie, fondo, error, éxito, advertencia)

- [x] **T25** Componentes Maki usados en 001 y check_design_tokens.py
  - Requisitos: RF-013, P5
  - Archivos: `core/designsystem/src/main/kotlin/com/makisimi/core/designsystem/components/MakiButton.kt`, `core/designsystem/src/main/kotlin/com/makisimi/core/designsystem/components/MakiNavigationBar.kt`, `core/designsystem/src/main/kotlin/com/makisimi/core/designsystem/components/MakiTag.kt`, `core/designsystem/src/main/kotlin/com/makisimi/core/designsystem/components/MakiLoadingIndicator.kt`, `core/designsystem/src/main/kotlin/com/makisimi/core/designsystem/components/MakiStateMessage.kt`, `tools/check_design_tokens.py`, `tools/tests/test_checks.py`, `tools/tests/fixtures/designtokens/`
  - Hecho cuando: `./gradlew :core:designsystem:assembleDebug` pasa con vistas previas en claro, oscuro y fuente grande de cada componente; `python tools/check_design_tokens.py` termina con 0 y su fixture «un Color(0x…) en una pantalla termina con 1» pasa

- [x] **T26** core:ui: efectos, hueco del avatar, superficie simulada e insignia de entorno
  - Requisitos: RF-008, RF-011, P2, P3, D-04
  - Archivos: `core/ui/build.gradle.kts`, `core/ui/src/main/kotlin/com/makisimi/core/ui/ObserveEffects.kt`, `core/ui/src/main/kotlin/com/makisimi/core/ui/avatar/AvatarSurface.kt`, `core/ui/src/main/kotlin/com/makisimi/core/ui/avatar/SimulatedAvatarSurface.kt`, `core/ui/src/main/kotlin/com/makisimi/core/ui/EnvironmentBadge.kt`, `core/ui/src/main/res/values/strings.xml`
  - Hecho cuando: `./gradlew :core:ui:assembleDebug` pasa con `LocalAvatarSurface` cuyo valor por defecto es `SimulatedAvatarSurface(SignAvatarState(), Engine.Mock)`, la superficie simulada muestra silueta, etiqueta «Simulado», glosa en curso, velocidad, encuadre y fondo, y `python tools/check_design_tokens.py` sigue en 0

## Fase 6: Presentación y app

- [x] **T27** [P] Presentación del escenario del avatar
  - Requisitos: RF-001, RF-002, RF-003
  - Archivos: `feature/stage/presentation/build.gradle.kts`, `feature/stage/presentation/src/main/kotlin/com/makisimi/feature/stage/presentation/StageContract.kt`, `feature/stage/presentation/src/main/kotlin/com/makisimi/feature/stage/presentation/StageViewModel.kt`, `feature/stage/presentation/src/main/kotlin/com/makisimi/feature/stage/presentation/StageRoute.kt`, `feature/stage/presentation/src/main/kotlin/com/makisimi/feature/stage/presentation/StageScreen.kt`, `feature/stage/presentation/src/main/kotlin/com/makisimi/feature/stage/presentation/StageModule.kt`, `feature/stage/presentation/src/main/res/values/strings.xml`, `feature/stage/presentation/src/test/kotlin/com/makisimi/feature/stage/presentation/StageViewModelTest.kt`
  - Hecho cuando: `./gradlew :feature:stage:presentation:test` pasa con «muestra listo cuando el motor avisa», «un fallo del motor muestra el estado de error» y «reintentar pasa de error a cargando»; la `StageScreen` pinta siempre `AvatarSurface` y tiene vistas previas de los tres estados

- [x] **T28** [P] Contrato, ViewModel y StoreLink de la puerta de entrada
  - Requisitos: RF-006, RF-007, RF-019, RF-020, RF-024, RF-025
  - Archivos: `feature/launch/presentation/build.gradle.kts`, `feature/launch/presentation/src/main/kotlin/com/makisimi/feature/launch/presentation/LaunchContract.kt`, `feature/launch/presentation/src/main/kotlin/com/makisimi/feature/launch/presentation/LaunchViewModel.kt`, `feature/launch/presentation/src/main/kotlin/com/makisimi/feature/launch/presentation/StoreLink.kt`, `feature/launch/presentation/src/test/kotlin/com/makisimi/feature/launch/presentation/LaunchViewModelTest.kt`, `feature/launch/presentation/src/test/kotlin/com/makisimi/feature/launch/presentation/StoreLinkTest.kt`
  - Hecho cuando: `./gradlew :feature:launch:presentation:test` pasa con «preferencia sistema sigue el modo del dispositivo», «aplica la preferencia clara con el sistema en oscuro», «primer arranque no envía apertura», «con consentimiento registra apertura con qa, real y oscuro», «preferencia sistema y dispositivo oscuro → apertura con tema oscuro», «la apertura se registra una sola vez», «fallo remoto no produce efecto ni cambia la puerta», «UpdateClicked emite OpenStore con el id de producción», «con UpdateRequired también se pide la configuración», «con tienda devuelve market://» y «sin tienda devuelve la URL web»

- [x] **T29** Route de la puerta de entrada y pantalla de actualización obligatoria
  - Requisitos: RF-006, RF-025
  - Archivos: `feature/launch/presentation/src/main/kotlin/com/makisimi/feature/launch/presentation/LaunchRoute.kt`, `feature/launch/presentation/src/main/kotlin/com/makisimi/feature/launch/presentation/UpdateRequiredScreen.kt`, `feature/launch/presentation/src/main/kotlin/com/makisimi/feature/launch/presentation/LaunchModule.kt`, `feature/launch/presentation/src/main/res/values/strings.xml`
  - Hecho cuando: `./gradlew :feature:launch:presentation:assembleDebug` pasa con `LaunchRoute(content, marketAvailable, openStore)` que envía `SystemDarkModeChanged`, aplica `MakiTheme(darkTheme = state.resolvedTheme?.let { it == Dark } ?: isSystemInDarkTheme())` y muestra `UpdateRequiredScreen` con texto local; `python tools/check_design_tokens.py` sigue en 0

- [x] **T30** Composition root: Application, módulos Koin, EngineBindings por flavor y MainActivity
  - Requisitos: RF-004, RF-005, RF-010, RF-011, RF-016, D-06, D-10
  - Archivos: `app/build.gradle.kts`, `app/src/main/kotlin/com/makisimi/app/MakiSimiApplication.kt`, `app/src/main/kotlin/com/makisimi/app/di/AppModule.kt`, `app/src/main/kotlin/com/makisimi/app/engine/EngineHost.kt`, `app/src/mock/kotlin/com/makisimi/app/engine/EngineBindings.kt`, `app/src/unity/kotlin/com/makisimi/app/engine/EngineBindings.kt`, `app/src/main/kotlin/com/makisimi/app/MainActivity.kt`, `app/src/test/kotlin/com/makisimi/app/KoinGraphTest.kt`
  - Hecho cuando: `./gradlew :app:testMockDevDebugUnitTest` pasa con `KoinGraphTest` (`Module.verify()` de todos los módulos con `AppInfo` y `FirebaseAvailability` falsos), `./gradlew :app:assembleMockDevDebug :app:assembleUnityDevDebug` pasa, `SpikeDependencies.kt` está borrado y `MainActivity` invoca `EngineHost.onDestroy(isFinishing)`

- [x] **T31** MainScaffold con escenario, navegación tipada e insignia de entorno
  - Requisitos: RF-001, RF-011
  - Archivos: `app/src/main/kotlin/com/makisimi/app/ui/MainScaffold.kt`, `app/src/main/kotlin/com/makisimi/app/navigation/MainNavHost.kt`, `app/src/main/kotlin/com/makisimi/app/navigation/Routes.kt`, `app/src/main/kotlin/com/makisimi/app/ui/PlaceholderScreen.kt`, `app/src/main/res/values/strings.xml`
  - Hecho cuando: `./gradlew :app:installMockDevDebug` y `adb shell am start -W -n com.makisimi.app.dev/com.makisimi.app.MainActivity` arrancan la app con el escenario (avatar simulado) encima de las secciones Traductor, Catálogo y Ajustes y la insignia `dev · simulado · 1.0.0 (1)` visible

- [x] **T32** Manifiesto, recursos por entorno, copias de seguridad, red y ajuste de audit_security.py
  - Requisitos: RF-005, RF-010, RF-019, P8
  - Archivos: `app/src/main/AndroidManifest.xml`, `app/src/main/res/xml/network_security_config.xml`, `app/src/main/res/xml/backup_rules.xml`, `app/src/main/res/xml/data_extraction_rules.xml`, `app/src/main/res/mipmap-anydpi-v26/ic_launcher.xml`, `app/src/main/res/drawable/ic_launcher_foreground.xml`, `app/src/dev/res/values/colors.xml`, `app/src/dev/res/drawable/ic_launcher_badge.xml`, `app/src/qa/res/values/colors.xml`, `app/src/qa/res/drawable/ic_launcher_badge.xml`, `app/src/prod/res/values/colors.xml`, `.claude/skills/android-security/scripts/audit_security.py`, `.claude/skills/android-security/SKILL.md`
  - Hecho cuando: `python .claude/skills/android-security/scripts/audit_security.py .` termina con 0 errores (SEC031 reconoce `optimization { enable = true }` en `build-logic`; `core/unity/` excluido); el manifiesto fusionado `app/build/intermediates/merged_manifests/mockDevDebug/AndroidManifest.xml` tiene `configChanges` completo, `firebase_analytics_collection_enabled` y `google_analytics_adid_collection_enabled` en `false`, solo `MainActivity` exportada y los permisos `INTERNET`, `ACCESS_NETWORK_STATE` y `WAKE_LOCK` sin `AD_ID`

## Fase 7: Comprobaciones, ganchos y pruebas de build

- [x] **T33** check_forbidden_imports.py y ajuste de audit_modules.py para módulos externos
  - Requisitos: RF-013, P1, P2, P3, P6, D-17, D-22
  - Archivos: `tools/check_forbidden_imports.py`, `.claude/skills/android-architecture/scripts/audit_modules.py`, `.claude/skills/android-architecture/SKILL.md`, `tools/tests/test_checks.py`, `tools/tests/fixtures/imports/`, `tools/tests/fixtures/modules/`
  - Hecho cuando: `python tools/check_forbidden_imports.py` y `python .claude/skills/android-architecture/scripts/audit_modules.py .` terminan con 0 errores y 0 avisos en el clon con y sin el módulo Unity; las fixtures «import com.unity3d fuera de core/signavatar termina con 1», «import android.util.Log fuera de LogcatAppLogger termina con 1», «un archivo .java del módulo Unity no cuenta» y «una feature que depende de otra feature termina con 1» pasan

- [x] **T34** [P] Gancho de commit convencional e instalador de ganchos
  - Requisitos: RF-013, P10
  - Archivos: `tools/check_commit_message.py`, `.githooks/commit-msg`, `scripts/install_hooks.py`, `tools/tests/test_checks.py`, `tools/tests/fixtures/commits/`
  - Hecho cuando: la fixture «un mensaje sin tipo termina con 1» pasa y «feat(translate)!: …» se acepta; `python scripts/install_hooks.py` deja `git config core.hooksPath` en `.githooks` y un `git commit -m "mal mensaje" --allow-empty` queda rechazado (se deshace después)

- [x] **T35** Pruebas de build con TestKit para flavors y guardia
  - Requisitos: RF-010, RF-012, RF-015, RNF-006
  - Archivos: `build-logic/convention/build.gradle.kts`, `build-logic/convention/src/test/kotlin/FlavorsBuildTest.kt`, `build-logic/convention/src/test/kotlin/UnityGuardBuildTest.kt`, `build-logic/convention/src/test/resources/`
  - Hecho cuando: `./gradlew -p build-logic test` pasa en menos de 3 minutos con «las 12 variantes tienen el id, el app_name y el BuildConfig esperados» (vía `makisimiVariants`), «sin módulo Unity, help falla con el mensaje que nombra scripts/sync_unity.py» y «sin módulo Unity, las variantes unity* desaparecen y assembleMockDevDebug existe»

- [x] **T36** Verificación de dependencias de Gradle
  - Requisitos: P7
  - Archivos: `gradle/verification-metadata.xml`, `docs/arquitectura.md`
  - Hecho cuando: `./gradlew --write-verification-metadata sha256 help` se ejecuta con `app/google-services.json` presente y el módulo Unity sincronizado, el archivo queda versionado y `./gradlew :app:assembleMockDevDebug :app:assembleUnityDevDebug` pasa con la verificación activa

- [x] **T37** [P] Plantilla de google-services.json, documentación de Firebase y comprobación condicional
  - Requisitos: RF-012, RF-017, D-06
  - Archivos: `app/google-services.json.example`, `docs/firebase.md`
  - Hecho cuando: `./gradlew :app:assembleMockDevDebug` pasa tanto con `app/google-services.json` presente (plugins aplicados: aparece la tarea `processMockDevDebugGoogleServices`) como ausente (no aparece), y `docs/firebase.md` lista las cuatro claves remotas, el evento `app_opened`, las claves de contexto y la lista de permisos esperada

## Fase 8: Pruebas instrumentadas, documentación y cierre

- [x] **T38** Pruebas instrumentadas de arranque, insignia, actualización y preferencias
  - Requisitos: RF-001, RF-002, RF-007, RF-008, RF-011, RF-025
  - Archivos: `app/src/androidTest/kotlin/com/makisimi/app/MainActivityMockTest.kt`, `app/src/androidTest/kotlin/com/makisimi/app/EnvironmentBadgeTest.kt`, `app/src/androidTest/kotlin/com/makisimi/app/UpdateRequiredScreenTest.kt`, `app/src/androidTest/kotlin/com/makisimi/app/UserPreferencesDataStoreTest.kt`
  - Hecho cuando: `./gradlew :app:connectedMockDevDebugAndroidTest` pasa en el emulador con «la superficie es visible y pasa de cargando a listo con la etiqueta Simulado», «la insignia aparece en dev y qa y no en prod», «el botón Actualizar invoca openStore» y «el tema persiste en DataStore»

- [x] **T39** Pruebas instrumentadas de rotación, modo oscuro y fuente grande
  - Requisitos: RF-005, RF-006, RNF-004
  - Archivos: `app/src/androidTest/kotlin/com/makisimi/app/RotationTest.kt`, `app/src/androidTest/kotlin/com/makisimi/app/UiModeTest.kt`, `app/src/androidTest/kotlin/com/makisimi/app/FontScaleTest.kt`
  - Hecho cuando: `./gradlew :app:connectedMockDevDebugAndroidTest` pasa además con «al girar con requestedOrientation la superficie sigue y ready se emite una vez», «setApplicationNightMode recompone en oscuro y el escenario conserva su estado» y «con fontScale 2 ningún texto de la pantalla principal queda recortado»

- [x] **T40** Documentación de arquitectura y Unity, y comandos de AGENTS.md comprobados
  - Requisitos: P10, RF-014
  - Archivos: `docs/arquitectura.md`, `docs/unity.md`, `core/unity/README.md`, `AGENTS.md`
  - Hecho cuando: cada comando de la sección «Comandos» de `AGENTS.md` termina con 0 (salida pegada en el commit), la nota «pendientes de comprobar» desaparece, y `python .claude/skills/sdd-workflow/scripts/validate.py` termina sin errores

- [x] **T41** Ejecutar la suite completa y todas las comprobaciones
  - Requisitos: RF-012, RF-013, RNF-006, P1, P2, P3, P5, P6, P7, P8, P9, P10
  - Archivos: —
  - Hecho cuando: `./gradlew test lint detekt`, `./gradlew -p build-logic test`, `python -m unittest discover -s tools/tests`, `python tools/check_versions.py`, `python tools/check_design_tokens.py`, `python tools/check_remote_config.py`, `python tools/check_forbidden_imports.py`, `python .claude/skills/android-architecture/scripts/audit_modules.py .` y `python .claude/skills/android-security/scripts/audit_security.py .` terminan todos con 0, y `./gradlew test` dura menos de 3 minutos

- [x] **T42** Pruebas manuales con el motor real y medición de los requisitos no funcionales
  - Requisitos: RF-004, RF-016, RF-017, RF-022, RNF-001, RNF-002, RNF-003, RNF-005
  - Archivos: `specs/001-cimientos-del-proyecto/evidencia.md`
  - Hecho cuando: `evidencia.md` recoge, con salida de comandos o capturas, que en un Motorola con Android 15 la variante `unityDevDebug` muestra a Lucía en menos de 8 s sobre el fondo de la app y conserva el estado tras pasar a segundo plano; que un fallo forzado en `dev` aparece en Crashlytics con `environment`, `engine` y `version_code`; que el primer arranque en modo avión funciona con los valores por defecto; `adb shell am start -W` por debajo de 2 s en `mockDevDebug`; los tamaños de `assembleMockDevDebug` y de `bundleUnityProdRelease` medido con bundletool; y la revisión de `AnalyticsEvent` y de las llamadas a `AppLogger.error` sin datos del usuario

- [x] **T43** Velo del fondo del tema sobre la superficie mientras el motor carga o falla (A-12, tras el cierre de 002)
  - Requisitos: RF-002, RF-003, RF-016
  - Archivos: `feature/stage/presentation/src/main/kotlin/com/makisimi/feature/stage/presentation/StageScreen.kt`, `app/src/androidTest/kotlin/com/makisimi/app/StageScreenTest.kt`, `app/src/androidTest/kotlin/com/makisimi/app/MainActivityMockTest.kt`, `specs/002-traductor/plan.md`, `docs/unity.md`
  - Hecho cuando: `StageScreenTest` comprueba que el velo cubre la superficie cargando y en error y desaparece al quedar listo; `MainActivityMockTest` lo ve retirarse con el motor simulado; y en el moto g84 el arranque en frío de `unityDevDebug` no muestra negro ni gris detrás de «Preparando el avatar…» (captura del escenario en «cargando» tras reinstalar, con la medición de píxeles oscuros en `evidencia.md`, y al quedar listo)

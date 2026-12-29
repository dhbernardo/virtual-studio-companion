# Plan técnico 001: Cimientos del proyecto

> **Estado:** Aprobado
> **Especificación:** [spec.md](spec.md) · **Constitución:** `docs/constitution.md` (v1.0.2)

<!-- Cómo se construye lo que pide spec.md. Sin código de producción: solo diseño y contratos. -->

## 1. Resumen del enfoque

Se crea el proyecto Gradle multimódulo desde cero con plugins de convención en `build-logic` para AGP 9.4.1 (Kotlin integrado), un catálogo de versiones único y dos dimensiones de flavor: `engine` (`mock`, `unity`) y `environment` (`dev`, `qa`, `prod`). El avatar queda detrás del puerto `SignAvatarGateway` de `:core:model`, con dos adaptadores intercambiables por flavor: `:core:signavatar` (módulo Unity exportado) y `:core:signavatar-mock` (motor simulado, Kotlin puro, con los mismos eventos y errores). Las pantallas nunca ven Unity: dibujan el avatar con `AvatarSurface` de `:core:ui`, un hueco que `:app` rellena según el flavor con `UnityAvatarView` o con `SimulatedAvatarSurface`. Dos features pequeñas arrancan la app: `:feature:launch` (tema, consentimiento, configuración remota y actualización obligatoria) y `:feature:stage` (estado del motor: cargando, listo, error con reintento). Firebase (Crashlytics, Analytics, Remote Config) entra por dos puertos (`AnalyticsTracker`, `AppConfigRepository`) más `AppLogger`, con adaptadores que se sustituyen por versiones nulas cuando no hay `google-services.json`, de modo que un clon limpio compila, arranca y pasa las pruebas sin Unity ni Firebase. Las reglas de la constitución se vigilan con los scripts de los skills (dos de ellos ajustados a AGP 9.4 y al módulo generado), cinco comprobaciones propias en `tools/`, dos scripts en `scripts/` y un gancho de commit.

## 2. Componentes existentes a reutilizar

Proyecto nuevo: no hay código de producción. Se reutilizan referencias externas y herramientas ya presentes.

| Componente existente | Ubicación | Para qué se usa aquí |
|----------------------|-----------|----------------------|
| Versiones de AGP, Kotlin, Gradle, Compose BOM y niveles de SDK | `C:/Users/david/AndroidStudioProjects/AppTestVersiones` (`gradle/libs.versions.toml`, `app/build.gradle.kts`, wrapper) | Valores iniciales del catálogo; sintaxis del DSL nuevo (`compileSdk { version = release(37) }`, `optimization { enable }`) |
| Integración Unity que compila (con AGP 9.2.1, Gradle 9.4.1 y configuration cache desactivada; la combinación AGP 9.4.1 + Gradle 9.6 + caché activa se valida en la espiga) | `C:/Users/david/AndroidStudioProjects/testunity` | Propiedades `unity.androidNdkPath` y `unity.androidSdkPath` que exige `buildIl2Cpp`, `packaging { jniLibs { pickFirsts } }`, `abiFilters`, forma del `unityLibrary/build.gradle` autocontenido |
| Puerto, modelos y adaptador Kotlin de referencia (Hilt) | repositorio Rimaq, `docs/android/kotlin/` | Base de `SignAvatarModels.kt`, `SignAvatarGateway.kt`, `UnitySignAvatarGateway`, `SignAvatarJson`, `SignAvatarReceiver`, `UnityPlayerHolder`, `UnityAvatarView`; se portan a Koin y kotlinx.serialization y se les quita todo tipo de Unity de la API pública |
| Contrato de la API v2 del avatar | Rimaq/docs/android/api-android.md` | Órdenes, eventos, códigos de error y secuencia de `Play` que debe reproducir el motor simulado |
| Guía de integración Android | Rimaq/docs/android/android-integration.md` | Exportación, `UnityPlayerForActivityOrService`, `configChanges`, problemas conocidos (`hardwareAccelerated`, `libc++_shared.so`, fondo transparente) |
| `unity-classes.jar` (183 KB, 130 clases) | `makisimi-android-export/unityLibrary/libs/` | Compilar y probar `:core:signavatar` sin el módulo entero (D-02) |
| Plugins de convención, catálogo y reglas de módulos | `.claude/skills/android-architecture/references/build-logic.md`, `scripts/audit_modules.py` | Estructura de `build-logic`; auditoría MOD001 a MOD005 (con el ajuste para módulos generados, D-17) |
| Patrón MVI, `ObserveEffects`, vistas previas | `.claude/skills/android-mvi-compose/references/` | Contratos y ViewModels de `launch` y `stage` |
| Tokens, tema y componentes | `.claude/skills/android-design-system/references/` | `MakiTheme`, `MakiExtendedColors`, `MakiSpacing`, componentes `Maki*` |
| Endurecimiento y auditoría de seguridad | `.claude/skills/android-security/references/hardening.md`, `scripts/audit_security.py` | Manifiesto, `network_security_config`, reglas de copia de seguridad, R8 (SEC031 ajustado al DSL de AGP 9.3+; `core/unity/` excluido) |
| Scripts SDD | `.claude/skills/sdd-workflow/scripts/` | `validate.py` en el gancho y en «Antes de terminar» |
| `.gitignore` y `.gitattributes` del repositorio | raíz | Ya ignoran `core/unity/unityLibrary/` y `google-services.json`; se corrige el comentario que cita el script antiguo |

## 3. Diseño

```text
maki_simi/
├── .gitignore                                (modificado) comentario: el módulo se trae con scripts/sync_unity.py
├── settings.gradle.kts                       (nuevo) includeBuild("build-logic"); módulos; :core:unity solo si existe core/unity/unityLibrary/build.gradle
├── build.gradle.kts                          (nuevo) plugins apply false; detekt; para :core:unity (si existe): tasks.configureEach { if (name == "buildIl2Cpp")
│                                                      notCompatibleWithConfigurationCache(...) } y propiedades unity.androidSdkPath / unity.androidNdkPath
│                                                      derivadas (sdk.dir de local.properties; ndkPath leído de su build.gradle) salvo que ya vengan definidas
├── gradle.properties                         (nuevo) configuration cache y build cache activas, paralelo, jvmargs; sin rutas de máquina
├── gradle/libs.versions.toml                 (nuevo) única fuente de versiones
├── gradle/verification-metadata.xml          (nuevo) sumas sha256 de dependencias
├── gradle/wrapper/                           (nuevo) Gradle 9.6.0
├── config/detekt/detekt.yml                  (nuevo) TooGenericExceptionCaught, SwallowedException, PrintStackTrace y formato (reglas sin resolución de tipos;
│                                                      ForbiddenMethodCall no corre en la tarea detekt plana: android.util.Log lo vigila check_forbidden_imports.py)
├── .githooks/commit-msg                      (nuevo) sh que llama a tools/check_commit_message.py
├── scripts/
│   ├── sync_unity.py                         (nuevo) RF-014: copia espejo de unityLibrary conservando build/; refresca core/signavatar/libs/unity-classes.jar
│   │                                           y avisa si cambió; comprueba ndkPath del build.gradle y las propiedades unity.* efectivas
│   └── install_hooks.py                      (nuevo) git config core.hooksPath .githooks
├── tools/
│   ├── check_versions.py                     (nuevo) P7: coordenadas "g:a:v", version = "…" y version "…" fuera de gradle/libs.versions.toml, incluido settings.gradle.kts
│   │                                           y build-logic; excluye las fixtures de src/test
│   ├── check_design_tokens.py                (nuevo) P5: literales Color(0x / .dp / .sp fuera de core/designsystem y de funciones @Preview
│   ├── check_remote_config.py                (nuevo) P9: RemoteConfigKey == remote_config_defaults.xml (claves y valores) y ninguna lectura
│   │                                           getString/getBoolean/getLong("…") con clave literal fuera de RemoteConfigKey
│   ├── check_forbidden_imports.py            (nuevo) P3 y P6: import com.unity3d solo bajo core/signavatar/; import android.util.Log solo en
│   │                                           core/analytics/**/LogcatAppLogger.kt; recorre *.kt y *.java excluyendo core/unity/, build/ y .gradle/ (fixture negativa)
│   ├── check_commit_message.py               (nuevo) P10: type(scope)!?: subject ≤ 72; tipos de git-conventions
│   └── tests/
│       ├── test_checks.py                    (nuevo) RF-013: una fixture por violación → código 1 con archivo y regla
│       └── test_sync_unity.py                (nuevo) RF-014 con carpetas temporales
├── .claude/skills/android-architecture/scripts/audit_modules.py   (modificado, D-17) módulo externo = el que settings.gradle.kts remapea con projectDir a una
│                                                                    carpeta sin build.gradle.kts (exista o no): sin MOD004, y depender de él desde un adaptador no es
│                                                                    aviso; desde una feature sigue siendo error
├── .claude/skills/android-security/scripts/audit_security.py      (modificado) SEC031 acepta optimization { enable = true } en app/build.gradle.kts
│                                                                    o en build-logic/**/*.kt que aplique com.android.application; excluye core/unity/ (módulo generado)
├── build-logic/
│   ├── settings.gradle.kts                   (nuevo) catálogo compartido
│   └── convention/
│       ├── build.gradle.kts                  (nuevo) kotlin-dsl; AGP, Kotlin y Compose como implementation (TestKit los necesita en el classpath); registra los plugins makisimi.*
│       ├── src/main/kotlin/
│       │   ├── com/makisimi/buildlogic/ProjectExtensions.kt      libs, intVersion, configureJvm17 (compileOptions 17 + jvmTarget 17, sin toolchain),
│       │   │                                                       explicitApiStrict, hasUnityModule(), hasGoogleServices()
│       │   ├── AndroidApplicationConventionPlugin.kt            makisimi.android.application: SDKs, versionCode/versionName del catálogo, flavors (D-01) y BuildConfig,
│       │   │                                                       release { optimization { enable = true } }, tarea de diagnóstico makisimiVariants,
│       │   │                                                       plugins google-services y crashlytics si hay google-services.json (D-06), guardia Unity (RF-015)
│       │   ├── AndroidLibraryConventionPlugin.kt                makisimi.android.library
│       │   ├── AndroidLibraryComposeConventionPlugin.kt         makisimi.android.library.compose: BOM, bundle compose, tooling
│       │   ├── AndroidFeatureConventionPlugin.kt                makisimi.android.feature: compose + koin + core:model/common/designsystem/ui + testing
│       │   └── JvmLibraryConventionPlugin.kt                    makisimi.jvm.library: kotlin-jvm, JVM 17, explicitApi, junit4 + coroutines-test + turbine
│       └── src/test/kotlin/                  FlavorsBuildTest, UnityGuardBuildTest (Gradle TestKit sobre un proyecto temporal con copia del catálogo y
│                                                   sdk.dir tomado de local.properties o ANDROID_HOME)
├── app/
│   ├── build.gradle.kts                      (nuevo) solo: alias makisimi.android.application, namespace, dependencias (unityImplementation / mockImplementation)
│   ├── google-services.json.example          (nuevo) plantilla con las tres apps; el real está ignorado por git
│   └── src/
│       ├── main/AndroidManifest.xml          Application; MainActivity (exported, configChanges, launchMode singleTask); network config; backups; revisada por la 005 (D-19): google_analytics_automatic_screen_reporting_enabled=false;
│       │                                       meta-data firebase_analytics_collection_enabled=false y google_analytics_adid_collection_enabled=false (D-18);
│       │                                       quita el permiso com.google.android.gms.permission.AD_ID que fusiona Firebase (tools:node="remove")
│       ├── main/keepRules/makisimi.keep      -keepattributes SourceFile,LineNumberTable; -renamesourcefileattribute; quitar Log.v/d/i (constitución 1.0.1, P8)
│       ├── main/kotlin/com/makisimi/app/
│       │   ├── MakiSimiApplication.kt        startKoin(appModule + engineModule + adaptadores + features)
│       │   ├── MainActivity.kt               splash, edge-to-edge, EngineHost del flavor, CompositionLocalProvider(LocalAvatarSurface), LaunchRoute(marketAvailable, openStore) { MainScaffold }. Revisada por la 005 (D-09): observa el tema efectivo de `LaunchUiState` y vuelve a fijar las barras del sistema con él
│       │   ├── di/AppModule.kt               AppInfo (BuildConfig), DispatcherProvider, CoroutineScope de aplicación (named("appScope")), RemoteConfigPolicy,
│       │   │                                   FirebaseAvailability
│       │   ├── engine/EngineHost.kt          interfaz: onCreate(activity), onResume(), onPause(), onDestroy(isFinishing)   (sin tipos de Unity)
│       │   ├── navigation/MainNavHost.kt     rutas tipadas Translator, Catalog, Settings (marcadores «próximamente»)
│       │   └── ui/MainScaffold.kt            StageRoute arriba (en Translator y Catalog) + NavHost + MakiNavigationBar + EnvironmentBadge
│       ├── main/res/                         strings (es), xml/network_security_config, xml/backup_rules, xml/data_extraction_rules, mipmap adaptativo
│       ├── mock/kotlin/com/makisimi/app/engine/EngineBindings.kt    engineModule = mockEngineModule; avatarSurface = { SimulatedAvatarSurface(estado del gateway) };
│       │                                                              EngineHost nulo
│       ├── unity/kotlin/com/makisimi/app/engine/EngineBindings.kt   engineModule = unityEngineModule; avatarSurface = { UnityAvatarView(holder) };
│       │                                                              UnityEngineHost(holder: UnityPlayerHolder) → create/onResume/onPause y destroy solo si isFinishing
│       ├── unity/AndroidManifest.xml         quita UnityPlayerActivity (tools:node="remove"), reemplaza appCategory
│       ├── dev/res/   qa/res/   prod/res/    app_name, color e insignia del ícono por entorno
│       ├── test/kotlin/                      KoinGraphTest: Module.verify() de todos los módulos con AppInfo y FirebaseAvailability falsos
│       └── androidTest/kotlin/               MainActivityMockTest (superficie, cargando → listo, etiqueta «Simulado»), RotationTest, EnvironmentBadgeTest,
│                                               UpdateRequiredScreenTest (el botón invoca openStore), UserPreferencesDataStoreTest, FontScaleTest, UiModeTest
├── core/
│   ├── common/                               (nuevo, JVM) AppResult, DispatcherProvider
│   ├── model/                                (nuevo, JVM) modelos y TODOS los puertos (§5), incluido AppLogger
│   ├── designsystem/                         (nuevo, Compose) Palette (internal), MakiColorScheme claro/oscuro, MakiExtendedColors, MakiSpacing, MakiTypography,
│   │                                           MakiShapes, MakiTheme, MakiButton, MakiNavigationBar, MakiTag, MakiLoadingIndicator, MakiStateMessage
│   │                                           (solo lo que usan StageScreen, UpdateRequiredScreen y MainScaffold), MakiPreviews; MakiThemeContrastTest
│   ├── ui/                                   (nuevo, Compose) ObserveEffects; LocalAvatarSurface + AvatarSurface; SimulatedAvatarSurface(state, engine):
│   │                                           silueta con tokens, etiqueta «Simulado», glosa o letra en curso, velocidad, encuadre y fondo (A-05);
│   │                                           es también el valor por defecto del hueco para vistas previas; EnvironmentBadge(AppInfo)
│   ├── testing/                              (nuevo, JVM) FakeSignAvatarGateway, FakeUserPreferencesRepository, FakeAnalyticsTracker, FakeAppLogger,
│   │                                           FakeAppConfigRepository, TestDispatcherProvider, MainDispatcherRule
│   ├── datastore/                            (nuevo) DataStoreUserPreferencesRepository + datastoreModule
│   ├── analytics/                            (nuevo) FirebaseAnalyticsTracker, NoOpAnalyticsTracker, CrashlyticsAppLogger, LogcatAppLogger + analyticsModule
│   ├── remoteconfig/                         (nuevo) RemoteConfigKey (clave, tipo, valor por defecto, rango), AppConfigParser (puro), FirebaseAppConfigRepository,
│   │                                           DefaultsAppConfigRepository, res/xml/remote_config_defaults.xml + remoteConfigModule
│   ├── signavatar/                           (nuevo, makisimi.android.library.compose) adaptador Unity: libs/unity-classes.jar (compileOnly + testRuntimeOnly), consumer-rules.pro,
│   │                                           com/makisimi/app/SignAvatarReceiver.kt (paquete fijo), protocol/ (SignAvatarCommand, SignAvatarEventJson,
│   │                                           SignAvatarStateReducer; sin imports de Unity), UnitySignAvatarGateway (UnityMessenger inyectable),
│   │                                           UnityPlayerHandle + UnityPlayerFactory (internal), UnityPlayerHolder (constructor internal; API sin tipos Unity),
│   │                                           UnityAvatarView(holder), unityEngineModule
│   ├── signavatar-mock/                      (nuevo, JVM, con koin-core) SimulatedSignAvatarGateway(scope, dispatchers), MockVocabulary, mockEngineModule
│   └── unity/
│       ├── README.md                         (nuevo) qué es, cómo se trae, por qué no se versiona
│       └── unityLibrary/                     (ignorado) módulo exportado por Unity; incluido como :core:unity solo si existe
├── feature/
│   ├── launch/domain/                        (nuevo, JVM) ObserveThemeUseCase, ResolveStartupUseCase, RefreshAppConfigUseCase, ApplyAnalyticsConsentUseCase,
│   │                                           TrackAppOpenedUseCase, RegisterCrashContextUseCase + launchDomainModule
│   ├── launch/presentation/                  (nuevo) LaunchContract, LaunchViewModel, LaunchRoute(content, marketAvailable, openStore), StoreLink (función pura: market:// o URL web),
│   │                                           UpdateRequiredScreen + launchModule
│   ├── stage/domain/                         (nuevo, JVM) ObserveEngineStatusUseCase (15 s) + stageDomainModule (RetryEngineUseCase retirado en la certificación, H-07)
│   └── stage/presentation/                   (nuevo) StageContract, StageViewModel, StageRoute, StageScreen (AvatarSurface + capas) + stageModule
└── docs/
    ├── arquitectura.md                       (nuevo) mapa de módulos, reglas, Koin, flavors, dónde va cada cosa
    ├── unity.md                              (nuevo) exportar, sincronizar, propiedades de NDK/SDK, problemas típicos
    └── firebase.md                           (nuevo) proyecto único con tres apps, google-services.json, claves de Remote Config, eventos permitidos
```

Responsabilidades y relaciones:

- **`build-logic`** fija compileSdk/targetSdk 37, minSdk 26, bytecode JVM 17 (sin toolchain: Gradle corre con el JDK de Android Studio, 17 o superior), `versionCode` y `versionName` leídos del catálogo (`app-version-code` = 1, `app-version-name` = 1.0.0), `-Xexplicit-api=strict` en librerías, Compose, Koin y las dependencias comunes de una feature. Sus pruebas TestKit necesitan AGP y Kotlin como `implementation` del módulo `convention`, un proyecto temporal con copia del catálogo y el `sdk.dir` de `local.properties` o `ANDROID_HOME`. Ningún módulo configura `android {}` más allá de `namespace` (P7): flavors, `BuildConfig`, R8 (`release { optimization { enable = true } }`, que optimiza código y recursos con las reglas por defecto de AGP 9.3+; las propias van en `app/src/main/keepRules/makisimi.keep`), la aplicación condicional de los plugins de Firebase y la guardia de Unity viven en `AndroidApplicationConventionPlugin`. La guardia (RF-015): si no existe `core/unity/unityLibrary/build.gradle`, deshabilita las variantes `unity*` con `androidComponents.beforeVariants` y, si alguna tarea pedida en la línea de órdenes las nombra, falla al configurar con el mensaje `El módulo Unity no está en core/unity/unityLibrary. Ejecuta: python scripts/sync_unity.py <carpeta-de-exportación>`.
- **`:core:model`** declara los puertos (§5), incluido `AppLogger` (P1). Los casos de uso de `launch` y `stage` solo hablan con ellos.
- **`:core:signavatar`** compila siempre gracias a `unity-classes.jar` como `compileOnly` (y `testRuntimeOnly`, D-02); en ejecución, `:core:unity` aporta las clases cuando el flavor es `unity` (`runtimeOnly(project(":core:unity"))` solo si el módulo existe). Su API pública no expone ningún tipo de Unity (constructor `internal`, lo crea `unityEngineModule`): `UnityPlayerHolder.create(activity: Activity)` implementa por dentro `IUnityPlayerLifecycleEvents` y guarda un `UnityPlayerHandle` (interfaz `internal` sobre `UnityPlayerForActivityOrService`, creada por `UnityPlayerFactory`); `UnityAvatarView(holder, modifier)` adjunta `handle.view` en un `FrameLayout` y pone la `SurfaceView` translúcida. La carpeta `protocol/` no importa nada de Unity y concentra la lógica probada en JVM: codificar órdenes (`SignAvatarCommand` → nombre de método y argumento), interpretar eventos JSON con kotlinx.serialization, ensamblar trozos del catálogo y reducir eventos a `SignAvatarState`. `UnitySignAvatarGateway` recibe un `UnityMessenger` (`fun interface send(obj, method, arg)`) para poder probarse con uno falso; el real llama a `UnityPlayer.UnitySendMessage`. Las órdenes anteriores a `ready` se encolan (caso límite). `SignAvatarReceiver` sigue en el paquete `com.makisimi.app` que Unity busca por defecto y entrega los JSON al gateway registrado, guardando los que lleguen antes. Nota de implementación (T42): la exportación actual busca primero `com.bernardo.talk.SignAvatarReceiver` y después `<applicationId>.SignAvatarReceiver`, así que `:app` añade puentes `com.makisimi.app.dev.SignAvatarReceiver` y `com.makisimi.app.qa.SignAvatarReceiver` en los source sets `unityDev` y `unityQa` (ver `docs/unity.md`).
- **`:core:signavatar-mock`** es Kotlin puro (`makisimi.jvm.library`): `SimulatedSignAvatarGateway` implementa el puerto con un secuenciador de corrutinas sobre el `CoroutineScope` de aplicación; `play(text)` parte el texto, consulta `MockVocabulary` (alfabeto, dígitos y unas 60 palabras frecuentes del catálogo LSP), emite `Analyzed`, `Started`, un `SpanStarted` por seña o letra con `delay(0,5 s / velocidad)` y `Completed`; valida los argumentos con los mismos códigos de error que el puente (RF-009) y responde a todas las órdenes del puerto según la tabla de §5; encola órdenes hasta su `ready`, que emite 300 ms después de crearse (RF-008); mantiene en `state` velocidad, encuadre, fondo y avatar para que la superficie los muestre (A-05). No dibuja nada: la superficie simulada vive en `:core:ui` (D-03, D-04).
- **`:core:ui`** expone `LocalAvatarSurface` (`ProvidableCompositionLocal<@Composable (Modifier) -> Unit>`) y `AvatarSurface(modifier)` que lo invoca, y `SimulatedAvatarSurface(state: SignAvatarState, engine: Engine, modifier)`: silueta con tokens del tema, etiqueta «Simulado», glosa o letra en curso, velocidad, encuadre y color de fondo. El valor por defecto del hueco es `SimulatedAvatarSurface(SignAvatarState(), Engine.Mock)`, así vistas previas y pruebas tienen la misma superficie que el flavor `mock`. `:app` lo provee por flavor desde `EngineBindings`. Ninguna feature depende de un adaptador (P2, P3).
- **`:feature:stage`**: `ObserveEngineStatusUseCase` lee primero `gateway.state.value.ready` (si ya es verdadero emite `Ready` sin plazo), pide `requestStatus()` al suscribirse, y combina `gateway.state` con un plazo de 15 s y con los errores de arranque (un `SignAvatarEvent.Failed` recibido mientras `state.value.ready` es falso); `StageViewModel` lo traduce a `Loading | Ready | Failed` (nota de certificación, H-07: «Reintentar» solo reinicia la observación, que ya pide el estado; `RetryEngineUseCase` se retiró para no pedirlo dos veces, y `requestStatus()` del gateway Unity sale sin esperar a `ready` para poder recuperar un `ready` perdido, H-02); `StageScreen` pinta `AvatarSurface` siempre (para que Unity se adjunte una sola vez) y encima el indicador, o el estado de error con «Reintentar» (reinicia la observación, que pide el estado y arranca de nuevo el plazo). `MainScaffold` lo coloca encima del `NavHost` en las secciones Traductor y Catálogo (D-05).
- **`:feature:launch`**: `LaunchViewModel` resuelve al arrancar `ResolveStartupUseCase` (activa la configuración pendiente, compara `minVersionCode` con `AppInfo.versionCode`) y expone `Gate.Checking | Ready | UpdateRequired`; **lanza `RefreshAppConfigUseCase` en todo arranque, también con `UpdateRequired`**, para que una versión mínima que baje desbloquee la app en el siguiente arranque (D-19); observa la preferencia de tema y recibe de la Route el modo del sistema (`SystemDarkModeChanged`) para derivar `ResolvedTheme` (D-20); aplica el consentimiento (`ApplyAnalyticsConsentUseCase`: `Granted` → habilitar, `Unknown`/`Denied` → deshabilitar, y al pasar a `Denied` borrar datos); registra `AppOpened(environment, engine, resolvedTheme)` una sola vez, cuando la analítica está activa y el tema efectivo ya se conoce; (revisada por la 005, D-11: solo si la primera lectura del consentimiento al arrancar deja la analítica activa, como dice RF-020; concederla con la app abierta no la registra) fija el contexto de fallos (`RegisterCrashContextUseCase`: `environment`, `engine`, `version_code`). `LaunchRoute(content, openStore)` aplica `MakiTheme(darkTheme = state.resolvedTheme?.let { it == Dark } ?: isSystemInDarkTheme())`, de modo que el primer fotograma ya respeta el modo del dispositivo mientras llega el primer intent, y muestra `UpdateRequiredScreen` (texto local) o el contenido. `UpdateClicked` produce el efecto `OpenStore(storeApplicationId)` con el id de producción (`com.makisimi.app`, constante en `AppInfo`); la Route lo resuelve con `StoreLink.uri(applicationId, marketAvailable): String`, función pura probada en JVM (`market://details?id=…`, o la URL web si no hay tienda: caso límite), y llama al callback `openStore: (String) -> Unit`; `:app` calcula `marketAvailable` una vez (`PackageManager.resolveActivity` sobre un intent `market://`) y se lo pasa a `LaunchRoute` junto con el callback, que lanza el intent.

> **Revisada por la 010 (D-01, 2026-10-24):** la puerta gana la introducción: `ResolveStartupUseCase` lee también `UserPreferencesRepository.onboarding` y devuelve `StartupGate.Onboarding` cuando está pendiente (después de `UpdateRequired`, antes de `Ready`; con `Inherited` escribe `setOnboardingCompleted()` una vez y devuelve `Ready`); `LaunchUiState.Gate` gana `Onboarding`, que `holdsSplash` y `LaunchContent` tratan como `Ready`; `launchDomainModule` registra `ResolveIntroductionInputsUseCase` y `CompleteOnboardingUseCase`, y `launchModule`, `OnboardingViewModel`. `app_opened` sigue su regla: aceptar la analítica en la introducción no la registra en esa sesión. La spec de la 001 no cambia.

- **Analítica y fallos**: el manifiesto desactiva la recogida automática de Firebase Analytics (`firebase_analytics_collection_enabled=false`, `google_analytics_adid_collection_enabled=false`), porque el SDK se inicializa antes de `Application.onCreate` y enviaría `first_open` (RF-019, D-18); solo `ApplyAnalyticsConsentUseCase` la habilita. Crashlytics no depende del consentimiento (A-08). `AppLogger` es el único puerto de registro: `debug` (solo logcat en compilaciones de depuración), `error(component, operation, cause)` (no fatal en Crashlytics sin contenido del usuario, RF-018) y `setContext(key, value)` (claves personalizadas, RF-017). `LogcatAppLogger` es la implementación sin Firebase y el único archivo donde `check_forbidden_imports.py` admite `android.util.Log` (P6, D-22).
- **Configuración remota**: `analyticsModule` y `remoteConfigModule` obtienen `FirebaseAvailability` y `RemoteConfigPolicy` de `appModule` con `get()` y deciden entre la implementación real y la nula. `FirebaseAppConfigRepository` registra `remote_config_defaults.xml` con `setDefaultsAsync` al crearse; `activatePending()` activa lo descargado en el arranque anterior y devuelve la configuración leída con `AppConfigParser`, que distingue clave ausente (valor por defecto, sin registro) de valor inválido (valor por defecto más `AppLogger.error` con la clave, RF-026); `fetch()` respeta `minimumFetchIntervalInSeconds` del entorno (RF-023) y nunca activa (D-07); los fallos se devuelven como `ConfigFetchFailure`, `RefreshAppConfigUseCase` los registra con `debug` y nunca llegan a la interfaz (RF-024).
- **`:core:datastore`**: `DataStoreUserPreferencesRepository` sobre `user_preferences.preferences_pb` con `theme` y `analytics_consent` (RF-007, RF-019, RF-021).
- **`:app`**: composition root. `MakiSimiApplication` arranca Koin con `appModule`, el `engineModule` del flavor y los módulos de adaptadores y features. `MainActivity` crea el `EngineHost` del flavor (el de Unity llama a `UnityPlayerHolder.create(this)` en `onCreate` y le pasa `onResume`/`onPause`/`onDestroy`: RF-004; el de mock no hace nada), provee `LocalAvatarSurface` y declara `configChanges="mcc|mnc|locale|touchscreen|keyboard|keyboardHidden|navigation|orientation|screenLayout|uiMode|screenSize|smallestScreenSize|fontScale|layoutDirection|density"` (la misma lista que el manifiesto exportado por Unity) para no recrearse ante ningún cambio de configuración (RF-005, RF-006); `UnityEngineHost.onDestroy(isFinishing)` destruye el reproductor solo cuando la Activity termina de verdad, nunca por un cambio de configuración. El manifiesto del source set `unity` elimina la `UnityPlayerActivity` que trae el módulo (evita un segundo ícono de inicio y `hardwareAccelerated=false`). Los flavors de entorno fijan `applicationIdSuffix`, `app_name`, el color e insignia del ícono y los `BuildConfig` (RF-010, RF-011); el `versionName` no lleva sufijo porque el entorno ya va en la insignia.
- **Raíz y módulo Unity**: `settings.gradle.kts` incluye `:core:unity` solo si existe su `build.gradle`; el `build.gradle.kts` raíz, en ese caso, marca `buildIl2Cpp` como no compatible con la configuration cache con `tasks.configureEach` (la tarea la registra el Groovy al evaluarse, después de la raíz: D-08) y define como propiedades extra de ese proyecto `unity.androidSdkPath` (desde `sdk.dir` de `local.properties`) y `unity.androidNdkPath` (leído de la línea `ndkPath` de su `build.gradle`) cuando no vienen ya definidas por `~/.gradle/gradle.properties` o `-P`, que es lo que `buildIl2Cpp` consulta con `getProperty` (D-21). `sync_unity.py` comprueba que ese `ndkPath` existe en la máquina y explica cómo resolverlo si no.

## 4. Trazabilidad

| Requisito | Componentes que lo implementan | Prueba que lo demuestra |
|-----------|--------------------------------|-------------------------|
| RF-001 | `MainScaffold`, `StageRoute`/`StageScreen`, `AvatarSurface`, `UnityAvatarView` (fondo translúcido), `ObserveEngineStatusUseCase` | `StageViewModelTest`: «muestra listo cuando el motor avisa»; androidTest `MainActivityMockTest`: la superficie es visible al abrir |
| RF-002 | `ObserveEngineStatusUseCase`, `StageScreen` (capa de carga) | `ObserveEngineStatusUseCaseTest`: «emite cargando hasta el aviso de listo»; `MainActivityMockTest`: indicador visible antes de `ready` |
| RF-003 | `ObserveEngineStatusUseCase` (plazo 15 s, eventos `Failed`), `StageViewModel.retry()` (reinicia la observación), `UnitySignAvatarGateway.requestStatus()` (sale antes de `ready`), `StageScreen` (estado de error) | `ObserveEngineStatusUseCaseTest`: «falla a los 15 s sin aviso» (tiempo virtual), «un error antes de listo emite fallo», «si ya estaba listo emite listo sin plazo», «al suscribirse sin estar listo pide el estado al motor»; `StageViewModelTest`: «un fallo del motor muestra el estado de error», «reintentar pasa de error a cargando y vuelve a pedir el estado»; `UnitySignAvatarGatewayTest`: «requestStatus sale antes de ready y un NOT_READY a GetStatus no es un fallo» |
| RF-004 | `UnityEngineHost` (`onPause`/`onResume` → `UnityPlayerHolder`), `UnityPlayerHandle` | `UnityPlayerHolderTest` con `UnityPlayerHandle` falso: «pausa y reanuda sin destruir», «destruir libera el handle», «no destruye en un cambio de configuración»; manual en certificación con el motor real |
| RF-005 | `configChanges` en el manifiesto, `UnityPlayerHolder` único por proceso, `AvatarSurface` sin `key` de configuración | androidTest `RotationTest` (mock): la superficie sigue y `ready` se emite una vez; manual con el motor real |
| RF-006 | `MakiTheme`, `LaunchRoute` (envía `SystemDarkModeChanged`), `LaunchUiState.resolvedTheme`, tokens claro/oscuro | `LaunchViewModelTest`: «preferencia sistema sigue el modo del dispositivo»; `MakiThemeContrastTest` (AA en ambos esquemas); androidTest `UiModeTest`: cambiar `uiMode` recompone en oscuro y el escenario conserva su estado; vistas previas claro/oscuro |
| RF-007 | `ObserveThemeUseCase`, `DataStoreUserPreferencesRepository`, `LaunchViewModel` | `LaunchViewModelTest`: «aplica la preferencia clara con el sistema en oscuro»; androidTest `UserPreferencesDataStoreTest`: «persiste el tema» |
| RF-008 | `SimulatedSignAvatarGateway`, `MockVocabulary`, `SimulatedAvatarSurface`, `mockEngineModule` | `SimulatedSignAvatarGatewayTest`: «hola david emite análisis, inicio, 6 tramos y fin en 3 s», «avisa listo en menos de 1 s», «el estado refleja velocidad, encuadre y fondo», «playAppend encola y sale tras completar», «stop emite Stopped y vacía la cola», «replay sin frase responde NO_SIGNS», «analyze solo emite análisis», «setAvatar conocido emite AvatarChanged»; `MainActivityMockTest`: la superficie muestra la etiqueta «Simulado» |
| RF-009 | `SimulatedSignAvatarGateway` (validación de argumentos) | `SimulatedSignAvatarGatewayTest`: «velocidad 3,0 responde INVALID_VALUE y conserva 1», «texto vacío responde EMPTY_TEXT», «avatar desconocido responde AVATAR_NOT_FOUND» (el encuadre es un `enum` en el puerto: queda cubierto por construcción; la codificación de su nombre de cable se prueba en `protocol/`) |
| RF-010 | `AndroidApplicationConventionPlugin` (flavors `environment`, `applicationIdSuffix`), `src/dev|qa|prod/res` | `FlavorsBuildTest` (Gradle TestKit): ids `com.makisimi.app`, `.dev`, `.qa` y `app_name` por variante; manual: instalar dev y prod |
| RF-011 | `AppInfo` desde `BuildConfig` (sin sufijo en `versionName`), `EnvironmentBadge` en `MainScaffold` | androidTest `EnvironmentBadgeTest`: visible en dev y qa con el texto `dev · simulado · 1.0.0 (3)`, ausente en prod (vía `AppInfo` falso) |
| RF-012 | `settings.gradle.kts` (inclusión condicional), `:core:signavatar` con `compileOnly` jar, módulos Firebase nulos, guardia que deshabilita `unity*` | Certificación: `./gradlew test`, `./gradlew lint detekt`, `./gradlew :app:assembleMockDevDebug` en un clon sin `core/unity/unityLibrary` ni `google-services.json`; `UnityGuardBuildTest`: «sin módulo, las variantes unity* desaparecen y assembleMockDevDebug existe» (en configuración, sin compilar) |
| RF-013 | `audit_modules.py` (ajustado), `check_forbidden_imports.py`, `check_design_tokens.py`, `check_remote_config.py`, `check_versions.py`, `check_commit_message.py` + gancho, `audit_security.py` (ajustado) | `tools/tests/test_checks.py`: una fixture por violación del esquema de RF-013 (feature→feature con `audit_modules.py`, import Unity e import de `android.util.Log` fuera de su adaptador con `check_forbidden_imports.py`, color literal, clave remota sin default, commit mal formado, versión fuera del catálogo con `check_versions.py`) termina con código 1 y nombra archivo y regla |
| RF-014 | `scripts/sync_unity.py` | `tools/tests/test_sync_unity.py`: con carpetas temporales, «reemplaza entero y conserva build/», «refresca el jar y avisa si cambió», «falla sin tocar nada si falta unityLibrary» |
| RF-015 | Guardia en `AndroidApplicationConventionPlugin` | `UnityGuardBuildTest` (TestKit): sin módulo, `assembleUnityDevDebug` falla al configurar con el mensaje que nombra `scripts/sync_unity.py` |
| RF-016 | `UnitySignAvatarGateway`, `UnityAvatarView`, `UnityPlayerHolder`, `UnityEngineHost`, `src/unity/AndroidManifest.xml` | Manual en certificación con el motor real (Motorola Android 15): Lucía visible en menos de 8 s sobre el fondo de la app; `UnitySignAvatarGatewayTest`: «el evento ready pone ready y vacía la cola» |
| RF-017 | `RegisterCrashContextUseCase` → `AppLogger.setContext` (`environment`, `engine`, `version_code`); `CrashlyticsAppLogger`; plugin de Crashlytics condicional | `RegisterCrashContextUseCaseTest` con `FakeAppLogger`: «fija entorno, motor y versión al arrancar»; manual en certificación: fallo forzado desde la variante dev y comprobación en la consola |
| RF-018 | `AppLogger.error(component, operation, cause)`; `UnitySignAvatarGateway.dispatch` ante JSON inválido | `UnitySignAvatarGatewayTest`: «un evento ilegible registra un error con el tipo y no interrumpe»; `FakeAppLogger` comprueba que no se incluye el contenido |
| RF-019 | Meta-data del manifiesto que desactiva la recogida automática (D-18), `AnalyticsConsent.Unknown` por defecto en DataStore, `ApplyAnalyticsConsentUseCase` → `setCollectionEnabled(false)` | `ApplyAnalyticsConsentUseCaseTest`: «sin consentimiento desactiva la recogida y no registra»; `LaunchViewModelTest`: «primer arranque no envía apertura»; certificación: manifiesto fusionado de `mockDevDebug` con `firebase_analytics_collection_enabled=false` |
| RF-020 | `TrackAppOpenedUseCase(resolvedTheme)`, `AnalyticsEvent.AppOpened(environment, engine, theme: ResolvedTheme)`, `LaunchViewModel` | `LaunchViewModelTest`: «con consentimiento registra apertura con qa, real y oscuro», «preferencia sistema y dispositivo oscuro → apertura con tema oscuro», «la apertura se registra una sola vez»; `FakeAnalyticsTracker` verifica parámetros permitidos |
| RF-021 | `ApplyAnalyticsConsentUseCase` (observa el flujo), `AnalyticsTracker.resetData()` | `ApplyAnalyticsConsentUseCaseTest`: «retirar desactiva y borra», «conceder activa desde el siguiente evento» |
| RF-022 | `RemoteConfigKey` con valores por defecto, `remote_config_defaults.xml`, `DefaultsAppConfigRepository`, `AppConfig.DEFAULTS` | `AppConfigParserTest`: «sin valores remotos devuelve los por defecto», «clave ausente → por defecto sin registrar error»; `check_remote_config.py` en verde; manual en certificación: primer arranque en modo avión |
| RF-023 | `RemoteConfigPolicy(minFetchSeconds)` por flavor (0 / 300 / 43 200), `FirebaseAppConfigRepository.fetch()` sin activar, `activatePending()` al arrancar, `RefreshAppConfigUseCase` | `ResolveStartupUseCaseTest` con `FakeAppConfigRepository`: «lo descargado se aplica en el siguiente arranque»; `FlavorsBuildTest`: `REMOTE_CONFIG_MIN_FETCH_SECONDS` por entorno |
| RF-024 | `FirebaseAppConfigRepository.fetch()` → `ConfigFetchFailure`, `RefreshAppConfigUseCase` lo registra como `debug`, nunca efecto de UI | `RefreshAppConfigUseCaseTest`: «un fallo de red no cambia la configuración ni lanza»; `LaunchViewModelTest`: «fallo remoto no produce efecto ni cambia la puerta» |
| RF-025 | `ResolveStartupUseCase`, `LaunchViewModel`, `UpdateRequiredScreen`, efecto `OpenStore(storeApplicationId)`, `StoreLink` | `ResolveStartupUseCaseTest`: «mínima 4 con instalada 3 exige actualizar», «mínima 3 con instalada 3 no bloquea»; `LaunchViewModelTest`: «UpdateClicked emite OpenStore con el id de producción», «con UpdateRequired también se pide la configuración»; `StoreLinkTest`: «con tienda devuelve market://», «sin tienda devuelve la URL web»; androidTest `UpdateRequiredScreenTest`: el botón invoca `openStore` |
| RF-026 | `AppConfigParser` (validación por clave), `AppLogger.error` | `AppConfigParserTest`: «versión mínima “cuatro” → 1 y error con la clave», «bandera “maybe” → por defecto», «versión mínima negativa → 1» |
| RNF-001 | Splash del sistema, `startKoin` sin trabajo bloqueante, `ready` del mock a 300 ms | Certificación: medición con `adb shell am start -W` en dev mock y unity |
| RNF-002 | `AnalyticsEvent` sellado con parámetros tipados; `AppLogger` sin interpolar texto del usuario; lista de eventos y claves en `docs/firebase.md` | Revisión en certificación de `AnalyticsEvent` y de las llamadas a `AppLogger.error`; `FakeAnalyticsTracker` rechaza parámetros fuera de la lista |
| RNF-003 | minSdk 26, compileSdk 37, `abiFilters` según la exportación (hoy arm64-v8a) para unity, mock sin filtros | `FlavorsBuildTest`; instalación en el emulador x86_64 (mock) y en dispositivo arm64 |
| RNF-004 | Tokens `sp`, `heightIn`, `contentDescription` en `StageScreen` y `MakiNavigationBar`, `liveRegion` en el estado del motor | androidTest `FontScaleTest` con `fontScale = 2f`: sin recortes; revisión con TalkBack en certificación |
| RNF-005 | R8 activo en release, recursos reducidos, Firebase solo lo necesario, ASTC/arm64 del módulo Unity | Certificación: tamaño de `assembleMockDevDebug` y `bundleUnityProdRelease` (con bundletool); si el APK de depuración supera 25 MB se abre una aclaración de la spec (riesgo §8) |
| RNF-006 | Casos de uso y ViewModels puros; `runTest` con tiempo virtual; pruebas de build en `build-logic`, fuera de `./gradlew test` | `./gradlew test` termina en menos de 3 min (medido en certificación) |

Casos límite de `spec.md`: orden antes de `ready` → cola en ambos adaptadores (`UnitySignAvatarGatewayTest`, `SimulatedSignAvatarGatewayTest`); proceso recreado → `UnityPlayerHolder` nuevo y `requestStatus()` al suscribirse; rotación repetida → un solo `ready` (`RotationTest`); dos variantes → ids distintos (`FlavorsBuildTest`); consentimiento retirado con eventos pendientes → `resetData()`; sin tienda → URL web (`StoreLinkTest`); exportación sin `unityLibrary` → `sync_unity.py` falla sin tocar nada; **versión mínima que baja tras bloquear** → `fetch()` en todo arranque (D-19): `LaunchViewModelTest` «con UpdateRequired también se pide la configuración» y `ResolveStartupUseCaseTest` «bloqueada con mínima 4 y pendiente 3, el siguiente arranque abre»; versión mínima igual → no bloquea; valor inválido junto a válidos → solo ese se ignora (`AppConfigParserTest`).

## 5. Contratos

Puertos y tipos en `:core:model` (Kotlin puro; `AppResult` y `DispatcherProvider` vienen de `:core:common`):

```text
// Avatar (puerto portado de Rimaq/docs/android/kotlin; mismos modelos: TextSpan, Playback, SignAvatarState,
// SignAvatarEvent, AvatarInfo, SignCatalog, SignAvatarError, SignAvatarErrorCode, Framing). Cambios deliberados: state es StateFlow;
// SignAvatarState añade framing: Framing = Full y background: AvatarBackground = Transparent (sealed: Transparent | Color(hex)),
// que SignAvatarStateReducer actualiza con el evento status y con las órdenes setFraming / setBackground* ya enviadas
interface SignAvatarGateway
  val state: StateFlow<SignAvatarState>
  val events: Flow<SignAvatarEvent>
  fun play(text), playAppend(text), playSpan(start, end), pause(), resume(), stop(), replay(), analyze(text)
  fun setSpeed(Float), setAvatar(AvatarId), setFraming(Framing), setBackgroundTransparent(), setBackgroundColor(hex)
  fun setIdleMotion(enabled, intensity), setFrameRates(idle, playing), setBrightness(Float)
  fun requestAvatars(), requestCatalogVersion(), requestCatalog(), requestStatus()

// Preferencias
enum ThemePreference { System, Light, Dark };   enum ResolvedTheme { Light, Dark }
enum AnalyticsConsent { Unknown, Granted, Denied }
interface UserPreferencesRepository
  val theme: Flow<ThemePreference>;                suspend fun setTheme(ThemePreference)
  val analyticsConsent: Flow<AnalyticsConsent>;    suspend fun setAnalyticsConsent(AnalyticsConsent)

// Analítica y registro
sealed interface AnalyticsEvent { data class AppOpened(environment: Environment, engine: Engine, theme: ResolvedTheme) }
interface AnalyticsTracker
  suspend fun setCollectionEnabled(enabled: Boolean);  suspend fun resetData();  fun track(event: AnalyticsEvent)
interface AppLogger
  fun debug(tag: String, message: () -> String)                                  // solo compilaciones de depuración
  fun error(component: String, operation: String, cause: Throwable? = null)     // no fatal; nunca contenido del usuario
  fun setContext(key: String, value: String)                                     // claves de los informes de fallos

// Configuración remota
data class AppConfig(minVersionCode: Int = 1, voiceInputEnabled: Boolean = true, imageInputEnabled: Boolean = true,
                     practiceEnabled: Boolean = false) { companion DEFAULTS }
sealed interface ConfigFetchFailure { Network, Throttled, Unknown }
interface AppConfigRepository
  suspend fun activatePending(): AppConfig          // aplica lo descargado en el arranque anterior y devuelve la vigente
  val config: Flow<AppConfig>                       // la vigente; cambia solo tras activatePending()
  suspend fun fetch(): AppResult<Unit, ConfigFetchFailure>   // descarga sin activar, respetando el intervalo

// Identidad de la app
enum Environment { Dev, Qa, Prod };  enum Engine { Unity, Mock }
data class AppInfo(environment, engine, versionName: String, versionCode: Int, storeApplicationId: String = "com.makisimi.app")
  { val isProduction get() = environment == Prod }
```

Tipos de `:core:signavatar` (API pública sin tipos de Unity):

```text
class UnityPlayerHolder internal constructor(factory: UnityPlayerFactory)   // single de Koin creado en unityEngineModule
  fun create(activity: Activity)      // una sola vez por proceso; implementa IUnityPlayerLifecycleEvents por dentro
  fun onResume();  fun onPause();  fun destroy()
  internal val handle: UnityPlayerHandle?
internal interface UnityPlayerHandle { val view: View; fun resume(); fun pause(); fun destroy(); fun windowFocusChanged(Boolean) }
internal fun interface UnityPlayerFactory { fun create(activity: Activity): UnityPlayerHandle }   // real: UnityPlayerForActivityOrService
internal fun interface UnityMessenger { fun send(target: String, method: String, argument: String) }  // real: UnityPlayer.UnitySendMessage
@Composable fun UnityAvatarView(holder: UnityPlayerHolder, modifier: Modifier = Modifier)
```

Contrato de `:app` para el ciclo de vida del motor:

```text
interface EngineHost { fun onCreate(activity: Activity); fun onResume(); fun onPause(); fun onDestroy(isFinishing: Boolean) }   // isFinishing = activity.isFinishing
object EngineBindings (uno por flavor): val engineModule: Module; val avatarSurface: @Composable (Modifier) -> Unit; fun engineHost(): EngineHost
```

Motor simulado (`SimulatedSignAvatarGateway`), orden → respuesta, con los mismos eventos y códigos que `api-android.md`:

```text
ready                     300 ms tras crearse: Ready; avatares Lucía (predeterminada), Valeria, Rosa y Mateo con los ids de avatars.json; catalogVersion "mock"
play(text)                vacío → EMPTY_TEXT; nada signable → NO_SIGNS; si no: Analyzed, Started, SpanStarted por seña o letra (0,5 s / velocidad), Completed(queued)
playAppend(text)          misma validación; en reposo empieza; si no, se encola y sale tras Completed
playSpan(start, end)      tramo inválido → INVALID_VALUE; sin señas dentro de la última frase → NO_SIGNS; si no, Started + SpanStarted de ese tramo + Completed
pause / resume / stop     Paused / Resumed / Stopped y el Playback correspondiente; stop vacía la cola
replay()                  sin frase anterior → NO_SIGNS; si no, vuelve a reproducirla
analyze(text)             vacío → EMPTY_TEXT; si no, solo Analyzed
setSpeed / setFraming / setBackground* / setIdleMotion / setFrameRates / setBrightness   fuera de rango → INVALID_VALUE y estado intacto; si no, actualiza state
setAvatar(id)             desconocido → AVATAR_NOT_FOUND; si no, detiene, actualiza state.avatar y emite AvatarChanged
requestAvatars / requestCatalogVersion / requestStatus   actualizan state (sin evento)
requestCatalog()          NOT_READY («sin catálogo incluido») hasta que 003 defina el catálogo del simulador
```

Casos de uso (`operator fun invoke`):

```text
feature:launch:domain
  ObserveThemeUseCase(): Flow<ThemePreference>
  ResolveStartupUseCase(): StartupGate             // StartupGate = Ready | UpdateRequired
  RefreshAppConfigUseCase(): Unit                  // fetch(); fallo → logger.debug, nunca excepción; se llama en todo arranque
  ApplyAnalyticsConsentUseCase(): Flow<Boolean>    // emite si la analítica queda activa; Denied → resetData()
  TrackAppOpenedUseCase(theme: ResolvedTheme)
  RegisterCrashContextUseCase()                    // setContext(environment, engine, version_code) desde AppInfo
feature:stage:domain
  ObserveEngineStatusUseCase(): Flow<EngineStatus> // EngineStatus = Loading | Ready | Failed(reason: EngineFailure)
  (RetryEngineUseCase retirado en la certificación, H-07: «Reintentar» reinicia ObserveEngineStatusUseCase, que pide el estado)
```

Contratos MVI:

```text
LaunchUiState(preference: ThemePreference = System, systemDark: Boolean? = null, gate: Gate = Checking)
  val resolvedTheme: ResolvedTheme? get() = when (preference) { Light -> Light; Dark -> Dark; System -> systemDark?.let { if (it) Dark else Light } }
  Gate = Checking | Ready | UpdateRequired
LaunchUiIntent = SystemDarkModeChanged(isDark: Boolean) | UpdateClicked
LaunchUiEffect = OpenStore(storeApplicationId: String)
StoreLink.uri(applicationId: String, marketAvailable: Boolean): String   // market://details?id=… o https://play.google.com/store/apps/details?id=…
StageUiState(status: StageStatus = Loading, engine: Engine)              StageStatus = Loading | Ready | Failed(reason: EngineFailure)
StageUiIntent = RetryClicked
StageUiEffect = (ninguno en 001)
```

Módulos Koin (uno por adaptador o feature; `:app` los junta; el grafo se verifica con `Module.verify()` en `KoinGraphTest`):

```text
appModule(context)        single AppInfo (BuildConfig), DispatcherProvider, CoroutineScope named("appScope") (SupervisorJob + default),
                          RemoteConfigPolicy(BuildConfig.REMOTE_CONFIG_MIN_FETCH_SECONDS), FirebaseAvailability(FirebaseApp.getApps(context).isNotEmpty())
engineModule              (flavor unity)  single<SignAvatarGateway> UnitySignAvatarGateway(createdAtStart = true); single UnityPlayerHolder
                          (flavor mock)   single<SignAvatarGateway> SimulatedSignAvatarGateway(get(named("appScope")), get())
datastoreModule           single DataStore<Preferences>; single<UserPreferencesRepository>
analyticsModule           single<AnalyticsTracker>, single<AppLogger>              (Firebase o nulos según get<FirebaseAvailability>())
remoteConfigModule        single<AppConfigRepository>                              (Firebase con get<RemoteConfigPolicy>() o solo valores por defecto)
launchDomainModule / launchModule     factoryOf para los casos de uso; viewModelOf(::LaunchViewModel)
stageDomainModule / stageModule       factoryOf; viewModelOf(::StageViewModel)
```

Flavors, `BuildConfig` y recursos por variante:

```text
dimensiones: engine ∈ {mock, unity}; environment ∈ {dev, qa, prod}  → 6 flavors × debug/release = 12 variantes
applicationId: com.makisimi.app (+ .dev | .qa);  versionCode y versionName del catálogo (app-version-code = 1, app-version-name = 1.0.0), sin sufijos: el entorno va en la insignia
BuildConfig: ENVIRONMENT ("dev"|"qa"|"prod"), ENGINE ("mock"|"unity"), REMOTE_CONFIG_MIN_FETCH_SECONDS (0 | 300 | 43200)
res por entorno: string app_name («Maki Simi Dev», «Maki Simi QA», «Maki Simi»); color ic_launcher_background; drawable ic_launcher_badge (DEV, QA, ninguno)
unity solo: ndk.abiFilters = carpetas presentes en core/unity/unityLibrary/src/main/jniLibs (hoy arm64-v8a; x86_64 si la exportación lo incluye, A-04); packaging.jniLibs.pickFirsts [**/libc++_shared.so]; runtimeOnly :core:unity en :core:signavatar
```

Plugins de convención (todo lo que no sea `namespace` y dependencias se configura aquí, P7):

```text
makisimi.android.application   com.android.application + org.jetbrains.kotlin.plugin.compose + org.jetbrains.kotlin.plugin.serialization (rutas tipadas);
                               compileSdk/targetSdk/minSdk del catálogo; JVM 17; flavors (D-01) y
                               BuildConfig; buildTypes.release { optimization { enable = true } } (código y recursos, reglas por defecto de AGP 9.3+;
                               las propias en src/main/keepRules/*.keep); google-services + firebase-crashlytics si existe google-services.json (D-06);
                               guardia Unity (RF-015); abiFilters (según las carpetas de jniLibs del módulo) y pickFirsts para el flavor unity
makisimi.android.library       com.android.library + org.jetbrains.kotlin.plugin.serialization; SDKs; JVM 17; -Xexplicit-api=strict; consumer-rules.pro si existe
makisimi.android.library.compose   makisimi.android.library + org.jetbrains.kotlin.plugin.compose; BOM; bundle compose; ui-tooling en debug
makisimi.android.feature       makisimi.android.library.compose + koin-android, koin-androidx-compose + :core:model, :core:common, :core:designsystem, :core:ui;
                               testImplementation :core:testing, coroutines-test, turbine
makisimi.jvm.library           org.jetbrains.kotlin.jvm; JVM 17 (jvmTarget y release 17, sin toolchain); explicitApi(); testImplementation junit4, coroutines-test, turbine
                               (los módulos JVM que declaran un módulo Koin añaden koin-core)
```

Scripts (interfaz de línea de órdenes, código de salida 0 u otro):

```text
python scripts/sync_unity.py <carpeta-de-exportación> [--dest core/unity/unityLibrary]
    comprueba <carpeta>/unityLibrary/build.gradle; copia con espejo (borra lo que sobra) conservando build/; copia libs/unity-classes.jar a
    core/signavatar/libs/ y avisa si cambió (hay que commitearlo); comprueba que el ndkPath escrito en build.gradle existe y que
    unity.androidSdkPath / unity.androidNdkPath se resolverán (local.properties o ~/.gradle/gradle.properties)
python scripts/install_hooks.py                     git config core.hooksPath .githooks
python tools/check_versions.py [raíz]               versiones literales fuera de gradle/libs.versions.toml (build.gradle.kts, settings.gradle.kts, build-logic; excluye src/test) → 1
python tools/check_design_tokens.py [raíz]          literales fuera de core/designsystem y de funciones @Preview → 1
python tools/check_remote_config.py [raíz]          RemoteConfigKey y remote_config_defaults.xml: mismas claves y valores; sin lecturas con clave literal → 1
python tools/check_forbidden_imports.py [raíz]      import com.unity3d fuera de core/signavatar/, o import android.util.Log fuera de core/analytics/**/LogcatAppLogger.kt → 1
                                                    (recorre *.kt y *.java; excluye core/unity/, build/ y .gradle/)
python tools/check_commit_message.py <archivo>      type(scope)!?: subject ≤ 72, type ∈ {feat, fix, docs, style, refactor, perf, test, build, ci, chore, revert} → 1
python -m unittest discover -s tools/tests          pruebas de los scripts y de sync_unity.py
```

Claves de configuración remota (nombre, tipo, valor por defecto, validación):

```text
min_version_code        long     1        ≥ 0 (negativo o no numérico → por defecto)
feature_voice_input     boolean  true     "true" | "false"
feature_image_input     boolean  true     "true" | "false"
feature_practice        boolean  false    "true" | "false"
```

Evento de analítica, claves de contexto y manifiesto:

```text
app_opened { environment: dev|qa|prod, engine: mock|unity, theme: light|dark }       (único evento de 001; sin propiedades de usuario)
Claves de contexto de fallos: environment, engine, version_code (device_model lo pone el SDK)
Manifiesto: firebase_analytics_collection_enabled=false, google_analytics_adid_collection_enabled=false (se habilita solo con consentimiento)
Prohibido en cualquier evento, registro o clave: texto del usuario, nombre, correo, teléfono, imágenes, contenido de eventos del motor
```

## 6. Modelo de datos

Sin base de datos en esta funcionalidad (Room entra con el catálogo, 003).

- **Preferences DataStore** `user_preferences.preferences_pb`: `theme` (string: `system` | `light` | `dark`; ausente = `system`), `analytics_consent` (string: `unknown` | `granted` | `denied`; ausente = `unknown`). Se incluye en las copias de seguridad (no es sensible).
- **Remote Config**: las cuatro claves de §5 con sus valores por defecto duplicados en `RemoteConfigKey` (Kotlin) y `remote_config_defaults.xml`; `check_remote_config.py` falla si divergen.
- **`BuildConfig`** por variante (§5). **`AppInfo`** se construye una sola vez en `appModule`.
- **Archivos generados o externos**: `core/unity/unityLibrary/` (ignorado), `core/signavatar/libs/unity-classes.jar` (versionado, lo refresca `sync_unity.py`), `app/google-services.json` (ignorado; `google-services.json.example` versionado).

## 7. Decisiones

### D-01: Dos dimensiones de flavor en lugar de un build type o un módulo condicional

- **Elegido:** `engine` (`mock`, `unity`) × `environment` (`dev`, `qa`, `prod`), 12 variantes; `unityImplementation`/`mockImplementation` en `:app`.
- **Descartado:** un build type `mock` (mezcla depuración con motor), o elegir el adaptador por propiedad de Gradle (invisible en el IDE y en los artefactos).
- **Motivo:** la decisión de David del 2026-10-18 pide compilar sin Unity; una dimensión propia deja el motor a la vista en el nombre de cada variante y de cada APK.

### D-02: `unity-classes.jar` versionado como dependencia de compilación y de pruebas

- **Elegido:** `core/signavatar/libs/unity-classes.jar` (183 KB) en `compileOnly` y `testRuntimeOnly`; `runtimeOnly(project(":core:unity"))` solo cuando el módulo exportado existe. `sync_unity.py` lo refresca y avisa si cambió.
- **Descartado:** incluir `:core:signavatar` solo cuando existe el módulo (sus pruebas no correrían en un clon limpio); extraer un módulo `:core:signavatar-protocol` (más módulos y otro adaptador que depende de un adaptador).
- **Motivo:** RF-012 y P3 exigen que el clon limpio compile y pruebe el adaptador; el jar es pequeño, estable por versión de Unity y redistribuible con la app.

### D-03: Motor simulado como adaptador Kotlin puro con vocabulario mínimo

- **Elegido:** `SimulatedSignAvatarGateway` en `:core:signavatar-mock` (`makisimi.jvm.library`), sin JSON ni Compose, con un secuenciador por corrutinas y `MockVocabulary` incorporado.
- **Descartado:** reutilizar `UnitySignAvatarGateway` con un mensajero falso que fabrique JSON (duplica el puente en vez del comportamiento); leer el `catalog.json` empaquetado (pertenece a 003); dibujar la superficie en este módulo (necesitaría `:core:designsystem`, prohibido para un adaptador por P2 y `audit_modules.py`).
- **Motivo:** la paridad que piden RF-008 y RF-009 es de eventos y errores, y se demuestra con pruebas JVM sobre el mismo puerto.

### D-04: Superficie del avatar como hueco de `:core:ui`, con la superficie simulada también en `:core:ui`

- **Elegido:** `LocalAvatarSurface` + `AvatarSurface(modifier)`; `SimulatedAvatarSurface(state, engine)` en `:core:ui` es a la vez la superficie del flavor `mock` y el valor por defecto del hueco; `:app` provee `UnityAvatarView(holder)` o `SimulatedAvatarSurface` alimentada con `gateway.state`.
- **Descartado:** que las features dependan de `:core:signavatar`; dos superficies de sustitución distintas (una para previews y otra para mock).
- **Motivo:** cumple P2 y P3 sin lista blanca, una sola implementación de sustitución, y permite previsualizar y probar las pantallas con lo mismo que ve QA en `mock`.

### D-05: Un único escenario del avatar encima del `NavHost`

- **Elegido:** `StageRoute` vive en `MainScaffold` (`:app`) y se muestra en Traductor y Catálogo; las features futuras ponen debajo solo sus controles.
- **Descartado:** que cada pantalla incruste la superficie (la `SurfaceView` de Unity se reasignaría de padre en cada cambio de pestaña, con parpadeo y riesgo de doble adjunto).
- **Motivo:** Unity se carga una vez por proceso y su vista debe adjuntarse una sola vez; el escenario persistente es más simple y más barato.

### D-06: Firebase condicional al archivo de configuración, decidido en el plugin de convención

- **Elegido:** `AndroidApplicationConventionPlugin` aplica `google-services` y `firebase-crashlytics` solo si existe `app/google-services.json`; en ejecución, `FirebaseAvailability` decide entre adaptadores reales y nulos (`NoOpAnalyticsTracker`, `LogcatAppLogger`, `DefaultsAppConfigRepository`).
- **Descartado:** versionar `google-services.json` (contra el límite de AGENTS.md y la constitución); fallar la compilación sin él (rompe RF-012); poner la condición en `app/build.gradle.kts` (contra P7).
- **Motivo:** cualquier persona compila y ejecuta sin credenciales; con el archivo, todo funciona sin cambiar código.

### D-07: La configuración remota se aplica en el siguiente arranque

- **Elegido:** `activatePending()` al arrancar y `fetch()` sin activar; intervalo por entorno (0 s, 300 s, 43 200 s).
- **Descartado:** `fetchAndActivate` en caliente (las banderas cambiarían a mitad de uso; RF-023 lo prohíbe).
- **Motivo:** comportamiento predecible y probable con fakes.

### D-08: Configuration cache activa; `buildIl2Cpp` marcada como incompatible desde la raíz con `configureEach`

- **Elegido:** `org.gradle.configuration-cache=true` y, en el `build.gradle.kts` raíz, `project(":core:unity") { tasks.configureEach { if (name == "buildIl2Cpp") notCompatibleWithConfigurationCache("accede a Task.project en doLast") } }` cuando el módulo existe.
- **Descartado:** desactivar la caché en todo el proyecto (como `testunity`); editar el `build.gradle` generado (prohibido); `tasks.named` desde la raíz (la tarea aún no existe cuando la raíz se evalúa).
- **Motivo:** las variantes `mock`, que son las del día a día, conservan la caché; las `unity` degradan con un aviso.

### D-09: Scripts en Python

- **Elegido:** `scripts/` y `tools/` en Python 3 (ya exigido por los scripts SDD y de los skills), con pruebas `unittest` en `tools/tests/`.
- **Descartado:** PowerShell (la máquina no tiene `pwsh`, solo Windows PowerShell 5.1, y la CI será Linux); tareas Gradle (más lentas de iterar y acopladas al build).
- **Motivo:** un solo lenguaje de herramientas, portable y probable.

### D-10: Koin por DSL, sin anotaciones ni compilador

- **Elegido:** `module { }`, `singleOf`, `factoryOf`, `viewModelOf`; `koinViewModel()` en las Routes; `Module.verify()` (Koin 4) en `KoinGraphTest` para cada flavor.
- **Descartado:** Koin Annotations con KSP (otro procesador en cada módulo; la verificación en compilación no compensa en un grafo pequeño); `checkModules` (obsoleto en Koin 4).
- **Motivo:** menos piezas; el grafo se verifica con una prueba.

### D-11: Bytecode JVM 17 sin toolchain

- **Elegido:** `compileOptions` 17 y `kotlin.compilerOptions.jvmTarget = 17` en Android; `jvmTarget` y `options.release = 17` en módulos JVM; Gradle se ejecuta con el JDK de Android Studio (17 o superior), documentado en `docs/arquitectura.md`.
- **Descartado:** `jvmToolchain(17)` con Foojay (descarga un JDK por máquina y obliga a una versión literal del plugin en `settings.gradle.kts`, fuera del catálogo).
- **Motivo:** mismo bytecode en todas las máquinas sin descargas ni versiones fuera del catálogo (P7).
- **Nota (certificación, H-01):** Android Studio genera `gradle/gradle-daemon-jvm.properties` con `toolchainVersion=25` y URLs de Foojay; por decisión de David (2026-10-18) el archivo no se versiona (`.gitignore`) y la constitución §3 no cambia.

### D-12: Versiones iniciales del catálogo

- **Elegido:** AGP 9.4.1, Kotlin 2.2.10, Gradle 9.6.0, Compose BOM 2026.02.01, Koin 4.2.2 (`koin-bom`, `koin-android`, `koin-androidx-compose`, `koin-test`), Navigation Compose 2.10.2, Lifecycle 2.11.0, Activity 1.13.0, Core SplashScreen 1.0.1, DataStore 1.2.1, kotlinx.serialization 1.9.x, corrutinas 1.10.x, collections-immutable 0.4.x, Turbine 1.2.x, Firebase BoM 34.17.0, google-services 4.5.0, firebase-crashlytics-gradle 3.0.8, detekt 1.23.8, y el plugin `org.jetbrains.kotlin.plugin.serialization` 2.2.10 (misma versión que Kotlin). KSP y Room entran en el catálogo con la funcionalidad 003, que los usa. Todas figuran en la tabla del stack de la constitución 1.0.1 o quedan cubiertas por su cláusula de «última estable».
- **Descartado:** Firebase BoM 35.0.2 (publicada el 2026-10-15, con versiones mayores nuevas de Analytics y Crashlytics); Navigation 3 (no autorizada); Foojay (D-11).
- **Motivo:** las versiones del proyecto de referencia son obligatorias; para el resto, la última estable con más de un mes de uso.

### D-13: R8 completo en el plugin de convención, con las reglas de conservación de la constitución 1.0.1

- **Elegido:** `release { optimization { enable = true } }` en `AndroidApplicationConventionPlugin` (DSL de AGP 9.3+: código y recursos, reglas por defecto equivalentes a `proguard-android-optimize.txt`); `app/src/main/keepRules/makisimi.keep` con `-keepattributes SourceFile,LineNumberTable`, `-renamesourcefileattribute SourceFile` y la eliminación de `Log.v/d/i`; `consumer-rules.pro` de `:core:signavatar` para `SignAvatarReceiver`; el módulo Unity aporta su `proguard-unity.txt`. `audit_security.py` (SEC031) se amplía para reconocer el DSL nuevo también en `build-logic`.
- **Descartado:** `packageScope` (experimental, deja el código propio sin optimizar), `-dontobfuscate`, el DSL antiguo `isMinifyEnabled`/`isShrinkResources` (sustituido en AGP 9.3), declarar R8 en `app/build.gradle.kts` (contra P7).
- **Motivo:** P8 exige release con R8 completo y enumera exactamente estas reglas (enmienda 1.0.1); las trazas de Crashlytics necesitan los números de línea.

### D-14: Dos features de arranque en lugar de una

- **Elegido:** `:feature:launch` (puerta de entrada: tema, consentimiento, configuración, versión mínima, contexto de fallos) y `:feature:stage` (estado del motor), independientes.
- **Descartado:** una sola feature `shell` (mezcla dos ciclos de vida: el del proceso y el del escenario, que seguirá usándose desde Traductor y Catálogo).
- **Motivo:** cada una tiene un ViewModel con una responsabilidad y pruebas pequeñas.

### D-15: Un solo puerto de registro, `AppLogger`, en `:core:model`

- **Elegido:** `AppLogger` con `debug`, `error` (no fatal) y `setContext`; implementaciones `CrashlyticsAppLogger` y `LogcatAppLogger`.
- **Descartado:** `AppLogger` en `:core:common` más un `CrashReporter` aparte (dos puertos con la misma firma `error`/`recordNonFatal`, y un puerto fuera de `:core:model` contra P1).
- **Motivo:** una sola forma de registrar y un solo archivo donde `check_forbidden_imports.py` admite `android.util.Log`.

### D-16: Sin mensaje remoto de actualización en 001

- **Elegido:** `UpdateRequiredScreen` usa un texto local de `strings.xml`; la configuración remota solo trae las cuatro claves que pide RF-022.
- **Descartado:** una clave `update_message` con el texto que decide el operador (era la única cadena remota del plan y una excepción a P4; la spec no la pide).
- **Motivo:** menos superficie y ninguna excepción a P4; si hiciera falta, se especifica en una funcionalidad posterior.

### D-17: Módulo generado reconocido por `audit_modules.py` y versiones vigiladas por un script propio

- **Elegido:** `audit_modules.py` lee en `settings.gradle.kts` las asignaciones `project(":x").projectDir = file(...)` y trata como externo todo módulo cuyo `projectDir` resuelto no tenga `build.gradle.kts`, exista o no la carpeta (así el clon limpio y el clon con el módulo sincronizado dan el mismo resultado): no se audita (sin MOD004) y un adaptador puede depender de él sin aviso; una feature sigue sin poder. El cambio se anota en el SKILL.md del skill. `tools/check_versions.py` hace cumplir P7 con error (el MOD003 del skill solo avisa).
- **Descartado:** esconder `:core:unity` detrás de variables para que las regex no lo vean (engaña al auditor); `--strict` (fallaría siempre por los dos avisos estructurales); decidir la exención por la presencia de un `build.gradle` Groovy (en el clon limpio no existe la carpeta y los avisos reaparecerían).
- **Motivo:** la verificación de P1, P2 y P7 debe ser «sin errores» de verdad desde el primer día.

### D-18: Analítica apagada en el manifiesto hasta el consentimiento

- **Elegido:** `firebase_analytics_collection_enabled=false` y `google_analytics_adid_collection_enabled=false` en el manifiesto; `ApplyAnalyticsConsentUseCase` la enciende con `Granted`.
- **Descartado:** desactivarla solo en ejecución (el SDK se inicializa por ContentProvider antes de `Application.onCreate` y enviaría `first_open` y `session_start`); `firebase_analytics_collection_deactivated` (permanente).
- **Motivo:** RF-019 exige que no salga nada en el primer arranque.

### D-19: La configuración remota se pide en todo arranque, también bloqueado

- **Elegido:** `LaunchViewModel` lanza `RefreshAppConfigUseCase` en todo arranque, sea cual sea la puerta, justo después de `activatePending()` (nunca antes, para que lo descargado no se active en este mismo arranque, D-07; certificación H-03).
- **Descartado:** pedirla solo con `Gate.Ready` (una app bloqueada nunca descargaría la configuración que la desbloquea).
- **Motivo:** caso límite «versión mínima que baja después de haber bloqueado».

### D-20: El tema efectivo lo conoce el ViewModel

- **Elegido:** `LaunchRoute` envía `SystemDarkModeChanged(isSystemInDarkTheme())` como intent al componerse y cuando cambia; `LaunchUiState.resolvedTheme` lo deriva junto con la preferencia; `TrackAppOpenedUseCase` recibe `ResolvedTheme`.
- **Descartado:** resolver el tema solo en la Route (el evento `app_opened` enviaría `system` en vez del tema efectivo que pide RF-020).
- **Motivo:** una sola fuente de verdad del tema y el evento correcto.

### D-21: Propiedades de Unity derivadas en la raíz

- **Elegido:** el `build.gradle.kts` raíz define en `:core:unity` las propiedades extra `unity.androidSdkPath` (desde `sdk.dir`) y `unity.androidNdkPath` (desde el `ndkPath` de su `build.gradle`) si no vienen por `~/.gradle/gradle.properties` o `-P`.
- **Descartado:** versionarlas en `gradle.properties` (rutas de una máquina); exigir configuración manual a cada persona.
- **Motivo:** `buildIl2Cpp` las lee con `getProperty`, que resuelve propiedades extra; así el clon con el módulo sincronizado compila sin pasos manuales.

### D-22: Las reglas de P6 se vigilan con detekt sin resolución de tipos y un script propio

- **Elegido:** detekt con `TooGenericExceptionCaught`, `SwallowedException`, `PrintStackTrace` y formato (todas corren en la tarea `detekt` plana); `tools/check_forbidden_imports.py` prohíbe `import android.util.Log` fuera de `core/analytics/**/LogcatAppLogger.kt` y `import com.unity3d` fuera de `core/signavatar/`, con fixture en `test_checks.py`. Constitución 1.0.2.
- **Descartado:** `ForbiddenMethodCall` (requiere resolución de tipos: no corre en `detekt`, y las tareas `detekt<Variante>` dependen del plugin `kotlin-android`, que AGP 9 no admite).
- **Motivo:** la verificación de P6 debe ejecutarse de verdad en CI.

### D-23: Apertura de la tienda sin Espresso-Intents

- **Elegido:** `StoreLink.uri(applicationId, marketAvailable): String` es una función pura de `:feature:launch:presentation` probada en JVM; `:app` calcula `marketAvailable` con `PackageManager.resolveActivity` y pasa a la Route ese valor y un callback `openStore: (String) -> Unit` que lanza el intent; la prueba instrumentada solo comprueba que el botón lo invoca.
- **Descartado:** verificar el intent y su receptor con Espresso-Intents (librería fuera de la tabla del stack) o lanzar el intent desde la Route sin costura.
- **Motivo:** la decisión `market://` o URL web queda probada sin dispositivo y sin ampliar el stack.
- **Revisada por la 005 (D-15):** `StoreLink` se muda a `:core:model` (`com.makisimi.core.model.app`) con la misma `uri` y gana `candidates` (la tienda y después la ficha web) y `web`. Queda pendiente, como corrección de la 001 en su propio commit `fix(app)`, que `openStore` pruebe `StoreLink.candidates` con el `ExternalAppLauncher` de la 005 hasta el primer `Opened`, sin registrar la falta de tienda y sin lanzar si tampoco hay navegador; con ello salen `isMarketAvailable`, el `<queries>` de `market`, el parámetro `marketAvailable` de `LaunchRoute` y `StoreLink.uri`.

## 8. Riesgos

| Riesgo | Impacto | Mitigación |
|--------|---------|------------|
| El DSL de AGP 9.4 (Kotlin integrado, `kotlin { compilerOptions }`, `optimization`, `compileSdk { version = release() }`, `src/main/keepRules`) difiere de los ejemplos de los skills, escritos para AGP 8, y la integración Unity solo está probada con AGP 9.2.1 y Gradle 9.4.1 sin configuration cache (`testunity`) | Los plugins de convención no compilan o configuran mal; la variante `unity` falla con la caché activa | Primera tarea: espiga con un módulo de cada tipo (`jvm`, `library`, `library.compose`, `application`) compilando antes de crear el resto, más `assembleUnityDevDebug` con el módulo real bajo AGP 9.4.1, Gradle 9.6 y caché activa (valida D-08 y D-21); `AppTestVersiones` como referencia del DSL; SEC031 ampliado |
| Librerías compiladas con Kotlin 2.3.x (Koin 4.2.2, Navigation 2.10.2, Lifecycle 2.11.0, DataStore 1.2.1, Firebase BoM 34.17) frente a Kotlin 2.2.10 | Fallo de metadatos al compilar | La espiga compila con el catálogo completo; si una librería falla, se fija la última versión compatible y se registra enmienda de parche en la constitución |
| El `ndkPath` que escribe el exportador en `unityLibrary/build.gradle` es una ruta de la máquina que exportó | La variante `unity` no compila en otra máquina | `sync_unity.py` comprueba que la ruta existe y, si no, explica cómo instalar el NDK de Unity o reexportar; propuesta al repo Unity: escribirlo con `findProperty` |
| El manifiesto del módulo Unity declara `UnityPlayerActivity` como LAUNCHER con `hardwareAccelerated=false` | Segundo ícono de inicio y cierres en Android 16 | `src/unity/AndroidManifest.xml` con `tools:node="remove"`; en la certificación se revisa el manifiesto fusionado de `unityDevDebug` (`build/intermediates/merged_manifests`): un solo LAUNCHER |
| `unity-classes.jar` versionado se desactualiza respecto al módulo exportado | Fallos de enlace en ejecución | `sync_unity.py` lo copia y avisa para commitearlo; `test_sync_unity.py` lo cubre |
| `ready` llega antes de que `ObserveEngineStatusUseCase` se suscriba | Falso plazo de 15 s | El caso de uso lee `state.value.ready` al empezar y pide `requestStatus()` al suscribirse (prueba «si ya estaba listo emite listo sin plazo») |
| Sin `google-services.json` en CI | Crashlytics y Remote Config inactivos en el job `mock` | Previsto: adaptadores nulos; el job `unity` recibe el archivo como secreto |
| El APK `mockDevDebug` supera los 25 MB de RNF-005 (Compose + Firebase + Koin sin R8) | RNF incumplido | Medir en la espiga con las dependencias finales; si supera, abrir aclaración en la spec para medir `mockDevRelease` o subir el umbral, antes de certificar |
| Tiempo de `./gradlew test` > 3 min al crecer | RNF-006 incumplido | Módulos JVM puros para la lógica; pruebas de build (TestKit) fuera de `test`, en `build-logic` |
| Configuration cache degradada por `buildIl2Cpp` | Builds `unity` más lentas | D-08: solo afecta a esas variantes |
| AGP 9 activa `android.r8.strictFullModeForKeepRules=true` y la exportación de Unity lo fija en `false` en su propio `gradle.properties`, que no se copia | `bundleUnityProdRelease` falla o deja fuera clases de Unity | La espiga compila la release `unity` con el valor por defecto; si falla, se documenta la propiedad en `gradle.properties` (no es una ruta de máquina) y en `docs/unity.md` |
| detekt 1.23.8 bajo Gradle 9.6 y Kotlin 2.2.10 | La tarea `detekt` no arranca | Se comprueba en la espiga; alternativa: la última 1.23.x o 2.x compatible, con enmienda de parche |
| `UnityPlayerHolder` en pruebas JVM: la clase real de Unity no se puede instanciar | Prueba del holder imposible | `UnityPlayerHandle`/`UnityPlayerFactory` falsos; `testRuntimeOnly` del jar para cargar la clase |
| Un cambio de configuración no listado en `configChanges` recrea la Activity con el proceso vivo, y un `destroy()` incondicional mataría el único UnityPlayer | Avatar en blanco o segundo `create` en el mismo proceso | `configChanges` completo (la lista del manifiesto de Unity); `onDestroy(isFinishing)` solo destruye al terminar; `UnityPlayerHolderTest` «no destruye en un cambio de configuración»; prueba manual de rotación y multiventana en certificación |

## 9. Estrategia de pruebas

- **Unitarias (JVM, `./gradlew test`):** casos de uso de `launch` (incluido `RegisterCrashContextUseCase`) y `stage` con fakes y tiempo virtual; ViewModels con `MainDispatcherRule` y Turbine (tema efectivo, puerta, `OpenStore`, apertura única, fetch con `UpdateRequired`); `StoreLinkTest`; `SimulatedSignAvatarGateway` (secuencia, tiempos, errores, cola, estado visible); `protocol/` de `:core:signavatar` (una prueba por tipo de evento de `api-android.md`, trozos del catálogo, códigos de error, cola antes de `ready`), `UnitySignAvatarGateway` con `FakeUnityMessenger` y `UnityPlayerHolder` con `UnityPlayerHandle` falso; `AppConfigParser` (defaults, inválidos); `MakiThemeContrastTest` (AA en claro y oscuro para cada par de tokens); `KoinGraphTest` en `:app` (`Module.verify()` por flavor con `AppInfo` y `FirebaseAvailability` falsos).
- **Pruebas de build (`./gradlew -p build-logic test`, Gradle TestKit, objetivo: menos de 3 minutos):** `FlavorsBuildTest` lee ids, `app_name` y `BuildConfig` por variante con la tarea de diagnóstico `makisimiVariants` que registra el plugin (solo configuración, sin compilar); `UnityGuardBuildTest` comprueba RF-015 con `help` sin el módulo (falla al configurar con el mensaje) y RF-012 con `tasks` (las variantes `unity*` desaparecen y `assembleMockDevDebug` existe), también sin compilar. La compilación real del clon limpio se hace una vez en la certificación.
- **Scripts (`python -m unittest discover -s tools/tests`):** una fixture por violación de RF-013 (incluidas la versión fuera del catálogo con `check_versions.py` y el `import android.util.Log` fuera de su adaptador con `check_forbidden_imports.py`); `sync_unity.py` con carpetas temporales (RF-014).
- **Instrumentadas (`./gradlew :app:connectedMockDevDebugAndroidTest`):** `MainActivityMockTest` (superficie, cargando → listo, etiqueta «Simulado»), `RotationTest` (gira con `activity.requestedOrientation`), `EnvironmentBadgeTest`, `UpdateRequiredScreenTest` (el botón invoca `openStore`), `UserPreferencesDataStoreTest`, `FontScaleTest` (`fontScale = 2f`), `UiModeTest` (cambia el modo con `UiModeManager.setApplicationNightMode`, dispositivo de pruebas con API 31 o superior; tema oscuro y escenario sin cambios). Sin UiAutomator.
- **De extremo a extremo / manual (certificación):** RF-016 y RF-004 con el motor real en Motorola (Android 15) y Galaxy S24 Ultra (Android 16); RF-017 en la consola de Crashlytics; manifiesto fusionado de `mockDevDebug` con la analítica desactivada (RF-019) y solo los permisos `INTERNET`, `ACCESS_NETWORK_STATE` y `WAKE_LOCK` (sin `AD_ID`), y de `unityDevDebug` con un solo LAUNCHER; instalación simultánea dev y prod; primer arranque en modo avión (RF-022); medición de arranque y de tamaños (RNF-001, RNF-005); TalkBack (RNF-004).

## 10. Cumplimiento de la constitución

| Principio | Cómo lo cumple este plan |
|-----------|--------------------------|
| P1 | `:core:model`, `:core:common`, `:core:signavatar-mock`, `:feature:launch:domain` y `:feature:stage:domain` aplican `makisimi.jvm.library`; todos los puertos, incluido `AppLogger`, están en `:core:model`; `audit_modules.py` en «Antes de terminar» |
| P2 | Las features dependen solo de su `domain`, `:core:model`, `:core:common`, `:core:designsystem`, `:core:ui`; los adaptadores solo de `:core:model` y `:core:common` (el simulado no dibuja); `:app` compone todo; sin lista blanca |
| P3 | Solo `:core:signavatar` depende de `:core:unity` (en ejecución) y del jar (en compilación) y su API pública no expone tipos de Unity, así que `:app` tampoco los ve; `AvatarSurface` en `:core:ui`; flavor `mock` compila sin la carpeta; `check_forbidden_imports.py` |
| P4 | `LaunchContract` y `StageContract` con `UiState` inmutable, intents y efectos sellados; `onIntent` única entrada; Route/Screen separadas; errores como tipos (`EngineFailure`, `Gate`); ninguna cadena remota (D-16) |
| P5 | `MakiTheme` con tokens claro/oscuro, componentes `Maki*`, `strings.xml`; `check_design_tokens.py`; `MakiThemeContrastTest` |
| P6 | `AppResult` y `ConfigFetchFailure`; `SignAvatarEvent.Failed`; `CancellationException` relanzada en adaptadores; `AppLogger.error` → no fatal; detekt con `TooGenericExceptionCaught`, `SwallowedException` y `PrintStackTrace` (sin resolución de tipos) y `check_forbidden_imports.py` para `android.util.Log`, cuyo único uso permitido es `LogcatAppLogger` (constitución 1.0.2, D-22) |
| P7 | Catálogo único; `check_versions.py`; plugins de convención con toda la configuración (flavors, R8, Firebase, guardia); módulos con solo `namespace` y dependencias; sin `buildSrc`; sin Foojay; `verification-metadata.xml` generado con `google-services.json` presente y el módulo Unity sincronizado (para que incluya los plugins de Firebase y las variantes `unity*`), revisado en cada cambio del catálogo |
| P8 | Sin texto del usuario en analítica ni registros (`AnalyticsEvent` tipado, RNF-002); analítica apagada en el manifiesto hasta el consentimiento; permisos: `INTERNET` propio y los normales que fusiona Firebase (`ACCESS_NETWORK_STATE`, `WAKE_LOCK`), con `AD_ID` eliminado del manifiesto; `network_security_config` sin texto claro; `exported` solo `MainActivity`; R8 completo con exactamente las reglas de conservación de la 1.0.1; `audit_security.py` con SEC031 ampliado y `core/unity/` excluido |
| P9 | `BuildConfig` por flavor desde el plugin; Remote Config con defaults locales y `check_remote_config.py` (claves, valores y lecturas); arranque en modo avión en la certificación |
| P10 | Esta funcionalidad nace de la spec 001 aprobada; gancho `commit-msg` y `check_commit_message.py`; `validate.py` en «Antes de terminar» |

## 11. Auditoría de consistencia

<!-- La rellena la auditoría (puerta 2). El plan no se aprueba sin «APROBADA». -->

**Resultado:** APROBADA
**Fecha:** 2026-10-18

Tres rondas de auditoría hechas por un agente independiente que solo recibió la constitución, la spec, el plan y el procedimiento de la etapa 4, y que simuló el grafo de módulos contra `audit_modules.py` y contrastó las afirmaciones técnicas con la exportación real de Unity, `AppTestVersiones` y `testunity`. Ronda 1: RECHAZADA (7 bloqueantes, 17 menores: H-01 a H-24). Ronda 2: RECHAZADA (1 bloqueante, 16 menores: H-25 a H-41; motivó la enmienda 1.0.2). Ronda 3: APROBADA con 13 observaciones menores (H-42 a H-54), incorporadas en esta versión. Los 54 hallazgos están cerrados; las enmiendas 1.0.1 y 1.0.2 de la constitución salieron de H-02, H-14, H-15 y H-25.

| Comprobación | Resultado | Observaciones |
|--------------|-----------|---------------|
| Cada requisito de spec.md tiene diseño y prueba | Cumple | `validate.py` sin errores; RF-001 a RF-026 y RNF-001 a RNF-006 con componentes y prueba en §4; las pruebas manuales (motor real, consola de Crashlytics, modo avión, tamaños) están justificadas; H-46 y H-47 añadieron las pruebas que faltaban en RF-003 y RF-008 |
| Nada del plan excede el alcance de spec.md | Cumple | `update_message`, `UserProperty`, Room/KSP y los componentes sin uso se retiraron (H-16, H-39, H-50) |
| Ningún principio de la constitución se incumple | Cumple | P1 a P10 con verificación realizable: grafo simulado 0 errores y 0 avisos con D-17; `check_forbidden_imports.py` (1.0.2); `AD_ID` eliminado del manifiesto (H-45); reglas de R8 exactamente las de la 1.0.1 |
| El stack usado está autorizado | Cumple | Todo lo de D-12 figura en la tabla 1.0.2 o en su cláusula de última estable; sin Foojay, UiAutomator ni Espresso-Intents (D-11, D-23, H-54) |
| Se reutiliza lo existente; no hay abstracciones duplicadas | Cumple | Puerto y modelos portados de Rimaq con los cambios declarados; un solo `AppLogger` (D-15); una sola superficie de sustitución (D-04); una sola forma de parametrizar Koin (H-32) |
| Cada caso límite y cada RNF tiene respuesta | Cumple | Los 12 casos límite en §4; RNF-005 y RNF-006 con riesgo y mitigación (§8) y presupuesto de TestKit (H-52) |

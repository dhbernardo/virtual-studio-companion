# Plan técnico 005: Ajustes y acerca de

> **Estado:** Aprobado
> **Especificación:** [spec.md](spec.md) · **Constitución:** `docs/constitution.md`
> **Versión 3 (2026-10-22):** aprobada el 2026-10-22 por delegación de David, con su aprobación del 2026-10-24, tras la segunda ronda de la puerta 2 del mismo día (tres enfoques independientes sobre la versión 2: cobertura y pruebas (L1), arquitectura y simplicidad (L2), y fallos en la ejecución (L3)): 37 hallazgos, 1 bloqueante, 8 mayores y 28 menores, en H-70 a H-106 (§11), con sus resoluciones incorporadas. Cambia sobre todo:
> - La política y las dos licencias se abren por tres rutas sin argumentos, porque un enum como argumento de una ruta tipada cierra al arrancar cualquier variante minimizada con R8 (D-03, H-82).
> - La app deja de fijar el modo noche del sistema: el splash es igual en claro y en oscuro, y fijarlo solo llevaba cambios de configuración al motor real (D-09, A-19, H-94). Salen `nightModeFor`, `SystemBarsThemeTest`, `cmd uimode` y las revisiones de `UiModeTest` y `ThemeIdentityTest`.
> - `setTheme` y `setAnalyticsConsent` devuelven `AppResult` (revisa 004 D-18), y la escritura ya no se comprueba releyendo (D-10, H-83).
> - Las versiones publicadas de la política son archivos versionados en `docs/privacidad/`, sin registro de huellas; una versión es un borrador hasta publicarse, y una prueba en el teléfono compara los textos legales con sus referencias (D-04, A-20, H-84, H-95, H-96).
> - La 005 crea `MakiTopBar` y el `onClickLabel` de `MakiNavigationRow` en su [B3], sin condición, sin pedir nada a la 004 y sin tocar `:feature:avatar` (D-14, H-70).
> - La guardia de las acciones externas es una ventana fija de 2 s, el lanzador distingue `Failed`, la ficha tiene una sola cadena (`StoreLink.candidates`) y la corrección de `openStore` sale de la 005 a su propio `fix(app)` de la 001 (D-05, D-07, D-15).
> - La versión del catálogo empieza en `Loading` y la de la app llega como valor (D-12, H-71); la lista de licencias cubre también las dependencias transitivas (D-13, A-21); la navegación descarta el segundo toque mirando la entrada actual, no el ciclo de vida, y el fundido de 700 ms deja de tragarse toques (D-02, H-74).
>
> **Versión 2 (2026-10-22):** incorpora la primera ronda de la puerta 2 del mismo día (tres enfoques independientes sobre la versión 1: cobertura y pruebas, arquitectura y simplicidad, y fallos en la ejecución): 49 hallazgos, 3 bloqueantes, 14 mayores y 32 menores, en H-21 a H-69 (§11). Cambia sobre todo:
> - «Compartir» deja de tener respaldo propio, porque el selector del sistema nunca falla al abrirse (RF-021, A-14).
> - La política cuenta también lo que envía Firebase por su cuenta, no promete un borrado que no se puede cumplir, fija los plazos de conservación y la edad del público, y su página publicada guarda las versiones anteriores (§3, D-04, D-19, A-05, A-07, A-15).
> - `app_opened` solo se registra si la analítica estaba activa al arrancar, como dice 001 RF-020, así que conceder el consentimiento no registra ningún evento de la app (D-11, RF-012, A-10).
> - El lanzador sigue por sí mismo la Activity reanudada, y sus intents se prueban interceptándolos (D-05).
> - El modo noche de la app se decide con una función pura, y las pruebas dejan de escribir el mismo ajuste que la app (D-09, D-20).
> - La puerta de arranque espera también al tema (revisa 004 D-06).
> - Se simplifican piezas: salen `MailtoUri`, `GetPublisherConfigUseCase` y tres clases instrumentadas; los casos de uso se agrupan en `SettingsUseCases`; el estado es sellado mientras se lee.
>
> §12 recoge los cambios de la spec que salen de esta ronda. Ningún hallazgo se descarta entero; sí se descartan, con su motivo, algunas alternativas que proponían (§11).
> **Versión 1 (2026-10-22):** primer borrador. Se apoya en la spec en borrador (A-01 a A-03, con A-02 reescrita en el árbol de trabajo) y en la auditoría de la spec del mismo día: 20 hallazgos (2 bloqueantes, 13 mayores y 5 menores), numerados de H-01 a H-20 en el orden en que llegaron. El plan está escrito sobre la spec que resulta de aplicarlos, y ese texto, con los requisitos y los escenarios exactos, está en §12. RF-011 a RF-021, RNF-004 y RNF-005 solo existen en §12 hasta que entren en `spec.md`.
> **Enmienda de la spec (H-35, H-81):** §12 entró en `spec.md` el 2026-10-22, aprobada por la delegación de David y con su aprobación del 2026-10-24, y la segunda ronda le añadió A-19 a A-21 (§12). Pendiente: el commit `docs(specs): …` que lleva la spec enmendada y este plan aprobado. Se hace antes de desglosar las tareas; esta revisión no hace commits.
>
> **Desglose antes de certificar la 004 (T01):** las tareas se desglosaron antes de certificar la 004 y antes del commit `docs(specs)` de la spec y del plan, con la T01 como puerta, decidido por delegación de David, con su aprobación del 2026-10-24. La T01 comprobó el 2026-10-23 que los nombres que este plan toma de la 004 existen con la forma de §2 y §5 (`evidencia.md`); no cambió ninguno.
>
> **Depende de:** que la 004 esté terminada y certificada. De ella salen:
> - el grafo `SettingsGraph` con `SettingsRoute` y `AvatarRoute`, y la fila «Avatar»;
> - `MakiNavigationRow` (sin `onClickLabel`, que añade la 005), `MakiSwitchRow`, `MakiConfirmDialog`, `SettingChanged` y `SettingChange`;
> - `holdsSplash` (004 D-06);
> - la regla de D-18, con `FakeUserPreferencesRepository.failWrites`.
>
> La 005 no pide nada a la 004 antes de que esta se construya (H-70). También depende de que la 012 esté certificada, porque aquí se adaptan sus pruebas de Ajustes (§3). Si la 004 cambia algún nombre al implementarse, este plan se ajusta antes de desglosar las tareas.
> **Revisa decisiones de otras funcionalidades:**
> - 001 D-23: `StoreLink` se muda a `:core:model` y gana `candidates`. La corrección de `openStore` no es de la 005: D-15 la describe y se hace como corrección de la 001, en su propio commit `fix(app)` (H-87).
> - 001, `MainActivity`: el tema elegido manda en las barras del sistema (D-09).
> - 001, `LaunchViewModel`: `app_opened` solo se registra si la analítica estaba activa al arrancar, que es lo que pide 001 RF-020 (D-11).
> - 001, manifiesto: se apaga el registro automático de pantallas de Firebase (D-19).
> - 004 D-06: `holdsSplash` espera también a la preferencia de tema (D-09).
> - 004 D-08: la fila «Avatar» pasa del marcador de `:app` a la pantalla de Ajustes de la feature, con su etiqueta de prueba.
> - 004 D-10: `MakiNavigationRow` gana `onClickLabel` y `MakiChoiceChips` baja siempre de línea, también en el encuadre y los modos de la pantalla Avatar (D-14).
> - 004 D-18: `setTheme` y `setAnalyticsConsent` devuelven `AppResult<Unit, PreferenceWriteFailure>`; las demás escrituras no cambian (D-10).
> - 012 RF-013 y A-06: el marcador se sustituye, como preveían, y `MainActivityMockTest` e `IdentityShadowsTest` se adaptan.
>
> Cada revisión se anota como «Revisada por la 005» en el plan revisado, en la primera tarea de la 005, con un commit `docs(specs)`. Ninguna cambia la spec de otra funcionalidad.
> **Boceto:** Ajustes sigue `specs/012-identidad-visual/bocetos/Ajustes.dc.html`, que David aprobó en la 012, con las correcciones de la spec (A-04): sin la tarjeta del avatar actual, sin la velocidad y sin el encuadre. «Acerca de», «Licencias» y los documentos no tienen boceto. Se construyen solo con componentes `Maki*` y David revisa las capturas en claro y en oscuro en la certificación.

## 1. Resumen del enfoque

Dos módulos nuevos, `:feature:settings:domain` y `:feature:settings:presentation`, sustituyen el marcador de Ajustes de la 012 por cuatro pantallas dentro del grafo `SettingsGraph` que dejó la 004: Ajustes, «Acerca de», «Licencias» y un documento genérico, que muestra la política de privacidad o el texto de una licencia, cada uno por su propia ruta sin argumentos (D-03). `:app` los registra y los une con callbacks. Así la píldora sigue en Ajustes por la jerarquía del destino, Atrás vuelve a la pantalla anterior y volver a la sección reabre la última que estaba abierta, como pasa con Avatar (D-02).

**Ajustes.** Tiene cuatro tarjetas, en el orden de A-04:

- «Apariencia»: el tema, con chips de selección que bajan de línea con letra grande.
- «Avatar»: la fila de la 004.
- «Privacidad»: el interruptor de la 004, la explicación y el enlace a la política.
- «Acerca de»: la tarjeta de la 012, que ahora se puede pulsar y muestra la versión del catálogo guardado.

**Guardar.** La pantalla enseña siempre lo que está guardado y, hasta la primera lectura, no marca ningún tema ni compone el interruptor. El tema y el consentimiento se escriben por el puerto de preferencias, que devuelve el resultado de esas dos escrituras como `AppResult` (revisa 004 D-18): ninguna lanza, y un fallo es un valor. Si el valor no quedó guardado, la opción sigue como estaba y aparece «No se pudo guardar el cambio. Inténtalo de nuevo.». El interruptor manda «conmutar», que se resuelve contra lo guardado, así que dos toques seguidos activan y desactivan (D-10).

**El tema en toda la app.** `LaunchRoute` ya lo aplica a toda la interfaz. Lo que falta lo pone `:app`: `MainActivity` vuelve a fijar las barras del sistema con el tema efectivo. La puerta de arranque espera a leer el tema, así que el primer fotograma del contenido ya sale con él. La app no fija el modo noche del sistema: el splash es igual en claro y en oscuro, y fijarlo solo cambiaba la configuración que recibe el motor (D-09, A-19).

**Analítica.** El consentimiento lo sigue aplicando `ApplyAnalyticsConsentUseCase`, como hoy. El interruptor solo guarda concedido o denegado y no registra nada. `app_opened` solo se registra cuando la app arranca con la analítica activa, y el cambio de tema registra `setting_changed` con `setting = theme` (D-11). El registro automático de pantallas de Firebase se apaga (D-19).

**Documentos.** La política y las licencias se leen dentro de la app y sin red. Son recursos divididos en bloques, con unas reglas de escritura que una comprobación vigila, y la pantalla de documento los pinta como encabezados y párrafos. La página publicada de la política se genera con un script a partir del mismo recurso y con el correo de prod. Cada versión publicada queda en el repositorio como `docs/privacidad/<fecha>.html`, que el script no deja cambiar; hasta publicarse, una versión es un borrador. Una prueba en el teléfono compara los textos que muestra la app con sus referencias (D-04, A-20).

**Lo que sale de la app.** La versión publicada, el correo, la tienda y compartir pasan por un puerto nuevo, `ExternalAppLauncher`, con peticiones tipadas:

- el dominio decide qué se pide y en qué orden se prueban los respaldos;
- un adaptador de `:app` convierte cada petición en un intent y lo lanza desde la Activity reanudada, que sigue por su cuenta. Sabe que falta una app porque falla al abrirla; si no puede lanzar nada (sin Activity reanudada), lo registra y no se ofrece ningún respaldo;
- las pruebas de las pantallas usan un lanzador falso, y las del adaptador interceptan los intents reales (D-05).

Si ninguna app atiende la versión publicada, el correo o la ficha, un diálogo muestra la dirección o el enlace con «Copiar» (D-07). Para compartir, el selector del sistema ya dice si ninguna app puede recibir el texto.

**Configuración por entorno.** La dirección publicada y el correo de contacto vienen de propiedades de Gradle, pasan a `BuildConfig` y llegan a un tipo de `:core:model`. Dev y qa usan los marcadores de `example.com`. Una tarea de comprobación falla si siguen ahí, y se engancha a la tarea que empaqueta el bundle de tienda de prod (D-08).

**Licencias.** Son una lista escrita a mano, con los textos completos de Apache 2.0, de la OFL 1.1 y, por A-22, de la BSD-3-Clause de Protocol Buffers y de la MIT de Checker Framework, y un script que falla si una librería del catálogo de versiones no tiene su entrada. Las dependencias transitivas se revisan al escribir la lista, con una regla para las licencias que no sean las previstas (D-13, A-21).

**Sistema de diseño.** La 005 crea la barra superior (`MakiTopBar`) y el encabezado de apartado, da a la fila de navegación de la 004 su acción anunciada y a la tarjeta su pulsación, y hace que los chips bajen de línea (D-14).

**Lo que viene después.** Queda escrito, sin construir, dónde entran la voz de la 006 y las entradas de la 009 y la 010. Los casos de uso de Ajustes van agrupados, de modo que la 006 solo añade campos (D-18).

## 2. Componentes existentes a reutilizar

| Componente existente | Ubicación | Para qué se usa aquí |
|----------------------|-----------|----------------------|
| `SettingsGraph`, `SettingsRoute`, `AvatarRoute`, `navigation<SettingsGraph>`, sección de la píldora por la jerarquía del destino, `navigateToSection` con `restoreState` (004 D-08) | `app/.../navigation/`, `app/.../ui/MainScaffold.kt` | Los tres destinos nuevos entran en el mismo grafo, así que la píldora sigue en Ajustes y volver a la sección reabre la última pantalla (RF-020) |
| `SettingsPlaceholderScreen` y su `AboutCard` (`MakiCard` `TopStart` en `primaryContainer`, plana, logo, versión y aviso, un solo nodo «Acerca de»), `MainTestTags` (`PLACEHOLDER`, `ABOUT`, `ABOUT_LOGO`; `AVATAR_ENTRY` de la 004) | `app/.../ui/` | Se sustituyen. La tarjeta pasa a la feature con el mismo aspecto y gana la versión del catálogo, el chevrón y la pulsación. Las etiquetas pasan a `SettingsTestTags` |
| `MakiNavigationRow`, `MakiSwitchRow`, `MakiConfirmDialog` (004 D-10) | `core/designsystem/.../components/` | Las filas de Ajustes, de «Acerca de», de «Licencias» y la de «Ver la versión publicada», el interruptor de la analítica y el diálogo de copiar. La fila gana `onClickLabel` en el [B3] de la 005 (D-14) |
| La barra de la pantalla Avatar (004 T58: Atrás y título, dentro de `:feature:avatar`) | `feature/avatar/presentation/` | Modelo del aspecto de `MakiTopBar`, que la 005 crea en `:core:designsystem` sin tocar esa pantalla (D-14, H-70) |
| `MakiCard`, `MakiLogoBadge`, `MakiChoiceChips`, `MakiButton` (`Text`), `MakiIconButton`, `MakiSnackbarHost`, `MakiIcons.Ui` (`back`, `chevronRight`, `info`), `@MakiPreviews`, `MakiHeroCorner` | `core/designsystem/` | Tarjetas con las esquinas del boceto, el tema, el enlace a la política (que no sale de la app, así que no necesita acción anunciada) y los avisos. No hacen falta iconos nuevos |
| `UserPreferencesRepository` (`theme`, `setTheme`, `analyticsConsent`, `setAnalyticsConsent`), `ThemePreference`, `AnalyticsConsent`, la regla «ninguna escritura lanza» (004 D-18), `FakeUserPreferencesRepository` (`themeState`, `consentState`, `failWrites`); `AppResult` y el patrón de `CatalogWriteFailure` | `core/model/.../preferences/`, `core/datastore/`, `core/testing/`, `core/common/`, `core/model/.../catalog/` | Guardar el tema y el consentimiento, y probar las escrituras que fallan (RF-013, RF-014). Esas dos escrituras pasan a devolver `AppResult<Unit, PreferenceWriteFailure>` (D-10, H-83) |
| `ApplyAnalyticsConsentUseCase` (concedido enciende la recogida; desconocido y denegado la apagan; denegado además `resetData()`), lanzado por `LaunchViewModel` | `feature/launch/domain/`, `feature/launch/presentation/` | Aplica lo guardado (RF-002), sin duplicarlo: la 005 solo escribe la preferencia |
| `LaunchViewModel` (`app_opened` una vez), `LaunchUiState` (`preference`, `resolvedTheme`; `holdsSplash` de la 004), `LaunchRoute` (aplica `MakiTheme`) | `feature/launch/` | El tema guardado ya llega a toda la app sin recrear nada. `MainActivity` lee de ese estado el tema efectivo para las barras (D-09). La 005 hace anulable `preference` para que el splash espere al tema, y limita `app_opened` a la analítica activa al arrancar (D-11) |
| `AnalyticsEvent.SettingChanged(SettingChange)`, `AnalyticsEventMapper` (único sitio que fija `setting_changed`, `setting` y `setting_value`), `FakeAnalyticsTracker` (`ALLOWED_PARAMETERS`, `parametersOf`) (004 D-12) | `core/model/.../analytics/`, `core/analytics/`, `core/testing/` | El evento del tema con `SettingChange.Theme` (RF-010) |
| `analyticsModule` con `FirebaseAvailability` (sin Firebase configurado da el rastreador nulo, `NoOpAnalyticsTracker`, que es `internal`) | `core/analytics/`, `core/model/.../app/` | El caso de las variantes sin analítica, probado en la JVM a través del grafo (H-28) |
| `SignCatalogRepository.version` (nulo hasta sembrar o si falla la lectura), `FakeSignCatalogRepository.catalogState`; patrón de `ObserveCatalogVersionUseCase` (003) | `core/model/.../catalog/`, `core/testing/`, `feature/catalog/domain/` | La versión del catálogo guardado (RF-004, RF-015, RF-019). El caso de uso del catálogo no se importa (P2): la 005 tiene el suyo (D-12) |
| `AppInfo` (`versionName`, `versionCode`, `environment`, `engine`, `storeApplicationId`) y `appInfoFromBuildConfig()`; `LaunchViewModel` recibe `AppInfo` como valor | `core/model/.../app/`, `app/.../di/AppModule.kt` | La versión de la app, el detalle del asunto y el id de producción de la ficha. Es el precedente de pasar `PublisherConfig` como valor al ViewModel del documento (H-43) y `AppInfo` a los de Ajustes y «Acerca de» (H-71) |
| `TranslateUseCases` y `AvatarSettingsUseCases` (004) | `feature/translate/domain/`, `feature/avatar/domain/` | Patrón de `SettingsUseCases` (D-01) |
| `StoreLink` (función pura, `market://` o la ficha web) y `StoreLinkTest` | `feature/launch/presentation/` | Se muda a `:core:model` y gana `candidates`, la cadena de la ficha que usa el dominio de la 005 (D-15) |
| `MainActivity.openStore` y `isMarketAvailable` (001 D-23) | `app/.../MainActivity.kt` | Patrón del `try`/`catch` de `ActivityNotFoundException`. La 005 no los cambia: su corrección es de la 001 y va en su propio commit (D-15, H-87) |
| `appModule` (`AppInfo` y `RemoteConfigPolicy` desde `BuildConfig`, `createdAtStart` de `CatalogSyncStarter`), `GatewayEngineAvailabilityMonitor` (adaptador que vive en `:app`) | `app/` | `PublisherConfig`, `DeviceModel` y el lanzador, que se crea al arrancar como el monitor del motor (D-05) |
| `AndroidApplicationConventionPlugin` (campos por flavor, `configureUnityGuard`, `makisimiVariants`), `FlavorsBuildTest`, `UnityGuardBuildTest`, `TestKitProject` | `build-logic/convention/` | Los dos valores por entorno y su guardia. Sus casos de TestKit entran en el proyecto de `FlavorsBuildTest` (RNF-005, H-48) |
| `ObserveEffects`, `sectionBottomPadding()`, `LocalDockInset` | `core/ui/` | Efectos de un solo uso; las pantallas terminan encima de la píldora y del teclado |
| `MakiThemeContrastTest.pairsOf`, `MakiComponentsTest`, `FontScaleTest` (con la prueba que pone el `font_scale` real del sistema a 2,0 para los `Popup` y los diálogos), `ThemeIdentityTest` y `UiModeTest` (simulan el modo del teléfono con `setApplicationNightMode` y restablecen `MODE_NIGHT_AUTO`), `MainActivityMockTest`, `IdentityShadowsTest`, `CatalogEngineStatesTest` (patrón de `loadKoinModules` antes de lanzar la Activity), `CatalogTestSupport.openSection` y `waitForPlaybackIdle`, `TranslatorTestSupport` (`typeAndTranslate`), `MainTestTags.dockItem`, `AvatarTestSupport` (004), `FakeAppLogger` | `core/designsystem/src/test/`, `app/src/androidTest/`, `core/testing/` | Patrones de las instrumentadas nuevas y de la puesta a cero en `@Before` y `@After`. Se amplían en vez de crear otras |
| Evidencia T52 de la 012: `unityDevDebug` en el moto g84 en claro y en oscuro con `cmd uimode night`; instalación de `mockDevRelease` y `unityDevRelease` en el moto g84 (T53) | `specs/012-identidad-visual/evidencia.md` | Indicio de que el motor real tolera el cambio de modo del teléfono, que con D-09 es el único cambio de `uiMode` que le llega; y el procedimiento para la prueba con una compilación minimizada (H-82) |
| `tools/check_remote_config.py` (lee Kotlin con expresiones regulares), `tools/tests/test_checks.py` y sus `fixtures`, `scripts/sync_catalog.py` | `tools/`, `scripts/` | Patrón de `tools/check_licenses.py` y de `scripts/export_privacy_policy.py` y de sus pruebas |
| `core/designsystem/NUNITO-OFL.txt` (aviso «Copyright 2014 The Nunito Project Authors» y la OFL 1.1, con seis comillas rectas) | `core/designsystem/` | El texto de la licencia de Nunito que hoy no llega al APK (RF-008), escapado para `aapt2`, y la referencia con la que la prueba en el teléfono lo compara (D-04) |
| `gradle/verification-metadata.xml` | raíz | Primera lista de las dependencias transitivas candidatas a «Licencias» (Google Play services, el transporte de datos de Google, Dagger, javax.inject, Stately), que la tarea confirma con los dos `…ProdReleaseRuntimeClasspath` (D-13, A-21) |
| `data_extraction_rules.xml` y `backup_rules.xml` (solo `datastore/` va a la copia de seguridad); el manifiesto de la 001 (`firebase_analytics_collection_enabled=false`, `google_analytics_adid_collection_enabled=false`, permisos de publicidad quitados); `docs/firebase.md` («Permisos esperados en el manifiesto fusionado») | `app/src/main/`, `docs/` | Lo que la política dice de las copias de seguridad, de lo que se envía y de los permisos (§3, contenido de la política). El manifiesto gana una sola meta-data (D-19) |

## 3. Diseño

Cada archivo lleva el bloque en que cambia:

- **[B1]** modelo, configuración por entorno, lanzador, arranque y analítica;
- **[B2]** dominio;
- **[B3]** sistema de diseño;
- **[B4]** pantallas, navegación, tema del sistema y pruebas de la app;
- **[B5]** herramientas, documentos y certificación.

```text
settings.gradle.kts                                            [B2] (modificado) :feature:settings:domain y :feature:settings:presentation
app/build.gradle.kts                                           (modificado) implementation de los dos módulos nuevos: [B2] el dominio y [B4] la presentación
gradle.properties                                              (sin cambios hasta que David dé los valores) makisimi.prod.privacyPolicyUrl y makisimi.prod.contactEmail (D-08); el correo, makisimi.app@gmail.com en los tres entornos, desde el 2026-10-24 (spec A-23)

build-logic/convention/src/main/kotlin/
├── AndroidApplicationConventionPlugin.kt                      [B1] (modificado) PRIVACY_POLICY_URL y CONTACT_EMAIL por entorno desde propiedades de Gradle, con los marcadores por defecto; registra verifyProdStoreConfig y la engancha a package<Motor>ProdReleaseBundle (D-08)
└── com/makisimi/buildlogic/
    ├── PublisherProperties.kt                                 [B1] (nuevo) nombres de las propiedades, marcadores, escape para BuildConfig y la regla «es un marcador»
    └── VerifyStoreConfigTask.kt                               [B1] (nuevo) los dos valores como @Input; falla con el mensaje que nombra lo que falta
build-logic/convention/src/test/kotlin/FlavorsBuildTest.kt     [B1] (modificado) la línea esperada gana CONTACT_EMAIL y PRIVACY_POLICY_URL, y los casos de la guardia van sobre el mismo proyecto TestKit (H-48)

core/model/src/main/kotlin/com/makisimi/core/model/
├── app/PublisherConfig.kt                                     [B1] (nuevo) dirección publicada de la política y correo de contacto del entorno
├── app/DeviceModel.kt                                         [B1] (nuevo) fabricante y modelo, con la etiqueta pura del asunto (D-16)
├── app/StoreLink.kt                                           [B1] (movido desde feature/launch/presentation; misma firma, más candidates y web, D-15)
├── external/ExternalAppLauncher.kt                            [B1] (nuevo) puerto, ExternalRequest y ExternalOutcome con Opened, NoApp y Failed (D-05)
├── preferences/UserPreferencesRepository.kt                   [B1] (modificado) setTheme y setAnalyticsConsent devuelven AppResult<Unit, PreferenceWriteFailure> (revisa 004 D-18; D-10)
├── preferences/PreferenceWriteFailure.kt                      [B1] (nuevo) fallo sellado de esas dos escrituras, como CatalogWriteFailure
└── analytics/AnalyticsEvent.kt                                [B1] (modificado) SettingChange.Theme(ThemePreference), en la jerarquía de la 004
core/model/src/test/kotlin/.../DeviceModelTest.kt, StoreLinkTest.kt (movida, con candidates)  [B1]
core/analytics/src/main/kotlin/com/makisimi/core/analytics/AnalyticsEventMapper.kt  [B1] (modificado) theme → system, light o dark
core/analytics/src/test/kotlin/.../AnalyticsEventMapperTest.kt [B1] (modificado)
core/datastore/src/main/kotlin/.../DataStoreUserPreferencesRepository.kt  [B1] (modificado) las dos escrituras devuelven Success o Failure(Storage); la IOException se sigue registrando como en 004 D-18
core/datastore/src/test/kotlin/.../DataStoreUserPreferencesRepositoryTest.kt  [B1] (modificado) con el archivo ilegible, guardar el tema y el consentimiento devuelven el fallo y no lanzan (§8, H-60)
core/testing/src/main/kotlin/com/makisimi/core/testing/
├── FakeExternalAppLauncher.kt                                 [B1] (nuevo) guarda cada petición y contesta según la petición, con una función configurable (H-22)
├── FakeUserPreferencesRepository.kt                           [B1] (modificado) con failWrites, setTheme y setAnalyticsConsent devuelven Failure(Storage) y no cambian nada
└── FakeAnalyticsTracker.kt                                    [B1] (modificado) parametersOf con el tema
core/testing/src/test/kotlin/.../FakesTest.kt                  [B1] (modificado)
feature/launch/presentation/src/main/.../StoreLink.kt          [B1] (borrado; LaunchRoute y MainActivity lo importan de :core:model)
feature/launch/presentation/src/main/.../LaunchContract.kt     [B1] (modificado) preference anulable hasta la primera lectura; holdsSplash espera también a ella (revisa 004 D-06, H-61)
feature/launch/presentation/src/main/.../LaunchViewModel.kt    [B1] (modificado) app_opened solo si la primera lectura del consentimiento lo deja activo (D-11, H-38)
feature/launch/presentation/src/test/.../LaunchViewModelTest.kt [B1] (modificado) los casos de D-11 y del splash
app/src/main/AndroidManifest.xml                               [B1] (modificado) google_analytics_automatic_screen_reporting_enabled=false (D-19)
app/src/main/kotlin/com/makisimi/app/
├── di/AppModule.kt                                            [B1] (modificado) PublisherConfig desde BuildConfig, DeviceModel desde Build y el lanzador en una sola definición del puerto con createdAtStart (H-90)
├── external/IntentExternalAppLauncher.kt                      [B1] (nuevo) adaptador del puerto: sigue la Activity reanudada y lanza los intents; close() interno para las pruebas (D-05)
└── MainActivity.kt                                            [B1] (modificado) importa StoreLink de :core:model; openStore no cambia (D-15)
app/src/test/kotlin/com/makisimi/app/
└── KoinGraphTest.kt                                           [B1] (modificado) Application y LegalDocumentId en handBuilt; «PublisherConfig refleja el BuildConfig del entorno»; el lanzador se crea al arrancar; ningún single creado bajo demanda recibe un puerto que las instrumentadas sustituyen (D-20)

feature/settings/domain/                                       [B2] (nuevo, makisimi.jvm.library)
├── build.gradle.kts                                           solo dependencias: :core:model, :core:common y koin-core; :core:testing en pruebas
└── src/main/kotlin/com/makisimi/feature/settings/domain/
    ├── ObserveThemePreferenceUseCase.kt
    ├── SelectThemeUseCase.kt                                  guarda si cambia y registra solo si quedó guardado (RF-001, RF-010, RF-013)
    ├── ObserveAnalyticsSharingUseCase.kt                      concedido se ve activado; desconocido y denegado, desactivado (A-07)
    ├── SetAnalyticsSharingUseCase.kt                          guarda concedido o denegado y da el resultado; no registra eventos (RF-002, RF-012, RF-014)
    ├── SettingSaveResult.kt
    ├── ObserveStoredCatalogVersionUseCase.kt                  SignCatalogRepository.version (RF-004, RF-015, RF-019); la versión de la app llega como valor (H-71)
    ├── SettingsUseCases.kt                                    los cinco de Ajustes agrupados, como TranslateUseCases; la 006 añade aquí los suyos (H-66)
    ├── GetContactDetailUseCase.kt                             «1.0.0 (1) · motorola moto g84 5G», más « · dev · mock» fuera de prod (A-16)
    ├── OpenExternalUseCase.kt                                 ExternalAction, ExternalResult, MissingApp y la cadena de respaldos (A-14)
    └── SettingsDomainModule.kt                                settingsDomainModule: factoryOf de los casos de uso y de SettingsUseCases
feature/settings/domain/src/test/kotlin/...                    [B2] una clase por caso de uso (§9)

core/designsystem/src/main/kotlin/com/makisimi/core/designsystem/components/
├── MakiTopBar.kt                                              [B3] (nuevo) Atrás con su nombre y el título como encabezado, con el aspecto de la barra de la pantalla Avatar (D-14, H-70)
├── MakiSectionHeader.kt                                       [B3] (nuevo) encabezado de apartado del boceto: labelLarge en onSurfaceVariant, en mayúsculas, heading()
├── MakiNavigationRow.kt                                       [B3] (modificado, de la 004) onClickLabel opcional, con null por defecto: ninguna llamada de la 004 cambia
├── MakiCard.kt                                                [B3] (modificado) onClick y onClickLabel opcionales: botón de un solo nodo con la pulsación recortada a su forma
└── MakiChoiceChips.kt                                         [B3] (modificado) siempre FlowRow con selectableGroup en vez de la fila desplazable, sin parámetro nuevo (H-89)
core/designsystem/src/test/kotlin/.../MakiThemeContrastTest.kt [B3] (modificado, solo si falta) graphic(onPrimaryContainer / primaryContainer) para el chevrón de la tarjeta
app/src/androidTest/kotlin/com/makisimi/app/MakiComponentsTest.kt [B3] (modificado) los dos componentes nuevos y los tres ampliados; los casos de los chips de la 004 se adaptan a FlowRow
app/src/androidTest/kotlin/com/makisimi/app/FontScaleTest.kt   [B3] (modificado, solo si un caso de la 004 da por hecha la fila desplazable de los chips)

feature/settings/presentation/                                 [B4] (nuevo, makisimi.android.feature)
├── build.gradle.kts                                           namespace = "com.makisimi.feature.settings.presentation" e implementation(project(":feature:settings:domain"))
├── src/main/kotlin/com/makisimi/feature/settings/presentation/
│   ├── settings/SettingsContract.kt                           SettingsUiState con SettingsPreferencesUi sellado, SettingsUiIntent, SettingsUiEffect (§5)
│   ├── settings/SettingsViewModel.kt                          recibe SettingsUseCases; escrituras en orden con un Mutex; conmutar se resuelve contra lo guardado (D-10)
│   ├── settings/AppSettingsRoute.kt                           recoge el estado, traduce los efectos a callbacks y a avisos
│   ├── settings/AppSettingsScreen.kt                          título y cuatro tarjetas en el orden de A-04, columna desplazable con sectionBottomPadding()
│   ├── settings/components/AppearanceCard.kt                  MakiCard BottomStart: «Apariencia», «Tema» y MakiChoiceChips
│   ├── settings/components/AvatarCard.kt                      MakiCard BottomEnd con la fila «Avatar» de la 004
│   ├── settings/components/PrivacyCard.kt                     MakiCard TopEnd: «Privacidad», MakiSwitchRow, explicación de A-15 y «Política de privacidad»
│   ├── settings/components/AboutCard.kt                       MakiCard TopStart plana en primaryContainer, pulsable: logo, versión, catálogo y chevrón
│   ├── about/AboutContract.kt, AboutViewModel.kt, AboutAppRoute.kt, AboutAppScreen.kt
│   ├── licenses/LicensesContract.kt, LicensesViewModel.kt, ThirdPartyLicensesRoute.kt, ThirdPartyLicensesScreen.kt
│   ├── licenses/ThirdPartyNotices.kt                          la lista a mano de A-13 y A-21 y, aparte, un internal val con los prefijos de coordenadas de cada entrada, que lee check_licenses.py (D-13, H-92)
│   ├── document/LegalDocumentId.kt                            PrivacyPolicy, Apache2, Ofl11 (enum sin @Serializable: no viaja en ninguna ruta, D-03, H-82)
│   ├── document/LegalDocumentContract.kt, LegalDocumentViewModel.kt, LegalDocumentRoute.kt, LegalDocumentScreen.kt
│   ├── document/LegalBlocks.kt                                bloques «## encabezado» y párrafos; sustituye {contacto} (D-04)
│   ├── document/LegalDocumentContent.kt                       de cada LegalDocumentId a su título, su fecha legible (solo la política) y su string-array
│   ├── external/ExternalActionsHandler.kt                     guardia fija de 2 s y diálogo de copiar, compartido por «Acerca de» y el documento (D-07)
│   ├── external/CopyDialog.kt                                 MakiConfirmDialog con «Copiar» y «Cerrar»; copia con LocalClipboard y avisa hasta Android 12
│   ├── external/CopyKind.kt                                   CopyKind y su correspondencia con MissingApp (H-32)
│   ├── CatalogVersionUi.kt
│   ├── SettingsTestTags.kt                                    SCREEN, THEME, ANALYTICS, PRIVACY_LINK, AVATAR_ENTRY, ABOUT_CARD, ABOUT_LOGO, ABOUT_SCREEN, LICENSES, DOCUMENT…
│   └── SettingsModule.kt                                      settingsModule: viewModelOf de los cuatro ViewModels (el del documento recibe su LegalDocumentId por parámetro)
└── src/main/res/values/
    ├── strings.xml                                            textos de las pantallas (§5)
    ├── legal_privacy_policy.xml                               fecha ISO, fecha legible y string-array de bloques de la política (contenido más abajo; formato de D-04)
    └── legal_licenses.xml                                     nombres, autores y licencias; bloques de Apache 2.0 y de la OFL 1.1 (translatable="false", formato de D-04)
feature/settings/presentation/src/test/kotlin/...              [B4] SettingsViewModelTest, AboutViewModelTest, LicensesViewModelTest, LegalDocumentViewModelTest, LegalBlocksTest, ThirdPartyNoticesTest

app/src/main/kotlin/com/makisimi/app/
├── navigation/Routes.kt                                       [B4] (modificado) AboutRoute, LicensesRoute, PrivacyPolicyRoute, ApacheLicenseRoute y OflLicenseRoute, todas sin argumentos (D-03, H-82)
├── navigation/MainNavHost.kt                                  [B4] (modificado) AppSettingsRoute en SettingsRoute y los cinco destinos nuevos en SettingsGraph; deja de recibir appInfo
├── navigation/NavigationActions.kt                            [B4] (modificado) navigateInSettings(route) con launchSingleTop, y onlyIfCurrent(entry) para los callbacks (D-02, H-74)
├── ui/SettingsPlaceholderScreen.kt                            [B4] (borrado)
├── ui/MainTestTags.kt                                         [B4] (modificado) sin PLACEHOLDER, ABOUT, ABOUT_LOGO ni AVATAR_ENTRY, que pasan a SettingsTestTags
├── ui/MainScaffold.kt                                         [B4] (modificado) MainNavHost sin appInfo; la insignia de entorno lo sigue leyendo
├── ui/SystemBars.kt                                      [B4] (nuevo) SystemBars: enableEdgeToEdge con el estilo de barras del tema efectivo, también tras un cambio de configuración (D-09)
├── MainActivity.kt                                            [B4] (modificado) observa el tema efectivo del estado de arranque y aplica las barras
└── MakiSimiApplication.kt                                     [B2] settingsDomainModule y [B4] settingsModule en koinModules()
app/src/main/res/values/strings.xml                            [B4] (modificado) se van settings_about, settings_about_version, settings_about_validation, settings_avatar y settings_avatar_summary a la feature
app/src/main/res/values/colors.xml                             [B4] (modificado) system_bar_scrim_light y system_bar_scrim_dark, los de AndroidX, para la barra de navegación de tres botones (D-09; excepción documentada en docs/diseno.md, H-46)
app/src/test/kotlin/com/makisimi/app/
└── ConsentChainTest.kt                                        [B4] (nuevo) el interruptor de Ajustes y ApplyAnalyticsConsentUseCase juntos, con los fakes y con el rastreador nulo del grafo
app/src/androidTest/kotlin/com/makisimi/app/
├── SettingsTestSupport.kt                                     [B4] (nuevo) openSettings(), launchApp(overrides), resetSettings(), ClipboardGuard y el ajuste del font_scale real, que se muda desde FontScaleTest (D-20)
├── SettingsTest.kt, SettingsNavigationTest.kt, SystemThemeTest.kt                 [B4] (nuevos; SystemThemeTest junta las barras y el arranque, H-48)
├── AboutTest.kt, LegalDocumentTest.kt, LicensesTest.kt, IntentExternalAppLauncherTest.kt  [B4] (nuevos; AboutTest incluye la versión del catálogo, H-48, y el diálogo de copiar con la letra del sistema al 200 %, H-78)
├── MainActivityMockTest.kt, IdentityShadowsTest.kt            [B4] (modificados) etiquetas de SettingsTestTags; la tarjeta «Acerca de» es un botón; resetSettings() en @Before (D-20)
├── AvatarTestSupport.kt                                       [B4] (modificado, de la 004) openAvatar() entra por SettingsTestTags.AVATAR_ENTRY
├── ThemeIdentityTest.kt, UiModeTest.kt                        [B4] (modificados) solo resetSettings() en @Before; siguen simulando el teléfono con setApplicationNightMode (D-20)
└── FontScaleTest.kt                                           [B4] (modificado) Ajustes, «Acerca de», «Licencias» y los documentos al 130 % y al 200 %; resetSettings() en @Before
app/src/androidTest/assets/legal/apache-2.0.txt, ofl-1.1.txt   [B4] (nuevos) referencias de los textos de las licencias: el canónico de Apache y la copia de NUNITO-OFL.txt (D-04, H-95)

tools/check_licenses.py                                        [B5] (nuevo) RNF-004 y el formato de los dos recursos legales: escapes, fecha legible igual a la ISO y ofl-1.1.txt igual a NUNITO-OFL.txt (D-04, D-13)
tools/tests/test_check_licenses.py, tools/tests/fixtures/licenses/  [B5] (nuevos)
scripts/export_privacy_policy.py                               [B5] (nuevo) genera la página de la versión vigente con el correo de prod, escribe la referencia de las pruebas del teléfono y, con --publish, la versión de su fecha y el índice (D-04)
app/src/androidTest/assets/legal/privacy_policy.txt            [B5] (nuevo, lo escribe el script) los bloques de la política tal como los lee el script, con su caso en LegalDocumentTest (H-95)
docs/privacidad/                                               (sin archivos en la 005) lo escribe el script con --publish al publicar el primer bundle de tienda (D-04, A-20)
tools/tests/test_export_privacy_policy.py, tools/tests/fixtures/privacy/  [B5] (nuevos)
docs/arquitectura.md, docs/diseno.md, docs/firebase.md, AGENTS.md  [B5] (modificados)
specs/005-ajustes-y-acerca-de/spec.md                          (modificado antes de la segunda ronda de la puerta 2) §12; (después de la segunda ronda) A-19 a A-21 y sus referencias
specs/001-cimientos-del-proyecto/plan.md                       (modificado en la primera tarea de la 005) «Revisada por la 005» bajo D-23 (StoreLink y la corrección pendiente de openStore, D-15), en la línea de MainActivity (D-09), en la de LaunchViewModel (app_opened, D-11) y en la del manifiesto (registro de pantallas, D-19)
specs/004-avatar-y-apariencia/plan.md                          (modificado en la primera tarea de la 005) «Revisada por la 005» bajo D-06 (holdsSplash espera al tema), D-08 (la fila se muda), D-10 (onClickLabel de la fila y chips que bajan de línea) y D-18 (las dos escrituras devuelven AppResult)
specs/012-identidad-visual/plan.md                             (modificado en la primera tarea de la 005) «Revisada por la 005» en la fila de RF-013 (el marcador está sustituido y sus dos pruebas, adaptadas)
```

**Cómo se relacionan.**

**Navegación.** `:app` registra en `SettingsGraph` seis destinos de la 005 y el de la 004:

- `SettingsRoute` → `AppSettingsRoute`;
- `AvatarRoute` → `AvatarSettingsRoute` (004);
- `AboutRoute` → `AboutAppRoute`;
- `LicensesRoute` → `ThirdPartyLicensesRoute`;
- `PrivacyPolicyRoute`, `ApacheLicenseRoute` y `OflLicenseRoute` → `LegalDocumentRoute`, cada una con su `LegalDocumentId`. Ninguna ruta lleva argumentos, así que R8 no tiene nada que romper (D-03, H-82).

Cada Route recibe callbacks: abrir Avatar, «Acerca de», la política, «Licencias» o el texto de una licencia, y volver. `:app` solo los ejecuta si la entrada que los emite es la actual del `NavController` (`onlyIfCurrent`) y navega con `launchSingleTop`, así que un doble toque no apila dos copias y un toque durante el fundido de 700 ms de la pantalla que entra sí navega (D-02, H-74). La feature no conoce la de Avatar: la fila «Avatar» emite un efecto y `:app` navega a `AvatarRoute`.

**ViewModels.** Cada destino tiene el suyo y solo habla con casos de uso o recibe valores, como `LaunchViewModel` con `AppInfo` (D-03):

- **`SettingsViewModel`** recibe `SettingsUseCases` y `AppInfo`. La versión de la app sale de `AppInfo` desde el primer estado; el tema guardado, el consentimiento visto como activado o desactivado y la versión del catálogo llegan de sus flujos. Hasta la primera lectura de las preferencias su contenido es `Loading` e ignora los toques del tema y del interruptor; hasta la primera lectura del catálogo, la línea del catálogo es `Loading` y no se pinta (H-71). Escribe con `SelectThemeUseCase` y `SetAnalyticsSharingUseCase`; cada uno devuelve `Unchanged`, `Saved` o `Failed`. Con `Failed` emite `SaveFailed`, que la Route enseña en el `MakiSnackbarHost` de la pantalla (D-17).
- **`AboutViewModel`** enseña las versiones, con el mismo `Loading` del catálogo, y el detalle técnico del asunto. Pasa las acciones externas a `ExternalActionsHandler`, que llama a `OpenExternalUseCase`, pone la guardia y abre el diálogo de copiar cuando no hay app.
- **`LegalDocumentViewModel`** recibe `PublisherConfig` como valor y hace lo mismo con «Ver la versión publicada». Para las licencias no ofrece esa acción.
- **`LicensesViewModel`** expone la lista constante de `ThirdPartyNotices` y convierte el toque en un componente con texto en la app en la apertura del documento de su licencia. Los componentes sin texto no son pulsables (H-77).

**Textos y portapapeles.** Los textos que el usuario ve en otra app vienen de los recursos y la pantalla los manda con el intent: el mensaje compartido y el asunto, formado con el detalle técnico que da el dominio (D-06). La Route copia al portapapeles con `LocalClipboard` cuando llega el efecto (D-07).

**Tema.** El tema guardado ya llega a toda la app por `LaunchViewModel` y `LaunchRoute`. `MainActivity` observa además el tema efectivo del mismo `LaunchUiState` para volver a llamar a `enableEdgeToEdge` con el estilo de barras que le corresponde. No fija el modo noche del sistema (D-09, A-19).

**Consentimiento.** `ApplyAnalyticsConsentUseCase` sigue aplicando el consentimiento guardado. `LaunchViewModel` registra `app_opened` solo si su primera lectura del consentimiento deja la analítica activa: concederlo con la app abierta no registra la apertura (D-11).

**El lanzador.** `IntentExternalAppLauncher` vive en `:app`, como `GatewayEngineAvailabilityMonitor`, porque necesita una Activity y es la raíz de composición. Se crea al arrancar Koin (`createdAtStart`) y registra en su constructor unos `Application.ActivityLifecycleCallbacks` con los que sigue la Activity reanudada. Lanza cada intent con ella. Si no hay ninguna reanudada, registra el error y devuelve `Failed`; no usa el contexto de la aplicación (D-05). `MainActivity` no lo adjunta ni lo suelta. La 005 no cambia `openStore`, el botón de actualizar de la 001: su corrección va aparte (D-15).

**Bloques.**

- **[B1]** deja listos el modelo, el puerto, el adaptador, el fake, las dos escrituras con resultado, el evento del tema, los cambios del arranque, la meta-data del manifiesto, los valores por entorno y su guardia, sin cambiar nada de lo que se ve. Se cierra con `./gradlew test`, `./gradlew lint detekt`, `./gradlew -p build-logic test` (unos 3 minutos) y `audit_security.py`, por el manifiesto.
- **[B2]** crea el dominio con sus pruebas.
- **[B3]** amplía el sistema de diseño: `MakiTopBar`, `MakiSectionHeader`, `onClickLabel` de la fila, la tarjeta pulsable y los chips que bajan de línea.
- **[B4]** construye las cuatro pantallas, sustituye el marcador en un mismo commit con sus pruebas adaptadas (`MainActivityMockTest`, `IdentityShadowsTest`, `AvatarTestSupport`), conecta el grafo y las barras del sistema, y añade `resetSettings()` a las clases existentes que dependen del estado inicial. Pasa las instrumentadas en el moto g84 y en `maki_x86_64_api36`, `FontScaleTest` también en `maki_x86_64_55in`, y `SystemThemeTest`, `AboutTest` y `LegalDocumentTest` también en `maki_x86_64_api26` (§9).
- **[B5]** añade los dos scripts, la referencia de la política con su caso de `LegalDocumentTest`, actualiza los documentos y certifica.

**Contenido de la política (RNF-003, A-01, A-05, A-15, A-20; D-19).** El texto lo redacta el equipo (A-01) y va en `legal_privacy_policy.xml`: una fecha en dos formas (`legal_policy_date`, ISO, para el script, y `legal_policy_date_label`, en palabras, la que se ve; la del día en que se fija el texto) y un `string-array` de bloques, con el formato de D-04. Un bloque que empieza por «## » es un encabezado; los demás son párrafos; `{contacto}` se sustituye por el correo del entorno. La tarea que lo escribe contrasta cada frase sobre lo que hace Firebase con la página de Firebase sobre la sección de seguridad de los datos de Google Play y con la de privacidad y seguridad de Firebase, y cita en el commit las dos fuentes. Lleva al menos estos apartados, en este orden:

1. **«Quién hace Maki Simi»:** el equipo de Maki Simi y el correo `{contacto}`; la app no tiene cuentas ni registro.
2. **«Las señas»:** son aproximaciones pendientes de validar con hablantes de LSP y no sustituyen a un intérprete (A-06).
3. **«Lo que escribes, dictas o fotografías»:** no sale del teléfono hacia Maki Simi, no se guarda en ningún servidor y nunca va a la analítica ni a los informes de fallos.
4. **«La voz»:** la reconoce el servicio de voz del teléfono. Según su configuración, ese servicio (por ejemplo, el de Google) puede procesar el audio en sus servidores con sus propias condiciones. Maki Simi solo recibe el texto reconocido.
5. **«Las fotos»:** el texto se reconoce en el teléfono; la imagen no se envía ni se guarda.
6. **«Estadísticas de uso (si las activas)»:** Google Analytics para Firebase, apagado hasta que se activa en Ajustes > Privacidad.
   - Lo que envía la app: la apertura (entorno, motor y tema); las traducciones (cuántos caracteres, cuántas señas y si el texto se escribió, se dictó o se fotografió); las señas y categorías reproducidas; las búsquedas (solo cuántos caracteres); los cambios de ajustes y el avatar en uso.
   - Lo que añade el servicio por su cuenta: sus eventos de uso (la primera apertura, el inicio y la duración de cada sesión, las actualizaciones de la app y de Android y la desinstalación) y datos del teléfono y de la app (fabricante y modelo, versión de Android, idioma y versión de la app). Google deduce de la conexión una región aproximada para sus informes.
   - Lo que no se registra: las pantallas que visitas, porque el registro automático de pantallas está apagado (D-19).
   - Con qué: un identificador aleatorio de la instalación. Nunca el texto, el nombre, el correo, el teléfono ni el identificador publicitario.
   - Al desactivarlo: deja de enviar y borra del teléfono los datos y el identificador; si lo vuelves a activar, se usa otro.
   - Lo ya enviado: se conserva 2 meses y después se borra.
7. **«Informes de fallos»:** Firebase Crashlytics. Se envían siempre, también con las estadísticas desactivadas, porque sirven para corregir errores (001 A-08).
   - Qué llevan: la traza del cierre o del error y el nombre de la parte de la app y de la operación que fallaron; el fabricante, el modelo y la versión de Android del teléfono y su estado en ese momento (memoria y espacio libres, orientación); la versión de la app, el entorno y el motor; y un identificador de la instalación de Crashlytics.
   - Con las estadísticas activadas, llevan además los últimos eventos de uso del apartado 6 como contexto.
   - Nunca llevan texto del usuario. Se conservan 90 días.
8. **«Configuración remota»:** al abrirse, la app descarga de Firebase Remote Config qué funciones están activas, los límites y la versión mínima. Para eso usa un identificador de instalación de Firebase, sin enviar datos de uso.
9. **«Lo que se guarda en el teléfono»:** los ajustes (tema, avatar, apariencia y consentimiento) y el catálogo de señas. Se borran del teléfono al desinstalar la app o al borrar sus datos. Si tienes activada la copia de seguridad de Android, los ajustes entran además en la copia de tu cuenta de Google (`data_extraction_rules.xml`) y vuelven al restaurarla, también en otro teléfono, consentimiento incluido. Esa copia la gestionas en los ajustes de copia de seguridad del teléfono.
10. **«Permisos»:** Internet y el estado de la red, para descargar la configuración y enviar los informes; mantener el teléfono activo un instante, para terminar un envío; el micrófono solo al dictar; la cámara solo al fotografiar. Ninguno se pide al abrir la app. La tarea que escribe el texto contrasta la lista con el manifiesto fusionado de release (`docs/firebase.md`, «Permisos esperados en el manifiesto fusionado»).
11. **«Lo que no hacemos»:** no hay anuncios ni compras, y no se venden ni se ceden datos. Google, como proveedor de Firebase, trata los datos por cuenta de Maki Simi en sus servidores, que pueden estar fuera del Perú.
12. **«Tus datos»:** las estadísticas y los informes no llevan tu nombre ni nada que el equipo de Maki Simi pueda asociar contigo, así que el equipo no puede encontrar los tuyos para consultarlos ni borrarlos. Desactivar las estadísticas deja de enviarlas y cambia el identificador. Lo ya enviado se borra al cumplirse su plazo (apartados 6 y 7). Para preguntas sobre esta política, escribe a `{contacto}`.
13. **«Cambios en esta política»:** la dirección publicada muestra la versión vigente y enlaza las anteriores publicadas, cada una con su fecha. Cada versión de la app trae la copia de su fecha, igual a la publicada con esa fecha.
14. **«Edad»:** Maki Simi no está dirigida a menores de 14 años (D-19, H-99; decidido por David Bernardo el 2026-10-24, spec A-24; hasta entonces, 13).

La copia de la 005 ya describe la voz y las fotos (A-01) porque la primera versión publicada las incluye: la fase 1 forma la app publicable, según la constitución, §5. No menciona el historial ni los favoritos, que son de la 008, en la fase 2: la 008 los añade con su fecha (H-98). Si la 006 o la 007 cambian lo que se envía, actualizan el texto y la fecha en su propia spec. **Para la 007:** ML Kit envía a Google métricas de uso y de rendimiento de sus funciones; la 007 lo añade al apartado 5 y al formulario de Play. **Al publicar:** la lista de publicación de `docs/firebase.md` gana el paso «la política describe exactamente las funciones de este bundle»; si un bundle de tienda saliera antes de la 006 o la 007, la versión se ajusta antes de publicarla (A-20). El formulario de seguridad de los datos de Google Play se rellena a partir de este texto y no ofrece la solicitud de borrado (`docs/firebase.md`).

**Lista de licencias (A-13, A-21, A-22).** Vive en `ThirdPartyNotices.kt`. Cada entrada tiene un id, el nombre, el autor y la licencia (en recursos) y el documento de su licencia si lo exige. Aparte, en el mismo archivo, un `internal val` da para cada id los prefijos `grupo:artefacto` que cubre; solo lo leen `check_licenses.py` y `ThirdPartyNoticesTest`, y no entra en el estado de la pantalla (H-92). El autor y la licencia exactos se toman del POM y del `META-INF` de cada artefacto en la tarea que escribe la lista.

| Id | Nombre | Autor | Licencia | Texto en la app | Cubre |
|----|--------|-------|----------|-----------------|-------|
| `androidx` | AndroidX y Jetpack Compose | Google LLC y The Android Open Source Project | Apache 2.0 | Apache 2.0 | `androidx.` |
| `kotlin` | Kotlin | JetBrains s.r.o. | Apache 2.0 | Apache 2.0 | (biblioteca estándar, fuera del catálogo) |
| `coroutines` | kotlinx.coroutines | JetBrains s.r.o. | Apache 2.0 | Apache 2.0 | `org.jetbrains.kotlinx:kotlinx-coroutines-` |
| `serialization` | kotlinx.serialization | JetBrains s.r.o. | Apache 2.0 | Apache 2.0 | `org.jetbrains.kotlinx:kotlinx-serialization-` |
| `collections` | kotlinx.collections.immutable | JetBrains s.r.o. | Apache 2.0 | Apache 2.0 | `org.jetbrains.kotlinx:kotlinx-collections-immutable` |
| `koin` | Koin | Kotzilla y los autores de Koin | Apache 2.0 | Apache 2.0 | `io.insert-koin:` |
| `nunito` | Nunito | The Nunito Project Authors | SIL Open Font License 1.1 | OFL 1.1 con «Copyright 2014 The Nunito Project Authors» | (fuente empaquetada en `:core:designsystem`) |
| `firebase` | Firebase y Google Play services | Google LLC | «Apache 2.0 y licencia del SDK de Android» (Crashlytics y Remote Config, Apache 2.0; Analytics y `play-services-*`, la del SDK de Android, según sus POM) | Apache 2.0 | `com.google.firebase:`, `com.google.android.gms:`, `com.google.android.datatransport:` |
| `unity` | Unity | Unity Technologies | Condiciones de Unity | no (son del proveedor) | (módulo Unity, igual en todas las variantes) |
| `mixamo` | Personajes de Mixamo | Adobe | Condiciones de Adobe Mixamo | no | (personajes del motor) |

Entre `firebase` y `unity` van, por orden alfabético del nombre, las entradas propias que dejó la revisión de las transitivas (T127, A-21) y las dos de A-22:

| Id | Nombre | Autor | Licencia | Texto en la app | Cubre |
|----|--------|-------|----------|-----------------|-------|
| `annotations` | Anotaciones de Java (JSR 305, Error Prone, J2ObjC y JSpecify) | Google LLC, FindBugs y los autores de JSpecify | Apache 2.0 | Apache 2.0 | `com.google.code.findbugs:jsr305`, `com.google.errorprone:`, `com.google.j2objc:`, `org.jspecify:` |
| `checker` | Checker Framework qualifiers | The Checker Framework developers | MIT License | MIT, con su aviso de copyright (A-22) | `org.checkerframework:checker-qual` |
| `guava` | Guava | Google LLC | Apache 2.0 | Apache 2.0 | `com.google.guava:` |
| `javax-inject` | javax.inject | The JSR-330 Expert Group | Apache 2.0 | Apache 2.0 | `javax.inject:` |
| `okio` | Okio | Square, Inc. | Apache 2.0 | Apache 2.0 | `com.squareup.okio:` |
| `protobuf` | Protocol Buffers | Google LLC | BSD-3-Clause | BSD-3-Clause, con «Copyright 2008 Google Inc.» (A-22) | `androidx.datastore:datastore-preferences-external-protobuf` |
| `stately` | Stately | Touchlab | Apache 2.0 | Apache 2.0 | `co.touchlab:stately-` |

`LicenseKind` sigue siendo uno por entrada: el de la entrada de Firebase es Apache 2.0, porque es la única de sus licencias que exige acompañar su texto; la etiqueta nombra las dos (H-72).

`tools/check_licenses.py` lee `[libraries]` del catálogo, descarta los plugins de build, los BOM y lo que solo sirve para compilar o probar (`room-compiler`, `room-testing`, `ui-tooling`, `ui-test-*`, `kotlinx-coroutines-test`, `koin-test*`, `junit`, `turbine`, `androidx-test-*`, `detekt-formatting`) y falla si el `grupo:artefacto` de alguna librería que queda no empieza por un prefijo de `ThirdPartyNotices.kt`. El mismo script comprueba el formato de los dos recursos legales (D-04).

**Dependencias transitivas (A-21, H-72, H-97).** La tarea que escribe la lista las revisa una vez, con este procedimiento, que `docs/arquitectura.md` copia junto a «cómo se añade una dependencia»:

1. Lista los componentes de `mockProdReleaseRuntimeClasspath` y de `unityProdReleaseRuntimeClasspath` con `./gradlew :app:dependencies --configuration <la configuración>`, no la salida por defecto, que mezcla las de compilación y prueba.
2. Para cada uno, lee la licencia de su POM y abre el `META-INF` de su JAR o del `classes.jar` de su AAR, en la caché de Gradle, en busca de `NOTICE` y `LICENSE`. El POM no lleva los avisos, y el empaquetado del APK puede quitarlos, así que la app los reproduce.
3. Un componente con el autor y la licencia de una entrada se apunta en sus prefijos. Uno que no, recibe su entrada propia. `gradle/verification-metadata.xml` ya apunta los candidatos: `co.touchlab:stately-*` (Touchlab, Apache 2.0, lo trae Koin), `com.google.dagger:dagger` y `javax.inject:javax.inject` (Apache 2.0, los trae Firebase), y las anotaciones (`org.jetbrains:annotations`, `org.jspecify:jspecify`, `com.google.errorprone:*`) y Guava (`com.google.guava:*`) si están en el camino de ejecución. Si alguno se cubre sin entrada propia, la tarea escribe por qué en `docs/arquitectura.md`.
4. Un aviso `NOTICE` se reproduce como primeros bloques del documento de su licencia, con un encabezado que nombra el componente, igual que la OFL lleva el aviso de Nunito.
5. Si aparece una licencia distinta de Apache 2.0, de la OFL 1.1, de las condiciones de un proveedor o de las dos de A-22 (la BSD-3-Clause de Protocol Buffers y la MIT de Checker Framework, solo para esas coordenadas), la tarea se para: vuelve a la spec con una aclaración nueva antes de escribir la lista, porque `LegalDocumentId` y A-13 solo prevén esas dos (A-21).

`check_licenses.py` no mira las transitivas: el catálogo de versiones es lo único que cambia con cada funcionalidad sin pasar por esta revisión, y la verificación de dependencias ya obliga a pasar por `verification-metadata.xml` a cualquier artefacto nuevo, que es donde la tarea siguiente lo ve.

**Relación con la 006, la 009 y la 010 (D-18).** La 006 añade la tarjeta «Voz» entre «Avatar» y «Privacidad». Para eso necesita:

- una preferencia nueva en `UserPreferencesRepository` («Traducir al terminar de dictar», activa por defecto);
- dos casos de uso en `:feature:settings:domain`, observar y fijar, que entran como campos de `SettingsUseCases`, sin cambiar el constructor de `SettingsViewModel`;
- si la tarjeta depende de `feature_voice_input`, un caso de uso sobre `AppConfigRepository`, otro campo del mismo grupo;
- un campo en `SettingsPreferencesUi.Loaded` y su tarjeta.

La 009 y la 010 añaden sus entradas en el sitio que fija A-04, cada una con su bandera si la tiene, sin reordenar las cuatro tarjetas. La 005 no crea ninguna de esas preferencias, banderas ni tarjetas. `AppSettingsScreen` compone las tarjetas en una lista con el orden de A-04, y un KDoc marca dónde va «Voz». `docs/arquitectura.md` explica cómo una funcionalidad añade un apartado.

> **Revisada por la 006 (D-16, 2026-10-23):** la copia de la política cambia sus dos fechas, reescribe el apartado 3 para lo dictado y gana los dictados, la opción nueva y lo que el proveedor del servicio puede guardar.

## 4. Trazabilidad

En las instrumentadas, el texto entre comillas es la frase que da nombre al método en camelCase, como en las pruebas existentes. Las demás son de la JVM y llevan el nombre entre comillas invertidas; las de Python van en snake_case. Los requisitos son los de `spec.md`, con las aclaraciones A-01 a A-21. Lo que no es una prueba sino una garantía de estructura (un constructor sin `AnalyticsTracker`, por ejemplo) se dice como tal.

| Requisito | Componentes que lo implementan | Prueba que lo demuestra |
|-----------|--------------------------------|-------------------------|
| RF-001 | `SelectThemeUseCase` (guarda solo si cambia), `SettingsViewModel`, `AppearanceCard` con `MakiChoiceChips`. `LaunchViewModel` y `LaunchRoute` aplican el tema; `holdsSplash` espera a leerlo. `SystemBars` y `MainActivity` ponen las barras (D-09) | `SelectThemeUseCaseTest`: «elegir Oscuro con Sistema guardado lo guarda y registra theme dark». `SettingsViewModelTest`: «elegir Oscuro lo marca cuando se guarda». `LaunchViewModelTest`: «con el fondo leído y el tema sin leer el splash sigue». `SettingsTest`: «elegirOscuroPintaLaAppEnOscuroEnMenosDeUnSegundoSinRecrearLaActividad»: con el teléfono simulado en claro (D-20), espera con `waitUntil` a que el píxel de fondo de `captureToImage` sea el `background` oscuro de `MakiTheme`, con 1 000 ms en el moto g84 y un plazo mayor en los emuladores, donde registra el tiempo medido, y comprueba que la instancia de la Activity es la misma (H-104). `SystemThemeTest`: «conOscuroGuardadoElPrimerFotogramaDelContenidoYaEsOscuro» (también en `maki_x86_64_api26`), «conElTelefonoEnClaroYOscuroElegidoLosIconosDeLasBarrasSonClaros», «conClaroElegidoLosIconosDeLasBarrasSonOscuros» (también en `maki_x86_64_api26`, la barra de navegación incluida, H-105), «conOscuroElegidoCambiarElModoDelTelefonoNoDevuelveLasBarrasAlSistema». Certificación: arranque en frío con Oscuro en el moto g84, grabado con `screenrecord`, y en `maki_x86_64_api26` |
| RF-002 | `SetAnalyticsSharingUseCase` (concedido o denegado), `ObserveAnalyticsSharingUseCase`, `PrivacyCard` con `MakiSwitchRow`, `SettingsViewModel` (conmutar contra lo guardado). `ApplyAnalyticsConsentUseCase` (001, sin cambios) aplica lo guardado | `SetAnalyticsSharingUseCaseTest`: «activar con el consentimiento desconocido guarda concedido», «desactivar guarda denegado». `ObserveAnalyticsSharingUseCaseTest`: «solo concedido se ve activado; desconocido y denegado, desactivado». `ConsentChainTest`: «desactivar en Ajustes apaga la recogida y borra los datos del teléfono», «activar con el consentimiento desconocido enciende la recogida». `SettingsViewModelTest`: «conmutar con el consentimiento desconocido lo deja activado», «dos conmutaciones seguidas activan y desactivan». `SettingsTest`: «conElConsentimientoDesconocidoElInterruptorSeVeDesactivado», «activarYDesactivarLaAnaliticaGuardaConcedidoYDenegado», «desactivarYReactivarLaAnaliticaCambiaElIdentificadorDeLaInstalacion» (A-07, con `FirebaseAnalytics.getAppInstanceId()`). Certificación con DebugView y `unityDevDebug` |
| RF-003 | `PrivacyCard`: `MakiSwitchRow` con `label` y `supportingText`, la explicación de A-15 y `MakiButton(Text)` «Política de privacidad», que emite `OpenPrivacyPolicy` y lleva a `PrivacyPolicyRoute` | `SettingsViewModelTest`: «Política de privacidad emite abrir la política». `SettingsTest`: «privacidadMuestraLaExplicacionYElEnlaceAbreLaPoliticaEnLaApp» (los textos de A-15 se leen de los recursos) |
| RF-004 | `AppInfo` (valor), `ObserveStoredCatalogVersionUseCase`, `AboutViewModel`, `AboutAppScreen` (logo, versión, catálogo, aviso y créditos de A-17) | `ObserveStoredCatalogVersionUseCaseTest`: «con el catálogo dbc15dc9 guardado emite dbc15dc9», «una sincronización a e41a07b2 se emite sin volver a suscribirse». `AboutViewModelTest`: «muestra 1.0.0 (1), dbc15dc9 y el detalle del contacto», «el catálogo nuevo llega sin salir». `AboutTest`: «acercaDeMuestraVersionCatalogoAvisoYCreditos», «unCatalogoNuevoSeVeSinSalirDeAcercaDe» (con `FakeSignCatalogRepository`) |
| RF-005 | `PrivacyPolicyRoute` → `LegalDocumentRoute(PrivacyPolicy)`, `LegalDocumentContent`, `LegalBlocks`, `legal_privacy_policy.xml` con `legal_policy_date_label`. «Ver la versión publicada» es una `MakiNavigationRow` con `onClickLabel` que llama a `OpenExternalUseCase(PublishedPolicy)`, que pide `ViewUri(PublisherConfig.privacyPolicyUrl)`. `IntentExternalAppLauncher` (`ACTION_VIEW`) | `LegalBlocksTest`: «una línea que empieza por ## es un encabezado y las demás, párrafos», «la marca {contacto} se sustituye por el correo del entorno». `OpenExternalUseCaseTest`: «la versión publicada pide la dirección del entorno». `LegalDocumentViewModelTest`: «la política ofrece la versión publicada y las licencias no», «Ver la versión publicada pide la dirección una sola vez». `LegalDocumentTest`: «laPoliticaMuestraTituloFechaYPrimerApartado», que comprueba el texto exacto «Versión del » seguido de `legal_policy_date_label` (H-76), «verLaVersionPublicadaPideLaDireccionDelEntorno» (la esperada se lee de `PublisherConfig` del grafo, H-27). `IntentExternalAppLauncherTest`: «verUnaDireccionLanzaActionViewConEsaDireccion». Certificación en modo avión |
| RF-006 | `GetContactDetailUseCase`, `AboutAppScreen` (forma `about_contact_subject` con el detalle) y `OpenExternalUseCase(Contact(subject))`, que pide `ComposeEmail(to, subject)`. `IntentExternalAppLauncher` (`SENDTO` con el destinatario y el asunto codificado en la URI, y el asunto también en `EXTRA_SUBJECT`) | `GetContactDetailUseCaseTest`: «en prod el detalle es 1.0.0 (1) · motorola moto g84 5G», «en dev añade dev y mock», «en qa con el motor real añade qa y unity». `DeviceModelTest` (§9). `OpenExternalUseCaseTest`: «el contacto pide un correo a la dirección del entorno con el asunto recibido». `AboutTest`: «enviarSugerenciaPideUnCorreoConElAsuntoDeLaVarianteYSinCuerpo», con `FakeExternalAppLauncher` y el `DeviceModel` del grafo. `IntentExternalAppLauncherTest`: «elCorreoLanzaSendtoConElAsuntoCodificadoEnLaUriYEnExtraSubjectSinCuerpoNiOtrosExtras». Certificación: Gmail en el moto g84 y otro cliente de correo si hay uno a mano |
| RF-007 | `OpenExternalUseCase(Rate)`, que pide `ViewUri` del primero de `StoreLink.candidates(storeApplicationId)`, `market://` (D-15) | `OpenExternalUseCaseTest`: «valorar pide market://details?id=com.makisimi.app también en dev», «valorar con tienda hace una sola petición». `AboutTest`: «valorarPideLaFichaDeProduccionEnLaTienda». `IntentExternalAppLauncherTest`: «verUnaDireccionLanzaActionViewConEsaDireccion». Certificación: Play Store en el moto g84; la ficha no existe antes de publicar (A-14) |
| RF-008 | `ThirdPartyNotices` (A-13, A-21 y A-22), `LicensesViewModel`, `ThirdPartyLicensesScreen` (una `MakiNavigationRow` por componente con texto en la app y una columna fusionada, sin acción, para los demás; H-77), `ApacheLicenseRoute` y `OflLicenseRoute` → `LegalDocumentRoute`, `legal_licenses.xml` | `ThirdPartyNoticesTest`: «cada componente tiene nombre, autor y licencia», «cada licencia que exige su texto tiene su documento», «Nunito lleva la OFL 1.1 con su aviso de copyright», «cada componente tiene su entrada de prefijos, vacía solo si no tiene coordenadas». `LicensesViewModelTest`: «la lista sigue el orden de A-13», «pulsar la licencia de Nunito abre la OFL 1.1 y la de Koin, la Apache 2.0». `LicensesTest`: «licenciasListaCadaComponenteConAutorYLicencia», «pulsarNunitoAbreLaOflConSuAvisoDeCopyright», «unaFraseConComillasDeLaLicenciaSaleLiteral» (`"License" shall mean`, H-52), «unComponenteSinTextoNoEsUnBotonYSeLeeConAutorYLicencia» (H-77). `LegalDocumentTest`: «losTextosLegalesSonIgualesASusReferencias» (H-95). `test_check_licenses.py`: «test_una_comilla_sin_escapar_en_un_recurso_legal_termina_con_1» |
| RF-009 | `AvatarCard` con `MakiNavigationRow` «Avatar» y el subtítulo «Apariencia, brillo y batería», que emite `OpenAvatar`; `:app` navega a `AvatarRoute` (004) | `SettingsViewModelTest`: «Avatar emite abrir Avatar». `SettingsTest`: «laFilaAvatarAbreLaPantallaAvatarConLaPildoraEnAjustes». Las de 004 RF-014 en `AvatarSettingsTest`, con `openAvatar()` adaptada |
| RF-010 | `SelectThemeUseCase` registra `SettingChanged(SettingChange.Theme(…))` solo si cambió lo guardado. `AnalyticsEventMapper`: `theme` con `system`, `light` o `dark` | `SelectThemeUseCaseTest`: «cada opción viaja con su valor: Sistema system, Claro light, Oscuro dark», «elegir la opción ya guardada no guarda ni registra». `AnalyticsEventMapperTest`: «el tema viaja como setting_changed con setting theme y setting_value system, light o dark». DebugView en la certificación |
| RF-011 | `AboutAppScreen` (`about_share_message`) y `OpenExternalUseCase(Share(message))`, que pide `ShareText` con el mensaje y el enlace web en la línea siguiente. `IntentExternalAppLauncher` (`ACTION_SEND` de texto plano dentro de `createChooser`) | `OpenExternalUseCaseTest`: «compartir entrega el mensaje y el enlace web en la línea siguiente». `AboutTest`: «compartirEntregaElMensajeYElEnlaceEnLaLineaSiguiente». `IntentExternalAppLauncherTest`: «compartirLanzaElSelectorConUnSendDeTextoPlanoConElTexto». Certificación: el selector del sistema en el moto g84 |
| RF-012 | `LaunchViewModel` registra `app_opened` solo si la primera lectura del consentimiento deja la analítica activa (D-11). `SettingsViewModel` no registra nada al conmutar. Garantía de estructura: `SetAnalyticsSharingUseCase` no recibe `AnalyticsTracker` | `SettingsViewModelTest`: «activar y desactivar la analítica no registra ningún evento», con `SelectThemeUseCase` sobre un `FakeAnalyticsTracker` en `SettingsUseCases` (H-29). `LaunchViewModelTest`: «conceder la analítica con la app abierta no registra app_opened», «con la analítica activa al arrancar registra app_opened una sola vez». `ConsentChainTest`: «desactivar en Ajustes no registra ningún evento». Certificación, DebugView: al conceder solo llegan los eventos automáticos del servicio que nombra A-10 |
| RF-013 | `setTheme` devuelve `Failure(Storage)` y `SelectThemeUseCase` devuelve `Failed` sin registrar. `SettingsViewModel` emite `SaveFailed`. La opción sigue a lo guardado. `AppSettingsRoute` lo enseña con `settings_save_failed` en el `MakiSnackbarHost` de la pantalla | `SelectThemeUseCaseTest`: «si la escritura falla devuelve fallo y no registra», con `failWrites`. `SettingsViewModelTest`: «una escritura del tema que falla deja la opción como estaba y avisa una vez». `SettingsTest`: «siNoSePuedeGuardarElTemaSigueMarcadoSistemaYElAvisoSeLeeEncimaDeLaPildora», con `FakeUserPreferencesRepository` cargado antes de lanzar la Activity (H-23, D-20) |
| RF-014 | `setAnalyticsConsent` devuelve `Failure(Storage)` y `SetAnalyticsSharingUseCase` devuelve `Failed`. El control sigue a `ObserveAnalyticsSharingUseCase`. La recogida sigue a `ApplyAnalyticsConsentUseCase`, que lee lo guardado. El mismo aviso | `SetAnalyticsSharingUseCaseTest`: «si la escritura falla devuelve fallo y el consentimiento sigue como estaba». `SettingsViewModelTest`: «una escritura del consentimiento que falla deja el control como estaba y avisa». `ConsentChainTest`: «si no se puede guardar la desactivación la recogida sigue encendida». `SettingsTest`: «siNoSePuedeGuardarElConsentimientoElInterruptorSigueActivadoYSeAvisa» (H-23) |
| RF-015 | `ObserveStoredCatalogVersionUseCase` (versión nula). `CatalogVersionUi.Unavailable` solo tras un nulo del puerto; antes de la primera lectura es `Loading`, que no pinta la línea (H-71). Los textos de la tarjeta y de «Acerca de» | `ObserveStoredCatalogVersionUseCaseTest`: «sin catálogo guardado emite nulo y después la versión sembrada». `SettingsViewModelTest`: «sin catálogo la tarjeta dice no disponible y cambia al guardarse», «antes de la primera lectura no se dice no disponible ni versión 0». `AboutViewModelTest`: «sin catálogo muestra no disponible», «antes de la primera lectura no se dice no disponible ni versión 0». `AboutTest`: «sinCatalogoGuardadoLaTarjetaYAcercaDeDicenNoDisponibleYCambianAlGuardarse», que comprueba en la tarjeta de Ajustes «Catálogo no disponible · …» y su cambio a «Catálogo dbc15dc9 · …», y después «Acerca de» (H-31) |
| RF-016 | `OpenExternalUseCase(PublishedPolicy)` con `NoApp` devuelve `Unavailable(Browser, url)`. `ExternalActionsHandler` abre el diálogo y `CopyDialog` copia con `LocalClipboard`; `Browser` copia como dirección | `OpenExternalUseCaseTest`: «sin navegador la versión publicada devuelve la dirección para copiar». `LegalDocumentViewModelTest`: «sin navegador abre el diálogo con la dirección», «Copiar la dirección publicada emite copiar con Dirección copiada». `LegalDocumentTest`: «sinNavegadorMuestraLaDireccionConCopiarYCerrarYCopiarLaDejaEnElPortapapeles» |
| RF-017 | `OpenExternalUseCase(Contact)` con `NoApp` devuelve `Unavailable(Mail, correo)`; `Mail` copia como dirección | `OpenExternalUseCaseTest`: «sin app de correo devuelve la dirección para copiar». `AboutViewModelTest`: «sin correo abre el diálogo con la dirección», «Copiar con el correo emite copiar con Dirección copiada y cierra el diálogo», «Cerrar cierra sin copiar». `AboutTest`: «sinAppDeCorreoMuestraLaDireccionYCopiarLaDejaEnElPortapapeles». Certificación en `maki_x86_64_api26` si no trae app de correo |
| RF-018 | `OpenExternalUseCase(Rate)`: si `market://` da `NoApp`, pide `ViewUri` del siguiente de `StoreLink.candidates`, la ficha web; con `Failed` no sigue (H-80) | `FakesTest`: «el lanzador falso contesta según la petición: market NoApp y https Opened» (H-22). `OpenExternalUseCaseTest`: «sin tienda valorar pide la ficha web». `AboutTest`: «sinTiendaValorarPideLaFichaWeb», con esa misma respuesta. Certificación en `maki_x86_64_api26`, que no tiene Play Store |
| RF-019 | `AppSettingsScreen` (título y cuatro tarjetas en el orden de A-04, con las esquinas del boceto), `AboutCard` (`MakiCard(onClick)`, logo, versión, catálogo y chevrón), `AppInfo` y `ObserveStoredCatalogVersionUseCase` | `SettingsViewModelTest`: «el estado refleja el tema, el consentimiento y las versiones guardadas», «Acerca de emite abrir Acerca de». `MainActivityMockTest`: «ajustesMuestraLasCuatroTarjetasEnOrdenYAcercaDeConVersionCatalogoYAvisoEncimaDeLaPildora», que sustituye la de la 012. `SettingsTest`: «laTarjetaAcercaDeEsUnBotonQueAbreAcercaDe». `IdentityShadowsTest`: «laTarjetaAcercaDeEsPlana», adaptada. Capturas frente al boceto en la certificación |
| RF-020 | Destinos `AboutRoute`, `LicensesRoute`, `PrivacyPolicyRoute`, `ApacheLicenseRoute` y `OflLicenseRoute` dentro de `SettingsGraph`. `MainScaffold` elige la sección por la jerarquía (004). `navigateToSection` con `restoreState`. `NavigateBack` llama a `popBackStack()`. `navigateInSettings` con `launchSingleTop` y callbacks con `onlyIfCurrent` (D-02) | `SettingsNavigationTest`: «volverALaSeccionReabreLicenciasYAtrasVuelveAAcercaDeYAAjustes», «laPoliticaAbiertaDesdeAjustesVuelveAAjustesYDesdeAcercaDeAAcercaDe», «cadaPantallaDeAjustesMantieneLaPildoraEnAjustes» (la política, «Acerca de», «Licencias» y el texto de una licencia, con `MainTestTags.dockItem` de Ajustes seleccionado, H-79), «dosToquesSeguidosEnUnaFilaAbrenUnaSolaPantallaYUnAtrasVuelveAAjustes» (los dos toques en un solo gesto, H-62), «unToqueDuranteElFundidoDeLaPantallaQueEntraTambienNavega» (H-74). Certificación: `adb shell am kill` en «Licencias», con la política y con el texto de Apache 2.0 abiertos, y volver al mismo sitio (H-105); y la compilación minimizada de D-03 (H-82) |
| RF-021 | `OpenExternalUseCase(Rate)` devuelve `Unavailable(StoreAndBrowser, enlace web)` si ni la tienda ni la ficha web se abren; `StoreAndBrowser` copia como enlace | `OpenExternalUseCaseTest`: «sin tienda ni navegador valorar devuelve el enlace web para copiar». `AboutViewModelTest`: «sin tienda ni navegador abre el diálogo con el enlace», «Copiar el enlace de la ficha emite copiar con Enlace copiado». `AboutTest`: «sinTiendaNiNavegadorValorarMuestraElEnlaceYCopiarLoDejaEnElPortapapeles», que pulsa «Copiar» y lee el enlace en el portapapeles (T87) |
| RNF-001 | `MakiChoiceChips` (`FlowRow`), `MakiSectionHeader` (`heading()`), `MakiTopBar`, `MakiSwitchRow`, `MakiCard(onClick, onClickLabel)`, `MakiNavigationRow(onClickLabel)`, también en «Ver la versión publicada»; la fila de un componente sin texto en «Licencias», fusionada y sin papel de botón (H-77). `LegalDocumentScreen`: una `Column` desplazable por bloques, sin altos fijos. `sectionBottomPadding()` en cada pantalla | `MakiComponentsTest`: «losChipsBajanDeLineaAlDoscientosYSiguenSiendoUnGrupoDeRadio», «elEncabezadoDeApartadoEsUnEncabezado», «laTarjetaPulsableEsUnBotonDeUnSoloNodoConSuAccion», «laBarraSuperiorTieneAtrasConNombreYElTituloEsEncabezado», «laFilaDeNavegacionAnunciaSuAccion» (H-70). `SettingsTest`: «elInterruptorDeLaAnaliticaSeAnunciaConSuNombreSuTextoDeApoyoYSuEstado» (nodo fusionado con los dos textos, `Role.Switch` y `ToggleableState`, H-30). `AboutTest`: «lasFilasQueAbrenOtraAppAnuncianQueAppAbren» y, con el `font_scale` real del sistema a 2,0, porque el diálogo es una ventana propia, «elDialogoDeCopiarConElEnlaceDeLaFichaSeLeeEntero» (H-63, H-78). `LegalDocumentTest`: «verLaVersionPublicadaSeAnunciaComoAbrirElNavegador» (`SemanticsActions.OnClick` con su etiqueta, H-24). `LicensesTest`: «unComponenteSinTextoNoEsUnBotonYSeLeeConAutorYLicencia». `FontScaleTest`: «alCientoTreintaYAlDoscientosAjustesNoCortaElTemaNiPasaBajoLaPildora», «alCientoTreintaYAlDoscientosAcercaDeLicenciasYLosDocumentosSeLeenEnteros». Los avisos van dentro de la composición de la pantalla (D-17) y la escala con `LocalDensity` les llega; el de copiar, que solo sale hasta Android 12, se mira al 200 % en `maki_x86_64_api26` en la certificación. TalkBack en el moto g84 en la certificación |
| RNF-002 | `GetContactDetailUseCase` (solo la versión, `DeviceModel` y, fuera de prod, el entorno y el motor). `DeviceModel` sale de `Build.MANUFACTURER` y `Build.MODEL`. `IntentExternalAppLauncher` manda el destinatario y el asunto, sin cuerpo ni otros extras. Garantía de estructura: ningún caso de uso de las acciones externas ni sus ViewModels reciben `AnalyticsTracker` | `GetContactDetailUseCaseTest` (las tres de RF-006). `DeviceModelTest`: «la etiqueta solo usa el fabricante y el modelo». `AboutTest`: «enviarSugerenciaPideUnCorreoConElAsuntoDeLaVarianteYSinCuerpo» (el asunto entero). `IntentExternalAppLauncherTest`: «elCorreoLanzaSendtoConElAsuntoCodificadoEnLaUriYEnExtraSubjectSinCuerpoNiOtrosExtras» (H-25). Revisión del manifiesto fusionado: sin permisos ni `<queries>` nuevos |
| RNF-003 | `legal_privacy_policy.xml` y `legal_licenses.xml` dentro del APK; `export_privacy_policy.py`, las versiones publicadas en `docs/privacidad/` y las referencias de `app/src/androidTest/assets/legal/` (D-04, A-20) | `LegalDocumentTest` y `LicensesTest`, que no usan la red. `LegalDocumentTest`: «losTextosLegalesSonIgualesASusReferencias», que compara bloque a bloque lo que devuelve `getStringArray` para la política y las dos licencias con sus referencias (H-95). `test_export_privacy_policy.py`: «test_el_html_lleva_el_titulo_la_fecha_legible_y_cada_apartado_en_orden», «test_la_marca_de_contacto_lleva_el_correo_de_prod_y_un_marcador_termina_con_2», «test_una_marca_entre_llaves_sin_sustituir_termina_con_2_y_la_politica_real_no_lleva_ninguna», «test_una_version_publicada_con_otro_texto_o_con_otro_correo_termina_con_2», «test_publicar_escribe_la_de_su_fecha_y_el_indice_solo_enlaza_las_publicadas», «test_la_referencia_de_las_pruebas_del_telefono_esta_al_dia» (H-75, H-84, H-96). `test_check_licenses.py`: «test_una_barra_o_una_comilla_ascii_en_la_politica_termina_con_1», «test_la_fecha_legible_distinta_de_la_iso_termina_con_1». Certificación en modo avión; si David ya publicó, la página subida es `docs/privacidad/<fecha>.html` |
| RNF-004 | `tools/check_licenses.py` y los prefijos de `ThirdPartyNotices.kt`. Las transitivas, con la revisión de §3 (A-21) | `test_check_licenses.py`: «test_una_libreria_de_ejecucion_sin_entrada_termina_con_1_y_la_nombra», «test_los_plugins_las_de_prueba_y_los_bom_no_cuentan», «test_el_catalogo_actual_termina_con_0». La revisión de las transitivas deja su lista en el commit de la tarea |
| RNF-005 | `AndroidApplicationConventionPlugin` (campos por entorno), `VerifyStoreConfigTask` y `PublisherConfig` en `appModule` | `FlavorsBuildTest`, con cinco casos sobre su proyecto TestKit (H-91): la línea de `makisimiVariants`, adaptada, ejecutada con las propiedades de prod: las variantes de dev y qa llevan los marcadores de example.com y la de prod, sus valores; «la comprobación falla con los marcadores y nombra las dos propiedades»; «con valores reales la comprobación pasa»; «empaquetar el bundle de tienda de prod pasa por la comprobación» (`--dry-run` de `packageMockProdReleaseBundle`, de la que dependen la firma y `bundleMockProdRelease`); y «el assemble de prod y el bundle de dev no pasan por ella» (un `--dry-run` de `assembleMockProdRelease` y `packageMockDevReleaseBundle`). `KoinGraphTest`: «PublisherConfig refleja el BuildConfig del entorno» |
| Caso límite: cambiar el tema mientras el avatar signa | Elegir el tema solo recompone: la app no cambia ninguna configuración del sistema (D-09), así que al reproductor no le llega nada. Garantía de estructura para «el motor no recibe ninguna orden»: `SelectThemeUseCase` no conoce el motor, y `StageScreen` solo pide `SetBackgroundTransparent` al componerse | `SystemThemeTest`: «conUnaFraseEnCursoElegirOscuroNoLaCortaYLlegaASuUltimaPalabra», con el motor simulado: empieza una frase con `TranslatorTestSupport`, va a Ajustes, elige «Oscuro», vuelve al traductor y espera con `waitForPlaybackIdle` a la última palabra (H-73). Certificación con `unityDevDebug` |
| Caso límite: el modo del teléfono cambia con un diálogo o un aviso abiertos | `MakiConfirmDialog` y `MakiSnackbarHost` están dentro de `MakiTheme` y la Activity no se recrea | `AboutTest`: «conElDialogoDeCopiarAbiertoElCambioDeModoDelTelefonoLoRecoloreaSinCerrarlo» (con «Sistema» y el teléfono simulado en oscuro con `setApplicationNightMode(MODE_NIGHT_YES)`, como `UiModeTest`, desde la API 31; D-20) |
| Caso límite: la opción de tema ya marcada | `SelectThemeUseCase` devuelve `Unchanged` | `SelectThemeUseCaseTest`: «elegir la opción ya guardada no guarda ni registra». `SettingsViewModelTest`: «elegir la opción marcada no hace nada» |
| Caso límite: Android 8 y 9, y el splash | `LaunchUiState.resolvedTheme` sigue el modo que informa el teléfono: en Android 8 y 9 de serie, claro; con una capa de fabricante que informe oscuro, oscuro (A-19, H-106). El splash es el mismo en claro y en oscuro en todas las versiones, y la app no fija el modo noche (D-09) | `LaunchViewModelTest` existente: «preferencia sistema sigue el modo del dispositivo». `SystemThemeTest` en `maki_x86_64_api26`. Capturas de las barras con tres botones en ese emulador en la certificación (H-56) |
| Caso límite: eventos pendientes al desactivar | 001: `ApplyAnalyticsConsentUseCase` y `resetData()` | `ApplyAnalyticsConsentUseCaseTest` existente, «retirar desactiva y borra» |
| Caso límite: variantes sin servicio de analítica | `analyticsModule` da el rastreador nulo cuando `FirebaseAvailability.isConfigured` es falso; el interruptor guarda igual | `ConsentChainTest`: «sin Firebase configurado el grafo da el rastreador nulo y activar y desactivar guardan concedido y denegado sin lanzar» (H-28). Las instrumentadas corren con `google-services.json` y no cubren este caso |
| Caso límite: sin catálogo guardado o ilegible | RF-015 | Las de RF-015 |
| Caso límite: sin navegador, sin correo o sin tienda | RF-016, RF-017, RF-018 y RF-021. Al compartir, el selector del sistema ya dice si ninguna app puede recibir el texto, y la app no añade nada (A-14) | Las de esos requisitos |
| Caso límite: dos pulsaciones seguidas en una acción que abre otra app | `ExternalActionsHandler`: tras un `Opened`, ignora otra acción externa durante `EXTERNAL_LAUNCH_GUARD_MILLIS` (2 s) (D-07, H-86) | `AboutViewModelTest`, con tiempo virtual: «Valorar pide la tienda una sola vez aunque se pulse dos veces», «pasados dos segundos se puede valorar otra vez». `AboutTest`: «dosToquesSeguidosEnValorarPidenUnaSolaVez» (los dos toques en un solo gesto, H-62) |
| Caso límite: copiar en Android 12 o anterior | `CopyDialog`: el aviso propio solo con `SDK_INT <= 32` | `AboutTest`: «copiarMuestraElAvisoPropioSoloHastaAndroid12», en API 36 (sin aviso propio) y en `maki_x86_64_api26` (con él) |
| Caso límite: volver de otra app aunque haya girado, o con el proceso cerrado | Orientación bloqueada (constitución §2); el `NavHost` restaura la pila; `MainActivity` es `singleTask` | Certificación: abrir el navegador, girar y volver; `adb shell am kill` con la app en segundo plano en «Acerca de», en la política y en el texto de Apache 2.0, que vuelven al mismo documento (H-105); y «redactar el correo, Inicio, icono de Maki Simi», para dejar constancia de lo que se acepta en §8 (H-65) |
| Caso límite: en dev y qa, la ficha de producción | `AppInfo.storeApplicationId` | `OpenExternalUseCaseTest`: «valorar pide market://details?id=com.makisimi.app también en dev» |
| Caso límite: letra al 200 % | RNF-001 | Las de RNF-001 |

## 5. Contratos

```kotlin
// :core:model — app/PublisherConfig.kt
/** Lo que publica el responsable del producto en este entorno (A-02). Lo construye :app desde BuildConfig. */
public data class PublisherConfig(val privacyPolicyUrl: String, val contactEmail: String)

// :core:model — app/DeviceModel.kt (D-16)
/** Fabricante y modelo que informa el sistema; nunca el nombre que el usuario dio al teléfono ni un identificador. */
public data class DeviceModel(val manufacturer: String, val model: String) {
    /** «motorola moto g84 5G». Si el modelo ya empieza por el fabricante (sin distinguir mayúsculas), solo el modelo; sin espacios sobrantes. */
    public val label: String
}

// :core:model — app/StoreLink.kt (movido desde :feature:launch:presentation; D-15)
public object StoreLink {
    public fun uri(applicationId: String, marketAvailable: Boolean): String   // la de la 001, sin cambios hasta su corrección
    public fun candidates(applicationId: String): List<String>                // market://details?id=… y después la ficha web
    public fun web(applicationId: String): String                             // https://play.google.com/store/apps/details?id=…
}

// :core:model — external/ExternalAppLauncher.kt (D-05)
public sealed interface ExternalRequest {
    public data class ViewUri(val uri: String) : ExternalRequest                           // https:// o market://
    public data class ComposeEmail(val to: String, val subject: String) : ExternalRequest  // cuerpo vacío
    public data class ShareText(val text: String) : ExternalRequest                        // selector del sistema
}
/** Opened: la petición salió. NoApp: ninguna app la atiende, un caso esperado que no se registra (P6). Failed: no se pudo
 *  lanzar (sin Activity reanudada o rechazada por el sistema con SecurityException); el adaptador ya lo registró (H-80, H-90). */
public enum class ExternalOutcome { Opened, NoApp, Failed }
/** Abre otra app. Se llama desde el hilo principal y nunca lanza. */
public interface ExternalAppLauncher { public fun open(request: ExternalRequest): ExternalOutcome }

// :core:model — preferences (revisa 004 D-18; D-10, H-83)
public sealed interface PreferenceWriteFailure { public data object Storage : PreferenceWriteFailure }
// UserPreferencesRepository: suspend fun setTheme(theme: ThemePreference): AppResult<Unit, PreferenceWriteFailure>
//                            suspend fun setAnalyticsConsent(consent: AnalyticsConsent): AppResult<Unit, PreferenceWriteFailure>
// Las demás escrituras siguen devolviendo Unit. Ninguna lanza: el adaptador captura la IOException, la registra como en 004 D-18
// y, en estas dos, devuelve Failure(Storage). FakeUserPreferencesRepository: con failWrites, estas dos devuelven Failure(Storage)
// y no cambian nada; las demás siguen como en la 004.

// :core:model — analítica: SettingChange (004) gana
public data class Theme(val theme: ThemePreference) : SettingChange
// AnalyticsEventMapper: setting = "theme"; setting_value = "system", "light" o "dark"

// :core:testing (H-22)
public class FakeExternalAppLauncher(public var answer: (ExternalRequest) -> ExternalOutcome = { ExternalOutcome.Opened }) : ExternalAppLauncher {
    public val requests: List<ExternalRequest>   // en orden de llegada
}

// :feature:settings:domain
public enum class SettingSaveResult { Unchanged, Saved, Failed }
public class ObserveThemePreferenceUseCase(preferences: UserPreferencesRepository) { public operator fun invoke(): Flow<ThemePreference> }
public class SelectThemeUseCase(preferences: UserPreferencesRepository, tracker: AnalyticsTracker) {
    /** Igual a lo guardado (first()): Unchanged, sin escribir ni registrar. Si no, setTheme: con Success registra
     *  SettingChanged(SettingChange.Theme(choice)) y devuelve Saved; con Failure devuelve Failed sin registrar (D-10, D-11). */
    public suspend operator fun invoke(choice: ThemePreference): SettingSaveResult
}
public class ObserveAnalyticsSharingUseCase(preferences: UserPreferencesRepository) { public operator fun invoke(): Flow<Boolean> }   // Granted → true
public class SetAnalyticsSharingUseCase(preferences: UserPreferencesRepository) {
    /** true → Granted, false → Denied; igual a lo guardado: Unchanged. Success → Saved; Failure → Failed. Nunca registra eventos (A-10). */
    public suspend operator fun invoke(enabled: Boolean): SettingSaveResult
}
/** La versión del catálogo guardado; nulo si aún no hay o no se puede leer (D-12). La de la app llega como valor (AppInfo). */
public class ObserveStoredCatalogVersionUseCase(catalog: SignCatalogRepository) { public operator fun invoke(): Flow<String?> }
/** Los de la pantalla de Ajustes, como TranslateUseCases (002 D-17). La 006 añade aquí los de «Traducir al terminar de dictar» (D-18). */
public data class SettingsUseCases(val observeTheme: ObserveThemePreferenceUseCase, val selectTheme: SelectThemeUseCase,
                                   val observeAnalyticsSharing: ObserveAnalyticsSharingUseCase,
                                   val setAnalyticsSharing: SetAnalyticsSharingUseCase,
                                   val observeCatalogVersion: ObserveStoredCatalogVersionUseCase)
public class GetContactDetailUseCase(appInfo: AppInfo, device: DeviceModel) {
    public operator fun invoke(): String   // "1.0.0 (1) · motorola moto g84 5G"; fuera de prod, además " · dev · mock" (entorno y motor en minúsculas)
}
public sealed interface ExternalAction {
    public data object PublishedPolicy : ExternalAction
    public data class Contact(val subject: String) : ExternalAction
    public data object Rate : ExternalAction
    public data class Share(val message: String) : ExternalAction
}
public enum class MissingApp { Browser, Mail, StoreAndBrowser }   // sin ShareTarget: el selector del sistema nunca falla al abrirse (H-21)
public sealed interface ExternalResult {
    public data object Opened : ExternalResult
    public data class Unavailable(val missing: MissingApp, val copyText: String) : ExternalResult
    /** La petición no salió y no hay respaldo que ofrecer: el lanzador dio Failed, que ya registró (H-80, H-90). */
    public data object NotOpened : ExternalResult
}
public class OpenExternalUseCase(launcher: ExternalAppLauncher, publisher: PublisherConfig, appInfo: AppInfo) {
    public operator fun invoke(action: ExternalAction): ExternalResult
    // En todas las acciones, Failed → NotOpened, sin diálogo ni respaldo.
    // PublishedPolicy: ViewUri(url); con NoApp, Unavailable(Browser, url)
    // Contact(subject): ComposeEmail(contactEmail, subject); con NoApp, Unavailable(Mail, contactEmail)
    // Rate: ViewUri de cada uno de StoreLink.candidates(storeApplicationId) mientras dé NoApp; si todos dan NoApp,
    //       Unavailable(StoreAndBrowser, web)
    // Share(message): ShareText("$message\n$web"); el selector nunca da NoApp (H-21), y si lo diera, NotOpened
    // candidates y web usan appInfo.storeApplicationId, el de producción en todas las variantes
}

// :feature:settings:presentation — contratos MVI (P4)
/** Loading hasta la primera lectura del catálogo: la línea no se pinta. Unavailable solo tras un nulo del puerto (H-71). */
@Immutable public sealed interface CatalogVersionUi {
    public data object Loading : CatalogVersionUi
    public data class Known(val version: String) : CatalogVersionUi
    public data object Unavailable : CatalogVersionUi
}
/** Lo leído de las preferencias (H-44). Hasta la primera lectura no se marca ningún tema ni se compone el interruptor. */
@Immutable public sealed interface SettingsPreferencesUi {
    public data object Loading : SettingsPreferencesUi
    public data class Loaded(val theme: ThemePreference, val analyticsSharing: Boolean) : SettingsPreferencesUi   // la 006 añade su opción
}
@Immutable public data class SettingsUiState(
    val versionName: String,                  // de AppInfo desde el primer estado: nunca «(0)»
    val versionCode: Int,
    val preferences: SettingsPreferencesUi = SettingsPreferencesUi.Loading,
    val catalog: CatalogVersionUi = CatalogVersionUi.Loading,
)
public sealed interface SettingsUiIntent {
    public data class ThemeSelected(val theme: ThemePreference) : SettingsUiIntent   // con Loading, se ignora
    public data object AnalyticsSharingToggled : SettingsUiIntent                     // con Loading, se ignora; dentro del Mutex, el contrario de lo guardado (H-59)
    public data object AvatarClicked : SettingsUiIntent
    public data object PrivacyPolicyClicked : SettingsUiIntent
    public data object AboutClicked : SettingsUiIntent
}
public sealed interface SettingsUiEffect {
    public data object OpenAvatar : SettingsUiEffect
    public data object OpenPrivacyPolicy : SettingsUiEffect
    public data object OpenAbout : SettingsUiEffect
    public data object SaveFailed : SettingsUiEffect   // la Route lo muestra con settings_save_failed
}
public class SettingsViewModel(useCases: SettingsUseCases, appInfo: AppInfo) : ViewModel()   // escrituras en orden (Mutex); appInfo es un valor
@Composable public fun AppSettingsRoute(onOpenAvatar: () -> Unit, onOpenAbout: () -> Unit, onOpenPrivacyPolicy: () -> Unit,
                                        modifier: Modifier = Modifier, viewModel: SettingsViewModel = koinViewModel())
@Composable public fun AppSettingsScreen(state: SettingsUiState, onIntent: (SettingsUiIntent) -> Unit,
                                         snackbarHostState: SnackbarHostState, modifier: Modifier = Modifier)

public enum class CopyKind { Address, Link }   // «Dirección copiada» o «Enlace copiado»
internal fun MissingApp.copyKind(): CopyKind   // Mail → Address, Browser → Address (la dirección publicada de la política), StoreAndBrowser → Link (H-32)
@Immutable public data class CopyDialogUi(val missing: MissingApp, val text: String)
@Immutable public data class AboutUiState(
    val versionName: String,                  // de AppInfo desde el primer estado
    val versionCode: Int,
    val contactDetail: String,                // lo pone el dominio; la pantalla lo mete en about_contact_subject
    val catalog: CatalogVersionUi = CatalogVersionUi.Loading,
    val copyDialog: CopyDialogUi? = null,
)
public sealed interface AboutUiIntent {
    public data object PrivacyPolicyClicked : AboutUiIntent
    public data class ContactClicked(val subject: String) : AboutUiIntent     // texto ya formado con los recursos (D-06)
    public data object RateClicked : AboutUiIntent
    public data class ShareClicked(val message: String) : AboutUiIntent       // about_share_message
    public data object LicensesClicked : AboutUiIntent
    public data object BackClicked : AboutUiIntent
    public data object CopyConfirmed : AboutUiIntent
    public data object CopyDismissed : AboutUiIntent
}
public sealed interface AboutUiEffect {
    public data object OpenPrivacyPolicy : AboutUiEffect
    public data object OpenLicenses : AboutUiEffect
    public data object NavigateBack : AboutUiEffect
    public data class CopyToClipboard(val text: String, val kind: CopyKind) : AboutUiEffect
}
public class AboutViewModel(appInfo: AppInfo, observeCatalogVersion: ObserveStoredCatalogVersionUseCase,
                            getContactDetail: GetContactDetailUseCase, openExternal: OpenExternalUseCase) : ViewModel()
@Composable public fun AboutAppRoute(onBack: () -> Unit, onOpenPrivacyPolicy: () -> Unit, onOpenLicenses: () -> Unit,
                                     modifier: Modifier = Modifier, viewModel: AboutViewModel = koinViewModel())

public enum class LegalDocumentId { PrivacyPolicy, Apache2, Ofl11, Bsd3Protobuf, MitCheckerFramework }   // las dos últimas, A-22   // sin @Serializable: no viaja en ninguna ruta (D-03, H-82)
public enum class LicenseKind(public val document: LegalDocumentId?) { Apache2(LegalDocumentId.Apache2), Ofl11(LegalDocumentId.Ofl11),
    Bsd3Protobuf(LegalDocumentId.Bsd3Protobuf), MitCheckerFramework(LegalDocumentId.MitCheckerFramework), ProviderTerms(null) }
@Immutable public data class ThirdPartyComponent(val id: String, @StringRes val name: Int, @StringRes val author: Int,
                                                 @StringRes val licenseLabel: Int, val license: LicenseKind)
// ThirdPartyNotices.kt: public val components: ImmutableList<ThirdPartyComponent> y, aparte,
// internal val coveredCoordinates: Map<String, List<String>> (del id a sus prefijos grupo:artefacto), que solo leen
// tools/check_licenses.py, con su expresión regular, y ThirdPartyNoticesTest (H-92)
@Immutable public data class LicensesUiState(val components: ImmutableList<ThirdPartyComponent> = ThirdPartyNotices.components)
public sealed interface LicensesUiIntent {
    public data class LicenseClicked(val document: LegalDocumentId) : LicensesUiIntent   // solo los componentes con texto en la app (H-77)
    public data object BackClicked : LicensesUiIntent
}
// ThirdPartyLicensesScreen: con license.document, MakiNavigationRow(title = nombre, subtitle = «autor · licencia») que manda
// LicenseClicked; sin él (ProviderTerms), una Column fusionada (semantics(mergeDescendants = true)) con el nombre en bodyLarge
// y «autor · licencia» en bodyMedium, con el mismo relleno y alto mínimo que la fila, sin onClick, sin Role.Button y sin chevrón
public sealed interface LicensesUiEffect {
    public data class OpenLicenseText(val document: LegalDocumentId) : LicensesUiEffect
    public data object NavigateBack : LicensesUiEffect
}
public class LicensesViewModel : ViewModel()
@Composable public fun ThirdPartyLicensesRoute(onBack: () -> Unit, onOpenLicense: (LegalDocumentId) -> Unit,
                                               modifier: Modifier = Modifier, viewModel: LicensesViewModel = koinViewModel())

@Immutable public data class LegalDocumentUiState(
    val document: LegalDocumentId,
    val publishedUrl: String?,               // solo la política: «Ver la versión publicada»
    val contactEmail: String,                // sustituye {contacto}
    val copyDialog: CopyDialogUi? = null,
)
public sealed interface LegalDocumentUiIntent {
    public data object OpenPublishedClicked : LegalDocumentUiIntent
    public data object CopyConfirmed : LegalDocumentUiIntent
    public data object CopyDismissed : LegalDocumentUiIntent
    public data object BackClicked : LegalDocumentUiIntent
}
public sealed interface LegalDocumentUiEffect {
    public data object NavigateBack : LegalDocumentUiEffect
    public data class CopyToClipboard(val text: String, val kind: CopyKind) : LegalDocumentUiEffect
}
public class LegalDocumentViewModel(document: LegalDocumentId, publisher: PublisherConfig,
                                    openExternal: OpenExternalUseCase) : ViewModel()   // document llega con parametersOf; publisher es un valor (H-43)
@Composable public fun LegalDocumentRoute(document: LegalDocumentId, onBack: () -> Unit, modifier: Modifier = Modifier,
                                          viewModel: LegalDocumentViewModel = koinViewModel { parametersOf(document) })
public sealed interface LegalBlock {
    public data class Heading(val text: String) : LegalBlock
    public data class Paragraph(val text: String) : LegalBlock
}
public object LegalBlocks { public fun parse(items: List<String>, contactEmail: String): List<LegalBlock> }   // «## » → Heading; {contacto} → contactEmail

internal const val EXTERNAL_LAUNCH_GUARD_MILLIS: Long = 2_000L
internal class ExternalActionsHandler(scope: CoroutineScope, openExternal: OpenExternalUseCase,
                                      guardMillis: Long = EXTERNAL_LAUNCH_GUARD_MILLIS) {
    val copyDialog: StateFlow<CopyDialogUi?>
    fun launch(action: ExternalAction)               // se ignora durante guardMillis tras un Opened; Unavailable abre el diálogo; NotOpened, nada
    fun confirmCopy(): Pair<String, CopyKind>?       // cierra el diálogo y devuelve qué copiar, con missing.copyKind()
    fun dismissCopy()
}

// :core:designsystem (P5; D-14). Todo lo crea o lo amplía el [B3] de la 005, sin condición (H-70)
@Composable public fun MakiTopBar(title: String, onBack: () -> Unit, backContentDescription: String, modifier: Modifier = Modifier)
// MakiIconButton(MakiIcons.Ui.back, Neutral) y el título en headlineSmall con heading(); heightIn(min = touchTarget); el título se
// ajusta en varias líneas. Mismo aspecto que la barra de la pantalla Avatar de la 004, que no se toca (docs/diseno.md lo anota)
@Composable public fun MakiNavigationRow(title: String, onClick: () -> Unit, modifier: Modifier = Modifier,
                                         subtitle: String? = null, icon: ImageVector? = null, onClickLabel: String? = null)
// la de la 004 gana onClickLabel, último y con null por defecto: ninguna llamada de la 004 cambia
@Composable public fun MakiSectionHeader(text: String, modifier: Modifier = Modifier)
// labelLarge en onSurfaceVariant, en mayúsculas, heading(); el lector recibe el texto tal cual
@Composable public fun MakiCard(modifier: Modifier = Modifier, corner: MakiHeroCorner = MakiHeroCorner.BottomStart,
                                containerColor: Color = …, elevated: Boolean = true,
                                onClick: (() -> Unit)? = null, onClickLabel: String? = null,
                                content: @Composable ColumnScope.() -> Unit)
// con onClick: un botón (Role.Button) de un solo nodo, con la pulsación recortada a hero(corner); sin onClick, como hoy
@Composable public fun MakiChoiceChips(items: List<MakiChoiceItem>, selectedId: String, onSelect: (String) -> Unit,
                                       modifier: Modifier = Modifier, enabled: Boolean = true)
// misma firma; siempre FlowRow con selectableGroup en vez de la fila desplazable, también en el encuadre y los modos de la 004 (H-89)

// :feature:launch:presentation (revisa 004 D-06; H-61)
// LaunchUiState.preference: ThemePreference? = null (nulo hasta la primera lectura; resolvedTheme es nulo mientras tanto)
// holdsSplash = gate == Checking || (gate == Ready && (sceneBackground == null || preference == null))
// LaunchViewModel: app_opened solo si el primer valor que emite applyAnalyticsConsent() es true; entonces espera al tema efectivo
//                  y lo registra una vez. Si el primero es false, no lo registra en este proceso (D-11, H-38)

// :app — rutas sin argumentos (D-03, H-82)
@Serializable data object AboutRoute
@Serializable data object LicensesRoute
@Serializable data object PrivacyPolicyRoute   // → LegalDocumentRoute(document = LegalDocumentId.PrivacyPolicy)
@Serializable data object ApacheLicenseRoute   // → LegalDocumentRoute(document = LegalDocumentId.Apache2)
@Serializable data object OflLicenseRoute      // → LegalDocumentRoute(document = LegalDocumentId.Ofl11)
@Serializable data object BsdLicenseRoute      // → LegalDocumentRoute(document = LegalDocumentId.Bsd3Protobuf), A-22
@Serializable data object MitLicenseRoute      // → LegalDocumentRoute(document = LegalDocumentId.MitCheckerFramework), A-22
// OpenLicenseText(document) → when (document) { Apache2 → ApacheLicenseRoute; Ofl11 → OflLicenseRoute; PrivacyPolicy → PrivacyPolicyRoute }
fun NavController.navigateInSettings(route: Any)                       // launchSingleTop = true
fun NavController.onlyIfCurrent(entry: NavBackStackEntry, action: () -> Unit)   // ejecuta action solo si entry es currentBackStackEntry (D-02, H-74)
internal class IntentExternalAppLauncher(application: Application, logger: AppLogger) : ExternalAppLauncher {
    // En el constructor registra Application.ActivityLifecycleCallbacks: guarda en una WeakReference la Activity de
    // onActivityResumed y la suelta en su onActivityPaused (D-05, H-41)
    internal fun intentFor(request: ExternalRequest): Intent
    internal fun close()                       // quita sus callbacks; solo lo usan las pruebas (H-103)
}
// intentFor: ViewUri → ACTION_VIEW con la URI. ComposeEmail → ACTION_SENDTO con "mailto:" + to + "?subject=" + Uri.encode(subject)
// (el destinatario solo en la URI; el asunto también en EXTRA_SUBJECT; sin EXTRA_TEXT ni EXTRA_EMAIL, H-42, H-65).
// ShareText → createChooser(ACTION_SEND text/plain con EXTRA_TEXT, null). Ningún flag de tarea nueva.
// open: startActivity desde la Activity reanudada. Sin ella → logger.error(COMPONENT, "open", causa propia sin datos) y Failed.
// ActivityNotFoundException → NoApp sin registrar; SecurityException → logger.error(COMPONENT, "open", e) y Failed
// ui/SystemBars.kt
internal class SystemBars(activity) { fun install(); fun update(dark: Boolean) }   // enableEdgeToEdge(SystemBarStyle.auto(…) { dark ?: modo del teléfono }, scrims de colors.xml)
// MainActivity: launchViewModel.uiState.map { it.resolvedTheme }.filterNotNull().distinctUntilChanged() → systemBars.update.
//               No llama a UiModeManager.setApplicationNightMode (D-09, A-19). openStore no cambia (D-15)
// appModule: single { publisherConfigFromBuildConfig() }, single { DeviceModel(Build.MANUFACTURER, Build.MODEL) },
//            single<ExternalAppLauncher>(createdAtStart = true) { IntentExternalAppLauncher(androidApplication(), get()) }
//            (un solo enlace: IntentExternalAppLauncherTest construye el adaptador directamente, H-90)
// BuildConfig, por entorno: String PRIVACY_POLICY_URL y String CONTACT_EMAIL
// AndroidManifest: <meta-data android:name="google_analytics_automatic_screen_reporting_enabled" android:value="false" /> (D-19)

// build-logic (D-08)
// propiedades: makisimi.<dev|qa|prod>.privacyPolicyUrl y makisimi.<dev|qa|prod>.contactEmail
// marcadores si faltan: https://example.com/maki-simi/privacidad y contacto@example.com
abstract class VerifyStoreConfigTask : DefaultTask() {
    @get:Input abstract val privacyPolicyUrl: Property<String>
    @get:Input abstract val contactEmail: Property<String>
}
// verifyProdStoreConfig falla si un valor está vacío, es un marcador (dominio example.com), la dirección no empieza por https://
// o el correo no tiene «@». Mensaje: «El bundle de tienda de prod necesita makisimi.prod.privacyPolicyUrl y makisimi.prod.contactEmail
// con valores reales; hoy: <lo que falta>. Ponlos en gradle.properties o con -P.»
// Dependen de ella packageMockProdReleaseBundle y packageUnityProdReleaseBundle, las tareas que escriben el AAB; sign…Bundle y
// bundle…ProdRelease dependen de esas, así que también pasan por ella. Nada más depende de ella (H-64)
```

**Textos de la feature** (`strings.xml`, en español):

- **Ajustes:** `settings_title` «Ajustes»; `settings_appearance` «Apariencia»; `settings_theme` «Tema»; `settings_theme_light` «Claro»; `settings_theme_dark` «Oscuro»; `settings_theme_system` «Sistema»; `settings_avatar` «Avatar»; `settings_avatar_summary` «Apariencia, brillo y batería».
- **Privacidad:** `settings_privacy` «Privacidad»; `settings_analytics` «Compartir estadísticas de uso»; `settings_analytics_support` «Nunca el texto que traduces»; `settings_analytics_explanation`, con el texto de A-15; `settings_privacy_policy` «Política de privacidad».
- **Tarjeta «Acerca de»:** `settings_about` «Acerca de»; `settings_about_version` «Maki Simi %1$s (%2$d)»; `settings_about_catalog` «Catálogo %1$s · señas pendientes de validar con hablantes de LSP»; `settings_about_catalog_unavailable` «Catálogo no disponible · señas pendientes de validar con hablantes de LSP»; `settings_about_open` «abrir Acerca de».
- **Aviso de error:** `settings_save_failed` «No se pudo guardar el cambio. Inténtalo de nuevo.».
- **Pantalla «Acerca de», cabecera:** `about_title` «Acerca de»; `about_back` «Volver a Ajustes»; `about_catalog` «Catálogo de señas %1$s»; `about_catalog_unavailable` «Catálogo de señas: no disponible»; `about_validation` «Las señas son aproximaciones pendientes de validar con hablantes de LSP».
- **Pantalla «Acerca de», créditos:** `about_credits` «Créditos»; los cuatro créditos de A-17.
- **Pantalla «Acerca de», filas:** `about_more` «Contacto y legal»; `about_privacy_policy` «Política de privacidad»; `about_contact` «Enviar sugerencia o reportar un problema»; `about_contact_hint` «abrir el correo»; `about_contact_subject` «Maki Simi %1$s»; `about_rate` «Valorar»; `about_rate_hint` «abrir la tienda»; `about_share` «Compartir»; `about_share_hint` «elegir con qué app compartir»; `about_share_message` «Maki Simi: traduce a Lengua de Señas Peruana con un avatar»; `about_licenses` «Licencias».
- **Diálogo de copiar:** `external_missing_mail` «No hay ninguna app de correo»; `external_missing_browser` «No hay ningún navegador»; `external_missing_store` «No se pudo abrir la ficha de la app»; `external_copy` «Copiar»; `external_close` «Cerrar»; `external_copied_address` «Dirección copiada»; `external_copied_link` «Enlace copiado».
- **Licencias:** `licenses_title` «Licencias»; `licenses_back` «Volver a Acerca de»; `licenses_intro` «Maki Simi usa estos componentes de terceros.»; `licenses_component_detail` «%1$s · %2$s» (autor y licencia, H-77).
- **Documentos:** `legal_back` «Volver»; `legal_policy_title` «Política de privacidad»; `legal_policy_version` «Versión del %1$s», con `legal_policy_date_label` («22 de octubre de 2026», en `legal_privacy_policy.xml`, H-76); `legal_policy_open_published` «Ver la versión publicada»; `legal_policy_open_hint` «abrir el navegador», que es el `onClickLabel` de su fila (H-24); `legal_apache_title` «Apache License 2.0»; `legal_ofl_title` «SIL Open Font License 1.1»; `legal_bsd_title` «BSD 3-Clause License»; `legal_mit_title` «MIT License» (A-22).

**Esquinas de las tarjetas de Ajustes (boceto):** «Apariencia» `BottomStart`, «Avatar» `BottomEnd` y «Privacidad» `TopEnd`, las tres blancas con la sombra `card`; «Acerca de» `TopStart`, en `primaryContainer` y plana.

## 6. Modelo de datos

**Room y DataStore.** No cambian. El tema (`theme`: `system`, `light` o `dark`) y el consentimiento (`analytics_consent`) existen desde la 001; la 005 solo los escribe. Las escrituras siguen la regla de 004 D-18: un fallo no lanza y no cambia nada; las dos que usa la 005 devuelven además su resultado (D-10).

**Datos de compilación nuevos.** Son dos campos de `BuildConfig` por entorno:

| Propiedad de Gradle | Campo de `BuildConfig` | dev y qa sin la propiedad | prod sin la propiedad |
|---------------------|------------------------|---------------------------|-----------------------|
| `makisimi.<entorno>.privacyPolicyUrl` | `PRIVACY_POLICY_URL` | `https://example.com/maki-simi/privacidad` | el marcador; el empaquetado del bundle de tienda falla (RNF-005) |
| `makisimi.<entorno>.contactEmail` | `CONTACT_EMAIL` | `contacto@example.com` | ídem |

`makisimiVariants` los imprime en orden alfabético: `CONTACT_EMAIL`, `ENGINE`, `ENVIRONMENT`, `PRIVACY_POLICY_URL`, `REMOTE_CONFIG_MIN_FETCH_SECONDS`.

**Recursos.** `legal_policy_date` (ISO, `AAAA-MM-DD`), `legal_policy_date_label` (en palabras) y los `string-array` `legal_policy_blocks`, `legal_apache_blocks` y `legal_ofl_blocks`, con el formato de D-04. El primer bloque de la OFL es el aviso de Nunito.

**Versiones publicadas de la política (A-20).** `docs/privacidad/<AAAA-MM-DD>.html`, una por versión publicada, e `index.html`, la vigente, que enlaza las demás. Las escribe `export_privacy_policy.py --publish` al publicar un bundle de tienda; un archivo de fecha no cambia después, y Git guarda su historia. Hasta entonces la versión es un borrador y la carpeta no tiene su archivo. La 005 no publica ninguna (D-04).

**Referencias de las pruebas del teléfono.** `app/src/androidTest/assets/legal/`: `privacy_policy.txt` (los bloques de la política tal como los lee el script, uno por línea y con `{contacto}` sin sustituir; lo escribe el script), `apache-2.0.txt` (el texto canónico de apache.org) y `ofl-1.1.txt` (copia de `core/designsystem/NUNITO-OFL.txt`) (D-04, H-95).

**Manifiesto.** Una meta-data nueva, `google_analytics_automatic_screen_reporting_enabled=false` (D-19). Sin permisos ni `<queries>` nuevos.

**En memoria.** Viven en el estado de cada ViewModel la guardia de las acciones externas y el diálogo de copiar. El orden de las escrituras lo lleva un `Mutex` del ViewModel. `LaunchUiState.preference` es nula hasta la primera lectura. El lanzador guarda una referencia débil a la Activity reanudada. No se persiste nada nuevo, ni en la app ni en el sistema: la app no fija el modo noche (D-09).

## 7. Decisiones

### D-01: Dos módulos para la funcionalidad, con los casos de uso de Ajustes agrupados

- **Elegido:** `:feature:settings:domain` (`makisimi.jvm.library`, con `koin-core`) y `:feature:settings:presentation` (`makisimi.android.feature`, con su `namespace` y la dependencia de su dominio), con `settingsDomainModule` y `settingsModule` en `koinModules()`. Los cinco casos de uso de Ajustes van en `SettingsUseCases`, como `TranslateUseCases` y `AvatarSettingsUseCases`, porque la 006 añadirá dos o tres y el ViewModel pasaría de los cinco de 002 D-17 (H-66). «Acerca de» y el documento reciben menos de cinco y no se agrupan.
- **Descartado:** seguir con la pantalla en `:app`, que no tendría contrato MVI ni pruebas de ViewModel, y la arquitectura reserva `:app` para componer. También se descarta meter Ajustes dentro de `:feature:avatar` (Avatar es otra funcionalidad, P2) y dejar cinco parámetros sueltos hasta la 006, que tendría que rehacer el constructor, el módulo Koin y las pruebas de la 005.
- **Motivo:** P1, P2 y P4, con la misma forma que el traductor, el catálogo y el avatar (`docs/arquitectura.md`: «las funcionalidades siguientes (ajustes, …) añaden `:feature:<x>:domain` y `:feature:<x>:presentation`»), y D-18.

> **Revisada por la 006 (D-15, 2026-10-23):** `SettingsUseCases` gana tres campos (`ObserveVoiceAutoTranslateUseCase`, `SetVoiceAutoTranslateUseCase` y `CheckVoiceInputUseCase`) sin cambiar el constructor de `SettingsViewModel`.

### D-02: Las pantallas son destinos del grafo de Ajustes (reutiliza 004 D-08)

- **Elegido:** `AboutRoute`, `LicensesRoute`, `PrivacyPolicyRoute`, `ApacheLicenseRoute` y `OflLicenseRoute` entran en `navigation<SettingsGraph>` junto a `SettingsRoute` y `AvatarRoute`. La píldora elige la sección por la jerarquía del destino, Atrás (del sistema o de `MakiTopBar`) hace `popBackStack()` y `navigateToSection` con `restoreState` reabre la última pantalla, también al tocar Ajustes estando en la sección, como aceptó la 004.
  - **Toques repetidos (H-74).** `:app` ejecuta cada callback solo si la entrada que lo emite es la actual del `NavController` (`onlyIfCurrent(entry)`) y navega con `launchSingleTop`. `navigate` y `popBackStack` cambian la entrada actual en el acto, así que un segundo toque en la pantalla que se va, durante el fundido de 700 ms, o un segundo Atrás no hacen nada; y un toque en la pantalla que entra, aunque su fundido siga, sí navega. `SettingsNavigationTest` prueba los dos lados.
- **Descartado:**
  - `dropUnlessResumed` en los callbacks (versión 2): el `NavHost` aplica el fundido de `SECTION_FADE_MILLIS` (700 ms) a todos los destinos, y Navigation deja la entrada que entra en STARTED hasta que termina, así que descartaba en silencio cualquier toque en los primeros 700 ms de cada pantalla, también el Atrás de la barra;
  - acortar o quitar el fundido dentro de `SettingsGraph`: cambia la transición de la 012 y no arregla el criterio;
  - las subpantallas como estado de un solo ViewModel con `BackHandler` (003 D-09): vale dentro de una feature, pero aquí Avatar ya es un destino y mezclar los dos modelos rompería «Atrás vuelve a la anterior» entre Avatar y «Acerca de»;
  - rutas de primer nivel: ninguna sección las reconocería y la píldora marcaría Traductor;
  - un `NavHost` anidado dentro de la feature: dos controladores de navegación y la restauración se haría a mano.
- **Motivo:** RF-009, RF-019 y RF-020 con el mismo comportamiento que Avatar (A-04), y P2: `:app` navega.

> **Revisada por la 010 (D-03, 2026-10-24):** `SettingsGraph` gana `IntroductionRoute`, sin argumentos, que compone la introducción en modo repaso (`OnboardingRoute(mode = Review)`) y vuelve a «Acerca de» con `onlyIfCurrent(entry) { popBackStack() }`; mientras es el destino actual, la píldora no se compone. La spec de la 005 gana la enmienda de A-04 (la fila «Ver introducción»).

### D-03: Un ViewModel por destino; una sola pantalla de documento, con tres rutas sin argumentos

- **Elegido:** `SettingsViewModel`, `AboutViewModel`, `LicensesViewModel` y `LegalDocumentViewModel`. El documento es una pantalla genérica para la política y los dos textos de licencia, a la que llevan tres rutas sin argumentos de `:app`: `PrivacyPolicyRoute`, `ApacheLicenseRoute` y `OflLicenseRoute`. Cada una compone `LegalDocumentRoute(document = …)` con su `LegalDocumentId`, que llega al ViewModel con `parametersOf`; como el ViewModel es de la entrada, cada documento tiene el suyo. `LegalDocumentId` es un enum normal, sin `@Serializable`. `:app` traduce `OpenLicenseText(document)` a su ruta con un `when` exhaustivo. `KoinGraphTest` mantiene `LegalDocumentId` en `handBuilt`. `LegalDocumentViewModel` recibe `PublisherConfig` como valor, igual que `LaunchViewModel` recibe `AppInfo` (H-43), y `SettingsViewModel` y `AboutViewModel` reciben `AppInfo` del mismo modo (H-71). `LicensesViewModel` solo expone una lista constante y traduce los toques en efectos: es mínimo, pero mantiene el contrato de P4 en todas las pantallas.
  - **Por qué sin argumentos (H-82).** Navigation 2.10 resuelve un argumento enum de una ruta tipada con `Class.forName` sobre su nombre serializado (`NavTypeConverter_androidKt` avisa: «If the build is minified, try annotating the Enum class with androidx.annotation.Keep»). Las variantes release pasan por R8 con ofuscación y `makisimi.keep` no conserva nada de la feature, así que el enum se renombra, y `navigation<SettingsGraph>` lanzaría al construir el grafo en la primera composición: toda variante release, también el bundle de tienda, se cerraría al arrancar. Conservarlo con `@Keep` o `-keepnames` es una regla de conservación que P8 no admite sin enmienda. Hoy ninguna ruta lleva un enum, y así sigue. La certificación lo comprueba con una compilación minimizada (§9).
- **Descartado:**
  - `DocumentRoute(val document: LegalDocumentId)` con el enum `@Serializable` (versión 2, H-49): se rompe con R8 y solo lo arreglaría una regla de conservación nueva;
  - el identificador como `String` en la ruta con una correspondencia total (`entries.firstOrNull`, y volver atrás si no hay): una correspondencia y un caso de error que tres rutas sin argumentos no necesitan;
  - una pantalla por cada licencia: son tres rutas, pero una sola pantalla;
  - pantallas sin ViewModel para Licencias y el texto de una licencia (P4 no tiene excepciones, y la pantalla del documento tiene lógica para la política);
  - leer el argumento de `SavedStateHandle` por su nombre (ataría la feature al nombre de una propiedad de una ruta de `:app`);
  - `GetPublisherConfigUseCase`, un caso de uso que solo devolvía el valor inyectado.
- **Motivo:** P4 en todas las pantallas sin repetir pantallas, P8 sin reglas de conservación nuevas, y sin piezas que no hacen nada.

> **Revisada por la 010 (D-03 y D-05, 2026-10-24):** el modo de la introducción llega al ViewModel por `parametersOf(OnboardingMode)`, como `LegalDocumentId`; `KoinGraphTest` lo añade a `handBuilt`. Dos rutas sin argumentos (`OnboardingRoute` raíz e `IntroductionRoute` en Ajustes) en lugar de una con argumento, por la misma razón que aquí (R8).

### D-04: Los documentos son recursos por bloques con reglas de escritura; la página publicada sale del mismo recurso y cada versión publicada queda en el repositorio (A-05, A-20)

- **Elegido:**
  - **Formato.** Cada documento es un `string-array` de bloques. Un bloque que empieza por «## » es un encabezado (`heading()`); los demás son párrafos. `{contacto}` se sustituye por el correo del entorno y es la única marca entre llaves admitida. `LegalBlocks.parse` es pura y tiene su prueba JVM.
  - **Reglas de escritura (H-52).** `aapt2` quita sin avisar las comillas rectas sin escapar, junta espacios y saltos de línea, falla con un apóstrofo sin `\` y trata como referencia un elemento que empieza por `@` o `?`. Por eso:
    - la política se escribe con comillas latinas «» y el apóstrofo tipográfico ’, sin barras ni comillas ASCII (`\`, `"`, `'`), así que no lleva ningún escape;
    - las licencias, que deben reproducirse literalmente, llevan `\"` y `\'` donde el original tiene comillas rectas y un bloque por párrafo, sin depender de los espacios ni de los saltos de línea dentro de un bloque;
    - ningún elemento empieza por `@` o `?`.
    `tools/check_licenses.py` falla ante cualquier `\`, `"` o `'` en `legal_privacy_policy.xml`, ante una `"` o una `'` sin escapar en `legal_licenses.xml`, y ante un elemento que empiece por `@` o `?` en cualquiera de los dos (H-84). `LicensesTest` comprueba que `"License" shall mean` sale literal en la pantalla.
  - **Fecha (H-76).** `legal_policy_date` va en ISO (`2026-10-22`), para el script y el nombre del archivo publicado; `legal_policy_date_label` es la que se ve («22 de octubre de 2026»), en la pantalla y en la página, y TalkBack la lee como una fecha. `check_licenses.py` comprueba que las dos son la misma fecha, con los nombres de los meses en español.
  - **Pantalla.** `LegalDocumentScreen` es una `Column` con `verticalScroll`: los documentos tienen unas decenas de bloques, y así todos los encabezados están compuestos y TalkBack puede saltar entre ellos (H-63). Lleva `MakiTopBar`, la fecha (solo en la política) y los bloques en `bodyLarge` o `titleMedium` sin altos fijos. Al final de la política va «Ver la versión publicada» como `MakiNavigationRow` con `onClickLabel` «abrir el navegador», así que se anuncia como las demás acciones que abren otra app (H-24).
  - **Página publicada (H-54, H-75, H-84, H-96; A-20).** `scripts/export_privacy_policy.py` lee el mismo XML. Como la política no lleva escapes, solo decodifica las entidades XML y junta los espacios, como `aapt2`. Forma una página HTML autónoma con el título, la fecha legible y los bloques, con `{contacto}` sustituido por el correo de prod de `gradle.properties` o de `--contact`. Termina con 2 si el correo es un marcador o si queda alguna marca entre llaves sin sustituir.
    - **Sin opciones** comprueba y no publica nada. Si `docs/privacidad/<fecha>.html` ya existe y no es igual a la página que forma, termina con 2: el texto o el correo de una versión publicada cambiaron sin fecha nueva. Si no existe, la versión es un borrador y puede cambiar con la misma fecha. Además escribe la referencia de la política para las pruebas del teléfono (abajo).
    - **Con `--publish`**, que David ejecuta al publicar un bundle de tienda (`docs/firebase.md`, lista de publicación), escribe `docs/privacidad/<fecha>.html` y rehace `index.html` con la versión vigente y un enlace a cada `<fecha>.html` de la carpeta, que son las publicadas, así que no hay enlaces rotos. Se niega, con 2, si el archivo de la fecha ya existe con otro contenido.
    - Los archivos versionados son el registro de lo publicado: un archivo de fecha no cambia después, Git guarda su historia y la certificación compara sin red. David sube la carpeta tal cual y no borra nada. «Ver la versión publicada» abre la dirección del entorno, es decir, la vigente.
  - **Prueba en el teléfono (H-95).** `LegalDocumentTest` «losTextosLegalesSonIgualesASusReferencias» compara bloque a bloque lo que devuelve `resources.getStringArray` para `legal_policy_blocks`, `legal_apache_blocks` y `legal_ofl_blocks` con sus referencias de `app/src/androidTest/assets/legal/`, que lee con el `context` de la instrumentación: `privacy_policy.txt`, que escribe el script, con un bloque por línea y `{contacto}` sin sustituir; `apache-2.0.txt`, el texto canónico de apache.org; y `ofl-1.1.txt`, copia de `NUNITO-OFL.txt`. En estas dos, los párrafos van separados por una línea vacía y se comparan con los espacios juntados. Es la carpeta de assets por defecto de androidTest, así que el build no cambia. `test_export_privacy_policy.py` falla si `privacy_policy.txt` no está al día y `check_licenses.py`, si `ofl-1.1.txt` no es igual a `NUNITO-OFL.txt`. Así la igualdad entre la copia de la app y la página (RNF-003) se comprueba sin esperar a que David publique, y la de las licencias con su original, con lo que `aapt2` haya hecho de verdad.
    - **Avisos y APPENDIX (T66).** Delante de los párrafos de `apache-2.0.txt`, la lista esperada lleva, por cada archivo de `assets/legal/notices/` en orden alfabético, el encabezado `## <grupo>:<artefacto>` sacado del nombre del archivo y los párrafos del aviso, que es copia de `evidencia/notices/`; la revisión de la T64 no encontró ninguno, así que hoy la carpeta no existe. El recurso lleva el texto de apache.org entero, APPENDIX incluido, porque el original lo trae y la licencia pide acompañar «a copy of this License». Decidido por delegación de David, con su aprobación del 2026-10-24.
  - **Licencias.** Su texto es el original, en inglés, con `translatable="false"`.
- **Descartado:**
  - un WebView o HTML en la app: no está en el stack y SEC018 vigila JavaScript;
  - archivos `raw` leídos en Compose: lectura de disco en el hilo principal y otra forma de recurso;
  - Markdown con un intérprete, que es una dependencia o un intérprete propio para dos marcas;
  - una sección por recurso numerado: el orden tendría que repetirse en Kotlin y en el script;
  - mantener la página publicada a mano, que diverge;
  - `CDATA` o HTML dentro de los recursos, que `aapt2` también reinterpreta y que el script tendría que imitar;
  - un `LazyColumn`, que no compone los encabezados fuera de pantalla;
  - que la app enlace la página de su propia fecha: «Ver la versión publicada» es para leer la vigente, y la copia de su fecha ya está en la app;
  - aceptar en silencio que la copia de una versión antigua difiera de la página publicada;
  - el registro `scripts/privacy_policy_versions.txt` con la huella de los bloques y `--register` (versión 2): era un segundo registro de lo publicado aparte de las páginas, no veía el correo y sus reglas («las líneas no se cambian», una fecha nueva por cada cambio) chocaban con un texto que aún se revisa antes de publicarse (H-75, H-84, H-96);
  - imitar en el exportador los escapes de `aapt2` (`\'`, `\"`, `\n`, `\uXXXX`, el texto entre comillas) con sus fixtures: la política no puede llevarlos, y la comprobación lo hace cumplir (H-84);
  - un estado «borrador» o «publicada» escrito en un registro con `--publish` que lo cambia: el archivo de la fecha ya dice si se publicó;
  - formatear la fecha con `java.time` al mostrarla: depende de los datos de idioma del teléfono y el script necesitaría igualmente los nombres de los meses (H-76, H-100);
  - comparar la copia con la página publicada solo en la certificación: dependía de que David hubiera dado el correo y publicado (H-95).
- **Motivo:** RNF-001, RNF-003, A-05 y A-20 («la misma fecha y el mismo texto»), con P5: los textos visibles van en recursos; y las licencias exigen reproducir su texto.

> **Enmienda (2026-10-24, decidido por David Bernardo, spec A-26):** la política se publica en un gist de GitHub. `export_privacy_policy.py` gana `--markdown <archivo>`, que escribe la versión vigente en Markdown de GitHub (título, fecha legible y apartados, con lo que Markdown interpretaría escapado) desde el mismo recurso; la copia versionada es `docs/privacidad/politica-de-privacidad.md`, y `test_export_privacy_policy.py` comprueba que está al día. La historia de revisiones del gist enlaza las versiones anteriores; `--publish` y los archivos `<fecha>.html` siguen siendo la guardia de A-20.

### D-05: Lo que sale de la app pasa por un puerto con peticiones tipadas (A-14)

- **Elegido:**
  - **Puerto.** `ExternalAppLauncher` (`:core:model`) recibe tres peticiones (`ViewUri`, `ComposeEmail` y `ShareText`) y devuelve `Opened`, `NoApp` (ninguna app la atiende, un caso esperado) o `Failed` (no se pudo lanzar: sin Activity reanudada o con un `SecurityException`, ya registrado). `OpenExternalUseCase` convierte `Failed` en `NotOpened` en todas las acciones, sin diálogo ni respaldo, porque decir «No hay ningún navegador» o probar la ficha web sería falso o inútil (H-80, H-90).
  - **Respaldos.** La cadena es del dominio, en `OpenExternalUseCase`: tienda, ficha web, «Copiar»; navegador, «Copiar»; correo, «Copiar». Así se prueba entera en la JVM con `FakeExternalAppLauncher`, que contesta según la petición (H-22). Compartir no tiene respaldo propio: `startActivity` con `Intent.createChooser` lo atiende siempre el selector del sistema, que nunca lanza `ActivityNotFoundException` y, si ninguna app acepta el texto, lo dice él mismo (H-21). Su único fallo posible es `Failed`, que da `NotOpened` como en las demás acciones; no hay caso aparte.
  - **Adaptador.** `IntentExternalAppLauncher` vive en `:app`, como `GatewayEngineAvailabilityMonitor`. Se crea con `createdAtStart` y registra en su constructor unos `ActivityLifecycleCallbacks` con los que guarda, en una referencia débil, la Activity reanudada (H-41). Así `MainActivity` no tiene que adjuntarlo ni soltarlo, y el lanzador no puede quedar sin Activity sin que se note: sin ninguna reanudada registra el error y devuelve `Failed`. Convierte cada petición en un intent con `intentFor` y lo lanza con esa Activity. La falta de una app se detecta por `ActivityNotFoundException` al abrir, así que no hace falta visibilidad de paquetes para el navegador ni para el correo, y no hay `<queries>` nuevos. Es un caso esperado, da `NoApp` y no se registra (P6); un `SecurityException` se registra y da `Failed`. En Koin hay una sola definición, `single<ExternalAppLauncher>(createdAtStart = true)`; la prueba del adaptador lo construye directamente, porque es `internal` de `:app` (H-90).
  - **Correo.** El destinatario va solo en la URI `mailto:`, porque algunos clientes suman la URI y `EXTRA_EMAIL` y lo muestran dos veces. El asunto va en la URI, codificado con `Uri.encode` (UTF-8, `%20` para el espacio, RFC 6068), y en `EXTRA_SUBJECT`, porque cada app lee uno u otro. No va `EXTRA_TEXT` (H-65, H-42).
  - **La tarea de la otra app (H-65).** Ninguna petición lleva `FLAG_ACTIVITY_NEW_TASK`. `MainActivity` es `singleTask`, así que la redacción de un correo o el destino de compartir, si se abren dentro de la tarea de Maki Simi, se cierran cuando el usuario va a Inicio y vuelve por el icono de Maki Simi. Por Recientes no se cierran. Se acepta (§8).
  - **Pruebas.** Las instrumentadas de las pantallas sustituyen el puerto por `FakeExternalAppLauncher` (D-20). Las del adaptador real, en `IntentExternalAppLauncherTest`, interceptan cada `startActivity` con un `Instrumentation.ActivityMonitor` que sobrescribe `onStartActivity(Intent)` y devuelve un resultado sin abrir ninguna app. Está en el SDK desde la API 24, así que no hace falta ninguna dependencia nueva (H-55). Comprueban la acción, la URI exacta, los extras, el `EXTRA_INTENT` del selector y que no hay flags de tarea nueva. Además, que un esquema que ninguna app abre da `NoApp` sin cerrar la app y que sin Activity reanudada da `Failed` y se registra. Que la otra app lo muestra se comprueba a mano en la certificación.
  - **El monitor (H-103).** `onStartActivity(Intent)` solo se consulta si el monitor se crea con el constructor sin argumentos, y un monitor que lo intercepta todo se tragaría también el arranque de `ActivityScenario` y colgaría la prueba. Por eso es `object : Instrumentation.ActivityMonitor() { override fun onStartActivity(intent: Intent) = … }`, que devuelve un `ActivityResult` solo mientras la prueba captura y nulo para el esquema desconocido, de modo que ese intent llega al sistema y salta la `ActivityNotFoundException` real. Se añade con la Activity ya en RESUMED y se quita en `@After`. Cada lanzador que la prueba construye, también el de «sin Activity reanudada», que se crea con la Activity ya reanudada y por eso no la ve, se cierra con su `close()` interno en `@After`, para no dejar `ActivityLifecycleCallbacks` vivos en el proceso compartido (no hay orquestador).
  - **001.** La 005 no cambia `MainActivity.openStore`; su corrección va aparte (D-15).
- **Descartado:**
  - efectos de la Route con callbacks de `:app` para cada acción, como 001 D-23: con cuatro acciones y dos respaldos, la cadena quedaría en `:app` sin pruebas JVM;
  - Espresso-Intents: fuera de la tabla del stack (constitución §3);
  - `<queries>` para `https` y `mailto` con `resolveActivity`: más manifiesto, `audit_security.py` y una consulta que no garantiza que abrir funcione;
  - un `<queries>` de `ACTION_SEND` y `queryIntentActivities` para dar a «Compartir» un respaldo propio: más manifiesto para repetir lo que el selector del sistema ya dice (H-21, opción b);
  - un módulo `:core:externalapps` para una clase;
  - el contexto de la aplicación con `FLAG_ACTIVITY_NEW_TASK`, siempre o como respaldo sin Activity: las peticiones solo salen de una pantalla reanudada, y ese camino ocultaría un fallo del seguimiento (H-41);
  - adjuntar y soltar la Activity desde `MainActivity`: una referencia mutable que depende de que otra clase se acuerde;
  - `FLAG_ACTIVITY_NEW_TASK` en el correo y en compartir para que sobrevivan al icono: si la app de correo ya tiene su tarea abierta, la redacción se apila en ella y al enviar Atrás lleva a su bandeja, no a Maki Simi (H-65);
  - probar solo una función pura `intentFor` sin lanzar nada: no ve los flags ni que el intent llegue a `startActivity` (H-25). `intentFor` se queda como función interna, y las pruebas pasan por `open`;
  - un `MailtoUri` propio en `:core:model`: repite `Uri.encode` y solo lo usa el adaptador (H-42);
  - devolver `NoApp` también sin Activity reanudada (versión 2): en la política, el correo o «Valorar» acababa en un diálogo que decía, en falso, que no había navegador o app de correo, y en «Valorar» hacía un segundo intento que también fallaba (H-80, H-90);
  - dos definiciones en Koin, la clase concreta y el puerto que apunta a ella: la prueba del adaptador no necesita sacarlo del grafo (H-90).
- **Motivo:** A-14, RF-005 a RF-007, RF-011, RF-016 a RF-018 y RF-021, P6 y P8 (sin permisos ni visibilidad nuevos).

> **Revisada por la 006 (D-06, 2026-10-23):** `ExternalRequest` gana `AppSettings`, la ficha de la app en los ajustes del sistema (`ACTION_APPLICATION_DETAILS_SETTINGS`).

### D-06: Los textos de las peticiones salen de los recursos; el dominio pone los datos

- **Elegido:** `GetContactDetailUseCase` da el detalle técnico («1.0.0 (1) · motorola moto g84 5G · dev · mock»). La pantalla forma el asunto con `about_contact_subject` («Maki Simi %1$s») y lo manda en `ContactClicked(subject)`. El mensaje compartido es `about_share_message` y viaja en `ShareClicked(message)`; el dominio añade el enlace en la línea siguiente. Las pruebas JVM comprueban la composición con los textos que reciben, y `AboutTest` comprueba el asunto y el texto reales con los recursos.
- **Descartado:** escribir el texto en Kotlin dentro del dominio (P5: los textos visibles van en `strings.xml`; el mensaje compartido se lee en otra app); que el ViewModel lea recursos (P4: sin `Context`); que el adaptador de `:app` ponga los textos (la composición quedaría sin pruebas JVM y los textos de la feature, en `:app`).
- **Motivo:** P4 y P5 a la vez. P4 pide que los mensajes al usuario viajen como tipos, y aquí no es un mensaje de la app sino el contenido de una petición.

### D-07: Guardia de doble pulsación, diálogo de copiar y portapapeles

- **Elegido:**
  - **Guardia (H-86).** `ExternalActionsHandler` (presentación, interno) lo comparten `AboutViewModel` y `LegalDocumentViewModel`. Tras un `Opened`, ignora otra acción externa durante `EXTERNAL_LAUNCH_GUARD_MILLIS` (2 s), una ventana fija probada con tiempo virtual. Basta: en cuanto la otra app empieza a abrirse, el sistema pausa Maki Simi y nadie puede tocarla, así que la segunda pulsación que importa es la de los primeros instantes. `NotOpened` y `Unavailable` no la ponen.
  - **Diálogo.** Un `Unavailable` abre `MakiConfirmDialog` con el título según `MissingApp`, la dirección o el enlace como texto, «Copiar» y «Cerrar».
  - **Copiar.** «Copiar» emite `CopyToClipboard` con el tipo que da `MissingApp.copyKind()`: el correo (`Mail`) y la dirección publicada de la política (`Browser`) son una dirección; el enlace de la ficha (`StoreAndBrowser`), un enlace (H-32, A-16). La Route copia con `LocalClipboard.setClipEntry` desde su `rememberCoroutineScope`. Con `SDK_INT <= 32` enseña después «Dirección copiada» o «Enlace copiado» en el `MakiSnackbarHost` de la pantalla. Desde Android 13 confirma el sistema.
- **Descartado:** quitar la guardia en el siguiente `ON_RESUME`, con un tope de 2 s (versión 2): el ViewModel no podía saber si hubo pausa, así que en la práctica era la misma ventana fija con `ScreenResumed` en dos contratos, dos `LifecycleEventEffect` y dos pruebas más; solo cambiaba algo si el usuario volvía antes de 2 s (H-86); un `onScreenPaused()` que cancele el temporizador: otro intent para un caso que A-14 no pide; un estado «abriendo» en la interfaz (no hay nada que enseñar); copiar desde el ViewModel con un puerto de portapapeles (otro puerto para una línea de Compose); `LocalClipboardManager`, obsoleto en la BOM del proyecto (se comprueba en la tarea, §8); una guardia global en `:app` (dos pantallas, una sola acción a la vez de todos modos); llamar «enlace» a la dirección publicada de la política, que A-16 llama dirección.
- **Motivo:** los casos límite de A-14 y A-16, y RF-016, RF-017 y RF-021.

### D-08: Valores por entorno desde propiedades de Gradle, con una guardia solo para el empaquetado de tienda (A-02)

- **Elegido:**
  - **Origen.** `AndroidApplicationConventionPlugin` lee `makisimi.<entorno>.privacyPolicyUrl` y `makisimi.<entorno>.contactEmail` con `providers.gradleProperty`, que es compatible con la caché de configuración. Si faltan, usa los marcadores. Los escribe como `buildConfigField` de cada flavor de entorno, escapados.
  - **Hasta la feature.** `appModule` construye `PublisherConfig` desde `BuildConfig`, como `RemoteConfigPolicy`.
  - **Guardia.** `verifyProdStoreConfig` es una `VerifyStoreConfigTask` con los dos valores de prod como `@Input`. Solo dependen de ella `packageMockProdReleaseBundle` y `packageUnityProdReleaseBundle`, las tareas que escriben el AAB, enganchadas con `tasks.named { … }` desde `onVariants` de las variantes prod release. `sign…Bundle` y `bundle…ProdRelease` dependen de ellas, así que lanzar cualquiera de las tres pasa por la comprobación (H-64). Compilar, probar, `lint`, `detekt`, `makisimiVariants` y `assemble*ProdRelease` siguen funcionando con los marcadores, y también `./gradlew test` y la suite TestKit, que exige el «Antes de terminar».
  - **Pruebas (H-91).** Cinco casos en `FlavorsBuildTest`, sobre su mismo proyecto TestKit, para no alargar la suite de unos 3 minutos (H-48): la línea de `makisimiVariants`, adaptada y ejecutada con las propiedades de prod, que muestra los marcadores en dev y qa y los valores en prod; la comprobación con los marcadores, que falla nombrando las dos propiedades; la comprobación con valores reales, que pasa; un `--dry-run` de `packageMockProdReleaseBundle`, en el que aparece, y que basta para la firma y `bundleMockProdRelease`, que dependen de ella; y un `--dry-run` de `assembleMockProdRelease` y `packageMockDevReleaseBundle`, en el que no aparece. Si una versión de AGP cambia el nombre de la tarea de empaquetado, la prueba falla. La caché de configuración no tiene caso propio: que Gradle vuelva a ejecutar una tarea cuando cambia un `@Input` leído con `providers.gradleProperty` es contrato de Gradle, no del proyecto.
  - **Valores reales.** Van en el `gradle.properties` del repositorio cuando David los dé, porque son públicos (la ficha de la tienda muestra los dos); `-P` los sustituye en una prueba.
- **Descartado:**
  - una guardia al configurar por el nombre de la tarea, como la de Unity: no ve `build` ni `bundle` sin variante y no se puede probar sin ejecutar Gradle;
  - engancharla a `pre<Variante>Build`: haría fallar `./gradlew test`, que compila las variantes de prod;
  - engancharla solo a `bundle<Variante>`, como en la versión 1: `package…Bundle` o `sign…Bundle` lanzadas a mano escribirían el AAB sin comprobarlo (H-64);
  - transformar el artefacto final con `toTransform(SingleArtifact.BUNDLE)`: se encadena detrás del productor final del AAB, así que lanzar a mano la tarea que lo produce no pasaría por ella, y cambia la ruta del AAB que se sube;
  - incluir los `assemble` de prod: la tienda solo admite el AAB (constitución §3, Publicación) y `unityDevRelease` se mide en APK;
  - leer los valores de Remote Config: no cambian sin publicar y P9 los pone en `BuildConfig`;
  - escribir los valores en Kotlin o en recursos de `:app` (P9);
  - un archivo de propiedades aparte: `gradle.properties` ya existe y es lo que lee `-P`;
  - un proyecto TestKit propio para la guardia (H-48);
  - las dos ejecuciones con `--configuration-cache` y un `--dry-run` por cada una de las tres tareas de prod (versión 2): probaban a Gradle y repetían lo que demuestra la dependencia de `package…Bundle` (H-91).
- **Motivo:** A-02 y RNF-005, P7 (la configuración de compilación vive en `build-logic`) y P9.

### D-09: El tema elegido manda en las barras; la app no fija el modo noche del sistema (revisa 001 y 004 D-06; A-12, A-19)

- **Elegido:**
  - **Barras.** `MainActivity` observa el tema efectivo de `LaunchUiState`, el mismo que aplica `LaunchRoute`, y en cada cambio vuelve a llamar a `enableEdgeToEdge` (`SystemBars.update`) con `SystemBarStyle.auto` y un `detectDarkMode` que devuelve ese tema. `enableEdgeToEdge` deja, solo en su primera llamada, un oyente que reaplica sus estilos en cada cambio de configuración; por eso `SystemBars.install` hace esa primera llamada con un `detectDarkMode` que lee el tema guardado en `SystemBars` (el modo del teléfono mientras no se conoce), y girar, cambiar la letra o el modo noche no devuelve las barras al modo del teléfono (corregido el 2026-10-23 al comprobar la T108 en el moto g84). La barra de navegación de tres botones lleva los scrims de AndroidX, copiados en `colors.xml` porque en la librería no son públicos; `docs/diseno.md` los documenta como excepción (H-46). Desde la API 26, `EdgeToEdge` fija también la apariencia de la barra de navegación, así que con «Claro» sus iconos salen oscuros también en `maki_x86_64_api26` (H-105).
  - **El primer fotograma (H-61).** `LaunchUiState.preference` es nula hasta la primera lectura de DataStore, y `holdsSplash` (004 D-06) espera también a ella, así que el contenido no se compone con el «Sistema» por defecto para cambiar después: con «Oscuro» guardado, la primera pantalla ya sale oscura en todas las versiones.
  - **Sin modo noche de la app (H-94, A-19).** La app no llama a `UiModeManager.setApplicationNightMode`. El color del splash (`splash_background`) y su logo no tienen variante nocturna, y `Theme.MakiSimi` hereda de `Theme.Material.Light`, que no es DayNight; el único recurso nocturno, `window_background`, queda tapado por el splash hasta que la primera pantalla está compuesta. Fijar el modo solo habría cambiado, desde Android 12, los iconos de las barras mientras dura el splash, que A-12 ya aceptaba que siguieran al teléfono en Android 8 a 11. A cambio llevaba un cambio de configuración (`uiMode`) al reproductor de Unity con cada cambio de tema, y también en la primera lectura si el modo guardado por el sistema no coincidía con la preferencia, y obligaba a las pruebas a restaurar un estado del sistema. Decidido por delegación de David, con su aprobación del 2026-10-24 (A-19).
  - **«Sistema».** `isSystemInDarkTheme()` lee el modo que informa el teléfono, que la app nunca fuerza: en Android 8 y 9 de serie es claro, y con una capa de fabricante que informe oscuro, oscuro (A-19, H-106). El código no cambia.
  - **Arreglo de paso.** Hoy `enableEdgeToEdge()` se llama una sola vez y sus barras no siguen el modo del teléfono cuando cambia con la app abierta (la Activity no se recrea). Esto lo corrige.
- **Descartado:**
  - fijar el modo noche de la app desde Android 12 con `setApplicationNightMode`, con su función pura `nightModeFor` y `SystemBarsThemeTest` (versión 2): sin efecto visible fuera de las barras del splash y con el riesgo del motor real. Con él salen el plan B y el B2 de §8, la comprobación con `unityDevDebug` que abría [B4] (H-69) y `cmd uimode` en las pruebas (D-20);
  - decidirlo al empezar [B4] con dos grabaciones del arranque, como proponía H-94: el resultado ya se lee en los recursos, y lo único que podía cambiar, las barras del splash, A-12 ya lo aceptaba en Android 8 a 11;
  - variantes nocturnas del splash para que siga la elección: cambian la identidad del arranque que aprobó la 012 y necesitarían igualmente el modo noche de la app; la spec no lo pide (A-19);
  - forzar claro por debajo de la API 29 para que «Sistema» sea claro también con una capa de fabricante: iría contra lo que el usuario eligió en su teléfono (H-106, segunda opción);
  - `AppCompatDelegate.setDefaultNightMode`: AppCompat no está en el stack;
  - `WindowInsetsControllerCompat.isAppearanceLight*Bars` a mano sin volver a llamar a `enableEdgeToEdge`: las dos fuentes se pisarían en las API sin contraste forzado;
  - un callback nuevo en `LaunchRoute` (cambia la firma de la 001 para algo que `MainActivity` ya ve);
  - un tema de ventana `DayNight` propio: no sigue una preferencia de la app sin AppCompat;
  - recrear la Activity: rompe el reproductor de Unity (001 RF-005).
- **Motivo:** RF-001 «en toda la app, también en los iconos de las barras» y «desde la primera pantalla», A-12 y A-19.

### D-10: La pantalla enseña lo guardado y las dos escrituras devuelven su resultado (A-08; revisa 004 D-18)

- **Elegido:** el estado de `SettingsViewModel` sale solo de los flujos de las preferencias, sin valores optimistas. Hasta la primera lectura su contenido es `SettingsPreferencesUi.Loading`: la Screen no marca ningún tema ni compone el interruptor, y el ViewModel ignora sus intents (H-44).
  - **Escrituras con resultado (H-83).** `setTheme` y `setAnalyticsConsent` devuelven `AppResult<Unit, PreferenceWriteFailure>`, con `PreferenceWriteFailure.Storage`, como `CatalogWriteFailure` en el catálogo. Siguen sin lanzar, y el adaptador sigue registrando la `IOException` como en 004 D-18. `SelectThemeUseCase` y `SetAnalyticsSharingUseCase` conservan `first()` solo para dar `Unchanged`, escriben y convierten el resultado en `Saved` o `Failed`. Con RF-013 y RF-014, que una escritura falle es un caso especificado, con su aviso, y P6 pide que sea un valor. Hoy solo el adaptador, el puerto y el fake usan esas dos escrituras, así que pasar de `Unit` a un resultado no cambia a ningún otro llamador. Las demás escrituras siguen devolviendo `Unit`: para ellas vale lo que dijo 004 D-18, porque nadie haría otra cosa que registrar. Se hace en [B1] de la 005, sobre lo que dejó la 004 (puerto, adaptador y fake), y se anota como «Revisada por la 005» bajo 004 D-18.
  - **Orden.** El ViewModel ordena sus escrituras con un `Mutex`, y con `Failed` emite `SaveFailed`. El interruptor manda `AnalyticsSharingToggled`, y el ViewModel calcula el valor pedido dentro del `Mutex` como el contrario de lo guardado: dos toques seguidos, antes de que DataStore emita, activan y desactivan, que es lo que quería el usuario (H-59). La recogida de analítica sigue a `ApplyAnalyticsConsentUseCase`, que lee lo guardado, así que nunca sigue a la pantalla.
- **Descartado:**
  - comprobar la escritura volviendo a leer con `first()` (versión 2): dependía de que DataStore leyera lo que acababa de escribir, tenía su propia carrera con otro escritor y obligaba al fake a imitar «no cambia nada» (H-83);
  - cambiar a `AppResult` las cinco escrituras de la 004: ningún llamador de las otras tres haría otra cosa que registrar, y tocaría más código de otra funcionalidad sin necesidad;
  - un estado optimista que se deshace al fallar: un fotograma enseñaría «desactivado» con la recogida aún encendida (P8);
  - avisar solo del consentimiento: con el tema, la opción vuelve sola y sin aviso parecería que el toque no hizo nada;
  - ignorar toques mientras se escribe: el segundo se perdería;
  - mandar desde la pantalla el valor absoluto del interruptor (`AnalyticsSharingChanged(enabled)`): los dos toques se calcularían sobre el mismo valor sin actualizar y el segundo daría `Unchanged` (H-59);
  - `loaded = false` con un tema y un interruptor por defecto, como en la versión 1: un estado imposible que la Screen tendría que recordar no pintar (P4);
  - volver a suscribirse a DataStore tras una `IOException` de lectura: se acepta lo que pasa hoy, con su motivo en §8 (H-60).
- **Motivo:** RF-013, RF-014, P4, P6 y P8.

> **Revisada por la 006 (D-15, 2026-10-23):** `SettingsPreferencesUi.Loading` dura también hasta la primera comprobación de la voz, y `Loaded.voiceAutoTranslate` es nulo cuando no se ofrece, así que «Voz» entra una sola vez, con las demás opciones.

### D-11: Analítica: el tema con `setting_changed`; el consentimiento no registra ningún evento de la app (A-09, A-10; revisa 001)

- **Elegido:** `SettingChange.Theme(ThemePreference)` en la jerarquía de la 004. El mapper fija `setting = theme` y `setting_value` a `system`, `light` o `dark`, la preferencia elegida y no el tema efectivo de `app_opened`. Solo lo registra `SelectThemeUseCase` cuando lo guardado cambió de verdad. Como en la 004, el evento sale siempre por el puerto y la recogida la apaga el consentimiento (001 RF-021).
  - **El consentimiento.** `SetAnalyticsSharingUseCase` no recibe el `AnalyticsTracker`, y `SettingsViewModel` no registra nada al conmutar; `SettingsViewModelTest` lo comprueba con un `FakeAnalyticsTracker` conectado a través de `SelectThemeUseCase` (H-29).
  - **La apertura (H-38).** `LaunchViewModel` registra `app_opened` solo si el primer valor de `applyAnalyticsConsent()`, la lectura del consentimiento al arrancar, deja la analítica activa. Es lo que dice 001 RF-020 («CUANDO la app arranca con la analítica activa»); hoy el código va más allá y la registra en cuanto la analítica queda activa, también a mitad de sesión. Ese caso no podía darse antes de la 005, porque nada cambiaba el consentimiento con la app abierta, así que la corrección no cambia nada de lo ya certificado. Se anota en el plan de la 001.
  - **Lo que no es de la app.** Al encender la recogida, el SDK envía por su cuenta sus eventos automáticos de sesión (`first_open` la primera vez, `session_start`, `user_engagement`), y la 004 fija la propiedad `avatar_id` (004 A-20). No son eventos de la app: A-10 los nombra, la política los cuenta (§3) y el paso de DebugView de la certificación los espera.
  - **Acciones externas.** Ninguna acción externa ni la lectura de documentos se registra (P8, §7 de la spec). Es una garantía de estructura: ni `OpenExternalUseCase` ni los ViewModels de «Acerca de» y del documento reciben el `AnalyticsTracker`.
- **Descartado:**
  - un evento `theme_changed` propio (la 004 dejó preparado el evento común);
  - registrar el tema efectivo (con «Sistema» cambiaría solo, sin acción del usuario);
  - mantener la apertura a mitad de sesión y aceptarla en A-10, como hacía la versión 1: en la práctica es un evento «consentimiento concedido ahora», justo lo que pedía evitar el RF-010 original, y el paso de DebugView de la certificación no podía pasar;
  - un evento del consentimiento;
  - presentar como pruebas comprobaciones que no pueden fallar, porque el rastreador falso no está conectado a la pieza que se prueba (H-29).
- **Motivo:** RF-010, RF-012, 001 RF-020 y P8.

### D-12: La versión del catálogo es la guardada, con un caso de uso propio y un estado de carga (A-11)

- **Elegido:** `ObserveStoredCatalogVersionUseCase` da `SignCatalogRepository.version`, que es la versión de Room, la que ven las listas del catálogo. Con el motor caído o sin arrancar vale la del catálogo empaquetado, porque `CatalogSyncStarter` lo siembra al arrancar. Una sincronización llega sola por el mismo flujo.
  - **Antes de la primera lectura (H-71, H-85).** Room emite de forma asíncrona, así que el estado empieza en `CatalogVersionUi.Loading`, que no pinta la línea del catálogo ni en la tarjeta ni en «Acerca de». Solo un nulo emitido por el puerto (siembra en curso o fallida, lectura que falla) pasa a `Unavailable`. La versión de la app no espera a nada: `SettingsViewModel` y `AboutViewModel` reciben `AppInfo` como valor, como `LaunchViewModel`, y la ponen en el primer estado, así que nunca se lee «Maki Simi  (0)».
- **Descartado:** `SignAvatarState.catalogVersion`, que con el simulado diría «mock» y no es lo que ven las listas; leer `assets/catalog.json` como respaldo, que afirmaría una versión que no está en uso; importar `ObserveCatalogVersionUseCase` de la 003 (P2); `ObserveVersionsUseCase`, que combinaba `AppInfo` con el catálogo (versión 2): un valor fijo metido en un flujo, y por eso un primer estado con la versión vacía y «no disponible», el mismo estado imposible que H-44 quitó en las preferencias; `versions: AppVersionsUi?` nulo hasta la primera emisión: también ocultaría la versión de la app, que ya se conoce.
- **Motivo:** RF-004, RF-015 («SI aún no hay catálogo guardado o no se puede leer»), el escenario «dbc15dc9» con los dos motores y P4 (sin estados imposibles).

### D-13: Licencias escritas a mano, con su comprobación, los textos completos y una revisión de las transitivas (A-03, A-13, A-21)

- **Elegido:** la lista de §3 en `ThirdPartyNotices.kt`, con los textos en recursos y los de Apache 2.0, la OFL 1.1 y, por A-22, la BSD-3-Clause de Protocol Buffers y la MIT de Checker Framework completos, en bloques con el formato de D-04. La OFL lleva el aviso de Nunito de `core/designsystem/NUNITO-OFL.txt`. Los prefijos de coordenadas van en un `internal val` aparte, fuera de `ThirdPartyComponent` y del estado de la pantalla (H-92). `tools/check_licenses.py` sigue el patrón de `check_remote_config.py`: lee esos prefijos del archivo Kotlin con una expresión regular y los compara con el catálogo de versiones; además comprueba el formato de los dos recursos legales, la fecha legible y la copia de la OFL de las pruebas (D-04). Entra en las auditorías de `AGENTS.md`. La tarea que escribe la lista revisa una vez las dependencias transitivas de las dos variantes de tienda con el procedimiento de §3: la licencia del POM, `NOTICE` y `LICENSE` del `META-INF` de cada artefacto, una entrada propia para lo que no cubre una entrada del mismo autor y licencia, y una parada ante una licencia no prevista (A-21, H-72, H-97).
- **Descartado:** una librería o un plugin de Gradle que genere las licencias (A-03; fuera del stack); comprobar dentro de una prueba JVM leyendo `gradle/libs.versions.toml` desde el directorio del módulo (dependería de rutas relativas al ejecutar Gradle); listar también las dependencias transitivas una a una (cientos de entradas; se agrupan por autor y licencia); que `check_licenses.py` mire también las transitivas (tendría que ejecutar Gradle desde un script de auditoría; la revisión se repite cuando una funcionalidad añade una dependencia, A-13); buscar los avisos `NOTICE` en el POM, como decía la versión 2 (no van ahí, H-97); una comprobación aparte para el formato de los recursos (dos scripts para el mismo contenido legal); los prefijos como `covers: List<String>` dentro de `ThirdPartyComponent` (versión 2): un dato que solo usa una comprobación de compilación, metido en el estado de la pantalla y como `List` en una clase `@Immutable` (H-92).
- **Motivo:** RF-008, RNF-004, A-21 y las obligaciones de Apache 2.0 (su §4, los avisos `NOTICE`) y de la OFL (distribuir su licencia con la fuente).

### D-14: El sistema de diseño gana la barra superior, un encabezado y la tarjeta pulsable, y amplía la fila y los chips

- **Elegido:**
  - **Barra y acción de la fila (H-70, H-88, H-93).** El [B3] de la 005 crea `MakiTopBar` en `:core:designsystem` (Atrás con su nombre y el título como encabezado) y da a `MakiNavigationRow` un `onClickLabel` opcional, último y con `null` por defecto, así que ninguna llamada de la 004 cambia. Los dos llevan su caso en `MakiComponentsTest` («laBarraSuperiorTieneAtrasConNombreYElTituloEsEncabezado», «laFilaDeNavegacionAnunciaSuAccion») y su entrada en `docs/diseno.md`. La 005 los usa en la barra de las tres subpantallas y en las filas que abren otra app («toca dos veces para abrir la tienda»), incluida «Ver la versión publicada» (H-24). No se pide nada a la 004 ni se toca `:feature:avatar`: la barra de la pantalla Avatar, que la 004 compone dentro de su feature (T58), sigue como está. `MakiTopBar` copia su aspecto, y `docs/diseno.md` anota como pendiente pasar esa pantalla a `MakiTopBar`, un cambio ligero de un archivo de `:feature:avatar`, sin cambio de comportamiento, fuera de la 005.
  - **Nuevo.** `MakiSectionHeader`, el encabezado en mayúsculas del boceto, con `heading()`.
  - **Ampliados.** `MakiCard` gana `onClick` y `onClickLabel`, y la tarjeta «Acerca de» es un botón de un solo nodo. `MakiChoiceChips` pasa a `FlowRow` con `selectableGroup`, sin parámetro nuevo (H-89): al 200 % las opciones bajan de línea en vez de quedar ocultas tras un desplazamiento, en el tema de la 005 y también en el encuadre y los modos de la pantalla Avatar, que tenían el mismo problema. El [B3] adapta los casos de la 004 en `MakiComponentsTest` y, si alguno dependía de la fila desplazable, en `FontScaleTest`. Se anota bajo 004 D-10.
  - **Sin cambios.** No hay iconos nuevos: `back`, `chevronRight` e `info` ya existen. `MakiButton` no cambia: el único botón de la 005 que abre otra app pasa a ser una fila. Todos se prueban en `MakiComponentsTest` y se documentan en `docs/diseno.md`, con las esquinas de las cuatro tarjetas.
- **Descartado:**
  - pedir a la 004 `MakiTopBar` y `onClickLabel` (versión 2, H-45) o solo `MakiTopBar` (H-88): la petición no llegó a ningún artefacto de la 004, cuyas tareas se escriben aparte y ya crean la fila sin `onClickLabel` (T48) y la barra dentro de su feature (T58); esta revisión no edita la 004, y su momento se perdería si sus tareas se aprueban antes;
  - la rama condicional de la versión 2 («si la 004 ya construyó su barra, la 005 la extrae»): dos diseños según el momento, y una reescritura de `:feature:avatar` sin tareas ni pruebas;
  - barras y encabezados propios en cada feature para las pantallas nuevas (más copias del mismo estilo);
  - `wrap: Boolean` en `MakiChoiceChips` (versión 2): un booleano que alterna dos disposiciones, cuando el otro usuario del componente tiene el mismo problema (H-89);
  - `onClickLabel` en `MakiButton` para «Ver la versión publicada»: un cambio más del sistema de diseño para un solo uso, cuando la fila ya lo trae (H-24, primera opción);
  - `MakiOptionRow` para el tema (el boceto usa chips en píldora);
  - iconos de correo, estrella, compartir o enlace externo (la spec no los pide, y el nombre accesible ya dice que la acción abre otra app; «Cómo añadir un icono» exige que la spec lo pida);
  - `Card(onClick)` de Material en la pantalla (P5).
- **Motivo:** P5, RNF-001 y la reutilización por la 006, la 009 y la 010.

### D-15: `StoreLink` se muda a `:core:model` con la cadena de la ficha; la corrección de `openStore` es de la 001 (revisa 001 D-23)

- **Elegido:** el mismo objeto, en `com.makisimi.core.model.app`, con la misma `uri` y dos funciones nuevas: `candidates(applicationId)`, la tienda (`market://`) y después la ficha web, y `web(applicationId)`. `OpenExternalUseCase(Rate)` prueba `candidates` en orden y «Compartir» usa `web`, así que la cadena tienda→web está escrita una sola vez. `LaunchRoute` y `MainActivity` importan el objeto de su sitio nuevo, y `StoreLinkTest` se muda con él y gana el caso de `candidates`.
  - **Fuera de la 005 (H-34, H-47, H-87).** Hoy `MainActivity.openStore` registra como error la falta de tienda, que es un caso esperado. Y si la tienda que se vio al crear la Activity ya no abre y tampoco hay navegador, su segundo `startActivity` lanza sin capturar y cierra la pantalla de actualización obligatoria, contra P6. No es del propósito de la 005: se corrige contra la spec de la 001, que ya especifica el caso (sin tienda, la ficha en el navegador), como corrección de un error de comportamiento ya especificado (`sdd-workflow`, «Cuánta ceremonia»), en su propio commit `fix(app)` que cita 001 D-23, después del [B1] de la 005, que deja el lanzador. Queda anotado bajo 001 D-23 con este diseño: `openStore` prueba `StoreLink.candidates` con el lanzador hasta el primer `Opened`, sin registrar `NoApp`; salen `isMarketAvailable`, el `<queries>` de `market` (P8, manifiesto mínimo), el parámetro `marketAvailable` de `LaunchRoute` y, con ellos, `StoreLink.uri`.
- **Descartado:**
  - repetir los dos prefijos en el dominio de la 005 (dos sitios para la misma URL);
  - que `:app` arme el enlace y se lo pase a la feature (el texto compartido necesita el enlace web en el dominio para probarlo);
  - `StoreOpener` y el arreglo de `openStore` dentro de las tareas de la 005 (versión 2): una segunda cadena tienda→web junto a `isMarketAvailable`, y una corrección de la 001 fuera del propósito de la 005 (H-87);
  - dejar `openStore` como estaba sin anotarlo, como decía la versión 1.
- **Motivo:** RF-007, RF-011, RF-018 y RF-021 con una sola cadena, P2 (el dominio de la 005 no puede importar `:feature:launch:presentation`) y el alcance de la 005.

### D-16: El modelo del teléfono sale de `Build.MANUFACTURER` y `Build.MODEL`

- **Elegido:** `DeviceModel(manufacturer, model)` en `:core:model`, construido en `appModule`. Su `label` es pura: si el modelo empieza por el fabricante, no lo repite, y no cambia mayúsculas. En el moto g84 da «motorola moto g84 5G».
- **Descartado:** `Settings.Global.DEVICE_NAME`, porque es el nombre que pone el usuario (un dato personal); `ANDROID_ID` o el número de serie, que son identificadores (RNF-002); poner en mayúscula la primera letra del fabricante, que es una regla sin fuente; leer `Build` en el dominio (P1).
- **Motivo:** RF-006, RNF-002 y A-16.

### D-17: Los avisos de las pantallas van en su propio `MakiSnackbarHost`

- **Elegido:** Ajustes, «Acerca de» y el documento componen su `MakiSnackbarHost` abajo, en el `Box` de la pantalla, con `padding(bottom = sectionBottomPadding())`. Ninguna de estas pantallas publica un `AvatarSlot`, así que no hace falta un `Popup`: no hay superficie de Unity encima. `SettingsTest` comprueba con la app entera que el aviso de escritura fallida se lee encima de la píldora (H-23).
- **Descartado:** `AppNotices` de la 004, que es para avisos que nacen fuera de una pantalla y tendría que conocer los avisos de la feature (P2: lo publica `:app`); un `Popup` como el del catálogo, innecesario sin avatar encima.
- **Motivo:** RF-013, RF-014 y el aviso de copia, con el patrón más sencillo.

### D-18: Sitio para la 006, la 009 y la 010 sin construir nada

- **Elegido:** `AppSettingsScreen` compone las tarjetas en el orden de A-04, con un KDoc que marca el sitio de «Voz», entre «Avatar» y «Privacidad». La 006 añade sus casos de uso como campos de `SettingsUseCases` y su opción en `SettingsPreferencesUi.Loaded`, sin cambiar el constructor del ViewModel ni el módulo de presentación (D-01). `docs/arquitectura.md` explica cómo una funcionalidad añade un apartado (§3, relación con la 006). La 005 no lee `AppConfigRepository` ni crea preferencias nuevas.
- **Descartado:** un registro de apartados enchufables (una abstracción sin un segundo uso hoy); crear ya la preferencia de la 006 o la lectura de `feature_voice_input` y `feature_practice` (fuera de alcance, §7 de la spec).
- **Motivo:** el alcance de la 005, sin cerrar el paso a las siguientes.

> **Revisada por la 006 (D-15, 2026-10-23):** la tarjeta «Voz» entra en su sitio, entre «Avatar» y «Privacidad», con «Traducir al terminar de dictar» y las reglas de guardado de D-10.

> **Revisada por la 010 (D-06, 2026-10-24):** la 010 no añade tarjeta a Ajustes: su entrada es la fila «Ver introducción», primera de «Más» en «Acerca de» (`AboutUiIntent.IntroductionClicked` → `AboutUiEffect.OpenIntroduction` → `navigateInSettings(IntroductionRoute)` en `:app`), con la enmienda de A-04 en el commit del código.

### D-19: La política cuenta lo que se envía de verdad y solo promete lo que se puede cumplir (A-07, A-15)

- **Elegido:**
  - **Lo que envía Firebase por su cuenta (H-36).** Los apartados 6 y 7 de §3 y la explicación de A-15 nombran, además de los eventos de la app, los eventos automáticos de Analytics, los datos del teléfono y de la app y la región aproximada. Nombran también lo que llevan los informes de fallos: el estado del teléfono, la parte de la app y la operación que fallaron, y los últimos eventos como contexto cuando las estadísticas están activas. La tarea que escribe el texto lo contrasta con las páginas de Firebase sobre la sección de seguridad de los datos de Play y sobre privacidad, y cita las dos en el commit.
  - **Sin pantallas.** El manifiesto apaga el registro automático de pantallas (`google_analytics_automatic_screen_reporting_enabled=false`). Con una sola Activity, `screen_view` solo diría «MainActivity»: no aporta nada y así la política puede decir que no se registran pantallas. Entra en [B1] con `audit_security.py` y se anota en el plan de la 001.
  - **Plazos (H-37, H-53).** Analytics conserva los datos de eventos 2 meses, el plazo más corto que ofrece. David lo fija en la consola al publicar, y `docs/firebase.md` lo pone en la lista de publicación. Crashlytics los conserva 90 días, el plazo fijo que da Firebase, que la tarea comprueba en su página de privacidad. El texto no lleva ningún dato pendiente.
  - **Sin borrado a petición (H-37).** Los datos no llevan nada que el equipo pueda asociar a una persona: la app no muestra el identificador, el correo de contacto no puede llevarlo (RNF-002) y desactivar lo cambia. La política no promete consultar ni borrar lo enviado, dice cómo dejar de enviar y cuándo se borra solo, y deja el correo para preguntas. El formulario de seguridad de los datos de Play no ofrece la solicitud de borrado.
  - **Edad (H-36, H-99).** «Maki Simi no está dirigida a menores de 13 años.» Decidido por delegación de David, con su aprobación del 2026-10-24: con la analítica de Firebase tal como está, dirigirla a menores pediría cumplir la política de Familias de Play, que es otra decisión. La declaración del público objetivo en Play debe coincidir. **Para la revisión de David:** la app está pensada para el Perú, y el reglamento de la Ley 29733 de protección de datos personales pide, salvo lectura errónea, el consentimiento de los padres por debajo de los 14 años; aquí el tratamiento principal es justo el consentimiento de analítica que se da en Ajustes. Opciones: (a) «menores de 14 años», que cumple a la vez con Play (13) y con la norma peruana (14), con la declaración de Play ajustada a esa edad; (b) mantener 13, con el motivo escrito en la política. Hasta su revisión queda 13; si elige (a), cambian A-15, el apartado 14 y la declaración de Play, y si la versión ya está publicada, con una fecha nueva (A-20). **Decidido por David Bernardo el 2026-10-24:** la opción (a), 14 años (spec A-24); la versión del 2026-10-24 no estaba publicada, así que la fecha no cambia.
  - **Lo que la política no promete antes de tiempo (H-98).** No menciona el historial ni los favoritos, que son de la 008 (fase 2): la 008 los añade con su fecha. La 007 añade que ML Kit envía a Google métricas de uso y de rendimiento de sus funciones, en el apartado 5 y en el formulario. La lista de publicación de `docs/firebase.md` gana el paso «la política describe exactamente las funciones de este bundle», así que un bundle que saliera antes de la 006 o la 007 ajusta la versión antes de publicarla.
  - **Lo que envían la 007 a la 009 (2026-10-24, decidido por David Bernardo, spec A-25).** La explicación de A-15 enumera también las fotos reconocidas, las frases repetidas desde el historial, los favoritos y las respuestas de la práctica, y el apartado 6 de la política detalla cada uno sin su contenido (008 A-15, 009 A-15).
  - **Formulario de Play.** Se rellena a partir de este texto, con la página de Firebase como fuente, y `docs/firebase.md` lo dice.
- **Descartado:**
  - prometer el borrado por correo, como decían la versión 1 y A-07: sin el identificador, el equipo no puede cumplirlo, y prometerlo en la política y en el formulario de Play sería una declaración engañosa;
  - dejar el plazo de conservación a «David lo confirma al publicar»: deja un dato legal pendiente en un texto que se empaqueta;
  - una marca de texto pendiente vigilada por la guardia de prod (H-53, primera opción): con los plazos fijados y los créditos de A-17 ya escritos no queda nada pendiente que vigilar, y el script de exportación ya falla ante cualquier marca entre llaves sin sustituir (D-04);
  - contar las pantallas en la política en vez de apagarlas: un dato sin uso para nadie;
  - no decir nada de la edad: Play lo pregunta y cambia lo que puede hacer la analítica.
- **Motivo:** RNF-003, A-01, la política de Datos de usuario de Google Play (lo declarado debe ser completo y cierto) y P8.

### D-20: Las instrumentadas sustituyen piezas del grafo conservando la original y dejan el teléfono como estaba

- **Elegido:** `SettingsTestSupport` da a las instrumentadas de la 005 cuatro cosas.
  - **`launchApp(overrides)`.** Antes de lanzar la Activity guarda la instancia original de cada puerto que sustituye (`ExternalAppLauncher`, `SignCatalogRepository`, `UserPreferencesRepository`) y carga los fakes con `loadKoinModules`. En `@After` vuelve a declarar cada puerto apuntando a esa misma instancia, sin crear otro DataStore ni otra base de datos. Las pruebas que lo usan lanzan la Activity en cada caso, con `createEmptyComposeRule` y `ActivityScenario`, como `CatalogEngineStatesTest` (H-23, H-27, H-48).
  - **Qué se puede sustituir (H-104).** Todas las clases comparten un proceso y un contexto de Koin, así que un `single` que se creara por primera vez durante una sustitución se quedaría con el fake para siempre. Por eso solo se sustituyen puertos cuyos dependientes son `factory`, `viewModel` o `single` creados al arrancar, que ya tienen el original: `OpenExternalUseCase` es `factory`; los casos de uso del catálogo, `factory`, y `CatalogSyncStarter`, creado al arrancar; los de las preferencias, `factory`, y los arrancadores de la 004, creados al arrancar. `KoinGraphTest` lo comprueba: «ningún single creado bajo demanda recibe un puerto que las instrumentadas sustituyen», leyendo con reflexión de Java los parámetros del constructor del tipo de cada `single` que no se crea al arrancar.
  - **`resetSettings()`.** En `@Before` y en `@After` deja el tema en Sistema, el consentimiento en desconocido y el modo noche de la app en `AUTO`, porque las pruebas que simulan el teléfono lo escriben. La app ya no lo escribe (D-09), así que no hay dos escritores ni hace falta `cmd uimode` (H-51, H-94).
  - **Lanzar después de reiniciar (H-104).** Las clases nuevas lanzan la Activity con `launchApp` después de `resetSettings()`: `SettingsTest`, `SettingsNavigationTest`, `LicensesTest`, `AboutTest`, `LegalDocumentTest` y `SystemThemeTest`. Las existentes que se tocan y siguen con `createAndroidComposeRule` (`MainActivityMockTest`, `IdentityShadowsTest`, `FontScaleTest`, `ThemeIdentityTest` y `UiModeTest`) llaman a `resetSettings()` en `@Before` y esperan a que el repositorio dé «Sistema» y a que Compose quede ocioso antes de empezar, así que una ejecución cortada no les deja el tema ni el consentimiento de otra clase.
  - **El teléfono en claro o en oscuro.** Las pruebas que lo necesitan lo simulan con `setApplicationNightMode(MODE_NIGHT_NO)` o `YES`, como ya hacen `UiModeTest` y `ThemeIdentityTest`, desde la API 31, y `resetSettings()` lo devuelve a `AUTO`. No cambian el modo real del teléfono de David. En `maki_x86_64_api26` el sistema no tiene modo oscuro y es claro. En cualquier otro dispositivo por debajo de la API 31 se saltan con `assumeTrue` y su motivo; nunca en silencio.
  - **Portapapeles (H-78, H-102).** Solo `AboutTest` y `LegalDocumentTest` copian, y lo hacen con `ClipboardGuard`. Desde Android 10 solo la app con el foco lee el portapapeles, así que la guarda lo lee después de lanzar la Activity y de esperar a que su ventana tenga el foco, en el hilo principal. En `@After`, antes de cerrar la Activity, lo restaura; si estaba vacío, lo vacía (`clearPrimaryClip` desde la API 28, un clip vacío por debajo). Desde Android 12 cada lectura muestra el aviso del sistema de que la app ha leído el portapapeles; se acepta, y `docs/arquitectura.md` lo dice.
  - **Analítica.** Con `google-services.json` en el clon, las instrumentadas que conceden el consentimiento envían eventos al proyecto de dev mientras dura la prueba. `@After` lo deja en desconocido (H-57).
- **Descartado:**
  - volver a cargar `datastoreModule` o `databaseModule` en `@After`: crearía un segundo DataStore para el mismo archivo (la librería lo prohíbe) o una segunda base de datos;
  - simular el teléfono con `cmd uimode night` y guardar y restaurar su salida (versión 2): cambiaba el modo real del teléfono de David, con su horario si lo tiene, y solo hacía falta porque la app escribía también el modo noche, que D-09 quita;
  - guardar el portapapeles en `@Before`, antes de lanzar la Activity (versión 2): la lectura daba nulo y `@After` acababa vaciando el portapapeles de David (H-78, H-102);
  - leer el portapapeles sin restaurarlo: deja las direcciones de prueba en el teléfono personal de David;
  - sustituir también `SignAvatarGateway` en `launchApp` para comprobar que el motor no recibe órdenes al cambiar el tema: más maquinaria para una garantía que ya da la estructura (H-73).
- **Motivo:** pruebas que no fallan por el orden de ejecución ni por el estado del teléfono, y que no dejan rastro en él.

> **Revisada por la 006 (D-18, 2026-10-23):** `launchApp` guarda y vuelve a declarar cualquier tipo que sustituya, `resetSettings()` devuelve también la opción de la voz a activada y la comprobación de `KoinGraphTest` gana los tipos que sustituyen las pruebas de la voz.

> **Revisada por la 010 (D-10, 2026-10-24):** `resetSettings()` y `launchApp` escriben `onboarding_completed = true` en el repositorio del grafo antes de lanzar la Activity, y las clases que no pasan por ninguno de los dos llevan `FirstRunRule(completed = true)` (orden 0, como `SpeechGatewayRule`); `OnboardingTest` sustituye las preferencias con `FakeUserPreferencesRepository(initialOnboarding = Pending)` a través de `launchApp` para no escribir en el teléfono.

## 8. Riesgos

| Riesgo | Impacto | Mitigación |
|--------|---------|------------|
| Con el motor real, el reproductor recibe `onConfigurationChanged` cuando cambia el modo del teléfono con la app abierta, y la 004 (T73) tuvo que pedirle que no ocultara las barras | Las barras desaparecen o cambian de iconos con «Sistema» elegido, o la frase se corta | La elección del tema ya no cambia ninguna configuración (D-09, A-19), así que solo queda el cambio del teléfono, que existe desde la 001 y que la T52 de la 012 ya mostró con el motor real. La certificación, con `unityDevDebug`, pasa por Claro, Oscuro y Sistema con una frase en curso y cambia el modo del teléfono, y comprueba con `adb shell dumpsys window` y capturas que las dos barras siguen visibles y con sus iconos (H-105) |
| «Sistema» sale oscuro en Android 8 o 9 con una capa de fabricante que informa el modo noche | Lo contrario de lo que decía la versión anterior de A-12 | Se acepta: «Sistema» sigue el modo que informa el teléfono, y A-19 lo dice (H-106). El código no cambia |
| Las pruebas simulan el modo del teléfono con el modo noche de la app, que es estado del sistema | Una prueba deja la app forzada a claro o a oscuro | D-20: `resetSettings()` lo pone en `AUTO` en `@Before` y en `@After`, y `UiModeTest` y `ThemeIdentityTest` ya lo restauran. La app no lo escribe, así que no hay dos escritores (D-09). `docs/arquitectura.md` lo explica |
| Volver a llamar a `enableEdgeToEdge` en cada cambio | Barras con el contraste equivocado en Android 8.0 con tres botones | Scrims de `colors.xml` iguales a los de AndroidX y `SystemBarStyle.auto` con el tema efectivo. Desde la API 26, `EdgeToEdge` fija también la apariencia de la barra de navegación, así que con «Claro» sus iconos salen oscuros también en Android 8.0 (H-105). `SystemThemeTest` en API 36 y en `maki_x86_64_api26`, que es Android 8.0 con la navegación de tres botones (H-56), y capturas de las barras en ese emulador en la certificación |
| El contenido se compone con el «Sistema» por defecto antes de leer el tema | Primer fotograma claro y luego oscuro con «Oscuro» guardado | `holdsSplash` espera a `preference` (D-09, H-61). `LaunchViewModelTest` y `SystemThemeTest`, también en `maki_x86_64_api26`, que mira el primer fotograma del contenido |
| Un enum como argumento de una ruta tipada se resuelve por su nombre con `Class.forName`, y R8 lo ofusca | Toda variante release se cierra al construir el grafo | Ninguna ruta lleva argumentos: tres rutas para los documentos (D-03, H-82). La certificación instala una compilación minimizada y abre Ajustes, la política y una licencia (§9) |
| El lanzador no tiene una Activity reanudada al recibir una petición | La petición no sale | Las peticiones solo salen de un toque con la pantalla reanudada. El lanzador se crea al arrancar Koin, antes de la primera Activity, así que no se pierde la primera reanudación. Sin Activity, `Failed`, un error registrado que lo hace visible y ningún respaldo ni diálogo falso (D-05, H-80). `KoinGraphTest` comprueba que se crea al arrancar; `IntentExternalAppLauncherTest`, el camino sin Activity |
| Una app de correo solo lee el asunto de los extras o solo el de la URI, o suma el destinatario de la URI y el de los extras | Asunto vacío o destinatario repetido | El asunto va en la URI codificada y en `EXTRA_SUBJECT`; el destinatario, solo en la URI (H-65). `IntentExternalAppLauncherTest` fija el intent exacto. Certificación con Gmail en el moto g84 y con otro cliente si hay uno a mano |
| `MainActivity` es `singleTask`: si el usuario va a Inicio con la redacción del correo o el destino de compartir abiertos y vuelve por el icono de Maki Simi, el sistema cierra lo que había encima de la raíz | Se pierde lo que estaba escribiendo en la otra app | Se acepta (D-05, H-65): Gmail guarda los borradores, el asunto se vuelve a formar con otro toque, y por Recientes no se pierde nada. Con `FLAG_ACTIVITY_NEW_TASK`, al enviar se volvería a la bandeja de la app de correo y no a Maki Simi. La certificación deja constancia del caso con «redactar, Inicio, icono» |
| `startActivity` termina bien pero la otra app no llega a mostrarse | La guardia bloquea la acción | La guardia es una ventana fija de 2 s (D-07, H-86), probada con tiempo virtual |
| El portapapeles: `LocalClipboardManager` está obsoleto en el Compose reciente y `LocalClipboard` es `suspend` | Aviso o copia fuera de orden, o un aviso de lint | `setClipEntry` desde el `rememberCoroutineScope` de la Route y el aviso después. La tarea comprueba el API con la BOM 2026.02.01. `AboutTest` y `LegalDocumentTest` leen y restauran el portapapeles con `ClipboardGuard` (D-20) |
| `aapt2` reinterpreta los recursos: quita comillas rectas sin escapar, junta espacios y saltos, falla con apóstrofos y lee `@` o `?` al principio como referencias | La app muestra una licencia alterada sin ningún error, y la página publicada no coincide con la copia | Reglas de escritura de D-04, comprobadas por `tools/check_licenses.py`: la política sin barras ni comillas ASCII, así que el exportador no tiene escapes que imitar (H-84). `LegalDocumentTest` compara en el teléfono lo que da `getStringArray` con las referencias de los tres textos (H-95), y `LicensesTest` lee una frase con comillas (H-52) |
| La lista de licencias se queda atrás: dependencias nuevas o transitivas, avisos `NOTICE`, una licencia no prevista | Créditos o licencias incompletos | `tools/check_licenses.py` sobre el catálogo. Las transitivas, con la revisión de §3 sobre los dos `…ProdReleaseRuntimeClasspath`, con los `NOTICE` y `LICENSE` del `META-INF` de cada artefacto; una licencia no prevista para la tarea y vuelve a la spec (A-21, H-72, H-97). La 006 y la 007 actualizan la lista (ML Kit) |
| La copia de la política y la página publicada divergen, o el texto o el correo de una versión publicada cambian sin fecha nueva | RNF-003 incumplido | La página sale del mismo recurso con `export_privacy_policy.py`, con el correo dentro. Cada versión publicada es un archivo en `docs/privacidad/` que el script no deja cambiar: termina con 2 si la página que forma para esa fecha no es igual a la guardada. Las versiones en borrador cambian sin fecha nueva (A-20). El índice solo enlaza archivos que existen. La prueba en el teléfono compara la copia con el texto del que sale la página (H-75, H-84, H-95, H-96) |
| David no da los valores de prod antes de publicar | No se puede empaquetar para la tienda | Es lo que pide A-02: la guardia lo dice nombrando las propiedades y nada más se bloquea. Queda en la lista de pendientes de David, con los créditos de A-17, el plazo de 2 meses que se fija en la consola de Analytics (D-19), la revisión de la edad del público, con la opción de 14 años (H-99), y `export_privacy_policy.py --publish` en la lista de publicación |
| La guardia y la caché de configuración | La tarea no vuelve a comprobar al cambiar un valor, o rompe la caché | Los valores son `@Input` leídos con `providers.gradleProperty`, que es lo que la caché de configuración sigue por contrato de Gradle; no tiene prueba propia (H-91) |
| La guardia depende del nombre de la tarea de empaquetado de AGP | Una actualización de AGP la deja sin enganchar | `FlavorsBuildTest` comprueba con `--dry-run` que empaquetar el bundle de prod pasa por ella, y la firma y `bundle…ProdRelease` dependen de esa tarea: si el nombre cambia, falla (D-08) |
| `FlavorsBuildTest` compara la línea entera de `makisimiVariants` | Cualquier campo nuevo la rompe | La misma tarea cambia `expectedLine` con los dos campos en su orden. La suite TestKit, de unos 3 minutos, se pasa al cerrar [B1] |
| Las pruebas de la 012 y de la 004 usan las etiquetas del marcador (`PLACEHOLDER`, `ABOUT`, `ABOUT_LOGO`, `AVATAR_ENTRY`) | Suite en rojo al borrarlo | La tarea que sustituye el marcador mueve las etiquetas a `SettingsTestTags` y adapta `MainActivityMockTest`, `IdentityShadowsTest` y `AvatarTestSupport` en el mismo commit. La 012 se certifica antes de empezar |
| La 004 cambia al implementarse (firmas de `MakiNavigationRow`, `MakiChoiceChips`, `MakiSwitchRow`, `MakiConfirmDialog`, el grafo, `holdsSplash`, `SettingChange` o las escrituras del puerto) | El plan no encaja | Las tareas se desglosaron antes de certificar la 004 y antes del commit `docs(specs)`, con la T01 como puerta (decidido por delegación de David, con su aprobación del 2026-10-24): si algo cambió, se ajustan §2 y §5 antes de la T02. La T01 no encontró cambios. La 005 no depende de que la 004 traiga `MakiTopBar` ni `onClickLabel`: los pone su [B3] (D-14) |
| Al encender la recogida, el SDK envía sus eventos automáticos de sesión | Llegan eventos al conceder, aunque la app no registre ninguno | Se acepta y se dice: A-10, la política (§3) y el paso de DebugView de la certificación los nombran (`first_open` la primera vez, `session_start`, `user_engagement`) |
| Una `IOException` al leer DataStore hace que sus flujos emitan los valores por defecto y terminen (`catch { emit(emptyPreferences()) }`, 001) | Ajustes y la recogida dejan de seguir a lo guardado hasta el siguiente arranque | Se acepta (H-60). Esa excepción quiere decir que el archivo no se puede leer, y `edit` lo lee antes de escribir, así que las escrituras también fallan: `setTheme` y `setAnalyticsConsent` devuelven `Failure(Storage)`, los casos de uso dan `Failed` y se avisa (RF-013, RF-014). Mientras tanto la recogida queda apagada, porque el consentimiento se lee como desconocido, que es el lado seguro de P8. Un fallo pasajero de lectura seguido de una escritura buena es improbable y solo dura hasta reabrir. Volver a suscribirse cambiaría el adaptador de la 001 para un caso así y registraría el mismo error en bucle con un archivo dañado. `DataStoreUserPreferencesRepositoryTest`: «con el archivo ilegible, guardar el tema y el consentimiento devuelven el fallo y no lanzan» |
| La política es contenido legal que redacta el equipo (A-01) | Incompleta para la tienda o para la ley aplicable | §3 fija el contenido mínimo, la tarea lo contrasta con las páginas de Firebase y David lo revisa antes de publicar, edad incluida (D-19, H-99). La lista de publicación comprueba que describe exactamente las funciones del bundle (H-98). El formulario de seguridad de los datos se rellena a partir de este texto |
| Restaurar la copia de seguridad trae el consentimiento concedido a otro teléfono, porque DataStore entra en la copia (`data_extraction_rules.xml`) | La analítica se activa en el teléfono nuevo sin preguntar | Es la elección del usuario y la política lo dice (§3, apartado 9). Se anota para la 010 |
| Dos toques seguidos en una fila de navegación, o un toque durante el fundido de 700 ms | Dos copias de la misma pantalla en la pila, o un toque que se pierde en silencio | `launchSingleTop` y `onlyIfCurrent` en los callbacks de `:app` (D-02, H-74). `SettingsNavigationTest` lo comprueba con los dos toques en un solo gesto y un solo Atrás (H-62), y con un toque en la pantalla que entra durante su fundido |
| Un `single` creado por primera vez mientras una instrumentada sustituye un puerto se queda con el fake | Las clases siguientes del mismo proceso prueban contra el fake | D-20: solo se sustituyen puertos cuyos dependientes son `factory`, `viewModel` o creados al arrancar, y `KoinGraphTest` lo comprueba (H-104) |
| Las pruebas tocan el teléfono personal de David: el portapapeles y, en la certificación, el modo del sistema y apps desactivadas | Queda cambiado algo del teléfono | Las instrumentadas ya no cambian el modo real del teléfono (D-20). `ClipboardGuard` restaura el portapapeles. Las apps solo se desactivan en un emulador, con la lista de manejadores apuntada y comprobada al reactivarlas (H-101); si hiciera falta en el g84, la certificación escribe los pasos para reactivarlas y devolver la app por defecto (H-56). El cambio de modo del teléfono de la certificación se deshace al terminar y se comprueba |

## 9. Estrategia de pruebas

**Unitarias (JVM, `./gradlew test`).** Una clase sola se lanza así: `./gradlew :feature:settings:domain:test --tests "*OpenExternalUseCaseTest*"`.

- **`:core:model`:**
  - `DeviceModelTest`: «motorola y moto g84 5G dan motorola moto g84 5G», «si el modelo ya empieza por el fabricante no lo repite», «Google y Pixel 8 dan Google Pixel 8», «la etiqueta solo usa el fabricante y el modelo» y «quita los espacios sobrantes».
  - `StoreLinkTest`, mudada, con «candidates da la tienda y después la ficha web» y «web da la ficha de la tienda en el navegador».
- **`:core:analytics`:** `AnalyticsEventMapperTest` con la fila del tema.
- **`:core:datastore`:** `DataStoreUserPreferencesRepositoryTest`, con «con el archivo ilegible, guardar el tema y el consentimiento devuelven el fallo y no lanzan» (H-60, H-83).
- **`:core:testing`:** `FakesTest`: «el lanzador falso guarda cada petición en orden y contesta según la petición: market NoApp y https Opened» (H-22) y «con failWrites setTheme y setAnalyticsConsent devuelven el fallo y no cambian nada».
- **`:feature:settings:domain`:** una clase por caso de uso, con `FakeUserPreferencesRepository` (incluido `failWrites`), `FakeAnalyticsTracker`, `FakeSignCatalogRepository`, `FakeExternalAppLauncher` y `runTest`. Son `SelectThemeUseCaseTest`, `SetAnalyticsSharingUseCaseTest`, `ObserveAnalyticsSharingUseCaseTest`, `ObserveStoredCatalogVersionUseCaseTest` (con Turbine), `GetContactDetailUseCaseTest` y `OpenExternalUseCaseTest`, con los casos de §4 y, en la última, «con Failed cualquier acción devuelve NotOpened sin respaldo ni diálogo» (también «Valorar» con `Failed` en la tienda, que no pide la ficha web) y «compartir con NoApp devuelve NotOpened» (H-80).
- **`:feature:settings:presentation`**, con `MainDispatcherRule` y los casos de uso reales sobre los fakes:
  - `SettingsViewModelTest`, que incluye «mientras no llega la primera lectura no hay tema marcado ni interruptor y sus intents no guardan nada» (H-44), «antes de la primera lectura no se dice no disponible ni versión 0», con el dispatcher sin avanzar (H-71), «dos conmutaciones seguidas activan y desactivan» (H-59) y «activar y desactivar la analítica no registra ningún evento» (H-29);
  - `AboutViewModelTest`, con las dos de la guardia con tiempo virtual (H-86), «antes de la primera lectura no se dice no disponible ni versión 0» y las de copiar con su tipo (H-32);
  - `LicensesViewModelTest` y `LegalDocumentViewModelTest`, esta con «Copiar la dirección publicada emite copiar con Dirección copiada»;
  - `LegalBlocksTest` y `ThirdPartyNoticesTest`, esta con «cada componente tiene su entrada de prefijos, vacía solo si no tiene coordenadas» (H-92).
- **`:feature:launch`:** `LaunchViewModelTest`, con «conceder la analítica con la app abierta no registra app_opened», «con la analítica activa al arrancar registra app_opened una sola vez» (H-38) y «con el fondo leído y el tema sin leer el splash sigue» (H-61).
- **`:app`:**
  - `KoinGraphTest`, con `Application` y `LegalDocumentId` en `handBuilt`, «PublisherConfig refleja el BuildConfig del entorno», «el lanzador se crea al arrancar» y «ningún single creado bajo demanda recibe un puerto que las instrumentadas sustituyen» (H-104);
  - `ConsentChainTest`, con los cuatro casos de RF-002, RF-012 y RF-014 y «sin Firebase configurado el grafo da el rastreador nulo y activar y desactivar guardan concedido y denegado sin lanzar», que resuelve `AnalyticsTracker` de `analyticsModule` con `FirebaseAvailability(isConfigured = false)` (H-28).

**Build (TestKit, `./gradlew -p build-logic test`, unos 3 minutos).** `FlavorsBuildTest`, adaptada, con los cinco casos de RNF-005 sobre su mismo proyecto TestKit (H-48, H-91). La comprobación se ejecuta directamente con `buildAndFail` y con valores reales. Las dependencias se miran con dos `--dry-run`: uno de `packageMockProdReleaseBundle`, en el que aparece, y otro de `assembleMockProdRelease` y `packageMockDevReleaseBundle`, en el que no (H-64).

**Scripts (`python -m unittest discover -s tools/tests`).**

- `test_check_licenses.py`, con fixtures de un catálogo, un `ThirdPartyNotices.kt` y dos recursos legales mínimos: comillas y apóstrofos sin escapar en las licencias, una barra o una comilla ASCII en la política, un elemento que empieza por `@` (H-52, H-84), una fecha legible que no es la ISO (H-76) y una `ofl-1.1.txt` distinta de `NUNITO-OFL.txt` (H-95).
- `test_export_privacy_policy.py`, con las seis de RNF-003. Sus fixtures llevan «», ’, entidades XML y espacios dobles, sin escapes de Android, y una carpeta `docs/privacidad/` de prueba con una versión publicada. Dos casos leen el XML real y la referencia de `androidTest` (H-53, H-95).

**Integración (dispositivo, motor simulado, `./gradlew :app:connectedMockDevDebugAndroidTest`).** Para una sola clase: `-Pandroid.testInstrumentationRunnerArguments.class=com.makisimi.app.AboutTest`.

- **Componentes, con `createComposeRule`:** `MakiComponentsTest`, con los dos componentes nuevos de D-14 (`MakiTopBar` y `MakiSectionHeader`) y los tres ampliados (`MakiNavigationRow.onClickLabel`, `MakiCard` pulsable y `MakiChoiceChips` en `FlowRow`), y los casos de los chips de la 004 adaptados (H-70, H-89).
- **La app, con `createAndroidComposeRule<MainActivity>()` y `resetSettings()` en `@Before`, esperando a que el repositorio dé «Sistema» (D-20, H-104):**
  - `MainActivityMockTest` e `IdentityShadowsTest`, adaptadas;
  - `ThemeIdentityTest` y `UiModeTest`, que siguen simulando el teléfono con `setApplicationNightMode`;
  - `FontScaleTest`, que gana Ajustes, «Acerca de», «Licencias» y los documentos al 130 % y al 200 %. Su ajuste del `font_scale` real del sistema se muda a `SettingsTestSupport`, porque el diálogo de copiar, que es una ventana propia, se prueba en `AboutTest`, que puede cargar el lanzador falso antes de lanzar la Activity (H-30, H-63, H-78). Los avisos van dentro de la composición de la pantalla (D-17), así que la escala con `LocalDensity` les llega.
- **Con la Activity lanzada en cada caso por `SettingsTestSupport.launchApp(overrides)` después de `resetSettings()` (D-20):**
  - `SettingsTest`. Sin sustituir nada, los casos de RF-001 a RF-003, RF-009, RF-019 y el interruptor de RNF-001, y «desactivarYReactivarLaAnaliticaCambiaElIdentificadorDeLaInstalacion». Este último lee `FirebaseAnalytics.getAppInstanceId()` con `waitUntil` antes de denegar y después de volver a conceder (H-68); sin `google-services.json` se salta con `assumeTrue` y el motivo, y la certificación exige que haya corrido. Con `FakeUserPreferencesRepository` y `failWrites`, los dos avisos de RF-013 y RF-014 (H-23). La de RF-001 mira el píxel de fondo con un plazo de 1 000 ms en el moto g84 y registra el tiempo en los emuladores (H-104);
  - `SettingsNavigationTest`, con «cadaPantallaDeAjustesMantieneLaPildoraEnAjustes» (H-79) y «unToqueDuranteElFundidoDeLaPantallaQueEntraTambienNavega» (H-74);
  - `LicensesTest`, con «unComponenteSinTextoNoEsUnBotonYSeLeeConAutorYLicencia» (H-77);
  - `AboutTest`, con `FakeExternalAppLauncher` y `FakeSignCatalogRepository`, que incluye los casos de la versión del catálogo (antes `AboutCatalogVersionTest`, H-48), el portapapeles con `ClipboardGuard` y, con el `font_scale` real a 2,0 y el lanzador falso contestando `NoApp` a `market` y a `https`, «elDialogoDeCopiarConElEnlaceDeLaFichaSeLeeEntero» (H-63, H-78);
  - `LegalDocumentTest`, con `FakeExternalAppLauncher` y `ClipboardGuard`; la dirección esperada sale de `PublisherConfig` del grafo, no de un literal de `example.com` (H-27). Gana «losTextosLegalesSonIgualesASusReferencias», que lee las referencias de `app/src/androidTest/assets/legal/` con el `context` de la instrumentación (H-95);
  - `SystemThemeTest`, con la preferencia escrita antes de lanzar, que junta las barras y el arranque (antes `SystemBarsTest` y `ThemeRestartTest`, H-48). Lee `WindowCompat.getInsetsController(window, decorView)` y, con `mainClock.autoAdvance = false`, el primer fotograma compuesto del contenido. Gana «conUnaFraseEnCursoElegirOscuroNoLaCortaYLlegaASuUltimaPalabra», con `TranslatorTestSupport` y `waitForPlaybackIdle` (H-73). En `maki_x86_64_api26`, con «Claro», espera iconos oscuros también en la barra de navegación (H-105).
- **El adaptador real:** `IntentExternalAppLauncherTest`. Construye el adaptador directamente (es `internal` de `:app`) y lo cierra con `close()` en `@After`. Con un `Instrumentation.ActivityMonitor` creado con el constructor sin argumentos, que sobrescribe `onStartActivity`, se añade con la Activity ya en RESUMED y se quita en `@After`, intercepta cada `startActivity` sin abrir ninguna app y comprueba el intent exacto de cada petición (H-25, H-55, H-103):
  - `ViewUri`: `ACTION_VIEW` con la URI;
  - `ComposeEmail`: `ACTION_SENDTO` con `mailto:contacto@example.com?subject=Maki%20Simi%201.0.0%20(1)%20%C2%B7%20…`, `EXTRA_SUBJECT`, sin `EXTRA_TEXT` ni `EXTRA_EMAIL`;
  - `ShareText`: `ACTION_CHOOSER` cuyo `EXTRA_INTENT` es `ACTION_SEND` `text/plain` con `EXTRA_TEXT`;
  - ningún flag de tarea nueva;
  - un esquema que ninguna app abre da `NoApp` sin cerrar la app (el monitor devuelve nulo para él, así que llega al sistema);
  - un lanzador sin Activity reanudada (creado con la Activity ya reanudada) da `Failed` y lo registra en `FakeAppLogger`.
- **Dos toques seguidos (H-62).** Las pruebas de doble toque los inyectan en un solo `performTouchInput { click(); advanceEventTime(100); click() }` con `mainClock.autoAdvance = false`, y comprueban que un solo Atrás vuelve a la pantalla anterior, que es como se ve que la pila no tiene dos copias.

Todas las que tocan el tema, el consentimiento o el modo simulado del teléfono llaman a `SettingsTestSupport.resetSettings()` en `@Before` y en `@After`, y las que copian usan `ClipboardGuard` (D-20). Se pasan en el moto g84 (tres botones) y en `maki_x86_64_api36` (gestos); `FontScaleTest` también en `maki_x86_64_55in`; y `SystemThemeTest`, `AboutTest` y `LegalDocumentTest` también en `maki_x86_64_api26` (Android 8.0, `google_apis`, sin Play Store, tres botones; H-56). Ahora no se pueden lanzar: se pasan al cerrar [B3] y [B4].

**De extremo a extremo y manual (certificación; moto g84 con `mockDevDebug` y `unityDevDebug`, y `maki_x86_64_api26`; Firebase con `google-services.json`):**

- **Pantallas:** capturas claras y oscuras de las cuatro frente al boceto para David (A-04).
- **Tema:** arranque en frío con Oscuro (`screenrecord`, en el moto g84 y en `maki_x86_64_api26`), en el que la primera pantalla ya sale oscura; barras legibles en los dos modos; en `maki_x86_64_api26`, «Sistema» claro, las barras con tres botones (con «Claro», iconos oscuros también en la de navegación) y el aviso propio de copia, también con la letra al 200 %.
- **Tema con el motor real (H-105):** con `unityDevDebug` en el moto g84, una frase en curso, pasar por Claro, Oscuro y Sistema y cambiar después el modo del teléfono; la frase no se corta y `adb shell dumpsys window` y las capturas muestran las dos barras visibles y con sus iconos. El modo del teléfono se apunta antes, se devuelve al terminar y se comprueba.
- **Compilación minimizada (H-82):** `mockDevRelease`, instalada en el moto g84 como en la T53 de la 012, abre Ajustes, la política, «Licencias» y el texto de Apache 2.0, y vuelve con Atrás sin cerrarse.
- **Accesibilidad:** TalkBack en las cuatro pantallas (RNF-001).
- **Acciones externas:**
  - en el moto g84: Gmail con el asunto real, a partir del `Build` del moto, y otro cliente de correo si hay uno a mano; Play Store con `market://`; el selector de compartir; el navegador con `example.com` en dev; dos toques seguidos en cada acción; «redactar el correo, Inicio, icono de Maki Simi», para dejar constancia de lo que acepta §8 (H-65);
  - en `maki_x86_64_api26`, que no tiene Play Store: antes de empezar se listan los manejadores con `adb shell pm query-activities` (o `cmd package query-activities` donde exista) para `ACTION_VIEW` sobre `https://example.com/maki-simi/privacidad` y sobre `market://details?id=com.makisimi.app`, y para `ACTION_SENDTO` sobre `mailto:`, y la lista queda en la evidencia (H-101). «Sin tienda» (RF-018); «sin correo» (RF-017), desactivando con `adb shell pm disable-user --user 0` cada manejador de `mailto:` si la imagen trae alguno; y «sin tienda ni navegador» (RF-021), desactivando igual cada manejador de `https`. Al terminar se reactivan con `pm enable` y la misma consulta comprueba que han vuelto (H-56). No se desactiva ninguna app del g84.
- **Volver a la app:** girar dentro del navegador y volver; `adb shell am kill` con la app en segundo plano en «Licencias», en «Acerca de», en la política y en el texto de Apache 2.0, que vuelven al mismo sitio (H-105).
- **Analítica:** DebugView. Llegan `setting_changed` con `theme`. Al conceder, solo los eventos automáticos que nombra A-10, sin `app_opened` ni `setting_changed`. Tras desactivar, ningún evento. Ningún `screen_view` (D-19). Y `SettingsTest` ha corrido con el identificador de la instalación (A-07, H-68).
- **Sin red:** modo avión con la política y las licencias (P9).
- **Página publicada:** `python scripts/export_privacy_policy.py` termina con 2 mientras el correo de prod sea el marcador (A-02); con el correo real, comprueba la versión vigente. Si David ya publicó, lo subido es `docs/privacidad/<fecha>.html`. La igualdad entre la copia y la página ya la comprueba `LegalDocumentTest` (A-20).
- **Consola de Firebase:** la conservación de los datos de eventos de Analytics está en 2 meses (D-19).
- **Bundle de tienda:** `./gradlew :app:bundleUnityProdRelease` falla con los marcadores y con el mensaje que nombra las propiedades.
- **Comprobaciones:** `./gradlew lint detekt`, `python tools/check_design_tokens.py`, `python tools/check_forbidden_imports.py`, `python tools/check_versions.py`, `python tools/check_remote_config.py`, `python tools/check_licenses.py`, `python .claude/skills/android-architecture/scripts/audit_modules.py .` (módulos nuevos) y `python .claude/skills/android-security/scripts/audit_security.py .` (por la meta-data nueva del manifiesto y porque el lanzador lanza intents).

Sin apaisado (constitución §2).

## 10. Cumplimiento de la constitución

| Principio | Cómo lo cumple este plan |
|-----------|--------------------------|
| P1 | El puerto `ExternalAppLauncher`, sus peticiones y resultados, `PreferenceWriteFailure`, `PublisherConfig`, `DeviceModel`, `StoreLink` y `SettingChange.Theme` viven en `:core:model`. `:feature:settings:domain` es `makisimi.jvm.library` y solo habla con puertos: la cadena de respaldos, el detalle del asunto, el resultado de las escrituras y la versión del catálogo son Kotlin puro con pruebas JVM. `Build`, `Uri` y los intents se leen solo en `:app` |
| P2 | La feature de ajustes no conoce la de avatar ni la de catálogo: la fila «Avatar» emite un efecto y `:app` navega. La versión del catálogo se lee con un caso de uso propio, sin importar el de la 003. `StoreLink` se muda a `:core:model` en vez de importarse de `:feature:launch:presentation`. El adaptador del lanzador está en `:app`, la raíz de composición. La 005 no edita `:feature:avatar`: `MakiTopBar` nace en `:core:designsystem` (D-14). `audit_modules.py` se pasa con los módulos nuevos |
| P3 | Ningún `com.unity3d` nuevo. Abrir otra app pausa el reproductor como ya hace la tienda. Elegir el tema no cambia ninguna configuración que llegue al reproductor (D-09). El flavor `mock` ejecuta todas las instrumentadas, y el tema con el motor real se certifica con `unityDevDebug` (§9) |
| P4 | Cuatro contratos con estado inmutable (`ImmutableList` en Licencias, sin datos de compilación en el estado, H-92), `onIntent` como única entrada y efectos para navegar, copiar y avisar. Los estados excluyentes son tipos sellados: `SettingsPreferencesUi` con `Loading` y `Loaded`, `CatalogVersionUi` con `Loading`, `Known` y `Unavailable` (H-71), y `ExternalResult`. Los ViewModels solo reciben casos de uso (`SettingsUseCases` en Ajustes) y valores (`AppInfo`, el `LegalDocumentId` por parámetro y `PublisherConfig`, como `AppInfo` en `LaunchViewModel`). El aviso de escritura fallida es un tipo (`SaveFailed`). Los dos únicos `String` que viajan en un intent son el contenido de una petición, compuesto con recursos (D-06). Route y Screen están separadas y hay vistas previas por estado |
| P5 | Las tarjetas, la barra, el encabezado, los chips y las filas son `Maki*`, con los cambios en `:core:designsystem` probados en `MakiComponentsTest` y documentados. Las esquinas son las del boceto. Todo es pulsable con al menos 48 dp. Los textos, también los legales, la fecha legible de la política y los de las licencias, van en recursos, con las reglas de escritura de D-04. Los scrims van en `colors.xml`, como `window_background`, y `docs/diseno.md` los documenta como excepción con su procedencia (H-46). `check_design_tokens.py` en cada tarea; los pares de contraste que falten entran en `pairsOf` |
| P6 | El lanzador nunca lanza: la falta de una app es `NoApp`, un caso esperado y sin registro; la falta de una Activity reanudada y un `SecurityException` son `Failed` y se registran con `AppLogger` sin datos (H-80). Las dos escrituras de preferencias que usa la 005 devuelven `AppResult<Unit, PreferenceWriteFailure>` con su fallo sellado (H-83), y ninguna escritura lanza (004 D-18). El fallo de guardar es un valor también hacia la pantalla (`SettingSaveResult.Failed`). El script y la guardia fallan con mensajes que dicen qué falta. La excepción sin capturar de `openStore` se corrige en el `fix(app)` de la 001 (D-15) |
| P7 | Sin dependencias nuevas: `FlowRow`, `LocalClipboard`, `Uri`, `Intent` e `Instrumentation.ActivityMonitor` vienen con Compose y el SDK, que ya están declarados. La configuración nueva vive en `build-logic` y se lee de propiedades de Gradle. No hay ninguna versión nueva. `check_versions.py` y la verificación de dependencias no cambian |
| P8 | La analítica solo gana el valor del tema, y pierde el registro automático de pantallas, que se apaga en el manifiesto. El consentimiento, las acciones externas y la lectura de documentos no registran ningún evento de la app. El asunto lleva solo la versión, el fabricante, el modelo y, fuera de prod, el entorno y el motor; nunca `DEVICE_NAME` ni identificadores. La política cuenta todo lo que se envía, también lo que añade Firebase, no promete lo que no se puede cumplir y no describe funciones que el bundle no tiene (D-19). Sin permisos ni `<queries>` nuevos. Ninguna regla de conservación nueva: las rutas no llevan argumentos que R8 pueda romper (D-03, H-82). La recogida sigue siempre lo guardado. `audit_security.py` al cerrar [B1] y en la certificación |
| P9 | La dirección publicada y el correo son configuración por entorno en `BuildConfig` de cada flavor, con marcadores en dev y qa y la guardia de prod. No hay claves nuevas de Remote Config. La política y las licencias se leen sin red, y la certificación incluye el modo avión |
| P10 | §12 entró en `spec.md` antes de la segunda ronda de la puerta 2, y A-19 a A-21 después, aprobadas por la delegación de David y con su aprobación del 2026-10-24; la spec enmendada y este plan van en un commit `docs(specs)` antes de desglosar (H-81). Las revisiones de 001 D-23, `MainActivity`, `LaunchViewModel` y el manifiesto de la 001, de 004 D-06, D-08, D-10 y D-18, y de 012 RF-013 se anotan en sus planes en la primera tarea de la 005. La corrección de `openStore` va en su propio `fix(app)` contra la spec de la 001. Las tareas van con la prueba primero. Conventional Commits con `build:`, `feat(model)`, `feat(settings)`, `feat(designsystem)`, `feat(app)`, `fix(app)`, `test(app)` y `docs(specs)` |

## 11. Auditoría de consistencia

<!-- La rellena la auditoría (puerta 2). El plan no se aprueba sin «APROBADA». -->

**Historial.** Primera ronda (2026-10-22, tres enfoques independientes sobre la versión 1: cobertura y pruebas (L1), arquitectura y simplicidad (L2), y fallos en la ejecución (L3)): RECHAZADA con 49 hallazgos, 3 bloqueantes, 14 mayores y 32 menores.

- **Numeración.** Van de H-21 a H-69, porque H-01 a H-20 son los de la auditoría de la spec. Entre paréntesis va el identificador de cada enfoque.
- **Los bloqueantes.** Son dos problemas: el respaldo de «Compartir», que no puede ocurrir y que vieron los tres enfoques (H-21, H-39 y H-50), y el plan escrito contra una spec que aún no existe (H-35).
- **Duplicados.** Cinco repiten otro hallazgo: H-39 y H-50 repiten H-21, H-47 repite H-34, H-57 repite H-28 y H-58 repite H-26. H-25 se resuelve junto con H-55.
- **Estado.** Todos quedan resueltos en la versión 2 salvo H-35, que se cerró al llevar §12 a `spec.md` el 2026-10-22 y repetir la auditoría en la segunda ronda.
- **Descartes.** Ningún hallazgo se descarta entero. Sí se descartan, con su motivo, alternativas concretas que algunos proponían. Por ejemplo: el `<queries>` de `ACTION_SEND` (H-21), ampliar `MakiButton` (H-24), probar solo una función pura del adaptador (H-25), un codificador `mailto` propio en `:app` (H-42), derivar los scrims de tokens (H-46), esperar a la primera emisión en vez de cambiar cómo se simula el teléfono (H-51), la marca de texto pendiente vigilada por la guardia (H-53), volver a suscribirse a DataStore (H-60), transformar el AAB (H-64) y el flag de tarea nueva para el correo y compartir (H-65).
- **Cambios de la spec.** Seis hallazgos llevan a un cambio de la spec, que entra en §12: H-21, H-32, H-36, H-37, H-38 y H-54, más H-68 en el texto de A-07.

Segunda ronda (2026-10-22, tres enfoques independientes sobre la versión 2, ya con la spec enmendada: cobertura y pruebas (L1), arquitectura y simplicidad (L2), y fallos en la ejecución (L3)): 37 hallazgos, 1 bloqueante, 8 mayores y 28 menores, en H-70 a H-106.

- **El bloqueante.** H-82: el enum de `DocumentRoute` cerraba al arrancar toda variante minimizada con R8, y conservarlo exigía una regla que P8 no admite. Se resuelve con tres rutas sin argumentos (D-03).
- **Duplicados.** H-85 repite H-71, H-93 repite H-70 y H-100 repite H-76. Se resuelven juntos H-80 y H-90, H-72 y H-97, H-78 y H-102, y H-75, H-84 y H-96.
- **Simplificaciones.** Salen el modo noche de la app con `nightModeFor`, `SystemBarsThemeTest`, `cmd uimode` y dos revisiones de pruebas de otras funcionalidades (H-94); el registro de huellas de la política y la imitación de los escapes de `aapt2` (H-84); la relectura de las escrituras (H-83); `ScreenResumed` y sus efectos (H-86); `StoreOpener` y el arreglo de la 001 (H-87); el parámetro `wrap` (H-89); un enlace de Koin (H-90); un caso de TestKit (H-91); y los prefijos del estado de «Licencias» (H-92).
- **Alcance.** Se retira de la 005 la corrección de `openStore`, que es de la 001 y va en su propio `fix(app)` (H-87), y la política deja de describir la 008 (H-98). Ningún hallazgo añade funciones: lo nuevo son pruebas, referencias de prueba y la regla de licencias de A-21.
- **Resoluciones de la primera ronda que cambian.** H-45 (con H-70: la 005 crea `MakiTopBar`), H-49 (con H-82: ninguna ruta lleva un enum), H-26, H-40, H-51, H-58 y H-69 (con H-94: sin modo noche de la app, sin planes B ni `SystemBarsThemeTest`), H-54 (con H-84 y H-96: las versiones publicadas son archivos), H-34 y H-47 (con H-87: la corrección de `openStore` va aparte), H-60 (con H-83: la escritura devuelve el fallo) y H-67 (con H-78 y H-102: `ClipboardGuard`).
- **Descartes.** Ningún hallazgo se descarta entero. Se descartan, con su motivo, alternativas que algunos proponían: anotar en la 004 la petición de `MakiTopBar` y `onClickLabel` (H-70, H-88, H-93), decidir el modo noche con dos grabaciones al empezar [B4] (H-94), el `String` con correspondencia total en la ruta (H-82), acortar el fundido (H-74), un estado de borrador escrito en un registro (H-96), formatear la fecha con `java.time` (H-100), sustituir `SignAvatarGateway` en `launchApp` (H-73), forzar claro por debajo de la API 29 (H-106) y cambiar a `AppResult` las cinco escrituras (H-83).
- **Cambios de la spec.** Tres aclaraciones nuevas, por delegación de David y con su aprobación del 2026-10-24: A-19 (H-94, H-106), A-20 (H-75, H-76, H-84, H-95, H-96, H-100) y A-21 (H-72, H-97), con sus referencias en A-05, A-12, A-13, RF-008, RNF-003 y el caso límite de Android 8 y 9 (§12).
- **Estado.** Todos quedan resueltos en esta versión 3, sin ningún bloqueante abierto, así que la auditoría se aprueba (abajo).

| Hallazgo | Gravedad | Resolución |
|----------|----------|------------|
| H-21 (L1-01) `startActivity(Intent.createChooser(…))` nunca lanza `ActivityNotFoundException`: la fila «Compartir» de RF-021 no puede darse en un teléfono y sus pruebas solo ejercitan el lanzador falso | Bloqueante | Resuelto con la opción (a): RF-021 queda solo para valorar sin tienda ni navegador, y A-14 dice que el selector del sistema ya trata el caso «sin apps» (§12). Salen `MissingApp.ShareTarget`, `external_missing_share` y sus pruebas. El único `NoApp` de compartir, sin Activity reanudada, da `NotOpened` sin diálogo (§4, §5, D-05). Descartada la opción (b), un `<queries>` de `ACTION_SEND` con `queryIntentActivities`: más manifiesto para repetir lo que el selector ya dice |
| H-22 (L1-02) El lanzador falso contesta por tipo de petición y no puede decir «no hay tienda pero sí navegador» | Mayor | Resuelto: `FakeExternalAppLauncher(answer: (ExternalRequest) -> ExternalOutcome)` (§3, §5). `FakesTest` cubre «market NoApp y https Opened», y RF-018 se prueba en `OpenExternalUseCaseTest` y `AboutTest` con esa respuesta (§4, §9) |
| H-23 (L1-03) Nada comprueba que la Route convierta `SaveFailed` en el aviso con su texto, ni que el aviso quede encima de la píldora | Mayor | Resuelto: dos casos en `SettingsTest` con `FakeUserPreferencesRepository` (`failWrites`) cargado antes de lanzar la Activity. Comprueban el texto, la opción y el interruptor sin cambiar y el aviso encima de la píldora real (§4, RF-013 y RF-014). Para cargarlo sin crear otro DataStore, `SettingsTestSupport.launchApp` guarda la instancia original y la vuelve a declarar en `@After` (D-20). Descartado el `createComposeRule` de la Route con un ViewModel montado a mano, que no ve la píldora |
| H-24 (L1-04) «Ver la versión publicada» abre el navegador sin decirlo, porque `MakiButton` no admite `onClickLabel`, y `legal_policy_open_hint` no lo usa nadie | Mayor | Resuelto con la segunda opción: es una `MakiNavigationRow` con `onClickLabel` «abrir el navegador» (`legal_policy_open_hint`) (D-04, D-14, §5). `LegalDocumentTest` «verLaVersionPublicadaSeAnunciaComoAbrirElNavegador» comprueba `SemanticsActions.OnClick` con su etiqueta. Descartado ampliar `MakiButton`: un cambio del sistema de diseño para un solo uso |
| H-25 (L1-05) El intent que monta el adaptador (acción, `mailto` codificado, extras, cuerpo vacío, texto compartido) no tiene prueba automática | Mayor | Resuelto con H-55: `IntentExternalAppLauncherTest` intercepta con `ActivityMonitor` el intent que llega a `startActivity`. Comprueba la acción, la URI exacta, `EXTRA_SUBJECT`, que no van `EXTRA_TEXT` ni `EXTRA_EMAIL` (H-65), el `EXTRA_INTENT` del selector y los flags. Se cita en RF-005, RF-006, RF-007, RF-011 y RNF-002 (§4, §9). `intentFor` se separa como función interna, pero no se prueba sola, porque así no vería los flags ni que el intent llega a `startActivity` (D-05) |
| H-26 (L1-06) `SystemBarsThemeTest` no puede probar «por debajo de Android 12» sin un `Context` en la JVM | Menor | Resuelto: `nightModeFor(preference, sdkInt): Int?` es pura y da nulo con `sdkInt < 31`. `applyNightMode` solo la ejecuta, dentro de una comprobación de `SDK_INT` que lint puede ver. La prueba JVM recorre la tabla con 30 y con 31 (D-09, §4, §5, §9) Cambia con H-94: sin modo noche de la app, salen `nightModeFor` y `SystemBarsThemeTest`. |
| H-27 (L1-07) `LegalDocumentTest` necesita el lanzador falso y espera el literal del marcador de dev | Menor | Resuelto: pasa al grupo con `FakeExternalAppLauncher` (`launchApp`, D-20) y lee la dirección esperada de `PublisherConfig` del grafo (§4, §9) |
| H-28 (L1-08) La fila de las variantes sin analítica dice que `SettingsTest` corre sin el JSON de Firebase, pero el clon lo tiene | Menor | Resuelto: `ConsentChainTest` resuelve `AnalyticsTracker` de `analyticsModule` con `FirebaseAvailability(isConfigured = false)`, que da el rastreador nulo, y comprueba que activar y desactivar guardan sin lanzar. La fila dice que las instrumentadas no cubren el caso (§4, §9). Descartado usar `NoOpAnalyticsTracker` directamente: es `internal` de `:core:analytics` |
| H-29 (L1-09) Dos pruebas de RF-012 y RNF-002 no pueden fallar: el rastreador falso no está conectado a la pieza que prueban | Menor | Resuelto: `SettingsViewModelTest` «activar y desactivar la analítica no registra ningún evento», con `SelectThemeUseCase` sobre un `FakeAnalyticsTracker` dentro de `SettingsUseCases`, y `LaunchViewModelTest` «conceder la analítica con la app abierta no registra app_opened» (H-38). Las otras dos se presentan como garantías de estructura: el constructor no recibe rastreador (§4, D-11) |
| H-30 (L1-10) Nadie comprueba que el interruptor se anuncie con su texto de apoyo, ni Ajustes al 130 % | Menor | Resuelto: `SettingsTest` «elInterruptorDeLaAnaliticaSeAnunciaConSuNombreSuTextoDeApoyoYSuEstado» mira el nodo fusionado con los dos textos, `Role.Switch` y `ToggleableState`. `FontScaleTest` lleva Ajustes al 130 % y al 200 % (§4, §9) |
| H-31 (L1-11) «Catálogo no disponible» en la tarjeta de Ajustes solo se prueba en el ViewModel | Menor | Resuelto: el caso de `AboutTest` con `FakeSignCatalogRepository` empieza en la tarjeta de Ajustes («Catálogo no disponible · …» y su cambio a «Catálogo dbc15dc9 · …») y sigue en «Acerca de» (§4) |
| H-32 (L1-12) No se dice qué `MissingApp` da «Dirección copiada» y cuál «Enlace copiado» | Menor | Resuelto: `MissingApp.copyKind()` da `Address` para `Mail` y `Browser` y `Link` para `StoreAndBrowser` (§5, D-07). A-16 lo dice en §12, y hay casos en `AboutViewModelTest` y `LegalDocumentViewModelTest` (§4, §9) |
| H-33 (L1-13) La política dice «todo se borra al desinstalar» aunque los ajustes van a la copia de seguridad de Google, y los permisos no son todos | Menor | Resuelto: el apartado 9 se reescribe: se borra del teléfono, y la copia de los ajustes, consentimiento incluido, la gestiona el usuario en la copia de seguridad del teléfono. El apartado 10 gana el estado de la red y mantener el teléfono activo, y la tarea lo contrasta con el manifiesto fusionado de release y con `docs/firebase.md` (§3) |
| H-34 (L1-14) El cierre de `openStore` sin tienda ni navegador no está anotado en la 001 ni en ninguna tarea | Menor | Resuelto con el primer camino: `openStore` abre por el lanzador con `StoreOpener`, sin registrar `NoApp` ni lanzar, y lo prueba `StoreOpenerTest`. Arregla un caso límite que la 001 ya especifica, sin cambiar su spec, y se anota como «Revisada por la 005» bajo su D-23 (D-15, §3, cabecera). Precisión: el cierre solo ocurre si la tienda que se vio al crear la Activity deja de abrir y tampoco hay navegador; sin tienda desde el principio, la primera dirección ya es la ficha web Cambia con H-87: la corrección de `openStore` sale de la 005 a su propio `fix(app)` de la 001, y `StoreOpener` desaparece. |
| H-35 (L2-01) El plan está escrito contra una spec que todavía no existe, y `validate.py` no lo detecta con el plan en Borrador | Bloqueante | En parte resuelto y en parte abierto. Hecho en la versión 2: §12 recoge los cambios de esta ronda: RF-012 y A-10 (H-38); RF-021, A-14 y A-16 (H-21, H-32); A-05 y RNF-003 (H-54); A-07 y A-15, con el contenido de la política (H-36, H-37, H-68). El plan B que tocaría A-12 queda escrito en §8 con su enmienda, por si hiciera falta (H-40). Cerrado el 2026-10-22: §12 entró en `spec.md` con Estado Aprobado por la delegación, §12 se marcó como aplicada y la segunda ronda repitió la auditoría con `validate.py` mirando la trazabilidad con el plan aprobado. Queda el commit `docs(specs): …` de la cabecera (H-81) |
| H-36 (L2-02) La política y la explicación no cuentan lo que envía Firebase por su cuenta ni a qué edad va dirigida la app | Mayor | Resuelto: los apartados 6 y 7 y A-15 se reescriben con los eventos automáticos, los datos del teléfono, la región aproximada y lo que añade Crashlytics. El registro automático de pantallas se apaga en el manifiesto, con `audit_security.py`. El apartado 14 dice «no está dirigida a menores de 13 años», decidido por delegación de David y con su aprobación del 2026-10-24. El formulario de Play se rellena a partir del texto (§3, D-19, §12) |
| H-37 (L2-03) La política promete un borrado por correo que el equipo no puede cumplir | Mayor | Resuelto: el apartado 12 y A-07 se reescriben: los datos no se pueden asociar a una persona, desactivar deja de enviar y cambia el identificador, y lo enviado se borra al vencer su plazo. El plazo queda fijado: 2 meses en Analytics, en la consola, y 90 días en Crashlytics. El correo queda para preguntas, el formulario de Play no ofrece la solicitud de borrado y «Fuera de alcance» se ajusta (§3, D-19, §12) |
| H-38 (L2-04) RF-012 dice que cambiar el consentimiento no genera eventos, pero su escenario exige `app_opened` al conceder | Mayor | Resuelto con la opción recomendada: `LaunchViewModel` registra `app_opened` solo si la primera lectura del consentimiento deja la analítica activa, como dice 001 RF-020, sin enmendarla (D-11, §5). RF-012 dice «ningún evento de la app» en los dos escenarios, y A-10 nombra como esperados los eventos automáticos del SDK y `avatar_id` (§12). La prueba de `LaunchViewModelTest` se invierte y el paso de DebugView lista lo que llega (§4, §9). Se anota en el plan de la 001 |
| H-39 (L2-05) El respaldo de «Compartir» nunca puede ocurrir en un teléfono real | Mayor | Duplicado de H-21, resuelto allí |
| H-40 (L2-06) El plan B, fijar el modo noche solo en `onStop`, rompe «Sistema» | Menor | Resuelto: el plan B pasa a `AUTO` siempre en caliente y solo `NO` o `YES` aplazados a `onStop`. Queda también el plan B2, sin modo noche y con A-12 enmendada, con su texto (§8). `SettingsTestSupport.resetSettings()` pone el modo en `AUTO` en `@Before` y en `@After`, y `docs/arquitectura.md` lo explica (D-09, D-20) Cambia con H-94: se adopta el plan B2 (A-19) y no queda ningún plan B. |
| H-41 (L2-07) Un `single` guarda una referencia mutable a la Activity que adjunta `MainActivity`, con un respaldo muerto al contexto de la aplicación | Menor | Resuelto con la propuesta preferida: el lanzador sigue la Activity reanudada con `ActivityLifecycleCallbacks` registrados en su constructor y se crea al arrancar (`createdAtStart`). Sin Activity, registra el error y devuelve `NoApp`. Salen el respaldo y el `attach`/`detach` de `MainActivity` (D-05, §3, §5). `docs/arquitectura.md` explica por qué vive en `:app`, como `GatewayEngineAvailabilityMonitor` |
| H-42 (L2-08) `MailtoUri` en `:core:model` repite `Uri.encode` para un solo usuario | Menor | Resuelto con la segunda opción: salen `MailtoUri` y su prueba. `intentFor` arma el `mailto:` con `Uri.encode`, y `IntentExternalAppLauncherTest` fija la URI exacta (D-05, §3, §5). Descartado el objeto `internal` de `:app` con prueba JVM: sería un codificador propio para lo que el SDK ya hace |
| H-43 (L2-09) `GetPublisherConfigUseCase` solo devuelve un valor inyectado | Menor | Resuelto: salen el caso de uso y su prueba. `LegalDocumentViewModel` recibe `PublisherConfig` como valor, igual que `LaunchViewModel` recibe `AppInfo` (D-03, §5, P4) |
| H-44 (L2-10) `SettingsUiState(loaded = false, …)` permite un estado imposible | Menor | Resuelto: `SettingsPreferencesUi` sellado, con `Loading` y `Loaded(theme, analyticsSharing)`. Con `Loading` la Screen no marca tema ni compone el interruptor y el ViewModel ignora sus intents, con su prueba en `SettingsViewModelTest` (D-10, §5, §9) |
| H-45 (L2-11) La 005 tendría que reescribir la barra de la pantalla Avatar de la 004 | Menor | Resuelto: se pide al plan de la 004, antes de su [B3], que cree `MakiTopBar` y dé a `MakiNavigationRow` su `onClickLabel`. Desaparecen la edición de `:feature:avatar` en [B3] y la revisión de 004 D-10 (D-14, §3, cabecera). Si cuando se apruebe este plan la 004 ya construyó su barra, la extracción vuelve a [B3] de la 005 Cambia con H-70: la petición no llegó a la 004, y la 005 crea `MakiTopBar` y `onClickLabel` en su [B3], sin condición. |
| H-46 (L2-12) Los scrims de `colors.xml` son colores escritos a mano y sin documentar | Menor | Resuelto con la primera opción: `docs/diseno.md` («Tema oscuro») los documenta como excepción, con su procedencia (los `DefaultLightScrim` y `DefaultDarkScrim` de `EdgeToEdge`, que AndroidX no hace públicos) y la regla de no cambiarlos (D-09, P5). Descartado derivarlos de `surface` y `onSurface` con `MakiAlpha`: cambiaría el contraste que AndroidX calibró para la navegación de tres botones sin una prueba que lo mida |
| H-47 (L2-13) Tras la 005 hay dos maneras de abrir la tienda, y la de la 001 se cierra sin tienda ni navegador | Menor | Duplicado de H-34, resuelto allí con la misma propuesta (`openStore` por el lanzador) Cambia con H-87. |
| H-48 (L2-14) Demasiadas clases instrumentadas; `SettingsEngineTest` no prueba el riesgo real y su `loadKoinModules` puede romper las siguientes | Menor | Resuelto: sale `SettingsEngineTest`. El caso límite se apoya en la garantía de estructura, en `UiModeTest`, en la comprobación de [B4] con `unityDevDebug` y en la certificación. `AboutCatalogVersionTest` entra en `AboutTest`, y `SystemBarsTest` y `ThemeRestartTest`, en `SystemThemeTest`. Los casos de `StoreConfigBuildTest` van al proyecto TestKit de `FlavorsBuildTest` (§3, §4, §9, D-08). Las sustituciones conservan la instancia original (D-20). Quedan siete clases nuevas en vez de diez |
| H-49 (L2-15) `DocumentRoute(val document: String)` añade un `valueOf` que puede lanzar | Menor | Resuelto: `DocumentRoute(val document: LegalDocumentId)`, con el enum `@Serializable` (D-03, §3, §5) Cambia con H-82: con R8, un enum en la ruta cierra la app; son tres rutas sin argumentos. |
| H-50 (L3-01) `createChooser` nunca lanza, así que `Unavailable(ShareTarget)` es código muerto | Bloqueante | Duplicado de H-21, resuelto allí con su opción (a), que es la que recomendaba |
| H-51 (L3-02) El modo noche de la app tiene dos escritores: la app en su primera lectura y las pruebas que simulan el teléfono, que pueden pisarse | Mayor | Resuelto (D-20): `UiModeTest` simula el teléfono con `cmd uimode night yes`, y los casos oscuros de `ThemeIdentityTest` guardan «Oscuro» y esperan al tema oscuro. `SettingsTestSupport` guarda y restaura la salida de `cmd uimode night` y deja la app en `AUTO`. Las pruebas que piden el teléfono en claro lo fijan ellas y nunca se saltan con `assume` (§3, §4, §8, §9). Descartado esperar a la primera emisión antes de forzar el oscuro: con «Sistema» la app escribe `AUTO` y no hay nada observable que esperar Cambia con H-94: la app ya no escribe el modo noche, así que `UiModeTest` y `ThemeIdentityTest` siguen como estaban y sale `cmd uimode`. |
| H-52 (L3-03) `aapt2` altera sin avisar las comillas, los espacios y los saltos de los textos legales, y el script de exportación no lo imita | Mayor | Resuelto: D-04 fija el formato: la política con «» y ’; las licencias con `\"` y `\'` y un bloque por párrafo; ningún elemento empieza por `@` o `?`. `tools/check_licenses.py` lo comprueba en los dos XML. El script aplica las reglas de Android, con fixtures que llevan `\'`, `\"`, `\n`, «» y espacios dobles, y `LicensesTest` lee `"License" shall mean` (§3, §4, §9, D-13) |
| H-53 (L3-04) El texto legal depende de datos que David aún no ha dado, y nada impide empaquetarlo así | Mayor | Resuelto con la alternativa: el plazo se fija ya (2 meses en Analytics, que David pone en la consola al publicar y la certificación comprueba; 90 días en Crashlytics, el de Firebase), y los créditos de A-17 ya son texto final, así que no queda nada pendiente. Además, el script termina con 2 ante cualquier marca entre llaves sin sustituir, y una prueba mira el XML real (D-04, D-19, §9). Descartada la marca `{pendiente:…}` vigilada por `verifyProdStoreConfig` con `@InputFiles`: no tendría nada que buscar |
| H-54 (L3-05) Con una sola dirección publicada, quien tenga una versión anterior ve otra fecha y otro texto, y nada obliga a cambiar la fecha | Mayor | Resuelto con (a) y (b). La página publicada es la vigente y enlaza las anteriores con su fecha (`index.html` y `<fecha>.html`). `scripts/privacy_policy_versions.txt` guarda la huella de los bloques de cada fecha, y el script falla si el texto cambió sin fecha nueva (D-04, §3, §6, §9). Se reescriben A-05, RNF-003 y el apartado 13 de la política (§12). Descartado que la app enlace la página de su propia fecha: «Ver la versión publicada» es para leer la vigente Cambia con H-84 y H-96: sale el registro de huellas; las versiones publicadas son archivos en `docs/privacidad/` (A-20). |
| H-55 (L3-06) El adaptador, la pieza que más depende del teléfono, solo tiene una prueba automática | Mayor | Resuelto: `IntentExternalAppLauncherTest` usa un `Instrumentation.ActivityMonitor` que sobrescribe `onStartActivity` (en el SDK desde la API 24) y comprueba cada intent sin abrir ninguna app, además de los dos caminos de `NoApp` (D-05, §9). En la certificación solo queda ver que la otra app lo muestra. El flag de tarea nueva no se usa (H-65), y la prueba comprueba que no está |
| H-56 (L3-07) Un emulador API 28 no reproduce el riesgo de la API 26, y desactivar Chrome y Gmail en el g84 toca el teléfono personal de David | Mayor | Resuelto: `maki_x86_64_api26` (Android 8.0, `google_apis`, sin Play Store, tres botones) cubre las barras, el splash, el primer fotograma, el aviso de copia, «sin tienda», «sin correo» si no trae app de correo, y «sin tienda ni navegador» con el navegador desactivado y reactivado con `adb` (§4, §8, §9). No se desactiva nada en el g84; si hiciera falta, la certificación escribe cómo reactivarlo y devolver la app por defecto |
| H-57 (L3-08) El caso de `NoOpAnalyticsTracker` no se prueba, y las instrumentadas envían eventos a dev | Menor | En su primera parte, duplicado de H-28, resuelto allí. Además, D-20 y §9 dicen que las instrumentadas que conceden el consentimiento envían eventos al proyecto de dev mientras dura la prueba y que `@After` lo deja en desconocido |
| H-58 (L3-09) `SystemBarsThemeTest` no se puede escribir contra `applyNightMode(context, …)` | Menor | Duplicado de H-26, resuelto allí con la misma función pura Cambia con H-94. |
| H-59 (L3-10) Dos toques rápidos del interruptor mandan el mismo valor y el segundo se pierde | Menor | Resuelto: `AnalyticsSharingToggled`, que el ViewModel resuelve dentro del `Mutex` como el contrario de lo guardado, con la prueba «dos conmutaciones seguidas activan y desactivan» (D-10, §5, §9). Descartado guardar un objetivo pendiente en el ViewModel: un estado más para lo mismo |
| H-60 (L3-11) Tras una `IOException` de lectura, los flujos de DataStore emiten los valores por defecto y terminan | Menor | Resuelto aceptándolo en §8, con su motivo: con el archivo ilegible las escrituras también fallan y se avisa, y la recogida queda apagada, que es el lado seguro. Lo fija una prueba en `DataStoreUserPreferencesRepositoryTest` (§3, §8, §9, D-10). Descartado volver a suscribirse con `retryWhen`: cambiaría el adaptador de la 001 y registraría el mismo error en bucle con un archivo dañado Cambia con H-83: la prueba comprueba que guardar devuelve el fallo, sin relectura. |
| H-61 (L3-12) De Android 8 a 11, el primer fotograma del contenido puede salir con «Sistema» antes de leer el tema | Menor | Resuelto: `LaunchUiState.preference` es anulable y `holdsSplash` espera también a ella; revisa 004 D-06 y se anota en su plan. `MainActivity` toma de ahí la preferencia para el modo noche. Lo prueban `LaunchViewModelTest` y `SystemThemeTest` en `maki_x86_64_api26`, que mira el primer fotograma compuesto (D-09, §4, §5, §9) |
| H-62 (L3-13) Dos `performClick()` seguidos esperan a la inactividad entre uno y otro y no prueban el doble toque | Menor | Resuelto: los dos toques van en un solo `performTouchInput { click(); advanceEventTime(100); click() }` con `mainClock.autoAdvance = false`. La prueba comprueba que un solo Atrás vuelve a la pantalla anterior, que es como se ve la pila (§4, §9) |
| H-63 (L3-14) En un `LazyColumn` TalkBack no llega a los encabezados fuera de pantalla, y el diálogo y el aviso no se prueban con letra grande | Menor | Resuelto: `Column` con `verticalScroll` (D-04). El diálogo de copiar con el enlace de la ficha, que es una ventana propia, entra en la prueba de `FontScaleTest` que pone el `font_scale` real a 2,0 (§4, §9). Precisión: los avisos no son ventanas, porque van en el `MakiSnackbarHost` de la pantalla (D-17), y la escala con `LocalDensity` les llega; el aviso propio de copia, que solo sale hasta Android 12, se mira al 200 % en `maki_x86_64_api26` en la certificación |
| H-64 (L3-15) La guardia solo depende de `bundle*ProdRelease`; `package…Bundle` o `sign…Bundle` lanzadas a mano la saltan | Menor | Resuelto: la comprobación se engancha a `package<Motor>ProdReleaseBundle`, de la que dependen `sign…Bundle` y `bundle…ProdRelease`, y `FlavorsBuildTest` lo comprueba con `--dry-run` en las tres (D-08, §5, §9). Descartado `toTransform(SingleArtifact.BUNDLE)`, con su motivo en D-08 |
| H-65 (L3-16) El destinatario va dos veces, y `singleTask` cierra la redacción de la otra app al volver por el icono | Menor | Resuelto: el destinatario va solo en la URI, y el asunto en la URI y en `EXTRA_SUBJECT` (D-05, §5). La certificación usa otro cliente de correo si hay uno a mano y el paso «redactar, Inicio, icono». Sobre `singleTask` se decide aceptar la pérdida, con su motivo en D-05 y §8: con `FLAG_ACTIVITY_NEW_TASK`, la redacción se apilaría en la tarea de la app de correo si ya está abierta, y al enviar se volvería a su bandeja |
| H-66 (L3-17) `SettingsViewModel` ya recibe cinco casos de uso, y la 006 lo llevaría a siete u ocho | Menor | Resuelto: `SettingsUseCases`, como `TranslateUseCases` y `AvatarSettingsUseCases`; la 006 solo añade campos (D-01, D-18, §3, §5) |
| H-67 (L3-18) Las pruebas dejan direcciones en el portapapeles del g84, y la lectura puede devolver nulo | Menor | Resuelto: `resetSettings()` guarda el portapapeles en `@Before` y lo restaura en `@After`, o lo vacía con `clearPrimaryClip`. La lectura usa `waitUntil` en el hilo principal (D-20, §9) Cambia con H-78 y H-102: `ClipboardGuard` lee con la ventana enfocada. |
| H-68 (L3-19) El paso de A-07 no dice cómo se compara el identificador de la instalación | Menor | Resuelto: un caso de `SettingsTest` lee `FirebaseAnalytics.getAppInstanceId()` antes de denegar y después de volver a conceder. Sin `google-services.json` se salta con `assumeTrue` y su motivo, y la certificación exige que haya corrido (§4, §9). A-07 lo dice (§12) |
| H-69 (L3-20) Si con Unity hiciera falta el plan B, se sabría al final | Menor | Resuelto: la comprobación con `unityDevDebug` (modo del teléfono y de la app mientras Lucía signa) abre [B4], antes de escribir `SystemThemeTest`, y su resultado se anota en D-09. La T52 de la 012 se cita solo como indicio, porque no se hizo mientras Lucía signaba (D-09, §2, §3, §8) Cambia con H-94: la comprobación de [B4] ya no hace falta. |
| H-70 (L1-01) El plan da por hechos `MakiTopBar` y `MakiNavigationRow(onClickLabel)` de la 004, pero el plan aprobado de la 004 no los tiene, sus tareas crean la fila sin `onClickLabel` (T48) y la barra dentro de `:feature:avatar` (T58), y el plan B de D-14 no tiene tareas ni pruebas | Mayor | Resuelto con la vía (b): el [B3] de la 005 crea `MakiTopBar` (nuevo) y añade `onClickLabel` a `MakiNavigationRow` (modificado, con `null` por defecto), sin condición y sin tocar `:feature:avatar`; sus casos «laBarraSuperiorTieneAtrasConNombreYElTituloEsEncabezado» y «laFilaDeNavegacionAnunciaSuAccion» van en `MakiComponentsTest`, en la fila de RNF-001 y en §9. §2, §5, la cabecera y D-14 dicen lo que de verdad existirá. Descartada la vía (a), anotar la petición en la 004: esta revisión no edita los artefactos de la 004, cuyas tareas se redactan aparte, y la petición volvería a depender del momento |
| H-71 (L1-02) El estado inicial confunde «todavía no leído» con «no disponible»: los primeros fotogramas muestran «Maki Simi  (0)» y «Catálogo no disponible» con el catálogo guardado | Mayor | Resuelto: `CatalogVersionUi.Loading` es el valor inicial y no pinta la línea; solo un nulo del puerto da `Unavailable`. La versión de la app llega como valor (`AppInfo`) a `SettingsViewModel` y `AboutViewModel` y está en el primer estado; `ObserveVersionsUseCase` pasa a `ObserveStoredCatalogVersionUseCase`, solo con el catálogo. Pruebas «antes de la primera lectura no se dice no disponible ni versión 0» en los dos ViewModels (D-12, §4, §5, §9) |
| H-72 (L1-03) Las transitivas no son solo de AndroidX, Firebase y kotlinx; Firebase no tiene una sola licencia; no hay salida para una licencia MIT o BSD | Menor | Resuelto: la entrada `firebase` pasa a «Firebase y Google Play services», con la etiqueta «Apache 2.0 y licencia del SDK de Android», texto Apache 2.0 y los prefijos de `com.google.android.gms:` y `com.google.android.datatransport:`. La revisión usa `mockProdReleaseRuntimeClasspath` y `unityProdReleaseRuntimeClasspath`, apunta los candidatos de `verification-metadata.xml` (Stately, Dagger, javax.inject) y, ante una licencia distinta de Apache 2.0, OFL 1.1 o las condiciones de un proveedor, vuelve a la spec antes de escribir la lista (§3, D-13). A-21 lo fija en la spec |
| H-73 (L1-04) Ninguna prueba fallaría si elegir un tema cortara la reproducción simulada | Menor | Resuelto: `SystemThemeTest` «conUnaFraseEnCursoElegirOscuroNoLaCortaYLlegaASuUltimaPalabra» con el motor simulado, `TranslatorTestSupport` y `waitForPlaybackIdle`. La mitad «el motor no recibe ninguna orden» queda como garantía de estructura en la fila, y con D-09 elegir el tema ya no cambia ninguna configuración. Descartado sustituir `SignAvatarGateway` en `launchApp` (§4, D-20) |
| H-74 (L1-05) Con `dropUnlessResumed` y el fundido de 700 ms, cualquier toque en los primeros 0,7 s tras cambiar de pantalla se descarta en silencio, también el Atrás de la barra | Menor | Resuelto con la primera opción: los callbacks de `:app` solo se ejecutan si la entrada que los emite es la actual del `NavController` (`onlyIfCurrent`), con `launchSingleTop`. El segundo toque y el segundo Atrás se descartan igual, y un toque en la pantalla que entra navega aunque dure su fundido; `SettingsNavigationTest` «unToqueDuranteElFundidoDeLaPantallaQueEntraTambienNavega» (D-02, §3, §5, §8). Descartado acortar el fundido dentro de `SettingsGraph` |
| H-75 (L1-06) La huella no incluye el correo: cambiar `makisimi.prod.contactEmail` sin cambiar la fecha cambia la página publicada sin que nada lo detecte | Menor | Resuelto con H-84 y H-96: sale la huella; cada versión publicada es `docs/privacidad/<fecha>.html` con el correo dentro, y el script termina con 2 si la página que forma no es igual a la guardada, con el caso «test_una_version_publicada_con_otro_texto_o_con_otro_correo_termina_con_2» (D-04, §4) |
| H-76 (L1-07) La fecha visible sería «Versión del 2026-10-22», que TalkBack lee cifra a cifra | Menor | Resuelto con la propuesta: `legal_policy_date` queda en ISO para el script y el nombre del archivo, y `legal_policy_date_label` («22 de octubre de 2026») es la que se ve en la pantalla y en la página. `check_licenses.py` comprueba que las dos coinciden y `LegalDocumentTest` mira el texto exacto (D-04, §3, §4, §5). A-20 fija la forma en la spec |
| H-77 (L1-08) No está diseñado cómo se compone y se anuncia cada entrada de «Licencias»; las de Unity y Mixamo no deberían ser botones | Menor | Resuelto: con documento, `MakiNavigationRow(title = nombre, subtitle = «autor · licencia»)`, que manda `LicenseClicked(document)`; sin él, una columna fusionada sin `onClick` ni `Role.Button`, que no emite nada. `LicensesTest` «unComponenteSinTextoNoEsUnBotonYSeLeeConAutorYLicencia»; sale el caso de ViewModel «los componentes sin texto no navegan», que ya no puede darse (§3, §4, §5) |
| H-78 (L1-09) El caso del diálogo no puede escribirse en `FontScaleTest`, que no sustituye el lanzador; el portapapeles guardado en `@Before` se lee nulo y `@After` lo vacía | Menor | Resuelto: (1) el caso pasa a `AboutTest`, que carga `FakeExternalAppLauncher` con `NoApp` para `market` y `https` antes de lanzar la Activity, y el ajuste del `font_scale` real se muda de `FontScaleTest` a `SettingsTestSupport`; (2) `ClipboardGuard` lee el portapapeles con la Activity lanzada y con el foco, lo restaura en `@After` antes de cerrarla y, si estaba vacío, lo vacía (D-20, §4, §9) |
| H-79 (L1-10) Ninguna prueba comprueba que la píldora siga en Ajustes en los cuatro destinos nuevos | Menor | Resuelto: `SettingsNavigationTest` «cadaPantallaDeAjustesMantieneLaPildoraEnAjustes» recorre la política, «Acerca de», «Licencias» y el texto de una licencia con `MainTestTags.dockItem` de Ajustes seleccionado (§4, §9) |
| H-80 (L1-11) `NoApp` mezcla «ninguna app» con «sin Activity reanudada»: en el segundo caso se muestra un diálogo falso y «Valorar» repite el intento | Menor | Resuelto junto con H-90: `ExternalOutcome { Opened, NoApp, Failed }`; `OpenExternalUseCase` convierte `Failed` en `NotOpened` en todas las acciones, sin diálogo ni respaldo. Casos en `OpenExternalUseCaseTest` y en `IntentExternalAppLauncherTest` (D-05, §5, §9) |
| H-81 (L1-12) Quedan textos de antes de aplicar §12 y la cabecera da por hecho un commit que no existe | Menor | Resuelto en el texto: §4 remite a `spec.md`, P10 habla en pasado y la cabecera dice que el commit `docs(specs): …` con la spec enmendada y este plan está pendiente y se hace antes de desglosar. Esta revisión no hace commits |
| H-82 (L2-01) Un enum como argumento de una ruta tipada se resuelve con `Class.forName`; con R8 el enum se renombra y toda variante release se cierra al construir el grafo, y conservarlo exige una regla que P8 no admite | Bloqueante | Resuelto con la primera propuesta: tres rutas sin argumentos (`PrivacyPolicyRoute`, `ApacheLicenseRoute`, `OflLicenseRoute`) que componen `LegalDocumentRoute` con su `LegalDocumentId`, que pasa por `parametersOf`; el enum pierde `@Serializable` y `:app` traduce `OpenLicenseText(document)` con un `when`. La resolución de H-49 cambia y el «Descartado» de D-03 se corrige: son rutas, no pantallas. La certificación abre Ajustes, la política, «Licencias» y una licencia en `mockDevRelease` (D-03, §3, §4, §5, §8, §9, P8). Descartado el `String` con correspondencia total |
| H-83 (L2-02) Con RF-013 y RF-014 el fallo de escritura es un caso especificado, pero el plan lo deduce releyendo; el motivo de 004 D-18 para no usar `AppResult` no vale aquí | Mayor | Resuelto: `setTheme` y `setAnalyticsConsent` devuelven `AppResult<Unit, PreferenceWriteFailure>` y el adaptador sigue registrando; revisa 004 D-18 en el [B1] de la 005, porque la 004 ya estará construida, sobre el puerto, el adaptador y el fake (`failWrites` devuelve el fallo). Los casos de uso conservan `first()` solo para `Unchanged`. Salen la relectura, su fila de §8 y el «se comprueba releyendo» de §1, §6 y D-10. Las otras tres escrituras siguen en `Unit` (D-10, §3, §5) |
| H-84 (L2-03) El exportador imita escapes de `aapt2` que la política no puede tener, y el registro de huellas es un segundo registro de lo publicado | Mayor | Resuelto con (a) y (b): `check_licenses.py` rechaza en la política cualquier `\`, `"` o `'` ASCII y los elementos que empiezan por `@` o `?`, y el exportador solo decodifica entidades y junta espacios; salen la prueba de escapes y sus fixtures. Las versiones publicadas son archivos versionados en `docs/privacidad/`; salen `privacy_policy_versions.txt`, `--register` y la huella, y las pruebas de RNF-003 bajan de ocho a seis, una de ellas nueva por H-95 (D-04, §3, §4, §6, §9) |
| H-85 (L2-04) Hasta la primera emisión de Room se ven «(0)» y «no disponible» | Menor | Duplicado de H-71, resuelto allí con su propuesta (la versión de la app como valor y el catálogo en `Loading`) |
| H-86 (L2-05) La guardia «hasta ON_RESUME o 2 s» es en la práctica una ventana fija de 2 s con más piezas | Menor | Resuelto: ventana fija de `EXTERNAL_LAUNCH_GUARD_MILLIS` tras un `Opened`, probada con tiempo virtual. Salen `ScreenResumed` de los dos contratos, los `LifecycleEventEffect`, `onScreenResumed` y el caso «al volver a la pantalla se puede valorar otra vez»; el «Descartado» de D-07 se corrige (D-07, §4, §5, §8, §9) |
| H-87 (L2-06) Tras la 005 habría tres mecanismos para la ficha y la cadena tienda→web escrita dos veces; corregir la 001 cae fuera de la 005 | Menor | Resuelto: `StoreLink` gana `candidates` (y `web`), que usa `OpenExternalUseCase`. La corrección de `openStore` sale de la 005 y se hace contra la spec de la 001, en su propio `fix(app)` que cita 001 D-23, con el diseño anotado en D-15: `candidates` por el lanzador, y fuera `isMarketAvailable`, el `<queries>` de `market` y `marketAvailable`. Salen `StoreOpener` y `StoreOpenerTest` de este plan (D-15, §2, §3, §5). Señalado como ampliación de alcance que se retira |
| H-88 (L2-07) El plan lleva dos diseños según el momento; basta pedir a la 004 `MakiTopBar` y añadir `onClickLabel` en la 005 | Menor | Resuelto en lo que pide quitar: la rama condicional sale de D-14, §3 y §8, y `onClickLabel` entra en el [B3] de la 005. Descartado pedir `MakiTopBar` a la 004: esta revisión no edita sus artefactos, y crearla en la 005 no depende del momento (H-70) |
| H-89 (L2-08) `MakiChoiceChips(wrap)` es un booleano de disposición cuando la 004 tiene el mismo problema al 200 % | Menor | Resuelto con la segunda vía: `MakiChoiceChips` pasa a `FlowRow` con `selectableGroup` sin parámetro, también en el encuadre y los modos de la 004; el [B3] de la 005 adapta los casos de la 004 en `MakiComponentsTest` y, si hace falta, en `FontScaleTest`, y se anota bajo 004 D-10 (D-14, §3, §5) |
| H-90 (L2-09) `NoApp` mezcla dos casos y el adaptador tiene dos enlaces en Koin | Menor | Resuelto junto con H-80: `Failed` para «sin Activity reanudada» y `SecurityException`, convertido en `NotOpened` en todas las acciones, sin caso aparte para «Compartir». Un solo enlace: `single<ExternalAppLauncher>(createdAtStart = true)`, y la prueba construye el adaptador directamente (D-05, §5) |
| H-91 (L2-10) Seis casos de TestKit, dos con `--configuration-cache`, que prueban a Gradle | Menor | Resuelto: cinco casos. La línea de `makisimiVariants` con las propiedades de prod junta los marcadores de dev y qa con los valores de prod; un `--dry-run` de `packageMockProdReleaseBundle`, que basta para la firma y el `bundle`, y otro de `assembleMockProdRelease` y `packageMockDevReleaseBundle`. Sale el caso de la caché de configuración (D-08, §4, §8, §9) |
| H-92 (L2-11) Los prefijos `covers` viven en el modelo y en el estado de la pantalla, como `List` en una clase `@Immutable` | Menor | Resuelto: salen de `ThirdPartyComponent` a un `internal val` de `ThirdPartyNotices.kt`, que leen `check_licenses.py` y `ThirdPartyNoticesTest` «cada componente tiene sus prefijos de coordenadas». El estado de «Licencias» solo lleva lo que se pinta (D-13, §3, §5) |
| H-93 (L3-01) `MakiTopBar` y `onClickLabel` no existen en el plan ni en las tareas de la 004; la alternativa de D-14 edita `:feature:avatar` sin tareas | Mayor | Duplicado de H-70, resuelto allí con la vía (b); la pantalla Avatar no se toca y `docs/diseno.md` anota su paso a `MakiTopBar` como cambio ligero pendiente fuera de la 005 (D-14) |
| H-94 (L3-02) El modo noche de la app no cambia nada visible (el splash no tiene variante nocturna y la ventana queda tapada) y es la pieza con más riesgo para Unity | Mayor | Resuelto adoptando el plan B2 ya, por delegación de David y con su aprobación del 2026-10-24 (A-19): la app no fija el modo noche; quedan `holdsSplash` y las barras, que es lo que pide RF-001. Lo que proponía decidir con dos grabaciones al empezar [B4] se decide ahora con los recursos: `splash_background` y el logo no tienen variante nocturna, `Theme.MakiSimi` no es DayNight y `window_background` queda tapado por el splash; lo único que podía cambiar, las barras del splash, A-12 ya lo aceptaba en Android 8 a 11. Salen `nightModeFor`, `applyNightMode`, `SystemBarsThemeTest`, el plan B y el B2 de §8, la comprobación de [B4] (cambia la resolución de H-69), las puestas a `AUTO` de la app y `cmd uimode`, y las revisiones de `UiModeTest` y `ThemeIdentityTest` (cambia la resolución de H-51). La grabación del arranque en frío con Oscuro sigue en la certificación (D-09, D-20, §3, §4, §8, §9) |
| H-95 (L3-03) La igualdad entre la copia y la página depende de que el script imite a `aapt2`, y solo se comprueba a mano cuando David publique; las licencias, solo por una frase | Mayor | Resuelto: el script escribe `app/src/androidTest/assets/legal/privacy_policy.txt` con los bloques que lee, y una prueba de Python falla si no está al día; `LegalDocumentTest` «losTextosLegalesSonIgualesASusReferencias» compara en el teléfono, bloque a bloque, `getStringArray` de la política y de las dos licencias con sus referencias (`apache-2.0.txt`, el canónico, y `ofl-1.1.txt`, copia de `NUNITO-OFL.txt`, que `check_licenses.py` vigila). La certificación solo comprueba que lo subido es lo exportado (D-04, §4, §6, §9). A-20 lo dice en la spec |
| H-96 (L3-04) Las reglas del registro (líneas inmutables, una fecha por cambio) chocan con un texto en borrador, y el índice enlazaría versiones nunca subidas | Mayor | Resuelto: una versión es borrador hasta que `--publish`, al publicar un bundle de tienda, escribe su `docs/privacidad/<fecha>.html`; hasta entonces cambia con la misma fecha. El índice enlaza solo los archivos que existen. El correo va dentro de la página, así que cambiarlo en una versión publicada exige fecha nueva. Pruebas «test_una_version_publicada_con_otro_texto_o_con_otro_correo_termina_con_2» y «test_publicar_escribe_la_de_su_fecha_y_el_indice_solo_enlaza_las_publicadas» (D-04, §6, §9). A-20 lo fija en la spec. Descartado un estado escrito en un registro: el archivo ya lo dice |
| H-97 (L3-05) Los avisos `NOTICE` no están en el POM; la cobertura por familia deja fuera Stately, Google Play services y el transporte de datos, y A-13 es una lista cerrada | Menor | Resuelto junto con H-72: la revisión abre el `META-INF` de cada artefacto de los dos `…ProdReleaseRuntimeClasspath`, cada componente fuera de una entrada del mismo autor y licencia recibe la suya con sus prefijos (o se escribe por qué no), un `NOTICE` se reproduce con el texto de su licencia, y el procedimiento va a `docs/arquitectura.md`. A-21 abre la lista de A-13 a lo que encuentre esa revisión (§3, D-13) |
| H-98 (L3-06) La política describe la 008, que es de la fase 2, y podría declarar funciones que un bundle aún no tiene; ML Kit envía métricas que no cuenta | Menor | Resuelto: salen las menciones a la 008 de los apartados 3 y 9; la lista de publicación de `docs/firebase.md` gana «la política describe exactamente las funciones de este bundle»; y queda escrito, para la 007, que las métricas de ML Kit entran en la política y en el formulario (§3, D-19) |
| H-99 (L3-07) «Menores de 13 años» sigue a COPPA y a Play, pero la norma peruana pide el consentimiento de los padres por debajo de los 14 | Menor | Resuelto con la propuesta: la decisión sigue en 13, por delegación y con la aprobación de David del 2026-10-24, y D-19 y §8 ponen en la lista de David las dos opciones, 14 (Play y Perú a la vez) o 13 con su motivo escrito, con lo que cambia en cada caso. El 2026-10-24 David Bernardo eligió 14 (spec A-24) |
| H-100 (L3-08) La fecha ISO se muestra tal cual y TalkBack la lee como cifras | Menor | Duplicado de H-76, resuelto allí. Descartada su alternativa, formatear con `java.time` en la pantalla: depende de los datos de idioma del teléfono y el script necesitaría los mismos nombres de mes (D-04) |
| H-101 (L3-09) El emulador puede traer otros manejadores de `https` o de correo, y RF-017 podría no verse nunca en un sistema real | Menor | Resuelto: antes de esos pasos se listan los manejadores de `https`, `market` y `mailto` con `pm query-activities`, se desactivan todos con `pm disable-user --user 0`, la lista queda en la evidencia y al terminar se reactivan con `pm enable` y se comprueba con la misma consulta (§8, §9) |
| H-102 (L3-10) El portapapeles se lee nulo sin foco y `@After` vacía el de David; Android 12 avisa en cada lectura; `cmd uimode` con horario | Menor | Resuelto junto con H-78: `ClipboardGuard` lee con la Activity enfocada, restaura antes de cerrarla y vacía solo si estaba vacío; el aviso del sistema se acepta y `docs/arquitectura.md` lo dice. La parte de `cmd uimode` desaparece con H-94: las instrumentadas ya no cambian el modo real del teléfono (D-20) |
| H-103 (L3-11) El `ActivityMonitor` con `onStartActivity` necesita el constructor sin argumentos y no puede tragarse el arranque de la Activity; los lanzadores de prueba dejan callbacks vivos | Menor | Resuelto: D-05 y §9 describen el monitor (constructor sin argumentos, resultado solo mientras captura y nulo para el esquema desconocido, añadido en RESUMED y quitado en `@After`), y el adaptador gana un `close()` interno que la prueba usa en `@After` (§5) |
| H-104 (L3-12) La prueba de «menos de 1 s» no dice qué mira; las clases con `createAndroidComposeRule` arrancan con el estado de la anterior; un `single` creado durante una sustitución se queda con el fake | Menor | Resuelto: (a) la prueba espera a que el píxel de fondo sea el `background` oscuro de `MakiTheme`, con 1 000 ms en el g84 y un plazo mayor y el tiempo registrado en los emuladores; (b) las clases nuevas lanzan la Activity con `launchApp` después de `resetSettings()` (`SettingsNavigationTest` y `LicensesTest` pasan a ese grupo) y las existentes reinician en `@Before` y esperan a «Sistema»; (c) D-20 fija qué puertos se pueden sustituir y `KoinGraphTest` lo comprueba (§4, §8, §9) |
| H-105 (L3-13) La comprobación con el motor real no mira las barras; la premisa de la API 27 es falsa; falta un `am kill` en el documento | Menor | Resuelto: la certificación con `unityDevDebug` pasa por los tres temas y cambia el modo del teléfono, y mira las barras con `dumpsys window` y capturas; §8 corrige la premisa (desde la API 26, `EdgeToEdge` pone iconos oscuros en la barra de navegación con «Claro») y `SystemThemeTest` lo espera en `maki_x86_64_api26`; `am kill` con la política y con el texto de Apache 2.0 abiertos, que vuelven al mismo documento (D-09, §4, §8, §9) |
| H-106 (L3-14) La spec dice que en Android 8 y 9 «Sistema» es claro, pero el código sigue `Configuration.uiMode`, y alguna capa de fabricante informa oscuro | Menor | Resuelto con la opción recomendada, por delegación: A-19 y el caso límite de §6 dicen que «Sistema» sigue el modo que informa el teléfono (en Android 8 y 9 de serie, claro); el código no cambia. Descartado forzar claro por debajo de la API 29 (D-09, §4, §8) |

**Resultado:** APROBADA (segunda ronda: un bloqueante, H-82, y los 37 hallazgos de H-70 a H-106, resueltos en la versión 3; la primera ronda la rechazó con tres bloqueantes, resueltos en la versión 2 y al aplicar §12)
**Fecha:** 2026-10-22 (aprobada por delegación de David, con su aprobación del 2026-10-24)

| Comprobación | Resultado | Observaciones |
|--------------|-----------|---------------|
| Cada requisito de spec.md tiene diseño y prueba | Sí | RF-001 a RF-021 y RNF-001 a RNF-005 tienen componente y prueba nombrada en §4, igual que los casos límite de §6. La segunda ronda vio que faltaban la píldora en los destinos nuevos (H-79), el corte de la frase al cambiar el tema (H-73), el estado antes de leer el catálogo (H-71), la igualdad de los textos legales en el teléfono (H-95) y la forma de la fecha (H-76); están en la versión 3. `validate.py --feature 005` sin errores con el plan aprobado |
| Nada del plan excede el alcance de spec.md | Sí | La corrección de `openStore` de la 001 sale de la 005 a su propio `fix(app)` (H-87), y la política deja de describir la 008 (H-98). Lo nuevo de la versión 3 son pruebas, referencias de prueba y la regla de licencias de A-21; ninguna función |
| Ningún principio de la constitución se incumple | Sí | P8: el enum de la ruta habría exigido una regla de conservación nueva (H-82), y ninguna ruta lleva argumentos. P6: las dos escrituras devuelven `AppResult` (H-83) y el lanzador distingue `Failed` (H-80). P4: `CatalogVersionUi.Loading` quita un estado imposible (H-71) y el estado de «Licencias» deja los datos de compilación (H-92). P2: la 005 no edita `:feature:avatar` (H-70). §10, principio a principio |
| El stack usado está autorizado | Sí | Sin dependencias nuevas. `Instrumentation.ActivityMonitor` es del SDK; sin Robolectric, mocks ni Espresso-Intents |
| Se reutiliza lo existente; no hay abstracciones duplicadas | Sí | Una sola cadena de la ficha (`StoreLink.candidates`, H-87), un solo enlace de Koin para el lanzador (H-90), las versiones publicadas como único registro de la política (H-84) y `MakiChoiceChips` sin booleano de disposición (H-89). La barra de la pantalla Avatar queda como copia anterior de `MakiTopBar`, anotada en `docs/diseno.md` para un cambio ligero fuera de la 005 (H-70) |
| Cada caso límite y cada RNF tiene respuesta | Sí | Cada riesgo de §8 tiene mitigación y prueba o comprobación. No queda ninguna decisión abierta en el diseño: el modo noche se decide ya (A-19, H-94), la barra no depende de la 004 (H-70) y la edad queda en 13, con las dos opciones en la lista de revisión de David (H-99) |

## 12. Cambios propuestos a la spec

Aplicados a `spec.md` el 2026-10-22, aprobados por la delegación de David y con su aprobación del 2026-10-24, antes de la segunda ronda de la puerta 2: la cabecera, con `> **Estado:** Aprobado` y la línea «Aprobada»; el contexto (§1); HU-04 reescrita y HU-08 nueva (§3); la §4 entera, con RF-001 a RF-010 reescritos y RF-011 a RF-021 nuevos, cada uno con sus escenarios; la §5 entera, con RNF-001 a RNF-003 reescritos y RNF-004 y RNF-005 nuevos; los casos límite (§6); seis líneas nuevas en «Fuera de alcance» y una que sustituye a «Introducción o tutorial» (§7); y A-02 reescrita y A-04 a A-18 nuevas (§8). Después de la segunda ronda, por la misma delegación y también con su aprobación del 2026-10-24: la línea «Aprobada» de la cabecera; las aclaraciones A-19 a A-21; el final de A-05 y A-12 y la entrada de Firebase de A-13, que remiten a ellas; el requisito de RF-008 (A-13 y A-21); RNF-003 (A-20); y el caso límite de Android 8 y 9 (§6). La verdad está en `spec.md`; esta sección ya no propone nada.

### 12.1 Hallazgos que cambiaron la spec

Se conserva como registro: es el único sitio del plan que describe H-01 a H-20, y las aclaraciones de la spec los citan.

De la auditoría de la spec:

| Hallazgo | Gravedad | Resolución en la spec |
|----------|----------|-----------------------|
| H-01: con navegador y sin red, RNF-003 no se cumple por el flujo de RF-005; la copia de la app no se ve ni se puede probar | Bloqueante | A-05; RF-005 reescrito; RF-016 nuevo; RNF-003 reescrito; se quita el último caso límite |
| H-02: los términos de uso no tienen autor, contenido ni necesidad decidida | Bloqueante | A-06 (sin términos en la primera versión); RF-005 y A-02 sin términos; §7 |
| H-03: RF-010 no usa el evento de ajustes de la 004 (`setting_changed`, `setting`, `setting_value`) | Mayor | A-09; RF-010 reescrito con su esquema de escenario y el caso de la opción ya marcada |
| H-04: «el cambio de consentimiento no DEBE generar ningún evento» choca con `app_opened` y con `avatar_id` de la 004 | Mayor | A-10; RF-012 nuevo (HU-02) |
| H-05: RF-002 repite 001 RF-021, promete un borrado que no se puede observar y no dice qué hace el estado desconocido | Mayor | A-07; RF-002 reescrito con escenarios que se pueden probar |
| H-06: HU-01, HU-02, HU-03 y HU-06 no tienen requisito No deseado; las escrituras que fallan no están tratadas | Mayor | A-08; RF-013, RF-014, RF-015, RF-018 y RF-021 nuevos |
| H-07: no se dice qué va en Ajustes y qué en «Acerca de», ni cómo se navega | Mayor | A-04; RF-019 y RF-020 nuevos |
| H-08: el caso límite de la versión del catálogo no encaja con la 003 | Mayor | A-11; RF-004 reescrito; RF-015 nuevo |
| H-09: el tema no llega a las barras, al splash ni a la ventana; Android 8 y 9 | Mayor | A-12; RF-001 reescrito en tres escenarios |
| H-10: RF-009 describe pantallas de la 006 y la 009 y repite 004 RF-014 | Mayor | RF-009 reescrito como conservación; HU-08 nueva; §7 |
| H-11: las entradas de RF-008 no son las que lleva la app; faltan Nunito y los textos de las licencias | Mayor | A-13; RF-008 reescrito; RNF-004 nuevo |
| H-12: los escenarios afirman lo que hacen otras apps; RF-007 junta dos obligaciones; `StoreLink` es de otra feature | Mayor | A-14; RF-007 reescrito; RF-011, RF-018 y RF-021 nuevos (y `StoreLink`, en el plan, D-15) |
| H-13: RF-003 habla de «acciones anónimas» y no fija sus textos; la política no nombra los informes de fallos ni la configuración remota | Mayor | A-15; RF-003 reescrito; A-01 ampliada por A-15 |
| H-14: RNF-001 no cubre las pantallas con más texto ni cómo se anuncian los controles | Mayor | RNF-001 reescrito |
| H-15: A-02 no dice qué tareas fallan y describe la técnica | Mayor | A-02 reescrita; RNF-005 nuevo |
| H-16: el asunto no tiene formato fijo; copiar no dice cómo ni qué se ve | Menor | A-16; RF-006 reescrito; RF-017 nuevo; RNF-002 reescrito |
| H-17: los créditos y el aviso no tienen texto fijado | Menor | A-17; RF-004 reescrito |
| H-18: faltan exclusiones en «Fuera de alcance» | Menor | §7 ampliado |
| H-19: faltan casos límite (repetición, proceso, solo vertical, Android 8 y 9, sin analítica) | Menor | §6 reescrito |
| H-20: «de inmediato» no se puede medir; requisitos con varias obligaciones; el contexto exagera lo que exige la tienda | Menor | A-18; §1 reescrito; requisitos partidos |

De la primera ronda de la puerta 2 (§11), que cambiaron los textos respecto a la versión 1 del plan:

| Hallazgo | Gravedad | Resolución en la spec |
|----------|----------|-----------------------|
| H-21 (con H-39 y H-50): la fila «Compartir» de RF-021 no puede darse, porque el selector del sistema nunca falla al abrirse | Bloqueante | RF-021 solo para valorar; A-14 sin respaldo propio para compartir; un caso límite nuevo |
| H-32: no se dice qué se copia como dirección y qué como enlace | Menor | A-16 lo dice |
| H-36: la política no cuenta lo que envía Firebase por su cuenta ni la edad del público | Mayor | A-15: explicación y contenido mínimo ampliados, sin pantallas registradas, edad |
| H-37: la política promete un borrado que no se puede cumplir | Mayor | A-07 y A-15 sin borrado a petición y con los plazos; §7 ajustado |
| H-38: RF-012 exigía `app_opened` al conceder | Mayor | RF-012 y A-10: ningún evento de la app; los automáticos del servicio, nombrados |
| H-54: una sola página publicada no puede ser la de todas las versiones | Mayor | A-05 y RNF-003: la vigente y las anteriores con su fecha |
| H-68: cómo se comprueba el identificador nuevo | Menor | A-07 lo dice |

De la segunda ronda de la puerta 2 (§11):

| Hallazgo | Gravedad | Resolución en la spec |
|----------|----------|-----------------------|
| H-94: fijar el modo noche de la app no cambia nada visible y es la pieza con más riesgo para el motor | Mayor | A-19: la app no cambia el modo noche que ve el sistema; el splash sigue al teléfono en todas las versiones; A-12 remite a A-19 |
| H-106: en Android 8 y 9 «Sistema» puede ser oscuro con una capa de fabricante | Menor | A-19 y el caso límite de §6: «Sistema» sigue el modo que informa el teléfono |
| H-75, H-84, H-95 y H-96 (con H-76 y H-100): cuándo queda fijado el texto de una versión, cómo se ve su fecha y cómo se comprueba que la copia y la página coinciden | Mayor | A-20; el final de A-05 y RNF-003 remiten a ella |
| H-72 y H-97: las dependencias transitivas y las licencias no previstas | Menor | A-21; la entrada de Firebase de A-13 y el requisito de RF-008 remiten a ella |

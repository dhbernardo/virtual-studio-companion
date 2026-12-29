# Certificación 001: Cimientos del proyecto

**Veredicto:** CONFORME
**Fecha:** 2026-10-18

> Verificación independiente en dos pasadas: la primera NO CONFORME (0 bloqueantes, 2 mayores, 8 menores) y la
> segunda CONFORME respecto a lo corregido. Todos los hallazgos están corregidos, anotados o aceptados por David:
> H-01 se resolvió el 2026-10-18 sacando `gradle/gradle-daemon-jvm.properties` de git, y H-04 quedó aceptado sin
> reescribir `develop`. David confirmó el fallo forzado en la consola de Crashlytics (RF-017).

<!-- Valores del veredicto: PENDIENTE, CONFORME o NO CONFORME. -->

## 1. Matriz de trazabilidad

Pruebas JVM (`./gradlew test`), instrumentadas en un Motorola moto g84 5G con Android 15 (`connectedMockDevDebugAndroidTest`),
pruebas de build (`-p build-logic test`), pruebas de los scripts (`tools/tests`) y comprobaciones manuales recogidas en
[evidencia.md](evidencia.md). Resultado de la ejecución de hoy.

| Requisito | Escenario | Prueba automatizada | Resultado |
|-----------|-----------|---------------------|-----------|
| RF-001 | primer arranque con el motor listo | `StageViewModelTest` › si el motor ya estaba listo lo muestra sin pedir estado; `MainActivityMockTest` › laSuperficieEsVisibleYPasaDeCargandoAListoConLaEtiquetaSimulado (dispositivo) | pasa |
| RF-002 | el indicador desaparece al llegar el aviso de listo | `StageViewModelTest` › muestra listo cuando el motor avisa; `ObserveEngineStatusUseCaseTest` › emite cargando hasta el aviso de listo | pasa |
| RF-003 | 15 s sin aviso de listo | `ObserveEngineStatusUseCaseTest` › falla a los 15 s sin aviso; `StageViewModelTest` › sin respuesta en el plazo muestra el error de plazo | pasa |
| RF-003 | reintentar recupera al avatar | `StageViewModelTest` › reintentar pasa de error a cargando y vuelve a pedir el estado; `ObserveEngineStatusUseCaseTest` › un error antes de listo emite fallo | pasa |
| RF-004 | volver del segundo plano | `UnityPlayerHolderTest` › pausa y reanuda sin destruir; manual: vuelta HOT 116 ms con el avatar en reposo (evidencia, RF-004) | pasa |
| RF-005 | rotar durante la carga | `UnityPlayerHolderTest` › no destruye en un cambio de configuración; `RotationTest` › alGirarLaSuperficieSigueYReadySeEmiteUnaVez (dispositivo) | pasa |
| RF-006 | cambio a modo oscuro en caliente | `LaunchViewModelTest` › preferencia sistema sigue el modo del dispositivo; `MakiThemeContrastTest` › cada par de color y su on-color cumple 4,5 a 1 en claro y en oscuro; `UiModeTest` › setApplicationNightModeRecomponeEnOscuroYElEscenarioConservaSuEstado (dispositivo) | pasa |
| RF-007 | preferencia clara con el dispositivo en oscuro | `LaunchViewModelTest` › aplica la preferencia clara con el sistema en oscuro; `ObserveThemeUseCaseTest` › sigue los cambios de la preferencia; `PreferenceCodecsTest`; `UserPreferencesDataStoreTest` › elTemaPersisteEnDataStore (dispositivo) | pasa |
| RF-008 | reproducir una frase con el motor simulado | `SimulatedSignAvatarGatewayTest` › hola david emite analisis inicio 6 tramos y fin en 3 s, avisa listo en menos de 1 s con Lucia y los cuatro avatares, playAppend encola y sale tras completar, pause congela y resume continua hasta completar; `MockVocabularyTest` | pasa |
| RF-009 | velocidad fuera de rango | `SimulatedSignAvatarGatewayTest` › velocidad 3 responde INVALID_VALUE y conserva 1, texto vacio responde EMPTY_TEXT, avatar desconocido responde AVATAR_NOT_FOUND, replay sin frase responde NO_SIGNS…, valores fuera de rango responden INVALID_VALUE y el catalogo NOT_READY | pasa |
| RF-010 | dev y prod en el mismo teléfono | `FlavorsBuildTest` › las 12 variantes tienen el id, el app_name y el BuildConfig esperados; `KoinGraphTest` › AppInfo refleja el flavor y la version del catalogo | pasa |
| RF-011 | marca según la variante (dev, qa, prod) | `EnvironmentBadgeTest` › laInsigniaApareceEnDev, laInsigniaApareceEnQa («qa · real · 1.0.0 (3)»), laInsigniaNoExisteEnProd (dispositivo) | pasa |
| RF-012 | clon limpio | `UnityGuardBuildTest` › sin modulo Unity las variantes unity desaparecen y assembleMockDevDebug existe (proyecto temporal sin el módulo); suite completa en este clon; APK simulada instalada y abierta en el dispositivo (evidencia, RNF-001) | pasa |
| RF-013 | una feature que depende de otra feature | `test_checks.py` › test_una_feature_que_depende_de_otra_feature_termina_con_1 | pasa |
| RF-013 | import del motor Unity fuera de su adaptador | `test_checks.py` › test_import_de_unity_fuera_de_core_signavatar_termina_con_1, test_import_de_android_util_log_fuera_de_logcatapplogger_termina_con_1 | pasa |
| RF-013 | color escrito a mano en una pantalla | `test_checks.py` › test_un_color_literal_en_una_pantalla_termina_con_1_y_nombra_el_archivo | pasa |
| RF-013 | clave remota sin valor por defecto local | `test_checks.py` › test_una_clave_sin_valor_por_defecto_termina_con_1_y_nombra_el_archivo | pasa |
| RF-013 | mensaje de commit fuera del formato | `test_checks.py` › test_un_mensaje_sin_tipo_termina_con_1; gancho instalado y probado con `git commit -m "mal mensaje"` (rechazado) | pasa |
| RF-013 | versión fuera del catálogo | `test_checks.py` › test_una_version_literal_fuera_del_catalogo_termina_con_1_y_nombra_el_archivo | pasa |
| RF-014 | reemplazar una exportación anterior | `test_sync_unity.py` › test_reemplaza_entero_y_conserva_build, test_refresca_el_jar_y_avisa_si_cambio, test_falla_sin_tocar_nada_si_falta_unitylibrary | pasa |
| RF-015 | compilar con el motor real sin módulo | `UnityGuardBuildTest` › sin modulo Unity pedir una tarea unity falla con el mensaje que nombra sync_unity | pasa |
| RF-016 | avatar real en un teléfono de gama media | `UnitySignAvatarGatewayTest` › el evento ready pone ready y vacia la cola; manual: Lucía a los 2,7 s del arranque del proceso sobre el fondo de la app (evidencia, RF-016) | pasa |
| RF-017 | fallo forzado en dev | `RegisterCrashContextUseCaseTest` › fija entorno motor y version al arrancar; manual: `am crash` enviado por Crashlytics (evidencia, RF-017) y visto por David en la consola de Firebase el 2026-10-18 | pasa |
| RF-018 | evento malformado del motor | `UnitySignAvatarGatewayTest` › un evento ilegible registra un error con el tipo y no interrumpe; `SignAvatarEventJsonTest` › un tipo desconocido se ignora y un JSON ilegible lanza | pasa |
| RF-019 | primer arranque sin consentimiento | `ApplyAnalyticsConsentUseCaseTest` › sin consentimiento desactiva la recogida y no registra; `LaunchViewModelTest` › primer arranque no envia apertura; manifiesto fusionado con `firebase_analytics_collection_enabled=false` (T32) | pasa |
| RF-020 | apertura con analítica activa | `LaunchViewModelTest` › con consentimiento registra apertura con qa real y oscuro, preferencia sistema y dispositivo oscuro registran apertura con tema oscuro, la apertura se registra una sola vez; `AnalyticsEventMapperTest` | pasa |
| RF-021 | retirar el consentimiento | `ApplyAnalyticsConsentUseCaseTest` › retirar desactiva y borra, conceder activa desde el siguiente evento | pasa |
| RF-022 | primer arranque en modo avión | `AppConfigParserTest` › sin valores remotos devuelve los por defecto, clave ausente devuelve el por defecto sin registrar error; `check_remote_config.py`; manual: `pm clear` + modo avión (evidencia, RF-022) | pasa |
| RF-023 | un cambio de bandera llega al siguiente arranque | `ResolveStartupUseCaseTest` › lo descargado se aplica en el siguiente arranque; `RefreshAppConfigUseCaseTest` › una descarga correcta deja la configuracion pendiente para el siguiente arranque; `FlavorsBuildTest` (`REMOTE_CONFIG_MIN_FETCH_SECONDS` 0/300/43200) | pasa |
| RF-024 | servicio remoto caído | `RefreshAppConfigUseCaseTest` › un fallo de red no cambia la configuracion ni lanza; `LaunchViewModelTest` › fallo remoto no produce efecto ni cambia la puerta | pasa |
| RF-025 | versión instalada por debajo de la mínima | `ResolveStartupUseCaseTest` › minima 4 con instalada 3 exige actualizar; `LaunchViewModelTest` › UpdateClicked emite OpenStore con el id de produccion, con UpdateRequired tambien se pide la configuracion; `StoreLinkTest`; `UpdateRequiredScreenTest` › elBotonActualizarInvocaOpenStore (dispositivo) | pasa |
| RF-026 | versión mínima no numérica | `AppConfigParserTest` › version minima cuatro devuelve 1 y registra un error con la clave, version minima negativa devuelve 1, bandera maybe devuelve el por defecto | pasa |
| RNF-001 | arranque < 2 s | manual: `am start -W` COLD 1586–1609 ms (simulado), 1630–1679 ms (real); avatar real a los 2,7 s (evidencia) | cumple |
| RNF-002 | privacidad | `AnalyticsEventMapperTest` › ningun evento lleva parametros fuera de la lista permitida; `UnitySignAvatarGatewayTest` (el registro no lleva el contenido); revisión de las seis llamadas a `AppLogger.error` (evidencia, RNF-002) | cumple |
| RNF-003 | compatibilidad | manual en Android 15 arm64; compila para API 26–37; emulador x86_64 no probado en esta sesión | cumple (x86_64 pendiente) |
| RNF-004 | accesibilidad | `FontScaleTest` › conFontScale2NingunTextoDeLaPantallaPrincipalQuedaRecortado (dispositivo); árbol de accesibilidad (`uiautomator dump`): secciones, insignia con descripción y estado del avatar como región viva | cumple |
| RNF-005 | tamaño | manual: APK simulada 17,9 MB; descarga arm64 del bundle 69,8 MB con bundletool (evidencia, RNF-005) | cumple (margen 0,2 MB) |
| RNF-006 | pruebas sin dispositivo y suite < 3 min | 143 pruebas JVM en `./gradlew test` (10 s en caliente; la primera compilación tarda más por Gradle, no por las pruebas) | cumple |
| Caso límite | orden antes de `ready` | `UnitySignAvatarGatewayTest` › encola las ordenes hasta ready y las envia en orden; `SimulatedSignAvatarGatewayTest` › las ordenes anteriores a ready salen solas al estar listo | pasa |
| Caso límite | eventos antes de registrarse el gateway | `UnitySignAvatarGatewayTest` › los eventos recibidos antes de registrarse se entregan al registrarse | pasa |
| Caso límite | versión mínima igual | `ResolveStartupUseCaseTest` › minima 3 con instalada 3 no bloquea | pasa |
| Caso límite | versión mínima que baja tras bloquear | `ResolveStartupUseCaseTest` › bloqueada con minima 4 y pendiente 3 el siguiente arranque abre | pasa |
| Caso límite | valor inválido junto a válidos | `AppConfigParserTest` › un valor invalido junto a validos solo se ignora el | pasa |
| Caso límite | sin tienda | `StoreLinkTest` › sin tienda devuelve la URL web | pasa |
| Caso límite | exportación sin `unityLibrary` | `test_sync_unity.py` › test_falla_sin_tocar_nada_si_falta_unitylibrary | pasa |
| Caso límite | rotación repetida: un solo `ready` | `RotationTest` (dispositivo): misma Activity y mismo gateway tras girar | pasa |
| Caso límite | consentimiento retirado con eventos pendientes | `ApplyAnalyticsConsentUseCaseTest` › retirar desactiva y borra (`resetData`) | pasa |
| Caso límite | proceso terminado y restaurado | manual: arranques en frío repetidos con `am force-stop` (evidencia, RNF-001) | pasa |
| Caso límite | dos variantes en el mismo teléfono | `FlavorsBuildTest` (ids distintos); instalación simultánea de dev y prod no probada en esta sesión | pasa (parcial) |

## 2. Ejecución de la suite

Ejecutada el 2026-10-18 al cerrar la funcionalidad (salida real):

| Comando | Resultado |
|---------|-----------|
| `./gradlew test lint detekt` | BUILD SUCCESSFUL; 144 pruebas JVM en todas las variantes, 0 fallos; lint sin errores (avisos restantes: versiones más nuevas disponibles, decisión de David de actualizar el catálogo en una tarea aparte); detekt sin hallazgos |
| `./gradlew -p build-logic cleanTest test` | 3 pruebas (`FlavorsBuildTest`, `UnityGuardBuildTest`), 0 fallos, 13 s |
| `./gradlew :app:connectedMockDevDebugAndroidTest` | 9 pruebas instrumentadas en el moto g84, 0 fallos |
| `python -m unittest discover -s tools/tests` | 20 pruebas, OK |
| `python tools/check_versions.py` | 0 versiones fuera del catálogo |
| `python tools/check_design_tokens.py` | sin literales visuales fuera de `core/designsystem` |
| `python tools/check_remote_config.py` | claves y valores por defecto iguales en Kotlin y XML |
| `python tools/check_forbidden_imports.py` | sin imports de Unity ni de `android.util.Log` fuera de su adaptador |
| `python .claude/skills/android-architecture/scripts/audit_modules.py .` | 16 módulos, 0 errores, 0 avisos |
| `python .claude/skills/android-security/scripts/audit_security.py .` | 0 errores, 0 avisos |
| `python .claude/skills/sdd-workflow/scripts/validate.py --feature 001` | 0 errores |

## 3. Cumplimiento de la constitución

| Principio | Cumple | Evidencia |
|-----------|--------|-----------|
| P1 | sí | `:core:model`, `:core:common`, `:core:testing`, `:core:signavatar-mock` y `:feature:*:domain` aplican `makisimi.jvm.library` (sin SDK Android); `audit_modules.py` 0 errores |
| P2 | sí | `audit_modules.py` 0 errores; ninguna feature depende de otra ni de un adaptador; `:app` provee la navegación y `LocalAvatarSurface` |
| P3 | sí | `check_forbidden_imports.py` sin hallazgos; `:core:signavatar` es el único módulo con `com.unity3d`; `UnityGuardBuildTest` demuestra que sin el módulo la variante simulada compila y las `unity*` desaparecen |
| P4 | sí | `LaunchContract`/`StageContract` con estado inmutable, intents y efectos; `LaunchViewModelTest` (9) y `StageViewModelTest` (5) con fakes; Route/Screen separadas con `ObserveEffects` |
| P5 | sí | `check_design_tokens.py` sin literales; `MakiThemeContrastTest` AA en claro y oscuro; textos en `strings.xml`; lint sin `HardcodedText` |
| P6 | sí | `AppResult`, `ConfigFetchFailure`, `SignAvatarEvent.Failed`; detekt con `TooGenericExceptionCaught`, `SwallowedException` y `PrintStackTrace` sin hallazgos (dos capturas genéricas justificadas y suprimidas en la frontera con el SDK de Remote Config); `android.util.Log` solo en `LogcatAppLogger` |
| P7 | sí | `check_versions.py` 0; catálogo único; plugins de convención; `gradle/verification-metadata.xml` activo (867 componentes) |
| P8 | sí | `audit_security.py` 0 errores; manifiesto fusionado con analítica apagada, sin `AD_ID`, copias limitadas a DataStore, solo TLS; revisión de privacidad en evidencia.md |
| P9 | sí | `BuildConfig` por flavor (`FlavorsBuildTest`); `check_remote_config.py` 0; arranque en modo avión con valores por defecto (evidencia, RF-022) |
| P10 | sí | spec, plan y tasks aprobados antes del código; `validate.py` 0 errores; gancho `commit-msg` instalado y comprobado; commits convencionales |

## 4. Verificación independiente

<!-- Resultado del verificador que revisó sin acceso a la conversación de implementación. -->

- **Quién verificó:** subagente aislado (sin acceso a la conversación, a `tasks.md` ni a `evidencia.md`)
- **Qué recibió:** `docs/constitution.md`, `spec.md`, `plan.md` y el código del rango `cec428f..760aeee`; ejecutó la
  suite sin caché, lint, detekt, TestKit, los scripts, un clon limpio sin módulo Unity ni `google-services.json`, las
  instrumentadas en el moto g84 y las dos variantes en el dispositivo.
- **Conclusión (copiada):** «Veredicto: NO CONFORME (0 bloqueantes, 2 mayores, 8 menores). La base es sólida: 140
  pruebas JVM + 3 TestKit + 20 Python + 9 instrumentadas pasan de verdad (las forcé sin caché), un clon limpio sin
  `unityLibrary` ni `google-services.json` compila, prueba y pasa lint/detekt, y en el Motorola vi a Lucía en reposo
  sobre el fondo de la app a los 8 s. Los dos hallazgos mayores son pequeños de corregir pero contradicen literalmente
  la constitución (H-01) y un requisito (H-02). Al corregirlos, el veredicto pasaría a CONFORME.»
- **No pudo comprobar:** RF-017 en la consola de Crashlytics (confirmado después por David); RF-019/RF-021 contra Firebase real; RF-022 en modo
  avión; RF-010 con dev y prod instaladas a la vez; RF-005 girando el motor real; RNF-005 «descargados» (sin
  bundletool); RNF-003 en emulador x86_64; RNF-004 con TalkBack; RNF-006 en frío con compilación. De estos, RF-022,
  RNF-005 y RNF-001 constan en [evidencia.md](evidencia.md) con las mediciones del implementador.
- **Segunda pasada** sobre `760aeee..HEAD` (conclusión copiada): «Veredicto: CONFORME respecto a lo cambiado. Las seis
  correcciones hacen lo que dicen, las pruebas integradas afirman el “Entonces” y no detecté regresiones en
  RF-002/RF-003 ni en el resto de la suite.» Ejecutó `test` sin caché (141 JVM, 3 omitidas por `assumeTrue`),
  `lint detekt`, las 9 instrumentadas, los scripts y las auditorías; regeneró los manifiestos de release (sin
  `ProfileInstallReceiver`) y probó el APK Unity corregido en el dispositivo (arranque 1980 ms, Lucía a los 8 s,
  insignia «dev · real · 1.0.0 (1)», logcat sin avisos del puente). Dejó tres notas menores (H-15 a H-17).

## 5. Hallazgos

Numeración del verificador (H-01 a H-10) tal como la entregó; H-11 a H-14 son los hallazgos del propio implementador
durante T42 y la certificación.

| ID | Gravedad | Descripción | Estado |
|----|----------|-------------|--------|
| H-01 | mayor | Constitución §3 («sin descarga de toolchains»), P7, plan D-11: `gradle/gradle-daemon-jvm.properties` fija `toolchainVersion=25` y URLs de Foojay; Gradle lo aplica como criterio del demonio («Daemon JVM: Compatible with Java 25») y en una máquina o CI con JDK 17/21 **descargará** un JDK 25. Además es un número de versión fuera del catálogo que `check_versions.py` no vigila. El archivo lo generó Android Studio y David pidió conservarlo: la decisión es suya (quitarlo e ignorarlo en git, o enmendar la constitución §3 y D-11 para admitir el criterio del demonio). D-11 decía que el requisito de JDK quedaría en `docs/arquitectura.md`: añadido. Decisión de David (2026-10-18): el archivo sale de git (`git rm --cached`) y entra en `.gitignore`; se queda en su máquina porque Android Studio lo regenera. Comprobado sin el archivo: `./gradlew --version` arranca el demonio con el JDK 21 de `org.gradle.java.home` del usuario, sin descargar nada. La constitución §3 y D-11 no cambian | corregido |
| H-02 | mayor | RF-003: `requestStatus()` pasaba por la cola previa a `ready`, así que con el motor real `GetStatus` nunca salía al pulsar «Reintentar» y un `ready` perdido no se recuperaba. Corregido: `GetStatus` sale sin esperar y el `NOT_READY` que responde el motor al cargar se descarta para esa orden; prueba del verificador integrada en `UnitySignAvatarGatewayTest` (commit 2cf5653) | corregido |
| H-03 | menor | RF-023 / D-07: `activatePending()` y `fetch()` sin ordenar; una descarga rápida podía activarse en el mismo arranque. Corregido: la descarga empieza tras activar lo pendiente y `fetch` recibe el intervalo del entorno; prueba del verificador integrada en `LaunchViewModelTest` (commit 03d07b2) | corregido |
| H-04 | menor | P10: 26 de los 57 commits anteriores a instalar el gancho (T34) superan los 72 caracteres; desde entonces todos cumplen. No se corrige sin reescribir `develop`. Aceptado por David el 2026-10-18: reescribir cambiaría los 57 hashes que citan esta certificación y evidencia.md, y el gancho impide nuevos casos | aceptado |
| H-05 | menor | RF-011: rama inalcanzable de la insignia devolvía la cadena de dev en producción. Corregido con una rama imposible explícita (commit 034642b) | corregido |
| H-06 | menor | RNF-004: en el flavor `unity` nada anunciaba el paso a «listo». Cubierto por H-14 (región viva en el escenario, común a ambos motores; commit 7b1f70a) | corregido |
| H-07 | menor | RF-003: cada «Reintentar» pedía el estado dos veces. Corregido: el reintento solo reinicia la observación y `RetryEngineUseCase` se retira; plan y docs anotados (commit 955f585) | corregido |
| H-08 | menor | Fidelidad de `MainActivityMockTest` (no afirma que el indicador estuviera visible antes de `ready`, el simulador está listo en 300 ms) y de `RotationTest` (gira tras `ready`); la cobertura real de RF-002 y RF-005 la dan las pruebas JVM y `UnityPlayerHolderTest` | anotado |
| H-09 | menor | P8: `ProfileInstallReceiver` de AndroidX exportado (con permiso `DUMP`) en `unityProdRelease`. Corregido: el manifiesto de `release` lo elimina; solo `MainActivity` queda exportada (commit 627383a) | corregido |
| H-10 | menor | (a) `KoinGraphTest.verify()` no inspecciona las definiciones ligadas a interfaces con lambda; el grafo real se demuestra arrancando la app (instrumentadas en mock, manual en unity). (b) En el flavor `unity` la barra de estado queda oculta (el reproductor fuerza pantalla completa) y en `mock` no; la spec no lo regula | anotado; (b) decisión para la 004 |
| H-15 | menor | Segunda pasada: `plan.md` seguía nombrando `RetryEngineUseCase` (árbol, trazabilidad de RF-003, contratos) y D-19 decía «sin esperar al resultado de la puerta» cuando el código descarga tras activar. Alineado (este commit) | corregido |
| H-16 | menor | Segunda pasada: el gateway Unity descarta todo `NOT_READY` a `GetStatus`, también después de `ready`; inocuo en 001 (solo se pide el estado sin `ready` y el plazo cubre el resto) pero una funcionalidad futura que quiera verlo tendrá que cambiar el contrato. Documentado en `docs/arquitectura.md` | anotado |
| H-17 | menor | Segunda pasada, ligado a H-01: `docs/arquitectura.md` dice «sin toolchains» mientras exista `gradle/gradle-daemon-jvm.properties`; ajustada tras la decisión sobre H-01: el párrafo de build dice qué JDK se usa y que el archivo del demonio no se versiona | corregido |
| H-11 | mayor | RF-016 en el dispositivo: la exportación de Unity busca `com.bernardo.talk.SignAvatarReceiver` y luego `<applicationId>.SignAvatarReceiver`; en dev no existía y `ready` no llegaba (el escenario quedaba en «cargando» y luego en error con Lucía visible). Corregido con puentes en `unityDev`/`unityQa`, `ReceiverClassTest` y nota en el plan (commit `fix(app): forward Unity events to dev and qa receivers`). Encontrado en T42 | corregido |
| H-12 | mayor | Una APK compilada con el `google-services.json` de ejemplo cerraba al arrancar: la excepción de Firebase Installations salía de la tarea de Remote Config y tumbaba el ViewModel. `activatePending` y `fetch` ya convierten cualquier excepción del SDK en error no fatal o `ConfigFetchFailure.Unknown` (RF-024, P6) | corregido |
| H-13 | menor | RF-011: la insignia mostraba «unity» para el motor real y la especificación dice «real». Cadena corregida y `EnvironmentBadgeTest` actualizada | corregido |
| H-14 | menor | RNF-004: el lector de pantalla no anunciaba el paso a «listo». El escenario expone su estado (cargando, listo, error) como región viva | corregido |

## 6. Desviaciones respecto a la especificación

- `api-android.md` del repositorio Unity dice que el receptor por defecto es `com.makisimi.app.SignAvatarReceiver`;
  la exportación real usa `com.bernardo.talk.SignAvatarReceiver` y después `<applicationId>.SignAvatarReceiver`.
  El plan lo anota junto al párrafo del receptor (commit de H-11) y `docs/unity.md` lo documenta como seguimiento
  para el repositorio Unity. La spec no cambia: el requisito (RF-016) se cumple.
- RF-012 («clon limpio»): la ausencia del módulo Unity se comprobó con un proyecto temporal de TestKit, no clonando
  el repositorio en otra carpeta; el clon de este equipo tiene el módulo sincronizado.
- RNF-003: el emulador x86_64 no se probó al cerrar (no había emulador en esta máquina); queda para la 002. Adenda del
  2026-10-18, después del cierre: creado el AVD `maki_x86_64_api36` (Pixel 7, Android 16, x86_64, WHPX) y ejecutadas en él
  las 9 pruebas instrumentadas de `mockDevDebug` con 0 fallos.
- RF-017: el informe de fallo salió del dispositivo según logcat y David lo vio en la consola de Firebase el 2026-10-18
  (proyecto `maki-simi`, app `com.makisimi.app.dev`).
- Plan: `RetryEngineUseCase` figuraba como caso de uso del escenario; se retiró en la certificación (H-07) porque la
  observación ya pide el estado al volver a suscribirse. El plan lleva la nota junto al párrafo de `:feature:stage`.
- Hallazgo H-01 del verificador frente a la decisión inicial de David de conservar `gradle/gradle-daemon-jvm.properties`:
  resuelto como corrección el 2026-10-18 (el archivo deja de versionarse y se ignora); la constitución §3 y D-11 no cambian.

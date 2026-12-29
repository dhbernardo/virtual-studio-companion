# Evidencia de las pruebas manuales y de los requisitos no funcionales (001, T42)

> **Fecha:** 2026-10-18 · **Dispositivo:** Motorola moto g84 5G (`bangkk`), Android 15 (API 35), arm64-v8a ·
> **Compilaciones:** `unityDevDebug` (106 164 915 B) y `mockDevDebug` (17 872 766 B) con `app/google-services.json`
> real (proyecto `maki-simi`) y verificación de dependencias activa. Capturas en [evidencia/](evidencia/).

## RF-016 — Lucía en menos de 8 s sobre el fondo de la app

Arranque en frío de `unityDevDebug` (`adb shell am start -W`), con red:

```text
10-18 17:19:10.331  ActivityManager: Start proc 14747:com.makisimi.app.dev
10-18 17:19:11.934  ActivityTaskManager: Displayed com.makisimi.app.dev/com.makisimi.app.MainActivity: +1s630ms
10-18 17:19:13.030  Unity: SignAvatar: la clase receptora com.bernardo.talk.SignAvatarReceiver no existe; se usa com.makisimi.app.dev.SignAvatarReceiver
                    (es el momento en que el motor emite `ready` y el escenario pasa a listo)
```

Del arranque del proceso al `ready`: **2,7 s**. Captura [unity-dev-listo.png](evidencia/unity-dev-listo.png): Lucía en
reposo sobre el fondo claro de la app (sin fondo gris), insignia `dev · unity · 1.0.0 (1)` (el motor real pasó a
mostrarse como «real» en la certificación, RF-011), sin indicador ni error.

Hallazgo corregido durante la prueba: la primera instalación mostraba a Lucía pero el escenario quedaba en
«Preparando el avatar…» y a los 15 s en «El avatar no respondió», porque la exportación de Unity busca
`com.bernardo.talk.SignAvatarReceiver` y después `<applicationId>.SignAvatarReceiver` (en dev,
`com.makisimi.app.dev`), no `com.makisimi.app.SignAvatarReceiver` como dice `api-android.md`. `:app` añade los
puentes `com.makisimi.app.dev.SignAvatarReceiver` y `com.makisimi.app.qa.SignAvatarReceiver`
(commit `fix(app): forward Unity events to dev and qa receivers`). Pendiente en el repositorio Unity: alinear el
valor por defecto con la documentación.

## RF-004 — Estado conservado tras pasar a segundo plano

Con el escenario listo: `KEYCODE_HOME`, 3 s en segundo plano y `am start -W` de nuevo:

```text
LaunchState: HOT
TotalTime: 116
FATAL EXCEPTION en logcat: 0
```

Captura [unity-dev-vuelta-segundo-plano.png](evidencia/unity-dev-vuelta-segundo-plano.png): la misma Activity, el
mismo reproductor, Lucía en reposo y sin volver a «cargando».

## RF-017 — Fallo forzado en `dev` con contexto en Crashlytics

Claves de contexto fijadas al arrancar (`LogcatAppLogger` en depuración):

```text
D/MakiSimi: environment=dev
D/MakiSimi: engine=unity
D/MakiSimi: version_code=1
```

`adb shell am crash com.makisimi.app.dev` con red y relanzamiento:

```text
E/AndroidRuntime: FATAL EXCEPTION: main — android.app.RemoteServiceException$CrashedByAdbException: shell-induced crash
D/FirebaseCrashlytics: Sending report through Google DataTransport: 6AD545DE03D30001399BB79C2E4452E0
D/FirebaseCrashlytics: Crashlytics report successfully enqueued to DataTransport: 6AD545DE03D30001399BB79C2E4452E0
(relanzamiento) D/FirebaseCrashlytics: Loaded cached settings: {"app":{"status":"activated",…},"fabric":{"bundle_id":"com.makisimi.app.dev"}…}
(relanzamiento) I/TRuntime.CctTransportBackend: Making request to: https://crashlyticsreports-pa.googleapis.com/v1/firelog/legacy/batchlog
```

El informe sale del dispositivo y David confirmó el 2026-10-18 que el fallo aparece en la consola de Firebase
(proyecto `maki-simi`, app `com.makisimi.app.dev`).

## RF-022 — Primer arranque en modo avión con los valores por defecto

`pm clear com.makisimi.app.dev`, `cmd connectivity airplane-mode enable` (`airplane_mode_on=1`) y arranque de
`unityDevDebug`:

```text
LaunchState: COLD
TotalTime: 1656
FATAL EXCEPTION en logcat: 0
```

Captura [unity-dev-4s-modo-avion.png](evidencia/unity-dev-4s-modo-avion.png) a los 4 s: la app abre, Lucía visible,
sin red y con la configuración por defecto (`DefaultsAppConfigRepository`/valores locales de Remote Config); la puerta
de entrada no bloquea.

## RNF-001 — Pantalla principal en menos de 2 s

`adb shell am start -W -n com.makisimi.app.dev/com.makisimi.app.MainActivity` tras `am force-stop`:

| Variante | Arranque 1 | Arranque 2 | Arranque 3 |
|----------|------------|------------|------------|
| `mockDevDebug` | COLD 1609 ms | WARM 911 ms | COLD 1586 ms |
| `unityDevDebug` | COLD 1656 ms | COLD 1630 ms | COLD 1679 ms |

Captura [mock-dev-traductor.png](evidencia/mock-dev-traductor.png): escenario simulado («Simulado», silueta,
«En reposo», `×1.0`, «Encuadre: cuerpo»), insignia `dev · simulado · 1.0.0 (1)` y barra con Traductor, Catálogo y
Ajustes.

## RNF-005 — Tamaños

| Artefacto | Comando | Tamaño |
|-----------|---------|--------|
| `app-mock-dev-debug.apk` | `./gradlew :app:assembleMockDevDebug` | 17 872 766 B (17,9 MB) < 25 MB |
| `app-unity-prod-release.aab` | `./gradlew :app:bundleUnityProdRelease` (R8 activo) | 73 064 186 B |
| Descarga arm64-v8a | `bundletool 1.18.3 build-apks` + `get-size total --dimensions=ABI` | 69 793 071 – 69 811 475 B (69,8 MB) < 70 MB |

El margen de la descarga es de 0,2 MB: cualquier funcionalidad que añada recursos al motor o a la app debe volver a
medir.

## RNF-002 — Revisión de privacidad

- **Analítica**: el único evento es `AnalyticsEvent.AppOpened(environment, engine, theme)`
  (`TrackAppOpenedUseCase`), traducido por `AnalyticsEventMapper` a `app_opened` con `environment`, `engine` y
  `theme`; `FakeAnalyticsTracker` falla ante cualquier parámetro fuera de esa lista. La recogida arranca apagada por
  el manifiesto y el permiso `AD_ID` y los de AdServices se eliminan.
- **Errores no fatales** (`AppLogger.error(component, operation, cause)`), todas las llamadas del código de producción:

| Sitio | Operación | Qué viaja |
|-------|-----------|-----------|
| `UnitySignAvatarGateway.dispatch` | `event:<tipo>` | solo el tipo del evento; nunca el JSON (`MalformedEventException` sin causa) |
| `AppConfigParser.read` | `parse:<clave>` | la clave remota, no el valor |
| `FirebaseAppConfigRepository.activatePending` / `fetch` | `activate` / `fetch` | la excepción del SDK |
| `DataStoreUserPreferencesRepository` | `read` | la `IOException` del archivo |
| `MainActivity.openStore` | `openStore` | `ActivityNotFoundException` del intent de la tienda |

Ninguna incluye texto del usuario, nombres, correos, teléfonos ni imágenes (la 001 no recoge ninguno).

## RNF-003 — Compatibilidad

Probado en Android 15 (API 35) arm64. La variante simulada compila para x86_64 pero no se probó en emulador en esta
sesión (sin emulador instalado); queda para la certificación de la 002.

## A-12 — Velo del fondo del tema mientras carga el motor (2026-10-19, T43)

Tras el cierre de 002, David vio en el moto g84 que con el motor real el escenario en «cargando» dejaba ver el hueco
de la superficie (negro antes del primer fotograma de Unity y después con el fondo propio del motor), porque el color
del tema solo llega al motor al quedar listo (002, D-21). `StageScreen` cubre ahora la superficie con un velo del
color de fondo del tema hasta «listo». Comprobación con `unityDevDebug` reinstalado (caché de archivos fría) y
capturas en ráfaga desde `am start`: el escenario se descubre a los 2,9 s con el indicador sobre el fondo del tema
([unity-dev-cargando-velo.png](evidencia/unity-dev-cargando-velo.png); en la zona del escenario 0 % de píxeles
oscuros y luminancia media 249 sobre 255) y Lucía aparece a los 3,9 s. `StageScreenTest` (velo cargando, velo con
error, velo retirado al quedar listo) y `MainActivityMockTest` pasan en el mismo teléfono.

## Comandos de la sesión

```bash
./gradlew :app:installMockDevDebug            # y :app:installUnityDevDebug
adb shell am start -W -n com.makisimi.app.dev/com.makisimi.app.MainActivity
adb shell cmd connectivity airplane-mode enable|disable
adb shell pm clear com.makisimi.app.dev
adb shell am crash com.makisimi.app.dev
adb exec-out screencap -p > captura.png
java -jar bundletool.jar build-apks --bundle=app-unity-prod-release.aab --output=unity.apks
java -jar bundletool.jar get-size total --apks=unity.apks --dimensions=ABI
```

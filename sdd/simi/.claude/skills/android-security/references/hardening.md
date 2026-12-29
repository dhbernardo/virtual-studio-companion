# Endurecimiento: manifiesto, red, datos, R8 y publicación

Configuración sin comprobar contra un proyecto real; validar con las versiones instaladas de AGP y con `./gradlew assembleRelease`.

## Contenido

- [Manifiesto](#manifiesto)
- [Configuración de seguridad de red](#configuración-de-seguridad-de-red)
- [Copias de seguridad](#copias-de-seguridad)
- [Pantallas sensibles](#pantallas-sensibles)
- [Registros](#registros)
- [R8](#r8)
- [Verificación de dependencias](#verificación-de-dependencias)
- [Firma y publicación](#firma-y-publicación)

---

## Manifiesto

```xml
<manifest xmlns:android="http://schemas.android.com/apk/res/android">

    <uses-permission android:name="android.permission.INTERNET" />
    <uses-permission android:name="android.permission.POST_NOTIFICATIONS" />
    <uses-permission android:name="android.permission.USE_BIOMETRIC" />

    <application
        android:name=".MyApplication"
        android:allowBackup="true"
        android:dataExtractionRules="@xml/data_extraction_rules"
        android:fullBackupContent="@xml/backup_rules"
        android:networkSecurityConfig="@xml/network_security_config"
        android:usesCleartextTraffic="false">

        <activity
            android:name=".MainActivity"
            android:exported="true">
            <intent-filter>
                <action android:name="android.intent.action.MAIN" />
                <category android:name="android.intent.category.LAUNCHER" />
            </intent-filter>

            <intent-filter android:autoVerify="true">
                <action android:name="android.intent.action.VIEW" />
                <category android:name="android.intent.category.DEFAULT" />
                <category android:name="android.intent.category.BROWSABLE" />
                <data android:scheme="https" android:host="DOMINIO_DE_LA_APP" android:pathPrefix="/verify" />
            </intent-filter>
        </activity>

        <service
            android:name="com.example.myapp.core.notifications.AppMessagingService"
            android:exported="false">
            <intent-filter>
                <action android:name="com.google.firebase.MESSAGING_EVENT" />
            </intent-filter>
        </service>
    </application>
</manifest>
```

- Solo la actividad de entrada es exportada. Servicios, receptores y proveedores, `exported="false"`.
- Los permisos de una librería se fusionan en el manifiesto final: revisar el manifiesto combinado del APK de release y quitar con `tools:node="remove"` los que no se usan.
- `POST_NOTIFICATIONS` se pide en tiempo de ejecución (Android 13 o superior), cuando el usuario decide recibir avisos, no al abrir la app.
- App Links con `autoVerify` requiere publicar `assetlinks.json` en el dominio. Un esquema propio (`eventos://`) lo puede registrar cualquier otra app: no usarlo para enlaces que lleven códigos de verificación.
- Lo que llega por un enlace es entrada no confiable: validar formato y longitud, y enviar el código al backend, que decide.

## Configuración de seguridad de red

`res/xml/network_security_config.xml`

```xml
<?xml version="1.0" encoding="utf-8"?>
<network-security-config>
    <base-config cleartextTrafficPermitted="false">
        <trust-anchors>
            <certificates src="system" />
        </trust-anchors>
    </base-config>
</network-security-config>
```

- Sin tráfico en claro y solo autoridades del sistema.
- Para depurar con un proxy, añadir confianza en certificados de usuario **solo** en la variante debug, con un archivo propio en `src/debug/res/xml/` o un bloque `<debug-overrides>`.
- Para hablar con un backend local desde el emulador en debug, permitir tráfico en claro únicamente hacia `10.0.2.2` en la configuración de debug.

Prohibido en cualquier variante:

```kotlin
// Desactiva la validación TLS: cualquiera en la red puede leer y modificar el tráfico
val trustAll = object : X509TrustManager { /* acepta todo */ }
OkHttpClient.Builder().hostnameVerifier { _, _ -> true }
```

## Copias de seguridad

El refresh token cifrado depende de una clave del Keystore que no se copia: restaurado en otro dispositivo sería inservible y, además, es mejor que no salga del teléfono.

`res/xml/data_extraction_rules.xml` (Android 12 o superior)

```xml
<?xml version="1.0" encoding="utf-8"?>
<data-extraction-rules>
    <cloud-backup>
        <exclude domain="file" path="datastore/session.preferences_pb" />
    </cloud-backup>
    <device-transfer>
        <exclude domain="file" path="datastore/session.preferences_pb" />
    </device-transfer>
</data-extraction-rules>
```

`res/xml/backup_rules.xml` (Android 11 o inferior)

```xml
<?xml version="1.0" encoding="utf-8"?>
<full-backup-content>
    <exclude domain="file" path="datastore/session.preferences_pb" />
</full-backup-content>
```

La ruta debe coincidir con el nombre real del archivo de DataStore.

## Pantallas sensibles

Bloquear capturas, grabación y la vista previa en recientes mientras se muestra el pago:

```kotlin
// core/ui
@Composable
fun SecureScreen() {
    val activity = LocalActivity.current
    DisposableEffect(activity) {
        val window = activity?.window
        window?.addFlags(WindowManager.LayoutParams.FLAG_SECURE)
        onDispose { window?.clearFlags(WindowManager.LayoutParams.FLAG_SECURE) }
    }
}
```

Se invoca al inicio de la pantalla de pago y de las que muestran contraseña. No aplicarlo a toda la app: el usuario necesita capturar sus números de ticket y el código de su compra para soporte.

Campos:

- Códigos de un solo uso: `KeyboardType.NumberPassword`, sin sugerencias ni autocorrección.
- Contraseña: `PasswordVisualTransformation` y `KeyboardType.Password`; marcar el campo para el autocompletado de contraseñas del sistema.
- No copiar al portapapeles tokens ni códigos.

## Registros

Un único punto de registro, que en release no escribe nada o solo envía errores al servicio de informes de fallos.

```kotlin
// core/common
interface AppLogger {
    fun debug(tag: String, message: () -> String)
    fun error(tag: String, message: String, cause: Throwable? = null)
}
```

- El mensaje de depuración es una lambda: en release ni se construye.
- Nunca interpolar en un mensaje: tokens, contraseñas, documentos de identidad, teléfono, correo, datos de pago, cuerpo de una petición.
- Los identificadores internos (id de orden, id de producto) sí se pueden registrar: son lo que soporte necesita.
- Los informes de fallos no deben incluir datos personales; identificar al usuario por su id interno, no por documento de identidad o correo.
- Nada de `println` ni `e.printStackTrace()`.

## R8

```kotlin
// app/build.gradle.kts
android {
    buildTypes {
        release {
            isMinifyEnabled = true
            isShrinkResources = true
            isDebuggable = false
            proguardFiles(
                getDefaultProguardFile("proguard-android-optimize.txt"),
                "proguard-rules.pro",
            )
        }
    }
}
```

Reglas: las mínimas. La mayoría de las librerías (Retrofit, OkHttp, kotlinx.serialization, Hilt, Compose) traen las suyas.

```proguard
# proguard-rules.pro

# Conserva número de línea para poder leer las trazas, ocultando el nombre del archivo
-keepattributes SourceFile,LineNumberTable
-renamesourcefileattribute SourceFile

# Elimina los registros de depuración que hayan quedado
-assumenosideeffects class android.util.Log {
    public static int v(...);
    public static int d(...);
    public static int i(...);
}
```

Qué **no** poner:

| Regla | Por qué no |
|-------|------------|
| `-keep class com.example.myapp.core.security.** { *; }` | Deja sin ofuscar justo el código más delicado |
| `-keep class javax.crypto.** { *; }`, `-keep class java.security.** { *; }` | Son clases de la plataforma, no del APK: la regla no hace nada |
| `-keepclassmembers class * { @androidx.compose.runtime.Composable *; }` | Compose no lo necesita y bloquea optimizaciones |
| `-dontobfuscate`, `-dontoptimize` | Anulan el propósito de R8 |
| `-keep class com.example.myapp.** { *; }` | Lo mismo, para toda la app |

- Cada módulo de librería declara sus reglas en `consumer-rules.pro`, que viajan con él.
- Los DTO anotados con `@Serializable` no necesitan `-keep` con el plugin de serialización.
- Guardar el archivo `mapping.txt` de cada versión publicada para poder leer las trazas de fallos.
- **Probar la compilación release** antes de publicar: un fallo por R8 solo aparece ahí.

## Verificación de dependencias

Gradle comprueba que cada artefacto descargado coincide con una suma de verificación registrada.

```bash
# Generar o actualizar el archivo tras añadir o cambiar una dependencia
./gradlew --write-verification-metadata sha256 help
```

Produce `gradle/verification-metadata.xml`, que se sube al repositorio. A partir de ahí, un artefacto con otra suma detiene la compilación.

- Revisar el cambio del archivo en cada actualización de dependencias: debe corresponder solo a lo que se actualizó.
- Las versiones se fijan en `libs.versions.toml`; nada de versiones dinámicas, que harían la verificación inútil.
- Verificar también firmas (`pgp`) es más estricto y más costoso de mantener; empezar con `sha256`.
- Android Studio marca en el catálogo las librerías con problemas conocidos según el SDK Index de Google Play (vulnerabilidades, incumplimiento de políticas, versiones obsoletas): resolverlos antes de publicar.

## Firma y publicación

- **Play App Signing**: Google custodia la clave de firma; el equipo conserva la clave de subida.
- La clave de subida y sus contraseñas no están en el repositorio: se leen de variables de entorno en la compilación automática.
- Publicar como Android App Bundle.
- Antes de cada versión: `audit_security.py` sin errores, `./gradlew lint test`, compilación release instalada y probada (login, huella, operación principal, notificación).
- Declaración de seguridad de datos de Play Console al día con lo que la app realmente recopila.
- Política de privacidad y términos accesibles sin sesión.

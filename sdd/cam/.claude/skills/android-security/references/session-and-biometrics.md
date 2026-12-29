# Sesión, Keystore y huella

Código sin compilar. Las APIs de Keystore y de `androidx.biometric` tienen detalles que cambian entre versiones: comprobarlo en un dispositivo real, no solo en emulador. Todo vive en `:core:security`, detrás de puertos de `:core:model`.

## Contenido

- [Diseño](#diseño)
- [Puertos](#puertos)
- [Clave en el Keystore](#clave-en-el-keystore)
- [Cifrar y descifrar](#cifrar-y-descifrar)
- [BiometricPrompt](#biometricprompt)
- [Flujos](#flujos)
- [Casos límite](#casos-límite)
- [Pruebas](#pruebas)

---

## Diseño

| Dato | Dónde vive | Protección |
|------|------------|------------|
| Token de acceso | Memoria (`AccessTokenHolder`) | Se pierde al cerrar la app |
| Refresh token | DataStore, cifrado | AES-256-GCM con clave del Keystore que exige huella |
| Clave de cifrado | Android Keystore | No exportable; respaldada por hardware cuando el dispositivo lo permite |

Entrar con huella consiste en **descifrar** el refresh token: la clave solo funciona tras una autenticación biométrica, de modo que sin huella válida no hay token, aunque alguien salte el diálogo.

## Puertos

`:core:model`

```kotlin
sealed interface BiometricAvailability {
    data object Available : BiometricAvailability
    data object NoneEnrolled : BiometricAvailability
    data object Unsupported : BiometricAvailability
}

sealed interface UnlockFailure {
    data object Cancelled : UnlockFailure
    data object LockedOut : UnlockFailure
    /** Se registró una huella nueva o se borró la clave: hay que entrar con contraseña. */
    data object CredentialsInvalidated : UnlockFailure
    data object Unknown : UnlockFailure
}

interface BiometricSession {
    fun availability(): BiometricAvailability
    suspend fun isEnabled(): Boolean

    /** Cifra y guarda el refresh token. Pide la huella. */
    suspend fun enable(refreshToken: String): AppResult<Unit, UnlockFailure>

    /** Pide la huella y devuelve el refresh token descifrado. */
    suspend fun unlock(): AppResult<String, UnlockFailure>

    suspend fun disable()
}
```

Los casos de uso y los ViewModels solo conocen este puerto; nada de `Cipher` ni `BiometricPrompt` fuera del adaptador.

## Clave en el Keystore

```kotlin
internal class KeystoreKeyProvider @Inject constructor() {

    fun getOrCreate(): SecretKey {
        val keyStore = KeyStore.getInstance(ANDROID_KEYSTORE).apply { load(null) }
        (keyStore.getKey(KEY_ALIAS, null) as? SecretKey)?.let { return it }

        val spec = KeyGenParameterSpec.Builder(
            KEY_ALIAS,
            KeyProperties.PURPOSE_ENCRYPT or KeyProperties.PURPOSE_DECRYPT,
        )
            .setBlockModes(KeyProperties.BLOCK_MODE_GCM)
            .setEncryptionPaddings(KeyProperties.ENCRYPTION_PADDING_NONE)
            .setKeySize(256)
            .setUserAuthenticationRequired(true)
            .setInvalidatedByBiometricEnrollment(true)
            .apply {
                if (Build.VERSION.SDK_INT >= Build.VERSION_CODES.R) {
                    // 0 segundos: cada uso de la clave exige una autenticación
                    setUserAuthenticationParameters(0, KeyProperties.AUTH_BIOMETRIC_STRONG)
                }
            }
            .build()

        return KeyGenerator.getInstance(KeyProperties.KEY_ALGORITHM_AES, ANDROID_KEYSTORE)
            .apply { init(spec) }
            .generateKey()
    }

    fun delete() {
        KeyStore.getInstance(ANDROID_KEYSTORE).apply { load(null) }.deleteEntry(KEY_ALIAS)
    }

    private companion object {
        const val ANDROID_KEYSTORE = "AndroidKeyStore"
        const val KEY_ALIAS = "refresh_token_key"
    }
}
```

- `setUserAuthenticationRequired(true)`: la clave no se puede usar sin autenticación.
- `setInvalidatedByBiometricEnrollment(true)`: registrar una huella nueva invalida la clave. Quien añada su huella a un teléfono ajeno no hereda la sesión.
- `setUserAuthenticationParameters` existe desde API 30. En versiones anteriores, sin validez temporal, el comportamiento por defecto ya exige autenticación en cada uso.

## Cifrar y descifrar

AES-GCM con un vector de inicialización nuevo en cada cifrado, que se guarda junto al texto cifrado.

```kotlin
internal class TokenCipher @Inject constructor(
    private val keys: KeystoreKeyProvider,
) {
    /** Cipher para cifrar, pendiente de desbloquear con huella. */
    fun encryptionCipher(): Cipher =
        Cipher.getInstance(TRANSFORMATION).apply { init(Cipher.ENCRYPT_MODE, keys.getOrCreate()) }

    /** Cipher para descifrar con el IV guardado, pendiente de desbloquear con huella. */
    fun decryptionCipher(iv: ByteArray): Cipher =
        Cipher.getInstance(TRANSFORMATION).apply {
            init(Cipher.DECRYPT_MODE, keys.getOrCreate(), GCMParameterSpec(TAG_BITS, iv))
        }

    fun encrypt(unlocked: Cipher, plainText: String): EncryptedToken =
        EncryptedToken(iv = unlocked.iv, cipherText = unlocked.doFinal(plainText.toByteArray(Charsets.UTF_8)))

    fun decrypt(unlocked: Cipher, cipherText: ByteArray): String =
        unlocked.doFinal(cipherText).toString(Charsets.UTF_8)

    private companion object {
        const val TRANSFORMATION = "AES/GCM/NoPadding"
        const val TAG_BITS = 128
    }
}

internal class EncryptedToken(val iv: ByteArray, val cipherText: ByteArray)
```

- Nunca reutilizar un IV con la misma clave: dejar que `Cipher` lo genere y leerlo de `cipher.iv`.
- `init` lanza `KeyPermanentlyInvalidatedException` si la clave quedó invalidada. Se captura en el adaptador y se traduce a `UnlockFailure.CredentialsInvalidated`.
- IV y texto cifrado se guardan en DataStore codificados en Base64.

## BiometricPrompt

El `Cipher` viaja dentro de un `CryptoObject`; el sistema lo desbloquea solo si la huella es válida.

```kotlin
internal class BiometricPrompter @Inject constructor() {

    suspend fun authenticate(
        activity: FragmentActivity,
        cipher: Cipher,
        texts: PromptTexts,
    ): AppResult<Cipher, UnlockFailure> = suspendCancellableCoroutine { continuation ->
        val callback = object : BiometricPrompt.AuthenticationCallback() {
            override fun onAuthenticationSucceeded(result: BiometricPrompt.AuthenticationResult) {
                val unlocked = result.cryptoObject?.cipher
                continuation.resume(
                    if (unlocked != null) AppResult.Success(unlocked) else AppResult.Failure(UnlockFailure.Unknown),
                )
            }

            override fun onAuthenticationError(errorCode: Int, errString: CharSequence) {
                val failure = when (errorCode) {
                    BiometricPrompt.ERROR_USER_CANCELED,
                    BiometricPrompt.ERROR_NEGATIVE_BUTTON,
                    BiometricPrompt.ERROR_CANCELED -> UnlockFailure.Cancelled
                    BiometricPrompt.ERROR_LOCKOUT,
                    BiometricPrompt.ERROR_LOCKOUT_PERMANENT -> UnlockFailure.LockedOut
                    else -> UnlockFailure.Unknown
                }
                continuation.resume(AppResult.Failure(failure))
            }
            // onAuthenticationFailed: huella no reconocida; el diálogo sigue abierto, no se resuelve
        }

        val prompt = BiometricPrompt(activity, ContextCompat.getMainExecutor(activity), callback)
        val info = BiometricPrompt.PromptInfo.Builder()
            .setTitle(texts.title)
            .setSubtitle(texts.subtitle)
            .setNegativeButtonText(texts.usePassword)
            .setAllowedAuthenticators(BiometricManager.Authenticators.BIOMETRIC_STRONG)
            .build()

        prompt.authenticate(info, BiometricPrompt.CryptoObject(cipher))
        continuation.invokeOnCancellation { prompt.cancelAuthentication() }
    }
}
```

- `BIOMETRIC_STRONG` únicamente: un `CryptoObject` no es compatible con biometría débil ni con el PIN del dispositivo.
- El botón negativo es "Usar contraseña": siempre hay una salida.
- `BiometricPrompt` necesita una `FragmentActivity`: `MainActivity` hereda de ella (o de `AppCompatActivity`) y el adaptador la obtiene mediante un proveedor de la actividad actual, nunca guardándola en un singleton.
- Los textos llegan como parámetro desde recursos; el adaptador no contiene cadenas.

Disponibilidad:

```kotlin
override fun availability(): BiometricAvailability =
    when (BiometricManager.from(context).canAuthenticate(BiometricManager.Authenticators.BIOMETRIC_STRONG)) {
        BiometricManager.BIOMETRIC_SUCCESS -> BiometricAvailability.Available
        BiometricManager.BIOMETRIC_ERROR_NONE_ENROLLED -> BiometricAvailability.NoneEnrolled
        else -> BiometricAvailability.Unsupported
    }
```

## Flujos

**Primer login con contraseña**

1. El backend devuelve token de acceso y refresh token .
2. El token de acceso va a memoria.
3. Si `availability()` es `Available`, la app pregunta si quiere activar la huella.
4. Si acepta: `enable(refreshToken)` pide la huella, cifra y guarda. Si rechaza: el refresh token no se guarda y la sesión dura lo que la app en memoria.

**Siguientes entradas**

1. `isEnabled()` verdadero: mostrar el botón de huella y lanzar el diálogo.
2. `unlock()` devuelve el refresh token.
3. Se renueva contra el backend, que entrega un par nuevo (el refresh token es rotativo).
4. El refresh token nuevo se vuelve a cifrar y guardar. Como la clave exige autenticación en cada uso, se aprovecha el mismo desbloqueo si la plataforma lo permite, o se guarda con una segunda clave sin requisito de autenticación destinada solo a cifrar; decidirlo al implementar y dejarlo documentado aquí.

**Cerrar sesión**

`disable()` borra el texto cifrado y la clave; se limpia el token en memoria y se avisa al backend para invalidar el refresh token y el token de notificaciones push.

## Casos límite

| Situación | Comportamiento |
|-----------|----------------|
| Huella nueva registrada | `CredentialsInvalidated`: borrar lo guardado, pedir contraseña y ofrecer reactivar |
| Sin huellas registradas | No ofrecer la opción; indicar cómo registrar una |
| Demasiados intentos | `LockedOut`: ofrecer contraseña |
| El usuario cancela | Volver al formulario sin mensaje de error |
| Refresh token caducado o revocado | El backend responde 401 al renovar: borrar y pedir contraseña |
| Cuenta bloqueada por un administrador | El backend rechaza la renovación; mostrar el motivo que indique su código |
| Dispositivo sin hardware seguro | El Keystore sigue cifrando; no se trata como error |

## Pruebas

- `BiometricSession` tiene un fake en `:core:testing` que devuelve el resultado que la prueba configure. Los casos de uso de login y los ViewModels se prueban con él en JVM.
- El adaptador real (Keystore + `BiometricPrompt`) no se puede probar en JVM ni de forma fiable en emulador: se verifica a mano en un dispositivo físico, cubriendo cada fila de la tabla de casos límite.

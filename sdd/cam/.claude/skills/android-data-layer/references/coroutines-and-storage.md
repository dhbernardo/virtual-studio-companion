# Corrutinas, Flow y almacenamiento local

Código sin compilar; comprobar contra las versiones instaladas.

## Contenido

- [Seguridad para el hilo principal](#seguridad-para-el-hilo-principal)
- [Cancelación](#cancelación)
- [Scopes](#scopes)
- [Flow](#flow)
- [Trabajo en paralelo](#trabajo-en-paralelo)
- [DataStore](#datastore)
- [Caché local](#caché-local)
- [Trabajo en segundo plano](#trabajo-en-segundo-plano)

---

## Seguridad para el hilo principal

Cualquier función `suspend` se puede llamar desde el hilo principal sin bloquearlo. Quien hace el trabajo pesado cambia de dispatcher por dentro; quien llama no necesita saberlo.

```kotlin
internal class DataStoreSessionStore @Inject constructor(
    private val dataStore: DataStore<Preferences>,
    private val cipher: TokenCipher,
    private val dispatchers: DispatcherProvider,
) : SessionStore {

    override suspend fun save(session: Session) = withContext(dispatchers.io) {
        val encrypted = cipher.encrypt(session.refreshToken)
        dataStore.edit { preferences -> preferences[REFRESH_TOKEN] = encrypted }
        Unit
    }
}
```

| Dispatcher | Para |
|------------|------|
| `main` | Interfaz. Es el de `viewModelScope` |
| `io` | Red, disco, cifrado |
| `default` | Cálculo intensivo (ordenar o transformar listas grandes) |

- Las funciones `suspend` de Retrofit y de DataStore ya salen del hilo principal por su cuenta; `withContext` hace falta para trabajo bloqueante propio.
- El ViewModel no escribe `withContext(Dispatchers.IO)`: llama a la función y ya.
- Los dispatchers se inyectan con `DispatcherProvider` para poder sustituirlos en pruebas.

## Cancelación

La cancelación es cooperativa y viaja como `CancellationException`.

```kotlin
// MAL: se traga la cancelación; la corrutina sigue viva sin dueño
try {
    api.load()
} catch (e: Exception) {
    showError()
}

// BIEN
try {
    api.load()
} catch (cancellation: CancellationException) {
    throw cancellation
} catch (e: IOException) {
    showError()
}
```

- No usar `runCatching` alrededor de código suspendido: captura también la cancelación.
- Capturar tipos concretos (`IOException`, `HttpException`), no `Exception` ni `Throwable`.
- En bucles largos sin puntos de suspensión, llamar a `ensureActive()`.
- Limpieza que debe ejecutarse aunque se cancele: `withContext(NonCancellable) { ... }` dentro de un `finally`, y solo para eso.

## Scopes

| Scope | Vida | Uso |
|-------|------|-----|
| `viewModelScope` | El ViewModel | Casi todo lo que inicia una pantalla |
| `lifecycleScope` / `LaunchedEffect` | La pantalla o el composable | Recolectar, animar |
| Scope de aplicación inyectado | El proceso | Trabajo que debe terminar aunque se cierre la pantalla (guardar la sesión tras el login) |

```kotlin
@Qualifier
@Retention(AnnotationRetention.BINARY)
annotation class ApplicationScope

@Module
@InstallIn(SingletonComponent::class)
internal object CoroutinesModule {
    @Provides
    @Singleton
    @ApplicationScope
    fun provideApplicationScope(dispatchers: DispatcherProvider): CoroutineScope =
        CoroutineScope(SupervisorJob() + dispatchers.default)
}
```

- `GlobalScope` prohibido: no se puede cancelar ni sustituir en pruebas.
- Un repositorio no crea su propio `CoroutineScope`.
- Si el usuario sale de la pantalla a mitad de un pago, cancelar la corrutina solo abandona la respuesta: la petición ya enviada se completa en el backend. No hace falta un scope especial; al volver, la app consulta sus compras y muestra el estado real, y un reintento con la misma clave de idempotencia no cobra dos veces.

## Flow

Los repositorios exponen `Flow` frío; el ViewModel lo convierte en estado.

```kotlin
// Repositorio
override fun observeActive(): Flow<List<Event>> =
    cache.events.map { rows -> rows.map(EventRow::toDomain) }

// ViewModel
val uiState: StateFlow<EventListUiState> = observeActiveEvents()
    .map { events -> EventListUiState.Ready(events.map(Event::toCardUi).toImmutableList()) }
    .catch { emit(EventListUiState.Failed) }
    .stateIn(
        scope = viewModelScope,
        started = SharingStarted.WhileSubscribed(5_000),
        initialValue = EventListUiState.Loading,
    )
```

- `WhileSubscribed(5_000)` mantiene el flujo activo cinco segundos sin suscriptores: sobrevive a una rotación sin reiniciar la carga, y se detiene si la app pasa a segundo plano.
- `catch` solo atrapa errores de los operadores anteriores a él.
- `flowOn` para cambiar el dispatcher de lo que está antes, nunca `withContext` dentro de un `flow { }`.
- Combinar fuentes con `combine`; cambiar de fuente según un valor con `flatMapLatest` (búsquedas, filtros).
- Una función que devuelve `Flow` no es `suspend`.

## Trabajo en paralelo

```kotlin
suspend fun loadPurchaseOptions(eventId: EventId): AppResult<PurchaseOptions, EventFailure> =
    coroutineScope {
        val event = async { events.findById(eventId) }
        val held = async { orders.ticketsHeldBy(eventId) }
        // combinar ambos resultados
        combine(event.await(), held.await())
    }
```

- `coroutineScope` para concurrencia estructurada: si una rama falla, se cancelan las demás.
- `supervisorScope` cuando las ramas son independientes y una puede fallar sin arrastrar al resto.
- Nunca `async` sobre un scope externo desde una función `suspend`.

## DataStore

Preferences DataStore para pares clave-valor sencillos. Una sola instancia por archivo.

```kotlin
@Module
@InstallIn(SingletonComponent::class)
internal object DataStoreModule {
    @Provides
    @Singleton
    fun provideDataStore(@ApplicationContext context: Context): DataStore<Preferences> =
        PreferenceDataStoreFactory.create(
            produceFile = { context.preferencesDataStoreFile("session") },
        )
}

internal val BIOMETRIC_ENABLED = booleanPreferencesKey("biometric_enabled")
internal val ACCEPTED_TERMS_VERSION = intPreferencesKey("accepted_terms_version")

val biometricEnabled: Flow<Boolean> = dataStore.data
    .catch { error -> if (error is IOException) emit(emptyPreferences()) else throw error }
    .map { preferences -> preferences[BIOMETRIC_ENABLED] ?: false }
```

Qué se guarda:

| Dato | Dónde |
|------|-------|
| Token de acceso | Solo en memoria |
| Refresh token | DataStore, **cifrado** con una clave del Keystore |
| Preferencia de huella activada, preferencias de la interfaz | DataStore en claro |
| Token de notificaciones push | Se envía al backend; no hace falta guardarlo |
| Datos del medio de pago | En ningún sitio |
| Documentos de identidad y datos personales | No se guardan en el dispositivo; se piden al backend |

- `SharedPreferences` no se usa: bloquea el hilo y no informa de errores.
- Excluir el archivo de sesión de las copias de seguridad (ver `android-security`).

## Caché local

Solo donde mejora la experiencia sin arriesgar datos incorrectos.

- **Listados de catálogo**: se puede mostrar la última conocida mientras se actualiza. El repositorio expone `observeActive()` desde la caché y `refresh()` la renueva.
- **Compras, saldos y estado de pagos**: siempre del backend. Un dato de dinero mostrado desde una caché desactualizada es un problema de confianza.
- Empezar con caché en memoria dentro del repositorio. Añadir Room solo si hace falta persistencia entre arranques; en ese caso va en un adaptador `:core:database` con sus propias entidades y mapeadores.
- La cuenta regresiva y la disponibilidad que muestra la app son orientativas: el backend valida con su propia hora y su propio stock.

## Trabajo en segundo plano

- **Notificaciones push**: el servicio de mensajería (por ejemplo `FirebaseMessagingService`) en `:core:notifications`. Al recibir un token nuevo, se envía al backend mediante un puerto.
- **Trabajo diferible y garantizado** (reenviar al backend el token de notificaciones si falló): WorkManager, con restricción de red.
- La app **no** sondea el estado de un pago en segundo plano por su cuenta: al volver a primer plano consulta sus compras.

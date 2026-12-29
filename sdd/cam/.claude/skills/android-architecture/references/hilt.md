# Inyección de dependencias con Hilt

Código sin compilar; comprobar contra la versión de Hilt instalada.

## Contenido

- [Principios](#principios)
- [Punto de entrada](#punto-de-entrada)
- [Enlazar un puerto con su adaptador](#enlazar-un-puerto-con-su-adaptador)
- [Casos de uso](#casos-de-uso)
- [ViewModels](#viewmodels)
- [Dispatchers, reloj e identificadores](#dispatchers-reloj-e-identificadores)
- [Ámbitos](#ámbitos)
- [Pruebas](#pruebas)

---

## Principios

- El grafo se ensambla en `:app`; cada adaptador aporta su propio módulo Hilt.
- Se inyectan **puertos** (interfaces de `:core:model`), nunca clases concretas de un adaptador.
- Inyección por constructor siempre. `@Inject lateinit var` solo en clases que crea Android (`Activity`, `Service`).
- Hilt verifica el grafo al compilar: un puerto sin implementación es un error de compilación de `:app`.

## Punto de entrada

```kotlin
// app
@HiltAndroidApp
class MyApplication : Application()

@AndroidEntryPoint
class MainActivity : ComponentActivity() {
    override fun onCreate(savedInstanceState: Bundle?) {
        super.onCreate(savedInstanceState)
        enableEdgeToEdge()
        setContent {
            AppTheme {
                AppNavHost()
            }
        }
    }
}
```

## Enlazar un puerto con su adaptador

El puerto vive en `:core:model`; la implementación, `internal`, en el adaptador; el módulo Hilt del adaptador los une con `@Binds`.

```kotlin
// core/model
interface EventRepository {
    fun observeActive(): Flow<List<Event>>
    suspend fun findById(id: EventId): AppResult<Event, EventFailure>
}
```

```kotlin
// core/network
internal class RetrofitEventRepository @Inject constructor(
    private val api: EventsApi,
    private val dispatchers: DispatcherProvider,
) : EventRepository {
    // ...
}

@Module
@InstallIn(SingletonComponent::class)
internal abstract class NetworkBindingsModule {

    @Binds
    @Singleton
    abstract fun bindEventRepository(impl: RetrofitEventRepository): EventRepository
}

@Module
@InstallIn(SingletonComponent::class)
internal object NetworkProvidersModule {

    @Provides
    @Singleton
    fun provideEventsApi(retrofit: Retrofit): EventsApi = retrofit.create(EventsApi::class.java)
}
```

- `@Binds` para interfaz a implementación; `@Provides` para objetos que no se pueden construir con `@Inject` (Retrofit, OkHttp, DataStore).
- Cuando un puerto tiene varias implementaciones (por ejemplo, dos clientes OkHttp, con y sin autenticación), distinguirlas con un `@Qualifier` propio, no con `@Named("cadena")`.

## Casos de uso

Clases Kotlin puras en `:feature:<x>:domain`. `javax.inject.Inject` es la única anotación de inyección permitida ahí: es un artefacto JVM sin Android.

```kotlin
// feature/purchase/domain
class CreateOrderUseCase @Inject constructor(
    private val orders: OrderRepository,
    private val events: EventRepository,
    private val clock: Clock,
) {
    suspend operator fun invoke(command: CreateOrderCommand): AppResult<PendingOrder, CreateOrderFailure> {
        // ...
    }
}
```

- Un caso de uso, una operación, expuesta con `operator fun invoke`.
- Sin estado. Sin ámbito (`@Singleton` no hace falta).
- No crear un caso de uso que solo reenvía una llamada al repositorio sin añadir nada, salvo que la uniformidad de la feature lo justifique.

## ViewModels

```kotlin
// feature/purchase/presentation
@HiltViewModel
class PurchaseViewModel @Inject constructor(
    savedStateHandle: SavedStateHandle,
    private val createOrder: CreateOrderUseCase,
    private val payOrder: PayOrderUseCase,
) : ViewModel() {
    // ...
}

@Composable
fun PurchaseRoute(
    onPurchaseCompleted: (OrderId) -> Unit,
    viewModel: PurchaseViewModel = hiltViewModel(),
) {
    // ...
}
```

El ViewModel depende de casos de uso, no de repositorios ni de `Context`.

## Dispatchers, reloj e identificadores

Se inyectan para poder sustituirlos en las pruebas. Las interfaces viven en `:core:common` y `:core:model`; las implementaciones reales, en `:app`.

```kotlin
// core/common
interface DispatcherProvider {
    val main: CoroutineDispatcher
    val io: CoroutineDispatcher
    val default: CoroutineDispatcher
}

// core/model
fun interface Clock {
    fun now(): Instant
}

fun interface IdGenerator {
    fun newId(): String
}
```

```kotlin
// app
@Module
@InstallIn(SingletonComponent::class)
internal object AppModule {

    @Provides
    @Singleton
    fun provideDispatchers(): DispatcherProvider = object : DispatcherProvider {
        override val main = Dispatchers.Main
        override val io = Dispatchers.IO
        override val default = Dispatchers.Default
    }

    @Provides
    fun provideClock(): Clock = Clock { Instant.now() }

    @Provides
    fun provideIdGenerator(): IdGenerator = IdGenerator { UUID.randomUUID().toString() }
}
```

`IdGenerator` es quien produce el UUID de `Idempotency-Key` para cada intento de compra.

## Ámbitos

| Ámbito | Para |
|--------|------|
| `@Singleton` (`SingletonComponent`) | Retrofit, OkHttp, DataStore, repositorios con caché, almacén de sesión |
| Sin ámbito | Casos de uso, mapeadores, cualquier cosa sin estado |
| `ViewModelComponent` | Dependencias que deben vivir lo que el ViewModel |
| `ActivityRetainedComponent` | Estado compartido entre pantallas de un mismo flujo que debe sobrevivir a la rotación |

Un ámbito más largo de lo necesario retiene memoria y esconde estado compartido. Poner ámbito solo cuando la instancia tiene estado o es cara de crear.

## Pruebas

- **Casos de uso y ViewModels**: sin Hilt. Se construyen a mano con fakes de `:core:testing`. Es más rápido y más claro.
- **Pruebas instrumentadas de un flujo**: `@HiltAndroidTest` con `@TestInstallIn` para sustituir el módulo de red por uno con fakes.

```kotlin
@Module
@TestInstallIn(components = [SingletonComponent::class], replaces = [NetworkBindingsModule::class])
internal abstract class FakeNetworkModule {
    @Binds
    abstract fun bindEventRepository(fake: FakeEventRepository): EventRepository
}
```

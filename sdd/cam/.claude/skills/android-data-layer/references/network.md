# Red: Retrofit, DTOs, repositorios e interceptores

Código sin compilar; comprobar contra las versiones instaladas de Retrofit, OkHttp y kotlinx.serialization. Todo vive en `:core:network` y es `internal`, salvo los módulos Hilt.

## Contenido

- [Servicio Retrofit](#servicio-retrofit)
- [DTOs y mapeadores](#dtos-y-mapeadores)
- [Llamada segura y errores](#llamada-segura-y-errores)
- [Repositorio](#repositorio)
- [Configuración de OkHttp y Retrofit](#configuración-de-okhttp-y-retrofit)
- [Autenticación y rotación del refresh token](#autenticación-y-rotación-del-refresh-token)
- [Pruebas con MockWebServer](#pruebas-con-mockwebserver)

---

## Servicio Retrofit

Una interfaz por recurso. Funciones `suspend` que devuelven el DTO directamente.

```kotlin
internal interface OrdersApi {

    @POST("orders")
    suspend fun create(
        @Header("Idempotency-Key") idempotencyKey: String,
        @Body body: CreateOrderRequestDto,
    ): PendingOrderDto

    @POST("orders/{id}/payment")
    suspend fun pay(
        @Path("id") orderId: String,
        @Header("Idempotency-Key") idempotencyKey: String,
        @Body body: PayOrderRequestDto,
    ): PaidOrderDto

    @GET("orders")
    suspend fun list(@Query("page") page: Int): PageDto<OrderDto>
}
```

Las rutas y los nombres de campos son ilustrativos: usar los del contrato de la API.

## DTOs y mapeadores

Los DTO reflejan el JSON; los mapeadores convierten y validan.

```kotlin
@Serializable
internal data class CreateOrderRequestDto(
    val eventId: String,
    val quantity: Int,
)

@Serializable
internal data class PendingOrderDto(
    val orderId: String,
    val totalCents: Long,
)

@Serializable
internal data class EventDto(
    val id: String,
    val title: String,
    val status: String,
    val priceCents: Long,
    val stockType: String,
    val maxTickets: Int? = null,
    val ticketsSold: Int = 0,
    val closesAt: String,
    val maxPerOrder: Int,
    val maxPerUser: Int,
)

internal fun PendingOrderDto.toDomain(): PendingOrder =
    PendingOrder(id = OrderId(orderId), total = Cents(totalCents))

internal fun EventDto.toDomain(): Event = Event(
    id = EventId(id),
    title = title,
    status = status.toEventStatus(),
    price = Cents(priceCents),
    stock = when (stockType) {
        "capped" -> Stock.Capped(maxTickets = requireNotNull(maxTickets), sold = ticketsSold)
        else -> Stock.Unlimited
    },
    closesAt = Instant.parse(closesAt),
    maxPerOrder = maxPerOrder,
    maxPerUser = maxPerUser,
)

private fun String.toEventStatus(): EventStatus = when (this) {
    "draft" -> EventStatus.Draft
    "published" -> EventStatus.Published
    "closed" -> EventStatus.Closed
    "finished" -> EventStatus.Finished
    "cancelled" -> EventStatus.Cancelled
    else -> throw SerializationException("Estado de evento desconocido: $this")
}
```

- Los estados viajan como texto y se convierten a mano: un valor desconocido se trata como respuesta inválida (acaba en `Unknown`) en lugar de romper con una excepción sin control.
- Campos opcionales con valor por defecto; `ignoreUnknownKeys` tolera campos nuevos.
- Ningún DTO sale de `:core:network`.

## Llamada segura y errores

Un único punto convierte cualquier fallo de red en un valor.

```kotlin
@Serializable
internal data class ApiErrorDto(
    val statusCode: Int,
    val code: String,
)

internal sealed interface ApiFailure {
    data class Http(val status: Int, val code: String?) : ApiFailure
    data object Network : ApiFailure
    data object InvalidResponse : ApiFailure
}

internal class SafeApiCaller @Inject constructor(
    private val json: Json,
    private val dispatchers: DispatcherProvider,
) {
    suspend fun <T> call(block: suspend () -> T): AppResult<T, ApiFailure> = withContext(dispatchers.io) {
        try {
            AppResult.Success(block())
        } catch (cancellation: CancellationException) {
            throw cancellation
        } catch (http: HttpException) {
            AppResult.Failure(ApiFailure.Http(http.code(), http.errorCode()))
        } catch (_: IOException) {
            AppResult.Failure(ApiFailure.Network)
        } catch (_: SerializationException) {
            AppResult.Failure(ApiFailure.InvalidResponse)
        }
    }

    private fun HttpException.errorCode(): String? = try {
        response()?.errorBody()?.string()?.let { json.decodeFromString<ApiErrorDto>(it).code }
    } catch (_: SerializationException) {
        null
    } catch (_: IOException) {
        null
    }
}
```

- `CancellationException` se relanza siempre: tragársela rompe la cancelación de corrutinas y deja trabajo huérfano.
- No hay un `catch (e: Exception)` general: un error inesperado debe aparecer en los informes de fallos, no quedar disfrazado de "sin conexión".
- El cuerpo del error puede no ser el del backend (un proxy, un 502): si no se puede leer, `code` es `null`.

## Repositorio

Implementa el puerto y traduce `ApiFailure` al fallo de dominio de cada operación.

```kotlin
internal class RetrofitOrderRepository @Inject constructor(
    private val api: OrdersApi,
    private val caller: SafeApiCaller,
) : OrderRepository {

    override suspend fun create(
        eventId: EventId,
        quantity: Int,
        idempotencyKey: String,
    ): AppResult<PendingOrder, CreateOrderFailure> =
        caller.call { api.create(idempotencyKey, CreateOrderRequestDto(eventId.value, quantity)).toDomain() }
            .mapError { it.toCreateOrderFailure() }

    // pay(...) y ticketsHeldBy(...) siguen el mismo patrón
}

private fun ApiFailure.toCreateOrderFailure(): CreateOrderFailure = when (this) {
    ApiFailure.Network -> CreateOrderFailure.Network
    ApiFailure.InvalidResponse -> CreateOrderFailure.Unknown
    is ApiFailure.Http -> when (code) {
        "event-not-on-sale" -> CreateOrderFailure.EventNotOnSale
        "sold-out" -> CreateOrderFailure.SoldOut
        "user-limit-exceeded" -> CreateOrderFailure.UserLimitExceeded(remaining = 0)
        "email-not-verified" -> CreateOrderFailure.EmailNotVerified
        "terms-acceptance-pending" -> CreateOrderFailure.TermsAcceptancePending
        "idempotency-in-progress" -> CreateOrderFailure.InProgress
        else -> CreateOrderFailure.Unknown
    }
}
```

- Se decide por `code`, no por el número HTTP: varios fallos de negocio comparten 409 o 422.
- Un código que la app no conoce es `Unknown`: una versión antigua de la app sigue funcionando cuando el backend añade un error nuevo.
- Los códigos son ilustrativos; usar los que define el backend.

## Configuración de OkHttp y Retrofit

```kotlin
@Module
@InstallIn(SingletonComponent::class)
internal object NetworkModule {

    @Provides
    @Singleton
    fun provideJson(): Json = Json {
        ignoreUnknownKeys = true
        explicitNulls = false
    }

    @Provides
    @Singleton
    fun provideOkHttpClient(
        authInterceptor: AuthInterceptor,
        tokenAuthenticator: TokenAuthenticator,
    ): OkHttpClient = OkHttpClient.Builder()
        .connectTimeout(15, TimeUnit.SECONDS)
        .readTimeout(30, TimeUnit.SECONDS)
        .writeTimeout(30, TimeUnit.SECONDS)
        .addInterceptor(authInterceptor)
        .authenticator(tokenAuthenticator)
        .apply {
            if (BuildConfig.DEBUG) {
                addInterceptor(
                    HttpLoggingInterceptor().apply {
                        level = HttpLoggingInterceptor.Level.BASIC
                        redactHeader("Authorization")
                    },
                )
            }
        }
        .build()

    @Provides
    @Singleton
    fun provideRetrofit(client: OkHttpClient, json: Json): Retrofit = Retrofit.Builder()
        .baseUrl(BuildConfig.API_BASE_URL)
        .client(client)
        .addConverterFactory(json.asConverterFactory("application/json".toMediaType()))
        .build()

    @Provides
    @Singleton
    fun provideOrdersApi(retrofit: Retrofit): OrdersApi = retrofit.create(OrdersApi::class.java)
}
```

- Nivel `BASIC` (método, URL, código): nunca `BODY`, que volcaría contraseñas, datos personales y datos de pago.
- El registro solo existe en debug.
- `API_BASE_URL` es un campo de `BuildConfig` por variante; siempre `https://`.
- El cliente que llama a un servicio de terceros (por ejemplo, la pasarela de pago) es otro, derivado con `newBuilder()` y **sin** el interceptor de autenticación: el token del backend no debe salir hacia un tercero.

## Autenticación y rotación del refresh token

```kotlin
internal class AuthInterceptor @Inject constructor(
    private val tokens: AccessTokenHolder,
) : Interceptor {
    override fun intercept(chain: Interceptor.Chain): Response {
        val token = tokens.current() ?: return chain.proceed(chain.request())
        return chain.proceed(
            chain.request().newBuilder().header("Authorization", "Bearer $token").build(),
        )
    }
}

internal class TokenAuthenticator @Inject constructor(
    private val tokens: AccessTokenHolder,
    private val refresher: Lazy<TokenRefresher>,
) : Authenticator {

    override fun authenticate(route: Route?, response: Response): Request? {
        if (response.priorResponse != null) return null // Ya se reintentó una vez

        val failedToken = response.request.header("Authorization")?.removePrefix("Bearer ")

        val newToken = synchronized(this) {
            val current = tokens.current()
            // Otra petición ya renovó el token mientras esta esperaba
            if (current != null && current != failedToken) {
                current
            } else {
                runBlocking { refresher.get().refresh() }
            }
        } ?: return null

        return response.request.newBuilder().header("Authorization", "Bearer $newToken").build()
    }
}
```

- `AccessTokenHolder` guarda el token de acceso **solo en memoria**.
- `TokenRefresher` usa un cliente sin autenticador (para no entrar en bucle), envía el refresh token y guarda el par nuevo. El refresh token es **rotativo**: cada renovación invalida el anterior, por eso la sección crítica garantiza una sola renovación aunque fallen varias peticiones a la vez.
- Si la renovación falla, `refresh()` devuelve `null`, se borra la sesión y la app vuelve al login.
- `runBlocking` es aceptable aquí: el `Authenticator` ya se ejecuta en un hilo de OkHttp, no en el principal.
- `Lazy` rompe el ciclo de dependencias entre el cliente y quien renueva.
- El refresh token cifrado y el desbloqueo con huella están en `android-security`.

## Pruebas con MockWebServer

En `src/test`, sin dispositivo. Se prueba el adaptador real contra respuestas simuladas.

```kotlin
class RetrofitOrderRepositoryTest {
    private val server = MockWebServer()
    private val json = Json { ignoreUnknownKeys = true }
    private lateinit var repository: RetrofitOrderRepository

    @Before
    fun setUp() {
        server.start()
        val api = Retrofit.Builder()
            .baseUrl(server.url("/"))
            .addConverterFactory(json.asConverterFactory("application/json".toMediaType()))
            .build()
            .create(OrdersApi::class.java)
        val dispatchers = TestDispatcherProvider(UnconfinedTestDispatcher())
        repository = RetrofitOrderRepository(api, SafeApiCaller(json, dispatchers))
    }

    @After
    fun tearDown() = server.shutdown()

    @Test
    fun `crear una orden envia la clave de idempotencia y devuelve el total en centimos`() = runTest {
        server.enqueue(MockResponse().setBody("""{"orderId":"o-1","totalCents":1500}"""))

        val result = repository.create(EventId("r-1"), quantity = 3, idempotencyKey = "key-1")

        assertEquals(AppResult.Success(PendingOrder(OrderId("o-1"), Cents(1500))), result)
        assertEquals("key-1", server.takeRequest().getHeader("Idempotency-Key"))
    }

    @Test
    fun `traduce el codigo de error del backend`() = runTest {
        server.enqueue(
            MockResponse().setResponseCode(409).setBody("""{"statusCode":409,"code":"sold-out"}"""),
        )

        val result = repository.create(EventId("r-1"), quantity = 1, idempotencyKey = "key-1")

        assertEquals(AppResult.Failure(CreateOrderFailure.SoldOut), result)
    }

    @Test
    fun `un codigo desconocido no rompe la app`() = runTest {
        server.enqueue(
            MockResponse().setResponseCode(422).setBody("""{"statusCode":422,"code":"algo-nuevo"}"""),
        )

        val result = repository.create(EventId("r-1"), quantity = 1, idempotencyKey = "key-1")

        assertEquals(AppResult.Failure(CreateOrderFailure.Unknown), result)
    }

    @Test
    fun `sin conexion devuelve fallo de red`() = runTest {
        server.shutdown()

        val result = repository.create(EventId("r-1"), quantity = 1, idempotencyKey = "key-1")

        assertEquals(AppResult.Failure(CreateOrderFailure.Network), result)
    }
}
```

Casos mínimos por adaptador: respuesta correcta, cada código de error que la interfaz distingue, código desconocido, JSON inválido y sin red.

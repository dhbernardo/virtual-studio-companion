# Estrategia de pruebas

Código sin compilar; comprobar contra las versiones instaladas.

## Contenido

- [Qué se prueba y dónde](#qué-se-prueba-y-dónde)
- [Fakes en core:testing](#fakes-en-coretesting)
- [Probar un caso de uso](#probar-un-caso-de-uso)
- [Corrutinas en pruebas](#corrutinas-en-pruebas)
- [Reglas](#reglas)

---

## Qué se prueba y dónde

| Nivel | Qué | Dónde | Con qué |
|-------|-----|-------|---------|
| Dominio | Reglas puras, casos de uso | `:core:model`, `:feature:*:domain` en `src/test` | JUnit + fakes. Sin Android |
| Presentación | ViewModel: intents producen estados y efectos | `:feature:*:presentation` en `src/test` | JUnit + fakes + Turbine |
| Adaptadores | Mapeo DTO a dominio, códigos de error, interceptores | `:core:network` en `src/test` | MockWebServer |
| Adaptadores de plataforma | DataStore, Keystore | `src/androidTest` | Dispositivo o emulador |
| Interfaz | Pantallas críticas: compra, login | `src/androidTest` | Compose UI Test |

La mayor parte de las pruebas son de dominio y de presentación: corren en JVM en segundos. Las instrumentadas se reservan para lo que de verdad necesita Android.

`src/test` corre en la JVM del equipo, sin SDK de Android. `src/androidTest` corre en dispositivo.

## Fakes en core:testing

Un fake implementa el puerto completo, guarda estado en memoria y ofrece ayudas para preparar el escenario. No se usan librerías de mocks para los puertos propios.

```kotlin
// core/testing
class FakeEventRepository : EventRepository {
    private val events = MutableStateFlow<List<Event>>(emptyList())
    var failure: EventFailure? = null

    fun setEvents(vararg items: Event) {
        events.value = items.toList()
    }

    override fun observeActive(): Flow<List<Event>> = events

    override suspend fun findById(id: EventId): AppResult<Event, EventFailure> {
        failure?.let { return AppResult.Failure(it) }
        val event = events.value.firstOrNull { it.id == id }
        return if (event != null) AppResult.Success(event) else AppResult.Failure(EventFailure.NotFound)
    }
}

class FixedClock(var instant: Instant) : Clock {
    override fun now(): Instant = instant
}

class SequentialIdGenerator : IdGenerator {
    private var next = 1
    override fun newId(): String = "id-${next++}"
}
```

Datos de ejemplo con valores por defecto, para que cada prueba declare solo lo que le importa:

```kotlin
fun anEvent(
    id: EventId = EventId("event-1"),
    status: EventStatus = EventStatus.Published,
    price: Cents = Cents(500),
    closesAt: Instant = Instant.parse("2026-10-31T23:00:00Z"),
    maxPerOrder: Int = 10,
    maxPerUser: Int = 20,
): Event = Event(id, "Concierto", status, price, closesAt, maxPerOrder, maxPerUser)
```

## Probar un caso de uso

```kotlin
class CreateOrderUseCaseTest {
    private val events = FakeEventRepository()
    private val orders = FakeOrderRepository()
    private val clock = FixedClock(Instant.parse("2026-10-10T15:00:00Z"))
    private val createOrder = CreateOrderUseCase(orders, events, clock)

    @Test
    fun `rechaza la compra cuando supera el tope por usuario`() = runTest {
        events.setEvents(anEvent(maxPerUser = 20))
        orders.ticketsAlreadyHeld = 18

        val result = createOrder(aCreateOrderCommand(quantity = 3))

        assertEquals(AppResult.Failure(CreateOrderFailure.UserLimitExceeded(remaining = 2)), result)
        assertTrue(orders.saved.isEmpty())
    }

    @Test
    fun `rechaza la compra cuando el evento ya cerro`() = runTest {
        events.setEvents(anEvent(closesAt = Instant.parse("2026-10-10T14:59:00Z")))

        val result = createOrder(aCreateOrderCommand())

        assertEquals(AppResult.Failure(CreateOrderFailure.EventNotOnSale), result)
    }
}
```

## Corrutinas en pruebas

- `runTest` para todo código suspendido: el tiempo es virtual y los `delay` no esperan.
- Sustituir `Dispatchers.Main` con una regla, y pasar un `DispatcherProvider` de prueba a quien lo necesite.

```kotlin
// core/testing
class MainDispatcherRule(
    val dispatcher: TestDispatcher = UnconfinedTestDispatcher(),
) : TestWatcher() {
    override fun starting(description: Description) = Dispatchers.setMain(dispatcher)
    override fun finished(description: Description) = Dispatchers.resetMain()
}

class TestDispatcherProvider(dispatcher: CoroutineDispatcher) : DispatcherProvider {
    override val main = dispatcher
    override val io = dispatcher
    override val default = dispatcher
}
```

- Para comprobar emisiones de un `Flow` o `StateFlow`, Turbine: `flow.test { assertEquals(..., awaitItem()) }`.
- Las pruebas de ViewModel están en el skill `android-mvi-compose`.

## Reglas

- Nombres de prueba en español entre comillas invertidas, describiendo la regla: `` `no asigna tickets si el pago falla` ``.
- Estructura preparar, ejecutar, comprobar, separada por líneas en blanco.
- Una prueba comprueba un comportamiento. Si necesita muchos `assert` sobre cosas distintas, son varias pruebas.
- Cada regla de negocio que la app aplica (límites, estados, validaciones, condiciones aceptadas) tiene su prueba.
- No se prueba el framework (que Retrofit serializa, que Compose pinta) ni los fakes.
- Una prueba que falla de forma intermitente se arregla o se borra; no se reintenta.

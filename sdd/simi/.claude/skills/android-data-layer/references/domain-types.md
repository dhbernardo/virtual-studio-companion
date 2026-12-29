# Tipos de dominio, AppResult, puertos y casos de uso

Código sin compilar. Todo lo de este archivo es Kotlin puro: vive en `:core:common`, `:core:model` y `:feature:*:domain`.

## Contenido

- [AppResult](#appresult)
- [Value classes](#value-classes)
- [Entidades y estados](#entidades-y-estados)
- [Fallos](#fallos)
- [Puertos](#puertos)
- [Casos de uso](#casos-de-uso)

---

## AppResult

`:core:common`. Representa el resultado de una operación que puede fallar de formas esperables.

```kotlin
sealed interface AppResult<out T, out E> {
    data class Success<out T>(val data: T) : AppResult<T, Nothing>
    data class Failure<out E>(val error: E) : AppResult<Nothing, E>
}

inline fun <T, E, R> AppResult<T, E>.map(transform: (T) -> R): AppResult<R, E> = when (this) {
    is AppResult.Success -> AppResult.Success(transform(data))
    is AppResult.Failure -> this
}

inline fun <T, E, F> AppResult<T, E>.mapError(transform: (E) -> F): AppResult<T, F> = when (this) {
    is AppResult.Success -> this
    is AppResult.Failure -> AppResult.Failure(transform(error))
}

inline fun <T, E, R> AppResult<T, E>.flatMap(transform: (T) -> AppResult<R, E>): AppResult<R, E> =
    when (this) {
        is AppResult.Success -> transform(data)
        is AppResult.Failure -> this
    }

fun <T, E> AppResult<T, E>.getOrNull(): T? = (this as? AppResult.Success)?.data
```

- No usar `kotlin.Result`: su error es siempre `Throwable`, y aquí el error es un tipo de dominio que el `when` puede agotar.
- Las excepciones quedan para errores de programación (un invariante roto). Un evento cerrado o un pago rechazado son resultados, no excepciones.

## Value classes

`:core:model`. Evitan mezclar valores que en memoria son todos `String` o `Long`, sin coste en ejecución.

```kotlin
@JvmInline
value class EventId(val value: String)

@JvmInline
value class OrderId(val value: String)

@JvmInline
value class UserId(val value: String)

@JvmInline
value class Cents(val value: Long) : Comparable<Cents> {
    init {
        require(value >= 0) { "Monto negativo: $value" }
    }

    operator fun plus(other: Cents): Cents = Cents(value + other.value)
    operator fun times(quantity: Int): Cents = Cents(value * quantity)
    override fun compareTo(other: Cents): Int = value.compareTo(other.value)
}

@JvmInline
value class NationalId private constructor(val value: String) {
    companion object {
        fun parse(input: String): NationalId? = input.takeIf { it.length == 8 && it.all(Char::isDigit) }?.let(::NationalId)
    }
}
```

- `Cents` no tiene división ni multiplicación por decimales. El formato como moneda es solo de presentación.
- Un constructor privado con `parse` garantiza que no existe un `NationalId` inválido.

## Entidades y estados

```kotlin
enum class EventStatus { Draft, Published, Closed, Finished, Cancelled }

sealed interface Stock {
    data object Unlimited : Stock
    data class Capped(val maxTickets: Int, val sold: Int) : Stock {
        val available: Int get() = (maxTickets - sold).coerceAtLeast(0)
    }
}

data class Event(
    val id: EventId,
    val title: String,
    val status: EventStatus,
    val price: Cents,
    val stock: Stock,
    val closesAt: Instant,
    val maxPerOrder: Int,
    val maxPerUser: Int,
)

enum class OrderStatus { Pending, Paid, Failed, Expired }

enum class TicketStatus { Active, Used, Cancelled }
```

- Todo `val`. Para modificar, `copy`.
- `Stock` es sellado: un evento ilimitado no tiene `maxTickets`, y el compilador lo sabe.
- `Instant` de `java.time` está disponible desde API 26; con un mínimo inferior, activar el desugaring de la biblioteca base.
- Un `when` sobre un `enum` o un tipo sellado va **sin `else`**: añadir un estado nuevo deja de compilar donde falte tratarlo.

## Fallos

Un tipo sellado por operación, con los casos que la interfaz necesita distinguir.

```kotlin
sealed interface CreateOrderFailure {
    data object EventNotOnSale : CreateOrderFailure
    data object SoldOut : CreateOrderFailure
    data class UserLimitExceeded(val remaining: Int) : CreateOrderFailure
    data object EmailNotVerified : CreateOrderFailure
    data object TermsAcceptancePending : CreateOrderFailure
    data object InProgress : CreateOrderFailure
    data object Network : CreateOrderFailure
    data object Unknown : CreateOrderFailure
}
```

`Network` y `Unknown` aparecen en casi todos; lo demás es propio de cada operación.

## Puertos

`:core:model`. Nombrados por rol; sin tipos de red ni de Android.

```kotlin
interface EventRepository {
    fun observeActive(): Flow<List<Event>>
    suspend fun refresh(): AppResult<Unit, EventFailure>
    suspend fun findById(id: EventId): AppResult<Event, EventFailure>
}

interface OrderRepository {
    suspend fun ticketsHeldBy(eventId: EventId): AppResult<Int, OrderFailure>

    suspend fun create(
        eventId: EventId,
        quantity: Int,
        idempotencyKey: String,
    ): AppResult<PendingOrder, CreateOrderFailure>

    suspend fun pay(
        orderId: OrderId,
        paymentToken: PaymentToken,
        idempotencyKey: String,
    ): AppResult<PaidOrder, PayOrderFailure>
}

interface PaymentTokenizer {
    suspend fun tokenize(phone: String, approvalCode: String, amount: Cents): AppResult<PaymentToken, TokenizeFailure>
}

interface SessionStore {
    val session: Flow<Session?>
    suspend fun save(session: Session)
    suspend fun clear()
}
```

- `Flow` para lo que se observa; `suspend` + `AppResult` para lo puntual.
- Un puerto expone solo lo que algún caso de uso necesita. No hay repositorios genéricos `Repository<T>`.

## Casos de uso

`:feature:<x>:domain`. Una operación por clase, con `operator fun invoke`.

```kotlin
class PurchaseTicketsUseCase @Inject constructor(
    private val orders: OrderRepository,
    private val tokenizer: PaymentTokenizer,
) {
    suspend operator fun invoke(command: PurchaseCommand): AppResult<PaidOrder, PurchaseFailure> {
        val order = when (val created = orders.create(command.eventId, command.quantity, command.idempotencyKey)) {
            is AppResult.Success -> created.data
            is AppResult.Failure -> return AppResult.Failure(PurchaseFailure.Order(created.error))
        }

        val token = when (val tokenized = tokenizer.tokenize(command.walletPhone, command.approvalCode, order.total)) {
            is AppResult.Success -> tokenized.data
            is AppResult.Failure -> return AppResult.Failure(PurchaseFailure.Tokenize(tokenized.error))
        }

        return orders.pay(order.id, token, command.idempotencyKey)
            .mapError { PurchaseFailure.Payment(it) }
    }
}
```

- El monto que se tokeniza es el que **devuelve el backend** (`order.total`), no uno calculado en la app.
- La misma `idempotencyKey` acompaña la creación y el pago del mismo intento.
- Las reglas que la app aplica como ayuda (límite del selector de cantidad) son funciones puras del dominio, con su prueba:

```kotlin
fun maxPurchasableQuantity(event: Event, alreadyHeld: Int): Int {
    val byUser = (event.maxPerUser - alreadyHeld).coerceAtLeast(0)
    val byStock = when (val stock = event.stock) {
        Stock.Unlimited -> Int.MAX_VALUE
        is Stock.Capped -> stock.available
    }
    return minOf(event.maxPerOrder, byUser, byStock)
}

fun isAdult(birthDate: LocalDate, today: LocalDate): Boolean =
    !birthDate.plusYears(18).isAfter(today)
```

`today` llega por parámetro (del puerto `Clock`): la regla es determinista y se prueba con fechas fijas.

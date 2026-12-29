# Contrato MVI, ViewModel, Route y Screen

Ejemplo completo sobre la pantalla de compra de tickets. Código sin compilar; ajustar imports y comprobar contra las versiones instaladas.

## Contenido

- [Contrato](#contrato)
- [ViewModel](#viewmodel)
- [Route](#route)
- [Screen](#screen)
- [Navegación de la feature](#navegación-de-la-feature)
- [Pruebas del ViewModel](#pruebas-del-viewmodel)
- [Errores frecuentes](#errores-frecuentes)

---

## Contrato

`PurchaseContract.kt`

```kotlin
@Immutable
data class PurchaseUiState(
    val event: EventSummaryUi? = null,
    val quantity: Int = 1,
    val maxQuantity: Int = 1,
    val termsAccepted: Boolean = false,
    val walletPhone: String = "",
    val approvalCode: String = "",
    val payment: PaymentUiState = PaymentUiState.Idle,
) {
    val total: Cents
        get() = Cents((event?.price?.value ?: 0L) * quantity)

    val canDecrease: Boolean get() = quantity > 1
    val canIncrease: Boolean get() = quantity < maxQuantity

    val canPay: Boolean
        get() = event != null &&
            termsAccepted &&
            walletPhone.length == 9 &&
            approvalCode.length == 6 &&
            payment !is PaymentUiState.Processing
}

@Immutable
data class EventSummaryUi(
    val id: EventId,
    val title: String,
    val price: Cents,
)

@Immutable
sealed interface PaymentUiState {
    data object Idle : PaymentUiState
    data object Processing : PaymentUiState
    data class Failed(val error: PaymentError) : PaymentUiState
    data class Succeeded(val ticketNumbers: ImmutableList<Int>) : PaymentUiState
}

enum class PaymentError { Declined, EventClosed, SoldOut, UserLimitExceeded, Network, Unknown }

sealed interface PurchaseUiIntent {
    data object QuantityIncreased : PurchaseUiIntent
    data object QuantityDecreased : PurchaseUiIntent
    data class TermsToggled(val accepted: Boolean) : PurchaseUiIntent
    data class WalletPhoneChanged(val value: String) : PurchaseUiIntent
    data class ApprovalCodeChanged(val value: String) : PurchaseUiIntent
    data object PayClicked : PurchaseUiIntent
    data object TermsLinkClicked : PurchaseUiIntent
    data object DoneClicked : PurchaseUiIntent
}

sealed interface PurchaseUiEffect {
    data object OpenTerms : PurchaseUiEffect
    data class NavigateToOrder(val orderId: OrderId) : PurchaseUiEffect
}
```

- `canPay`, `total` y los límites del selector se **derivan**: no hay que acordarse de actualizarlos.
- `PaymentUiState` es sellado: no puede estar a la vez procesando y con error.
- `PaymentError` es un tipo; el texto lo pone la pantalla.
- `@Immutable` promete a Compose que la instancia no cambia. Con el modo de omisión fuerte del compilador de Compose casi nunca es imprescindible, pero documenta la intención y protege si una propiedad deja de ser estable. Los intents y efectos no la necesitan.

## ViewModel

`PurchaseViewModel.kt`

```kotlin
@HiltViewModel
class PurchaseViewModel @Inject constructor(
    savedStateHandle: SavedStateHandle,
    private val loadPurchaseOptions: LoadPurchaseOptionsUseCase,
    private val purchaseTickets: PurchaseTicketsUseCase,
    private val idGenerator: IdGenerator,
) : ViewModel() {

    private val eventId = EventId(savedStateHandle.toRoute<PurchaseRoute>().eventId)

    private val _uiState = MutableStateFlow(PurchaseUiState())
    val uiState: StateFlow<PurchaseUiState> = _uiState.asStateFlow()

    private val _effects = Channel<PurchaseUiEffect>(Channel.BUFFERED)
    val effects: Flow<PurchaseUiEffect> = _effects.receiveAsFlow()

    // Una clave por intento de compra; cambia si cambia la cantidad
    private var idempotencyKey = idGenerator.newId()
    private var lastOrderId: OrderId? = null

    init {
        viewModelScope.launch {
            when (val result = loadPurchaseOptions(eventId)) {
                is AppResult.Success -> _uiState.update {
                    it.copy(
                        event = result.data.event.toUi(),
                        maxQuantity = result.data.maxQuantity,
                    )
                }
                is AppResult.Failure -> _uiState.update {
                    it.copy(payment = PaymentUiState.Failed(result.error.toPaymentError()))
                }
            }
        }
    }

    fun onIntent(intent: PurchaseUiIntent) {
        when (intent) {
            PurchaseUiIntent.QuantityIncreased -> changeQuantity(+1)
            PurchaseUiIntent.QuantityDecreased -> changeQuantity(-1)
            is PurchaseUiIntent.TermsToggled ->
                _uiState.update { it.copy(termsAccepted = intent.accepted) }
            is PurchaseUiIntent.WalletPhoneChanged ->
                _uiState.update { it.copy(walletPhone = intent.value.filter(Char::isDigit).take(9)) }
            is PurchaseUiIntent.ApprovalCodeChanged ->
                _uiState.update { it.copy(approvalCode = intent.value.filter(Char::isDigit).take(6)) }
            PurchaseUiIntent.PayClicked -> pay()
            PurchaseUiIntent.TermsLinkClicked -> send(PurchaseUiEffect.OpenTerms)
            PurchaseUiIntent.DoneClicked -> lastOrderId?.let { send(PurchaseUiEffect.NavigateToOrder(it)) }
        }
    }

    private fun changeQuantity(delta: Int) {
        val current = _uiState.value
        val updated = (current.quantity + delta).coerceIn(1, current.maxQuantity)
        if (updated == current.quantity) return
        idempotencyKey = idGenerator.newId()
        _uiState.update { it.copy(quantity = updated, payment = PaymentUiState.Idle) }
    }

    private fun pay() {
        val state = _uiState.value
        if (!state.canPay) return // Doble toque o formulario incompleto

        _uiState.update { it.copy(payment = PaymentUiState.Processing) }
        viewModelScope.launch {
            val result = purchaseTickets(
                PurchaseCommand(
                    eventId = eventId,
                    quantity = state.quantity,
                    walletPhone = state.walletPhone,
                    approvalCode = state.approvalCode,
                    idempotencyKey = idempotencyKey,
                ),
            )
            when (result) {
                is AppResult.Success -> {
                    lastOrderId = result.data.orderId
                    _uiState.update {
                        it.copy(
                            approvalCode = "",
                            payment = PaymentUiState.Succeeded(result.data.ticketNumbers.toImmutableList()),
                        )
                    }
                }
                is AppResult.Failure -> _uiState.update {
                    it.copy(payment = PaymentUiState.Failed(result.error.toPaymentError()))
                }
            }
        }
    }

    private fun send(effect: PurchaseUiEffect) {
        viewModelScope.launch { _effects.send(effect) }
    }
}
```

- `canPay` es falso mientras `payment` es `Processing`: el segundo toque se descarta sin lanzar otra petición.
- La clave de idempotencia se **conserva** entre reintentos del mismo intento y se **renueva** cuando cambia lo que se compra (aquí, la cantidad).
- El resultado del pago es **estado**, no efecto: si el usuario rota el teléfono o sale y vuelve, sigue viendo sus números.
- Los mapeos `toUi()` y `toPaymentError()` son funciones de extensión privadas del módulo.

## Route

`PurchaseRoute.kt`: el único composable que conoce el ViewModel.

```kotlin
@Composable
internal fun PurchaseRoute(
    onBack: () -> Unit,
    onOpenTerms: () -> Unit,
    onPurchaseCompleted: (OrderId) -> Unit,
    viewModel: PurchaseViewModel = hiltViewModel(),
) {
    val state by viewModel.uiState.collectAsStateWithLifecycle()

    ObserveEffects(viewModel.effects) { effect ->
        when (effect) {
            PurchaseUiEffect.OpenTerms -> onOpenTerms()
            is PurchaseUiEffect.NavigateToOrder -> onPurchaseCompleted(effect.orderId)
        }
    }

    PurchaseScreen(
        state = state,
        onIntent = viewModel::onIntent,
        onBack = onBack,
    )
}
```

Recolector de efectos reutilizable, en `:core:ui`:

```kotlin
@Composable
fun <T> ObserveEffects(effects: Flow<T>, onEffect: (T) -> Unit) {
    val lifecycleOwner = LocalLifecycleOwner.current
    val currentOnEffect by rememberUpdatedState(onEffect)

    LaunchedEffect(effects, lifecycleOwner) {
        lifecycleOwner.repeatOnLifecycle(Lifecycle.State.STARTED) {
            withContext(Dispatchers.Main.immediate) {
                effects.collect { currentOnEffect(it) }
            }
        }
    }
}
```

`Dispatchers.Main.immediate` evita que un efecto se entregue justo cuando la pantalla deja de estar iniciada y se pierda.

## Screen

`PurchaseScreen.kt`: sin estado propio, previsualizable y probable sin ViewModel.

```kotlin
@Composable
internal fun PurchaseScreen(
    state: PurchaseUiState,
    onIntent: (PurchaseUiIntent) -> Unit,
    onBack: () -> Unit,
    modifier: Modifier = Modifier,
) {
    Scaffold(
        modifier = modifier,
        topBar = { AppTopBar(title = stringResource(R.string.purchase_title), onBack = onBack) },
    ) { padding ->
        Column(
            modifier = Modifier
                .padding(padding)
                .verticalScroll(rememberScrollState())
                .padding(AppTheme.spacing.medium),
            verticalArrangement = Arrangement.spacedBy(AppTheme.spacing.medium),
        ) {
            when (val payment = state.payment) {
                is PaymentUiState.Succeeded -> AssignedTickets(
                    numbers = payment.ticketNumbers,
                    onDone = { onIntent(PurchaseUiIntent.DoneClicked) },
                )
                else -> PurchaseForm(state = state, onIntent = onIntent)
            }
        }
    }
}

@Composable
private fun PurchaseForm(state: PurchaseUiState, onIntent: (PurchaseUiIntent) -> Unit) {
    QuantitySelector(
        quantity = state.quantity,
        canDecrease = state.canDecrease,
        canIncrease = state.canIncrease,
        onDecrease = { onIntent(PurchaseUiIntent.QuantityDecreased) },
        onIncrease = { onIntent(PurchaseUiIntent.QuantityIncreased) },
    )
    PriceText(amount = state.total, style = AppTheme.typography.titleLarge)

    TermsCheckbox(
        accepted = state.termsAccepted,
        onAcceptedChange = { onIntent(PurchaseUiIntent.TermsToggled(it)) },
        onPolicyClick = { onIntent(PurchaseUiIntent.TermsLinkClicked) },
    )

    AppTextField(
        value = state.walletPhone,
        onValueChange = { onIntent(PurchaseUiIntent.WalletPhoneChanged(it)) },
        label = stringResource(R.string.purchase_wallet_phone),
        keyboardType = KeyboardType.Number,
    )
    AppTextField(
        value = state.approvalCode,
        onValueChange = { onIntent(PurchaseUiIntent.ApprovalCodeChanged(it)) },
        label = stringResource(R.string.purchase_approval_code),
        keyboardType = KeyboardType.NumberPassword,
    )

    if (state.payment is PaymentUiState.Failed) {
        ErrorMessage(text = stringResource(state.payment.error.messageRes()))
    }

    AppButton(
        text = stringResource(R.string.purchase_pay),
        onClick = { onIntent(PurchaseUiIntent.PayClicked) },
        enabled = state.canPay,
        loading = state.payment is PaymentUiState.Processing,
    )
}

@StringRes
private fun PaymentError.messageRes(): Int = when (this) {
    PaymentError.Declined -> R.string.purchase_error_declined
    PaymentError.EventClosed -> R.string.purchase_error_event_closed
    PaymentError.SoldOut -> R.string.purchase_error_sold_out
    PaymentError.UserLimitExceeded -> R.string.purchase_error_user_limit
    PaymentError.Network -> R.string.error_network
    PaymentError.Unknown -> R.string.error_unknown
}

@Preview(showBackground = true)
@Composable
private fun PurchaseScreenPreview() {
    AppTheme {
        PurchaseScreen(
            state = PurchaseUiState(
                event = EventSummaryUi(EventId("1"), "Concierto", Cents(500)),
                quantity = 3,
                maxQuantity = 8,
                termsAccepted = true,
            ),
            onIntent = {},
            onBack = {},
        )
    }
}

@Preview(showBackground = true)
@Composable
private fun PurchaseScreenFailedPreview() {
    AppTheme {
        PurchaseScreen(
            state = PurchaseUiState(payment = PaymentUiState.Failed(PaymentError.Declined)),
            onIntent = {},
            onBack = {},
        )
    }
}
```

El `when` sobre `PaymentError` es exhaustivo: añadir un error nuevo no compila hasta darle su mensaje.

## Navegación de la feature

`navigation/PurchaseNavigation.kt`: la feature expone su destino y recibe callbacks.

```kotlin
@Serializable
data class PurchaseRoute(val eventId: String)

fun NavController.navigateToPurchase(eventId: EventId) {
    navigate(PurchaseRoute(eventId.value))
}

fun NavGraphBuilder.purchaseScreen(
    onBack: () -> Unit,
    onOpenTerms: () -> Unit,
    onPurchaseCompleted: (OrderId) -> Unit,
) {
    composable<PurchaseRoute> {
        PurchaseRoute(
            onBack = onBack,
            onOpenTerms = onOpenTerms,
            onPurchaseCompleted = onPurchaseCompleted,
        )
    }
}
```

`:app` conecta las features entre sí:

```kotlin
// app
NavHost(navController = navController, startDestination = EventListRoute) {
    eventListScreen(onEventClick = navController::navigateToEventDetail)
    eventDetailScreen(
        onBack = navController::popBackStack,
        onBuyClick = navController::navigateToPurchase,
    )
    purchaseScreen(
        onBack = navController::popBackStack,
        onOpenTerms = { navController.navigateToTerms() },
        onPurchaseCompleted = { orderId ->
            navController.navigateToOrderDetail(orderId) {
                popUpTo<EventListRoute>()
            }
        },
    )
}
```

## Pruebas del ViewModel

En `src/test`, sin Hilt ni Android: se construye el ViewModel con fakes.

```kotlin
class PurchaseViewModelTest {

    @get:Rule
    val mainDispatcherRule = MainDispatcherRule()

    private val orders = FakeOrderRepository()
    private val events = FakeEventRepository().apply { setEvents(anEvent(price = Cents(500))) }
    private val payments = FakePaymentGateway()
    private val ids = SequentialIdGenerator()

    private fun viewModel() = PurchaseViewModel(
        savedStateHandle = SavedStateHandle(mapOf("eventId" to "event-1")),
        loadPurchaseOptions = LoadPurchaseOptionsUseCase(events, orders),
        purchaseTickets = PurchaseTicketsUseCase(orders, payments),
        idGenerator = ids,
    )

    private fun PurchaseViewModel.fillValidForm() {
        onIntent(PurchaseUiIntent.TermsToggled(true))
        onIntent(PurchaseUiIntent.WalletPhoneChanged("987654321"))
        onIntent(PurchaseUiIntent.ApprovalCodeChanged("123456"))
    }

    @Test
    fun `calcula el total en centimos al subir la cantidad`() = runTest {
        val viewModel = viewModel()

        viewModel.onIntent(PurchaseUiIntent.QuantityIncreased)

        assertEquals(Cents(1000), viewModel.uiState.value.total)
    }

    @Test
    fun `no permite pagar sin aceptar las condiciones`() = runTest {
        val viewModel = viewModel()

        viewModel.onIntent(PurchaseUiIntent.WalletPhoneChanged("987654321"))
        viewModel.onIntent(PurchaseUiIntent.ApprovalCodeChanged("123456"))

        assertFalse(viewModel.uiState.value.canPay)
    }

    @Test
    fun `un pago exitoso muestra los numeros asignados`() = runTest {
        payments.nextOutcome = PaymentOutcome.Approved(ticketNumbers = listOf(145, 146))
        val viewModel = viewModel().apply { fillValidForm() }

        viewModel.onIntent(PurchaseUiIntent.PayClicked)

        assertEquals(
            PaymentUiState.Succeeded(persistentListOf(145, 146)),
            viewModel.uiState.value.payment,
        )
    }

    @Test
    fun `cambiar la cantidad genera una clave de idempotencia nueva`() = runTest {
        val viewModel = viewModel().apply { fillValidForm() }

        viewModel.onIntent(PurchaseUiIntent.PayClicked)
        viewModel.onIntent(PurchaseUiIntent.QuantityIncreased)
        viewModel.onIntent(PurchaseUiIntent.ApprovalCodeChanged("654321"))
        viewModel.onIntent(PurchaseUiIntent.PayClicked)

        assertEquals(2, payments.receivedKeys.distinct().size)
    }

    @Test
    fun `terminar la compra navega al detalle de la orden`() = runTest {
        val viewModel = viewModel().apply { fillValidForm() }
        viewModel.onIntent(PurchaseUiIntent.PayClicked)

        viewModel.effects.test {
            viewModel.onIntent(PurchaseUiIntent.DoneClicked)

            assertTrue(awaitItem() is PurchaseUiEffect.NavigateToOrder)
        }
    }
}
```

- Con `UnconfinedTestDispatcher` (el de `MainDispatcherRule`), las corrutinas del ViewModel se ejecutan de inmediato y `uiState.value` ya refleja el resultado.
- La forma de construir `SavedStateHandle` para rutas tipadas depende de la versión de Navigation; si `toRoute` no funciona en pruebas de JVM, extraer la lectura del argumento a una función que la prueba pueda sustituir.

## Errores frecuentes

| Error | Consecuencia | Solución |
|-------|--------------|----------|
| Varios `StateFlow` sueltos por pantalla | Estados incoherentes entre sí | Un único `UiState` |
| Navegar desde el ViewModel con `NavController` | ViewModel atado a la interfaz, fugas | Efecto + lambda en la Route |
| Efecto en `SharedFlow` sin réplica | Se pierde en una rotación | `Channel` + `receiveAsFlow()` |
| Resultado del pago como efecto | Desaparece al rotar | Guardarlo en el estado |
| `collectAsState()` | Sigue recolectando en segundo plano | `collectAsStateWithLifecycle()` |
| `String` de error en el estado | No traducible, no comprobable | Tipo + `stringResource` |
| `MutableList` o `var` en el estado | Compose no detecta el cambio | `val` + colecciones inmutables |
| Pasar el ViewModel a composables hijos | No se pueden previsualizar ni reutilizar | Pasar valores y lambdas |
| Lógica de validación en el composable | No se puede probar en JVM | Caso de uso o propiedad derivada del estado |
| Lanzar la petición sin comprobar si hay otra en curso | Doble cobro potencial | Guarda en el ViewModel + `Idempotency-Key` |

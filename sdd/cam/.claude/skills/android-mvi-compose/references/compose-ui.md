# Composables: estado, estabilidad, listas, efectos y accesibilidad

Código sin compilar; comprobar contra la versión de Compose instalada.

## Contenido

- [Elevación de estado](#elevación-de-estado)
- [Firma de un composable](#firma-de-un-composable)
- [Estabilidad y recomposición](#estabilidad-y-recomposición)
- [Listas diferidas](#listas-diferidas)
- [Efectos secundarios](#efectos-secundarios)
- [Estado local de interfaz](#estado-local-de-interfaz)
- [Vistas previas](#vistas-previas)
- [Accesibilidad](#accesibilidad)
- [Pruebas de interfaz](#pruebas-de-interfaz)

---

## Elevación de estado

Un composable reutilizable no guarda el estado que le importa a su padre: lo recibe y avisa de los cambios.

```kotlin
@Composable
fun QuantitySelector(
    quantity: Int,
    canDecrease: Boolean,
    canIncrease: Boolean,
    onDecrease: () -> Unit,
    onIncrease: () -> Unit,
    modifier: Modifier = Modifier,
) {
    Row(modifier = modifier, verticalAlignment = Alignment.CenterVertically) {
        IconButton(onClick = onDecrease, enabled = canDecrease) {
            Icon(Icons.Default.Remove, contentDescription = stringResource(R.string.quantity_decrease))
        }
        Text(
            text = quantity.toString(),
            style = AppTheme.typography.titleLarge,
            modifier = Modifier.semantics { liveRegion = LiveRegionMode.Polite },
        )
        IconButton(onClick = onIncrease, enabled = canIncrease) {
            Icon(Icons.Default.Add, contentDescription = stringResource(R.string.quantity_increase))
        }
    }
}
```

El estado baja, los eventos suben. La fuente de verdad es una sola: el `UiState` del ViewModel.

## Firma de un composable

Orden de parámetros: obligatorios, `modifier`, opcionales, y la lambda de contenido al final.

```kotlin
@Composable
fun EventCard(
    event: EventCardUi,
    onClick: () -> Unit,
    modifier: Modifier = Modifier,
    showAvailability: Boolean = true,
) { /* ... */ }
```

- Nombre en PascalCase, sustantivo. Devuelve `Unit`.
- `modifier` se aplica **una vez**, al elemento raíz. No reutilizarlo en hijos.
- Recibir solo lo que se usa: `title: String` en vez del `Event` entero. Menos parámetros que cambian, menos recomposiciones, y el componente sirve en más sitios.
- `internal` o `private` salvo que sea API del módulo.

## Estabilidad y recomposición

Compose omite un composable si sus parámetros no han cambiado. Para saberlo necesita que sean **estables**.

- Estable: primitivos, `String`, lambdas, `data class` con solo `val` de tipos estables, tipos marcados `@Immutable` o `@Stable`.
- Inestable: `List`, `Map`, `Set` de la biblioteca estándar (pueden ser mutables por debajo), clases con `var`, tipos de módulos sin el compilador de Compose.

Con el modo de omisión fuerte del compilador de Compose, un parámetro inestable se compara por identidad en vez de impedir la omisión: el problema grave desaparece, pero una lista nueva con el mismo contenido sigue recomponiendo. Por eso:

- Colecciones del estado como `ImmutableList` (kotlinx.collections.immutable).
- Los tipos de `:core:model` son Kotlin puro y Compose no los analiza: si un composable los recibe directamente, declararlos estables en el archivo de configuración de estabilidad del compilador de Compose, o mapearlos a tipos de interfaz en la capa de presentación.
- No crear objetos nuevos en cada recomposición para pasarlos como parámetro: `remember` para lo calculado.
- `derivedStateOf` cuando un estado que cambia mucho solo importa al cruzar un umbral:

```kotlin
val listState = rememberLazyListState()
val showScrollToTop by remember {
    derivedStateOf { listState.firstVisibleItemIndex > 0 }
}
```

Diagnóstico: el contador de recomposiciones del Layout Inspector y los informes del compilador de Compose. Optimizar con datos, no por intuición.

## Listas diferidas

```kotlin
@Composable
fun EventList(
    events: ImmutableList<EventCardUi>,
    onEventClick: (EventId) -> Unit,
    modifier: Modifier = Modifier,
) {
    LazyColumn(
        modifier = modifier,
        contentPadding = PaddingValues(AppTheme.spacing.medium),
        verticalArrangement = Arrangement.spacedBy(AppTheme.spacing.small),
    ) {
        items(items = events, key = { it.id.value }, contentType = { "event" }) { event ->
            EventCard(
                event = event,
                onClick = { onEventClick(event.id) },
                modifier = Modifier.animateItem(),
            )
        }
    }
}
```

- `key` estable y único: conserva el estado de cada ítem y permite animar cambios.
- `contentType` cuando la lista mezcla tipos de ítem.
- Nunca un `LazyColumn` dentro de un `Column` con scroll vertical.
- La cuenta regresiva de cada tarjeta es un composable propio que recibe la fecha de cierre; así cada segundo se recompone solo ese texto.

```kotlin
@Composable
fun Countdown(closesAt: Instant, modifier: Modifier = Modifier) {
    val remaining by produceState(initialValue = Duration.ZERO, closesAt) {
        while (true) {
            value = Duration.between(Instant.now(), closesAt).coerceAtLeast(Duration.ZERO)
            if (value.isZero) break
            delay(1_000)
        }
    }
    Text(text = remaining.toCountdownText(), modifier = modifier)
}
```

La cuenta regresiva es informativa. El cierre real lo decide el backend con su propia hora.

## Efectos secundarios

| API | Para |
|-----|------|
| `LaunchedEffect(clave)` | Lanzar una corrutina al entrar o cuando cambia la clave |
| `rememberCoroutineScope()` | Lanzar corrutinas desde un callback (un clic) |
| `DisposableEffect(clave)` | Registrar y liberar algo (un listener) |
| `SideEffect` | Publicar estado de Compose a código que no es de Compose, tras cada composición |
| `produceState` | Convertir algo externo en `State` |
| `rememberUpdatedState` | Usar el valor más reciente de una lambda dentro de un efecto largo sin reiniciarlo |
| `snapshotFlow` | Convertir lecturas de estado de Compose en un `Flow` |

- La clave de `LaunchedEffect` debe ser lo que, al cambiar, justifica reiniciar el efecto. `Unit` significa una sola vez.
- Un composable no hace trabajo en su cuerpo: no llama al ViewModel ni lanza peticiones al componerse. Eso va en un efecto o, mejor, en el `init` del ViewModel.
- La carga inicial de datos es responsabilidad del ViewModel, no de un `LaunchedEffect(Unit)` en la pantalla.

## Estado local de interfaz

Lo que solo le importa a la interfaz (un menú desplegado, el foco, la posición de scroll) vive en el composable:

```kotlin
var expanded by rememberSaveable { mutableStateOf(false) }
```

- `rememberSaveable` para lo que debe sobrevivir a una rotación; `remember` para lo demás.
- Lo que afecta a reglas o a datos (cantidad, casilla de aceptación de condiciones) va en el `UiState`.

## Vistas previas

- Una vista previa por estado relevante, siempre dentro de `AppTheme`.
- Sobre la `Screen` sin estado, nunca sobre la `Route`.
- Anotación múltiple para claro, oscuro y fuente grande:

```kotlin
@Preview(name = "Claro", showBackground = true)
@Preview(name = "Oscuro", showBackground = true, uiMode = Configuration.UI_MODE_NIGHT_YES)
@Preview(name = "Fuente grande", showBackground = true, fontScale = 1.5f)
annotation class AppPreviews
```

- Datos de vista previa en funciones privadas del archivo o con `PreviewParameterProvider`; nada de llamadas reales.

## Accesibilidad

- **`contentDescription`** en todo ícono o imagen con significado; `null` solo si es decorativo.
- **Zona táctil mínima de 48 dp.** Los componentes de Material ya la cumplen; al hacer un elemento clicable a mano, comprobarla.
- **No transmitir información solo con color**: un estado destacado o de error lleva también texto o ícono.
- **`Modifier.semantics(mergeDescendants = true)`** para que una tarjeta se lea como una unidad.
- **Texto escalable**: tamaños en `sp`, sin alturas fijas que corten el texto con fuente grande.
- **Cambios dinámicos anunciados** con `liveRegion` (total, mensajes de error).
- **Campos con `label`** y teclado adecuado (`KeyboardType.Number` para teléfonos y números de documento, `NumberPassword` para códigos de un solo uso).
- Probar con TalkBack los flujos principales: registro, login y la operación central de la app.

## Pruebas de interfaz

Sobre la `Screen` sin estado, con un estado fijo:

```kotlin
class PurchaseScreenTest {

    @get:Rule
    val composeRule = createComposeRule()

    @Test
    fun el_boton_de_pago_esta_deshabilitado_sin_aceptar_las_condiciones() {
        composeRule.setContent {
            AppTheme {
                PurchaseScreen(state = PurchaseUiState(), onIntent = {}, onBack = {})
            }
        }

        composeRule.onNodeWithText("Pagar").assertIsNotEnabled()
    }
}
```

- Localizar por texto, rol o `contentDescription`, como lo haría un usuario. `testTag` solo cuando no hay alternativa.
- Comprobar que el intent correcto se emite pasando una lambda que lo capture.
- Reservarlas para las pantallas críticas; la lógica ya está cubierta por las pruebas de ViewModel.

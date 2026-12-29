# APIs basadas en valores y AnimationSpec

Para animar valores directos: dimensiones, colores, desplazamientos, transparencias.

## Contenido

- [animate*AsState](#animateasstate)
- [updateTransition](#updatetransition)
- [rememberInfiniteTransition](#rememberinfinitetransition)
- [Animatable](#animatable)
- [AnimationSpec](#animationspec)

---

## animate*AsState

La opción recomendada para una sola propiedad que sigue a un estado. Devuelve un `State<T>` que se actualiza fotograma a fotograma; si el objetivo cambia a mitad de camino, la animación continúa desde el valor actual.

```kotlin
@Composable
fun AnimateAsStateExample(isSuccess: Boolean) {
    val backgroundColor by animateColorAsState(
        targetValue = if (isSuccess) Color(0xFF4CAF50) else Color(0xFFF44336),
        animationSpec = tween(durationMillis = 500),
        label = "StatusColor"
    )

    val scale by animateFloatAsState(
        targetValue = if (isSuccess) 1.5f else 1f,
        animationSpec = spring(stiffness = Spring.StiffnessLow),
        label = "StatusScale"
    )

    Box(
        modifier = Modifier
            .size(80.dp)
            .graphicsLayer {
                scaleX = scale
                scaleY = scale
            }
            .drawBehind { drawCircle(backgroundColor) }
    )
}
```

El color y la escala se leen en la fase de dibujo, así que el componente no se recompone durante la animación. Animar el tamaño real con `animateDpAsState` + `Modifier.size(valor)` sí recompone y vuelve a medir cada fotograma: reservarlo para cuando el resto del diseño deba reacomodarse.

Variantes disponibles: `animateFloatAsState`, `animateColorAsState`, `animateDpAsState`, `animateIntAsState`, `animateOffsetAsState`, `animateIntOffsetAsState`, `animateSizeAsState`, `animateIntSizeAsState`, `animateRectAsState`, y `animateValueAsState` para tipos propios con un `TwoWayConverter`.

## updateTransition

Cuando varias propiedades responden al mismo cambio de estado, `updateTransition` las coordina bajo una sola transición: empiezan y terminan juntas y se inspeccionan como un conjunto.

```kotlin
enum class ButtonState { Normal, Pressed }

@Composable
fun TransitionExample(buttonState: ButtonState) {
    val transition = updateTransition(targetState = buttonState, label = "ButtonTransition")

    val elevation by transition.animateDp(label = "Elevation") { state ->
        when (state) {
            ButtonState.Normal -> 8.dp
            ButtonState.Pressed -> 2.dp
        }
    }

    val backgroundColor by transition.animateColor(label = "Color") { state ->
        when (state) {
            ButtonState.Normal -> Color(0xFF2196F3)
            ButtonState.Pressed -> Color(0xFF1976D2)
        }
    }

    Card(
        elevation = CardDefaults.cardElevation(defaultElevation = elevation),
        colors = CardDefaults.cardColors(containerColor = backgroundColor),
        modifier = Modifier.size(200.dp, 60.dp)
    ) {
        Box(contentAlignment = Alignment.Center, modifier = Modifier.fillMaxSize()) {
            Text("Botón interactivo", color = Color.White)
        }
    }
}
```

- Cada propiedad admite su propio `transitionSpec = { ... }`, que puede depender de `initialState` y `targetState`.
- Para componentes grandes, `createChildTransition` deriva una subtransición que se pasa a un hijo, de modo que el hijo no conozca el estado completo del padre.
- `transition.AnimatedVisibility` y `transition.AnimatedContent` enganchan contenido a la misma transición.

## rememberInfiniteTransition

Animaciones que se repiten indefinidamente mientras el componente está en la composición.

```kotlin
@Composable
fun PulsingHeartExample() {
    val infiniteTransition = rememberInfiniteTransition(label = "Heartbeat")

    val scale by infiniteTransition.animateFloat(
        initialValue = 1.0f,
        targetValue = 1.3f,
        animationSpec = infiniteRepeatable(
            animation = tween(durationMillis = 600, easing = FastOutSlowInEasing),
            repeatMode = RepeatMode.Reverse
        ),
        label = "ScalePulse"
    )

    Icon(
        imageVector = Icons.Default.Favorite,
        contentDescription = "Corazón",
        tint = Color.Red,
        modifier = Modifier
            .size(64.dp)
            .graphicsLayer {
                scaleX = scale
                scaleY = scale
            }
    )
}
```

El bucle consume fotogramas mientras exista. Mostrar el componente solo cuando haga falta (`if (loading) { ... }`), y leer siempre el valor dentro de `graphicsLayer` o `drawBehind`.

## Animatable

Control de bajo nivel sobre un valor. Sus operaciones son funciones de suspensión: se llaman desde `LaunchedEffect` o desde un `CoroutineScope` recordado.

```kotlin
@Composable
fun AnimatableSequentialExample() {
    val alpha = remember { Animatable(initialValue = 0f) }
    val offsetY = remember { Animatable(initialValue = 100f) }

    LaunchedEffect(Unit) {
        // Secuencial: cada llamada espera a que termine la anterior
        alpha.animateTo(
            targetValue = 1f,
            animationSpec = tween(durationMillis = 500)
        )
        offsetY.animateTo(
            targetValue = 0f,
            animationSpec = spring(stiffness = Spring.StiffnessMediumLow)
        )
    }

    Box(
        modifier = Modifier
            .offset { IntOffset(0, offsetY.value.roundToInt()) }
            .graphicsLayer { this.alpha = alpha.value }
            .size(100.dp)
            .background(Color(0xFF009688))
    )
}
```

Para ejecutar las dos a la vez, lanzar cada una en su propia corrutina: `launch { alpha.animateTo(1f) }` y `launch { offsetY.animateTo(0f) }`.

| Operación | Uso |
|-----------|-----|
| `animateTo` | Anima hasta el objetivo; si había otra animación en curso, la cancela y continúa desde el valor y la velocidad actuales |
| `snapTo` | Fija el valor al instante. Para seguir el dedo durante un arrastre |
| `animateDecay` | Desaceleración a partir de una velocidad inicial (inercia tras un deslizamiento) |
| `updateBounds` | Limita el rango de valores |
| `stop` | Detiene la animación en curso |

La clave del `LaunchedEffect` decide cuándo se relanza: `Unit` solo al entrar; un valor de estado, cada vez que cambie.

## AnimationSpec

El parámetro `animationSpec` define cómo se interpola entre el valor inicial y el final.

### spring

Predeterminado en la mayoría de las APIs. No tiene duración fija: se define por `dampingRatio` (cuánto rebota) y `stiffness` (cuán rápido llega). Al interrumpirse conserva la velocidad, sin saltos.

```kotlin
val springSpec = spring<Float>(
    dampingRatio = Spring.DampingRatioMediumBouncy,
    stiffness = Spring.StiffnessLow
)
```

Constantes útiles: `DampingRatioNoBouncy` (sin rebote, valor por defecto), `DampingRatioLowBouncy`, `DampingRatioMediumBouncy`; `StiffnessHigh`, `StiffnessMedium` (por defecto), `StiffnessMediumLow`, `StiffnessLow`.

### tween

Duración fija con una curva de aceleración (`Easing`).

```kotlin
val tweenSpec = tween<Float>(
    durationMillis = 300,
    delayMillis = 50,
    easing = FastOutSlowInEasing
)
```

`FastOutSlowInEasing` para movimiento dentro de la pantalla; `LinearOutSlowInEasing` para lo que entra; `FastOutLinearInEasing` para lo que sale; `LinearEasing` para fundidos y bucles de rotación.

### keyframes y keyframesWithSpline

Valores concretos en instantes concretos. `keyframesWithSpline` une los puntos con una curva continua, útil para trayectorias.

```kotlin
val keyframeSpec = keyframes<Float> {
    durationMillis = 400
    0.0f at 0 using LinearEasing
    0.5f at 100 using FastOutLinearInEasing
    1.0f at 400
}
```

### repeatable e infiniteRepeatable

Repiten una especificación basada en tiempo, con `RepeatMode.Restart` o `RepeatMode.Reverse`.

```kotlin
val repeatableSpec = repeatable<Float>(
    iterations = 3,
    animation = tween(200),
    repeatMode = RepeatMode.Reverse
)
```

### snap

Asigna el valor final de inmediato, con un retraso opcional: `snap(delayMillis = 50)`.

### Cuál elegir

| Situación | Spec |
|-----------|------|
| Respuesta a un toque o gesto, o estado que puede cambiar a mitad | `spring` |
| Fundidos, cambios de color | `tween` corto |
| Coreografía con tiempos exactos | `tween` con `delayMillis`, o `keyframes` |
| Sacudida de error (unas pocas oscilaciones) | `repeatable` o `keyframes` |
| Indicador de carga | `infiniteRepeatable` |
| Cambio que no debe animarse | `snap` |

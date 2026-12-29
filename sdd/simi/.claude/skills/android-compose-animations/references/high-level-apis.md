# APIs de alto nivel: contenedores y modificadores de diseño

Abstraen los estados intermedios y gestionan la inclusión o sustitución de componentes en el árbol de composición.

## Contenido

- [AnimatedVisibility](#animatedvisibility)
- [AnimatedContent](#animatedcontent)
- [Crossfade](#crossfade)
- [Modifier.animateContentSize](#modifieranimatecontentsize)
- [Listas: animateItem](#listas-animateitem)
- [Transiciones de navegación](#transiciones-de-navegación)

---

## AnimatedVisibility

Controla la inserción y la retirada de contenido. Mantiene el contenido en la composición durante la animación de salida y lo retira al terminar. Las transiciones se combinan con `+`.

```kotlin
@Composable
fun AnimatedVisibilityExample(visible: Boolean) {
    AnimatedVisibility(
        visible = visible,
        enter = fadeIn(animationSpec = tween(300)) + slideInVertically { -40 },
        exit = fadeOut(animationSpec = tween(300)) + shrinkVertically(),
        label = "BannerVisibility"
    ) {
        Box(
            modifier = Modifier
                .fillMaxWidth()
                .height(100.dp)
                .background(Color(0xFF6200EE), shape = RoundedCornerShape(8.dp)),
            contentAlignment = Alignment.Center
        ) {
            Text(text = "Contenido animado", color = Color.White)
        }
    }
}
```

### Animar al entrar en la composición

`MutableTransitionState` permite arrancar la animación en cuanto el componente aparece y consultar en qué punto está:

```kotlin
@Composable
fun MutableStateVisibilityExample() {
    // Empieza oculto y fija de inmediato la meta en visible
    val state = remember {
        MutableTransitionState(initialState = false).apply {
            targetState = true
        }
    }

    Column {
        AnimatedVisibility(visibleState = state) {
            Text(text = "Animación iniciada al componer")
        }

        Text(
            text = when {
                state.isIdle && state.currentState -> "Visible y en reposo"
                !state.isIdle && state.currentState -> "Saliendo"
                state.isIdle && !state.currentState -> "Oculto"
                else -> "Entrando"
            }
        )
    }
}
```

### Animación propia para un hijo

Dentro de `AnimatedVisibilityScope`, un hijo puede definir su propia entrada y salida con `animateEnterExit`:

```kotlin
@Composable
fun ChildEnterExitExample(visible: Boolean) {
    AnimatedVisibility(
        visible = visible,
        enter = fadeIn(),
        exit = fadeOut(),
        label = "ScrimVisibility"
    ) {
        Box(
            modifier = Modifier
                .fillMaxSize()
                .background(Color.DarkGray)
        ) {
            // El fondo se funde; el hijo además se desliza
            Box(
                modifier = Modifier
                    .align(Alignment.Center)
                    .animateEnterExit(
                        enter = slideInVertically { it },
                        exit = slideOutVertically { it }
                    )
                    .size(150.dp)
                    .background(Color.Red)
            )
        }
    }
}
```

Para cambiar la opacidad **sin** sacar el elemento del árbol (sigue ocupando espacio), no usar `AnimatedVisibility`: animar un `Float` con `animateFloatAsState` y aplicarlo en `Modifier.graphicsLayer { alpha = ... }`.

## AnimatedContent

Anima la sustitución de un contenido por otro cuando cambia `targetState`. `transitionSpec` devuelve un `ContentTransform`: entrada `togetherWith` salida, con un `SizeTransform` opcional.

```kotlin
@Composable
fun AnimatedCounterExample(count: Int) {
    AnimatedContent(
        targetState = count,
        transitionSpec = {
            // La dirección depende de si el valor sube o baja
            if (targetState > initialState) {
                slideInVertically { height -> height } + fadeIn() togetherWith
                        slideOutVertically { height -> -height } + fadeOut()
            } else {
                slideInVertically { height -> -height } + fadeIn() togetherWith
                        slideOutVertically { height -> height } + fadeOut()
            }.using(
                // Sin recorte, para que el contenido saliente no se corte en el borde
                SizeTransform(clip = false)
            )
        },
        label = "CounterAnimation"
    ) { targetCount ->
        // Usar siempre el parámetro de la lambda, nunca `count`
        Text(
            text = "Contador: $targetCount",
            fontSize = 32.sp,
            fontWeight = FontWeight.Bold
        )
    }
}
```

Durante la transición la lambda se ejecuta a la vez para el valor saliente y el entrante. Si se lee el estado externo (`count`), ambos mostrarían el valor nuevo.

Cuando `targetState` es un objeto, pasar `contentKey` para decidir qué cambios merecen animación (por ejemplo, la clase del estado y no cada campo).

## Crossfade

Fundido simple entre contenidos, sin control de tamaño ni de dirección:

```kotlin
@Composable
fun CrossfadeExample(currentScreen: String) {
    Crossfade(
        targetState = currentScreen,
        animationSpec = tween(durationMillis = 400),
        label = "ScreenCrossfade"
    ) { screen ->
        when (screen) {
            "Inicio" -> Text("Pantalla de inicio")
            "Detalle" -> Text("Pantalla de detalle")
        }
    }
}
```

En código real, el estado sería un tipo sellado o un enum, no un `String`.

## Modifier.animateContentSize

Anima el tamaño del contenedor cuando cambia el tamaño de su contenido.

```kotlin
@Composable
fun ExpandableCardExample() {
    var expanded by remember { mutableStateOf(false) }

    Box(
        modifier = Modifier
            .background(Color(0xFFE0E0E0), shape = RoundedCornerShape(8.dp))
            // Debe ir ANTES de padding y de cualquier modificador de tamaño
            .animateContentSize(
                animationSpec = spring(
                    dampingRatio = Spring.DampingRatioLowBouncy,
                    stiffness = Spring.StiffnessMedium
                )
            )
            .clickable { expanded = !expanded }
            .padding(16.dp)
    ) {
        Text(
            text = if (expanded) {
                "Texto extenso que demuestra la expansión automática del contenedor."
            } else {
                "Toca para expandir..."
            }
        )
    }
}
```

El orden importa: los modificadores se aplican de fuera hacia dentro, y `animateContentSize` solo anima lo que queda después de él en la cadena.

## Listas: animateItem

En `LazyColumn`, `LazyRow` y las cuadrículas diferidas, `Modifier.animateItem()` anima la inserción, el borrado y el reordenamiento. Requiere una `key` estable por ítem.

```kotlin
@Composable
fun EventListExample(events: List<EventUi>) {
    LazyColumn {
        items(items = events, key = { it.id }) { event ->
            EventCard(
                event = event,
                modifier = Modifier.animateItem()
            )
        }
    }
}
```

`animateItem()` sustituye al antiguo `animateItemPlacement()`.

## Transiciones de navegación

Con Navigation Compose, las transiciones entre destinos se declaran en cada `composable` o como valores por defecto del `NavHost`:

```kotlin
NavHost(
    navController = navController,
    startDestination = EventListRoute,
    enterTransition = { fadeIn(tween(250)) + slideInHorizontally { it / 4 } },
    exitTransition = { fadeOut(tween(200)) },
    popEnterTransition = { fadeIn(tween(250)) },
    popExitTransition = { fadeOut(tween(200)) + slideOutHorizontally { it / 4 } }
) {
    composable<EventListRoute> { /* ... */ }
    composable<EventDetailRoute> { /* ... */ }
}
```

Definirlas una vez en el `NavHost` y sobrescribir solo los destinos que necesiten algo distinto (por ejemplo, una pantalla modal que sube desde abajo).

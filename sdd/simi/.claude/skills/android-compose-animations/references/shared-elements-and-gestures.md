# Elementos compartidos y gestos

## Contenido

- [SharedTransitionLayout](#sharedtransitionlayout)
- [sharedElement o sharedBounds](#sharedelement-o-sharedbounds)
- [Elementos compartidos con navegación](#elementos-compartidos-con-navegación)
- [Gestos con Animatable](#gestos-con-animatable)
- [Estados anclados: AnchoredDraggable](#estados-anclados-anchoreddraggable)

---

## SharedTransitionLayout

Las transiciones de elementos compartidos mantienen la continuidad espacial de un componente entre dos estados o pantallas. `SharedTransitionLayout` aporta un `SharedTransitionScope`, que se combina con un `AnimatedVisibilityScope` (el de `AnimatedContent`, `AnimatedVisibility` o un destino de navegación).

```kotlin
@Composable
fun SharedElementDemo() {
    var isExpanded by remember { mutableStateOf(false) }

    SharedTransitionLayout {
        AnimatedContent(
            targetState = isExpanded,
            label = "SharedElementContent"
        ) { expanded ->
            if (!expanded) {
                // Vista reducida
                Box(
                    modifier = Modifier
                        .sharedBounds(
                            sharedContentState = rememberSharedContentState(key = "card_bounds"),
                            animatedVisibilityScope = this@AnimatedContent
                        )
                        .size(100.dp)
                        .background(Color.Blue, shape = RoundedCornerShape(8.dp))
                        .clickable { isExpanded = true }
                ) {
                    Text("Abrir", color = Color.White, modifier = Modifier.align(Alignment.Center))
                }
            } else {
                // Vista expandida
                Box(
                    modifier = Modifier
                        .sharedBounds(
                            sharedContentState = rememberSharedContentState(key = "card_bounds"),
                            animatedVisibilityScope = this@AnimatedContent
                        )
                        .fillMaxSize()
                        .background(Color.Blue)
                        .clickable { isExpanded = false }
                ) {
                    Text("Cerrar", color = Color.White, modifier = Modifier.align(Alignment.Center))
                }
            }
        }
    }
}
```

- La `key` debe ser la misma en origen y destino, y única en pantalla. Para ítems de lista, incluir el identificador: `"event-image-${event.id}"`.
- El modificador compartido va **antes** de los modificadores de tamaño y fondo.
- Si el compilador lo pide, anotar con `@OptIn(ExperimentalSharedTransitionApi::class)`; depende de la versión de Compose.

## sharedElement o sharedBounds

| Modificador | Cuándo |
|-------------|--------|
| `sharedElement` | El contenido es **el mismo** en ambos lados y solo cambia de posición y tamaño. Ejemplo: la imagen del evento en la tarjeta y en el detalle |
| `sharedBounds` | El contenido es **distinto** pero ocupa el mismo lugar conceptual: un contenedor que se transforma, o un texto que cambia de tipografía. Ambos contenidos se funden mientras los límites se interpolan |

Con `sharedBounds` sobre texto, usar `resizeMode = ScaleToBounds()` para que el texto escale en lugar de reajustar líneas en cada fotograma.

## Elementos compartidos con navegación

El `SharedTransitionLayout` envuelve al `NavHost`, y cada destino recibe los dos scopes:

```kotlin
SharedTransitionLayout {
    NavHost(navController = navController, startDestination = EventListRoute) {
        composable<EventListRoute> {
            EventListScreen(
                sharedTransitionScope = this@SharedTransitionLayout,
                animatedVisibilityScope = this@composable,
                onEventClick = { id -> navController.navigate(EventDetailRoute(id)) }
            )
        }
        composable<EventDetailRoute> { entry ->
            EventDetailScreen(
                eventId = entry.toRoute<EventDetailRoute>().id,
                sharedTransitionScope = this@SharedTransitionLayout,
                animatedVisibilityScope = this@composable
            )
        }
    }
}

@Composable
fun EventImage(
    eventId: String,
    imageUrl: String,
    sharedTransitionScope: SharedTransitionScope,
    animatedVisibilityScope: AnimatedVisibilityScope,
    modifier: Modifier = Modifier
) {
    with(sharedTransitionScope) {
        AsyncImage(
            model = imageUrl,
            contentDescription = null,
            modifier = modifier.sharedElement(
                sharedContentState = rememberSharedContentState(key = "event-image-$eventId"),
                animatedVisibilityScope = animatedVisibilityScope
            )
        )
    }
}
```

`AsyncImage` es de Coil; sirve cualquier cargador de imágenes. Para que la transición no parpadee, la imagen de destino debe estar en caché con la misma clave que la de origen.

Si pasar los scopes por parámetros se vuelve pesado, exponerlos con `CompositionLocal`.

## Gestos con Animatable

Patrón para seguir el dedo y volver con física al soltar: `snapTo` durante el arrastre, `animateTo` al terminar.

```kotlin
@Composable
fun DraggableBoxExample() {
    val offsetX = remember { Animatable(0f) }
    val coroutineScope = rememberCoroutineScope()

    Box(modifier = Modifier.fillMaxSize()) {
        Box(
            modifier = Modifier
                .offset { IntOffset(offsetX.value.roundToInt(), 0) }
                .size(80.dp)
                .background(Color(0xFFFF9800), shape = RoundedCornerShape(16.dp))
                .pointerInput(Unit) {
                    detectDragGestures(
                        onDrag = { change, dragAmount ->
                            change.consume()
                            // Sigue al dedo sin animación
                            coroutineScope.launch {
                                offsetX.snapTo(offsetX.value + dragAmount.x)
                            }
                        },
                        onDragEnd = {
                            // Vuelve al origen con un resorte
                            coroutineScope.launch {
                                offsetX.animateTo(
                                    targetValue = 0f,
                                    animationSpec = spring(
                                        dampingRatio = Spring.DampingRatioMediumBouncy,
                                        stiffness = Spring.StiffnessLow
                                    )
                                )
                            }
                        }
                    )
                }
        )
    }
}
```

- La posición se lee en `offset { }` (fase de layout), no en el cuerpo del componente.
- Para continuar con inercia al soltar, medir la velocidad con un `VelocityTracker` y pasarla a `animateDecay` o como `initialVelocity` de `animateTo`.
- Un toque nuevo durante la animación de retorno la interrumpe sin saltos, porque `Animatable` cancela la animación anterior al iniciar otra.

## Estados anclados: AnchoredDraggable

Cuando el arrastre debe asentarse en posiciones fijas (deslizar para revelar acciones, una hoja inferior con varias alturas), usar `AnchoredDraggableState` con `Modifier.anchoredDraggable`, que sustituye a la antigua API `swipeable`. Gestiona los anclajes, el umbral para pasar de uno a otro y la animación de asentamiento.

Su firma ha cambiado entre versiones de Compose Foundation: consultar la documentación de la versión instalada antes de escribirlo. Antes de implementarlo a mano, comprobar si un componente de Material ya cubre el caso (`SwipeToDismissBox`, `ModalBottomSheet`).

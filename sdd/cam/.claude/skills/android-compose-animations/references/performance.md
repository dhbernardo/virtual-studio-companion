# Rendimiento: lectura diferida de estado

## Contenido

- [Las tres fases](#las-tres-fases)
- [El error más frecuente](#el-error-más-frecuente)
- [Leer en la fase correcta](#leer-en-la-fase-correcta)
- [Técnicas](#técnicas)
- [Diagnóstico](#diagnóstico)

---

## Las tres fases

| Fase | Qué hace | Coste de repetirla cada fotograma |
|------|----------|-----------------------------------|
| Composición | Ejecuta los `@Composable` y actualiza el árbol | Alto: ejecuta código y puede generar basura para el recolector |
| Layout | Mide con las restricciones y asigna posiciones | Medio |
| Dibujo | Emite las instrucciones de pintado | Bajo; con `graphicsLayer` casi nulo |

Presupuesto por fotograma: 16,6 ms a 60 Hz y 8,3 ms a 120 Hz. Superarlo produce *jank*.

Compose registra **dónde** se lee cada estado. Cuando el estado cambia, solo repite la fase en la que se leyó (y las siguientes). Por eso importa el sitio de la lectura, no solo el valor.

## El error más frecuente

Leer el valor animado en el cuerpo del componente:

```kotlin
// MAL: `offset` se lee durante la composición.
// El componente entero se recompone en cada fotograma.
@Composable
fun SlowExample(moved: Boolean) {
    val offset by animateDpAsState(
        targetValue = if (moved) 200.dp else 0.dp,
        label = "Offset"
    )

    Box(
        modifier = Modifier
            .offset(x = offset)
            .alpha(if (moved) 1f else 0.5f)
            .size(100.dp)
            .background(Color(0xFF3F51B5))
    )
}
```

## Leer en la fase correcta

```kotlin
// BIEN: las lambdas difieren la lectura a Layout y Dibujo.
// No hay recomposición durante la animación.
@Composable
fun OptimizedAnimationExample(moved: Boolean) {
    val animOffset by animateFloatAsState(
        targetValue = if (moved) 200f else 0f,
        label = "OffsetAnimation"
    )

    Box(
        modifier = Modifier
            .offset { IntOffset(x = animOffset.roundToInt(), y = 0) } // Fase de Layout
            .graphicsLayer { alpha = 0.5f + animOffset / 400f }      // Fase de Dibujo
            .size(100.dp)
            .background(Color(0xFF3F51B5))
    )
}
```

| Propiedad animada | En lugar de | Usar |
|-------------------|-------------|------|
| Posición | `Modifier.offset(x = v)` | `Modifier.offset { IntOffset(...) }` o `graphicsLayer { translationX = ... }` |
| Opacidad | `Modifier.alpha(v)` | `Modifier.graphicsLayer { alpha = v }` |
| Escala | `Modifier.scale(v)` | `Modifier.graphicsLayer { scaleX = v; scaleY = v }` |
| Rotación | `Modifier.rotate(v)` | `Modifier.graphicsLayer { rotationZ = v }` |
| Color de fondo | `Modifier.background(color)` | `Modifier.drawBehind { drawRect(color) }` |
| Tamaño real | `Modifier.size(v)` | Mantenerlo solo si el resto del diseño debe reacomodarse; si es un efecto visual, escalar con `graphicsLayer` |

## Técnicas

- **`Modifier.graphicsLayer { }`**: escala, rotación, traslación, alfa y sombra se aplican como transformación de la capa durante el dibujo, sin volver a medir.
- **`Modifier.drawBehind { }`** para fondos de color animado: evita crear un modificador nuevo en cada fotograma.
- **Pasar lambdas en vez de valores** a los componentes hijos: `progress: () -> Float` en lugar de `progress: Float`. El hijo lee el valor dentro de su propia lambda de dibujo y el padre no se recompone.
- **Texto animado**: al escalar o rotar un `Text`, configurar `TextMotion.Animated` para que los glifos no tiemblen.

```kotlin
Text(
    text = "Destacado",
    style = TextStyle(textMotion = TextMotion.Animated),
    modifier = Modifier.graphicsLayer {
        scaleX = animatedScale
        scaleY = animatedScale
    }
)
```

- **Aislar lo que cambia a menudo**: una cuenta regresiva que se actualiza cada segundo vive en su propio componente pequeño, para que no recomponga la tarjeta ni la lista que la contienen.
- **Listas**: `key` estable y tipos de datos inmutables para que los ítems que no cambian se omitan.
- **`derivedStateOf`** cuando un valor que cambia mucho (posición de scroll) solo importa al cruzar un umbral (mostrar un botón).

## Diagnóstico

- **`label` en todas las animaciones**: las identifica en Animation Preview de Android Studio, donde se pueden pausar, ralentizar y recorrer.
- **Layout Inspector**: muestra el número de recomposiciones por componente. Durante una animación bien hecha, el contador del componente animado no sube.
- **Medir en compilación *release*** y en un dispositivo real de gama media: la compilación de depuración es mucho más lenta y engaña.
- **Seguimiento del sistema / perfilador de fotogramas** para confirmar si el tiempo se va en composición, layout o dibujo.

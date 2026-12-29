---
name: android-compose-animations
description: Guía para implementar y revisar animaciones en Jetpack Compose - elección de API (AnimatedVisibility, AnimatedContent, animate*AsState, updateTransition, rememberInfiniteTransition, Animatable), AnimationSpec (spring, tween, keyframes), elementos compartidos, gestos y rendimiento mediante lectura diferida de estado. Usar al añadir o corregir una animación o transición en Compose, al elegir qué API de animación usar, o al investigar jank y recomposiciones causadas por animaciones.
---

# Animaciones en Jetpack Compose

En Compose la interfaz es función del estado: `UI = f(State)`. Una animación no muta objetos visuales; es un valor de estado que evoluciona en el tiempo. De ahí salen las dos decisiones de toda animación: **qué API** produce ese valor y **en qué fase** se lee.

Los ejemplos de este skill no se han compilado contra el proyecto: al usarlos, ajustar imports y comprobar contra la versión de Compose instalada.

## Archivos de este skill

| Archivo | Cuándo leerlo |
|---------|---------------|
| [references/high-level-apis.md](references/high-level-apis.md) | Aparición y desaparición, cambio de contenido, cambio de tamaño, listas |
| [references/value-apis.md](references/value-apis.md) | Animar valores: `animate*AsState`, `updateTransition`, bucles infinitos, `Animatable`, y todos los `AnimationSpec` |
| [references/shared-elements-and-gestures.md](references/shared-elements-and-gestures.md) | Transiciones de elementos compartidos y animaciones guiadas por gestos |
| [references/performance.md](references/performance.md) | Jank, recomposiciones por fotograma, lectura diferida de estado |
| [scripts/audit_animations.py](scripts/audit_animations.py) | Revisión mecánica de un módulo antes de darlo por terminado |

## Elegir la API

Recorrer en orden y quedarse con la primera que encaje. Usar la de mayor nivel que resuelva el caso.

| Necesidad | API |
|-----------|-----|
| Ícono vectorial animado | `AnimatedVectorDrawable` (`rememberAnimatedVectorPainter`) |
| Ilustración compleja exportada de una herramienta de diseño | Lottie |
| Transición entre pantallas | `enterTransition` / `exitTransition` en `composable(...)` de Navigation Compose |
| Un elemento entra o sale del árbol | `AnimatedVisibility` |
| Un contenido sustituye a otro | `AnimatedContent`; si basta un fundido, `Crossfade` |
| Páginas deslizables | `HorizontalPager` / `VerticalPager` |
| El contenedor cambia de tamaño al cambiar su contenido | `Modifier.animateContentSize()` |
| Ítems de una lista se insertan, borran o reordenan | `Modifier.animateItem()` con `key` estable |
| Una propiedad sigue a un estado | `animate*AsState` |
| Varias propiedades siguen al mismo estado | `updateTransition` |
| Bucle perpetuo (carga, pulso) | `rememberInfiniteTransition` |
| Secuencias, gestos, interrupción, inercia | `Animatable` (`animateTo`, `snapTo`, `animateDecay`) |
| El mismo elemento continúa entre dos pantallas o estados | `SharedTransitionLayout` + `sharedElement` / `sharedBounds` |

## Reglas

1. **La API más simple que sirva.** No usar `Animatable` donde basta `animateFloatAsState`, ni `updateTransition` para una sola propiedad.
2. **`spring` por defecto** para todo lo que el usuario puede interrumpir (toques, gestos, cambios rápidos de estado): conserva la velocidad y no da saltos. `tween` cuando el diseño exige duración exacta o para fundidos.
3. **Leer el valor animado lo más tarde posible.** Transformaciones visuales (escala, rotación, traslación, alfa) dentro de `Modifier.graphicsLayer { }`; desplazamientos con `Modifier.offset { }`; colores con `Modifier.drawBehind { }`. Nunca las versiones sin lambda (`Modifier.alpha(valor)`, `Modifier.offset(x = valor)`) con un valor que cambia cada fotograma.
4. **`label` en toda animación** (`animate*AsState`, `updateTransition`, `rememberInfiniteTransition` y sus propiedades, `AnimatedContent`, `Crossfade`): es lo que muestra Animation Preview de Android Studio.
5. **`Animatable` siempre dentro de `remember`**, y sus funciones de suspensión desde `LaunchedEffect` o un `rememberCoroutineScope()`.
6. **En `AnimatedContent` y `Crossfade`, usar el parámetro de la lambda**, no el estado externo: durante la transición conviven el contenido saliente y el entrante.
7. **`animateContentSize()` antes de los modificadores de tamaño y de `padding`** en la cadena.
8. **`key` estable en listas** para que `animateItem()` funcione.
9. **Texto que escala o rota**: `TextStyle(textMotion = TextMotion.Animated)`.
10. **El estado decide, la animación acompaña.** El `ViewModel` expone el estado final; la interfaz anima hacia él. Ninguna regla de negocio depende de que una animación termine.
11. **Duraciones cortas**: 150 a 300 ms para respuestas a toques, hasta 500 ms para transiciones de pantalla. Una animación nunca retrasa una acción del usuario.
12. **Bucles infinitos solo mientras hacen falta**: sacarlos de la composición cuando la carga termina; no dejarlos corriendo fuera de pantalla.
13. **Respetar "Quitar animaciones"** del sistema: no reimplementar temporizadores propios que ignoren la escala de duración del sistema.

## Presupuesto de rendimiento

Cada fotograma pasa por tres fases: **Composición** (ejecutar los `@Composable`), **Layout** (medir y colocar) y **Dibujo**. A 60 Hz hay 16,6 ms por fotograma; a 120 Hz, 8,3 ms.

Un valor animado leído en el cuerpo de un `@Composable` recompone ese ámbito 60 o 120 veces por segundo. Leído dentro de una lambda de `graphicsLayer`, `offset` o `drawBehind`, solo repite Layout o Dibujo. Detalle y ejemplos en [references/performance.md](references/performance.md).

## Casos habituales

| Situación | Enfoque |
|-----------|---------|
| Tarjetas de una lista que aparecen o se reordenan | `animateItem()` con `key` estable |
| De un ítem de lista a su detalle | `sharedElement` para la imagen, `sharedBounds` para el contenedor |
| Cuenta regresiva o contador cuyos dígitos cambian | `AnimatedContent` por dígito, con `SizeTransform(clip = false)`, en un composable propio para que solo se recomponga el texto |
| Selector de cantidad con + / − y total | `AnimatedContent` con dirección según sube o baja |
| Texto o sección expandible | `animateContentSize()` |
| Indicador de espera durante una operación | `rememberInfiniteTransition`, presente solo mientras dura |
| Resultado de una operación (éxito o error) | `AnimatedVisibility` o `AnimatedContent` sobre el estado del resultado |
| Llamar la atención sobre un elemento al aparecer | Pulso breve con `Animatable`, no un bucle permanente |
| Botón que se habilita | `animateColorAsState`, como mucho |

En pantallas de pago y confirmación, la claridad va por delante del efecto: el resultado se muestra de inmediato y la animación solo lo acompaña.

## Auditoría

```bash
python .claude/skills/android-compose-animations/scripts/audit_animations.py <carpeta-con-kotlin>
```

Recorre los `.kt` y avisa de animaciones sin `label`, `Animatable` fuera de `remember` y APIs obsoletas (`swipeable`, `animateItemPlacement`). Sale con código 1 si hay errores; `--strict` trata los avisos como errores. Es heurístico: la lectura diferida de estado (regla 3) se revisa a mano.

## Lista de comprobación

- [ ] Se eligió la API de mayor nivel que resuelve el caso.
- [ ] `spring` en lo interrumpible; `tween` solo con motivo.
- [ ] Ningún valor animado por fotograma se lee en el cuerpo del `@Composable` si puede leerse en `graphicsLayer`, `offset { }` o `drawBehind`.
- [ ] Todas las animaciones tienen `label`.
- [ ] `Animatable` dentro de `remember`; corrutinas lanzadas desde `LaunchedEffect` o un scope recordado.
- [ ] Listas animadas con `key` estable.
- [ ] Los bucles infinitos salen de la composición cuando dejan de hacer falta.
- [ ] La pantalla funciona igual con las animaciones del sistema desactivadas.
- [ ] Comprobado en Animation Preview o en dispositivo, sin jank visible.

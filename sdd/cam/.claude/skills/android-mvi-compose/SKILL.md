---
name: android-mvi-compose
description: Guía para construir y revisar pantallas Android con MVI y Jetpack Compose - contrato UiState / UiIntent / UiEffect, ViewModel con flujo unidireccional de datos, separación Route y Screen, recolección con ciclo de vida, efectos de un solo uso, estabilidad y recomposición, navegación tipada, vistas previas y pruebas de ViewModel. Usar al crear o modificar una pantalla, un ViewModel, un contrato de estado, la navegación entre pantallas, o al investigar recomposiciones de más o eventos que se pierden.
---

# Pantallas con MVI y Jetpack Compose

Toda pantalla sigue el mismo ciclo: el usuario actúa, la pantalla emite un **intent**, el ViewModel lo procesa con casos de uso y publica un **estado** nuevo e inmutable; lo que debe ocurrir una sola vez (navegar, mostrar un aviso) sale como **efecto**.

```text
Acción del usuario -> UiIntent -> ViewModel -> Caso de uso -> Puerto
                                      |
              UiState (StateFlow) <---+---> UiEffect (una sola vez)
                    |
                 Screen
```

Dónde vive cada pieza y cómo se inyecta está en `android-architecture`. El código de este skill no se ha compilado.

## Archivos de este skill

| Archivo | Cuándo leerlo |
|---------|---------------|
| [references/mvi-contract.md](references/mvi-contract.md) | Al escribir el contrato, el ViewModel, la Route y la Screen de una pantalla, y sus pruebas. Ejemplo completo: compra de tickets |
| [references/compose-ui.md](references/compose-ui.md) | Al escribir composables: elevación de estado, estabilidad, listas, efectos, navegación, vistas previas, accesibilidad |

## Estructura de una pantalla

```text
feature/purchase/presentation/src/main/kotlin/com/eventos/feature/purchase/presentation/
├── PurchaseContract.kt      # UiState, UiIntent, UiEffect
├── PurchaseViewModel.kt
├── PurchaseRoute.kt         # Conecta ViewModel y navegación; recolecta estado y efectos
├── PurchaseScreen.kt        # Composable sin estado: (state, onIntent) -> UI
├── components/              # Composables privados de esta pantalla
└── navigation/
    └── PurchaseNavigation.kt  # Ruta tipada y extensión de NavGraphBuilder
```

## Reglas

### Contrato

1. **Un solo `UiState` por pantalla**, `data class` inmutable con valores por defecto. Solo `val`; colecciones como `ImmutableList` o envueltas en un tipo estable.
2. **El estado describe la pantalla, no la base de datos.** Contiene lo que se pinta, ya en la forma que la interfaz necesita.
3. **Estados excluyentes como tipos sellados**, no como booleanos sueltos. `isLoading` + `error` + `data` permite combinaciones imposibles; una `sealed interface` con `Loading`, `Failed`, `Ready` no.
4. **Valores derivados como propiedades calculadas** del estado (`val total get() = ...`), no como campos que haya que mantener sincronizados.
5. **`UiIntent` es una `sealed interface`** con nombres de lo que el usuario hizo (`QuantityIncreased`, `PayClicked`), no de lo que debe pasar (`LoadData`).
6. **`UiEffect` solo para lo que ocurre una vez**: navegar, snackbar, abrir una app externa, lanzar la huella. Si debe sobrevivir a una rotación o volver a verse, es estado.
7. **Los mensajes no viajan como `String`**: el estado lleva un tipo (`PaymentError.Declined`) y la pantalla lo traduce con `stringResource`.

### ViewModel

8. **Una única entrada**: `fun onIntent(intent: UiIntent)`. Sin más métodos públicos.
9. **Estado en `MutableStateFlow` privado**, expuesto como `StateFlow`. Se modifica solo con `update { it.copy(...) }`.
10. **Efectos por `Channel`** (`Channel.BUFFERED`) expuesto con `receiveAsFlow()`. Un `SharedFlow` sin réplica pierde lo emitido mientras nadie recolecta.
11. **Depende de casos de uso**, nunca de repositorios, Retrofit o `Context`.
12. **Trabajo en `viewModelScope`**. Nada de `GlobalScope` ni de scopes propios.
13. **Argumentos de navegación por `SavedStateHandle`**. El estado que deba sobrevivir a la muerte del proceso (lo que el usuario escribió) también.
14. **Acciones con efecto en el servidor son idempotentes**: se ignora el intent si ya hay una petición en curso, y la compra lleva su `Idempotency-Key`.
15. **Sin lógica de negocio**: validar reglas es trabajo del caso de uso. El ViewModel traduce resultados a estado.

### Composables

16. **`Route` con estado, `Screen` sin estado.** La Route obtiene el ViewModel y recolecta; la Screen recibe `state` y `onIntent` y se puede previsualizar y probar sola.
17. **`collectAsStateWithLifecycle()`**, nunca `collectAsState()`: deja de recolectar cuando la pantalla no está visible.
18. **Los efectos se recolectan atados al ciclo de vida**, en un único sitio de la Route.
19. **Elevar el estado**: un composable reutilizable recibe valores y lambdas; no conoce el ViewModel.
20. **`modifier: Modifier = Modifier`** como primer parámetro opcional de todo composable público, aplicado al elemento raíz.
21. **Textos en `strings.xml`**; ningún literal visible en el código.
22. **Lectura diferida** para valores que cambian cada fotograma (ver `android-compose-animations`).
23. **`key` en listas diferidas** y parámetros estables para que los ítems que no cambian se omitan.
24. **Vista previa por cada estado relevante** (cargando, error, vacío, con datos), con el tema de la app.

### Navegación

25. **Rutas tipadas** con clases `@Serializable`. Solo identificadores como argumentos, nunca objetos.
26. **Cada feature expone su grafo** como extensión de `NavGraphBuilder` y recibe callbacks; no conoce las rutas de otras features. `:app` las conecta.
27. **La pantalla no recibe `NavController`**: recibe lambdas (`onBack`, `onPurchaseCompleted`).

## Situaciones que el patrón debe resolver

| Situación | Cómo |
|-----------|------|
| Formulario con validación | El texto escrito vive en el `UiState`; la validez es una propiedad derivada; los errores son tipos |
| Lista que se observa | El ViewModel convierte el `Flow` del caso de uso en `StateFlow` con `stateIn` |
| Acción con efecto en el servidor (pagar, enviar) | Se ignora el intent si ya hay una petición en curso; el botón refleja `Processing`; la petición lleva clave de idempotencia |
| Resultado que el usuario debe poder volver a ver | Va en el estado, no en un efecto |
| Navegar al terminar | Efecto, que la Route traduce en una llamada a su lambda |
| Límites que dependen de datos del servidor | Los calcula un caso de uso; el estado expone el máximo y la pantalla solo lo respeta |
| Contador o cuenta regresiva | Composable propio y pequeño, para no recomponer el resto |

La app muestra lo que el backend responde: las validaciones locales ayudan al usuario, pero no deciden.

## Lista de comprobación

- [ ] Contrato con `UiState` inmutable, `UiIntent` y `UiEffect` sellados.
- [ ] Estados excluyentes modelados con tipos, no con booleanos.
- [ ] ViewModel con una sola entrada `onIntent`, estado por `StateFlow`, efectos por `Channel`.
- [ ] Route y Screen separadas; la Screen no conoce el ViewModel ni el `NavController`.
- [ ] `collectAsStateWithLifecycle` y efectos recolectados con ciclo de vida.
- [ ] Sin textos literales; errores como tipos traducidos en la pantalla.
- [ ] Doble toque y rotación durante una petición no duplican la acción ni pierden el resultado.
- [ ] Vistas previas de los estados principales.
- [ ] Prueba de ViewModel por cada intent con lógica, usando fakes.

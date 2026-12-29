---
name: android-design-system
description: Sistema de diseño para apps Android en Jetpack Compose - tokens de color, tipografía, espaciado y forma, tema claro y oscuro con CompositionLocal, y componentes reutilizables del módulo core:designsystem. Usar al crear o modificar el tema, un token o un componente visual reutilizable (botón, campo de texto, tarjeta, barra superior), al decidir si algo va en core:designsystem o en core:ui, o al revisar que una pantalla no use colores, tamaños o estilos escritos a mano.
---

# Sistema de diseño

Un único lugar define cómo se ve la app. Las pantallas no eligen colores ni tamaños: piden tokens y usan componentes.

El código de este skill no se ha compilado; comprobarlo contra la versión de Compose y Material 3 instalada.

## Enfoque

**Tokens propios sobre Material 3.** `AppTheme` envuelve a `MaterialTheme`, le pasa los colores, la tipografía y las formas de la marca, y añade por `CompositionLocal` lo que Material no cubre (espaciado, colores semánticos como "éxito" o "advertencia"). Los componentes propios envuelven a los de Material.

Por qué no un sistema totalmente independiente de Material: salvo que la marca lo exija y haya equipo para mantenerlo, reimplementar botones, campos y hojas con su accesibilidad y sus estados no compensa. Lo que sí se garantiza es que las pantallas dependan de `AppTheme` y de los componentes `Eventos*`, nunca de `MaterialTheme` ni de los componentes de Material directamente; así un cambio de marca o incluso de librería base se hace en un módulo.

## Archivos de este skill

| Archivo | Cuándo leerlo |
|---------|---------------|
| [references/theme.md](references/theme.md) | Al definir o cambiar tokens, el tema, el modo oscuro o los `CompositionLocal` |
| [references/components.md](references/components.md) | Al crear o modificar un componente reutilizable |

## Dónde va cada cosa

| Elemento | Módulo |
|----------|--------|
| Tokens, `AppTheme`, componentes atómicos sin conocimiento del negocio (`AppButton`, `AppTextField`, `AppCard`, `AppTopBar`) | `:core:designsystem` |
| Componentes que muestran un concepto del dominio (`PriceText`, `TicketNumber`, `Countdown`, `StatusChip`) y formateadores | `:core:ui` |
| Composables que solo usa una pantalla | `components/` de esa feature, como `private` o `internal` |

`:core:designsystem` depende solo de Compose: no conoce `Event`, `Cents` ni ningún tipo de `:core:model`. Si un componente necesita un tipo de dominio, va en `:core:ui`.

## Reglas

### Tokens

1. **Ningún valor visual escrito a mano en una pantalla**: nada de `Color(0xFF...)`, `16.dp` de espaciado, `fontSize = 14.sp` ni `RoundedCornerShape(8.dp)`. Todo sale de `AppTheme`.
2. **Nombres por función, no por apariencia**: `colors.success`, no `colors.green`; `spacing.medium`, no `spacing.dp16`.
3. **Tres niveles**: paleta cruda (privada del módulo), tokens semánticos (lo que se expone) y, si hace falta, tokens de componente.
4. **Tokens inmutables**: `@Immutable data class` con `val`.
5. **`staticCompositionLocalOf`** para los tokens: cambian muy rara vez, y así no se rastrean lecturas individuales.
6. **Claro y oscuro desde el primer día**: cada token semántico tiene valor en los dos esquemas.
7. **Contraste AA**: texto normal 4.5:1 y texto grande 3:1 contra su fondo, en ambos esquemas.

### Componentes

8. **Prefijo común** para los componentes del sistema (en los ejemplos, `App`: `AppButton`, `AppCard`), de modo que se distingan de los de Material.
9. **Las pantallas no importan `androidx.compose.material3.*` para componentes** que ya existen en el sistema (`Button`, `TextField`, `Card`, `TopAppBar`). `Scaffold`, `Text`, `Icon` y los de disposición sí.
10. **API mínima**: `modifier` como primer parámetro opcional, estado elevado, contenido flexible mediante lambdas componibles cuando haga falta.
11. **Variantes por parámetro tipado** (`style: AppButtonStyle`), no con un componente por variante ni con booleanos que se combinan.
12. **Estados completos**: habilitado, deshabilitado, cargando, error, foco. Un botón con `loading` se deshabilita solo.
13. **Sin lógica de negocio ni cadenas fijas**: los textos llegan por parámetro.
14. **Accesibles por defecto**: zona táctil de 48 dp, `contentDescription` exigido en la firma cuando hay ícono, roles semánticos.
15. **Vista previa de cada componente** en claro, oscuro y fuente grande, con todas sus variantes.

### Uso

16. **Antes de crear un componente, buscar uno existente.** Si casi sirve, ampliarlo con un parámetro.
17. **Un componente nace en la feature** y sube a `:core:ui` o `:core:designsystem` cuando lo necesita una segunda pantalla.
18. **Dinero y fechas siempre con sus componentes** (`PriceText`, formateadores de `:core:ui`): los montos llegan en unidades menores y se formatean al mostrar; las fechas llegan en UTC y se muestran en la zona horaria que defina el producto.

## Tokens semánticos de ejemplo

Además de los roles de Material (primario, superficie, error), un producto suele necesitar los suyos:

| Token | Uso |
|-------|-----|
| `extendedColors.success` / `onSuccess` | Operación confirmada |
| `extendedColors.warning` / `onWarning` | Algo por vencer o que requiere atención |
| `extendedColors.highlight` / `onHighlight` | Elemento destacado |
| `extendedColors.accent` / `onAccent` | Acción o marca secundaria |
| `spacing.extraSmall` a `spacing.extraLarge` | Toda separación y relleno |

## Lista de comprobación

- [ ] Sin colores, tamaños de texto, espaciados ni formas escritos a mano fuera de `:core:designsystem`.
- [ ] El componente nuevo está en el módulo correcto y lleva el prefijo si es del sistema.
- [ ] Tokens con valor en claro y oscuro, y contraste suficiente.
- [ ] Componente con `modifier`, estados completos y vistas previas.
- [ ] Zona táctil de 48 dp y descripción para lectores de pantalla.
- [ ] Probado con fuente al 150 % sin texto cortado.

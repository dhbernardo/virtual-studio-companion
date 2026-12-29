# Tokens y tema

Código sin compilar; comprobar contra la versión de Compose y Material 3 instalada. Los valores de color y tamaño son marcadores: sustituirlos por los de la marca.

## Contenido

- [Paleta cruda](#paleta-cruda)
- [Tokens semánticos](#tokens-semánticos)
- [CompositionLocal](#compositionlocal)
- [El tema](#el-tema)
- [Acceso desde las pantallas](#acceso-desde-las-pantallas)
- [Modo oscuro y color dinámico](#modo-oscuro-y-color-dinámico)
- [Añadir un token](#añadir-un-token)

---

## Paleta cruda

Privada del módulo. Ninguna pantalla la ve.

```kotlin
// core/designsystem/.../Palette.kt
internal object Palette {
    val Purple40 = Color(0xFF5B3FD6)
    val Purple80 = Color(0xFFC9BEFF)
    val Green40 = Color(0xFF1B7F4B)
    val Green80 = Color(0xFF7FD9A8)
    val Amber40 = Color(0xFF8A5A00)
    val Amber80 = Color(0xFFFFC65C)
    val Gold40 = Color(0xFF7A5C00)
    val Gold80 = Color(0xFFFFD54F)
    val AccentPurple = Color(0xFF742284)
    val Neutral10 = Color(0xFF1B1B1F)
    val Neutral99 = Color(0xFFFFFBFF)
}
```

## Tokens semánticos

Lo que Material no cubre se modela con clases inmutables propias.

```kotlin
// core/designsystem/.../Tokens.kt
@Immutable
data class AppExtendedColors(
    val success: Color,
    val onSuccess: Color,
    val warning: Color,
    val onWarning: Color,
    val highlight: Color,
    val onHighlight: Color,
    val accent: Color,
    val onAccent: Color,
)

@Immutable
data class AppSpacing(
    val extraSmall: Dp = 4.dp,
    val small: Dp = 8.dp,
    val medium: Dp = 16.dp,
    val large: Dp = 24.dp,
    val extraLarge: Dp = 32.dp,
)

internal val LightExtendedColors = AppExtendedColors(
    success = Palette.Green40,
    onSuccess = Color.White,
    warning = Palette.Amber40,
    onWarning = Color.White,
    highlight = Palette.Gold40,
    onHighlight = Color.White,
    accent = Palette.AccentPurple,
    onAccent = Color.White,
)

internal val DarkExtendedColors = AppExtendedColors(
    success = Palette.Green80,
    onSuccess = Palette.Neutral10,
    warning = Palette.Amber80,
    onWarning = Palette.Neutral10,
    highlight = Palette.Gold80,
    onHighlight = Palette.Neutral10,
    accent = Palette.AccentPurple,
    onAccent = Color.White,
)
```

Los roles estándar (primario, superficie, error, contorno) se definen con los `ColorScheme` de Material:

```kotlin
internal val LightColorScheme = lightColorScheme(
    primary = Palette.Purple40,
    onPrimary = Color.White,
    background = Palette.Neutral99,
    onBackground = Palette.Neutral10,
    // ... resto de roles
)

internal val DarkColorScheme = darkColorScheme(
    primary = Palette.Purple80,
    onPrimary = Palette.Neutral10,
    background = Palette.Neutral10,
    onBackground = Palette.Neutral99,
    // ... resto de roles
)
```

Tipografía y formas, con los tipos de Material:

```kotlin
internal val AppTypography = Typography(
    titleLarge = TextStyle(fontWeight = FontWeight.SemiBold, fontSize = 22.sp, lineHeight = 28.sp),
    bodyLarge = TextStyle(fontWeight = FontWeight.Normal, fontSize = 16.sp, lineHeight = 24.sp),
    labelLarge = TextStyle(fontWeight = FontWeight.Medium, fontSize = 14.sp, lineHeight = 20.sp),
    // ... resto de estilos
)

internal val AppShapes = Shapes(
    small = RoundedCornerShape(8.dp),
    medium = RoundedCornerShape(12.dp),
    large = RoundedCornerShape(20.dp),
)
```

## CompositionLocal

```kotlin
internal val LocalExtendedColors = staticCompositionLocalOf<AppExtendedColors> {
    error("AppTheme no está en la composición")
}

internal val LocalSpacing = staticCompositionLocalOf { AppSpacing() }
```

- `staticCompositionLocalOf` no rastrea quién lee el valor: si cambia, recompone todo el contenido del proveedor. Es lo adecuado para tokens, que cambian solo al alternar claro y oscuro.
- `compositionLocalOf` rastrea cada lectura; se reserva para valores que cambian a menudo.
- El valor por defecto de los colores lanza un error a propósito: usar un componente fuera de `AppTheme` falla de inmediato en vez de pintar colores sin definir.
- `CompositionLocal` es para datos transversales del árbol de interfaz (tema, densidad). No usarlo para pasar ViewModels, repositorios ni estado de pantalla.

## El tema

```kotlin
// core/designsystem/.../AppTheme.kt
@Composable
fun AppTheme(
    darkTheme: Boolean = isSystemInDarkTheme(),
    content: @Composable () -> Unit,
) {
    val colorScheme = if (darkTheme) DarkColorScheme else LightColorScheme
    val extendedColors = if (darkTheme) DarkExtendedColors else LightExtendedColors

    CompositionLocalProvider(
        LocalExtendedColors provides extendedColors,
        LocalSpacing provides AppSpacing(),
    ) {
        MaterialTheme(
            colorScheme = colorScheme,
            typography = AppTypography,
            shapes = AppShapes,
            content = content,
        )
    }
}

object AppTheme {
    val colors: ColorScheme
        @Composable @ReadOnlyComposable get() = MaterialTheme.colorScheme

    val extendedColors: AppExtendedColors
        @Composable @ReadOnlyComposable get() = LocalExtendedColors.current

    val typography: Typography
        @Composable @ReadOnlyComposable get() = MaterialTheme.typography

    val shapes: Shapes
        @Composable @ReadOnlyComposable get() = MaterialTheme.shapes

    val spacing: AppSpacing
        @Composable @ReadOnlyComposable get() = LocalSpacing.current
}
```

La función y el objeto comparten nombre a propósito: `AppTheme { ... }` aplica el tema y `AppTheme.colors` lo consulta.

## Acceso desde las pantallas

```kotlin
Text(
    text = stringResource(R.string.label_featured),
    style = AppTheme.typography.labelLarge,
    color = AppTheme.extendedColors.onHighlight,
    modifier = Modifier
        .background(AppTheme.extendedColors.highlight, AppTheme.shapes.small)
        .padding(horizontal = AppTheme.spacing.small, vertical = AppTheme.spacing.extraSmall),
)
```

Las pantallas usan `AppTheme`, no `MaterialTheme`. Aunque hoy devuelvan lo mismo, es la costura que permite cambiar la base sin tocar las features.

## Modo oscuro y color dinámico

- El tema sigue al sistema con `isSystemInDarkTheme()`.
- **Sin color dinámico** (Material You) cuando la marca y los colores semánticos deben ser los mismos para todos los usuarios.
- Con `enableEdgeToEdge()` en la actividad, el contenido se dibuja bajo las barras del sistema: cada pantalla respeta los márgenes con el `padding` que entrega `Scaffold` o con `WindowInsets`.
- Las ilustraciones e íconos usan `tint` con tokens, no colores incrustados, para adaptarse a ambos esquemas.

## Añadir un token

1. Comprobar que no existe ya uno con esa función.
2. Añadir el color crudo a `Palette` si hace falta.
3. Añadir la propiedad a la clase de tokens, con valor en claro **y** en oscuro.
4. Verificar el contraste con su par `on...`.
5. Usarlo desde `AppTheme`. Nunca importar `Palette` fuera del módulo.

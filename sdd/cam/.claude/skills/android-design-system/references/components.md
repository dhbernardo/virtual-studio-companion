# Componentes

Código sin compilar; comprobar contra la versión de Compose y Material 3 instalada.

## Contenido

- [Anatomía de un componente del sistema](#anatomía-de-un-componente-del-sistema)
- [Botón](#botón)
- [Campo de texto](#campo-de-texto)
- [Componentes de dominio en core:ui](#componentes-de-dominio-en-coreui)
- [Contenido flexible con slots](#contenido-flexible-con-slots)
- [Vistas previas](#vistas-previas)
- [Errores frecuentes](#errores-frecuentes)

---

## Anatomía de un componente del sistema

- Vive en `:core:designsystem`, con prefijo `Eventos`.
- Envuelve al componente de Material y fija lo que la marca decide (forma, colores, altura mínima), dejando abierto solo lo que las pantallas necesitan variar.
- Parámetros en este orden: datos obligatorios, callbacks, `modifier`, opcionales.
- No guarda estado de negocio; el estado puramente visual (presionado, foco) lo gestiona Material.
- Los textos llegan por parámetro.

## Botón

```kotlin
enum class AppButtonStyle { Primary, Secondary, Text, Accent }

@Composable
fun AppButton(
    text: String,
    onClick: () -> Unit,
    modifier: Modifier = Modifier,
    style: AppButtonStyle = AppButtonStyle.Primary,
    enabled: Boolean = true,
    loading: Boolean = false,
    leadingIcon: ImageVector? = null,
) {
    val colors = when (style) {
        AppButtonStyle.Primary -> ButtonDefaults.buttonColors()
        AppButtonStyle.Secondary -> ButtonDefaults.filledTonalButtonColors()
        AppButtonStyle.Text -> ButtonDefaults.textButtonColors()
        AppButtonStyle.Accent -> ButtonDefaults.buttonColors(
            containerColor = AppTheme.extendedColors.accent,
            contentColor = AppTheme.extendedColors.onAccent,
        )
    }

    Button(
        onClick = onClick,
        modifier = modifier.heightIn(min = 48.dp),
        enabled = enabled && !loading,
        colors = colors,
        shape = AppTheme.shapes.medium,
    ) {
        if (loading) {
            CircularProgressIndicator(
                modifier = Modifier.size(18.dp),
                strokeWidth = 2.dp,
                color = LocalContentColor.current,
            )
        } else {
            if (leadingIcon != null) {
                Icon(imageVector = leadingIcon, contentDescription = null, modifier = Modifier.size(18.dp))
                Spacer(Modifier.width(AppTheme.spacing.small))
            }
            Text(text = text, style = AppTheme.typography.labelLarge)
        }
    }
}
```

- `loading` deshabilita el botón: es la defensa visual contra el doble toque en acciones como pagar. La defensa real está en el ViewModel y en la clave de idempotencia.
- El ícono es decorativo (`contentDescription = null`) porque el texto ya describe la acción.
- Los `dp` de tamaño de ícono y altura mínima son tokens de componente: constantes dentro del módulo, no visibles fuera.

## Campo de texto

```kotlin
@Composable
fun AppTextField(
    value: String,
    onValueChange: (String) -> Unit,
    label: String,
    modifier: Modifier = Modifier,
    enabled: Boolean = true,
    errorText: String? = null,
    supportingText: String? = null,
    keyboardType: KeyboardType = KeyboardType.Text,
    imeAction: ImeAction = ImeAction.Next,
    visualTransformation: VisualTransformation = VisualTransformation.None,
    trailingIcon: @Composable (() -> Unit)? = null,
) {
    OutlinedTextField(
        value = value,
        onValueChange = onValueChange,
        modifier = modifier.fillMaxWidth(),
        enabled = enabled,
        label = { Text(label) },
        isError = errorText != null,
        supportingText = (errorText ?: supportingText)?.let { message -> { Text(message) } },
        singleLine = true,
        keyboardOptions = KeyboardOptions(keyboardType = keyboardType, imeAction = imeAction),
        visualTransformation = visualTransformation,
        trailingIcon = trailingIcon,
        shape = AppTheme.shapes.small,
    )
}
```

- El error se muestra bajo el campo y marca `isError`, que los lectores de pantalla anuncian.
- Para la contraseña, la pantalla pasa `PasswordVisualTransformation()` y un `trailingIcon` para mostrarla u ocultarla.
- El campo no valida: recibe `errorText` ya decidido por la pantalla a partir del estado.

## Componentes de dominio en core:ui

Conocen tipos de `:core:model` y centralizan el formato.

```kotlin
// core/ui
// La configuración regional y la moneda las fija el producto
private val MoneyFormat: NumberFormat = NumberFormat.getCurrencyInstance(Locale.getDefault())

fun Cents.formatMoney(): String = MoneyFormat.format(value / 100.0)

@Composable
fun PriceText(
    amount: Cents,
    modifier: Modifier = Modifier,
    style: TextStyle = AppTheme.typography.bodyLarge,
) {
    Text(text = amount.formatMoney(), style = style, modifier = modifier)
}

@Composable
fun TicketNumber(
    number: Int,
    modifier: Modifier = Modifier,
    isHighlighted: Boolean = false,
) {
    val container = if (isHighlighted) AppTheme.extendedColors.highlight else AppTheme.colors.surfaceVariant
    val content = if (isHighlighted) AppTheme.extendedColors.onHighlight else AppTheme.colors.onSurfaceVariant
    val description = if (isHighlighted) {
        stringResource(R.string.ticket_number_highlighted, number)
    } else {
        stringResource(R.string.ticket_number, number)
    }

    Text(
        text = number.toString().padStart(4, '0'),
        style = AppTheme.typography.titleLarge,
        color = content,
        modifier = modifier
            .background(container, AppTheme.shapes.small)
            .padding(horizontal = AppTheme.spacing.medium, vertical = AppTheme.spacing.small)
            .semantics { contentDescription = description },
    )
}
```

- El paso de unidades menores a la moneda que se muestra ocurre **solo** en `formatMoney`. Ningún otro punto de la app divide entre 100.
- El elemento destacado se distingue por color **y** por su descripción hablada; en pantalla se acompaña de un ícono o etiqueta.
- Fechas: un formateador en `:core:ui` convierte `Instant` a la zona horaria que defina el producto (la del dispositivo o una fija del negocio). Las pantallas no construyen formatos por su cuenta.

## Contenido flexible con slots

Cuando un componente debe aceptar contenido variado, recibe lambdas componibles en lugar de acumular parámetros.

```kotlin
@Composable
fun AppCard(
    modifier: Modifier = Modifier,
    onClick: (() -> Unit)? = null,
    header: @Composable (() -> Unit)? = null,
    content: @Composable ColumnScope.() -> Unit,
) {
    val shape = AppTheme.shapes.medium
    val body: @Composable () -> Unit = {
        Column {
            header?.invoke()
            Column(
                modifier = Modifier.padding(AppTheme.spacing.medium),
                verticalArrangement = Arrangement.spacedBy(AppTheme.spacing.small),
                content = content,
            )
        }
    }

    if (onClick != null) {
        Card(onClick = onClick, modifier = modifier, shape = shape) { body() }
    } else {
        Card(modifier = modifier, shape = shape) { body() }
    }
}
```

La tarjeta de un evento se compone en la feature con `AppCard`, la imagen en `header` y, dentro, `PriceText` y `Countdown`.

## Vistas previas

Cada componente lleva vistas previas con todas sus variantes, en claro, oscuro y fuente grande.

```kotlin
@AppPreviews
@Composable
private fun AppButtonPreview() {
    AppTheme {
        Column(
            modifier = Modifier.padding(AppTheme.spacing.medium),
            verticalArrangement = Arrangement.spacedBy(AppTheme.spacing.small),
        ) {
            AppButton(text = "Comprar", onClick = {})
            AppButton(text = "Pagar", onClick = {}, style = AppButtonStyle.Accent)
            AppButton(text = "Cancelar", onClick = {}, style = AppButtonStyle.Text)
            AppButton(text = "Procesando", onClick = {}, loading = true)
            AppButton(text = "No disponible", onClick = {}, enabled = false)
        }
    }
}
```

Los textos escritos a mano solo se admiten en vistas previas.

## Errores frecuentes

| Error | Solución |
|-------|----------|
| Copiar un componente para cambiarle un color | Añadir una variante al existente |
| `Modifier.padding(16.dp)` en una pantalla | `AppTheme.spacing.medium` |
| Componente del sistema que recibe un `Event` | Moverlo a `:core:ui` o recibir los valores sueltos |
| Aplicar `modifier` a un hijo en vez de a la raíz | Aplicarlo una vez, al elemento raíz |
| Booleanos que se combinan (`isPrimary`, `isAccent`, `isText`) | Un parámetro `style` de tipo enumerado |
| Altura fija en un contenedor de texto | `heightIn(min = ...)`, para que crezca con la fuente |
| Ícono clicable sin descripción | `contentDescription` obligatorio en la firma |
| Dividir unidades menores entre 100 en una pantalla | `PriceText` o `formatMoney()` |

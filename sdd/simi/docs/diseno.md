# Sistema de diseño de Maki Simi

Actualizado: 2026-10-22. Cómo usar y ampliar la identidad visual que definió la funcionalidad 012 (dirección «expresiva
y lúdica»: fondo menta, turquesa de marca, naranja de acento, Nunito, esquinas grandes con una esquina protagonista y el
menú en píldora). La ley es P5 de [constitution.md](constitution.md); los requisitos, `specs/012-identidad-visual/spec.md`;
los valores de partida y las decisiones (D-01 a D-14), su `plan.md` (§5). Si este documento y el código no coinciden,
manda el código y sus pruebas, y se corrige este documento.

## En una frase

Toda la identidad vive en `:core:designsystem`: las pantallas leen `MakiTheme.*` y componen con los `Maki*`, nunca
con valores escritos a mano ni con componentes o iconos de Material. Lo que falte (un tamaño, un color, una variante)
se añade allí como token o componente, con su prueba.

## Usar `MakiTheme`

`LaunchRoute` aplica `MakiTheme(darkTheme = …)` una sola vez con el tema efectivo (preferencia guardada o modo del
sistema); las pantallas no lo vuelven a aplicar. Las vistas previas y las pruebas sí lo envuelven:
`MakiTheme(darkTheme = true) { … }`. Fuera del sistema de diseño no se lee `MaterialTheme.*`: `MakiTheme.colors`
es el mismo `ColorScheme`.

| Acceso | Tipo | Contiene |
|--------|------|----------|
| `MakiTheme.colors` | `ColorScheme` de Material 3 | todos los papeles, asignados a mano en claro y en oscuro (ver «Paleta») |
| `MakiTheme.extendedColors` | `MakiExtendedColors` | `accent` (naranja), `accentContainer`, `accentText`, `success`, `warning`, `highlight` y `highlightContainer`, cada uno con su `on…` |
| `MakiTheme.categoryPalette` | `MakiCategoryPalette` | las seis familias de categoría y la neutra; `of(MakiCategoryFamily)` devuelve una |
| `MakiTheme.typography` | `Typography` de Material | los quince papeles en Nunito |
| `MakiTheme.shapes` | `Shapes` de Material | `extraSmall` y `small` 8, `medium` 16, `large` y `extraLarge` 28 |
| `MakiTheme.extendedShapes` | `MakiExtendedShapes` | radios `small`, `medium`, `large`; formas `pill`, `chip`, `iconButton`, `field` y `hero(corner)` |
| `MakiTheme.spacing` | `MakiSpacing` | `extraSmall` 4, `small` 8, `medium` 16, `large` 24, `extraLarge` 32, `huge` 48 |
| `MakiTheme.sizes` | `MakiSizes` | tabla siguiente |
| `MakiTheme.shadows` | `MakiShadows` | sombras de los bocetos, claras u oscuras según el tema (ver «Sombras») |
| `MakiTheme.alpha` | `MakiAlpha` | `disabled` 0,38: un control deshabilitado conserva su tono con esa opacidad |
| `MakiTheme.motion` | `MakiMotion` | duraciones en ms: `short` 150 (realces), `medium` 250 (resalte de la píldora, el avatar entre secciones, la cabecera del catálogo) |

| `MakiSizes` | dp | Para qué |
|-------------|----|----------|
| `touchTarget` | 48 | zona táctil mínima de todo lo pulsable |
| `iconSmall` / `iconMedium` / `iconLarge` | 18 / 24 / 40 | icono en botón de texto, etiqueta o menú / icono por defecto / icono del mensaje de estado e indicador de carga |
| `illustration` | 120 | ilustraciones; por debajo, el escenario no muestra su indicador ni su error |
| `illustrationLarge` | 200 | las ilustraciones de la introducción (010); con la letra grande el texto se desplaza y la ilustración no encoge |
| `avatarBubble` / `avatarStrip` | 56 / 64 | círculo de la cara y alto mínimo de la franja de la cabecera del catálogo (003) |
| `strokeThin` / `strokeMedium` / `strokeThick` | 1 / 2 / 3 | trazos; `strokeMedium` es el borde de chips y del botón de contorno |
| `dock` / `dockMargin` | 64 / 12 | alto mínimo de la píldora del menú y su separación del borde |
| `tileIcon` / `tileMark` | 44 / 28 | cuadrado del icono de una tarjeta de categoría y su marca |
| `chip` | 36 | alto mínimo de un chip |
| `logoBadge` | 52 | insignia del logo |
| `statusDot` | 10 | punto «Reproduciendo» de la fila en curso |
| `floatingLarge` | 68 | el lápiz del traductor |

### Tipografía

Nunito, empaquetada como un archivo variable (`core/designsystem/src/main/res/font/nunito_wght.ttf`, licencia en
`NUNITO-OFL.txt`) y declarada en los pesos 600 y 900 con carga local opcional. Si el archivo no carga, el 900 sale en
`sans-serif-black` y el 600 en la negrita del sistema, sin fallar (RF-015). Todos los tamaños van en `sp`.

| Papeles | Peso | Tamaños (sp) | Uso actual |
|---------|------|--------------|------------|
| `display*` | Black (900) | 57 / 45 / 36 | sin uso todavía |
| `headline*` | Black | 32 / 28 / 24 | `headlineLarge`: título de pantalla (Ajustes, detalle de una seña) |
| `title*` | Black | 22 / 16 / 14 | `titleMedium`: nombre de categoría, glosa de una fila, título de un mensaje de estado |
| `body*` | SemiBold (600) | 16 / 14 / 12 | `bodyLarge`: campos; `bodyMedium`: recuentos, palabras, textos de apoyo |
| `label*` | SemiBold | 14 / 12 / 11 | `labelLarge`: botones, chips, píldora; `labelMedium`: etiquetas |

Las pantallas usan los estilos tal cual: no cambian `fontWeight` ni `fontSize`. Si falta un estilo, se añade al sistema
de diseño, donde `MakiTypographyTest` comprueba la familia y los pesos de los quince papeles.

## Paleta por papeles

La paleta cruda (`MakiPalette`) es privada del módulo; las pantallas solo ven papeles. Los valores completos de los dos
temas están en la tabla de §5 del plan 012 y `MakiThemeContrastTest` comprueba que cada papel tiene exactamente ese
valor. Lo esencial:

| Papel | Claro | Oscuro | Encima va | Se usa en |
|-------|-------|--------|-----------|-----------|
| `colors.background` | #F4FAF9 menta | #0B1F1E | `onBackground` (tinta #0F2B2A / menta pálida #E3F4F1) | fondo de cada sección |
| `colors.surface` | #FFFFFF | #12302E | `onSurface`, `onSurfaceVariant`, `primary`, `accentText`, `error` | tarjetas, filas, campos, píldora, botón neutro y de contorno, chips con borde |
| `colors.surfaceContainer*`, `surfaceVariant` | #F9FCFB a #DDEAE7 | #0F2928 a #21443F | `onSurface`, `onSurfaceVariant` | hoja inferior, menús, chips de elección, etiqueta neutra |
| `colors.onSurfaceVariant` | #4E6B69 tinta atenuada | #A9C7C3 | — | textos secundarios, ayuda, recuentos, palabras de una fila; nunca sobre la escena del avatar (regla 8) |
| `colors.primary` | #0A766C turquesa pleno | #7FD8CC | `onPrimary` (blanco / tinta) | ítem activo de la píldora, botón de icono `Filled`, insignia del logo; texto y borde del botón de contorno, campo con foco, indicador de carga |
| `colors.primaryContainer` | #D7F3EF turquesa claro | #164A45 | `onPrimaryContainer` (turquesa pleno / #BFEDE6) | botón secundario y tonal, chip relleno, etiqueta informativa, escena del traductor, tarjeta «Acerca de» |
| `extendedColors.accent` | #F2894A naranja vivo | #F59B63 | `onAccent` (tinta en los dos temas) | botón principal, botón de icono `Accent`, lápiz, chip de la palabra que suena |
| `extendedColors.accentText` | #A9531A | #FFB78A | — (es el color del texto o del punto) | texto y puntos naranjas sobre fondos claros |
| `extendedColors.highlightContainer` | #FFE4D1 naranja claro | #4A2E1E | `onHighlightContainer`, `onSurfaceVariant`; `accentText` solo para el punto | fila de la seña que suena |
| `extendedColors.accentContainer` | #FFE4D1 | #4A2E1E | `onAccentContainer` | contenedor del naranja; sin uso en pantallas todavía |
| `extendedColors.highlight` | tinta | menta pálida | `onHighlight` | letra en curso dentro del chip discontinuo |
| `colors.inverseSurface` | tinta | menta pálida | `inverseOnSurface`; la acción, en `inversePrimary` | avisos (`MakiSnackbarHost`) |
| `colors.outline` | #6F8F8B | #7FA19C | — | bordes de chips y campos |
| `error`, `success`, `warning` y sus contenedores | | | su `on…` | solo en mensajes de ese tipo (RF-001) |

`secondary*` repite `primary*` y `tertiary*` es la familia del naranja: existen para que ningún componente de Material
salga de la paleta. En las pantallas, el naranja es `extendedColors.accent` y `accentText`.

### Reglas de contraste

Umbrales de RNF-001, en claro y en oscuro: 4,5 a 1 para texto; 3 a 1 para iconos, bordes y texto grande (las marcas
«Aa» y «12»). De ahí salen las reglas de A-07 y A-09:

1. **Sobre el naranja, tinta.** `accent` lleva siempre `onAccent`, que es la tinta en los dos temas; blanco sobre ese
   naranja da 2,5 a 1.
2. **Blanco solo sobre los tonos plenos oscuros.** En las pantallas de la identidad, el único relleno con texto o
   icono claro es `primary` con `onPrimary` (5,5 a 1 en claro). En claro también llevan blanco su copia `secondary`, el
   naranja oscuro `tertiary` (`onTertiary`) y los rellenos de estado `error`, `success` y `warning` (con su `on…`),
   que hoy no usa ninguna pantalla. En oscuro todos esos rellenos son claros y su `on…` es la tinta: usa siempre el
   par, nunca `Color.White`.
3. **Sobre los tonos claros, su tono oscuro.** `primaryContainer`, `accentContainer`, `highlightContainer` y los
   contenedores de categoría llevan su `on…` (o `onSurfaceVariant` para lo secundario), nunca blanco.
4. **Texto naranja, `accentText`.** El naranja vivo no llega a 4,5 a 1 sobre blanco; el texto naranja sobre
   `surface` o `background` usa `accentText`. Sobre `highlightContainer` (la fila que suena) solo el punto: como texto
   da 4,4 a 1 en claro, y `MakiThemeContrastTest` lo comprueba como gráfico (3 a 1).
5. **El turquesa vivo (#17B3A3) es decorativo.** Ni lleva texto ni es color de texto (2,6 a 1 con blanco). Hoy no hay
   ningún papel público que lo exponga: si una pantalla lo necesita como adorno, se añade un token.
6. **Papeles fijos: cada `onXFixedVariant` solo sobre su `XFixed`.** `onXFixed` vale sobre `XFixed` y sobre
   `XFixedDim`; `onXFixedVariant` solo sobre `XFixed` (sobre `XFixedDim` da 3,3 a 1 en `primary` y 3,7 a 1 en
   `tertiary`). Son iguales en los dos temas, como en Material, y ningún componente de Material 3 1.4.0 los usa: están
   para que el esquema quede completo.
7. **Bordes que delimitan, `outline`.** `outlineVariant` (1,3 a 1 sobre blanco) solo sirve para separadores
   decorativos. Los componentes de Material que traen ese borde por defecto lo cambian por `outline`: `MakiMenuButton`
   y el chip sin elegir de `MakiChoiceChips` ya lo hacen (`MakiComponentsTest` lo comprueba).
8. **Sobre la escena del avatar, la tinta.** Lo que el escenario pinta sin tarjeta encima de la escena, la etiqueta de
   `MakiLoadingIndicator` («Preparando el avatar…»), va en `onSurface`: la tinta atenuada da de 4,1 a 4,4 a 1 sobre el
   tono `scene` de `Lilac`, `Coral`, `Rose` y `Neutral` en claro (tercera ronda de la certificación de la 012). El
   anillo, que es un gráfico, sigue en `primary`.
9. **Sobre un color de escena elegido, su `content`.** Con un color de escena (004, D-05) el escenario pinta la
   etiqueta y el anillo de `MakiLoadingIndicator` con el `content` de ese color (`contentColor`), y la muestra elegida
   pinta su marca igual: la tinta en los colores claros y la menta pálida en los oscuros. Ni `onSurface` ni `primary`
   valen ahí: sobre Pizarra el anillo en `primary` daba 1,6 a 1. Ver «Colores de escena».

`MakiThemeContrastTest` recorre la lista de pares (`pairsOf`, con `text(…)` a 4,5 y `graphic(…)` a 3), los textos y
recuentos sobre cada contenedor de categoría, cada icono sobre su cuadrado, la etiqueta del indicador de carga sobre la
escena y el contenedor de cada familia, el tinte del traductor y los fondos, y compara cada papel con la tabla de §5.
Si cambias un valor, cambian en el mismo commit la paleta, la tabla de la prueba y la de §5 del plan; si una pantalla
pone un color sobre otro en una combinación nueva, el par se añade a `pairsOf`.

**Pares de los componentes nuevos de la 004** (D-10, A-24). `MakiThemeContrastTest` («los componentes nuevos
contrastan en claro y en oscuro») toma los colores de las mismas funciones que pintan los componentes
(`sliderPaletteOf` y `switchPaletteOf`), así que un cambio en el componente cambia la prueba:

| Par | Umbral | Claro | Oscuro |
|-----|--------|-------|--------|
| `MakiSlider`: pista activa y pulgar (`primary`) sobre `surface` | 3 a 1 | 5,5 | 8,5 |
| `MakiSlider`: pista inactiva (`outline`) sobre `surface` | 3 a 1 | 3,5 | 5,0 |
| `MakiSwitchRow` encendido: pista (`primary`) sobre `surface` | 3 a 1 | 5,5 | 8,5 |
| `MakiSwitchRow` encendido: pulgar (`onPrimary`) sobre la pista | 3 a 1 | 5,5 | 9,0 |
| `MakiSwitchRow` apagado: borde de la pista (`outline`) sobre `surface` | 3 a 1 | 3,5 | 5,0 |
| `MakiSwitchRow` apagado: pulgar (`outline`) sobre la pista (`surface`) | 3 a 1 | 3,5 | 5,0 |
| `MakiConfirmDialog`: botones (`primary`) sobre `surfaceContainerHigh` | 4,5 a 1 | 4,7 | 7,3 |

Apagado, la pista del interruptor es `surface` con borde `outline`, no `surfaceContainerHighest`: sobre ese tono el
pulgar en `outline` no llega a 3 a 1 en claro. `MakiOptionRow`, `MakiNavigationRow` y `MakiSwatchChoices` solo usan
pares que ya estaban en `pairsOf` (texto en `onSurface`, subtítulo en `onSurfaceVariant`, marcas en `primary`, borde
`outline`) o los de los colores de escena.

### Familias de categoría

Cinco tonos por familia (`MakiCategoryColor`): `container` (tarjeta), `onContainer` (su texto: tinta en claro, menta
pálida en oscuro), `iconContainer` (cuadrado del icono), `icon` (trazo de la marca) y `scene` (forma de la escena en
la cabecera del catálogo). En oscuro, contenedor y cuadrado se apagan y el icono pasa a su tono intenso claro.

| Familia | Claro: `container` / `iconContainer` / `icon` / `scene` | Categorías (RF-007) |
|---------|---------------------------------------------------------|---------------------|
| `Lilac` | #EBE6FF / #B9A7FF / #2E1F7A / #DCD3FF | Alfabeto, Preguntas y pronombres, Colegio, Adjetivos |
| `Sky` | #E1F1FF / #7CC8FF / #0D3B66 / #CDE7FF | Números, Ropa, Tiempo |
| `Sun` | #FFF1CC / #FFD166 / #6B4A00 / #FFE7A8 | Saludos, Casa, Lugares, Religión |
| `Coral` | #FFE3DE / #FF8A7A / #6B1D14 / #FFD1C9 | Familia, Colores, Deportes y juegos, Verbos |
| `Lime` | #EAF6D4 / #B6E36B / #2F5A00 / #DCEFB8 | Cuerpo y salud, Animales, Naturaleza |
| `Rose` | #FFE2F0 / #FFA3D1 / #7A1F4C / #FFD0E6 | Comida, Profesiones |
| `Neutral` | #D7F3EF / #FFFFFF / #0A766C / #C3E9E3 | cualquier categoría que la tabla no conozca |

Las familias no saben nada del catálogo: la tabla que asigna familia y marca a cada categoría vive en
`feature/catalog/presentation/.../CategoryAppearance.kt` (P2).

## Formas y esquina protagonista

Cuatro radios (RF-003, D-03): pequeño 8, medio 16, grande 28 y píldora. `MakiTokensTest` comprueba sus valores y
que ninguna forma del sistema de diseño escriba su radio a mano, que es por donde entraría un quinto.

| Forma | Radio | Se usa en |
|-------|-------|-----------|
| `extendedShapes.pill` | 50 % | píldora del menú y su resalte, etiquetas, chips de elección, campos de una línea (la búsqueda), círculos (icono del mensaje de estado, punto de la fila) |
| `extendedShapes.chip`, `field` | 28 fijo | chips y campos de varias líneas: píldora con una línea, rectángulo de esquinas grandes cuando el texto crece |
| `extendedShapes.fieldFor(maxLines)` | 50 % o 28 | la forma de `MakiTextField`: `pill` con `maxLines = 1`, que sigue siendo píldora cuando la letra grande lo hace más alto que 56 dp; `field` con varias líneas |
| `extendedShapes.iconButton` | 16 | botones de icono y flotantes (cuadrados redondeados, nunca círculos), cuadrado del icono de una tarjeta |
| `shapes.large` | 28 | botones de texto que no son el principal |
| `shapes.medium` | 16 | avisos, botón de menú |
| `shapes.extraLarge` | 28 | hoja inferior |
| `extendedShapes.hero(corner)` | tres esquinas 28 y `corner` 8 | piezas protagonistas |
| `extendedShapes.iconHero(corner)` | tres esquinas 16 y `corner` 8 | botones de icono protagonistas (pausar, encuadre): en 48 dp, las de 28 lo volverían casi un círculo |

**La esquina protagonista** (`MakiHeroCorner`: `TopStart`, `TopEnd`, `BottomStart`, `BottomEnd`, relativas al sentido
de lectura) solo la llevan las piezas protagonistas de una pantalla, siempre a través de `hero(corner)` o del parámetro
`corner` de un componente:

| Pieza | Esquina pequeña |
|-------|-----------------|
| `MakiButton` `Primary` | `BottomStart` (fija) |
| Lápiz del traductor (`MakiFloatingButton` `Accent`, `large`: 68 dp) | `BottomEnd` |
| Pausar y reanudar (`MakiFloatingButton` `Filled`, `iconHero`) | `BottomStart` |
| Encuadre (`MakiFloatingButton`, `iconHero`) | `BottomEnd` |
| `MakiCard` | la que reciba; por defecto `BottomStart` (la tarjeta «Acerca de» usa `TopStart`) |
| `MakiCategoryTile` | `heroCornerFor(index)`: `BottomStart`, `BottomEnd`, `TopEnd`, `TopStart` y vuelta a empezar |
| Escena `Panel` de la cabecera del catálogo | `BottomStart` |
| `MakiLogoBadge` | `BottomStart` (fija) |
| Fila de la seña que suena (`SignRow`) | `BottomStart`; las demás filas no tienen fondo y recortan su pulsación a `shapes.medium` |

Los chips, los campos, las etiquetas y los demás botones de icono no llevan esquina protagonista. Nunca se escribe un
`RoundedCornerShape(…)`, un `CircleShape` ni otra forma de Compose fuera del sistema de diseño: un círculo es
`extendedShapes.pill` sobre un cuadrado (`check_design_tokens.py` lo vigila).

## Sombras

Las sombras son las de los bocetos, un `box-shadow` difuso y desplazado hacia abajo (A-10), y las pinta
`makiShadow(shadow, shape)` con `Modifier.dropShadow` de Compose, por software e igual desde API 26. Las pantallas no
las piden por su valor: las ponen los componentes.

| `MakiShadows` | Claro: desplazamiento / desenfoque (dp), color | La llevan |
|---------------|------------------------------------------------|-----------|
| `card` | 8 / 22, tinta al 8 % | `MakiCard` (salvo `elevated = false`), y con `elevated` el campo y el botón de icono: la búsqueda y «Atrás» |
| `floating` | 8 / 20, tinta al 10 % | flotantes neutros y tonales |
| `floatingFilled` | 8 / 20, tinta al 14 % | flotante relleno (pausar) |
| `accent` | 8 / 20, naranja al 34 % | flotante de acento (el lápiz) |
| `button` | 12 / 28, naranja al 32 % | `MakiButton` `Primary`, salvo `elevated = false` |
| `dock` | 14 / 34, tinta al 16 % | la píldora del menú |

En oscuro van en negro, más densas (del 24 al 40 %), y los halos en el naranja de noche. Sin sombra: la escena del
avatar, las tarjetas de categoría, las tarjetas de color como «Acerca de» y todo lo deshabilitado.

La sombra se pinta fuera de la pieza, hasta su desenfoque más allá y por abajo su desplazamiento más
(`MakiShadow.room()`): no hay que recortarla. Un `Popup` mide justo su contenido, así que el que lleve algo con sombra
deja dentro ese margen y lo descuenta al colocarse (`ShadowRoom` en `TranslateScreen`, `room()` en la tarjeta de error
del escenario). Ese margen también recibe los toques: no pasa del margen que la pieza ya tiene hacia el borde del hueco
(la columna de flotantes, en ningún lado) ni, bajo el lápiz, del hueco sobre la píldora; `MakiTokensTest` comprueba que
el halo del lápiz cabe entero. Lo que recortaría un halo, como un contenido desplazable o el `clip` de una tarjeta, lo
evita: «Traducir» en la hoja de escritura y «Reintentar» en la tarjeta de error van sin halo (`elevated`,
`actionElevated`; spec 012, A-14). Y un `graphicsLayer` con alfa recorta lo que se pinta fuera de la pieza: la tarjeta
de la franja del catálogo se funde con `CompositingStrategy.ModulateAlpha`, sin capa intermedia.

## Componentes

| Necesito… | Componente | Notas |
|-----------|------------|-------|
| la acción principal de la pantalla | `MakiButton` (`Primary`) | una por pantalla: naranja, texto en tinta, esquina protagonista y sombra |
| una acción secundaria | `MakiButton` (`Secondary`) | turquesa claro con texto turquesa pleno |
| la alternativa junto a la principal | `MakiButton` (`Outline`) | fondo `surface`, borde y texto `primary` («Usar en el traductor») |
| una acción de poco peso | `MakiButton` (`Text`) | solo texto `primary` |
| un control de solo icono | `MakiIconButton` | cuadrado de 48 dp, esquinas de 16; `contentDescription` obligatoria |
| un control encima del avatar | `MakiFloatingButton` | como el anterior, con su sombra; variante de texto («1×») que crece a lo ancho; `corner` para la esquina pequeña (`iconHero`) y `large` para el lápiz (68 dp, `hero`); siempre dentro de un `Popup` con margen para la sombra. «Dictar» (006, D-07) es un flotante con el icono `mic` en la misma ventana del lápiz, encima de él y alineado a su borde, y solo existe cuando la voz se ofrece; en la hoja, otro «Dictar» va al principio de la fila de «Traducir». «Imagen» (007, A-06) es otro flotante neutro con el icono `camera`, encima de «Dictar» (o del lápiz, sin voz) en la misma ventana, y solo existe cuando la bandera `feature_image_input` está activa |
| una palabra o una categoría | `MakiChip` | pulsable o no; estilos en la tabla siguiente |
| un estado que no se pulsa | `MakiTag` | píldora: estado del motor (catálogo y hoja de escritura), insignia de entorno, «Simulado» |
| una opción entre pocas | `MakiChoiceChips` | selección única, papel de botón de radio; siempre en `FlowRow` con `selectableGroup`, así que con la letra grande las opciones bajan de línea en vez de cortarse o desplazarse, también en el encuadre y los modos de la pantalla Avatar de la 004 (005, D-14, H-89) |
| elegir un valor de una lista | `MakiMenuButton` | botón con el valor y menú con la marca de elegido |
| una tarjeta | `MakiCard` | forma protagonista y sombra `card` (`elevated = false` para las de color); sin relleno propio; con `onClick` es un botón (`Role.Button`) de un solo nodo, con la pulsación recortada a su forma, en el mismo nodo que su modificador, y su acción anunciada con `onClickLabel` (la tarjeta «Acerca de», 005) |
| una categoría del catálogo | `MakiCategoryTile` | recibe color, marca y esquina ya resueltos; `rememberCategoryNamesFit` dice si los nombres caben en un ancho de tarjeta (la cuadrícula elige con él una o dos columnas) |
| escribir o buscar | `MakiTextField` | blanco, borde `outline` que pasa a `primary` con el foco, `leadingIcon`, limpiar (`MakiIconButton` en estilo `Plain`, para no tapar la curva del borde); `elevated` para la búsqueda. La sobrecarga sobre `TextFieldValue` (006, D-10) deja fijar la selección y suma `readOnly` (se ve igual, no cambia ni abre el teclado; el traductor mientras escucha) y `showKeyboardOnFocus` (con `false`, tomar el foco no abre el teclado, ni un instante, pero tocar el campo sí; tampoco lo abre dejar de ser de solo lectura hasta el toque, 006 A-33); la de `String` no delega en ella, solo comparte el estilo |
| el estado de una escucha | `MakiListeningIndicator` | el texto siempre visible en `bodyMedium` («Preparando…», «Escuchando…») y, activo, tres barras `primary` que laten con `MakiMotion.pulse` (1200 ms), desfasadas un tercio; no es región viva y la animación se para con «Quitar animaciones»; quien lo usa decide cómo se lee (006, D-11) |
| anunciar algo al lector sin nada visible | `MakiAnnouncer` | nodo sin pintura, región viva educada con el texto como descripción mientras no es nulo; tiene tamaño propio para entrar en el árbol de accesibilidad («Dictado terminado», 006, D-11, H-53) |
| vacío, error con reintento, aviso a pantalla | `MakiStateMessage` | icono en círculo (o `visual`), título en Black, acción `Primary`; región viva |
| esperar | `MakiLoadingIndicator` | anillo turquesa y etiqueta en tinta (`onSurface`), que se lee sobre cualquier escena de sección; `contentColor` pinta los dos con el `content` de un color de escena elegido (004, D-05); anuncia su texto aunque se oculte |
| un valor numérico con pasos | `MakiSlider` | `Slider` de Material envuelto, en enteros con `step`; anuncia `label` y `valueDescription`; `onValueChange` en cada paso y `onValueChangeFinished` al soltar, también si el sistema cancela el arrastre (004, A-28) |
| activar o desactivar un ajuste | `MakiSwitchRow` | toda la fila pulsable con `Role.Switch`, texto y `supportingText`; pista y pulgar de `switchPaletteOf` |
| marcar o desmarcar un elemento de una lista | `MakiCheckbox` | el `Checkbox` de Material envuelto en una zona táctil de 48 dp con `Role.Checkbox` y `contentDescription` obligatoria (la línea reconocida, 007 D-12); `primary` marcada, `outline` sin marcar, la marca en `onPrimary`; la casilla de dentro solo se pinta |
| elegir uno de una lista de filas | `MakiOptionRow` | fila con `Role.RadioButton`, título, subtítulo y marcas al final (`trailing`); va en un grupo `selectableGroup` |
| elegir un color | `MakiSwatchChoices` | muestras con nombre visible, borde `outline` y `check` en la elegida, pintado en el `content` de su color; `selectableGroup` |
| confirmar una acción que no se deshace | `MakiConfirmDialog` | `AlertDialog` de Material con los colores y formas del tema; botones `Text` en `primary`; `confirmClickLabel` (006, H-76) dice la acción del botón de confirmar cuando lleva fuera de la app («abrir los ajustes del teléfono»), y con `null`, por defecto, no cambia nada. Lo usan también los dos diálogos del micrófono |
| entrar en una pantalla hija | `MakiNavigationRow` | fila con `Role.Button`, icono opcional, título, subtítulo y `chevronRight` («Avatar» en Ajustes); `onClickLabel` (005), con `null` por defecto, dice la acción cuando la fila abre otra app: «abrir el correo», «abrir la tienda», «elegir con qué app compartir», «abrir el navegador». Las que se quedan en la app no lo llevan |
| la barra de una pantalla dentro de una sección | `MakiTopBar` | Atrás con su nombre para el lector («Volver a Ajustes») y el título en `headlineSmall` con `heading()`; mide al menos `touchTarget` y el título baja de línea con la letra grande; copia el aspecto de la barra de la pantalla Avatar de la 004 (005, D-14) |
| el encabezado de un apartado | `MakiSectionHeader` | `labelLarge` en `onSurfaceVariant`, en mayúsculas en pantalla y con `heading()`; el lector recibe el texto tal cual («Apariencia», «Créditos») |
| un aviso breve | `MakiSnackbarHost` | fondo tinta y texto menta pálida en claro; con `actionLabel` («Deshacer», 008 RF-007) el botón va en `accentText` |
| las pestañas de una sección | `MakiTabRow` | píldora `surfaceContainer` con una pestaña `Role.Tab` por ítem, en un `selectableGroup`, de al menos `touchTarget` y repartiéndose el ancho; la activa en `primary` con el texto en `onPrimary` (Guardado, 008 D-09). No son chips de elección: TalkBack anuncia «seleccionada» y «pestaña 2 de 3» |
| una hoja inferior | `MakiBottomSheet` | expandida, sube con el teclado |
| indicar en qué página de varias se está | `MakiPageIndicator` | un punto por página en `pill`: el actual en `primary` y más ancho, los demás en `outline`; un solo nodo con la descripción que recibe («Página 2 de 3»), que quien lo usa anuncia además con `MakiAnnouncer` al cambiar; al menos `iconMedium` de alto (introducción, 010 D-07) |
| una ilustración decorativa | `MakiIllustration` | un dibujo por página de la introducción, con `Canvas` (`Translate`, `Inputs`, `Validation` y `Analytics`, la gráfica de barras con el escudo de la página de la analítica, 010 A-22), con los papeles `primary`, `primaryContainer`, `accent` y `onSurface`, así que tienen versión clara y oscura sin mapas de bits; sin semántica (el lector la salta, 010 RF-008); mide `illustrationLarge` |
| la marca de la app | `MakiLogoBadge` | logo en `onPrimary` sobre `primary` |

Los seis componentes de la 004 tienen al menos `touchTarget` de alto, se prueban en `MakiComponentsTest` y los usa
también la 005 (privacidad y entradas de Ajustes). Encuadre y modo de batería siguen con `MakiChoiceChips`. Fuera del
sistema de diseño no se usan `Slider`, `Switch`, `Checkbox` (007, `MakiCheckbox`) ni `AlertDialog` de Material (P5). `MakiTopBar`, `MakiSectionHeader`,
el `onClickLabel` de `MakiNavigationRow`, `MakiCard` pulsable y los chips en `FlowRow` son de la 005 y se prueban en el
mismo `MakiComponentsTest`.

**Pendiente fuera de la 005:** la barra de la pantalla Avatar de la 004 sigue con la suya; pasarla a `MakiTopBar` es un
cambio de la 004, sin especificación propia todavía.

**Las tarjetas de Ajustes** (005, A-04; boceto): «Apariencia» con la esquina pequeña abajo a la izquierda
(`MakiHeroCorner.BottomStart`), «Avatar» abajo a la derecha (`BottomEnd`) y «Privacidad» arriba a la derecha
(`TopEnd`), las tres blancas con la sombra `card`; «Acerca de» arriba a la izquierda (`TopStart`), en
`primaryContainer` y plana, pulsable, con el logo, la versión, la línea del catálogo y el chevrón en
`onPrimaryContainer`. La 006 añade «Voz» entre «Avatar» y «Privacidad», blanca, con la sombra `card` y la esquina abajo
a la izquierda (`BottomStart`), con la fila de interruptor «Traducir al terminar de dictar»; solo se compone cuando la
voz se ofrece.

| Tarjeta | Esquina protagonista | Fondo |
|---------|----------------------|-------|
| «Apariencia» | `BottomStart` | `surface`, sombra `card` |
| «Avatar» | `BottomEnd` | `surface`, sombra `card` |
| «Voz» (006) | `BottomStart` | `surface`, sombra `card` |
| «Privacidad» | `TopEnd` | `surface`, sombra `card` |
| «Acerca de» | `TopStart` | `primaryContainer`, plana |

**Velos de la barra de navegación de tres botones** (005, D-09, H-46). `app/src/main/res/values/colors.xml` lleva
`system_bar_scrim_light` (`#E6FFFFFF`) y `system_bar_scrim_dark` (`#801B1B1B`), los `DefaultLightScrim` y
`DefaultDarkScrim` de AndroidX (`androidx.activity`, `EdgeToEdge`), que la librería no publica. Son la única excepción a
«los colores viven en el sistema de diseño»: los usa `applySystemBars` en `:app` al llamar a `enableEdgeToEdge`, fuera de
Compose, y no son papeles del tema.

`MakiDock` y `MakiAvatarScene` no los compone ninguna sección: el primero es de `MainScaffold` y el segundo de
`StageScreen` (ver más abajo).

**Deshabilitado.** Botones, botones de icono y flotantes conservan su tono y bajan a `alpha.disabled`, contenedor y
contenido, y pierden la sombra o el halo; el campo deshabilitado, también la sombra. `MakiIconButton` y
`MakiFloatingButton` comparten los estilos de `MakiIconButtonStyle`:

| `MakiIconButtonStyle` | Colores | Cuándo |
|-----------------------|---------|--------|
| `Neutral` | `surface` con icono `onSurface` | controles en reposo: detener, repetir, velocidad, encuadre; «Detener» de la cabecera del catálogo sin nada que detener; «Atrás» del catálogo, con sombra |
| `Tonal` | `primaryContainer` con `onPrimaryContainer` | acción repetida en una lista (reproducir una fila), plegar la cabecera |
| `Filled` | `primary` con `onPrimary` | el control principal de un grupo: pausar y reanudar |
| `Accent` | `accent` con `onAccent` | lo que suena (reproducir la fila en curso, «Detener» de la cabecera mientras suena) y el lápiz |
| `Plain` | sin relleno ni sombra, icono `onSurface` | un icono dentro de algo que ya tiene fondo: la X de limpiar de `MakiTextField` |

| `MakiChipStyle` | Aspecto | Significado |
|-----------------|---------|-------------|
| `Filled` | `primaryContainer`, sin borde | palabra con seña ya signada o en reposo; primera palabra del detalle; con `colors`, el chip de una categoría |
| `Outlined` | `surface` con borde `outline` | palabra pendiente; demás palabras del detalle |
| `Dashed` | `surface` con borde discontinuo | palabra deletreada («D·A·V·I·D»), con la letra en curso en `highlightRange` |
| `Accent` | `accent` con tinta, texto en Black | la palabra que suena |
| `Muted` | `surface` con borde, texto `onSurfaceVariant` | palabra ignorada |

**`MakiTag` frente a `MakiChip`** (D-04): la etiqueta es para estados que el usuario no pulsa y no tiene alto mínimo;
el chip es para palabras y categorías, tiene alto mínimo `sizes.chip`, crece en alto con el texto y, con `onClick`, es
un botón de 48 dp. `colors` (una `MakiCategoryColor`) sustituye el relleno del estilo; `contentDescription` sustituye al
texto para el lector de pantalla («David» en lugar de «D·A·V·I·D»).

## Iconos

Todos los iconos son de `MakiIcons` (`core/designsystem/.../icons/MakiIcons.kt`): de trazo, en caja de 24, trazo de 2
con extremos y uniones redondeados y sin relleno (RF-014, D-06, D-10).

- `MakiIcons.Ui`: los 31 de la interfaz (`translator`, `catalog`, `settings`, `practice`, el de la sección Práctica
  cuando su bandera está activa, que dibuja la 009 con el mismo trazo, D-06, `play`, `pause`, `stop`, `repeat`,
  `edit`, `close`, `check`, `dropDown`, `warning`, `info`, `chevronRight`, `chevronUp`, `chevronDown`, `back`,
  `search`, `framingFace`, `framingTorso`, `framingFull`, `mic`, el de «Dictar», que dibuja la 006 con el mismo trazo
  porque no sale en los bocetos, D-07, `camera` e `image`, los de «Imagen», «Tomar foto» y «Elegir de la galería»,
  que dibuja la 007 igual, D-12, y los seis de Guardado, 008 D-09: `bookmark` (la sección), `star` y `starFilled` (la
  estrella; la marcada lleva otra estrella dentro, porque los iconos no tienen relleno), `keyboard` (la fuente teclado;
  `mic` e `image` son las otras dos), `trash` y `more`), `ImageVector`.
- `MakiIcons.Category`: las 20 marcas de categoría (`MakiCategoryMark`): 18 vectores y 2 de texto (`alphabet` «Aa» y
  `numbers` «12», recursos `translatable="false"` que se pintan a tamaño fijo y se ocultan a la accesibilidad).
- `MakiIcons.generic`: la mano que signa, para las categorías que la tabla no conoce.

Se pintan con `Icon(…, tint = …)` o pasándolos a un `Maki*`: en tinta sobre fondos claros y sobre el naranja, en
`onPrimary` sobre `primary`. Los iconos de Material (`androidx.compose.material.icons`) están prohibidos y su
dependencia ya no está en el proyecto; tampoco se añaden iconos como drawables XML.

## La píldora del menú y su margen

`MakiDock` (RF-004, D-09, D-12) la compone solo `MainScaffold`: flota abajo y centrada, a `dockMargin` del borde del
contenido, que ya termina encima de la barra de navegación del sistema. Desde la 008 tiene cuatro ítems (Traductor,
Catálogo, Guardado y Ajustes) y, desde la 009, un quinto, Práctica, entre Guardado y Ajustes, que solo se compone con la
bandera `feature_practice` activa (009 D-06): caben porque solo el activo muestra su nombre; `FontScaleTest` lo comprueba
al 200 % con cuatro y con cinco, y `PracticeDockTest` con cinco. Ocupa como mucho el 90 % del ancho que recibe
(`MakiDockDefaults.MaxWidthShare`, spec 012). El ítem activo se decide con el ancho que le dejan los demás: icono y
nombre con relleno lateral `spacing.medium` si caben así; con `spacing.small` si solo caben así; y, si el nombre no cabe
en una línea ni con el relleno menor, solo el icono, como los demás, con su nombre como descripción de la pestaña para
TalkBack. Es una medida del nombre en su estilo (`rememberTextMeasurer`), no un umbral de tamaño de letra: con la letra
al 200 %, en un teléfono de 384 dp como el S24 y cinco ítems, el activo queda en icono; en el moto g84 (432 dp), el
nombre cabe. El contenido que no se usa no se compone, así que TalkBack nunca lee el nombre dos veces. Los demás ítems
conservan sus 48 dp (008 A-13; solo iconos, decidido por David Bernardo el 2026-10-24, 009 A-16, 012 A-15). Los
flotantes del traductor tampoco se encogen: si su columna no cabe en el alto de su ventana, los que no caben pasan a una
segunda columna a la derecha, en el mismo orden (`TranslateScreenTest`). Se oculta, sin animación, mientras está
abierto un teclado que se abrió con la ventana de la Activity enfocada (la búsqueda del catálogo); el de la hoja del
traductor no la oculta. Absorbe los toques de toda su forma.

- `MainScaffold` mide la píldora antes que el contenido y provee `LocalDockInset` (`:core:ui`) con su alto más dos
  `dockMargin` desde el primer fotograma; mientras está oculta conserva el último alto. Sin andamio (pantallas
  probadas con `createComposeRule`, vistas previas) vale cero (`Dp.Hairline`).
- `sectionBottomPadding()` devuelve el mayor entre ese margen y el teclado (descontada la barra de navegación). Toda
  lista o pantalla desplazable de una sección termina con él: `contentPadding = PaddingValues(bottom = …)` en las
  listas perezosas o `padding(bottom = …)` tras `verticalScroll`. Se calcula una vez por pantalla y se pasa hacia abajo
  (`CatalogScreen`).
- El traductor usa `LocalDockInset` directamente en el `Box` que contiene el escenario y sus `Popup`: su zona no cambia
  con el teclado y el avatar, los flotantes, el lápiz y los avisos terminan encima de la píldora. Sus `Popup` se colocan
  respecto al hueco sin acotarse a la parte visible de la ventana, que encoge con el teclado de la hoja: el `Popup` no
  se vuelve a colocar cuando el teclado se cierra y el lápiz se quedaría a media altura (`DockKeyboardTest` lo vigila).
  Lo mismo la ventana del indicador y del error del escenario (`StageErrorPopupTest`).
- Un `Popup` anclado abajo (los avisos del catálogo) sube `sectionBottomPadding()`.
- **`AppNoticeHost`** (004, D-11, A-33) muestra los avisos de la app, que pueden salir en cualquier sección (hoy, el
  del avatar retirado de RF-003). Va en el `Box` del contenido de `MainScaffold`, recoge `AppNotices` con
  `ObserveEffects` y muestra el texto con `MakiSnackbarHost` y `SnackbarDuration.Long` en un `Popup` no enfocable
  anclado abajo y subido `sectionBottomPadding()`: entero encima de la píldora y, con el teclado de la búsqueda
  abierto, encima del teclado. El `Popup` solo existe mientras hay aviso: sin aviso no hay ventana ni región viva
  (`MainTestTags.APP_NOTICE`). Las ventanas de los `Popup` se apilan por orden de creación: si el usuario entra en el
  catálogo con el aviso a la vista, un aviso del catálogo queda encima, y TalkBack anuncia los dos porque cada uno es
  su región viva. Una sección no muestra los avisos de la app con su propio anfitrión, ni el anfitrión de la app los
  de una sección; un aviso de la app nuevo pasa por `AppNotices` y su texto se añade en `AppNoticeHost`.
- Al tocar un ítem, la píldora marca la sección en el acto y `MainScaffold` navega dos fotogramas después, cuando el
  resalte ya arrancó: el primer fotograma de la sección nueva es largo (el traductor crea las ventanas de sus `Popup`)
  y, en el mismo fotograma que la píldora, el resalte no empezaría a moverse hasta después de él (RNF-004).
  `MainActivityMockTest` lo comprueba fotograma a fotograma.
- Nunca hay contenido bajo la píldora: ni barras inferiores fijas, ni botones pegados al borde sin el margen, ni el
  alto de la píldora escrito a mano, ni otra vez el relleno de la barra de navegación.

## El hueco del avatar

Hay una sola superficie del avatar (003, D-01): `AvatarHost` (`:app`) compone `StageRoute` una vez, debajo de
`MainNavHost`, y lo coloca en el rectángulo que publica la sección activa. Nadie más compone `StageRoute` ni
`AvatarSurface`.

1. **La sección coloca un `AvatarSlot`** (`:core:ui`; el traductor como escenario, el catálogo en su cabecera, la
   pantalla Avatar y la pregunta de la práctica a todo el ancho con el 40 % del alto, 009): un `Box` transparente, sin semántica ni toques, que publica su
   rectángulo en coordenadas de ventana (`frameOverride` lo sustituye mientras la cabecera del catálogo sigue el gesto).
2. **Nada opaco dentro del hueco.** La sección no pinta fondo, tarjeta, imagen ni la propia escena en el rectángulo del
   `AvatarSlot`. Con el motor simulado el avatar se dibuja detrás de la sección, y lo que esta pinte encima lo tapa; con
   Unity la superficie va encima de la ventana (003 D-02) y lo que se pinte en la misma jerarquía queda bajo sus píxeles.
3. **La escena la publica la sección y la pinta el escenario** (RF-010, D-07). La sección pasa `scene = MakiScene(…)`
   al `AvatarSlot`; la escena viaja con el rectángulo en la misma publicación (cambiar solo la escena vuelve a publicar)
   y `StageScreen` pinta `MakiAvatarScene` detrás de la superficie, que es transparente, recortada a su caja.
   - Traductor: `MakiScene(tint = colors.primaryContainer, shape = categoryPalette.neutral.scene, style = Blob)`.
   - Cabecera del catálogo: `Panel` con `corner = BottomStart`, tinte del `container` de la familia de la categoría
     abierta (en el detalle, la de la categoría de la seña; `Neutral` en la cuadrícula y en la búsqueda), forma en su
     `scene` y `circle` de 0 (expandida) a 1 (compacta, el círculo turquesa claro de la cara), con el tinte mezclado
     hacia `primaryContainer` en el camino.
4. **Lo que va encima del avatar, en `Popup`.** Lo que deba verse o pulsarse sobre el avatar va en un `Popup` no
   enfocable medido con su contenido: flotantes, lápiz, avisos, indicador y error del escenario, insignia de entorno.
   Ahí sí puede ir una `MakiCard` (la tarjeta de error del escenario). Son otras ventanas, así que el fundido de
   Navigation entre secciones no las alcanza: las de una sección se quedan sin contenido mientras cambia
   (`overlaysVisible` del traductor), en lugar de quedar opacas sobre la otra. La ventana sigue, para no cambiar el
   orden de las ventanas, pero mide cero: no se ve, no recibe toques y TalkBack no la lee, cosa que con opacidad cero
   no pasaría. No se funden, porque volver a pintar varias ventanas en cada fotograma del cambio retrasa el resalte de
   la píldora; la visibilidad se lee al componer el contenido de cada `Popup` y cambia dos veces por transición.
5. **Pruebas.** La superficie simulada usa el mismo turquesa claro, así que en la app la escena se comprueba por su
   propiedad semántica `MakiSceneSemantics.Scene` (etiqueta `maki_avatar_scene`), no por píxeles (`AvatarHeaderTest`,
   `ThemeIdentityTest`, `MainActivityMockTest`, `MakiComponentsTest`). Que viaja con el rectángulo lo comprueban
   `AvatarFrameStateTest` (JVM) y `AvatarSceneTest`, que la mira en píxeles con una superficie vacía o cuadrada que no
   la tapa. Del mismo modo, los iconos que pintan `MakiIconButton`, `MakiStateMessage`,
   el icono delantero de `MakiTextField` y la marca de vector de `MakiCategoryTile` se publican en
   `MakiIconSemantics.Icon`, y las pruebas preguntan qué icono hay (`iconsIn` en las de la app) en lugar de buscar un
   píxel de su color.

## Colores de escena

El usuario elige en Ajustes > Avatar el fondo que va detrás del avatar (004, RF-005, D-05): «Fondo de la app» (la
escena de cada sección, sin cambios) o uno de seis colores. Cada uno es un `MakiSceneColor(tint, shape, content)` de
`MakiTheme.sceneColors`, con su valor claro y su variante oscura: `tint` es el fondo de la escena, `shape` su forma
interior y `content` lo que se pinta encima (la etiqueta y el anillo del indicador de carga, la marca de la muestra
elegida).

| Color (`SceneBackground`) | Claro: `tint` / `shape` / `content` | Oscuro: `tint` / `shape` / `content` |
|---------------------------|--------------------------------------|---------------------------------------|
| Arena (`Sand`) | #EFDDBB / #E3CB9F / tinta #0F2B2A | #5E4E33 / #6F5D3F / menta pálida #E3F4F1 |
| Crema (`Cream`) | #FBF1D9 / #F1E2BC / tinta | #5C5440 / #6C634C / menta pálida |
| Lavanda (`Lavender`) | #DCD3F5 / #C9BCEE / tinta | #3F3666 / #4C4278 / menta pálida |
| Verde agua (`Aqua`) | #A9DED3 / #8FD1C3 / tinta | #1E5A50 / #276A5F / menta pálida |
| Pizarra (`Slate`) | #3E4B5E / #4E5D72 / menta pálida | #263040 / #323D50 / menta pálida |
| Negro (`Black`) | #141414 / #2A2A2A / menta pálida | #000000 / #1A1A1A / menta pálida |
| Fondo de la app (`App`, muestra) | `primaryContainer` / `neutral.scene` / `onPrimaryContainer` | los mismos papeles en oscuro |

**Cómo llega a la pantalla.** La puerta de arranque lee el fondo guardado antes de componer el contenido y lo provee
en `LocalSceneBackground` (`:core:ui`, 004 D-06). `MakiSceneColors.forBackground(background)` (`:core:ui`) da el color,
o nulo con «Fondo de la app». Solo `StageScreen` lo aplica: con un color pinta `scene.recolored(color)`, que sustituye
`tint` y `shape` de la escena que publicó la sección y conserva su estilo, su esquina y su paso al círculo, y pasa
`color.content` a `MakiLoadingIndicator(contentColor = …)`. Ninguna sección lee la preferencia ni se recolorea: el
traductor, la cabecera expandida, el paso al círculo y el círculo compacto toman el color a la vez. La tarjeta de error
del escenario sigue en `MakiCard`. Las muestras de la pantalla Avatar (`MakiSwatchChoices`) usan los mismos colores, y
«Fondo de la app», `MakiSceneDefaults.app()`; llevan borde `outline` (Crema sobre la superficie blanca).

**Contraste del contenido** (A-10). `MakiThemeContrastTest` («el contenido de cada color de escena se lee sobre su
tinte y su forma») exige `content` a 4,5 a 1 como texto y a 3 a 1 como gráfico sobre `tint` y sobre `shape`, en los dos
temas; de «Fondo de la app» solo la marca, como gráfico:

| Color | Claro: sobre `tint` / sobre `shape` | Oscuro: sobre `tint` / sobre `shape` |
|-------|-------------------------------------|---------------------------------------|
| Arena | 11,2 / 9,5 | 7,1 / 5,6 |
| Crema | 13,4 / 11,7 | 6,6 / 5,2 |
| Lavanda | 10,5 / 8,5 | 9,6 / 7,8 |
| Verde agua | 10,1 / 8,6 | 7,0 / 5,6 |
| Pizarra | 7,8 / 5,9 | 11,7 / 9,6 |
| Negro | 16,2 / 12,6 | 18,5 / 15,3 |
| Fondo de la app (marca, gráfico) | 4,7 / 4,2 | 7,8 / 6,6 |

El peor par es Crema en oscuro, la menta pálida sobre su forma (5,2 a 1).

**Las manos frente a la escena** (A-10, plan 004 §5). Para cada avatar y en cada tema, al menos un color tiene que
dar 3 a 1 o más entre el tinte y las manos, con la luminancia mínima y con la máxima de sus manos (en reposo, encuadre
de torso, brillo 100 %). Lo comprueba «para cada avatar al menos un color de escena contrasta con sus manos en claro y
en oscuro», con la tabla `HAND_LUMINANCE`. Las luminancias las midió con el motor real la fase 8 de la 004 en el moto
g84 (`specs/004-avatar-y-apariencia/evidencia/manos.py`, cinco puntos por mano). A-10 pedía dos colores; la T39 la
enmendó a uno porque las manos de tono medio solo llegan a 3 a 1 frente a un tinte casi negro: ninguno de los claros
puede, y uno oscuro tendría que bajar de 0,02 de luminancia.

| Avatar | Manos (mín. / máx.) | Claro: colores a 3 a 1 | Oscuro: colores a 3 a 1 |
|--------|---------------------|------------------------|-------------------------|
| Lucía | 0,54 / 0,68 | Pizarra, Negro | los seis |
| Valeria | 0,22 / 0,34 | Negro | Pizarra, Negro |
| Rosa | 0,14 / 0,25 | Crema, Negro | Negro |
| Mateo | 0,17 / 0,34 | Negro | Negro |

Negro sirve para los cuatro en los dos temas. Si un avatar nuevo se queda sin ningún color, se aclara u oscurece una
variante o se enmienda A-10; nunca se baja el umbral de 3 a 1 en la prueba.

**Añadir o cambiar un color de escena.** Cambian en el mismo commit `MakiPalette`, `LightMakiSceneColors` y
`DarkMakiSceneColors`, `SceneBackground` (y su códec en `:core:datastore`, su nombre visible en
`SceneBackgroundLabels`; el valor de analítica sale de su nombre), `forBackground`, las tablas de `MakiTokensTest` y
`MakiThemeContrastTest`, y estas tablas.

## Tema oscuro

`MakiTheme(darkTheme)` elige a la vez el esquema, los colores extendidos y la paleta de categorías (RF-011, D-08). La
identidad es la misma: fondo verde azulado muy oscuro, superficies un tono más claras, texto en menta pálida,
`primary` en turquesa de noche con tinta encima, naranja algo más claro con tinta, avisos invertidos (menta pálida con
tinta), familias apagadas con el icono en su tono claro y la escena en los tonos oscuros.

- «Blanco» en la spec quiere decir `surface`: en oscuro es #12302E. Usa siempre papeles, nunca un color fijo.
- El fondo de la ventana repite `background` en `app/src/main/res/values/colors.xml` y `values-night/colors.xml`
  (`window_background`): si cambia `background`, cambian los dos.
- Cada componente se revisa en los dos temas: `@MakiPreviews` da las vistas previas «Claro», «Oscuro» y «Fuente
  grande»; `ThemeIdentityTest` comprueba el traductor en claro, y el catálogo y la escena del traductor en oscuro.

## Letra grande

La app sigue el tamaño de letra del sistema (RF-002, RNF-003) y nada se superpone ni se recorta al 200 %:

- Textos en `sp` a través de `MakiTheme.typography`; nunca un alto fijo para algo que lleva texto: `heightIn(min = …)`
  o `defaultMinSize` (botones, chips, píldora, filas). Los chips crecen en alto, el flotante de texto crece a lo ancho,
  la píldora mide su alto y la franja de la cabecera crece con su contenido (`HeaderMetrics.stripHeight`), medido con
  la celda compacta del círculo, de modo que su alto no cambia al plegar o desplegar la cabecera.
- El texto se ajusta en varias líneas y nunca se recorta con puntos suspensivos, salvo donde el diseño lo limita a una
  línea: el nombre del ítem activo de la píldora, la velocidad y el campo de búsqueda. Las palabras de una fila de señas
  («w1 · w2 · w3 +n») siguen en otra línea si no caben y la fila crece desde sus 48 dp (RNF-003). Las filas de botones
  que no caben van en `FlowRow` (detalle de una seña).
- La cabecera de la lista de señas es un solo texto, como el `<h1>` del boceto: el nombre en `titleLarge` y, detrás, el
  recuento en `titleMedium` atenuado; si el nombre no cabe, sigue en otra línea entre palabras y el recuento va tras
  su última palabra o en la línea siguiente, siempre entero. «Reproducir todo» va a su derecha mientras al lado cabe la
  palabra más larga del título; si no (al 200 %), baja bajo el título, al principio (`listHeaderSlots`, hallazgo H-15).
- El nombre de una tarjeta de categoría reserva siempre dos líneas, también si cabe en una, para que las tarjetas de
  una fila midan lo mismo, y nunca se recorta. Para que no necesite una tercera ni parta una palabra, `CategoryList`
  pregunta a `rememberCategoryNamesFit` (que mide con el estilo y el relleno de la tarjeta) si los nombres caben en
  media cuadrícula con la letra y el ancho de ahora; si alguno no cabe, la cuadrícula va en una columna (A-11). Al
  100 % y al 130 % van las dos columnas del boceto en los teléfonos de prueba; al 200 %, una.
- Los iconos y las marcas «Aa» y «12» van en `dp` y no crecen, a propósito.
- Lo comprueban `FontScaleTest` (130 % y 200 %; `LocalDensity` para la ventana principal y el `font_scale` real para
  los `Popup`, que vuelven a proveer la densidad del sistema), `AvatarHeaderStripTest` (la franja de la cabecera al
  200 %) y la vista previa «Fuente grande».

## Plurales

Los textos solo están en español, pero Android elige la forma de un plural con las reglas del idioma del sistema: en
francés, «0 seña»; en un idioma sin reglas propias, como el quechua, «1 señas». Por eso los plurales se eligen con
`spanishPluralStringResource` (o, fuera de la composición, con los recursos de `rememberSpanishResources()`), de
`:core:ui`, y nunca con `pluralStringResource` ni `getQuantityString` sobre los recursos del sistema. Los
`strings.xml` con plurales declaran `tools:locale="es"`, así que lint exige las cantidades del español: `one`, `many`
(millones exactos) y `other`.

## Accesibilidad

- **48 dp.** Todo lo pulsable alcanza `sizes.touchTarget`: los `Maki*` ya lo hacen (`MakiChip` con `onClick` usa
  `minimumInteractiveComponentSize`); un pulsable propio de una pantalla también (las filas de señas usan
  `heightIn(min = touchTarget)`).
- **Nombres.** `MakiIconButton` y `MakiFloatingButton` exigen `contentDescription`, y la del flotante dice también su
  valor («Velocidad, 1×»); el icono de un botón de texto es decorativo; `MakiTextField` con `onClear` exige
  `clearContentDescription`.
- **Un nodo por pieza.** `MakiCategoryTile` se anuncia como un solo botón con nombre y recuento («Alfabeto, 29
  señas») y oculta la marca; `MakiTag` y `MakiChip` fusionan su contenido; la píldora usa pestañas (`Role.Tab`,
  `selected`) y los ítems sin texto llevan su nombre como descripción.
- **Pistas que no dependen del color.** El chip relleno, con borde, discontinuo, la negrita del que suena y la letra
  resaltada; el punto «Reproduciendo» de la fila en curso; el nombre visible del ítem activo de la píldora. `Outlined`
  y `Muted` solo se distinguen por el tono del texto: no uses `Muted` para algo que deba distinguirse sin color.
- **Regiones vivas.** `MakiStateMessage` y `MakiLoadingIndicator` se anuncian al aparecer.

## Lo que no se escribe a mano

| Prohibido | Dónde | Lo vigila | En su lugar |
|-----------|-------|-----------|-------------|
| `Color(0x…)`, números con `.dp` o `.sp` (también `0.dp`) | fuera de `core/designsystem/` | `python tools/check_design_tokens.py` | papeles de `MakiTheme.colors` y `extendedColors`; `spacing`, `sizes`, `typography`; el cero es `Dp.Hairline` |
| `CircleShape`, `RectangleShape`, `GenericShape`, `RoundedCornerShape(…)`, `CutCornerShape(…)`, sus variantes `Absolute…` y `CornerSize(…)` | fuera de `core/designsystem/` | `python tools/check_design_tokens.py` (las líneas `import` no cuentan, salvo un import con alias de una de estas formas) | `MakiTheme.shapes` y `extendedShapes`; un círculo es `extendedShapes.pill` |
| `import androidx.compose.material.icons…` | en todo `app/`, `core/` y `feature/`, también en el sistema de diseño | `python tools/check_forbidden_imports.py` (regla D-10) y la compilación, porque la dependencia ya no está | `MakiIcons` |
| `MaterialTheme.*`, `Color.White` y demás colores con nombre, `fontWeight` o `fontSize` sueltos, componentes de Material como `Button`, `Card` o `NavigationBar` | fuera de `core/designsystem/` | revisión (los scripts no los ven) | `MakiTheme.*` y los `Maki*`; `Text` e `Icon` de Material sí, con los estilos y papeles del tema |

`check_design_tokens.py` no cuenta las funciones anotadas con `@Preview…` o `@MakiPreviews` ni los comentarios (`//`,
`/* … */` y KDoc; un `//` dentro de una cadena no es un comentario); los dos scripts excluyen las fuentes de prueba
(`src/test`, `src/androidTest`), `build/` y el módulo de Unity. Los valores medidos (píxeles
convertidos con `toDp()`) no son literales.

## Cómo añadir una categoría

Las categorías salen del catálogo del motor (`docs/android/catalog.json` de Rimaq). Una categoría que la
tabla no conoce se ve en `Neutral` con la marca genérica sin romper nada, pero `CategoryAppearanceTest` falla hasta que
la tabla cubre exactamente las del catálogo empaquetado, así que los pasos van juntos:

1. **Especificación.** La tabla de categorías es un requisito (RF-007 de la 012): la fila nueva entra primero en la
   spec de la funcionalidad que la trae, aprobada por David, en el mismo commit que el código.
2. **Catálogo.** `python scripts/sync_catalog.py C:/Users/david/unity/gesturetalk-unity` actualiza
   `core/database/src/main/assets/catalog.json` con el identificador nuevo; necesita el módulo Unity sincronizado del
   mismo catálogo ([unity.md](unity.md)).
3. **Marca.** Cada categoría tiene su propia marca (la prueba comprueba que no se repiten): dibújala como dice «Cómo
   añadir un icono» en `MakiIcons.Category`, aprobada por David sobre una lámina (A-05). Una marca de texto, solo si la
   categoría se lee como caracteres: `MakiCategoryMark.Letters(R.string.maki_mark_…)`, con la cadena
   `translatable="false"` en `core/designsystem/src/main/res/values/strings.xml`.
4. **Familia.** Una de las seis (`Lilac`, `Sky`, `Sun`, `Coral`, `Lime`, `Rose`); `Neutral` queda para las que la
   tabla no conoce. Una familia nueva es un cambio del sistema de diseño: valor en `MakiCategoryFamily`, campo en
   `MakiCategoryPalette` y en `of`, tonos claros y oscuros en `MakiPalette`, la tabla de §5 y las de
   `MakiThemeContrastTest`, que la recorre sola en sus pruebas de contraste.
5. **Tabla.** Añade `"<id>" to CategoryAppearanceUi(MakiCategoryFamily.X, MakiIcons.Category.y)` a `appearances` en
   `feature/catalog/presentation/src/main/kotlin/com/makisimi/feature/catalog/presentation/CategoryAppearance.kt`. La
   esquina de la tarjeta no se toca: `heroCornerFor` la da por posición.
6. **Pruebas.** En `CategoryAppearanceTest`, la fila en `table` y el 20 de sus dos aserciones (número de categorías y
   de marcas distintas). En `MakiIconsTest`, el recuento de marcas de vector (18) o de texto (2) y el nombre de la
   prueba. La vista previa `MakiCategoryMarksPreview` de `MakiIcons.kt`, que tiene su propia lista. Si el nombre es más
   largo que «Preguntas y pronombres», añádelo al caso de dos líneas al 130 % de `FontScaleTest` y al de una columna al
   200 %.
7. **Comprobar.** `./gradlew test`, `python tools/check_design_tokens.py` y las instrumentadas del catálogo
   (`CatalogScreenTest`, `CatalogEngineStatesTest`, `FontScaleTest`), mirando la tarjeta en claro y en oscuro.

## Cómo añadir un icono

Un icono nuevo lo pide la especificación de la pantalla que lo usa; las marcas de categoría, además, la aprobación de
David sobre una lámina (RF-014, A-05).

1. **Origen.** El SVG de un boceto aprobado (`specs/<NNN>/bocetos/`) o, si no lo hay, dibujado con el mismo trazo:
   rejilla de 24, `fill="none"`, `stroke-width="2"`, `stroke-linecap="round"`, `stroke-linejoin="round"`, sin
   transformaciones ni color propio.
2. **Traducción.** Dentro del bloque, cada `<path d="…">` es `path("…")` con el `d` copiado tal cual; cada
   `<circle cx cy r>`, `circle(cx, cy, r)`; cada `<rect x y width height rx>`, `rect(x, y, width, height, rx)`. Otros
   elementos (`line`, `polyline`, `polygon`, `ellipse`) se pasan antes a `path` (`<line x1 y1 x2 y2>` es
   `M x1 y1 L x2 y2`).
3. **Sitio.** En `core/designsystem/src/main/kotlin/com/makisimi/core/designsystem/icons/MakiIcons.kt`:
   - de interfaz, en `MakiIcons.Ui`: `public val nombre: ImageVector = strokeIcon("Ui.nombre") { … }`;
   - marca de categoría, en `MakiIcons.Category`: `public val nombre: MakiCategoryMark = mark("nombre") { … }`.

   Con su KDoc en español (qué representa y de qué boceto sale), y añadido a la lista `entries` de su objeto.
4. **Prueba.** `MakiIconsTest` comprueba cada vector de las listas `entries` (y la genérica): 24 dp, caja de 24, solo
   trazos de 2 con extremos y uniones redondeados y sin relleno. Un icono que no esté en `entries` no se comprueba.
   Actualiza el recuento («hay veinticuatro iconos de interfaz», «hay dieciocho marcas de vector…») y el nombre de la prueba.
5. **Vista previa.** `MakiUiIconsPreview` lee `Ui.entries`; `MakiCategoryMarksPreview` tiene su propia lista. Míralo a
   24 dp, en claro y en oscuro.
6. **Uso.** `Icon(MakiIcons.Ui.nombre, contentDescription = …)` o `MakiIconButton(icon = MakiIcons.Ui.nombre, …)`, con
   el color según las reglas de contraste. Nunca un icono de Material ni un drawable.

## Comprobaciones

| Prueba o comando | Qué vigila |
|------------------|------------|
| `MakiThemeContrastTest` | pares de contraste en claro y oscuro (incluidos los fijos), contenedores y cuadrados de categoría, la etiqueta del indicador de carga sobre las escenas, valor de cada papel frente a la tabla de §5 |
| `MakiTokensTest` | cuatro radios (y ningún radio escrito a mano), `hero` e `iconHero`, formas de Material, tamaños, sombras claras y oscuras, alfa y duraciones |
| `AnchoredPositionProviderTest`, `CenteredInAnchorTest` | dónde se colocan las ventanas de los flotantes, el lápiz y la tarjeta de error: en el hueco, sin acotarse al alto visible |
| `IdentityShadowsTest` (instrumentada) | esquinas de pausar, encuadre y el lápiz; sombras de los flotantes dentro de sus `Popup`; «Acerca de» plana |
| `MakiShadowsTest` (instrumentada) | sombra de los flotantes salvo deshabilitados, el lápiz de 68 dp con su halo, tarjeta elevada y plana, halo del principal y principal sin `elevated`, botón de icono y campo elevados sin sombra deshabilitados |
| `MakiTypographyTest` | quince papeles en Nunito, pesos 600 y 900, carga local opcional y reserva `sans-serif-black` |
| `MakiIconsTest` | caja y trazo de cada icono, recuentos de marcas e iconos |
| `CategoryAppearanceTest` | la tabla cubre las categorías del catálogo empaquetado, la neutra por defecto y el ciclo de esquinas |
| `CategoryGridTest` | dos columnas en la cuadrícula de categorías si los nombres caben en media cuadrícula, una si no, y el reparto de las celdas |
| `AvatarFrameStateTest` | la escena viaja con el rectángulo del hueco |
| `MakiComponentsTest`, `MakiDockTest`, `MakiCategoryTileTest`, `AvatarSceneTest`, `DockInsetTest` (instrumentadas) | componentes en aislamiento: deshabilitado, esquinas, 48 dp, píldora, escena, margen |
| `DockKeyboardTest`, `FontScaleTest`, `AvatarHeaderStripTest`, `ThemeIdentityTest` (instrumentadas) | píldora con el teclado y las listas, letra grande (también en la franja de la cabecera), identidad en claro y oscuro |
| `python tools/check_design_tokens.py` | literales visuales y formas de Compose fuera del sistema de diseño |
| `python tools/check_forbidden_imports.py` | iconos de Material (y los imports de Unity y `android.util.Log`) |

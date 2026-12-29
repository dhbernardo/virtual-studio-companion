# Certificación 012: Identidad visual

> **Nota (2026-10-22, después de esta certificación):** documento histórico. Ese mismo día David retiró la etapa de certificación del flujo SDD (`1f0e530`) y enmendó P10 (constitución 1.2.0: push directo a `develop` tras cada tarea o fase). La funcionalidad quedó cerrada al marcar todas sus tareas. Se conserva como registro de las cuatro rondas de verificación; su veredicto NO CONFORME se debía solo a la regla de PR de P10, que ya no existe, así que David la marcó CONFORME. Lo que sigue a esta nota (rondas, hallazgos y el P10 «bloqueante y abierto») se deja tal como quedó al terminar la cuarta ronda.

**Veredicto:** CONFORME
**Fecha:** 2026-10-22

<!-- Valores del veredicto: PENDIENTE, CONFORME o NO CONFORME. -->

> La verificación independiente se hizo en cuatro rondas, todas el 2026-10-22:
>
> 1. **Primera**, de madrugada y sobre `e329328`: tres lentes, las tres NO CONFORME. De 15 hallazgos se reprodujeron
>    12; agrupados, quedan en H-01 a H-09, con H-06 y H-08 descartados. La regla de 07-verify sube a bloqueantes dos
>    mayores: H-01 (RNF-003) y H-09 (P8). Los corrigen `b78048c`, `608909d`, `9d8828d` y `d9ba103`.
> 2. **Segunda**, sobre `d9ba103`: la lente 1 CONFORME y la lente 2 NO CONFORME, con un hallazgo mayor que la regla de
>    07-verify sube a bloqueante (H-15, RNF-003) y uno menor que también sube (H-18, P5). De 11 hallazgos se
>    confirmaron 9; quedan en H-10 a H-19, con H-13 descartado. En `develop` los corrigen `3a5ef0f` a `f2500ff`.
>    H-17 se acepta por delegación.
> 3. **Tercera**, sobre `09abb1e`: la lente 1 CONFORME y la lente 2 NO CONFORME, con un hallazgo mayor que la regla de
>    07-verify sube a bloqueante (H-24, RNF-001: la etiqueta de carga sobre la escena no llegaba a 4,5 a 1). De 9
>    hallazgos se confirmaron 8; quedan en H-20 a H-28, con H-27 descartado. Los corrigen `e5a0230` a `4a9a1d0`.
> 4. **Cuarta**, sobre el árbol de `55875a9`: un verificador, CONFORME, con cuatro hallazgos menores. Se confirmaron
>    tres (H-29, H-30 y H-32), que corrigen `998ef9d`, `d3e857c` y `24b1ffc`, y el cuarto se refutó (H-31). Su
>    reproducción deja anotado un defecto menor del motor simulado (H-33).
>
> **Todo lo demás se cumple.** Cada RF y RNF tiene una prueba que pasa y comprueba su escenario, con las pruebas en verde
> en la JVM y en los tres dispositivos (moto g84, `maki_x86_64_api36` y `maki_x86_64_55in`); RNF-002 se midió a mano, y
> RF-015 y la parte de RNF-004 con Lucía también se comprobaron a mano. Las tareas están marcadas, la suite y el lint
> pasan y `validate.py` termina sin errores. No queda abierto ningún otro hallazgo bloqueante ni mayor: con el código
> final (`a7add0f`), los bloqueantes (H-01, H-09, H-15, H-18 y H-24) y los mayores están todos corregidos, y también los
> que algún verificador dio por mayores, salvo H-06 y H-13, que quedaron en menor al reproducirlos y se descartaron. Quedan abiertos dos menores (H-33 y la nota de H-09 sobre `audit_security.py`). H-17 y
> H-33 quedan en menor por el criterio de alcance de la sección 5: los requisitos se juzgan en la variante de tienda.
>
> **Lo único que falta es la decisión de David sobre P10** (H-34, bloqueante y abierto, de la revisión de este
> documento). Según la constitución, `main` y `develop` solo reciben cambios por PR. En la práctica de todo el proyecto,
> `develop` los recibe por push directo: 314 commits hasta `749ffe1` y ninguna fusión. H-14 b (el texto de la spec
> llegó después de su código) también incumple P10. Un principio incumplido es un hallazgo bloqueante, y un bloqueante
> no se puede aceptar. David puede elegir entre dos salidas:
>
> - **(a), la recomendada:** integrar en `develop` por un PR los 2 commits locales de `origin/develop..749ffe1`
>   (`ceefa02` y `749ffe1`, del H-34 de la 003), que aún no están en `origin/develop`, y el que versiona estas
>   certificaciones, y decidir sobre el historial: los commits que ya llegaron a `develop` sin PR (entre ellos los 24
>   de `09abb1e..c236817`, que llegaron a `origin/develop` por push directo a las 20:09) y H-14 b. En cuanto David esté
>   de acuerdo, el agente principal puede publicar una rama y abrir el PR.
> - **(b):** enmendar P10 para que se ajuste al flujo de trabajo de una sola persona.
>
> La misma práctica afecta igual a la 003, que la recoge como el H-33 de su certificación. La 001 y la 002 se
> certificaron con ella sin que se señalara.
>
> **Lo demás que queda pendiente de David** (sección 6) no impide el veredicto:
>
> - las decisiones tomadas por su delegación: A-11 a A-14, las revisiones de D-01, D-03, D-04 y D-11 del plan, la
>   enmienda 1.1.1 de la constitución, el cierre de la T53 y el criterio de alcance de la sección 5;
> - los hallazgos menores aceptados por delegación: H-14 b, H-17, H-22 y una parte de H-23. H-14 b incumple P10, así
>   que esa aceptación no basta y va con H-34 a la decisión de David;
> - tres comprobaciones a mano: escuchar con TalkBack, ver el lápiz y los flotantes al volver al traductor y el tiempo
>   del resalte con Lucía (T53).
>
> Si David rechaza la enmienda 1.1.1, se reabre H-09 y P8 vuelve a incumplirse (o la versión de tienda a cerrarse).
>
> Cómo queda la lista de 07-verify:
>
> - [x] Todas las tareas de `tasks.md` están marcadas. Las 74 lo están en el árbol de trabajo, aún sin commit. Las que
>   piden que David revise algo (T56, T59, T60, T63, T69 y T71) se marcaron por su delegación; la T58 no tiene la
>   lectura de `font_scale` con adb que pedía. La T74 se marcó sin ejecutar la mutación en un dispositivo (H-30) y la
>   T53 con la lectura de RNF-004 decidida por delegación (§6).
> - [x] La suite completa y el lint pasan, ejecutados ahora. `./gradlew test lint detekt` está en verde en `a7add0f`.
>   La batería de dispositivo corrió sobre el árbol de `55875a9`, y lo que cambió después (`MakiComponentsTest`) o se
>   cortó por el emulador se repitió sobre `a7add0f` y pasa (sección 2). Después, los ocho commits del arreglo del
>   H-34 de la 003, de `c464d96` a `749ffe1` (HEAD), solo cambian archivos de `specs/003-catalogo-de-senas/` y el texto
>   del KDoc de `UnityBackBridge.kt`, fuera de la 012.
> - [x] Cada RF y RNF tiene al menos una prueba que pasa y comprueba su escenario. RNF-002 se comprueba con una medida
>   manual de pasos exactos, y RF-015 y la parte de RNF-004 con Lucía, también a mano.
> - [ ] Ningún principio de la constitución se incumple. **No se cumple: P10 está incumplido** (H-34, bloqueante y
>   abierto). `develop` recibe los cambios por push directo, sin PR, y H-14 b (la especificación después del código)
>   también incumple P10 (sección 3). Es la única casilla que impide CONFORME. P8 se cumple con la enmienda 1.1.1,
>   delegada.
> - [x] No se construyó nada de «Fuera de alcance» (lo comprobaron las lentes 2 de la primera ronda y de la tercera).
> - [x] La verificación independiente se hizo y no deja hallazgos bloqueantes abiertos. Ningún verificador dejó un
>   bloqueante abierto. H-34, bloqueante y abierto, sale de la revisión de este documento (secciones 3 y 5).
> - [x] Los hallazgos mayores están corregidos o aceptados: todos corregidos.
> - [x] `spec.md` y `plan.md` describen lo que realmente se construyó. La spec tiene A-11 a A-14 y las cifras corregidas
>   de A-07. El plan tiene las filas RF-007 y P3 corregidas (`c662cd8`), D-01, D-03, D-04 y D-11 revisadas y las tablas
>   de la segunda y la tercera ronda en §11 con hashes de `develop` (`998ef9d`). Las desviaciones declaradas están en
>   la sección 6.
> - [x] `validate.py --feature 012` termina sin errores.

## 1. Matriz de trazabilidad

Las pruebas son de tres clases:

- **JVM**, con `./gradlew test`.
- **Instrumentadas** con el motor simulado, con `./gradlew :app:connectedMockDevDebugAndroidTest`. Corren en el
  Motorola moto g84 5G (API 35, navegación de tres botones) y en el AVD `maki_x86_64_api36` (gestos). `FontScaleTest`,
  `CatalogScreenTest` y `DockKeyboardTest` corren también en el AVD de 5,5 pulgadas, `maki_x86_64_55in` (392 dp,
  navegación de tres botones).
- **Comprobaciones manuales** y medidas con el motor real, recogidas en [evidencia.md](evidencia.md) (T51 a T53).

«Resultado» es el de las ejecuciones finales (sección 2):

- La batería de dispositivo corrió sobre el árbol de `55875a9`. En el moto g84, la suite entera de una vez. En
  `maki_x86_64_api36`, clase a clase. En `maki_x86_64_55in`, las tres clases citadas.
- Las clases que el emulador cortó y `MakiComponentsTest`, que cambió en la cuarta ronda, se repitieron sobre
  `a7add0f`.
- `a7add0f` solo añade a ese árbol `d3e857c` (dos pruebas de `MakiComponentsTest`), `8c1870d` (la analítica de la
  búsqueda de la 003, que ninguna instrumentada mira) y documentos.

Las pruebas que se añadieron o cambiaron en los arreglos llevan la ronda y su commit de `develop`, y las de la T53,
«(T53, `2e6aef7`)». Las instrumentadas se citan en camelCase y las JVM con su frase, como se llaman en el código. Se
abrió cada prueba citada y se comparó su aserción con el «Entonces»; lo que no afirma se dice en la fila. Las pruebas de
píxeles comparan con los colores que leen del tema (`MakiTheme`). Los valores de esos colores los fija
`MakiThemeContrastTest` › cada papel del esquema claro y del oscuro tiene el valor de la tabla de §5.

| Requisito | Escenario | Prueba automatizada | Resultado |
|-----------|-----------|---------------------|-----------|
| RF-001 | el traductor en reposo | `ThemeIdentityTest` › elTraductorEnReposoTieneFondoMentaLapizNaranjaPausaTurquesaAtenuadaYLosDemasFlotantesBlancos (tema claro por `UserPreferencesRepository.setTheme`, la app de verdad con `LaunchRoute`: fondo = `background`; lápiz = `accent` con icono en `onAccent`; pausar = `primary` con icono `onPrimary` y detener y repetir = `surface` con icono `onSurface`, los tres mezclados con `alpha.disabled` porque en reposo y sin frase están deshabilitados; velocidad y encuadre = `surface` con `onSurface`); `TranslateScreenTest` › losFlotantesTienenSuEstiloYElLapizSuEsquinaProtagonista (con frase: pausar en `primary` sin atenuar, detener en `surface`, lápiz en `accent`); `MakiThemeContrastTest` › cada papel del esquema claro y del oscuro tiene el valor de la tabla de §5 (fondo #F4FAF9, naranja #F2894A con tinta #0F2B2A, turquesa pleno #0A766C con blanco), la tinta sobre el naranja y el blanco sobre el turquesa pleno superan 4,5 a 1, cada par de la tabla cumple su umbral en claro y en oscuro; manual con Lucía en claro (evidencia, T52) | pasa (en reposo, la pausa se compara atenuada: §6) |
| RF-002 | tamaño de letra del sistema al 130 % | `FontScaleTest` › al130LaGlosaLasPalabrasYReproducirTodoDeFamiliaMiden13VecesLoQueAl100YNoDesbordan («abuela», «abuela · abuelas» y «Reproducir todo»: la letra maquetada crece lo que el sistema da a su `sp` con la escala 1,3 y ningún texto desborda; no afirma la familia de la fuente en el dispositivo; la sospecha de que la aserción se compara consigo misma se descartó, H-08), al130LasPalabrasDeCadaFilaDeFamiliaYLaDeComputadoraEnColegioSeLeenEnteras (1.ª ronda, `b78048c`: recorre las señas de Familia del repositorio, desplaza la lista hasta cada fila y comprueba con `fits()` la glosa y la línea de palabras con «+n», sin puntos suspensivos ni nada fuera de la fila; fallaría con la línea de una sola fila y «…» de antes, H-01); `MakiTypographyTest` › los quince estilos usan Nunito, títulos en Black y cuerpo y etiquetas en SemiBold; manual: Nunito en 600 y 900 en API 26, API 29 y el moto g84, y capturas al 130 % en el moto g84 y en `maki_x86_64_55in` (evidencia, T51, anteriores a los arreglos) | pasa (moto g84, `maki_x86_64_api36` y `maki_x86_64_55in`, `FontScaleTest` 17 de 17 en los tres) |
| RF-003 | la cabecera del catálogo | `AvatarHeaderTest` › expandidaLaEscenaPublicadaEsUnaTarjetaConLaEsquinaInferiorIzquierdaPequenaYElBotonDePlegarEsTonal (escena publicada `Panel`, esquina `BottomStart`, `circle` 0, tinte turquesa claro; relleno del botón de plegar = `primaryContainer`); `MakiTokensTest` › hero deja pequeña la esquina indicada y grandes las otras tres (8 frente a 28), iconHero deja pequeña la esquina indicada y medias las otras tres, los radios son 8, 16 y 28 más la píldora, los huecos de Material, el botón de icono, los campos y los chips solo usan esos radios, ninguna forma del sistema de diseño escribe su radio a mano y, desde la 3.ª ronda (`3634955`, H-25), un campo de una línea es píldora con cualquier alto y uno de varias conserva el radio grande; `MakiComponentsTest` › panelDejaPequenaLaEsquinaPedidaYPintaSuFormaOrganicaDentro, elBotonDeIconoEsUnCuadradoDeAlMenos48DpConEsquinasDe16, makiCardDejaPequenaLaEsquinaQueRecibeYGrandesLasOtrasTres, elBotonPrincipalTienePequenaLaEsquinaInferiorIzquierda, elFlotanteConCornerUsaLaEsquinaProtagonista y, desde la 3.ª ronda (`3634955`), conLaLetraAl200ElCampoDeUnaLineaSigueSiendoUnaPildora; `IdentityShadowsTest` › pausarYEncuadreLlevanSuEsquinaPequenaYElLapizMide68ConLaSuya; `MakiShadowsTest` › elLapizMide68ConLaEsquinaInferiorDerechaPequenaYSuHaloNaranja; `MakiCategoryTileTest` › laTarjetaUsaLaEsquinaQueRecibe; `CategoryAppearanceTest` › heroCornerFor alterna BottomStart, BottomEnd, TopEnd y TopStart; `CatalogScreenTest` › laFilaEnCursoTieneFondoNaranjaClaroElPuntoReproduciendoYElBotonAccentYLasDemasElBotonTonal (esquina inferior izquierda pequeña). Desde la 2.ª ronda (`b629b80`, H-18), el círculo de la cara de la franja compacta recorta su pulsación con `MakiTheme.extendedShapes.pill`, y `check_design_tokens.py` informa de las formas de Compose escritas a mano (`b1195cc`; desde `971f488`, también las importadas con alias): `tools/tests/test_checks.py` › test_una_forma_escrita_a_mano_en_una_pantalla_termina_con_1_y_nombra_el_archivo, test_una_forma_importada_con_alias_termina_con_1_y_nombra_el_import | pasa (`MakiComponentsTest` 25 de 25 en los dos dispositivos, sobre `a7add0f`) |
| RF-004 | cambiar de sección desde la píldora | `MainActivityMockTest` › laPildoraEstaYLaSeccionCambiaAlPulsarla (1.ª ronda, `9d8828d`: con el traductor, su ítem seleccionado y con el texto «Traductor»; tras pulsar Catálogo, el ítem de Catálogo seleccionado y con el texto «Catálogo», y el del traductor sin seleccionar, sin texto y con la descripción «Traductor»; Ajustes seleccionado al pulsarlo), alTocarOtraSeccionElResalteDeLaPildoraArrancaAntesDeQueSeCompongaLaSeccionNueva (T53, `2e6aef7`), losFlotantesDelTraductorSeOcultanMientrasCambiaLaSeccionAlSalirYAlVolver (1.ª ronda, `608909d`: a mitad del fundido el lápiz no está en el árbol de semántica, ni al salir ni al volver, y sí al final; antes comparaba píxeles, H-03), enElTraductorElHuecoDelAvatarYElLapizQuedanEnterosEncimaDeLaPildora, elRectanguloPublicadoDelTraductorNoCambiaTrasElPrimerFotograma; `MakiDockTest` › elActivoMuestraIconoYNombreYLosOtrosSoloElIconoConSuNombreComoDescripcion, cadaSeccionEsUnaPestanaYLaActivaEstaSeleccionada, pulsarUnaSeccionAvisaSuIdentificador, elResalteTerminaDeMoverseEn250Ms, alAparecerElItemActivoYaTieneSuResalte (sobre `primary`), laPildoraEsBlanca, unToqueEnElBordeOEntreLosItemsDeLaPildoraNoLlegaALoQueTapa; `DockKeyboardTest` › laUltimaCategoriaLaUltimaSenaDeVerbosYElUltimoResultadoDeBusquedaSePulsanConUnToqueRealPorEncimaDeLaPildora; `FontScaleTest` › al200LaUltimaCategoriaYElLapizQuedanPorEncimaDeLaPildora; `DockInsetTest` › sinTecladoSectionBottomPaddingEsElMargenDeLaPildora, sinPildoraSectionBottomPaddingEsCero; `TranslateScreenTest` › conElMargenDeLaPildoraElEscenarioElLapizYElAnfitrionDeAvisosQuedanPorEncimaDeEl; `TranslatorRestoreTest` › alVolverDelCatalogoElBorradorYLaPausaSeConservan (lo que la sección guardaba) | pasa (`MakiDockTest`, 10 de 10 en `maki_x86_64_api36` en la repetición sobre `a7add0f`; el deslizamiento hasta su sitio se comprueba con la píldora sola, en `MakiDockTest`; en la app, la selección, los nombres y que el resalte arranca antes que la sección nueva) |
| RF-004 | el teclado oculta la píldora | `DockKeyboardTest` › elTecladoDeLaBusquedaOcultaLaPildoraYCerrarloLaDevuelve (al tocar la búsqueda espera el teclado y que la píldora deje de componerse; al cerrarlo, que vuelva), alLlegarDesdeLaBusquedaConTraducirElRectanguloDelTraductorNoSeCorrige; `MakiDockTest` › conVisibleFalsoNoHayPildora | pasa (`DockKeyboardTest` 6 de 6 en los tres dispositivos) |
| RF-005 | el detalle de una seña | `CatalogScreenTest` › elDetalleMuestraReproducirComoBotonPrincipalYUsarEnElTraductorComoContorno («Reproducir» relleno de `accent`; desde la 2.ª ronda, `cbef164` (H-11), captura el nodo de su texto y exige píxeles de `onAccent`, la tinta, que con la etiqueta en blanco no habría; desde `f2500ff`, compone el detalle fuera de las barras del sistema, porque en `maki_x86_64_55in` la barra de navegación aclaraba los botones; «Usar en el traductor» relleno de `surface` con borde `primary`; sobre el detalle de «mucho», no de «mama»); `MakiComponentsTest` › deshabilitadoConservaElTonoYBajaLaOpacidad (Primary y las cuatro variantes de `MakiIconButton` y de `MakiFloatingButton`) y deshabilitadosElSecundarioElDeContornoYElDeTextoConservanSuTonoYBajanLaOpacidad (3.ª ronda, `684d59c`, H-28: el relleno con su color a `alpha.disabled` sobre el fondo, el texto atenuado lejos del borde y el borde turquesa atenuado del de contorno); desde la 4.ª ronda (`d3e857c`, H-30), las dos exigen además que ningún píxel del interior del botón quede en el tono pleno del texto (`fullToneLabelPixels`), la comprobación que falla si el texto deja de atenuarse; `MakiShadowsTest` › losFlotantesProyectanSuSombraDebajoSalvoDeshabilitados, elBotonDeIconoYElCampoElevadosPierdenLaSombraDeshabilitados, laTarjetaElevadaProyectaSombraYLaPlanaNo, elBotonPrincipalLlevaElHaloNaranja, elBotonPrincipalSinElevatedNoLlevaHalo (A-14); `TranslateScreenTest` › enLaHojaTraducirVaSinHaloPorqueElDesplazamientoLoCortaria (A-14); `MakiTokensTest` › en claro las sombras son las de los bocetos y el lápiz cabe en el margen de su Popup, en oscuro las sombras van en negro y más densas que en claro; `MakiDockTest` › laPildoraProyectaSuSombraDebajo; `CatalogScreenTest` › elBuscadorYAtrasProyectanSuSombraComoLosBocetos; `IdentityShadowsTest` › laSombraDeLosFlotantesYElHaloDelLapizSeVenEnterosSinMoverLosBotones, laTarjetaAcercaDeEsPlana. Sin prueba propia: que las tarjetas de categoría y la escena no lleven sombra (capturas de T52) y que «Reintentar» de la tarjeta de error vaya sin halo (solo el `actionElevated = false` de `StageScreen`, sobre el mismo parámetro que prueba `MakiShadowsTest`) | pasa (`MakiShadowsTest` 6 de 6 en `maki_x86_64_api36` en la repetición sobre `a7add0f`) |
| RF-006 | enfocar la búsqueda | `CatalogFlowTest` › enfocarLaBusquedaPoneElBordeEnTurquesaPlenoYMuestraLaLupa (borde `outline` sin foco y `primary` con foco; la lupa en `onSurfaceVariant` y `MakiIcons.Ui.search` como icono delantero); `DockKeyboardTest` › elTecladoDeLaBusquedaOcultaLaPildoraYCerrarloLaDevuelve (tocar el campo abre el teclado); `CatalogScreenTest` › elBuscadorYAtrasProyectanSuSombraComoLosBocetos; `MakiComponentsTest` › conElFocoElBordeDelCampoPasaATurquesaPleno, elIconoInicialSeMuestra, conCuatroLineasElTextoQuedaDentroDelBorde y, desde la 3.ª ronda (`3634955`, H-25), conLaLetraAl200ElCampoDeUnaLineaSigueSiendoUnaPildora; `MakiTokensTest` › un campo de una línea es píldora con cualquier alto y uno de varias conserva el radio grande; `TranslateScreenTest` › elCampoDeLaHojaTieneElBordeTurquesaAlEnfocar (que el campo de la hoja vaya sin sombra no tiene prueba). En dev y qa la insignia de entorno tapa parte de la píldora de búsqueda (H-17, aceptado por delegación) | pasa (`CatalogFlowTest` 7 de 7 en `maki_x86_64_api36` en la repetición sobre `a7add0f`) |
| RF-007 | la cuadrícula de categorías | `CatalogScreenTest` › familiaEsCoralConLaMarcaDeDosPersonasY22Senas (texto «22 señas», apariencia `Coral` + `MakiIcons.Category.family`, marca pintada y relleno `coral.container`), alfabetoEsLilaConAaY29Senas, lasDosPrimerasTarjetasCompartenFilaYLaTerceraVaDebajo, lasTarjetasDeUnaFilaMidenLoMismoAunqueUnNombreOcupeDosLineas, elRecuentoDice0Senas1SenaY22Senas, conElSistemaEnFrancesElRecuentoSigueLasReglasDelEspanol (estado fijo con tres categorías); `CategoryGridTest` (JVM, 1.ª ronda, `b78048c`, A-11) › con los nombres en media cuadrícula van dos columnas, si algún nombre no cabe en media cuadrícula va una columna, las celdas reparten el ancho sin el hueco y todas miden lo mismo salvo el redondeo; `FontScaleTest` › al130LaCuadriculaDeCategoriasSigueEnDosColumnas (Alfabeto y Números comparten fila y Números va a la derecha); `CatalogEngineStatesTest` › lasCategoriasSeVenConElMotorAunCargando (catálogo del motor simulado: «Alfabeto» con «29 señas» y «Familia» con «22 señas»); `CategoryAppearanceTest` › las veinte categorías del catálogo tienen familia y marca (las 20 de `core/database/src/main/assets/catalog.json` contra la tabla de RF-007, cada una con su marca propia); `MakiIconsTest` › hay dieciocho marcas de vector, dos de texto y la genérica, las marcas de texto apuntan a sus recursos; `MakiCategoryTileTest` › laMarcaDeTextoSePintaYEstaOcultaParaLaAccesibilidad, laMarcaDeVectorSePintaA28DpEnSuCuadradoDe44, laTarjetaSeAnunciaConNombreYRecuentoSinLeerLaMarca. La fila RF-007 del plan las atribuye bien desde `c662cd8` (H-14 a) | pasa |
| RF-007 | una categoría nueva del motor | `CatalogScreenTest` › unaCategoriaNuevaSeVeEnTurquesaClaroConLaMarcaGenerica («Transporte»: apariencia `Neutral` + `MakiIcons.generic`, marca pintada genérica y relleno `neutral.container`); `CategoryAppearanceTest` › una categoría desconocida recibe la neutra y la marca genérica («transport» y el identificador vacío) | pasa |
| RF-008 | reproducir «mama» | `CatalogScreenTest` › laFilaEnCursoTieneFondoNaranjaClaroElPuntoReproduciendoYElBotonAccentYLasDemasElBotonTonal (estado fijo con «mama» sonando: fondo `highlightContainer`, punto «Reproduciendo» en `accentText`, botón en `accent`; «papa» con el botón en `primaryContainer` y sin fondo); `AvatarHeaderTest` › mientrasSuenaDetenerVaEnAcentoYLosBotonesDeLaFranjaLlevanSusIconos; `CatalogPlaybackReducerTest` › started marca la seña y completed la libera («hasta que termina»); `CatalogFlowTest` › reproducirMamaResaltaLaFilaYLaLiberaAlTerminar (dispositivo: espera el punto «Reproduciendo» y, desde `1f3d2ed` de la 003, termina con `waitForPlaybackIdle`, que espera a que ningún punto diga «Reproduciendo»). Sin prueba propia: la glosa en peso negro y las palabras en tinta atenuada (capturas de T52); desde `b78048c` las palabras siguen en otra línea (H-01) | pasa (`CatalogFlowTest` 7 de 7 en la repetición; su espera de 15 s se agotó en dos ejecuciones del AVD, §2) |
| RF-009 | la franja del traductor durante una frase | `TranslateScreenTest` › laFranjaDelEscenarioDeRf009MuestraHolaRellenoBuenosNaranjaDiasConBordeYDavidDiscontinuo («Hola» en `primaryContainer`; «buenos» en `accent`, con tinta y en peso negro; «días» en `surface` con borde continuo `outline` y texto en tinta; «D·A·V·I·D» en `surface` con borde discontinuo y descripción «David, se deletrea»), mientrasSeDeletreaDavidSuChipSigueDiscontinuoYLaLetraEnCursoSeResalta (solo la «A» con fondo `highlight`), entreDosSenasLaFranjaMantieneBuenosEnNaranjaYLoAnuncia, enPausaEntreDosSenasAnunciaLaUltimaAlcanzada, unaPalabraIgnoradaDeLaFranjaVaConBordeContinuoYTextoAtenuado, tocarUnChipDePalabraLaRepite, laPalabraDe41LetrasSeVeEnteraDentroDelAncho; `PhraseSegmentsTest` › mientras suena buenos, Hola está signada, buenos suena y días está pendiente, antes del primer tramo todas las palabras con seña están pendientes, en pausa antes del primer tramo siguen pendientes, entre dos señas la última sigue en curso, en reposo las palabras con seña son de clase, mientras se deletrea David su papel sigue siendo Spelled y solo la letra en curso se resalta, cada papel se pinta con su estilo de chip, David se muestra como D·A·V·I·D, la tercera letra de David resalta la posición 4 del texto con puntos, una palabra de 41 letras se muestra con 81 caracteres y su última letra en la posición 80; `TranslationReducerTest` › cada tramo actualiza el alcanzado, sync sin tramo conserva el alcanzado, repetir la misma frase vacía el alcanzado, detener vacía el tramo alcanzado; `TranslateViewModelTest` › el motor sin tramo deja en la frase el tramo alcanzado; `MakiComponentsTest` › highlightRangePintaEsasLetrasConHighlight, dashedDibujaUnBordeDiscontinuo, elChipIgnoradoTieneElBordeOutlineYElTextoAtenuado | pasa |
| RF-009 | repetir una palabra tocada (A-13, escenario nuevo de la 2.ª ronda) | `PhraseSegmentsTest` (2.ª ronda, `7d9c64a`) › mientras se repite buenos sola, Hola y días conservan el aspecto de la frase terminada, antes del tramo de la palabra repetida solo ella suena y ninguna queda pendiente, un tramo de fuera de la palabra repetida no marca ninguna otra, al repetir David sola su letra en curso se resalta y las palabras de después no quedan pendientes, en reposo la palabra repetida no cambia nada («al terminar, buenos vuelve a ser turquesa claro») y, desde la 3.ª ronda (`2b27be0`, H-20), al repetir una deletreada una letra de otra deletreada que quedó de referencia no se resalta; `TranslateViewModelTest` (2.ª ronda) › al repetir buenos sola las demás palabras conservan el aspecto de la frase terminada, tocar una palabra mientras suena la frase deja las demás con el aspecto de la frase terminada, si el motor rechaza la palabra tocada la frase en curso conserva su avance, si el motor rechaza otra palabra tocada durante la repetición sigue marcada la primera, repetir tras tocar una palabra vuelve a marcar el avance de la frase entera y, desde la 3.ª ronda (`2b27be0`, H-20), si el motor rechaza la palabra tocada en pausa antes del primer tramo al reanudar no la marca (con la mutación `!failed.and(false)` de la verificación falla «expected null, but was:<0>»); `TranslateScreenTest` › mientrasSeRepiteBuenosSolaLasDemasConservanElAspectoDeLaFraseTerminada («Hola» y «días» en `primaryContainer`, «buenos» en `accent` y «D·A·V·I·D» discontinuo); `TranslatorFlowTest` › mientrasSeRepiteUnaPalabraLasDeDespuesNoQuedanPendientes (motor simulado: traduce «David, buenos días», toca «David», pausa durante el deletreo y comprueba que «buenos» y «días» conservan el relleno turquesa claro) | pasa (`TranslateScreenTest` 24 de 24 y `TranslatorFlowTest` 10 de 10 en los dos dispositivos) |
| RF-009 | el análisis previo de la hoja | `TranslatorPreviewTest` › elAnalisisPrevioMuestraHolaEnUnChipRellenoYDavidDiscontinuo (con «Hola, buenos días David»: «Hola» en `primaryContainer` y «D·A·V·I·D» en `surface` con borde discontinuo), laLeyendaMuestraConSenaDeletreadaEIgnorada, unaPalabraDe41LetrasSeDeletreaEnLaVistaPrevia | pasa |
| RF-009 | (requisito) chips de las palabras del detalle | `CatalogScreenTest` › elDetalleMuestraLaPrimeraPalabraRellenaYLasDemasConBorde (la primera en `primaryContainer`; las demás en `surface` con borde `outline`) | pasa |
| RF-010 | la escena en el traductor | `MainActivityMockTest` › elTraductorPublicaLaEscenaBlobTurquesaClara (escena publicada = `MakiScene(primaryContainer, neutral.scene, Blob)`); `AvatarSceneTest` › stageScreenPintaLaEscenaDetrasDeLaSuperficieYSinEscenaNoHayForma (con la superficie vacía: en el centro la superficie, alrededor la escena; sin escena, el fondo), panelPintaLaFormaOrganicaDentroDeLaTarjeta, cambiarSoloLaEscenaLaVuelveAPublicar, conFrameOverrideCambiarSoloLaEscenaPublicaElOverrideConLaEscenaNuevaYNuncaLosLimitesDelHueco; `AvatarFrameStateTest` › la escena viaja con el rectángulo, publicar otra escena en el mismo sitio la sustituye, con frameOverride, cambiar la escena no publica los límites del hueco, la escena y el rectángulo llegan en la misma publicación; `MakiComponentsTest` › conCircle1LaEscenaEsUnCirculoYLasEsquinasDeSuCajaQuedanTransparentes, laEscenaExponeSuValorEnLaPropiedadSemanticaDePrueba; `AvatarHeaderTest` › abrirFamiliaPublicaLaEscenaCoralClaraYVolverLaDevuelveATurquesaClara, compactaLaEscenaPublicadaEsElCirculoTurquesaClaro, laBusquedaPublicaLaEscenaTurquesaClaraYElDetalleAbiertoDesdeEllaLaDeLaFamiliaDeSuSena; `HeaderMetricsTest` › sceneCircle va de 0 expandida a 1 compacta, la tarjeta de la franja no se cruza con el rectángulo del avatar en ningún progreso, stripHeight es el mayor entre avatarStrip y el contenido; `AvatarHeaderStripTest` (4); manual: la forma tras Lucía en claro y en oscuro (evidencia, T52). Lo que se pinta sin tarjeta sobre la escena va en tinta desde la 3.ª ronda (H-24, fila RF-012) | pasa |
| RF-011 | el catálogo en oscuro | `ThemeIdentityTest` › enOscuroElFondoEsVerdeAzuladoLasTarjetasConservanSuColorAtenuadoYLosTextosSonMentaPalida (1.ª ronda, `9d8828d`: preferencia «Sistema» y `setApplicationNightMode(MODE_NIGHT_YES)`, con `assumeTrue` de API 31, como pide el «Dado» del escenario; margen de la cuadrícula = `background` oscuro; Familia = `coral.container` oscuro, con `iconContainer`, el icono en `coral.icon` y el nombre en `onContainer`, menta pálida; antes forzaba la preferencia «Oscuro», H-04), enOscuroElTraductorPublicaLaEscenaConElTinteOscuro (igual; solo la escena); `MakiThemeContrastTest` › cada papel del esquema claro y del oscuro tiene el valor de la tabla de §5 (papeles y familias oscuras), el texto y el recuento contrastan 4,5 a 1 sobre cada contenedor de categoría en claro y en oscuro, cada icono y cada marca de texto contrastan 3 a 1 sobre su cuadrado en claro y en oscuro; `AvatarSceneTest` › laEscenaOscuraSePintaDetrasDeLaSuperficie; manual con Lucía en oscuro (evidencia, T52) | pasa (moto g84, API 35, y `maki_x86_64_api36`) |
| RF-012 | búsqueda sin resultados | `CatalogScreenTest` › sinResultadosMuestraLaLupaElMensajeYElBotonPrincipal (con «xilofono», sin tilde: `MakiIcons.Ui.search` en su círculo `primaryContainer` con el icono en `onPrimaryContainer`, el mensaje, y «Traducir “xilofono”» relleno de `accent`, que emite `TranslateQueryClicked`); `MakiComponentsTest` › elIndicadorDeCargaEsTurquesaPleno, elAvisoTieneFondoTintaYTextoMentaPalida; `MakiThemeContrastTest` › la etiqueta del indicador de carga contrasta 4,5 a 1 sobre la escena de cada familia en claro y en oscuro (3.ª ronda, `e5a0230`, H-24: la etiqueta va en `onSurface`; con `onSurfaceVariant` fallaba con Lilac, Coral, Rose y Neutral en claro); `CatalogEngineStatesTest` › elAvisoDelCatalogoQuedaEnteroEncimaDeLaPildora, conElTecladoDeLaBusquedaAbiertoElAvisoQuedaEnteroEncimaDelTeclado. Sin prueba propia: el título en peso negro del mensaje de estado | pasa |
| RF-013 | actualización obligatoria | `UpdateRequiredScreenTest` › muestraElLogoYActualizarEsElBotonPrincipal (logo visible por su descripción «Maki Simi»; «Actualizar» relleno de `accent`); `MakiComponentsTest` › laInsigniaPintaElLogoSobreElTurquesaPleno; `MainActivityMockTest` › ajustesMuestraElTituloAjustesYLaTarjetaAcercaDeConLogoNombreVersionYAvisoDeValidacion (título «Ajustes»; tarjeta «Acerca de» con logo, «Maki Simi <versión> (<código>)» y «Señas pendientes de validar con hablantes de LSP»; desplazable y encima de la píldora; mira el nodo fusionado, no lo que lee TalkBack: H-27); `IdentityShadowsTest` › laTarjetaAcercaDeEsPlana; `StageErrorPopupTest` (comportamiento de la tarjeta de error, no su aspecto: en el moto g84, la de «Reintentar» pasa y la del teclado se omite por supuesto, H-06; en `maki_x86_64_api36`, 2 de 2 en la repetición sobre `a7add0f`, y la de «Reintentar» falla a veces solo en ese AVD, §2); manual: splash e icono de la app antes y después (`evidencia/splash-antes.png`, `splash-despues.png`, `icono-antes.png`, `icono-despues.png`, T05) y la actualización obligatoria y el error del motor con Lucía en claro y en oscuro (evidencia, T52). «El logo es el de siempre» solo se ve en las capturas | pasa |
| RF-014 | los botones flotantes del traductor | `MakiIconsTest` › cada icono mide 24 y solo tiene trazos de 2 con extremos y uniones redondeados (las dieciocho marcas de vector, la genérica y los veintiún iconos de interfaz), hay veintiún iconos de interfaz; `tools/tests/test_checks.py` › test_check_forbidden_imports_rechaza_los_iconos_de_material, con `check_forbidden_imports.py` en 0 y `material-icons-core` retirada del catálogo (`6321c55`); `TranslateScreenTest` › losBotonesDeVelocidadYEncuadreDescribenSuValor («Velocidad, 1×»); `TranslatorControlsTest` › pulsarVelocidadPasaDe1xA1Punto25x; `ThemeIdentityTest` (icono blanco sobre el turquesa pleno, en tinta sobre blanco y sobre naranja); láminas `evidencia/marcas-t06.png`, `marcas-t07.png`, `iconos-interfaz-t08.png`, `iconos-interfaz-t09.png` y la aprobación de A-05. Ninguna prueba afirma qué vector pinta cada flotante: sin la dependencia de Material ni los drawables `ic_translate_*`, solo quedan los de `MakiIcons` | pasa |
| RF-015 | arranque sin la tipografía propia | `MakiTypographyTest` › la familia son dos ResourceFont de nunito_wght con carga local opcional y eje wght 600 y 900, detrás del 900 está sans-serif-black y el 600 cae en la negrita del sistema; manual: compilación de prueba de `6c72022` con `nunito_wght.ttf` vacío, que arranca sin fallar en `maki_x86_64_api26` y en el moto g84, con el 900 más grueso que el 600 (evidencia, T51, `fuente-vacia-*.png`) | pasa («nada falla» solo se comprueba a mano) |
| RNF-001 | contraste, 48 dp y píldora accesible | `MakiThemeContrastTest` (las ocho pruebas, todos los pares de §5 en claro y en oscuro; desde la 3.ª ronda, `e5a0230`, también la etiqueta de carga sobre la escena de cada familia, H-24); `MakiDockTest` › cadaSeccionEsUnaPestanaYLaActivaEstaSeleccionada, cadaItemMideAlMenos48Dp, elActivoMuestraIconoYNombreYLosOtrosSoloElIconoConSuNombreComoDescripcion; `MainActivityMockTest` › laPildoraEstaYLaSeccionCambiaAlPulsarla (tras cambiar de sección, el nombre del inactivo va como descripción) y losFlotantesDelTraductorSeOcultanMientrasCambiaLaSeccionAlSalirYAlVolver (a mitad del fundido el lápiz no está en el árbol de semántica, así que TalkBack no lo lee y no recibe toques); `MakiComponentsTest` › unChipPulsableMideAlMenos48DpDeAlto, elBotonDeIconoEsUnCuadradoDeAlMenos48DpConEsquinasDe16, elChipConDescripcionYElFlotanteDeTextoNoLeenDosVecesSuValor; `TranslateScreenTest` › unChipDePalabraTieneZonaTactilDe48Dp; `MakiCategoryTileTest` › laTarjetaSeAnunciaConNombreYRecuentoSinLeerLaMarca; `PopupAccessibilityTest` › losFlotantesElLapizYLaInsigniaEstanEnVentanasDeAccesibilidadPropias. El contraste se calcula sobre los tokens. Que TalkBack lea entera la tarjeta «Acerca de» se comprobó en las fuentes de Compose UI 1.10.4, no escuchándolo (H-27). No consta un recorrido con TalkBack (pendiente de David, §6). El texto de estado de la superficie simulada sobre la silueta que suena no llega a 3 a 1 (H-33, solo en el motor simulado) | cumple |
| RNF-002 | menos de 400 KB | Sin prueba automatizada. Manual: `apkanalyzer` del APK `mockDevRelease` sin firmar, `f7cb092` frente a `6c72022`: +170 696 bytes de archivo (167 KB) y +174 713 bytes de descarga (evidencia, T53). Las lentes 2 de la segunda y de la tercera ronda midieron la fuente en el APK de release: 276 932 bytes que comprimidos se quedan en 127 004 | cumple (manual) |
| RNF-003 | moto g84 y 5,5" al 130 % | `FontScaleTest` › al130PreguntasYPronombresYDeportesYJuegosCabenEnDosLineasSinDesbordar, al130LaCuadriculaDeCategoriasSigueEnDosColumnas, al130LasPalabrasDeCadaFilaDeFamiliaYLaDeComputadoraEnColegioSeLeenEnteras, al130LaPildoraOcupaMenosDel90PorCientoDelAncho, al130LaFranjaCompactaMuestraLaSenaEnCursoSinDesbordar, al130ElRectanguloPublicadoDelTraductorNoCambiaTrasElPrimerFotograma y, desde la 2.ª ronda (`3a5ef0f`, H-15, A-12), en la app real, al100LaCabeceraDePreguntasYPronombresMuestraElRecuentoEnteroConReproducirTodoAlLado y al130LaCabeceraDePreguntasYPronombresMuestraElRecuentoEnteroSinPartirElNombre (cada texto de la cabecera cabe y no parte palabras, el recuento va en una línea y el título no pisa el botón; con la `Row` de antes fallarían por `fits()` y por partir palabras); `CatalogScreenTest` (a 360 dp) › conUnNombreLargoElRecuentoSeVeEnteroAl100ConReproducirTodoAlLadoYAl200ConElDebajo, y unaCategoriaMuestraGlosaPalabrasYReproducir comprueba el nombre en tinta y el recuento atenuado en `titleMedium`; `ListHeaderTest` (JVM, 2.ª ronda) › si la palabra más larga cabe al lado del botón, el botón va al lado y el título se queda con el resto, justo en el límite el botón sigue al lado, si la palabra más larga no cabe al lado del botón, el botón baja y el título ocupa todo el ancho, si el botón solo ya no cabe, baja, sin botón, una categoría vacía, el título ocupa todo el ancho (contra el reparto de la `Row` anterior fallaban cuatro). Manual: `font_scale` 1,3 en el moto g84 y en `maki_x86_64_55in` (evidencia, T51, capturas anteriores a los arreglos; en `letra130-55in-catalogo.png` la insignia de entorno tapa el final del texto de ayuda del buscador, H-17); con Lucía, la cabecera de «Preguntas y pronombres 42» con «Reproducir todo» al lado se ve en las capturas de la 003 (`specs/003-catalogo-de-senas/evidencia/t50-como.png`, `t50-el.png`, `t50-te.png`) | pasa (`FontScaleTest` 17 de 17 y `CatalogScreenTest` 21 de 21 en los tres dispositivos; H-12 y H-15 cerrados) |
| RNF-004 | resalte en 250 ms y sin fotogramas negros | `MakiDockTest` › elResalteTerminaDeMoverseEn250Ms (con el reloj de pruebas, desde el primer fotograma en que el resalte se mueve); `MainActivityMockTest` › alTocarOtraSeccionElResalteDeLaPildoraArrancaAntesDeQueSeCompongaLaSeccionNueva (T53), losFlotantesDelTraductorSeOcultanMientrasCambiaLaSeccionAlSalirYAlVolver (1.ª ronda, `608909d`); manual (evidencia, T53): sin fotogramas negros (a lo sumo el 0,1 % de la pantalla) con `unityDevDebug`; del toque a su sitio, 200 a 250 ms con el motor simulado en `mockDevRelease`, 250 a 333 ms con Lucía en `unityDevRelease` y 417 a 433 ms en `unityDevDebug` | cumple con la lectura del cierre de la T53, decidida por delegación: el deslizamiento dura 250 ms; medido desde el toque, con Lucía pasa de 250 ms (§6) |
| Caso límite | nombre de categoría largo | `MakiCategoryTileTest` › preguntasYPronombresCabeEnDosLineasSinDesbordar; `FontScaleTest` › al130PreguntasYPronombresYDeportesYJuegosCabenEnDosLineasSinDesbordar, al200LosNombresLargosCabenEnDosLineasSinPartirPalabrasConLaCuadriculaEnUnaColumna (1.ª ronda, `b78048c`; desde la 2.ª ronda, `cbef164` (H-10), compara los bordes izquierdos con Alfabeto, que con dos columnas va en la izquierda, y exige que cada tarjeta mida más de media cuadrícula, así que con dos columnas falla); `CategoryGridTest` (JVM, A-11); `CatalogScreenTest` › lasTarjetasDeUnaFilaMidenLoMismoAunqueUnNombreOcupeDosLineas; en la cabecera de la lista, las de A-12 (fila RNF-003) | pasa |
| Caso límite | tamaño de letra al 200 % | `FontScaleTest` › al200LaFranjaDelTraductorLaPildoraYLaFranjaDeLaCabeceraExpandidaYCompactaNoDesbordanNiSeSuperponen (píldora por debajo del 90 % del ancho), al200LosNombresLargosCabenEnDosLineasSinPartirPalabrasConLaCuadriculaEnUnaColumna (A-11, H-10), al200LaUltimaCategoriaYElLapizQuedanPorEncimaDeLaPildora, al200LaCabeceraDePreguntasYPronombresMuestraElRecuentoEnteroSinPartirElNombre (2.ª ronda, `3a5ef0f`, A-12), al200LaVelocidad125YLosFlotantesNoDesbordanNiSeSuperponen (`font_scale` real del sistema), conFontScale2NingunTextoDeLaPantallaPrincipalQuedaRecortado (2.ª ronda, `cbef164` (H-19): comprueba que «Traductor» se maqueta al 200 % y que cada texto de la ventana principal y de los flotantes cabe en su nodo; desde `3c45038`, `fits()` compara el ancho de cada línea con el del nodo, con un píxel de margen); `CatalogScreenTest` › conUnNombreLargoElRecuentoSeVeEnteroAl100ConReproducirTodoAlLadoYAl200ConElDebajo (A-12); `MakiComponentsTest` › conLaLetraAl200ElCampoDeUnaLineaSigueSiendoUnaPildora (3.ª ronda, H-25: «las píldoras crecen con ellos»); `AvatarHeaderStripTest` › al200CompactaLaFranjaCreceHastaElTituloLargoYNoLoRecorta, al200ConElMotorCargandoCompactaElMotivoNoSeRecorta | pasa |
| Caso límite | catálogo con más categorías que la tabla | `CategoryAppearanceTest` › una categoría desconocida recibe la neutra y la marca genérica; `CatalogScreenTest` › unaCategoriaNuevaSeVeEnTurquesaClaroConLaMarcaGenerica | pasa |
| Caso límite | tema oscuro con el avatar | `ThemeIdentityTest` › enOscuroElTraductorPublicaLaEscenaConElTinteOscuro; `AvatarSceneTest` › laEscenaOscuraSePintaDetrasDeLaSuperficie; manual con Lucía en oscuro: la forma visible y la superficie transparente sobre el fondo oscuro (evidencia, T52) | pasa |
| Caso límite | teclado abierto con la hoja de escritura | `DockKeyboardTest` › conLaHojaAbiertaLaHojaEsUnaRaizDistintaPorEncimaDeLaPildora (la píldora en la ventana de la Activity y la hoja en una ventana de diálogo), conLaHojaYSuTecladoAbiertosLaPildoraSigueYElHuecoDelTraductorNoCambiaDeTamano, alTraducirDesdeLaHojaConElTecladoAbiertoLaPildoraNoSeOcultaYElRectanguloPublicadoDelTraductorNoCambia | pasa |
| Caso límite | contraste en los tonos claros | `MakiThemeContrastTest` › cada par de la tabla cumple su umbral en claro y en oscuro (contenedores turquesa y naranja claros y `highlightContainer` con su texto oscuro), el texto y el recuento contrastan 4,5 a 1 sobre cada contenedor de categoría en claro y en oscuro (en claro, el texto de cada familia es la tinta) | pasa |
| A-07 (cifras corregidas en la 4.ª ronda) | tinta sobre el naranja y blanco solo sobre el turquesa pleno | `MakiThemeContrastTest` › la tinta sobre el naranja y el blanco sobre el turquesa pleno superan 4,5 a 1. La prueba afirma umbrales, no las cifras del texto; las de A-07 se recalcularon con su fórmula (2,62 y 6,04) y se corrigieron en `24b1ffc` (H-32) | pasa |
| A-11 (2026-10-22, delegada) | la cuadrícula a una columna con letra grande | `CategoryGridTest` (las tres); `FontScaleTest` › al130LaCuadriculaDeCategoriasSigueEnDosColumnas, al200LosNombresLargosCabenEnDosLineasSinPartirPalabrasConLaCuadriculaEnUnaColumna | pasa |
| A-12 (2026-10-22, delegada) | la cabecera de la lista con el recuento entero | `ListHeaderTest` (las cinco); `FontScaleTest` › al100…, al130… y al200LaCabeceraDePreguntasYPronombres…; `CatalogScreenTest` › conUnNombreLargoElRecuentoSeVeEnteroAl100ConReproducirTodoAlLadoYAl200ConElDebajo, unaCategoriaMuestraGlosaPalabrasYReproducir, unaCategoriaVaciaNoOfreceReproducirTodo | pasa |
| A-13 (2026-10-22, delegada) | la franja mientras se repite una palabra tocada | Las de la fila «RF-009, repetir una palabra tocada» | pasa |
| A-14 (2026-10-22, delegada) | dos botones principales sin halo | `MakiShadowsTest` › elBotonPrincipalSinElevatedNoLlevaHalo; `TranslateScreenTest` › enLaHojaTraducirVaSinHaloPorqueElDesplazamientoLoCortaria | pasa |

## 2. Ejecución de la suite

### Ejecución final

La batería se lanzó el 2026-10-22 entre las 17:20 y las 18:08, sobre el árbol de `55875a9`. Su resumen está en
`C:/Users/david/AppData/Local/Temp/claude/c--Users-david-AndroidStudioProjects-maki-simi/523e7f9e-f2b9-4092-88c0-38bd602248ac/tasks/b95k0id64.output`
y los XML de JUnit en
`C:/Users/david/AppData/Local/Temp/claude/c--Users-david-AndroidStudioProjects-maki-simi/523e7f9e-f2b9-4092-88c0-38bd602248ac/scratchpad/cert3/final2/xml`.

Después, entre las 18:09 y las 18:18, se repitió sobre `a7add0f` lo que había cambiado y lo que el emulador había
cortado. Ese resumen está en
`C:/Users/david/AppData/Local/Temp/claude/c--Users-david-AndroidStudioProjects-maki-simi/523e7f9e-f2b9-4092-88c0-38bd602248ac/tasks/bfs9yingr.output`.

| Comando | Resultado |
|---------|-----------|
| `./gradlew test lint detekt` (árbol de `55875a9`) | 567 pruebas JVM, 0 fallos, 3 omitidas; lint y detekt sin errores |
| `./gradlew test lint detekt` en `a7add0f` | En verde |
| `./gradlew -p build-logic test` | 0. `e329328..a7add0f` no toca `build-logic/` ni `gradle/` |
| `./gradlew :core:database:connectedDebugAndroidTest` | 17 de 17 en el moto g84 y en `maki_x86_64_api36` |
| `./gradlew :app:connectedMockDevDebugAndroidTest` en el moto g84, entera | 216 pruebas, 0 fallos y 1 omitida por supuesto: `StageErrorPopupTest` › laTarjetaQueApareceConElTecladoDeLaHojaAbiertoQuedaCentradaEnElEscenarioAlCerrarse. En esa pantalla la tarjeta centrada (de 659 a 1506) ya cabe sobre el teclado (1560), así que el caso no aplica. El XML (`app_moto`) marca `tests="216" failures="1"`, y ese único `<failure>` es la `AssumptionViolatedException` de la línea 135 |
| La misma en `maki_x86_64_api36`, clase a clase (31 clases, 216 pruebas) | Pasan 27 clases enteras, entre ellas `FontScaleTest` 17, `CatalogScreenTest` 21, `AvatarHeaderTest` 25, `MakiComponentsTest` 25, `TranslateScreenTest` 24, `TranslatorFlowTest` 10, `MainActivityMockTest` 9, `DockKeyboardTest` 6 y `ThemeIdentityTest` 3. No terminan cuatro: (1) `MakiDockTest` (10, falla elResalteTerminaDeMoverseEn250Ms con un `<failure>` vacío) y (2) `MakiShadowsTest` (0 pruebas), por una caída del sistema del emulador («cmd: Can't find service: package», «Transport endpoint is not connected»); (3) `CatalogFlowTest` (0 pruebas), cortada por el `./gradlew --stop` de un verificador de la cuarta ronda («Gradle build daemon has been stopped: stop command received»); (4) `StageErrorPopupTest` › reintentarEnElTraductorRespondeConElToqueInyectadoPorElSistemaYRegistraRequestStatus, que agotó su espera de 5 s tras el toque inyectado (`StageErrorPopupTest.kt:97`) |
| La misma en `maki_x86_64_55in`, tres clases | `FontScaleTest` 17 de 17, `CatalogScreenTest` 21 de 21 y `DockKeyboardTest` 6 de 6 |
| Repetición en `a7add0f`, en `maki_x86_64_api36` ya asentado | `StageErrorPopupTest` › reintentar… sola, ocho veces seguidas: 8 de 8 con el código actual, 8 de 8 con el APK de `96201e6` (el código antes de la segunda ronda) y otra vez 8 de 8 con el actual. Después, `CatalogFlowTest` 7 de 7, `MakiDockTest` 10 de 10, `MakiShadowsTest` 6 de 6, `MakiComponentsTest` 25 de 25 y `StageErrorPopupTest` 2 de 2 |
| Repetición en `a7add0f`, en el moto g84 | `MakiComponentsTest` 25 de 25 (con `d3e857c`) |
| `python -m unittest discover -s tools/tests` | 36 pruebas, OK |
| Las cuatro `tools/check_*.py` | 0 |
| `audit_modules.py .` y `audit_security.py .` | 21 módulos y 246 archivos: 0 errores, 0 avisos |
| `validate.py` | 12 funcionalidades: 0 errores, 0 avisos |
| Al redactar, en `a7add0f` con el árbol de trabajo: `check_versions.py`, `check_design_tokens.py`, `check_remote_config.py`, `check_forbidden_imports.py`, `audit_modules.py .`, `audit_security.py .`, `unittest` de `tools/tests` y `validate.py --feature 012` | Salidas: «0 versiones fuera de gradle/libs.versions.toml.»; «Sin literales visuales ni formas escritas a mano fuera de core/designsystem.»; «Configuración remota coherente: claves y valores por defecto iguales en Kotlin y XML.»; «Sin imports de Unity ni de android.util.Log fuera de su adaptador, ni de los iconos de Material.»; «21 módulos analizados: 0 errores, 0 avisos.»; «246 archivos analizados: 0 errores, 0 avisos.»; 36 pruebas, OK; `validate.py --feature 012`, con este archivo terminado, 0 errores, y otra vez 0 errores y 0 avisos en `749ffe1` |

`DockKeyboardTest` no se ha vuelto a ejecutar en `Pixel_4_-_API_29_-_10` desde la T48.

### Ejecuciones anteriores del día

- **Primera ronda**, de madrugada, en `e329328`:
  - `./gradlew test lint detekt`: 431 pruebas JVM, 0 fallos. `build-logic`, en verde. `:core:database`: 10 de 10.
  - En el moto g84: 201 pruebas, una omitida por supuesto.
  - En `maki_x86_64_api36`, la suite entera degradó el emulador, con 13 fallos de tiempo y de PixelCopy en siete clases
    (`cert/suite-avd36-completa-degradada.xml`). Esas clases pasaron una a una tras un arranque en frío.
  - `cert/suite-avd36-stageerror.xml` registra `StageErrorPopupTest` fallando, pero es de una ejecución de mutación
    deliberada (H-06, descartado).
- **Tras los arreglos de la primera ronda**, en `d9ba103`:
  - 450 pruebas JVM, 0 fallos. `:core:database`: 14 de 14 en los dos dispositivos.
  - En el moto g84: 206 pruebas, 1 omitida por supuesto (`cert/suite-moto-postfix.xml`).
  - En `maki_x86_64_api36`, clase a clase: ocho clases fallaron la primera vez por la degradación del emulador y
    pasaron tras un arranque en frío (resumen en `tasks/bh935j038.output`; ahí `StageErrorPopupTest` da 2 de 2 sin
    omitir).
- **Durante la segunda y la tercera ronda**, de 07:58 a 10:20, con los arreglos de la segunda ronda (`tasks/bk4kc9lt4`,
  `bdea7530s`, `b3uhai043`, `br2xg8vho` y `b5bxdtwjy`):
  - `:core:database` dio 17 de 17 en los dos dispositivos.
  - Dos fallos eran defectos de las pruebas nuevas y se corrigieron antes de la batería final:
    - `FontScaleTest` › conFontScale2NingunTextoDeLaPantallaPrincipalQuedaRecortado fallaba en el moto g84 (08:05) y
      en `maki_x86_64_api36` (08:41 y 09:22) con «“En reposo” se lee entero: … alto false». El texto centrado de la
      superficie simulada se maqueta con todo el ancho disponible, aunque su nodo mide el texto. Lo corrige `3c45038`,
      que compara el ancho de cada línea. En `maki_x86_64_55in` no llegó a ejecutarse con la comprobación anterior: a
      las 09:36 la ejecución se cortó tras cuatro pruebas, sin llegar a ella, y a las 09:45, ya con `3c45038`, pasó
      17 de 17.
    - `CatalogScreenTest` › elDetalleMuestraReproducirComoBotonPrincipalYUsarEnElTraductorComoContorno fallaba en
      `maki_x86_64_55in` con «Reproducir es el principal, naranja». La barra de navegación de tres botones aclaraba los
      botones del detalle. Lo corrige `f2500ff`, que compone el detalle fuera de las barras del sistema.
  - Los demás fallos se atribuyen al emulador (tabla siguiente).

### Registro de la inestabilidad del emulador

Todos los fallos de esta tabla son de los AVD. En el moto g84, en todo el día, solo falló la prueba de «En reposo» de
la lista anterior, que era un defecto de la propia prueba.

| Hora | Dispositivo | Qué falló | Por qué se atribuye al emulador | Repetición |
|------|-------------|-----------|---------------------------------|------------|
| 08:19 | `maki_x86_64_api36` | `CatalogEngineStatesTest`, 3 de 7 (no encuentra «El avatar se está preparando»; `catalog_header_face` no visible) | En la batería de una sola sesión del emulador, de más de una hora de clases seguidas | 7 de 7 a las 09:13 y a las 17:35 |
| 08:23 y 09:55 | `maki_x86_64_api36` | `CatalogFlowTest` › reproducirMamaResaltaLaFilaYLaLiberaAlTerminar, espera de 15 s agotada | La primera, en la misma sesión larga; la segunda, siete minutos después de un arranque en frío (09:48) | 7 de 7 a las 10:13, a las 10:16 y a las 18:15 |
| 08:53 | `maki_x86_64_api36` | `MakiDockTest` (2 de 10 ejecutadas; falla unToqueEnElBordeOEntreLosItemsDeLaPildoraNoLlegaALoQueTapa); `MakiShadowsTest`, `PopupAccessibilityTest` y `StageErrorPopupTest`, sin ejecutar | Caída del sistema del emulador: «cmd: Can't find service: package», «Transport endpoint is not connected» | `MakiDockTest` 10 de 10 a las 09:23, `MakiShadowsTest` 6 de 6 a las 09:24 y `PopupAccessibilityTest` 1 de 1 a las 09:25 |
| 09:16 | `maki_x86_64_api36` | `CatalogFlowTest` › mamaApareceEnMenosDe200MsDesdeLaPulsacion («mama tardó [228, 318, 169] ms») | Una medida de tiempo, siete minutos después de un arranque en frío (09:09) | 7 de 7 a las 10:13, a las 10:16 y a las 18:15 |
| 09:27, 09:56 y 17:51 | `maki_x86_64_api36` | `StageErrorPopupTest` › reintentarEnElTraductorRespondeConElToqueInyectadoPorElSistemaYRegistraRequestStatus: el toque que inyecta el sistema sobre «Reintentar» no produce `requestStatus` en 5 s | Observación abierta, causa sin establecer. La de las 17:51, dos minutos después de la caída del sistema del emulador de las 17:49. Ni `feature/stage` ni la prueba cambian desde `96201e6`, y el APK de ese commit pasa igual. Nunca ha fallado en el moto g84 | 2 de 2 a las 10:12 y a las 10:14; 24 de 24 sola (16 con el código actual y 8 con el de `96201e6`) y 2 de 2 en la clase, de 18:13 a 18:17 |
| 09:36 | `maki_x86_64_55in` | `FontScaleTest` (4 de 17 ejecutadas; falla losFlotantesSiguenVisiblesAl200PorCiento); `CatalogScreenTest`, sin ejecutar | Caída del sistema del emulador: «cmd: Can't find service: package» | 17 de 17 a las 09:45 y a las 18:06 |
| 09:48 | `maki_x86_64_api36` | `FontScaleTest`, `CatalogFlowTest` y `StageErrorPopupTest`, sin ejecutar | «cmd: Failure calling service settings: Broken pipe», justo tras arrancar el AVD | Se repitieron a las 09:52 |
| 09:52 | `maki_x86_64_api36` | `FontScaleTest` (9 de 17 ejecutadas; falla al100LaCabeceraDePreguntasYPronombresMuestraElRecuentoEnteroConReproducirTodoAlLado) | Cuatro minutos después de un arranque en frío (09:48) | 17 de 17 a las 10:20 y a las 17:43 |
| 17:35 | `maki_x86_64_api36` | `CatalogFlowTest`, sin ejecutar | El `./gradlew --stop` con el que un verificador de la cuarta ronda limpió su copia paró también el demonio de la batería, como él mismo avisó | 7 de 7 a las 18:15 |
| 17:49 | `maki_x86_64_api36` | `MakiDockTest` › elResalteTerminaDeMoverseEn250Ms (`<failure>` vacío); `MakiShadowsTest`, sin ejecutar | Caída del sistema del emulador: «cmd: Can't find service: package», «Transport endpoint is not connected» | 10 de 10 y 6 de 6 a las 18:15 y a las 18:16 |

Los fallos se concentran en el AVD recién arrancado, en las sesiones largas y en sus caídas. Una vez asentado el AVD,
`StageErrorPopupTest` y `CatalogFlowTest` pasaron dos veces seguidas de 10:09 a 10:16, `FontScaleTest` a las 10:20, y
todas otra vez en la repetición final. `StageErrorPopupTest` › reintentar… es la única sin causa establecida: falla de vez
en cuando solo en `maki_x86_64_api36`, en la suite degradada de la primera ronda (01:23,
`cert/suite-avd36-completa-degradada.xml`, `ComposeTimeoutException` a los 5000 ms), a las 09:27, a las 09:56 y a las
17:51, dos minutos después de la caída del sistema del emulador de las 17:49. Es una observación abierta (§6).

## 3. Cumplimiento de la constitución

La constitución está en la 1.1.2.

| Principio | Cumple | Evidencia |
|-----------|--------|-----------|
| P1 — dominio puro y puertos en `:core:model` | sí | `python .claude/skills/android-architecture/scripts/audit_modules.py .` → 21 módulos analizados: 0 errores, 0 avisos. Revisión: el único cambio de dominio de la 012 es el tramo alcanzado (`TranslationState.reached` y `TranslationReducer`) en `:feature:translate:domain`, Kotlin puro, sin imports de `android.*` ni `androidx.*`, con `TranslationReducerTest`. `MakiScene` vive en `:core:designsystem` y `AvatarFrame` solo la transporta en `:core:ui`. Los arreglos de las cuatro rondas no tocan el dominio de la 012: A-13 (`7d9c64a`) vive en la presentación, sin cambiar el reductor ni `TranslationState` |
| P2 — una feature no conoce a otra ni a un adaptador | sí | `audit_modules.py` (0 errores) y `python tools/check_forbidden_imports.py` (0). Revisión: la tabla de categorías (`CategoryAppearance.kt`) está en `:feature:catalog:presentation` y el sistema de diseño no conoce el catálogo; `rememberCategoryNamesFit` (`b78048c`) es del sistema de diseño y recibe los nombres ya resueltos; `ListHeader` y `listHeaderSlots` (`3a5ef0f`) están en la feature; el logo llega a `:feature:launch` desde `:core:designsystem` (`maki_logo`, D-14) |
| P3 — Unity detrás de un puerto; compila sin él | sí | `check_forbidden_imports.py` → ningún `com.unity3d` fuera de `core/signavatar/`; las 216 instrumentadas corren con el flavor `mock`. En `:core:signavatar` solo cambia `res/raw/signavatar_keep.xml` (`407934f` y su comentario en `d9ba103`), sin código, y `96201e6..a7add0f` no lo toca. Después, `a7add0f..749ffe1` solo cambia allí el texto del KDoc de `UnityBackBridge.kt`, que es de la 003 (su H-34). La escena se pinta en Compose bajo la superficie (D-07). Las filas de P3 del plan lo dicen desde `c662cd8` (H-09) |
| P4 — contrato MVI | sí | `TranslationState.reached` (dominio) y `PhraseUi.reachedSpan` (contrato) son inmutables y solo se calculan en el reductor y en el mapeo. A-13 añade `PhraseUi.replayedWord` al contrato y un tipo privado e inmutable, `WordReplays`, en `TranslateViewModel`, sin intents nuevos; su lógica la prueban `TranslateViewModelTest` (seis pruebas de la palabra repetida, una de la 3.ª ronda) y `PhraseSegmentsTest`. `608909d` cambia el parámetro `overlayAlpha` de `TranslateScreen` y `TranslateRoute` por `overlaysVisible: () -> Boolean`, sin estado nuevo en el ViewModel. `SettingsPlaceholderScreen` es un marcador sin ViewModel que recibe `AppInfo`. No se recorrió la lista completa de `.claude/skills/android-mvi-compose/SKILL.md` |
| P5 — ningún valor visual a mano | sí | `python tools/check_design_tokens.py` → «Sin literales visuales ni formas escritas a mano fuera de core/designsystem.». Desde `b1195cc` el script vigila también las formas de Compose escritas a mano, y desde `971f488` las importadas con alias, sin contar los comentarios. Con el `AvatarHeader.kt` de antes de `b629b80` termina con 1 y nombra `:276 CircleShape` (H-18). `git grep CircleShape -- '*.kt'` fuera de `core/designsystem` solo encuentra las muestras de `tools/tests/fixtures`. Lint sin errores (incluye `HardcodedText`). `MakiThemeContrastTest` cubre todos los pares de §5 en claro y en oscuro, también la etiqueta de carga sobre cada escena (`e5a0230`). `MakiTokensTest` › ninguna forma del sistema de diseño escribe su radio a mano. «Aa», «12» y los textos de Ajustes están en `strings.xml`. Las zonas táctiles de 48 dp se prueban en `MakiDockTest`, `MakiComponentsTest` y `TranslateScreenTest`. El diff de producción `96201e6..a7add0f` no añade `Color(0x`, `.dp` ni `.sp` literales ni formas fuera del sistema de diseño. Queda fuera del script un `object : Shape` propio: hoy no hay ninguno fuera de `core/designsystem/` (H-23, aceptado en parte) |
| P6 — fallos como valores | sí | detekt sin errores. En los diffs de producción `f7cb092..e329328` y `e329328..a7add0f` no se añade ningún `catch`, `runCatching`, `printStackTrace`, `Log.`, `!!` ni `GlobalScope`. La fuente que no carga cae en la reserva sin excepción (RF-015, manual en T51) |
| P7 — una sola fuente de versiones | sí | `python tools/check_versions.py` → «0 versiones fuera de gradle/libs.versions.toml.». En `gradle/` solo cambió `libs.versions.toml`, que pierde `materialIconsCore` y `androidx-compose-material-icons-core` (`6321c55`, T47). Sin dependencias nuevas (Nunito va como recurso y los iconos en Kotlin). `e329328..a7add0f` no toca `gradle/` ni `build-logic/` |
| P8 — privacidad y mínimo privilegio | sí, con la enmienda 1.1.1, por delegación de David y con su aprobación del 2026-10-24 | `python .claude/skills/android-security/scripts/audit_security.py .` → 246 archivos analizados: 0 errores, 0 avisos. En `f7cb092..a7add0f` no cambian manifiestos, `core/remoteconfig`, `remote_config_defaults.xml` ni reglas de R8 (`*.pro`); en `core/analytics` solo una prueba de la 003. `407934f` añade `core/signavatar/src/main/res/raw/signavatar_keep.xml`, con `tools:keep` de los recursos que Unity busca por su nombre (`@string/game_view_content_description`, `@string/FreeformWindow*`, `@color/staticSplashScreenBackgroundColor`, `@color/windowSplashScreen*`, `@id/unitySurfaceView`, `@style/UnityThemeSelector*` y `@style/BaseUnityTheme`); sin ellos, la versión de tienda se cerraba al crear el reproductor. La primera ronda lo encontró fuera de las reglas que admitía P8 1.1.0 (H-09, mayor). `d9ba103` sube la constitución a 1.1.1: P8 admite esa regla y solo esos recursos, y la fila 1.1.1 del registro decía «por delegación de David Bernardo… pendiente de su revisión» (aprobada el 2026-10-24). La lente 1 de la segunda ronda comprobó que el archivo cubre exactamente los recursos de `unityLibrary`. `audit_security.py` solo revisa los `.pro` y no mira los `tools:keep` (nota abierta de H-09). Como contexto: la enmienda 1.1.2 (`6a00149`, el servicio de voz del sistema en P8) es de la 006, también por delegación, y no afecta a la 012 |
| P9 — configuración del entorno y remota | sí | `python tools/check_remote_config.py` → «Configuración remota coherente…». La 012 no lee configuración nueva: `e329328..a7add0f` no toca `core/remoteconfig` ni `remote_config_defaults.xml`. Arranque en modo avión (la verificación de P9 en cada certificación), el 2026-10-22, en el moto g84, con `mockDevDebug` y los datos de la app borrados, sobre el código de `d9ba103` (02:46), antes de los arreglos de la segunda a la cuarta ronda; no se repitió sobre `a7add0f` (que no toca `core/remoteconfig`). Arranque en frío sin red, «Avatar listo» a los 1913 ms (cifra que no consta en ningún registro guardado), sin pantalla de actualización obligatoria (valores por defecto locales de Remote Config), y el catálogo con sus señas empaquetadas («Alfabeto» 29, «Números» 10, «Saludos» 5, «Preguntas y pronombres» 42). Capturas: [modo-avion-traductor.png](evidencia/modo-avion-traductor.png) y [modo-avion-catalogo.png](evidencia/modo-avion-catalogo.png), aún sin seguimiento en git y sin citar en `evidencia.md`. En la del catálogo se ve la insignia de entorno sobre la píldora de búsqueda (H-17) |
| P10 — especificación primero; Conventional Commits | **no** (H-34: integración en `develop` sin PR; y H-14 b) | **Incumplido (H-34, bloqueante y abierto).** P10 dice que «`main` y `develop` solo reciben cambios por PR» (constitución, P10). La integración en `develop` es por push directo, sin PR: 314 commits hasta `749ffe1` (`git rev-list --count 749ffe1`) y ninguna fusión (`git rev-list --merges --count 749ffe1` → 0). Es la práctica de todo el proyecto, no solo de la 012: la 003 la recoge igual (el H-33 de su certificación), y la 001 y la 002 se certificaron con ella sin señalarla. Sigue así: `origin/develop` está en `c236817`, adonde llegó el 2026-10-22 a las 20:09 por push directo con los 24 commits de `09abb1e..c236817` (de `e5a0230` a `c236817`; reflog de `origin/develop`), y solo `ceefa02` y `749ffe1`, del H-34 de la 003, están únicamente en el `develop` local (`git rev-list --count origin/develop..749ffe1` → 2). Lo único que falta para CONFORME es la decisión de David: (a) integrar esos 2 commits por un PR, con el que versiona estas certificaciones, y decidir sobre el historial, H-14 b incluido (la recomendada), o (b) enmendar P10 para el flujo de una sola persona (sección 5, H-34). **H-14 b también incumple P10:** en los arreglos de la primera ronda, la fila A-11 viajó con el código (`b78048c`), pero el texto de RF-007 y el caso límite del 200 % llegaron en `96201e6`, un commit solo de documentación, tres horas y media después. Lo mismo pasó en la 003, con A-23 y A-24 (su H-20). Las dos se aceptaron como historia por delegación de David, con su aprobación del 2026-10-24, porque `96201e6` ya estaba publicado. Como incumplen un principio, esa aceptación no basta para CONFORME: van con H-34 a la decisión de David. **El resto de P10 se cumple:** `spec.md` aprobada (`06c01c5`) y plan y tareas aprobados (`f7cb092`) antes del código. A-10 reescribió RF-003, RF-005 y RF-006 en el mismo commit que el código (`fdb9475`). **Desde la segunda ronda**, cada arreglo lleva en su commit los cambios de la spec y del plan que lo describen: `3a5ef0f` (A-12), `7d9c64a` (A-13 y 002 A-21), `cbef164`, `e5a0230` (D-01), `2b27be0`, `971f488`, `684d59c`, `38a87cd` (A-14), `3634955` (D-03), `998ef9d`, `24b1ffc` y `d3e857c`. Las excepciones son la nota del plan de `b629b80`, que entró en `b1195cc`, el commit siguiente de la misma tarea (H-22, aceptado como historia), y `3c45038` y `f2500ff`, que solo corrigen la prueba en dispositivo y no llevan cambios del plan ni de las tareas. Todos los commits de `f7cb092..a7add0f` siguen Conventional Commits con el módulo como scope. `validate.py`: 0 errores |

## 4. Verificación independiente

- **Quién verificó:** subagentes aislados, sin acceso a la conversación de implementación, a `tasks.md`, a
  `verification.md` ni a `evidencia.md`. Antes de tratar cada hallazgo, lo reprodujo otro subagente, también sin la
  conversación, pero no del todo aislado: algunos, como los que reprodujeron H-12 y H-13 en la segunda ronda, leyeron
  `tasks.md`, los mensajes de commit, el borrador anterior de `verification.md` y la memoria del agente
  (`project-delegacion-hasta-006.md`).
  Ninguno usó adb ni ejecutó pruebas instrumentadas: para ellas se apoyaron en los XML, los registros y los resultados
  de las ejecuciones.
- **Qué recibió:** `docs/constitution.md`, `specs/012-identidad-visual/spec.md`, `plan.md` y el código de la
  funcionalidad. Por ronda:
  - Primera: `06c01c5..e329328`.
  - Segunda: la lente 1, los diffs de `74667a2..d9ba103`, `2e6aef7` y `407934f`; la lente 2, la funcionalidad entera.
    Las dos, con los resultados de la ejecución posterior a los arreglos.
  - Tercera: la lista de hallazgos de la segunda ronda y `5ed4443..09abb1e`. La lente 1, los arreglos; la lente 2, la
    funcionalidad entera, de nuevo.
  - Cuarta: los hallazgos de la tercera ronda y los diffs de `09abb1e` al árbol de `55875a9`.

### Primera ronda (2026-10-22, de madrugada, sobre `e329328`)

Las tres lentes dieron NO CONFORME.

- **Lente 1, requisito a requisito: NO CONFORME, con 5 hallazgos (1 mayor y 4 menores).**
  - Comprobó RF-001 a RF-015, RNF-001 y RNF-004 contra el código y las pruebas.
  - Ejecutó `./gradlew test lint detekt` (BUILD SUCCESSFUL), las cuatro comprobaciones de `tools/`, sus pruebas
    (30 OK) y `validate.py`.
  - Midió los textos con FreeType sobre `nunito_wght.ttf`, calibrado con una captura del moto g84 (231 dp medidos
    frente a 231,1 calculados).
  - Conclusión: al 130 % la línea de palabras de las filas de seña se corta con «…». Le pasa a 16 filas en el moto g84
    y a 52 en el de 5,5", entre ellas «estudiante» en Familia, contra RNF-003 y el escenario de RF-002 (H-01). Al
    200 % se recorta el nombre de las tarjetas (H-02). A eso suma los `Popup` invisibles que reciben toques durante el
    fundido (H-03), `ThemeIdentityTest` forzando el oscuro (H-04) y partes del «Entonces» de RF-004 y RF-005 sin
    aserción (H-05).
  - No ejecutó pruebas instrumentadas, porque el dispositivo estaba ocupado. Tampoco comprobó RF-015 en API 26,
    RNF-002, los fotogramas negros de RNF-004, el aspecto frente a los bocetos ni el modo avión.
- **Lente 2, contratos del plan y casos límite: NO CONFORME, con 4 hallazgos (1 mayor y 3 menores).**
  - Cotejó uno a uno los contratos de §5 del plan, con el resultado «Todos coinciden».
  - Repasó los casos límite: categoría desconocida, avance de la frase, píldora y teclado, tema oscuro, contraste,
    fuente de reserva y escena con los dos motores.
  - Revisó «Fuera de alcance»: sin nada construido de más.
  - Ejecutó las comprobaciones y las auditorías, todas en 0.
  - Su hallazgo mayor: la única ejecución guardada de la prueba de la tarjeta de error con el teclado fallaba en el
    AVD (H-06). Los menores: los `Popup` invisibles (H-03), los nombres de las tarjetas al 200 % (H-02) y la regla de
    conservación fuera de P8 (H-09).
  - No pudo repetir `StageErrorPopupTest`, ver el recorte de las tarjetas en un dispositivo ni comprobar TalkBack.
- **Lente 3, constitución y calidad de las pruebas: NO CONFORME, con 6 hallazgos (1 mayor y 5 menores).**
  - Recorrió P1 a P10 con sus comprobaciones.
  - Buscó `@Ignore`, `assumeTrue`, relojes y pruebas sin aserción.
  - Leyó enteras las pruebas de la 012 y volvió a ejecutar sus módulos JVM, con 0 fallos.
  - Su hallazgo mayor: la misma prueba de la tarjeta de error, que «no tiene ninguna ejecución que pase» (H-06).
  - Los menores:
    - el `@After` de `StageErrorPopupTest` sin `finally` (H-07);
    - `ThemeIdentityTest` (H-04);
    - los `Popup` invisibles (H-03);
    - una aserción de `FontScaleTest` que se compararía consigo misma (H-08);
    - la regla de conservación fuera de P8 (H-09).
- **Reproducción:**
  - De los 15 hallazgos se confirmaron 12 y se refutaron 3: los dos de la tarjeta de error, que salían de una
    ejecución de mutación, y el de la aserción de `FontScaleTest`.
  - Al reproducirlos, el de los nombres de las tarjetas (lente 1) y los dos de la regla de conservación subieron a
    mayores.
  - Agrupados por defecto, quedan en H-01 a H-09.

### Segunda ronda (2026-10-22, sobre `d9ba103`)

La lente 1 dio CONFORME y la lente 2, NO CONFORME. Sus conclusiones se copian tal cual.

- **Lente 1, los hallazgos de la primera ronda y sus arreglos: CONFORME, con 5 hallazgos menores.**
  - Repasó los arreglos uno por uno:
    - `SignRow` está arreglado y su prueba «fallaría sin el arreglo».
    - `MakiCategoryTile` también. Su conclusión: «FontScaleTest fallaría sin el arreglo por las líneas y las palabras
      partidas, pero la comprobación de una columna no discrimina» (H-10). Además, «el “lineal” de la primera ronda
      era incorrecto», porque `Density(d, escala)` de ui-unit 1.10.4 aplica las tablas no lineales.
    - De los `Popup`: «la prueba, que comprueba que el lápiz no está a mitad del fundido en los dos sentidos, fallaría
      con el alfa 0».
    - `ThemeIdentityTest` usa ahora la preferencia «Sistema», como pide el plan.
    - Los nombres de la píldora están añadidos, pero «la parte de RF-005 sigue abierta» (H-11).
    - El `@After` de `StageErrorPopupTest` restaura en un `finally`.
    - P8: el archivo de conservación cubre exactamente los recursos de `unityLibrary` y cita la 1.1.1.
    - En `2e6aef7`, «sin regresiones visibles».
  - Ejecutó `./gradlew test lint detekt` (BUILD SUCCESSFUL), las cuatro comprobaciones (0), las dos auditorías
    (0 errores), las pruebas de `tools/` (30 OK) y `validate.py` (0 errores y 2 avisos). También leyó el XML del moto.
  - No pudo comprobar:
    - ninguna ejecución en `maki_x86_64_55in` (H-12);
    - la tarjeta de error en el AVD después de los arreglos, porque no vio el XML;
    - dónde quedan el lápiz y los flotantes al volver al traductor;
    - la delegación de A-11 y de la 1.1.1 (H-13);
    - `tasks.md`, porque no lo leyó;
    - el aspecto frente a los bocetos, `unityDevDebug`, TalkBack y la regla de conservación en un APK de tienda.
- **Lente 2, la funcionalidad entera, de nuevo: NO CONFORME, con 6 hallazgos (2 mayores y 4 menores).**
  - Leyó la constitución 1.1.1, la spec con A-01 a A-11 y el plan entero.
  - Revisó el sistema de diseño, `core/ui`, `app`, el traductor, el catálogo, el escenario, la actualización
    obligatoria y la regla `signavatar_keep.xml`.
  - Calculó a mano los pares de contraste que la prueba no recorre, y todos cumplen.
  - Descartó dos posibles hallazgos leyendo las fuentes de activity 1.13 y de Compose UI 1.10.4: `enableEdgeToEdge`
    con `uiMode`, y la tarjeta «Acerca de» con TalkBack.
  - Midió con HarfBuzz los anchos de las cabeceras y los botones, cuadrados con la captura t52.
  - Ejecutó `./gradlew test lint detekt` (522 casos entre debug y release, 0 fallos), las comprobaciones, las
    auditorías, las pruebas de `tools/` y `validate.py`.
  - Sus dos hallazgos mayores:
    - la cabecera de la lista pierde el recuento: «“42” no se ve en ninguno de los dos» teléfonos ya al 100 %, con
      «Preguntas y pronombres» (H-15);
    - la certificación «descansa en dos cambios que no tienen aprobación explícita», la enmienda 1.1.1 y A-11 (H-13).
  - Sus menores: el avance falso al repetir una palabra (H-16), la insignia de entorno sobre el buscador (H-17),
    `CircleShape` fuera de `MakiTheme` (H-18) y una prueba del 200 % sin aserciones de maquetado (H-19).
  - No ejecutó pruebas instrumentadas, así que no vio el fallo de la cabecera en un dispositivo. Tampoco comprobó
    RNF-002 (solo el peso de la fuente), RNF-004 en el dispositivo, RF-015 en API 26, `unityDevDebug` ni los bocetos.
- **Reproducción:**
  - De los 11 hallazgos se confirmaron 9.
  - Los dos sobre la delegación no se confirmaron (lente 1, menor; lente 2, mayor). La reproducción los dejó en una
    nota menor de trazabilidad (H-13).
  - La reproducción de H-15 confirmó el fallo al 100 %, pero corrigió a la baja las cifras al 130 %, porque el
    verificador había escalado de forma lineal. Con la escala no lineal fallan dos cabeceras en el moto g84 en lugar
    de tres, y tres en el de 5,5" en lugar de cinco.

### Tercera ronda (2026-10-22, sobre `09abb1e`)

La lente 1 dio CONFORME y la lente 2, NO CONFORME. Sus conclusiones se copian tal cual.

- **Lente 1, los hallazgos de la segunda ronda y sus arreglos: CONFORME, con 4 hallazgos menores.**
  - Leyó la constitución 1.1.2, la spec y el plan con A-11 a A-13, la lista de hallazgos de la segunda ronda y los diffs
    de `5ed4443..09abb1e`. Revisó cada arreglo:
    - H-15 (`3a5ef0f`): «Con el diseño de antes (dos Text y el recuento medido con 0 dp), assertListHeaderFits fallaría
      por fits() y por breaksBetweenWords». Por su estimación con la tabla no lineal, «la afirmación de A-12 de que al
      130 % el botón sigue al lado es verosímil».
    - H-10 (`cbef164`): Alfabeto, en el índice 0, sirve de borde de referencia, y se exige que cada tarjeta mida más de
      media cuadrícula. «Con dos columnas falla».
    - H-11 (`cbef164` y `f2500ff`): se capturan los píxeles del propio nodo «Reproducir» cerca de `onAccent`. «Con la
      etiqueta en blanco no habría ninguno».
    - H-19 (`cbef164` y `3c45038`): «Traductor» se maqueta al 200 % y todos los textos de la ventana principal y de los
      flotantes pasan `fits()`.
    - H-18 (`b629b80` y `b1195cc`): «La regla nueva detecta el CircleShape del AvatarHeader de antes del arreglo».
    - H-16 (`7d9c64a`): «Cumple A-13 en confirmación, pausa, terminar, detener, Repetir, Traducir, rechazo y cambio de
      frase, salvo los huecos de prueba del hallazgo 1, demostrados con mutantes».
    - H-14 a: «la fila RF-007 quedó corregida en c662cd8».
    - H-12: el registro de `FontScaleTest` en `maki_x86_64_55in` (09:45) «termina en BUILD SUCCESSFUL».
  - Ejecutó `./gradlew test lint detekt` (BUILD SUCCESSFUL), las comprobaciones y `audit_modules` (sin hallazgos),
    `validate.py` (0 errores) y las pruebas de `tools/` (33 OK). Las mutaciones las hizo en una copia exportada.
  - No pudo comprobar:
    - ninguna prueba instrumentada ni nada en un dispositivo;
    - el aspecto de la cabecera nueva frente al boceto `Familia.dc.html`, ni si las capturas T52 se repitieron después;
    - los anchos exactos de A-12 con HarfBuzz;
    - una carrera teórica con Unity, «muy improbable»: un `Status` con `Playing(null)` de la frase anterior entre el
      toque y `PlaySpan` confirmaría antes de tiempo;
    - la aprobación por delegación de A-11, A-12, A-13 y de las enmiendas 1.1.1 y 1.1.2, «un asunto de gobernanza que
      solo puede resolver David».
- **Lente 2, la funcionalidad entera, de nuevo: NO CONFORME, con 5 hallazgos (1 mayor y 4 menores).**
  - Revisó contra cada RF y RNF el sistema de diseño completo, los tokens, el catálogo (con la tabla de RF-007 frente a
    los 20 identificadores de `catalog.json`), el traductor, A-13, el escenario, el andamio, Ajustes, la actualización
    obligatoria y la insignia.
  - Recalculó con la fórmula WCAG los pares que la prueba no cubre; buscó literales visuales que el script no ve;
    revisó las animaciones (solo las del plan), el logo y el splash y P10 («los commits de código de A-12 y A-13 llevan
    su spec.md»).
  - Sobre las pruebas añadidas en la segunda ronda: «Todas pueden fallar ante el defecto que vigilan».
  - Ejecutó `./gradlew test lint detekt` (BUILD SUCCESSFUL), las comprobaciones (sin hallazgos), sus pruebas (33 OK),
    las auditorías y `validate.py` (0 errores). Midió la fuente en el APK de release: 276 932 bytes, 127 004
    comprimidos.
  - Su hallazgo mayor (H-24): «En el tema claro el contraste de la etiqueta sobre esa forma queda por debajo de 4,5:1 en
    cuatro familias: Lilac #DCD3FF da 4,08 (Alfabeto, Preguntas y pronombres, Colegio y Adjetivos); Coral #FFD1C9,
    4,19; Rose #FFD0E6, 4,25; y Neutral #C3E9E3, 4,43, que es la de la cuadrícula y la búsqueda, la vista por defecto
    […] MakiThemeContrastTest solo comprueba onSurfaceVariant sobre `container`, nunca sobre `scene`, así que la suite
    no lo detecta».
  - Sus menores: la búsqueda deja de ser píldora con la letra grande (H-25), dos botones principales sin halo sin
    aclaración en la spec (H-26), la tarjeta «Acerca de» con TalkBack (H-27) y los botones deshabilitados que no son
    Primary sin prueba (H-28).
  - No pudo comprobar: ninguna instrumentada ni manual (sin dispositivos); TalkBack real; `unityDevDebug`; las capturas
    frente a los bocetos; RNF-004; RF-015; `apkanalyzer`; las cifras de A-12 con HarfBuzz. Tampoco verificó «si el
    estado “sin resultados” de la búsqueda, que no se desplaza, cabe encima del teclado al 200 % en el teléfono de 5,5
    pulgadas. Por estimación anda justo y podría quedar en parte bajo el teclado».
- **Reproducción:**
  - De los 9 hallazgos se confirmaron 8.
  - El de la tarjeta «Acerca de» se refutó sobre las fuentes de Compose UI 1.10.4 (H-27).
  - El mayor se confirmó con las mismas cifras: «RNF-001 says all normal text must reach 4.5:1 in light and dark, and
    this label does not, so it is a requirement not met: major».
  - Quedan en H-20 a H-28. El plan los nombra por lente y orden (L1-1 a L1-4 y L2-1 a L2-5, tabla «Tercera ronda» de
    §11).

### Cuarta ronda (2026-10-22, sobre el árbol de `55875a9`)

- **Un verificador sobre los arreglos de la tercera ronda y sobre las cifras y los hashes que citan los documentos:
  CONFORME, con 4 hallazgos menores.**
  - Leyó la constitución 1.1.2, la spec y el plan, los hallazgos de la tercera ronda y los diffs desde `09abb1e`. No
    leyó `tasks.md`, `verification.md` ni `evidencia.md`.
  - Sus conclusiones, tal cual:
    - «L2-1, el mayor, está resuelto. La etiqueta pasa a onSurface a través de `loadingLabel`. La prueba nueva de
      MakiThemeContrastTest falla con la mutación `loadingLabel = onSurfaceVariant` exactamente con Lilac 4,08, Coral
      4,19, Rose 4,25 y Neutral 4,43, y pasa con HEAD». Revisó lo demás que se pinta sobre la escena: «la tarjeta de
      error, las etiquetas y los chips llevan fondo propio».
    - L1-1: «las dos pruebas nuevas fallan con las mutaciones de la verificación […] y pasan con HEAD».
    - L2-2 (`fieldFor`): la prueba instrumentada al 200 % «puede fallar»; la búsqueda pasa a píldora y el campo de la
      hoja conserva el radio de 28.
    - L1-4: «los tres tests nuevos de test_checks fallan con el script anterior (5 fallos) y pasan con el nuevo»;
      ninguna forma de quitar comentarios oculta código.
    - L2-3 (A-14): «está en la spec junto con RF-005».
    - «P10: cada commit de la 012 lleva sus cambios de plan, y 38a87cd lleva la spec. No hay cambios de comportamiento
      sin spec».
    - Los recuentos (20 categorías y 859 señas) cuadran con `catalog.json`, y existen todos los nombres de prueba que
      citan las filas RF-003, RF-005, RF-006, RF-009 y RNF-001 del plan.
  - Ejecutó `./gradlew test lint detekt` en una copia (BUILD SUCCESSFUL), las comprobaciones (sin hallazgos), sus
    pruebas (36 OK), `validate.py` (0 errores) y las auditorías (0 errores).
  - Avisó de un incidente propio: su `./gradlew --stop` cortó la ejecución de `CatalogFlowTest` en
    `maki_x86_64_api36`, «hay que repetirla» (se repitió: §2).
  - No pudo comprobar: ninguna instrumentada ni nada en un dispositivo; su segundo hallazgo se apoya en una simulación
    del antialias con PIL, no en una captura; el tercero lo dedujo de la geometría, sin medirlo en pantalla; las cifras
    de A-12 con HarfBuzz; la gobernanza de las decisiones delegadas.
- **Reproducción:** de los 4 hallazgos se confirmaron 3 (H-29, H-30 y H-32). El tercero se refutó (H-31), y su
  reproducción dejó anotado otro defecto, solo del motor simulado (H-33).
- La 003 recibió su propio verificador en esta ronda, también con CONFORME (su `verification.md`).

## 5. Hallazgos

Los hallazgos van agrupados por defecto y por ronda: H-01 a H-09 son de la primera, H-10 a H-19 de la segunda, H-20 a
H-28 de la tercera y H-29 a H-33 de la cuarta. H-34 sale de la revisión de este documento, como el H-33 de la 003. La
gravedad es la que dejó la reproducción. Donde la regla de 07-verify
la sube, se dice («un requisito no se cumple» y «se incumple la constitución» son bloqueantes). Cada commit citado está
en `develop` (`git merge-base --is-ancestor` con `749ffe1`, en el develop local), y todos los de la 012 también en
`origin/develop`, que está en `c236817`. Los aceptados lo están por delegación de David y quedaron
pendientes de su revisión (sección 6), que dio el 2026-10-24.

**Criterio de alcance.** Los requisitos se juzgan en la variante de tienda (`unityProdRelease`): un defecto que solo se ve
en dev, en qa o en el flavor `mock` no cuenta como requisito sin cumplir. Por ese criterio, H-17 (la insignia de entorno,
solo en dev y qa; RNF-003 y RF-006) y H-33 (la superficie simulada, solo en `mock`; RNF-001) quedan en menor y no en
bloqueante, y por eso uno puede aceptarse y el otro quedar abierto sin impedir CONFORME. `spec.md` no escribe ese criterio:
lo aplica esta certificación por delegación de David, y cuenta con su aprobación del 2026-10-24 (sección 6).

| ID | Gravedad | Descripción | Estado |
|----|----------|-------------|--------|
| H-01 | bloqueante (verificador y reproducción: mayor) | (1.ª ronda, lente 1; RNF-003 y el escenario de RF-002; también 003 RF-002) En `SignRow.kt:83`, la línea de palabras de cada fila llevaba `maxLines = 1` y `TextOverflow.Ellipsis`. Al 130 % (14 sp pasan a 18,8 con la escala no lineal) se cortaba con «…», y con ella desaparecía el «+n»: 16 filas en el moto g84 (332 dp de texto) y 52 en el de 5,5" (292,7 dp), entre ellas «estudiante · estudiantes · alumno +2» en Familia. `FontScaleTest` solo medía «abuela · abuelas». Reproducido con FreeType sobre las 859 filas de `catalog.json`. RNF-003 no se cumplía, y 07-verify cuenta un requisito sin cumplir como bloqueante, como en H-15. | corregido (`b78048c`): la línea sigue en otra y la fila crece desde su mínimo de 48 dp. Prueba: `FontScaleTest` › al130LasPalabrasDeCadaFilaDeFamiliaYLaDeComputadoraEnColegioSeLeenEnteras, que fallaría con el código anterior (lente 1 de la 2.ª ronda). Pasa en el moto g84, en `maki_x86_64_api36` y en `maki_x86_64_55in` |
| H-02 | mayor | (1.ª ronda: la lente 1 lo dio menor y la reproducción lo subió a mayor; la lente 2 lo dio menor y su reproducción lo dejó en menor. Casos límite de nombre largo y de 200 %) En `MakiCategoryTile.kt:91`, el nombre llevaba `maxLines = 2` y «…». Al 200 % (16 sp pasan a 28): en el moto g84, «Preguntas y pronombres» necesitaba tres líneas en media tarjeta (margen de 1,9 dp); en el de 5,5", «Profesiones» y «Naturaleza» se partían a media palabra. Las pruebas del 200 % no miraban la cuadrícula. | corregido (`b78048c`), con A-11 decidida por delegación de David y con su aprobación del 2026-10-24. El nombre reserva dos líneas y nunca se recorta, y la cuadrícula pasa a una columna si algún nombre no cabe en media cuadrícula sin partir una palabra (`rememberCategoryNamesFit` y `categoryColumns`). Pruebas: `CategoryGridTest` (3, JVM; contra un esbozo con dos columnas fijas falló 2 de 3); `FontScaleTest` › al200LosNombresLargos… (que puede fallar desde `cbef164`, H-10) y al130LaCuadricula…, en verde en los tres dispositivos |
| H-03 | menor | (1.ª ronda, lentes 1, 2 y 3; RF-004, RNF-001 y el cambio de la T53) Durante el fundido de 700 ms, los tres `Popup` del traductor solo se ocultaban con `graphicsLayer` y alfa 0. Seguían compuestos y, como ventanas no enfocables sin `FLAG_NOT_TOUCHABLE`, recibían los toques: tocar donde estaba el lápiz abría la hoja del traductor que se iba, en vez de abrir la categoría. La parte de TalkBack (lente 3) se refutó, porque Compose oculta a la accesibilidad los nodos con alfa 0. | corregido (`608909d`): con `overlaysVisible` falso, cada `Popup` conserva su ventana, pero vacía y de 0×0. Prueba: `MainActivityMockTest` › losFlotantesDelTraductorSeOcultanMientrasCambiaLaSeccionAlSalirYAlVolver (a mitad del fundido el lápiz no está en el árbol, en los dos sentidos, y sí al final), que fallaría con el alfa 0. En verde en los dos dispositivos. Dónde queda el lápiz al volver no lo mira ninguna prueba (§6) |
| H-04 | menor | (1.ª ronda, lentes 1 y 3; RF-011 y el plan, §4 y §9) En `ThemeIdentityTest.kt:165`, la prueba del catálogo en oscuro forzaba `ThemePreference.Dark`, en lugar de usar la preferencia «Sistema» con `setApplicationNightMode(MODE_NIGHT_YES)`. | corregido (`9d8828d`). `ThemeIdentityTest` › enOscuroElFondoEsVerdeAzulado… pasa en el moto g84 (API 35) y en `maki_x86_64_api36` |
| H-05 | menor | (1.ª ronda, lente 1; escenarios de RF-004 y RF-005) Dos partes del «Entonces» no tenían aserción: que, tras pulsar Catálogo, este muestre su nombre y el traductor quede solo con su icono (RF-004), y que «Reproducir» lleve el texto en tinta (RF-005). La reproducción confirmó la de RF-004. En RF-005 encontró una cobertura indirecta: `MakiComponentsTest` › deshabilitadoConservaElTonoYBajaLaOpacidad usa el mismo color de contenido. | corregido. RF-004 en `9d8828d`: `MainActivityMockTest` › laPildoraEstaYLaSeccionCambiaAlPulsarla comprueba `assertTextEquals("Catálogo")` y, en el ítem inactivo, que no tiene texto y sí la descripción «Traductor». RF-005 como H-11 (`cbef164` y `f2500ff`) |
| H-06 | mayor (lentes 2 y 3); menor al reproducirlo | (1.ª ronda; plan D-12, fila RF-012/RF-013 y §9) La única ejecución guardada de `StageErrorPopupTest` › laTarjetaQueApareceConElTecladoDeLaHojaAbierto… en `maki_x86_64_api36` (`cert/suite-avd36-stageerror.xml`, `06:33:30Z`) fallaba en la línea 141 con «la tarjeta, centrada a lo alto expected:<1089.0> but was:<936.5>». En el moto g84 el caso se omite por supuesto. | descartado. La reproducción mostró que ese XML es de una ejecución de mutación deliberada (`mutation_serial.sh stage-clamp-y`), que volvía a poner la cota de la altura de antes de `daa4644`: el dex de esa ejecución tiene dos `coerceIn` y el de HEAD, uno. El fallo demuestra, pues, que la prueba detecta la regresión. Con el código de HEAD pasa en el AVD sin omitirse: 2 de 2 tras los arreglos de la 1.ª ronda, y en la repetición final sobre `a7add0f` (§2); `CenteredInAnchorTest` pasa 2 de 2. Queda anotado que el nombre de `cert/suite-avd36-stageerror.xml` engaña. La otra prueba de la clase, la de «Reintentar», es la observación abierta del emulador (§2 y §6) |
| H-07 | menor | (1.ª ronda, lente 3; calidad de las pruebas) El `@After` de `StageErrorPopupTest` restauraba el `font_scale` del sistema al final y sin `finally`. Si `scenario.close()` lanzaba, el dispositivo se quedaba con la letra al 200 % y la ejecución siguiente leía 2,0 como valor previo. La relación con la suite degradada del AVD se refutó. | corregido (`9d8828d`): `close()` va en un `try`, y el motor y el `font_scale` se restauran en el `finally`. Lo revisó la lente 1 de la 2.ª ronda. `StageErrorPopupTest` pasa. No consta la lectura `adb shell settings get system font_scale` que pide el «Hecho cuando» de la T58 (§6) |
| H-08 | menor | (1.ª ronda, lente 3; RF-002) En `FontScaleTest` › al130LaGlosa…, `expected` y `ratio` salen de la misma conversión, así que coincidirían por construcción. | descartado. Solo coinciden si, al 130 %, el estilo pide los mismos `sp` y el texto se maquetó con `fontScale` 1,3, que es justo lo que pide RF-002. La prueba falla si un componente sustituye `LocalDensity` o compensa los `sp`. Queda una nota de redacción: «miden» lee el tamaño maquetado, no los contornos de los glifos |
| H-09 | bloqueante (lentes 2 y 3: menor; reproducción: mayor) | (1.ª ronda: las lentes 2 y 3 lo dieron menor y la reproducción lo subió a mayor; P8) `core/signavatar/src/main/res/raw/signavatar_keep.xml` (`407934f`) conserva con `tools:keep` recursos de `unityLibrary` para el reductor de recursos. P8 1.1.0 enumeraba las reglas admitidas («ninguna otra sin enmienda») y esta no estaba. La escribe este repositorio, no el módulo Unity. `audit_security.py` solo mira los archivos `.pro` y no la ve. Se incumplía P8, y para 07-verify todo incumplimiento de la constitución es bloqueante, como en H-18. | corregido con la enmienda 1.1.1 de la constitución (`d9ba103`), que admite solo esa regla; el archivo cita la 1.1.1. La enmienda se aprobó por delegación de David y cuenta con su aprobación del 2026-10-24: si la rechaza, el hallazgo se reabre, hay que quitar la regla y la versión de tienda vuelve a cerrarse al crear el reproductor. La lente 1 de la 2.ª ronda comprobó que el archivo cubre exactamente los recursos de `unityLibrary`. Las filas de P3 del plan dicen desde `c662cd8` que ese es el único cambio en `:core:signavatar`. Sigue abierta una nota menor: `audit_security.py` no revisa los `tools:keep` |
| H-10 | menor | (2.ª ronda, lente 1; A-11, RF-007 y el caso límite del 200 %) En `FontScaleTest.kt:355`, al200LosNombresLargos… comprobaba «la cuadrícula va en una columna» comparando los bordes izquierdos de grammar, nature y professions. Sus índices en el orden oficial son 3, 11 y 15: con dos columnas, las tres caen en la de la derecha, así que la aserción nunca fallaba. El paso a una columna solo quedaba probado de forma indirecta; en el moto g84, con un margen de 1 dp. | corregido (`cbef164`): Alfabeto (índice 0, que con dos columnas va en la izquierda) es el borde de referencia y cada tarjeta debe medir más de media cuadrícula. «Con dos columnas falla» (lente 1 de la 3.ª ronda). En verde en los tres dispositivos |
| H-11 | menor | (2.ª ronda, lente 1; escenario de RF-005; es la mitad RF-005 de H-05) En `CatalogScreenTest.kt:411`, la prueba del detalle comprobaba el relleno naranja de «Reproducir», pero no que su texto fuera en tinta (`onAccent`); ninguna prueba lo miraba con el botón habilitado. El código era correcto: `MakiButton.kt:98`, con `onAccent` igual a la tinta en los dos temas. | corregido (`cbef164`): la prueba captura el nodo del texto de «Reproducir» y exige píxeles cerca de `onAccent`. `f2500ff` compone el detalle fuera de las barras del sistema, porque en `maki_x86_64_55in` la barra de navegación aclaraba los botones y la prueba fallaba allí. `CatalogScreenTest` 21 de 21 en los tres dispositivos |
| H-12 | menor | (2.ª ronda, lente 1; RNF-003, A-11 y el plan, §9) Los arreglos de `b78048c` parten de lo que fallaba en el teléfono de 5,5", pero después no había ninguna ejecución de `FontScaleTest` en `maki_x86_64_55in` (392 dp). La T55 y la T56 estaban marcadas, aunque su «Hecho cuando» pide `FontScaleTest` en ese AVD. | corregido: `FontScaleTest` 17 de 17 en `maki_x86_64_55in` (09:45 y en la batería final), con `CatalogScreenTest` 21 de 21 y `DockKeyboardTest` 6 de 6. La T55 y la T56 se desmarcaron hasta la T64 y se volvieron a marcar con esas ejecuciones |
| H-13 | menor (lente 1) y mayor (lente 2); menor al reproducirlo | (2.ª ronda; constitución §6 y P10) La enmienda 1.1.1 y A-11, en las que se apoyan H-09 y H-02, constan como hechas «por delegación de David, pendiente de su revisión» (aprobadas por él el 2026-10-24). Para los verificadores no tienen la aprobación explícita que pide §6, y `spec.md` conserva «Aprobado». | descartado en las dos reproducciones. El 2026-10-22, David delegó por escrito la aprobación de lo pendiente hasta la 006 («si falta algo apruebalos con la mejor opcion») y pidió anotar cada decisión delegada para revisarla después; «pendiente de su revisión» es esa anotación. La nota de trazabilidad (la cita solo estaba en la memoria del agente) queda resuelta en el repositorio: la fila H-13 de §11 del plan (`4a9a1d0`) recoge la delegación, y cada decisión delegada lo dice en su propio documento |
| H-14 | menor | (2.ª ronda, lente 1; P10 y la trazabilidad del plan, §4) (a) En `plan.md:164`, `CategoryGridTest` (JVM, A-11) se insertó en mitad de la lista, así que la fila RF-007 le atribuía tres pruebas instrumentadas de `CatalogScreenTest`. (b) El texto de RF-007 y el caso límite del 200 % se reescribieron en `96201e6`, un commit solo de documentación, tres horas y media después del código de `b78048c`, en el que solo entró la fila A-11. | (a) corregido (`c662cd8`), comprobado en la 3.ª ronda. (b) aceptado por delegación de David, con su aprobación del 2026-10-24, como historia: `96201e6` ya está publicado en `origin/develop`, desde él la spec y el código coinciden y los arreglos posteriores llevan la spec y el plan en el mismo commit que su código. Como incumple P10, la aceptación por delegación no basta para CONFORME: va con H-34 a la decisión de David sobre el historial |
| H-15 | bloqueante (verificador y reproducción: mayor) | (2.ª ronda, lente 2; RNF-003, caso límite del 200 % y cabecera de la lista restilada en la 012) En `SignList.kt:89`, el nombre y el recuento de `ListTitle` eran dos `Text` sin peso dentro de una `Row`. Si el nombre necesitaba dos líneas, ocupaba todo el ancho y el recuento se medía con 0 dp: sus cifras se pintaban apiladas y el botón «Reproducir todo» las tapaba. Medido con HarfBuzz: al 100 %, «Preguntas y pronombres» (262,8 dp) no cabe en el hueco de 249,6 dp del moto g84 ni en el de 210,2 dp del de 5,5", así que «42» no se veía; al 130 % fallaban dos cabeceras en el moto g84 y tres en el de 5,5"; al 200 %, 17 y 19 de las 20. RNF-003 no se cumplía, y 07-verify cuenta un requisito sin cumplir como bloqueante. | corregido (`3a5ef0f`), con A-12 decidida por delegación de David y con su aprobación del 2026-10-24. Nombre y recuento van en un solo texto, como el boceto `Familia.dc.html`, y «Reproducir todo» va al lado mientras cabe la palabra más larga del título; si no, debajo (`ListHeader`, `listHeaderSlots`). Pruebas: `ListHeaderTest` (5, JVM; contra la `Row` de antes fallaban cuatro); `FontScaleTest` › al100…, al130… y al200LaCabeceraDePreguntasYPronombres…; `CatalogScreenTest` › conUnNombreLargoElRecuentoSeVeEnteroAl100ConReproducirTodoAlLadoYAl200ConElDebajo. En verde en los tres dispositivos; con Lucía se ve en las capturas de la 003 (T50) |
| H-16 | menor | (2.ª ronda, lente 2; RF-009, caso no especificado) `PhraseSegments.kt:126`: al tocar una palabra, el motor emite `Started` con la frase entera y después el tramo de esa palabra. Las palabras con seña posteriores quedaban con borde («aún no han sonado»), aunque en esa reproducción no iban a sonar, y entre `Started` y el primer tramo todas quedaban pendientes. La spec no decía qué debía verse. | corregido (`7d9c64a`), con A-13 (y 002 A-21) decidida por delegación de David y con su aprobación del 2026-10-24: mientras se repite sola la palabra tocada, las demás conservan el aspecto de la frase terminada. RF-009 gana un escenario. Pruebas en la fila «RF-009, repetir una palabra tocada» (seis fallaban antes del arreglo). Los huecos de prueba que dejó los cierra H-20 |
| H-17 | menor | (2.ª ronda, lente 2; RNF-003 y RF-006 en las variantes dev y qa) En `MainScaffold.kt:109`, la insignia de entorno va en un `Popup` arriba a la derecha y cae sobre la mitad derecha de la píldora de búsqueda. En `evidencia/letra130-55in-catalogo.png` tapa «ña» de «Buscar una seña», aunque `evidencia.md:35` dice «Sin recortes». Tapa también la parte de arriba del botón de limpiar, cuyo toque recibe la insignia (al 130 %, también su centro). En `modo-avion-catalogo.png` (moto g84, letra al 100 %) la insignia cae también sobre la mitad derecha de la píldora, pero no tapa el texto de ayuda. Producción no muestra la insignia. | aceptado por delegación de David, con su aprobación del 2026-10-24. Queda en menor por el criterio de alcance (arriba): solo se ve en dev y qa. La insignia solo existe en dev y qa (001 RF-011). Se probó a hacer intocable su ventana y se descartó: la quitaba de TalkBack, en el que se apoya la 001, y rompería la pulsación larga sobre ella con la que la 011 abre la consola (011 RF-001 y A-01). El código no cambia. La decisión y su motivo constan en la fila H-17 de §11 del plan (`4a9a1d0`, H-21) |
| H-18 | bloqueante (verificador y reproducción: menor) | (2.ª ronda, lente 2; P5) En `AvatarHeader.kt:276`, el botón de la cara de la franja compacta recortaba su efecto de pulsación con `CircleShape`, una forma escrita fuera de `MakiTheme`; según `docs/diseno.md`, los círculos usan `extendedShapes.pill`. Ni `check_design_tokens.py` ni `MakiTokensTest` lo detectaban. Venía de la 003 (`8f4b85b`, T35) y no se notaba en pantalla. Para 07-verify, todo incumplimiento de la constitución es bloqueante, «por pequeño que parezca». | corregido (`b629b80`): el recorte usa `MakiTheme.extendedShapes.pill`. `b1195cc` hace que `check_design_tokens.py` informe de las formas de Compose escritas a mano fuera de `core/designsystem/`, con tres pruebas en `tools/tests/test_checks.py`; con el `AvatarHeader.kt` de antes termina con 1 y lo nombra |
| H-19 | menor | (2.ª ronda, lente 2; calidad de las pruebas) En `FontScaleTest.kt:108`, conFontScale2NingunTextoDeLaPantallaPrincipalQuedaRecortado solo comprobaba que la píldora, sus ítems, la etiqueta del motor y los flotantes se mostraban, y que el ítem activo decía «Traductor». No miraba ningún `TextLayoutResult`, así que un texto recortado no la haría fallar. | corregido (`cbef164`): comprueba que «Traductor» se maqueta al 200 % y que cada texto de la ventana principal y de los flotantes cabe en su nodo (`fits()`). En los dispositivos, el «En reposo» centrado de la superficie simulada la hizo fallar sin estar recortado; `3c45038` compara el ancho de cada línea con el del nodo, con un píxel de margen, y sigue fallando con cualquier texto más ancho que su nodo. 17 de 17 en los tres dispositivos |
| H-20 | menor | (3.ª ronda, lente 1, L1-1; A-13 y RF-009; calidad de las pruebas) Dos reglas de A-13 no las demostraba ninguna prueba. (1) La palabra tocada que el motor rechaza se descarta con el término `!failed` de `WordReplays.after` (`TranslateViewModel.kt:341`), pero las dos pruebas del rechazo lo envían cuando la fase ya trae un tramo, y entonces la palabra tocada nunca se confirmaría aunque `!failed` no estuviera: con `!failed.and(false)` pasan las 85 pruebas del módulo. (2) El filtro de `PhraseSegments.kt:97` (el tramo de referencia solo cuenta dentro de la palabra repetida) solo se probaba con un tramo de seña, con el que no cambia nada: con `replayed == null \|\| span.start >= 0` las 86 siguen en verde. El filtro hace falta con Unity. | corregido (`2b27be0`): `TranslateViewModelTest` › si el motor rechaza la palabra tocada en pausa antes del primer tramo al reanudar no la marca, y `PhraseSegmentsTest` › al repetir una deletreada una letra de otra deletreada que quedó de referencia no se resalta. Cada una falla con su mutación y pasa con el código (comprobado de nuevo en la 4.ª ronda) |
| H-21 | menor | (3.ª ronda, lente 1, L1-2; RNF-003, RF-006 y P10) Que H-17 quedaba aceptado sin corregir, y por qué, no constaba en ningún sitio con commit: ni en `spec.md` ni en `plan.md` ni en ningún mensaje de commit. La tabla de la segunda ronda del plan no recogía H-13, H-14 ni H-17. | corregido (`4a9a1d0`): la tabla «Segunda ronda de la certificación» de §11 tiene filas para H-13, H-14 y H-17, con la aceptación de H-17 y su motivo |
| H-22 | menor | (3.ª ronda, lente 1, L1-3; P10, según la regla de la ronda) La nota del §3 del plan sobre la forma `pill` del botón de la cara de `AvatarHeader` entró en `b1195cc`, el commit de `check_design_tokens.py`, y no en `b629b80`, el de su código. La letra de P10 se cumple (spec.md no cambió), pero no la regla de la ronda: cada cambio del plan con su código. | aceptado por delegación de David, con su aprobación del 2026-10-24, como historia: los dos commits son de la misma tarea (T62), consecutivos y ya en `develop`, y la trazabilidad de la T62 no se pierde |
| H-23 | menor | (3.ª ronda, lente 1, L1-4; P5 y plan §10) La regla de formas de `check_design_tokens.py` no veía una forma importada con alias (`import …CircleShape as Round` y después `Modifier.clip(Round)`) ni un `object : Shape` propio, y contaba como hallazgo un comentario que nombraba `CircleShape`. Ningún código del repositorio usaba esas vías. | corregido en parte (`971f488`): los comentarios no cuentan y el import con alias de una forma se informa en su línea, con tres pruebas nuevas en `tools/tests/test_checks.py` (fallaban con el script anterior). El `object : Shape` propio queda fuera del script, que solo lee el texto, y lo vigila la revisión: aceptado por delegación de David, con su aprobación del 2026-10-24. Hoy no hay ninguno fuera de `core/designsystem/` |
| H-24 | bloqueante (verificador y reproducción: mayor) | (3.ª ronda, lente 2, L2-1; RNF-001, RF-010 y D-01) Mientras el motor carga, `StageScreen` centra `MakiLoadingIndicator` sin tarjeta sobre el escenario, con «Preparando el avatar…» en `onSurfaceVariant` (texto normal). En la cabecera expandida del catálogo esa etiqueta cae sobre la forma de la escena `Panel`, y en claro no llegaba a 4,5 a 1: Lilac 4,08, Coral 4,19, Rose 4,25 y Neutral 4,43 (la cuadrícula y la búsqueda, la vista por defecto). `MakiThemeContrastTest` no tenía ningún par sobre el tono `scene`. Reproducido con la fórmula de la prueba y la geometría de `PanelPath`, sin dispositivo; la reproducción lo dice: «it is a requirement not met». RNF-001 no se cumplía, y 07-verify cuenta un requisito sin cumplir como bloqueante, como en H-15. | corregido (`e5a0230`): la etiqueta va en la tinta (`onSurface`, por la propiedad interna `loadingLabel`), al menos 10,5 a 1 en claro y 7,4 a 1 en oscuro; el anillo sigue en `primary`. Prueba: `MakiThemeContrastTest` › la etiqueta del indicador de carga contrasta 4,5 a 1 sobre la escena de cada familia en claro y en oscuro, que con `onSurfaceVariant` falla exactamente con esas cuatro familias (4.ª ronda). D-01 revisada, por delegación de David y con su aprobación del 2026-10-24 |
| H-25 | menor | (3.ª ronda, lente 2, L2-2; RF-003, RF-006, caso límite del 200 % y D-03) El campo de búsqueda, de una línea, dejaba de ser una píldora con la letra grande: `extendedShapes.field` tiene un radio fijo de 28 dp, que es la mitad del alto solo con 56 dp, y el campo mide unos 60 dp al 130 % (medido en las capturas de la T51), unos 68 dp al 200 % en el teléfono y 80 dp con la escala lineal de las pruebas. | corregido (`3634955`), por delegación de David y con su aprobación del 2026-10-24: se corrigió en lugar de aceptarse, porque RF-003 y RF-006 piden la búsqueda como píldora. `extendedShapes.fieldFor(maxLines)` da la píldora con una línea y `field` con varias, para la forma y la sombra de `MakiTextField`. Pruebas: `MakiTokensTest` › un campo de una línea es píldora con cualquier alto y uno de varias conserva el radio grande (con `field` en todos fallaba, 28 en lugar de 40); `MakiComponentsTest` › conLaLetraAl200ElCampoDeUnaLineaSigueSiendoUnaPildora, 25 de 25 en los dos dispositivos |
| H-26 | menor | (3.ª ronda, lente 2, L2-3; RF-005, A-10 y P10) El plan (D-04) quitaba el halo naranja a dos botones principales, «Traducir» de la hoja de escritura (`TranslateInput.kt:85`) y «Reintentar» de la tarjeta de error (`StageScreen.kt:119`), sin una aclaración en la spec, que solo dejaba sin sombra la escena, las tarjetas de categoría y la tarjeta «Acerca de». | corregido (`38a87cd`): A-14, decidida por delegación de David y con su aprobación del 2026-10-24, recoge las dos excepciones y su motivo (su contenedor recortaría el halo); RF-005 la cita, igual que D-04, la fila RF-005 del plan y `docs/diseno.md`. El código no cambia |
| H-27 | menor | (3.ª ronda, lente 2, L2-4; RF-013 y P5; el verificador lo dio como «verosímil», sin TalkBack) `AboutCard` fusiona sus descendientes con la descripción «Acerca de», y TalkBack leería solo esa descripción, sin el nombre, la versión ni el aviso de validación. La prueba mira el nodo fusionado, no lo que lee TalkBack. | descartado. La reproducción lo refutó sobre las fuentes de Compose UI 1.10.4: un nodo que fusiona sus descendientes y tiene hijos no pone su descripción en el `AccessibilityNodeInfo`, sino en un hijo virtual delante de los demás, así que TalkBack lee «Acerca de», el nombre y la versión, y el aviso, como dice el KDoc. Lo mismo concluyó la lente 2 de la 2.ª ronda. Queda la nota de que la prueba no puede distinguir lo que se lee; escucharlo es parte de la comprobación pendiente con TalkBack (§6) |
| H-28 | menor | (3.ª ronda, lente 2, L2-5; RF-005; calidad de las pruebas) «Deshabilitado conserva el tono y baja la opacidad» solo cubría `MakiButton` en Primary: una regresión en el deshabilitado del secundario, el de contorno o el de texto no haría fallar ninguna prueba. El código era correcto. | corregido (`684d59c`): `MakiComponentsTest` › deshabilitadosElSecundarioElDeContornoYElDeTextoConservanSuTonoYBajanLaOpacidad (el relleno, el texto buscado lejos del borde y el borde del de contorno). Su comprobación del texto no podía fallar si faltaba la atenuación: es H-30 |
| H-29 | menor | (4.ª ronda, n.º 1; P10 y trazabilidad) Las filas L2-1, L1-1, L1-4, L2-2, L2-3 y L2-5 de la tabla «Tercera ronda de la certificación» del plan citaban los commits originales de unos worktrees, que ninguna rama alcanza: a `develop` llegaron como copias con otros hashes. En otro clon, la tabla apuntaría a commits que no existen. | corregido (`998ef9d`): las filas citan `e5a0230`, `2b27be0`, `971f488`, `3634955`, `38a87cd` y `684d59c`, y cada hash de commit que citan la spec, el plan y las tareas de la 012 y de la 003 es antecesor de HEAD, con su asunto entre «». Las tareas de la fase 13 nombran sus commits por el asunto |
| H-30 | menor | (4.ª ronda, n.º 2; RF-005; calidad del arreglo de H-28) La comprobación del texto, `countNearIn(LABEL_AREA, label) > 0`, detecta un cambio de tono, pero no que falte la atenuación: con el texto sin atenuar, el antialias de los bordes de las letras pasa por el color compuesto a 0,38 y siempre deja píxeles dentro de la tolerancia. En el estilo Text, si el texto deshabilitado dejara de atenuarse, no fallaría ninguna prueba. Reproducido por simulación (PIL y supermuestreo 8×, densidades de 2 a 3): sin atenuar quedan de 15 a 133 píxeles «cercanos». | corregido (`d3e857c`): las dos pruebas de deshabilitado (también la de Primary) exigen además que ningún píxel del interior del botón quede en el tono pleno del texto (`fullToneLabelPixels`, con su KDoc). En la simulación, con la mutación `disabledContentColor = content` quedan de 388 a 1548 píxeles en el tono pleno, y con el código, ninguno. `MakiComponentsTest` 25 de 25 en los dos dispositivos sobre `a7add0f`; la mutación no se ha ejecutado en un dispositivo |
| H-31 | menor | (4.ª ronda, n.º 3; RNF-001, RF-010 y la regla 8 de `docs/diseno.md`; solo el flavor mock) La superficie simulada (`SimulatedAvatarSurface.kt:96`) pinta su texto de estado («En reposo», «Signando», «Preparando el avatar…») en `onSurfaceVariant`, sin tarjeta, abajo y en el centro del escenario; en la cabecera expandida del catálogo caería sobre la forma de la escena, con 4,08 a 4,43 en claro. | descartado. La reproducción lo refutó: la superficie pinta su propia silueta entre la escena y el texto. Con el encuadre de torso de la cabecera expandida, el texto cae dentro del torso, relleno de `primaryContainer` #D7F3EF en reposo (4,95 a 1 en claro, 5,55 en oscuro). Lo confirman los píxeles de `evidencia/fuente-moto-catalogo.png` y `letra130-moto-catalogo.png` |
| H-32 | menor | (4.ª ronda, n.º 4; cifras de los documentos) A-07 decía que el turquesa vivo #17B3A3 con blanco da «2,4 a 1» y la tinta sobre el naranja #F2894A, «7 a 1»; con la fórmula de `MakiThemeContrastTest` dan 2,62 y 6,04. La nota de D-01 de la 3.ª ronda daba como cotas «al menos 3,9 a 1» y «5,1 a 1» para el anillo, cuando los mínimos son 3,875 (Lilac) y 5,057 (Neutral oscuro). Ningún umbral deja de cumplirse. | corregido (`24b1ffc`): A-07 da 2,6 a 1 y 6 a 1, con la nota de la corrección (la decisión de David no cambia); la nota de D-01 redondea hacia abajo sus cotas (anillo, al menos 3,8 y 5 a 1; etiqueta en tinta, al menos 10,5 y 7,4 a 1). Ningún umbral ni el código cambian |
| H-33 | menor | (4.ª ronda, anotado por la reproducción de H-31; RNF-001; solo el flavor mock) Mientras el motor simulado signa o está en pausa, la silueta rellena el torso de `primary` o `secondary` (#0A766C en claro, #7FD8CC en oscuro), y el texto de la superficie simulada queda encima: el estado en `onSurfaceVariant` da 1,05 a 1 en claro y 1,08 en oscuro, y la glosa en `onSurface`, 2,73 y 1,47. Deducido del código, sin medirlo en pantalla. La superficie simulada es de la 001 (T26) y solo existe en el flavor `mock`, que no llega a la tienda. | pendiente, menor: no se ha corregido ni aceptado. No impide el veredicto, porque ninguna variante de tienda lo muestra (criterio de alcance, arriba); queda para David (§6) |
| H-34 | bloqueante | (revisión de este documento, como el H-33 de la 003; P10) **`develop` recibe los cambios sin PR.** P10 dice: «`main` y `develop` solo reciben cambios por PR». La integración es por push directo: 314 commits en `develop` hasta `749ffe1` (`git rev-list --count 749ffe1`) y ninguna fusión (`git rev-list --merges --count 749ffe1` → 0). `origin/develop` está en `c236817`, adonde llegó a las 20:09 por push directo con los 24 commits de `09abb1e..c236817`. Solo `ceefa02` y `749ffe1`, del H-34 de la 003, están únicamente en el `develop` local (`git rev-list --count origin/develop..749ffe1` → 2). Es la práctica de todo el historial, no solo de la 012: afecta igual a la 003, que la recoge como el H-33 de su certificación, y la 001 y la 002 se certificaron con ella sin que se señalara. H-14 b también incumple P10 | **abierto.** Según `07-verify.md`, un principio incumplido es un hallazgo bloqueante, y un bloqueante impide CONFORME y no se acepta. Es lo único que falta para CONFORME. Falta la decisión de David entre dos salidas: (a), la recomendada, integrar en `develop` por un PR los 2 commits locales de `origin/develop..749ffe1` y el que versiona estas certificaciones, y decidir sobre el historial (los commits que ya llegaron sin PR, entre ellos los 24 de `09abb1e..c236817`, y H-14 b); en cuanto David esté de acuerdo, el agente principal puede publicar una rama y abrir el PR. (b) Enmendar P10 para que se ajuste al flujo de trabajo de una sola persona |

## 6. Desviaciones y lo pendiente de David

**H-34 (bloqueante, P10), lo único que impide CONFORME**

- Es la práctica de integrar en `develop` por push directo, sin PR, que P10 no admite. Viene de todo el historial (314
  commits hasta `749ffe1`, ninguna fusión), no solo de la 012: afecta igual a la 003 (el H-33 de su certificación), y
  la 001 y la 002 se certificaron con ella sin que se señalara. `origin/develop` recibió así, a las 20:09, los 24
  commits de `09abb1e..c236817`, y solo `ceefa02` y `749ffe1` (del H-34 de la 003) están únicamente en local.
- H-14 b (el texto de RF-007 y del caso límite del 200 % llegó después de su código) también incumple P10. Su
  aceptación por delegación no basta y va con H-34 a la decisión de David.
- David tiene dos salidas:
  - **(a), la recomendada:** que esos 2 commits y el que versiona estas certificaciones entren en `develop` por un PR
    y decidir sobre el historial (los commits que ya llegaron sin PR y H-14 b). En cuanto David esté de acuerdo, el
    agente principal puede publicar una rama y abrir el PR.
  - **(b):** enmendar P10 para que se ajuste al flujo de trabajo de una sola persona.

**Decisiones tomadas por delegación de David, con su aprobación del 2026-10-24**

El 2026-10-22 David delegó la aprobación de lo pendiente hasta la 006 («si falta algo apruebalos con la mejor opcion») y
pidió anotar cada decisión para revisarla después. Lo decidido así en la 012:

- **A-11, la cuadrícula a una columna con letra grande** (`b78048c`). El texto de RF-007 y del caso límite del 200 % se
  reescribió después, en `96201e6` (H-14 b). Cierra H-02. Lo pide la T56.
- **A-12, la cabecera de la lista con el recuento siempre entero** (`3a5ef0f`). Cierra H-15. Lo pide la T60.
- **A-13, la franja mientras se repite una palabra tocada**, con 002 A-21 (`7d9c64a`). Cierra H-16. Lo pide la T63.
- **A-14, «Traducir» de la hoja y «Reintentar» de la tarjeta de error sin halo** (`38a87cd`). Cierra H-26. Lo pide
  la T69.
- **Las cifras de A-07**, corregidas en `24b1ffc` (H-32). La decisión de David del 2026-10-20 no cambia.
- **Revisiones del plan:**
  - D-01: la etiqueta del indicador de carga en tinta y sus pares en `MakiThemeContrastTest` (`e5a0230`, H-24).
  - D-03: `fieldFor(maxLines)`, la búsqueda como píldora con cualquier alto (`3634955`). H-25 se corrigió en lugar de
    aceptarse.
  - D-04: la nota de A-14.
  - D-11: la palabra repetida (`7d9c64a`).
- **Enmienda 1.1.1 de la constitución** (`d9ba103`). P8 admite la regla `tools:keep` de los recursos de `unityLibrary`
  que el reproductor busca por su nombre. Cierra H-09. Lo pide la T59. Si David la rechaza, hay que quitar la regla, y
  P8 vuelve a incumplirse o la versión de tienda a cerrarse al crear el reproductor. La enmienda 1.1.2 (`6a00149`), del
  servicio de voz del sistema, es de la 006; aquí solo se cita porque es la versión vigente.
- **Cierre de la T53: RNF-004 con Lucía.**
  - El resalte se desliza en los 250 ms de `MakiMotion.medium`, y desde `2e6aef7` arranca antes del primer fotograma de
    la sección nueva.
  - Con el motor simulado llega a su sitio en 200 a 250 ms desde el toque.
  - Con Lucía tarda 250 a 333 ms en `unityDevRelease` y 417 a 433 ms en `unityDevDebug`, que es la variante que pedía
    el «Hecho cuando» de la T53. La causa: el primer fotograma del traductor (las ventanas de sus tres `Popup`) y el
    cambio de tamaño de la superficie de Unity tapan el deslizamiento.
  - La tarea se cerró con el deslizamiento de 250 ms como lectura de RNF-004. Queda propuesto a David conservar las
    ventanas de los `Popup` del traductor entre secciones (003 D-02), que ahorraría unos 50 ms. Desde `608909d`, esas
    ventanas se quedan durante el fundido, pero vacías.
- **El criterio de alcance de la sección 5:** los requisitos se juzgan en la variante de tienda, y por eso H-17 (dev y
  qa) y H-33 (`mock`) quedan en menor. `spec.md` no lo escribe.
- **Hallazgos menores aceptados:** H-14 b y H-22, como historia (H-14 b incumple P10, así que su aceptación no basta y
  va con H-34 a la decisión de David); H-17, la insignia de entorno sobre la búsqueda en dev y qa; la parte de H-23 que
  deja un `object : Shape` propio a la revisión. En `plan.md` §11, las filas H-14 y L1-3 (que es H-22) solo dicen «Aceptado como historia», sin la marca «por delegación de David, pendiente de su revisión» que llevan
  H-17 y L1-4. Falta añadírsela, en un commit aparte.
- **Tareas marcadas cuyo «Hecho cuando» pide algo a David:** T56 (A-11), T59 (la 1.1.1), T60 (A-12), T63 (A-13 y 002
  A-21), T69 (A-14) y T71 (H-17 y la parte aceptada de H-23). Se marcaron por la delegación. Además:
  - la T58 no tiene la lectura `adb shell settings get system font_scale` que pide después de `StageErrorPopupTest`;
  - la T74 pide que, con la mutación `disabledContentColor = content`, fallen las dos pruebas, y la mutación solo se
    simuló: se marcó sin ejecutarla en un dispositivo (H-30);
  - la T53 pide el resalte en 250 ms o menos con `unityDevDebug`, y se midieron 417 a 433 ms: se marcó con la lectura
    de RNF-004 decidida por delegación (arriba, «Cierre de la T53»);
  - las marcas de las fases 10 a 13 están en el árbol de trabajo, sin commit, junto a este archivo.

**Hallazgos menores abiertos**

- **H-33.** El texto de la superficie simulada sobre la silueta que suena no llega a 3 a 1. Solo ocurre en el flavor
  `mock`. Hay que corregirlo en una tarea o aceptarlo.
- **La nota de H-09.** `audit_security.py` no revisa los `tools:keep`.

**Comprobaciones a mano pendientes de David**

- **Escuchar con TalkBack (RNF-001):**
  - la píldora: que anuncie el nombre, el papel de pestaña y el estado de seleccionada, también tras cambiar de sección;
  - las tarjetas de categoría (nombre y recuento, sin la marca), las filas de seña, la cabecera de la lista («Preguntas
    y pronombres, 42 señas», A-12) y la franja del traductor;
  - la tarjeta «Acerca de» entera (H-27 se refutó leyendo las fuentes de Compose, no escuchándolo);
  - que los flotantes del traductor no se lean durante el fundido entre secciones.
- **El lápiz y los flotantes al volver al traductor.** Hay que comprobar en un dispositivo que vuelven a su sitio cuando
  su `Popup` pasa de 0×0 a su tamaño. Ninguna prueba mira su posición después del fundido.
- **El resalte con el motor real (T53).** Hay que decidir si basta el deslizamiento de 250 ms o si se conservan las
  ventanas de los `Popup` (003 D-02).
- **Lo que cambió después de las capturas de la T52, frente a los bocetos:** la cabecera de la lista (A-12; con Lucía
  solo está en las capturas de la 003, T50), el buscador con la letra grande (`fieldFor`) y la etiqueta de carga en
  tinta.

**Observación sobre el emulador**

- `StageErrorPopupTest` › reintentarEnElTraductorRespondeConElToqueInyectadoPorElSistemaYRegistraRequestStatus falla de
  vez en cuando solo en `maki_x86_64_api36`: en la suite degradada de la primera ronda (01:23,
  `ComposeTimeoutException` a los 5000 ms), a las 09:27, a las 09:56 y a las 17:51, dos minutos después de la caída del
  sistema del emulador de las 17:49. Nunca ha fallado en el moto g84.
  Sola pasó 24 de 24 (16 con el código actual y 8 con el de `96201e6`), y ni la prueba ni `feature/stage` cambian desde
  `96201e6`.
- Que se deba al emulador es una atribución por descarte, no una causa establecida. Si vuelve a fallar con el AVD
  asentado, conviene alargar su espera o registrar el toque inyectado.
- Los demás fallos del día en los AVD tienen causa conocida: caídas del sistema del emulador, la medida de tiempo tras
  un arranque en frío y el `./gradlew --stop` de un verificador (§2).

**Lo que no se ha comprobado**

- `DockKeyboardTest` en `Pixel_4_-_API_29_-_10` desde la T48.
- Que el estado «sin resultados» de la búsqueda quepa encima del teclado al 200 % en el teléfono de 5,5". La lente 2 de
  la 3.ª ronda lo estimó «justo».
- La mutación de H-30 en un dispositivo; solo se simuló.
- El arranque en modo avión (P9) sobre el código final. Se hizo sobre el de `d9ba103` (02:46), antes de los arreglos de
  la segunda a la cuarta ronda, y no se repitió sobre `a7add0f`, que no toca `core/remoteconfig`.
- Una versión de tienda arrancada después de la T53, en la que `unityDevRelease` arrancó con la regla de conservación
  de `407934f`; desde entonces la regla solo cambió su comentario (`d9ba103`).

**Desviaciones durante la implementación**

- **A-10 (2026-10-21).** Al comparar la app con los bocetos, David decidió tres cosas: las sombras de los bocetos, la
  esquina pequeña de pausar (inferior izquierda) y de encuadre (inferior derecha), y el lápiz de 68 dp.
  - `spec.md` (RF-003, RF-005 y RF-006) y el código cambiaron en el mismo commit (`fdb9475`), y el plan lo recoge en
    D-04.
  - Pausar y encuadre usan `iconHero` (tres esquinas medias de 16 y una pequeña de 8), no la protagonista de esquinas
    grandes.
  - `MakiElevation` pasó a `MakiShadows`, y la prueba de la T03 se llama ahora «MakiAlpha tiene su valor por defecto».
- **RF-001: la pausa en reposo.** El escenario pide el botón de pausa «turquesa pleno con el icono en blanco» en
  reposo. Pero sin frase, pausar, detener y repetir están deshabilitados, y `ThemeIdentityTest` los compara con su color
  mezclado con `alpha.disabled` (T50). La pausa sin atenuar solo se comprueba con frase (`TranslateScreenTest`).
- **RF-002: la escala no lineal.** Desde Android 14 la escala de la letra no es lineal, así que «un 30 % más grandes»
  se interpreta como lo que el sistema da a cada tamaño con 1,3: 14 sp crecen 1,34 veces y 16 sp, 1,26 (nota de la
  T49).
- **Datos de los escenarios.**
  - RF-005 se prueba con el detalle de «mucho», no de «mama».
  - RF-012, con «xilofono» sin tilde.
  - La cuadrícula de RF-007, con tres categorías en estado fijo; las 20 del motor se comprueban en
    `CategoryAppearanceTest` y `CatalogEngineStatesTest`.
  - El de RF-009 al repetir una palabra se prueba en el dispositivo con «David, buenos días» y tocando «David»
    (`TranslatorFlowTest`), porque «buenos» dura medio segundo; con «buenos», en estado fijo (`TranslateScreenTest`).
- **Cambios de cómo se dibuja el cambio de sección que no están en `spec.md`.** Los recogen el plan (§3) y
  `docs/diseno.md`, dentro de RF-004 y RNF-004:
  - La píldora marca la sección tocada en el acto y la navegación sale dos fotogramas después
    (`rememberDockSelection`, `2e6aef7`).
  - Los `Popup` del traductor se ocultan mientras cambia la sección (`2e6aef7`). Desde `608909d` quedan vacíos, sin
    toques ni TalkBack (H-03).
- **Defectos encontrados en la verificación manual y corregidos:**
  - El lápiz quedaba a media altura tras traducir desde la hoja. Lo corrige `daa4644`: `AnchoredPositionProvider` ya no
    acota la altura, y `DockKeyboardTest` lo comprueba.
  - `unityDevRelease` se cerraba al arrancar por la optimización de recursos. Lo corrige `407934f`, fuera de los
    archivos del plan (P8, H-09).
- **Diferencias con los bocetos que quedan** (T52, plan D-07):
  - La escena y la tarjeta de la franja del catálogo van de borde a borde y pegadas; en el boceto, a 16 dp del borde y
    a 8 entre ellas.
  - Con el motor listo, la franja no dice «Avatar listo».
  - La franja compacta que suena dice la seña y «n de m», sin anillo alrededor de la cara.
  - El detalle apila el título y el chip de categoría, sin el punto de color.
  - Los flotantes miden 48 dp (en el boceto, 54) y el icono del lápiz va en tinta (A-07).
- **Observaciones del motor sin resolver** (evidencia, T52):
  - Con una frase de tres filas de chips y el encuadre de cuerpo, Lucía queda con los pies fuera de la escena, porque
    `AvatarFraming.Frame` de Rimaq no cuenta los pies.
  - Una vez, el escenario de Unity quedó velado de gris, y no se volvió a reproducir.
- **`StageErrorPopupTest` en el moto g84.** La prueba de la tarjeta de error con el teclado se omite por supuesto en el
  moto g84, donde la tarjeta centrada cabe sobre el teclado. La cubren `CenteredInAnchorTest` (JVM) y el AVD, donde pasa
  sin omitirse.
- **Evidencia.**
  - RNF-002 se midió en `6c72022`, antes de retirar `material-icons-core` (`6321c55`).
  - En `evidencia/` hay capturas que `evidencia.md` no cita: las de la T05 (`splash-antes.png`, `splash-despues.png`,
    `icono-antes.png`, `icono-despues.png`), las vistas previas de la T06 a la T09 (`marcas-t06.png`, `marcas-t07.png`,
    `iconos-interfaz-t08.png`, `iconos-interfaz-t09.png`) y las del modo avión (`modo-avion-traductor.png`,
    `modo-avion-catalogo.png`, que además no tienen seguimiento en git).
  - Las capturas al 130 % de la T51 y las de la T52 son anteriores a los arreglos. La del 5,5" contradice su «Sin
    recortes» por la insignia de entorno (H-17).

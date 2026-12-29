# Certificación 003: Catálogo de señas

> **Nota (2026-10-22, después de esta certificación):** documento histórico. Ese mismo día David retiró la etapa de certificación del flujo SDD (`1f0e530`) y enmendó P10 (constitución 1.2.0: push directo a `develop` tras cada tarea o fase). La funcionalidad quedó cerrada al marcar todas sus tareas. Se conserva como registro de las cuatro rondas de verificación; su veredicto NO CONFORME se debía solo a la regla de PR de P10, que ya no existe, así que David la marcó CONFORME. Lo que sigue a esta nota (rondas, hallazgos y el P10 «bloqueante y abierto») se deja tal como quedó al terminar la cuarta ronda.

**Veredicto:** CONFORME
**Fecha:** 2026-10-22

<!-- Valores del veredicto: PENDIENTE, CONFORME o NO CONFORME. -->

> La verificación independiente se hizo en cuatro rondas, todas el 2026-10-22. En la primera, sobre `e329328`, los
> tres verificadores dieron NO CONFORME. En la segunda, sobre `d9ba103`, los dos dieron NO CONFORME. En la tercera,
> sobre `09abb1e`, los dos dieron CONFORME con hallazgos menores. En la cuarta, sobre el árbol de `55875a9`, el
> verificador dio CONFORME con hallazgos menores. Los hallazgos de la cuarta ronda están corregidos (en `8c1870d`, en
> `a7add0f` y en el mensaje con que `e2041ba` llegó a `develop`) o descartados por su reproducción. Después, seis
> subagentes revisaron por turno el arreglo de H-34, y cada uno encontró huecos que corrigió el commit
> siguiente. El último, sobre `ceefa02`, dio dos puntos por falsos o sin respaldo, que corrige `749ffe1` (HEAD), y
> solo mejoras opcionales, que no se aplicaron (sección 4).
>
> **Todo lo demás se cumple.** Cada RF y RNF tiene una prueba que pasa y comprueba su escenario, con las pruebas en
> verde en la JVM y en los tres dispositivos (moto g84, `maki_x86_64_api36` y `maki_x86_64_55in`); RNF-006 se comprobó
> a mano. Las tareas están marcadas, la suite y el lint pasan y `validate.py` termina sin errores. H-34, el mayor que
> salió de la revisión de este documento (`plan.md` no describía todo lo que la 003 construyó en `:core:signavatar` ni
> cómo se prueba), está corregido por `c464d96`, `771247d`, `4ee61fc`, `75e2778`, `731efa2`, `c236817`, `ceefa02` y
> `749ffe1`. Esos ocho commits solo cambian archivos de `specs/003-catalogo-de-senas/` y el texto del KDoc de
> `UnityBackBridge.kt`, sin código (secciones 4 y 5).
>
> **Lo único que falta es la decisión de David sobre P10** (H-33, bloqueante y abierto). Según la constitución,
> `main` y `develop` solo reciben cambios por PR. En la práctica de todo el proyecto, `develop` los recibe por push
> directo: 314 commits hasta `749ffe1` y ninguna fusión. H-20 (la especificación después del código) también incumple
> P10. Un principio incumplido es un hallazgo bloqueante, y un bloqueante no se puede aceptar. David puede elegir entre
> dos salidas:
>
> - **(a), la recomendada:** integrar en `develop` por un PR los 2 commits locales de `origin/develop..749ffe1`
>   (`ceefa02` y `749ffe1`), que aún no están en `origin/develop`, y el que versiona estas certificaciones, y decidir
>   sobre el historial: los commits que ya llegaron a `develop` sin PR (entre ellos los 24 de `09abb1e..c236817`, que
>   llegaron a `origin/develop` por push directo a las 20:09) y H-20. En cuanto David esté de acuerdo, el agente
>   principal puede publicar una rama y abrir el PR.
> - **(b):** enmendar P10 para que se ajuste al flujo de trabajo de una sola persona.
>
> La misma práctica afecta igual a la 012, que la recoge como el H-34 de su certificación. La 001 y la 002 se
> certificaron con ella sin que se señalara.
>
> El veredicto lo propone el agente; la funcionalidad la da por cerrada David. Queda además para él lo anotado en la
> sección 6, que no impide el veredicto:
>
> - **Lo decidido por su delegación**, «pendiente de su revisión» (aprobado por David el 2026-10-24): A-20 a A-34 en `spec.md`, las notas del plan
>   (D-04, D-05, D-08, D-09, D-12, las versiones 2 y 3 de la base, las filas de §8, la salvedad de P10 en §10 y la
>   novena versión, la de H-34) y la enmienda 1.1.1 de la constitución. Con ello, dos hallazgos mayores: H-05 (A-20) y
>   la parte de H-16 que no tiene arreglo en la app (`frente_cuerpo`, A-25).
> - **Hallazgos menores aceptados por delegación:** parte de H-27 y H-28 (A-32). H-20 (P10 en el historial) también
>   se aceptó por delegación. Como incumple P10, esa aceptación no basta y va con H-33 a la decisión de David.
> - **Comprobaciones a mano:** escuchar la app con TalkBack (RNF-005), la nota de la T53 de la 012 sobre el resalte de
>   la píldora con el motor real y dos sospechas de la primera ronda (lente 2) que nadie ha reproducido ni descartado
>   (sección 4).
> - **Observaciones abiertas:**
>   - «Atrás» con el motor real por debajo de API 33 (el minSdk es 26) no se ha comprobado nunca. El motor real solo
>     ha corrido en el moto g84 (Android 15), y `unityLibrary` solo trae `arm64-v8a` (sección 6).
>   - `StageErrorPopupTest` › reintentarEnElTraductor… falla de forma intermitente solo en `maki_x86_64_api36`. Falló
>     cuatro veces hoy y también el 2026-10-21, una de ellas ejecutada sola. Repetida en aislamiento con el AVD
>     asentado, pasa 16 de 16 con el código actual (y 8 de 8 con el de `96201e6`). Nunca ha fallado en el moto g84
>     (sección 2).

Lista de comprobación de `07-verify.md`:

- [x] Todas las tareas de `tasks.md` están marcadas (T01 a T65). Desde `771247d` todas las marcas tienen commit,
  también las de la T56 y de la T58 a la T65. El «Hecho cuando» de la T48 a la T51 y de la T60 a la T63 incluye
  «David revisa…»; esa revisión está pendiente y anotada en la sección 6. La T65 (H-34) está hecha y con commit: su
  «Hecho cuando», ampliado en cada commit del arreglo hasta `749ffe1`, cubre lo que pidieron las seis revisiones del
  arreglo, salvo las mejoras opcionales de la última, y se cumple.
- [x] La suite completa y el lint pasan (sección 2):
  - La suite JVM y el lint se ejecutaron sobre `a7add0f`. Los ocho commits del arreglo de H-34, de `c464d96` a
    `749ffe1` (HEAD), solo cambian archivos de `specs/003-catalogo-de-senas/` y el texto del KDoc de
    `UnityBackBridge.kt`. Tras `75e2778`, `c236817` y `ceefa02`, sus autores pasaron `./gradlew detekt`, con salida 0.
    Sobre `749ffe1` no consta, y sus líneas de comentario no pasan de los 120 caracteres de `MaxLineLength`.
  - Las instrumentadas se ejecutaron completas sobre el árbol de `55875a9`. Sobre `a7add0f` se repitieron
    `CatalogFlowTest`, `MakiDockTest`, `MakiShadowsTest`, `MakiComponentsTest` y `StageErrorPopupTest`.
  - Entre los dos commits, el código de producción solo cambia en 5 líneas de `CatalogViewModel`: el orden de
    `distinctUntilChanged` en el flujo del evento `catalog_searched` (A-34). Ninguna instrumentada lo comprueba.
  - Las clases que fallaron en el AVD se repitieron y pasaron.
- [x] Cada `RF` y `RNF` tiene al menos una prueba que pasa y comprueba su escenario. RNF-006 se comprueba a mano, con
  los pasos de la evidencia, y falta escuchar RNF-005 con TalkBack.
- [ ] Ningún principio de la constitución se incumple. **No se cumple: P10 está incumplido** (H-33, bloqueante y
  abierto). `develop` recibe los cambios por push directo, sin PR, y H-20 (la especificación después del código)
  también incumple P10 (sección 3). Es la única casilla que impide CONFORME.
- [x] No se construyó nada de «Fuera de alcance».
- [x] La verificación independiente se hizo y no deja hallazgos bloqueantes abiertos. Ningún verificador dio un
  bloqueante, tampoco las seis revisiones del arreglo de H-34. H-33, bloqueante y abierto, sale de la revisión de este
  documento (secciones 3 y 5).
- [x] Los hallazgos mayores están corregidos o aceptados. H-34 está corregido (`c464d96`, `771247d`, `4ee61fc`,
  `75e2778`, `731efa2`, `c236817`, `ceefa02` y `749ffe1`; secciones 4 y 5). H-01, H-02 y H-03 están corregidos, y
  H-15 descartado. H-05 y el resto de H-16 están aceptados por delegación de David y con su aprobación del 2026-10-24.
- [x] `spec.md` y `plan.md` describen lo que realmente se construyó. `spec.md` lo describe. `plan.md`, desde los ocho
  commits de H-34, describe todo lo que la 003 cambió en `:core:signavatar` (`UnityBackBridge`, `RefitOnResize`,
  `UnitySignAvatarGateway.refitFraming` y la firma de `UnityAvatarView`), `EngineBindings.kt` del flavor `unity` y lo
  que cambió en `docs/unity.md`. Lo hace en §2, el árbol de §3, las filas RF-014, RF-016 y «teclado de búsqueda» de §4,
  §9 y las filas P3 de §10 y de §11, y la cabecera y §11 recogen la revisión. Dice también qué no tiene prueba
  automática (`WindowUnityBackBridge` y `UnityAvatarView`), cómo se comprueba a mano con el motor real y que «Atrás»
  por debajo de API 33 no está comprobado. La sexta revisión del arreglo solo deja mejoras opcionales, sin aplicar
  (sección 4).
- [x] `validate.py --feature 003` termina sin errores.

## 1. Matriz de trazabilidad

**Fuentes:**

- Pruebas JVM (`./gradlew test`).
- Pruebas instrumentadas de `:core:database` y de `:app` con el motor simulado, en el Motorola moto g84 5G (Android
  15), en `maki_x86_64_api36` (Android 16) y en `maki_x86_64_55in` (5,5 pulgadas).
- El arranque en modo avión de P9 y el informe del compilador de Compose.
- Las comprobaciones con el motor real y con las bases antiguas de [evidencia.md](evidencia.md): fases 1, 5 y 6,
  «Segunda ronda de la certificación (T50)», «(T56)» y «Revisión de H-34». También la T53 de la 012
  ([../012-identidad-visual/evidencia.md](../012-identidad-visual/evidencia.md)).

**Cómo leer la tabla:**

- «pasa» se refiere a las ejecuciones finales de la sección 2:
  - Las pruebas JVM corrieron sobre `a7add0f`. Después, los ocho commits del arreglo de H-34 (de `c464d96` a
    `749ffe1`, HEAD) solo cambian archivos de `specs/003-catalogo-de-senas/` y el texto del KDoc de
    `UnityBackBridge.kt`.
  - Las instrumentadas corrieron sobre el árbol de `55875a9`. Sobre `a7add0f` solo se repitieron `CatalogFlowTest`,
    `MakiDockTest`, `MakiShadowsTest`, `MakiComponentsTest` y `StageErrorPopupTest`.
  - Entre los dos commits, el código de producción solo cambia en 5 líneas de `CatalogViewModel`: el orden de
    `distinctUntilChanged` en el flujo del evento `catalog_searched` (A-34). Ninguna instrumentada comprueba ese
    evento. Cambian también `CatalogViewModelTest`, `MakiComponentsTest` y la documentación.
- Cada prueba citada se abrió y se comparó con el «Entonces» de su escenario; las de las rondas 2 a 4, también. Lo que
  una prueba no afirma se dice en su fila.
- Los textos del catálogo `dbc15dc9` no llevan tildes (A-14): donde el escenario dice «mamá», las pruebas usan
  `mama`.
- Al final de la tabla hay una fila por cada aclaración añadida hoy (A-20 a A-34).

**Código revisado:**

- La funcionalidad: `e835865..e329328`, intercalada con la 012. En ese rango entran también dos commits de la 012 que
  tocan la 003: `407934f` (recursos de Unity en la versión de tienda, P8) y `2e6aef7` (resalte de la píldora y
  `Popup` del traductor en los cambios de sección, RF-016).
- Los arreglos de la primera ronda: `74667a2..d9ba103`, documentados en `96201e6`.
- Los de la segunda: `3a5ef0f..f4a293f`, con la documentación en cada commit.
- Los de la tercera: `e5a0230..55875a9`.
- Los de la cuarta: `998ef9d..a7add0f`.
- El arreglo de H-34: `c464d96`, `771247d`, `4ee61fc`, `75e2778`, `731efa2`, `c236817`, `ceefa02` y `749ffe1`. Cambian
  `plan.md` y `tasks.md`; `731efa2` y `c236817`, también la sección «Revisión de H-34» de `evidencia.md` y sus
  `evidencia/h34-*`; y `75e2778`, `c236817`, `ceefa02` y `749ffe1`, el texto del KDoc de `UnityBackBridge.kt`. Ninguno
  cambia código.

| Requisito | Escenario | Prueba automatizada | Resultado |
|-----------|-----------|---------------------|-----------|
| RF-001 | categorías sin red y sin motor | `RoomSignCatalogRepositoryTest` › unaBaseVaciaSeSiembraConElCatalogoEmpaquetadoYLista20CategoriasEnOrden (versión nula antes de sembrar; 20 categorías con orden 1 a 20; Alfabeto 29, Verbos 130; 859 señas); `SyncCatalogUseCaseTest` › siembra antes de mirar al motor; `ObserveCategoriesUseCaseTest` › lista las categorías en orden oficial (desde `ea52133`, sobre un repositorio de la prueba que no ordena); `CatalogViewModelTest` › sin versión muestra carga, no una lista vacía; `CatalogEngineStatesTest` › lasCategoriasSeVenConElMotorAunCargando (`FakeSignAvatarGateway` sin `ready`: «Alfabeto» con «29 señas», «Familia» con «22 señas»); `CatalogScreenTest` › alfabetoEsLilaConAaY29Senas, elRecuentoDice0Senas1SenaY22Senas; manual (P9): `mockDevDebug` arrancado en frío en modo avión en el moto g84 tras borrar los datos, «Avatar listo» a los 1913 ms y el catálogo con las señas empaquetadas ([traductor](../012-identidad-visual/evidencia/modo-avion-traductor.png), [catálogo](../012-identidad-visual/evidencia/modo-avion-catalogo.png): icono de modo avión, «Alfabeto 29 señas», «Números 10 señas», «Saludos 5 señas», «Preguntas y pronombres 42 señas») | pasa. La captura en modo avión es con el motor simulado ya listo; «el motor aún carga» lo afirma `CatalogEngineStatesTest` |
| RF-002 | abrir Familia | `RoomSignCatalogRepositoryTest` › familiaLista22SenasPorGlosa (22 señas, orden por `SearchNormalizer.sortKey`, palabras de `mama`), enyeOrdenaDespuesDeNYAntesDeO; `ObserveCategoriesUseCaseTest` › una categoría lista sus señas y una seña su detalle con la nota de la categoría; `CatalogUiMappingTest` › cuatro palabras muestran tres y +1, las palabras con guion bajo se muestran con espacio en la fila y en el detalle (A-29, `576e413`); `CatalogScreenTest` › unaCategoriaMuestraGlosaPalabrasYReproducir (glosa `mama`, «mama · madre · mami» y el botón de reproducir habilitado, que emite `PlaySignClicked("mama", List)`); `FontScaleTest` › al130LasPalabrasDeCadaFilaDeFamiliaYLaDeComputadoraEnColegioSeLeenEnteras | pasa |
| RF-003 | reproducir «mamá» | `PrepareSignPlaybackUseCaseTest` › prepara la primera palabra y las siete de A-25 (las palabras que el motor deletrea sin tilde se envían con tilde, como se envía como cómo para que el motor no lo lleve a comer, la tilde no depende de las mayúsculas, que el motor ignora, solo cambia la palabra entera, no la que la contiene, una primera palabra que el motor parte cede el turno a la primera palabra entera, si el motor parte todas las palabras se envía la primera, la palabra elegida también se envía con tilde); `PackagedCatalogPlaybackTest` › cada seña del catálogo empaquetado envía una palabra que el motor signa como esa seña (`knownLimitations` = solo `frente_cuerpo`), ninguna palabra ni id del catálogo empaquetado activa dos señas distintas; `PlayTextUseCaseTest` › envía el texto con el motor listo; `CatalogPlaybackReducerTest` › started marca la seña y completed la libera; `ObserveCatalogPlaybackUseCaseTest` › el caso de uso reduce los eventos con el último intent; `CatalogViewModelTest` › el inicio que llega en la misma llamada que la orden resalta la fila (`play:mama`, `PlaybackUi.Sign("mama")`, y `Completed` vuelve a `Idle`); `CatalogFlowTest` › reproducirMamaResaltaLaFilaYLaLiberaAlTerminar (espera con `waitForPlaybackIdle` a que ninguna fila diga «Reproduciendo»); `AvatarHeaderTest` › laSuperficieSimuladaQuedaDentroDelRectanguloDeLaCabeceraEnLosDosEstados; manual con el motor real: T30 (`span gloss=mama 1/1`), T39 (`fase6-04-mama-1` a `5`) y T50 (`como`, `el`, `que`, `si`, `tu` y `te` dan cada una un `span` `sign` con su glosa; `t50-como.png`, `t50-el.png`, `t50-te.png`) | pasa. `frente_cuerpo` no se signa como seña propia: limitación conocida del motor (A-25), aceptada por delegación (H-16) |
| RF-004 | Comida con el motor cargando | `GatewayEngineAvailabilityMonitorTest` (7 casos) › con el motor ya listo al arrancar la disponibilidad es lista, cargando hasta que el motor avisa listo, el plazo de quince segundos cuenta desde el arranque y no desde la suscripción, abierta tras vencer el plazo de arranque una pantalla ve no disponible en el acto, un fallo antes de que nadie observe no se pierde, tras no disponible vuelve a lista si el motor llega a estar listo, listo no vuelve atrás ni con el plazo ni con un fallo posterior; `ObserveEngineAvailabilityUseCaseTest` › abierto tras un fallo o el plazo de arranque el catálogo ve no disponible en el acto, sigue los cambios del monitor; `KoinGraphTest` › la disponibilidad del motor se crea al arrancar la app; `PlayTextUseCaseTest` › con el motor sin listo devuelve NotReady y no envía nada; `CatalogViewModelTest` › cargando y no disponible muestran su motivo y no envían nada, con NotReady vuelve el intent a None y avisa, un fallo del motor antes de abrir el catálogo se ve en el acto; `CatalogScreenTest` › conElMotorCargandoLosBotonesDeReproducirEstanDeshabilitadosYSeLeeElMotivo; `CatalogEngineStatesTest` › lasCategoriasSeVenConElMotorAunCargando, conElMotorCargandoYLaCabeceraCompactaLaFranjaDiceElAvatarSeEstaPreparando, siElMotorCaeAntesDeAbrirElCatalogoAlEntrarSeVeNoDisponibleYLaCabeceraSeExpande (7 de 7 en el moto g84 y en `maki_x86_64_api36`) | pasa. Ninguna prueba cuenta las 75 señas de Comida con el motor cargando: se prueban Familia y estados fijos, y el recuento sale de la misma consulta que RF-002 |
| RF-005 | buscar «mama» | `SearchNormalizerTest` › MAMÁ y mama normalizan igual y uña conserva la ñ, la diéresis y la tilde desaparecen, ningún texto normalizado contiene el separador de entradas, searchText une las entradas normalizadas y una consulta no cruza de una a otra, searchText lee el guion bajo de una entrada como un espacio sin unir dos entradas, searchQuery normaliza la consulta con el guion bajo como espacio y sin espacios en los extremos; `CatalogEntitiesTest` › en el catálogo empaquetado una consulta con espacio no cruza de una entrada a otra, una glosa o una palabra de varias palabras se encuentra entera y no se cruza con la siguiente; `RoomSignCatalogRepositorySearchTest` (JVM, adaptador real con `InMemoryCatalogDao`) › el título que se ve encuentra su seña aunque el catálogo lo escriba con guion bajo, un guion bajo escrito cuenta como un espacio y nunca como comodín, con espacio o con guion bajo una consulta sigue sin cruzar de una entrada a otra; `FakesTest` › el fake del catálogo busca como el adaptador y una consulta no cruza de una entrada a otra, el fake del catálogo encuentra el título que se ve aunque el catálogo lo escriba con guion bajo; `RoomSignCatalogRepositoryTest` › buscarMamaDevuelveMamaBajoFamiliaEnMenosDe200MsSobre859Senas, mamaConTildeYMayusculasYMamaDevuelvenLoMismo, unGuionBajoEscritoCuentaComoUnEspacioYNoActuaComoComodin, elTituloQueSeVeEncuentraSuSenaAunqueElCatalogoLoEscribaConGuionBajo, unaBarraInvertidaNoRompeLaConsulta, conLaTablaBorradaLaBusquedaDevuelveVacioYRegistra, unaConsultaConEspacioNoCruzaDeUnaEntradaAOtraEnElCatalogoEmpaquetado, unaGlosaOUnaPalabraDeVariasPalabrasSeEncuentraEnteraYNoSeCruzaConLaSiguiente; `MakiDatabaseMigrationTest` (las 4: de 1 a 2 y de 2 a 3 vacían el catálogo y la siembra lo rehace); `SearchSignsUseCaseTest` › agrupa por categoría en orden oficial (desde `ea52133`, con un repositorio que devuelve los aciertos desordenados), el mínimo cuenta la consulta que se busca con el guion bajo como espacio; `CatalogViewModelTest` › cada cambio de consulta cancela la anterior, un catálogo nuevo repite la búsqueda abierta; `CatalogFlowTest` › mamaApareceEnMenosDe200MsDesdeLaPulsacion; manual: T56, bases de las versiones 1 y 2 actualizadas a la 3 en el moto g84 («seno» encuentra `senos`, «no se» ya no la encuentra) | pasa. `:core:database` da 17 de 17 en los dos dispositivos |
| RF-006 | buscar «xilófono» | `SearchSignsUseCaseTest` › sin coincidencias devuelve Empty con el texto; `CatalogViewModelTest` › Traducir texto emite el efecto (`UseInTranslator("xilófono")`); `CatalogScreenTest` › sinResultadosMuestraLaLupaElMensajeYElBotonPrincipal (desde `d29c285`, el literal «No hay una seña llamada “xilofono” en el catálogo»; «Traducir “xilofono”» es el botón principal y emite `TranslateQueryClicked`); `DockKeyboardTest` › alLlegarDesdeLaBusquedaConTraducirElRectanguloDelTraductorNoSeCorrige (moto g84, `maki_x86_64_api36` y `maki_x86_64_55in`); `TranslatorAppendTest` › traducirTextoDesdeLaBusquedaVaciaAbreLaHojaConElTexto (hoja abierta, campo con el texto, sin frase confirmada); `TranslateViewModelTest` › texto añadido se suma al borrador con espacio y abre la hoja sin traducir | pasa. Las pruebas de pantalla escriben «xilofono» sin tilde; la del ViewModel, «xilófono» |
| RF-007 | detalle de «mucho» | `RoomSignCatalogRepositoryTest` › muchoTraeSusSeisPalabras08SYLaNotaDeSuCategoria (seis palabras en orden, 0,8 s, «Preguntas y pronombres», nota no vacía); `CatalogJsonTest` › el archivo empaquetado se parsea a 20 categorías y 859 señas con su versión; `CatalogUiMappingTest` › el detalle lleva la categoría, la duración y la nota, la duración lleva coma decimal aunque el sistema esté en inglés o en español de Perú, la duración con dos decimales redondea la mitad hacia arriba como se lee en el catálogo (A-28, `b0daef8`), las palabras con guion bajo se muestran con espacio en la fila y en el detalle (A-29); `CatalogScreenTest` › elDetalleMuestraGlosaCategoriaPalabrasDuracionNotaYLasDosAcciones (glosa, categoría, las seis palabras, el literal «0,8 s», la nota, y «Reproducir» y «Usar en el traductor» habilitados), conElSistemaEnInglesLaDuracionSigueConComaDecimal | pasa |
| RF-008 | reproducir Colores | `PrepareCategoryPlaybackUseCaseTest` › doce señas producen un texto de doce palabras y doce rangos, la cola envía cada seña con la palabra que el motor signa y su rango la cubre; `PackagedCatalogPlaybackTest` › reproducir todo envía en cada categoría palabras que el motor signa como sus señas; `CatalogPlaybackReducerTest` › un span dentro del tercer rango dice 3 de 12, cuatro letras del mismo rango siguen en la misma seña, un span fuera de todo rango no mueve la posición, stopped vacía la cola; `CatalogViewModelTest` › reproducir todo publica la cola antes de la orden y muestra n de m; `PlayTextUseCaseTest` › detener manda stop; `CatalogFlowTest` › reproducirTodoMuestraNDeMYDetenerVuelveAlReposo («de 12» en la franja; desaparece tras «Detener» y ninguna fila queda «Reproduciendo»); manual con el motor real: T30 (un `Play`, 12 `span` con las glosas en el orden de la lista), T39 («2 de 12», `fase6-05-colores-n-de-m.png`) y T50 («Reproducir todo» de Preguntas y pronombres: 42 tramos, las 42 glosas signadas, ninguna letra) | pasa |
| RF-009 | el motor trae una versión nueva | `SyncCatalogUseCaseTest` › con versión distinta pide el catálogo y lo reemplaza al recibirlo, con la misma versión no pide nada, sin versión en ready no pide nada, mientras llega sigue el anterior, si la siembra falla pide el catálogo al motor, un reemplazo no manda stop; `RoomSignCatalogRepositoryTest` › replaceCambiaVersionYContenidoEnUnaTransaccion (la versión guardada pasa a `e41a07b2` con el contenido nuevo, el «Entonces» de A-20); `CatalogViewModelTest` › la categoría abierta que desaparece vuelve a la lista, la seña abierta que desaparece vuelve a su categoría, un catálogo nuevo repite la búsqueda abierta; `KoinGraphTest` › el grafo incluye el catálogo y arranca la sincronización con la app; manual: T30 (`test-0000` → `dbc15dc9` a los 4,2 s, leído de `catalog_meta`) | pasa. «Acerca de» es de 005 RF-004 (A-20). `KoinGraphTest` › «AppInfo refleja el flavor y la version del catalogo» no afirma ninguna versión del catálogo (observación 2) |
| RF-010 | catálogo ilegible | `SyncCatalogUseCaseTest` › un catálogo sin categorías registra un error no fatal y conserva el anterior, sin respuesta en el plazo registra y no reintenta, un Failed de GetCatalog distinto de NotReady registra, NotReady a GetCatalog no registra, un Failed de otra orden no cuenta, la respuesta que llega dentro de la propia llamada a requestCatalog cuenta, la orden no sale hasta que corre el dispatcher main; `UnitySignAvatarGatewayTest` › un evento ilegible registra un error con el tipo y no interrumpe; `RoomSignCatalogRepositoryTest` › replaceCambiaVersionYContenidoEnUnaTransaccion (un fallo de escritura devuelve `Storage` y el anterior sigue); manual: T30 (`test-0000` se conserva, `E catalog: sync` a los 10 s, `fase5-09-catalogo-conservado-tras-el-fallo.png`) | pasa. La sincronización corre en el ámbito de la app, sin camino a la interfaz. El reintento en el siguiente arranque se apoya en `CatalogSyncStarter`, que se crea al arrancar (`KoinGraphTest`) |
| RF-011 | primera apertura sin sincronizar | `CatalogJsonTest` › el archivo empaquetado se parsea a 20 categorías y 859 señas con su versión, el DTO ignora las claves que no usa; `RoomSignCatalogRepositoryTest` › unaBaseVaciaSeSiembraConElCatalogoEmpaquetadoYLista20CategoriasEnOrden; `MakiDatabaseMigrationTest` › trasMigrarLaSiembraRehaceElCatalogoYNoSeYaNoEncuentraSenos, trasMigrarDe2A3LaSiembraRehaceElCatalogoYFrenteCuerpoEncuentraSuSena (una instalación que se actualiza vuelve a sembrar el empaquetado); `SyncCatalogUseCaseTest` › con la versión empaquetada igual a la del motor no sincroniza; `test_sync_catalog.py` › copia cuando la versión está en el módulo, falla con código 2 si no está, falla con código 2 si falta el catálogo del repositorio, no busca en jnilibs; `test_sync_unity.py` › avisa si el catálogo empaquetado no es el del módulo, confirma el catálogo empaquetado cuando coincide; manual: `sync_catalog.py` contra el repositorio Unity termina con 0 con `dbc15dc9` (T30; repetido por la segunda ronda, lente 2) | pasa. `core/database/src/main/assets/catalog.json` declara `dbc15dc9` y coincide byte a byte con el del repositorio Unity (lo comprobaron la segunda y la tercera ronda) |
| RF-012 | añadir «mamá» al traductor | `CatalogViewModelTest` › usar en el traductor emite la primera palabra, usar en el traductor emite la palabra con la tilde con la que el motor la signa (A-25, `494691e`: `UseInTranslator("él")`); `TranslateViewModelTest` › texto añadido se suma al borrador con espacio y abre la hoja sin traducir («Hola mama», hoja abierta, ninguna orden `play`), la misma navegación no se aplica dos veces, dos navegaciones con la misma palabra la añaden dos veces, un texto añadido que supera el límite se recorta y avisa; `CatalogScreenTest` › elDetalleMuestraGlosaCategoriaPalabrasDuracionNotaYLasDosAcciones («Usar en el traductor» emite `UseInTranslatorClicked`); `TranslatorAppendTest` › elTraductorAbreLaHojaConElTexto | pasa. La prueba de dispositivo parte de un borrador vacío; el «Hola» previo lo demuestra la del ViewModel |
| RF-013 | evento de seña reproducida | `TrackCatalogUseCaseTest` › registra sign_id, category_id y origen (`mama`, `family`, `list`), la búsqueda registra solo la longitud; `AnalyticsEventMapperTest` › los eventos del catálogo no llevan texto, el origen de sign_played es detail desde el detalle y list desde una fila (literales, `6f3aad2`), ningun evento lleva parametros fuera de la lista permitida; `CatalogViewModelTest` › reproducir desde la lista y buscar registran sus eventos (`SignPlayed(mama, family, List)`, `CatalogSearched(4)`, `CategoryPlayed(colors)`), reproducir desde el detalle y desde los resultados registra su origen, una consulta que no llega a buscar no registra la búsqueda (A-33), la misma búsqueda se registra otra vez si entre medias se asentó otra consulta (A-34, `8c1870d`); `CatalogScreenTest` › reproducirEnElDetalleLlevaElOrigenDetail, reproducirUnResultadoDeLaBusquedaLlevaElOrigenList | pasa |
| RF-014 | plegar la cabecera desplazando la lista | `AvatarHeaderStateTest` › expandida pide torso y compacta la cara; `MakiTokensTest` › avatarStrip mide 64 dp, avatarBubble mide 56 dp; `HeaderMetricsTest` › el avatar expandido mide el 40 % del área, la franja compacta mide avatarStrip, a medio camino se pega al estado más cercano, el rectángulo intermedio va del ancho completo al círculo de la cara, stripHeight es el mayor entre avatarStrip y el contenido; `AvatarFrameStateTest`; `CatalogViewModelTest` › plegar y desplegar piden su encuadre al terminar de pegarse; `AvatarHeaderTest` (25 de 25 en el moto g84 y en `maki_x86_64_api36`) › desplazarLaListaPliegaLaCabeceraYVolverAlPrincipioLaDespliega, desplazarLaCuadriculaPliegaLaCabeceraYVolverAlPrincipioLaDespliega, elBotonAlternaYTalkBackLoAnunciaComoOcultarOMostrarAvatar, tocarLaCaraAlternaLaCabecera, laSuperficieSimuladaQuedaDentroDelRectanguloDeLaCabeceraEnLosDosEstados, elCirculoDeLaCaraMideAvatarBubbleYDejaVerLaSuperficieSimulada; `AvatarHeaderStripTest` (4 de 4; la franja crece al 200 %, A-19); manual con el motor real: T39 (`fase6-01-familia-expandida.png`, `fase6-02-familia-compacta.png`) | pasa |
| RF-015 | reproducir con la cabecera compacta | `CatalogViewModelTest` › reproducir con la cabecera compacta la expande antes de enviar la palabra, reproducir compacta pide torso antes de la palabra, reproducir todo con la cabecera compacta la expande, al terminar una seña sigue expandida, enfocar la búsqueda la compacta, una orden igual al estado mostrado vuelve a pedirse a la cabecera, un aviso de gesto sobre una orden anterior se descarta; `AvatarHeaderTest` › reproducirConLaCabeceraCompactaLaExpandeYResaltaLaFila, reproducirDuranteElGestoCancelaElGestoYExpande, unaOrdenConElDedoJustoEnSuEstadoTambienCancelaElGesto, unaOrdenIgualMientrasSeExpandeNoReiniciaLaAnimacion, reproducirOtraSenaDuranteUnaCategoriaConElDedoAbajoCancelaElGesto, enfocarLaBusquedaLaCompactaYCerrarElTecladoNoLaExpande; manual con el motor real: T39 (`fase6-04-mama-1` a `5`) | pasa |
| RF-016 | volver al catálogo tras reabrir la app | `PreferenceCodecsTest` › la cabecera se guarda como expandida o no y sin valor vale expandida; `DataStoreUserPreferencesRepositoryTest` › sin valor guardado la cabecera está expandida, el estado de la cabecera se guarda y se lee, el estado de la cabecera sobrevive al reabrir; `AvatarHeaderUseCasesTest`; `CatalogViewModelTest` › el estado guardado es el inicial sin pasar por expandida, el botón guarda la preferencia y pide su encuadre, abrir el detalle la expande y volver recupera el estado de la lista, el detalle no escribe la preferencia, al abrir con un detalle guardado la cabecera empieza expandida, escribir en la búsqueda desde el detalle no vuelve a expandir la cabecera, salir del detalle escribiendo no guarda el expandido que forzó el detalle, volver del detalle con la búsqueda enfocada la deja compacta, volver del detalle con el motor caído no compacta la cabecera, fuera del catálogo los cambios de la cabecera no piden encuadre, salir restaura el encuadre guardado; `ApplyCatalogFramingUseCaseTest`; `UnitySignAvatarGatewayTest` › reajustar el encuadre reenvía el último pedido; `RefitOnResizeTest`; `AvatarHeaderTest` › elEstadoSobreviveAIrAlTraductorYVolver, elDetalleAbreExpandidaYVolverRecuperaElEstado, elAnfitrionSigueALaCabeceraFotogramaAFotogramaHastaElFinalDelGesto; `MainActivityMockTest` (9 de 9) › laSuperficieEsVisibleYPasaDeCargandoAListoConLaEtiquetaSimulado, alTocarOtraSeccionElResalteDeLaPildoraArrancaAntesDeQueSeCompongaLaSeccionNueva, losFlotantesDelTraductorSeOcultanMientrasCambiaLaSeccionAlSalirYAlVolver; manual con el motor real: T39 (reabierta la app, del traductor a la cara compacta sin pasar por expandida, negro máximo 0,5 %; vuelta al traductor con Colores sonando sin perder la seña) y `unityDevRelease` arrancado sin cierre tras `407934f` («Avatar listo», 610 ms; 012 T53); con el motor real, la revisión de H-34 («Atrás» vuelve del detalle a la lista y de la lista a las categorías; `evidencia/h34-*`) | pasa. Con el motor real quedan tirones en los cambios de sección, sin negro (sección 6). «Atrás» con el motor real por debajo de API 33 no está comprobado (sección 6) |
| RNF-001 | Verbos sin saltos y búsqueda < 200 ms sobre 859 señas | `RoomSignCatalogRepositoryTest` › buscarMamaDevuelveMamaBajoFamiliaEnMenosDe200MsSobre859Senas; `CatalogFlowTest` › mamaApareceEnMenosDe200MsDesdeLaPulsacion, verbosSeDesplazaHastaElFinal (lee las 130 señas de Verbos del repositorio y afirma que se ve el botón de reproducir de la última, en el índice 130); `AvatarHeaderTest` › verbosSePliegaConElAltoDeLaCabeceraMonotonoFotogramaAFotograma, elAnfitrionSigueALaCabeceraFotogramaAFotogramaHastaElFinalDelGesto; informe del compilador de Compose de `:feature:catalog:presentation`: `SignRow` es `restartable skippable` con todos sus parámetros `stable` y `SignRowUi` es `stable` (`words: ImmutableList<String>`). `SignRow.kt` y `CatalogContract.kt` no cambian desde el informe | pasa. «Sin saltos» queda demostrado por la estabilidad de la fila y por el pliegue medido fotograma a fotograma; no hay una medida de fotogramas perdidos al desplazar. En el AVD recién arrancado, `mamaApareceEnMenosDe200Ms…` llegó a medir 228 y 318 ms (sección 2); asentado, pasa |
| RNF-002 | anuncio del botón y fila en curso | `CatalogScreenTest` › laFilaEnCursoTieneFondoNaranjaClaroElPuntoReproduciendoYElBotonAccentYLasDemasElBotonTonal (`contentDescription` «Reproducir seña mama»; la fila en curso con fondo `highlightContainer`, el punto «Reproduciendo» y el botón en acento; las demás sin fondo y con el botón tonal) | pasa. Desde A-22, RNF-002 pide el punto, no un icono |
| RNF-003 | catálogo empaquetado < 300 KB | `test_sync_catalog.py` › avisa por encima de 300 kb; tamaño: `core/database/src/main/assets/catalog.json` mide 81 855 bytes (comprobado de nuevo hoy y por la tercera y la cuarta ronda) | cumple |
| RNF-004 | el texto buscado no sale ni se registra | `TrackCatalogUseCaseTest` › la búsqueda registra solo la longitud; `AnalyticsEventMapperTest` › los eventos del catálogo no llevan texto, ningun evento lleva parametros fuera de la lista permitida; `CatalogViewModelTest` › reproducir desde la lista y buscar registran sus eventos (ningún parámetro lleva «mam»); `RoomSignCatalogRepositoryTest` › conLaTablaBorradaLaBusquedaDevuelveVacioYRegistra (solo componente y operación); revisión de código (sección 3, P8) de lo que añaden los arreglos: `EngineWord`, `MIGRATION_2_3`, el monitor y el filtro del evento de búsqueda no registran texto | cumple |
| RNF-005 | botón de la cabecera, franja y botones no tapados | `AvatarHeaderTest` › elBotonAlternaYTalkBackLoAnunciaComoOcultarOMostrarAvatar, laFranjaExponeElTituloDeLaSenaYNDeMComoTexto, desplazarSinDedoComoTalkBackNoMueveLaCabecera; `CatalogEngineStatesTest` › alEntrarConElMotorCargandoSeVePreparandoElAvatarEnLaCabeceraYElMotivoEnLaFranja, conElMotorCargandoYLaCabeceraCompactaLaFranjaDiceElAvatarSeEstaPreparando, siElMotorCaeConLaCabeceraCompactaLaFranjaAnunciaElMotivo; `CatalogFlowTest` › laPrimeraYLaUltimaFilaSePulsanConLaCabeceraExpandida; `DockKeyboardTest` › laUltimaCategoriaLaUltimaSenaDeVerbosYElUltimoResultadoDeBusquedaSePulsanConUnToqueRealPorEncimaDeLaPildora; manual: T39 (orden de ventanas con TalkBack activo; la franja expone «azul» y «3 de 12» en un nodo agrupado) | pasa. Falta que David escuche la app con TalkBack (sección 6) |
| RNF-006 | ningún fotograma negro a 15 fps | Sin prueba automatizada con el motor real. Manual, con los pasos de la evidencia T39: negro máximo en la zona del avatar de traductor a catálogo 0,3 %, de catálogo a traductor 0,6 %, con el botón 0,4 y 0,8 %, desplazando 0,5 y 0,6 %, y soltando a medias 0,1 y 0,5 %; ningún fotograma pasa del 5 %. 012 T53: de traductor a catálogo y vuelta con `unityDevDebug` y las versiones de tienda, con `2e6aef7`, 0,1 %. Indirecta: `AvatarHeaderTest` › elAnfitrionSigueALaCabeceraFotogramaAFotogramaHastaElFinalDelGesto | cumple (comprobado a mano). `608909d`, posterior, solo cambia el contenido de los `Popup` del traductor durante el fundido, y los arreglos de las rondas 2 a 4 no tocan las transiciones; no se volvió a grabar. Hay tirones sin negro (sección 6) |
| Caso límite | seña sin palabras | `PrepareSignPlaybackUseCaseTest` › sin palabras no prepara nada; `PrepareCategoryPlaybackUseCaseTest` › las señas sin palabras se saltan y sin ninguna palabra no prepara nada; `CatalogUiMappingTest` › sin palabras no se puede reproducir; `CatalogScreenTest` › unaSenaSinPalabrasTieneElBotonDeshabilitado | pasa |
| Caso límite | glosas y palabras con guion bajo | Se muestran con espacio: `CatalogUiMappingTest` › mi_posesivo se muestra como mis, frente_cuerpo se muestra como frente cuerpo, las palabras con guion bajo se muestran con espacio en la fila y en el detalle (A-29). Se reproduce la primera palabra que el motor no parte: `PrepareSignPlaybackUseCaseTest` › mi_posesivo prepara mis, una primera palabra que el motor parte cede el turno a la primera palabra entera, si el motor parte todas las palabras se envía la primera (A-25); `CatalogViewModelTest` › la seña en curso lleva su título. La búsqueda las encuentra por el título que se ve: las pruebas de A-26 de la fila RF-005 y T56 («frente cuerpo» y «pasta dental» tras actualizar desde las bases 1 y 2). En el traductor no llevan a su seña: limitación del motor anotada en `PackagedCatalogPlaybackTest` (`knownLimitations`) para `frente_cuerpo` y, para las otras 17 palabras, en A-32 | pasa en lo que hace la app. La limitación del motor está aceptada por delegación (H-16 y H-28) |
| Caso límite | señas numéricas | `PrepareSignPlaybackUseCaseTest` › la seña 10 prepara su primera palabra («10» y «diez») | pasa |
| Caso límite | categoría vacía | `CatalogScreenTest` › elRecuentoDice0Senas1SenaY22Senas («0 señas», A-18), conElSistemaEnFrancesElRecuentoSigueLasReglasDelEspanol, unaCategoriaVaciaNoOfreceReproducirTodo; `ListHeaderTest` › sin botón, una categoría vacía, el título ocupa todo el ancho | pasa |
| Caso límite | cambio de versión mientras suena una categoría | `SyncCatalogUseCaseTest` › un catálogo recibido durante la cola se aplica al terminar, un reemplazo no manda stop; `CatalogViewModelTest` › la categoría abierta que desaparece vuelve a la lista | pasa |
| Caso límite | búsqueda con tildes y mayúsculas | `SearchNormalizerTest` › MAMÁ y mama normalizan igual y uña conserva la ñ; `RoomSignCatalogRepositoryTest` › mamaConTildeYMayusculasYMamaDevuelvenLoMismo | pasa |
| Caso límite | búsqueda de un carácter | `SearchSignsUseCaseTest` › un carácter no busca («m», « m » y «» no llegan al repositorio), el mínimo cuenta la consulta que se busca con el guion bajo como espacio («m_», «_a», «__» y « m _ » quedan en reposo sin consultar el repositorio, y «_ma» encuentra `hermano` y `mama`; A-30, `9d1d40c`); `CatalogViewModelTest` › una consulta que no llega a buscar no registra la búsqueda (esas cuatro dejan la búsqueda en `Idle`) | pasa |
| Caso límite | Detener desde otra sección | `CatalogPlaybackReducerTest` › stopped vacía la cola, un started de otro texto vacía la cola; `PlayTextUseCaseTest` › detener manda stop | pasa. No hay prueba de dispositivo que detenga desde el traductor; el `Stopped` llega por el mismo motor (D-05) |
| Caso límite | catálogo en varios trozos | `UnitySignAvatarGatewayTest` › los trozos del catalogo llegan como un solo CatalogReceived; `SignAvatarEventJsonTest` › catalogChunk se ensambla por indice aunque llegue desordenado; manual: T30 (dos `catalogChunk`, 0/2 y 1/2) | pasa |
| Caso límite | un catálogo nuevo retira la seña abierta (A-23, A-27) | `CatalogViewModelTest` › la seña abierta que desaparece vuelve a su categoría, la seña abierta que desaparece con su categoría vuelve a las categorías, un detalle guardado de una seña que ya no existe vuelve a su categoría, sin catálogo guardado el detalle restaurado espera a la siembra, el detalle restaurado no sale si la versión de la siembra llega antes que su seña, el detalle restaurado sale si la siembra no trae su seña aunque su consulta llegue tarde (estas dos con `SeparateQueriesRepository`, que entrega la versión y la seña por separado, como Room; `9f0580e`), un catálogo nuevo repite la búsqueda abierta, una seña retirada ya no se reproduce, atrás desde un detalle tras borrar la búsqueda vuelve a las categorías, atrás desde un detalle de la búsqueda vuelve a los resultados, borrar la búsqueda vacía la consulta y vuelve a las categorías, atrás desde la búsqueda vacía la consulta y vuelve a las categorías | pasa. No hay prueba de dispositivo |
| Caso límite | lista más corta que la pantalla | `AvatarHeaderTest` › unaListaQueCabePliegaYDespliegaLaCabecera (con Saludos, 5 señas; afirma la premisa de que la lista no se desplaza) | pasa, con Saludos en lugar de Colores (sección 6) |
| Caso límite | gesto a medias | `HeaderMetricsTest` › a medio camino se pega al estado más cercano; `AvatarHeaderTest` › soltarAMediasPegaAlEstadoMasCercanoYElEncuadreNoCambiaHastaPegarse; `CatalogViewModelTest` › soltar en el mismo estado no pide encuadre ni escribe; manual: T39 (soltar al 30 % y al 70 %) | pasa |
| Caso límite | teclado de búsqueda | `CatalogViewModelTest` › enfocar la búsqueda la compacta; `AvatarHeaderTest` › enfocarLaBusquedaLaCompactaYCerrarElTecladoNoLaExpande; `CatalogFlowTest` › conElTecladoAbiertoLaUltimaFilaDeLosResultadosSePulsa; `CatalogEngineStatesTest` › conElTecladoDeLaBusquedaAbiertoElAvisoQuedaEnteroEncimaDelTeclado; `DockKeyboardTest` › elTecladoDeLaBusquedaOcultaLaPildoraYCerrarloLaDevuelve; manual: T39 (`fase6-07` en el moto g84; `fase6-09` y `fase6-10` en `Pixel_4_-_API_29_-_10`) y, con el motor real en el moto g84, la revisión de H-34 («Atrás» cierra el teclado y deja la búsqueda; `h34-teclado-abierto.png` y `h34-teclado-cerrado.png`) | pasa |
| Caso límite | motor sin listo al entrar | `CatalogEngineStatesTest` › alEntrarConElMotorCargandoSeVePreparandoElAvatarEnLaCabeceraYElMotivoEnLaFranja, conElMotorCargandoYLaCabeceraCompactaLaFranjaDiceElAvatarSeEstaPreparando, siElMotorCaeConLaCabeceraCompactaLaFranjaAnunciaElMotivo, siElMotorCaeAntesDeAbrirElCatalogoAlEntrarSeVeNoDisponibleYLaCabeceraSeExpande (con la cabecera guardada compacta y el fallo en el traductor: al entrar, la franja dice «El avatar no está disponible» en el acto, la cabecera se expande y se ve la tarjeta de error); `GatewayEngineAvailabilityMonitorTest` (fila RF-004); `CatalogViewModelTest` › un fallo del motor expande la cabecera, un fallo del motor antes de abrir el catálogo se ve en el acto, volver del detalle con el motor caído no compacta la cabecera; `StageErrorPopupTest` › reintentarEnElTraductorRespondeConElToqueInyectadoPorElSistemaYRegistraRequestStatus, laTarjetaQueApareceConElTecladoDeLaHojaAbiertoQuedaCentradaEnElEscenarioAlCerrarse | pasa. «Reintentar» dentro de la cabecera del catálogo no tiene prueba propia; la tarjeta del escenario se prueba en el traductor. La segunda prueba de `StageErrorPopupTest` se omite por supuesto en el moto g84 y pasa sin omitirse en el AVD, con XML guardado (H-15). La primera es intermitente solo en el AVD (sección 2) |
| Aclaración | A-20: RF-009 comprueba la versión guardada | `RoomSignCatalogRepositoryTest` › replaceCambiaVersionYContenidoEnUnaTransaccion; `SyncCatalogUseCaseTest` › con versión distinta pide el catálogo y lo reemplaza al recibirlo | pasa. «Acerca de» lo muestra 005 RF-004 |
| Aclaración | A-21: origen `list` o `detail` | `TrackCatalogUseCaseTest` › registra sign_id, category_id y origen; `AnalyticsEventMapperTest` › el origen de sign_played es detail desde el detalle y list desde una fila; `CatalogViewModelTest` › reproducir desde el detalle y desde los resultados registra su origen; `CatalogScreenTest` › reproducirEnElDetalleLlevaElOrigenDetail, reproducirUnResultadoDeLaBusquedaLlevaElOrigenList | pasa |
| Aclaración | A-22: la fila en curso lleva el punto | fila RNF-002 | pasa |
| Aclaración | A-23: seña retirada y «atrás» | fila del caso límite de la seña retirada | pasa |
| Aclaración | A-24: la consulta cabe en una sola entrada | `SearchNormalizerTest` › searchText une las entradas normalizadas y una consulta no cruza de una a otra; `CatalogEntitiesTest` (2); `FakesTest` › el fake del catálogo busca como el adaptador y una consulta no cruza de una entrada a otra; `RoomSignCatalogRepositoryTest` › unaConsultaConEspacioNoCruza…, unaGlosaOUnaPalabraDeVariasPalabras…; `MakiDatabaseMigrationTest` › laMigracionDe1A2VaciaElCatalogoConLaColumnaVieja, trasMigrarLaSiembraRehaceElCatalogoYNoSeYaNoEncuentraSenos; manual: T56 («no se» ya no encuentra `senos`) | pasa |
| Aclaración | A-25: la palabra con la que el motor signa la seña | las siete de `PrepareSignPlaybackUseCaseTest` de la fila RF-003; `PrepareCategoryPlaybackUseCaseTest` › la cola envía cada seña con la palabra que el motor signa y su rango la cubre; `PackagedCatalogPlaybackTest` (3 de 3); `CatalogViewModelTest` › usar en el traductor emite la palabra con la tilde con la que el motor la signa; manual: T50 con `unityDevDebug` | pasa. `frente_cuerpo` queda como limitación conocida |
| Aclaración | A-26: la búsqueda encuentra el título que se ve | `SearchNormalizerTest` (las dos del guion bajo); `RoomSignCatalogRepositorySearchTest` (3); `FakesTest` › el fake del catálogo encuentra el título que se ve aunque el catálogo lo escriba con guion bajo; `RoomSignCatalogRepositoryTest` › elTituloQueSeVe…, unGuionBajoEscrito…; `MakiDatabaseMigrationTest` › laMigracionDe2A3VaciaElCatalogoConElGuionBajoEnLaColumna, trasMigrarDe2A3LaSiembraRehaceElCatalogoYFrenteCuerpoEncuentraSuSena; manual: T56 | pasa |
| Aclaración | A-27: retirada confirmada con una lectura nueva | `CatalogViewModelTest` › el detalle restaurado no sale si la versión de la siembra llega antes que su seña, el detalle restaurado sale si la siembra no trae su seña aunque su consulta llegue tarde | pasa |
| Aclaración | A-28: redondeo desde el decimal | `CatalogUiMappingTest` › la duración con dos decimales redondea la mitad hacia arriba como se lee en el catálogo (0,55 → «0,6», 0,65 → «0,7», 0,75 → «0,8», 1,55 → «1,6») | pasa. Ninguna instrumentada lo comprueba con el `Float.toString` de ART (la tercera ronda, lente 1, lo anotó como no comprobado) |
| Aclaración | A-29: palabras con guion bajo con espacio | `CatalogUiMappingTest` › las palabras con guion bajo se muestran con espacio en la fila y en el detalle | pasa |
| Aclaración | A-30: el mínimo se cuenta en lo que se busca | `SearchSignsUseCaseTest` › el mínimo cuenta la consulta que se busca con el guion bajo como espacio | pasa |
| Aclaración | A-31: el aviso dice solo lo que sabe el catálogo | `CatalogScreenTest` › sinResultadosMuestraLaLupaElMensajeYElBotonPrincipal; `DockKeyboardTest` › alLlegarDesdeLaBusquedaConTraducirElRectanguloDelTraductorNoSeCorrige | pasa |
| Aclaración | A-32: palabras con guion bajo que el motor no alcanza | Sin prueba: es una limitación del motor, aceptada y documentada en el caso límite de §6 y en §8 del plan, con seguimiento en Rimaq | aceptada por delegación (H-28) |
| Aclaración | A-33: solo se registra la búsqueda que busca | `CatalogViewModelTest` › una consulta que no llega a buscar no registra la búsqueda («_ma» registra `CatalogSearched(3)`) | pasa |
| Aclaración | A-34: la misma búsqueda, otra vez | `CatalogViewModelTest` › la misma búsqueda se registra otra vez si entre medias se asentó otra consulta (tres `CatalogSearched(4)` con «mama», la X, «mama», «m», «mama» y «mama ») | pasa |

**Observaciones de la matriz:**

1. **Resuelta en `1f3d2ed` (H-07).** `CatalogFlowTest` › reproducirMamaResaltaLaFilaYLaLiberaAlTerminar no afirmaba la
   liberación, porque el miembro `waitForIdle()` tapaba la extensión. La extensión se llama ahora
   `waitForPlaybackIdle`.
2. **Sigue abierta (menor, de nombre).** `KoinGraphTest` › «AppInfo refleja el flavor y la version del catalogo»
   comprueba motor, entorno, código y nombre de versión de la app y el identificador de tienda. No comprueba ninguna
   versión del catálogo: el nombre de la prueba promete más de lo que afirma.
3. **Resuelta en `c464d96` (parte de H-34, mayor, corregido). Nombres del plan §4 que no coincidían con los
   reales.** «stopped durante la cola la vacía» era «stopped vacía la cola». En `CatalogJsonTest`, «el archivo
   empaquetado se parsea con su versión» era «… a 20 categorías y 859 señas con su versión». `c464d96` pone en §4 los
   nombres reales. La revisión del arreglo lo confirma: los cuatro nombres que cita existen tal cual en el código y no
   queda ningún nombre antiguo.
4. **Resuelta en `c464d96`, `771247d`, `4ee61fc`, `75e2778`, `731efa2`, `c236817`, `ceefa02` y `749ffe1` (H-34,
   mayor, corregido). Los cambios de `:core:signavatar` en el plan y cómo se prueban. Ningún verificador de las cuatro
   rondas lo dio por hallazgo; salió de la revisión de este documento.**
   - La fila P3 decía «el único cambio en `:core:signavatar` es el orden de la superficie», y la tabla de §11 lo
     repetía.
   - Por la 003 entraron también `UnityBackBridge` (`5227dfc`), que el plan no nombraba, y el reajuste del encuadre
     (`refitFraming`, `024abca`, y `RefitOnResize`, `4f90767`), que sí estaba en la fila RF-016 de §4 y en §8.
   - La regla de recursos de `407934f` es de la 012 y la admite la enmienda 1.1.1.
   - No cambiaba ningún comportamiento especificado. Aun así, según `07-verify.md`, una desviación del plan es un
     hallazgo mayor.
   - `c464d96` y `771247d`, que solo cambian `plan.md` y `tasks.md`: §2 y el árbol de §3 nombran `UnityBackBridge`;
     el árbol, `refitFraming` y `RefitOnResize`; las filas P3 de §10 y de §11, los dos, sin tocar el contrato del
     motor. La de §10 dice que la regla de recursos es de la 012. `771247d` corrige el árbol de `c464d96`, que
     atribuía `RefitOnResize` a `UnitySignAvatarGateway`, y lista con su commit cada archivo de
     `core/signavatar/src/main` que cambia la 003.
   - La primera revisión del arreglo (sección 4) dio por buena la fila P3 de §10 y encontró diez huecos: la firma de
     `UnityAvatarView` y `EngineBindings.kt`, los archivos de prueba en el árbol, lo que hace `UnityEngineModule`, la
     cita de RF-006, `UnityBackBridge` y el reencuadre en §4, la fila P3 de §11, el choque con el H-34 del plan y §9.
     `4ee61fc` los corrige.
   - La segunda revisión, sobre `4ee61fc`, encontró cinco puntos más: la prueba que el plan atribuía al puente de
     «Atrás» y que no existe, la atribución de la fila P3 de §10, la aclaración del número H-34, `docs/unity.md` en el
     árbol y el ordinal de la cabecera. `75e2778` los corrige.
   - Las cuatro revisiones siguientes encontraron lo que corrigen `731efa2` (la evidencia manual citada, fuera de
     git), `c236817` (sus enlaces y dónde se halló el fallo), `ceefa02` (RF-006, `UnityAvatarView` sin prueba
     automática y el reencuadre en RF-014) y `749ffe1` («Atrás» por debajo de API 33, sin comprobar). La última solo
     deja mejoras opcionales (sección 4 y sección 5, H-34).

## 2. Ejecución de la suite

Las ejecuciones las lanzó el flujo de certificación. Quien redacta este documento no ejecutó `gradlew` ni `adb`.
Copia los resultados tal como llegaron y leyó los XML guardados.

**Después de `a7add0f`.** Los ocho commits del arreglo de H-34 (de `c464d96` a `749ffe1`) no cambian código: solo
archivos de `specs/003-catalogo-de-senas/` y el texto del KDoc de `UnityBackBridge.kt` (`75e2778`, `c236817`,
`ceefa02` y `749ffe1`). No se repitió la suite. Sus autores pasaron `./gradlew detekt` tras `75e2778`, `c236817` y
`ceefa02`, con salida 0. Sobre `749ffe1` no consta. Quien redacta comprobó que el diff de `core/signavatar` de
`a7add0f..749ffe1` solo toca líneas del comentario y que ninguna pasa de los 120 caracteres de `MaxLineLength`.

**Ejecución final, sobre el árbol de `55875a9`** (17:20 a 18:08). El flujo la lanzó sobre un commit de trabajo con el
mismo árbol, antes de llevarlo a `develop`. Después, `a7add0f` solo añade los arreglos de la cuarta ronda.

| Comando | Resultado |
|---------|-----------|
| `./gradlew test lint detekt` | 567 pruebas JVM, 0 fallos y 3 omitidas (`ReceiverClassTest`, que necesita Unity); lint y detekt sin errores |
| `./gradlew -p build-logic test` | 0 |
| `python tools/check_versions.py`, `check_design_tokens.py`, `check_remote_config.py`, `check_forbidden_imports.py` | 0 |
| `python -m unittest discover -s tools/tests` | OK |
| `audit_modules.py` y `audit_security.py` | 21 módulos y 246 archivos, 0 errores y 0 avisos |
| `python .claude/skills/sdd-workflow/scripts/validate.py` | 12 funcionalidades, 0 errores y 0 avisos |
| `./gradlew :core:database:connectedDebugAndroidTest` | 17 de 17 en el moto g84 y 17 de 17 en `maki_x86_64_api36` (`RoomSignCatalogRepositoryTest` 13, `MakiDatabaseMigrationTest` 4) |
| `./gradlew :app:connectedMockDevDebugAndroidTest` en el moto g84 | 216 pruebas, 0 fallos y 1 omitida por un supuesto: `StageErrorPopupTest` › laTarjetaQueApareceConElTecladoDeLaHojaAbiertoQuedaCentradaEnElEscenarioAlCerrarse (en esa pantalla la tarjeta cabe sobre el teclado: 1506 < 1560). Clases que toca la 003, todas sin fallos: `AvatarHeaderTest` 25, `AvatarHeaderStripTest` 4, `CatalogScreenTest` 21, `CatalogFlowTest` 7, `CatalogEngineStatesTest` 7, `FontScaleTest` 17, `DockKeyboardTest` 6, `TranslatorAppendTest` 2, `MainActivityMockTest` 9, `StageScreenTest` 3, `PopupAccessibilityTest` 1, `ConfigurationChangeTest` 1 y `StageErrorPopupTest` 2 (una omitida). XML: `C:/Users/david/AppData/Local/Temp/claude/c--Users-david-AndroidStudioProjects-maki-simi/523e7f9e-f2b9-4092-88c0-38bd602248ac/scratchpad/cert3/final2/xml/app_moto` |
| `./gradlew :app:connectedMockDevDebugAndroidTest` en `maki_x86_64_api36`, clase a clase (31 clases) | Pasan todas salvo cuatro (detalle en el párrafo siguiente). Entre las que pasan: `AvatarHeaderTest` 25, `AvatarHeaderStripTest` 4, `CatalogEngineStatesTest` 7, `CatalogScreenTest` 21, `DockKeyboardTest` 6, `FontScaleTest` 17, `MainActivityMockTest` 9 y `TranslatorAppendTest` 2 |
| `:app` en `maki_x86_64_55in` | `FontScaleTest` 17 de 17 (cierra el H-12 de la 012), `CatalogScreenTest` 21 de 21 y `DockKeyboardTest` 6 de 6 |

Las cuatro clases que fallaron en `maki_x86_64_api36`:

- **`MakiDockTest`** (10 pruebas, 1 fallo sin mensaje: elResalteTerminaDeMoverseEn250Ms) y **`MakiShadowsTest`** (0
  pruebas). El emulador se cayó: Gradle no pudo
  desinstalar el APK («cmd: Can't find service: package») ni listar su almacenamiento («Transport endpoint is not
  connected»).
- **`CatalogFlowTest`** (0 pruebas): «Gradle build daemon has been stopped: stop command received». Un verificador de
  la cuarta ronda ejecutó `./gradlew --stop` a las 17:35:26 al limpiar su copia y paró también el demonio de la
  batería. Lo avisó él mismo.
- **`StageErrorPopupTest`** › reintentarEnElTraductorRespondeConElToqueInyectadoPorElSistemaYRegistraRequestStatus:
  `ComposeTimeoutException: Condition still not satisfied after 5000 ms` (`StageErrorPopupTest.kt:97`). La otra prueba
  de la clase pasó sin omitirse.

**Repeticiones sobre `a7add0f`** (18:09 a 18:18), con `maki_x86_64_api36` arrancado y asentado:

| Comando | Resultado |
|---------|-----------|
| `StageErrorPopupTest` › reintentarEnElTraductor… sola, ocho veces por tanda | 8 de 8 con el código actual, 8 de 8 con los APK de `96201e6` (`origin/develop` antes de los arreglos de la segunda ronda) y otra vez 8 de 8 con el actual: 16 de 16 con el código actual y 24 de 24 en total |
| Clases que fallaron en el AVD | `CatalogFlowTest` 7 de 7, `MakiDockTest` 10 de 10, `MakiShadowsTest` 6 de 6 y `StageErrorPopupTest` 2 de 2, sin omitir ninguna. El XML de esta última está en `C:/Users/david/AppData/Local/Temp/claude/c--Users-david-AndroidStudioProjects-maki-simi/523e7f9e-f2b9-4092-88c0-38bd602248ac/scratchpad/cert4/xml/avd36_StageErrorPopupTest` |
| `MakiComponentsTest`, que cambia en `a7add0f` | 25 de 25 en `maki_x86_64_api36` y 25 de 25 en el moto g84 |
| `./gradlew test lint detekt` | En verde. Los XML de `build/test-results` suman 568 pruebas JVM, 0 fallos y 3 omitidas; `CatalogViewModelTest` tiene 51, con la nueva de A-34 |

**Otras comprobaciones finales:**

| Comprobación | Resultado |
|--------------|-----------|
| Arranque en modo avión (P9): moto g84, `mockDevDebug`, datos borrados, sobre el código de `d9ba103` | «Avatar listo» a los 1913 ms y el catálogo con las señas empaquetadas. Capturas: [traductor](../012-identidad-visual/evidencia/modo-avion-traductor.png) y [catálogo](../012-identidad-visual/evidencia/modo-avion-catalogo.png) |
| Informe del compilador de Compose de `:feature:catalog:presentation` | `SignRow` es `restartable skippable` con todos los parámetros `stable` y `SignRowUi` es `stable`. Archivos: `C:/Users/david/AppData/Local/Temp/claude/c--Users-david-AndroidStudioProjects-maki-simi/523e7f9e-f2b9-4092-88c0-38bd602248ac/scratchpad/cert/presentation-composables.txt` y `C:/Users/david/AppData/Local/Temp/claude/c--Users-david-AndroidStudioProjects-maki-simi/523e7f9e-f2b9-4092-88c0-38bd602248ac/scratchpad/cert/presentation-classes.txt` |
| T50, con el motor real (`unityDevDebug`, moto g84) | Las seis señas de H-16 que tienen arreglo dan un `span` `sign` con su glosa, y «Reproducir todo» de Preguntas y pronombres signa las 42 glosas, sin letras ([evidencia.md](evidencia.md), «Segunda ronda de la certificación (T50)») |
| Revisión de H-34, con el motor real (`unityDevDebug`, moto g84, sin instrumentación) | «Atrás» vuelve del detalle de «abuela» a la lista de Familia y de la lista a las categorías, y con el teclado abierto lo cierra y deja la búsqueda. Guion `evidencia/h34-atras-motor-real.py` y cuatro capturas `evidencia/h34-*` ([evidencia.md](evidencia.md), «Revisión de H-34»). Completa la T30, que no recogía la vuelta del detalle a la lista |
| T56, migración de la base (moto g84) | Desde las bases de las versiones 1 (APK de `e896ee6`) y 2 (APK de `96201e6`), la app actual deja la base en la versión 3 con 859 señas. Busca «frente cuerpo», «pasta dental» y «seno», y «no se» ya no encuentra `senos` ([evidencia.md](evidencia.md), «(T56)»). Cumple también la comprobación a mano que pedía la T44 |

**Ejecuciones anteriores del día:**

- **De madrugada, sobre `e329328`** (antes de los arreglos):
  - 431 pruebas JVM, 0 fallos.
  - `:core:database`, 10 de 10 en los dos dispositivos.
  - `:app`, 201 en el moto g84, 0 fallos y la misma omitida.
  - En el AVD, la suite completa degradó el emulador, con 13 fallos en 7 clases. Entre ellos estaban las dos pruebas
    de `StageErrorPopupTest` (hacia la 01:23).
  - A las 01:30, tras un arranque en frío, las siete se repitieron una a una. Seis pasaron enteras. En
    `StageErrorPopupTest` pasó reintentar…, y laTarjeta… se omitió por su supuesto.
- **Tras los arreglos de la primera ronda (`d9ba103`):**
  - 450 pruebas JVM.
  - `:core:database`, 14 de 14 en los dos dispositivos.
  - `:app`, 206 en el moto g84 con la misma omitida.
  - En el AVD, ocho clases fallaron primero por el emulador degradado (PixelCopy, tiempos agotados y un fallo al
    instalar el APK) y pasaron tras un arranque en frío.
- **De 07:58 a 09:07, con los arreglos de la segunda ronda:**
  - `:core:database`, 17 de 17 en los dos dispositivos.
  - En el moto g84, 214 pruebas con 1 fallo y la misma omitida. El fallo, `FontScaleTest` ›
    conFontScale2NingunTexto… sobre «En reposo», se dio también en el AVD. Era un defecto de la prueba, que medía la
    línea de un texto centrado con todo el ancho disponible, y se corrigió en `3c45038` (012 H-19). En el AVD volvió a
    fallar con el mismo mensaje a las 09:22; desde las 09:44 no ha vuelto a fallar por eso en ningún dispositivo.
  - En `maki_x86_64_api36`, además:
    - `CatalogEngineStatesTest`, 3 fallos.
    - `CatalogFlowTest` › reproducirMama…, tiempo agotado a los 15 s.
    - `MakiDockTest`, 1 fallo en las 2 pruebas que llegaron a correr.
    - `MakiShadowsTest`, `PopupAccessibilityTest` y `StageErrorPopupTest`, 0 pruebas: el emulador ya no respondía.
- **De 09:08 a 09:36:**
  - En el moto g84, `FontScaleTest` 17 de 17.
  - En `maki_x86_64_api36`, tras un arranque en frío: `CatalogEngineStatesTest` 7 de 7, `MakiDockTest` 10 de 10,
    `MakiShadowsTest` 6 de 6 y `PopupAccessibilityTest` 1 de 1. Fallaron `CatalogFlowTest` ›
    mamaApareceEnMenosDe200Ms…, que midió [228, 318, 169] ms, `StageErrorPopupTest` › reintentar…, que agotó su
    espera de 5 s, y el `FontScaleTest` de «En reposo».
  - En `maki_x86_64_55in`, recién arrancado, `FontScaleTest` se cortó a las 4 pruebas y `CatalogScreenTest` no corrió.
- **De 09:44 a 10:00:**
  - En el moto g84 y en `maki_x86_64_55in`, `FontScaleTest` 17 de 17.
  - En `maki_x86_64_55in`, `CatalogScreenTest` › elDetalleMuestraReproducirComoBotonPrincipal… falló dos veces porque
    los botones quedaban bajo la barra de navegación, que Android aclara. Era un defecto de la prueba, corregido en
    `f2500ff`; la ejecución final da 21 de 21. Tras la primera, `adb` respondió «Failure calling service settings:
    Broken pipe».
  - En `maki_x86_64_api36`, recién arrancado, hubo 0 pruebas en tres clases. En la pasada siguiente, `FontScaleTest`
    se cortó a las 9 pruebas, `CatalogFlowTest` › reproducirMama… agotó su espera y `StageErrorPopupTest` ›
    reintentar… también.
- **De 10:09 a 10:20,** en `maki_x86_64_api36` arrancado en frío y esperado hasta asentarse: `StageErrorPopupTest` 2
  de 2 dos veces seguidas, `CatalogFlowTest` 7 de 7 dos veces seguidas y `FontScaleTest` 17 de 17. Los XML están en
  `C:/Users/david/AppData/Local/Temp/claude/c--Users-david-AndroidStudioProjects-maki-simi/523e7f9e-f2b9-4092-88c0-38bd602248ac/scratchpad/cert3/xml5`.
- **De 10:44 a 11:30, sobre `f4a293f`** (la batería de la tercera ronda):
  - 560 pruebas JVM, 0 fallos.
  - `:core:database`, 17 de 17 en los dos dispositivos.
  - En el moto g84, 214 pruebas, 0 fallos y la misma omitida.
  - En `maki_x86_64_api36` pasaron todas salvo dos. `StageErrorPopupTest` › laTarjeta… agotó su espera de 5 s, y falló
    una prueba de la 012 (`TranslateScreenTest`, borde del campo con el foco), que en la ejecución final pasa: 24 de 24.
  - Después el AVD desapareció («device 'emulator-5554' not found») y `maki_x86_64_55in` no corrió nada.

**Registro de la inestabilidad del emulador.** Ningún fallo de los atribuidos al emulador se dio en el moto g84 en
ninguna ejecución del día, y todos se repitieron y pasaron con el mismo código de producción. Se atribuyen al
emulador por tres causas:

- **Caídas del sistema del emulador.** Se ven en los mensajes de `adb` («Can't find service: package», «Transport
  endpoint is not connected», «Broken pipe», «device not found») y en clases con 0 pruebas o cortadas a la mitad.
- **El arranque en frío.** Los tiempos agotados y la medida de 200 ms fallaron recién arrancado el AVD. Las mismas
  clases pasaron dos veces seguidas una vez asentado.
- **El `./gradlew --stop` del verificador,** que cortó `CatalogFlowTest` en la ejecución final.

**Dos tiempos agotados que estas causas no explican.** Fueron estos:

- `StageErrorPopupTest` › laTarjeta… a las 11:11, sobre `f4a293f`.
- `StageErrorPopupTest` › reintentar… a las 17:51, en la ejecución final.

Las dos baterías anotan `maki_x86_64_api36` como «arrancado y asentado» al empezar, y la clase corrió entera, con sus
2 pruebas. La de las 17:51 llegó dos minutos después de la caída que dejó `MakiShadowsTest` sin pruebas. Entre medias,
`PopupAccessibilityTest` pasó. No se atribuyen al emulador: quedan sin explicar, solo en la observación abierta.

**Observación abierta.** `StageErrorPopupTest` › reintentarEnElTraductorRespondeConElToqueInyectadoPorElSistemaYRegistraRequestStatus
es intermitente solo en `maki_x86_64_api36`:

- Falló cuatro veces hoy, siempre con el tiempo agotado de 5 s: hacia la 01:23 en la suite completa de madrugada, y a
  las 09:27, 09:56 y 17:51.
- También falló el 2026-10-21 en `maki_x86_64_api36`, con el mismo mensaje: a las 18:33, hacia las 20:14 y a las 20:25.
  La de las 20:25 se ejecutó sola.
- Hoy pasó en las demás ejecuciones en que llegó a correr. Repetida en aislamiento con el AVD asentado, pasó 16 de 16
  con el código actual (y 8 de 8 con el de `96201e6`).
- Pasa igual con el código de `96201e6`, así que no hay indicio de que lo traiga un arreglo de hoy.
- No ha fallado nunca en el moto g84.
- La otra prueba de la clase, laTarjeta…, agotó su espera dos veces: hacia la 01:23, en la suite degradada, y a las
  11:11, sobre `f4a293f`. A las 01:30 se omitió por su supuesto. En las demás ejecuciones del AVD pasó.

La causa no está investigada.

**Observación sobre `:core:datastore`.** En los worktrees de los arreglos, `DataStoreUserPreferencesRepositoryTest` ›
«el estado de la cabecera se guarda y se lee» falló siempre con `IOException: Unable to rename
…user_preferences.preferences_pb.tmp`. Los agentes lo atribuyeron a `File.renameTo` en Windows. En el checkout
principal pasa: 567 y 568 pruebas JVM, 0 fallos. Ningún commit de hoy toca ese módulo.

**Corrección de lo que la primera versión de este documento decía de `suite-avd36-stageerror.xml`.** Lo leía como un
fallo real de la prueba en el código de `e329328` («la tarjeta, centrada a lo alto expected:<1089.0> but
was:<936.5>»). La reproducción de la segunda ronda lo refutó: ese XML es el de la mutación `stage-clamp-y`, que se
copió después de dos pasadas sin mutación con `failures="0"`. Desde entonces, laTarjeta… pasa sin omitirse en el AVD,
con XML guardado (xml5 y cert4). Véase H-15.

## 3. Cumplimiento de la constitución

Constitución 1.1.2, estado «Aprobado». Las enmiendas 1.1.1 y 1.1.2 se hicieron por delegación de David y estaban
pendientes de su revisión; David las aprobó el 2026-10-24.

| Principio | Cumple | Evidencia |
|-----------|--------|-----------|
| P1 — el dominio es Kotlin puro y los puertos viven en `:core:model` | sí | `audit_modules.py` → 21 módulos, 0 errores. `feature/catalog/domain` aplica `makisimi.jvm.library` y depende solo de `:core:model`, `:core:common` y `koin-core`. No hay ningún `import android.` ni `androidx.` en `feature/catalog/domain/src/main`, `core/common/src/main` ni `core/model/src/main` (búsqueda de hoy). `EngineWord` es `internal` en el dominio y Kotlin puro. `SearchNormalizer.searchText` y `searchQuery` están en `:core:common`, que solo usa el JDK, y `EngineAvailabilityMonitor` en `:core:model` |
| P2 — una feature no conoce a otra ni a ningún adaptador | sí | `audit_modules.py` y `check_forbidden_imports.py` → 0. El catálogo lee la disponibilidad por el puerto `EngineAvailabilityMonitor`, implementado `internal` en `:app`. «Usar en el traductor» y «Traducir “texto”» son el efecto `UseInTranslator`, que `:app` convierte en `TranslatorRoute` |
| P3 — Unity detrás de un puerto; la app compila sin él | sí | `check_forbidden_imports.py` → ningún `com.unity3d.*` fuera de `core/signavatar/`. Las 216 instrumentadas y las 568 JVM corren con el motor simulado o con fakes. Las reglas de A-25 copian las del motor, pero en una prueba y en `EngineWord`, sin depender de Unity. `:core:signavatar` cambió más de lo que decía la fila P3 del plan. Desde los ocho commits del arreglo de H-34 (de `c464d96` a `749ffe1`), las filas P3 de §10 y de §11 lo describen y atribuyen cada pieza a su commit (`refitFraming` y el parámetro `gateway` a `024abca`, `RefitOnResize` y el `checkNotNull` a `4f90767`), sin tocar el contrato del motor (observación 4, H-34, corregido). Desde `a7add0f`, en `core/signavatar` solo cambia el texto del KDoc de `UnityBackBridge.kt` |
| P4 — toda pantalla sigue el contrato MVI | sí | `CatalogViewModel(savedStateHandle, useCases)` recibe solo casos de uso y `SavedStateHandle`, con una única entrada, `onIntent`. `CatalogViewModelTest` pasa de 34 pruebas a 51 en las cuatro rondas, y cada arreglo de comportamiento del ViewModel trae la suya (A-23, A-25, A-27, A-33 y A-34). El origen que eligen las pantallas tiene prueba desde `6f3aad2`. `CatalogScreen` no tiene estado y se prueba con estados fijos |
| P5 — ningún valor visual escrito a mano fuera del sistema de diseño | sí | `check_design_tokens.py` → 0; desde `b1195cc` y `971f488` también detecta formas de Compose escritas a mano y sus alias. Lint sin errores. No hay `Color(0x`, `.dp`, `.sp`, `CircleShape` ni `RoundedCornerShape` en `feature/catalog/presentation/src/main` (búsqueda de hoy). `b629b80` cambió el `CircleShape` de la cara compacta por `MakiTheme.extendedShapes.pill` (012 H-18) |
| P6 — los fallos esperables son valores | sí | detekt sin errores y ningún `android.util.Log` en el catálogo ni en `:core:database`. `MIGRATION_1_2` y `MIGRATION_2_3` comparten `CatalogRebuildMigration`, que solo vacía tablas y no interpreta contenido. `oneDecimal` devuelve el formato anterior ante un valor que no es número, sin lanzar. `seedIfEmpty` y `replace` devuelven `AppResult`, y las excepciones se capturan con nombre |
| P7 — una sola fuente de versiones | sí | `check_versions.py` → 0. `git diff e329328 a7add0f -- gradle build-logic` está vacío y ningún `*.gradle.kts` cambia desde `96201e6`, así que `verification-metadata.xml` no cambia. El único cambio de compilación de las rondas es `testImplementation(libs.kotlinx.coroutines.test)` en `app` (`b643022`), del catálogo de versiones. `MakiDatabase` está en la versión 3, con `1.json`, `2.json` y `3.json` versionados |
| P8 — privacidad por defecto y mínimo privilegio | sí | `audit_security.py` → 246 archivos, 0 errores. No hay permisos nuevos. El texto buscado sigue sin llegar a analítica ni a registros: la consulta va a SQLite como parámetro enlazado y el evento lleva solo la longitud, y solo de una consulta asentada que busca (A-33, A-34). `EngineWord`, las migraciones y el monitor no registran nada. La variante con registros de la T50 escribía tipo, clase, glosa e índice, nunca el texto, y no se versionó. La regla de conservación de `407934f` (`signavatar_keep.xml`) la admite la enmienda 1.1.1 (`d9ba103`); la 003 no añade ninguna otra. La enmienda 1.1.2 (`6a00149`, el servicio de voz del sistema) es de la 006 y no toca el catálogo. `MainActivity` sigue bloqueada en vertical |
| P9 — la configuración viene del entorno y de la configuración remota | sí | `check_remote_config.py` → 0. La 003 no añade configuración. Arranque en modo avión: moto g84, `mockDevDebug`, datos borrados, en frío; «Avatar listo» a los 1913 ms y el catálogo con sus categorías y señas empaquetadas, sin red (sección 2). Se hizo sobre el código de `d9ba103`. Los arreglos posteriores (base 3, búsqueda, `EngineWord`, analítica) no añaden configuración ni red. Con `unityDevRelease` consta el arranque sin cierre tras `407934f`, con red |
| P10 — primero la especificación; historial con Conventional Commits | **no** (H-33: integración en `develop` sin PR; y H-20) | **Incumplido (H-33, bloqueante y abierto).** P10 dice que «`main` y `develop` solo reciben cambios por PR» (constitución, P10). La integración en `develop` es por push directo, sin PR: 314 commits hasta `749ffe1` (`git rev-list --count 749ffe1`) y ninguna fusión (`git rev-list --merges --count 749ffe1` → 0). Es la práctica de todo el proyecto, no solo de la 003: la 012 la recoge igual (el H-34 de su certificación), y la 001 y la 002 se certificaron con ella sin señalarla. Sigue así: `origin/develop` está en `c236817`, adonde llegó el 2026-10-22 a las 20:09 por push directo con los 24 commits de `09abb1e..c236817` (reflog de `origin/develop`), y solo `ceefa02` y `749ffe1` están únicamente en el `develop` local (`git rev-list --count origin/develop..749ffe1` → 2). Lo que P10 pide para CONFORME es la decisión de David: (a) integrar esos 2 commits por un PR, con el que versiona estas certificaciones, y decidir sobre el historial, H-20 incluido (la recomendada), o (b) enmendar P10 para el flujo de una sola persona (sección 5, H-33). **H-20 también incumple P10:** `74667a2` (A-23) y `fe5aa25` (A-24, base 2) llegaron sin `spec.md`, que entró en `96201e6`, unas tres horas y media después. Se aceptó como historia por delegación de David, con su aprobación del 2026-10-24, porque corregirlo exige reescribir `develop`. Consta en la fila P10 de §10 y en §11 del plan (`5d40361`). Como incumple un principio, esa aceptación no basta para CONFORME. **El resto de P10 se cumple:** `validate.py` → 0 errores. Hoy `spec.md`, `plan.md` y `tasks.md` describen el código (A-20 a A-34, las notas de D-04, D-05, D-08, D-09 y D-12, T42 a T65), también los cambios de `:core:signavatar` y cómo se prueban (H-34, mayor, corregido de `c464d96` a `749ffe1`). **Desde la segunda ronda, cada cambio viaja con su especificación:** `b128553`, `6b8121a`, `9f0580e`, `b0daef8`, `576e413`, `9d1d40c`, `d29c285`, `e2041ba` y `8c1870d` llevan `spec.md`, `plan.md` y `tasks.md` en el mismo commit que su código. `494691e` lleva `spec.md` y `plan.md` (su tarea, la T50, entra con `b128553`). `ea52133`, `6f3aad2` y `817da8a` (solo pruebas) llevan el plan y las tareas. Los ocho commits del arreglo de H-34 cambian `plan.md`, y el texto del KDoc de `UnityBackBridge.kt` viaja con el plan y las tareas en cada commit que lo toca (`75e2778`, `c236817`, `ceefa02` y `749ffe1`). Fuente: `git show --stat`; lo comprobaron también la tercera y la cuarta ronda. Todos los mensajes siguen Conventional Commits |

## 4. Verificación independiente

- **Quién verificó:** subagentes aislados, sin acceso a la conversación de implementación, en cuatro rondas: tres
  lentes en la primera, dos en la segunda y en la tercera, y un verificador en la cuarta. Cada hallazgo lo reprodujo o
  lo refutó después otro subagente antes de clasificarlo. Al final, seis subagentes revisaron por turno el arreglo de
  H-34 (abajo).
- **Qué recibió:**
  - `docs/constitution.md`, `specs/003-catalogo-de-senas/spec.md`, `specs/003-catalogo-de-senas/plan.md` y el código
    de la funcionalidad.
  - Los resultados de las ejecuciones en dispositivo del día y, desde la tercera ronda, las rutas de los XML guardados
    en el scratchpad. Los verificadores se apoyaron en ellos para lo que no podían ejecutar. Lo dicen ellos mismos:
    «me fié de los resultados de hoy en el commit e329328 que me pasaron» (1.ª ronda, lente 2) y «me fío de los
    resultados que cita el encargo y de los XML del scratchpad» (3.ª ronda, lente 2).
  - Desde la segunda ronda, también la lista de hallazgos de la anterior, para comprobar sus arreglos.
  - No recibió `tasks.md`, ni la conversación, ni este documento, ni la evidencia.

### Primera ronda (2026-10-22, de madrugada, sobre `e329328`)

Los tres verificadores dieron NO CONFORME.

**Lente 1: NO CONFORME (6 hallazgos: 1 mayor y 5 menores).**

- Hallazgo mayor: la búsqueda casaba a caballo de dos entradas de una seña. Con `dbc15dc9`, «no sé» encontraba
  `senos`, «lo sé» `facil` y «la escuela» `colegio`, y RF-006 no se disparaba. El fake buscaba entrada a entrada, así
  que ninguna prueba podía verlo (H-01).
- Menores: la espera `waitForIdle` tapada por el miembro (H-07); «0.8 s» con el sistema en inglés (H-03); el origen
  «lista» frente a `list` (H-06); «Acerca de» de RF-009 sin construir ni aclarar, que la reproducción subió a mayor
  (H-05); y `verbosSeDesplazaHastaElFinal` sin comprobar la última seña ni los saltos (H-08).
- Qué hizo: ejecutó `test lint detekt` (450 resultados JVM, 0 fallos), las herramientas de `tools/` y `validate.py`.
  Analizó el catálogo empaquetado y comprobó con `javap` que el miembro tapaba la extensión.
- Qué no pudo comprobar: no ejecutó instrumentadas porque el dispositivo estaba ocupado. Tampoco RNF-006, TalkBack,
  el motor real ni las compilaciones `unity*`.

**Lente 2: NO CONFORME (8 hallazgos: 1 mayor y 7 menores).**

- Hallazgo mayor: la disponibilidad del motor se calculaba por suscripción. Un `Failed` anterior a abrir el catálogo
  se perdía y el plazo de 15 s empezaba al abrirlo. Como la app arranca en el traductor, la franja decía «El avatar se
  está preparando» hasta 15 s, y con la cabecera compacta la tarjeta con «Reintentar» no se veía (H-02).
- Menores: la duración con la configuración regional y un redondeo desigual (H-03 y H-04); la búsqueda en una sola
  columna, con «frente cuerpo» y el cruce entre palabras (H-01 y H-17); la seña retirada en el detalle y la búsqueda
  que no seguía al catálogo (H-09); el origen (H-06); `restoreState` en el plan (H-12); «atrás» tras la X (H-10); y el
  icono de RNF-002 (H-13).
- Qué hizo: cinco pruebas JVM de reproducción, 119 pruebas de los módulos del catálogo en verde, `sync_catalog.py`
  contra el repositorio Unity y una simulación de la búsqueda en Python.
- Qué no pudo comprobar: nada en el dispositivo y nada con el motor real. Se fió de los resultados del día que le
  pasaron.
- Dejó dos sospechas sin reproducir:
  - Con una consulta larga sin resultados, la letra al 200 % y el teclado abierto, el botón «Traducir “…”» de RF-006
    puede quedar fuera de la vista o con alto cero. `MakiStateMessage` no se desplaza y va centrado en un `Box` de alto
    fijo.
  - Con el teclado abierto, desplazar hacia abajo puede volver a expandir la cabecera. En un teléfono bajo, el teclado
    podría tapar la franja.
- **Ninguna de las dos se ha reproducido ni descartado.** Ninguna prueba las cubre:
  - Las pruebas de «Traducir “…”» (`CatalogScreenTest`, `DockKeyboardTest` y `TranslatorAppendTest`) usan «xilofono»
    con la letra normal.
  - Ninguna prueba desliza la lista con el dedo con el teclado abierto. `CatalogFlowTest` ›
    conElTecladoAbiertoLaUltimaFilaDeLosResultadosSePulsa desplaza hasta el final por código.
  - Quien redacta este documento no ejecuta pruebas en dispositivo.
  - Quedan como comprobación pendiente (sección 6).

**Lente 3: NO CONFORME (6 hallazgos: 2 mayores y 4 menores).**

- Primer mayor: `StageErrorPopupTest` no tenía ninguna ejecución en la que la prueba de la tarjeta llegara a comprobar
  algo y pasara (H-15). Su reproducción lo confirmó como mayor con el XML de la mutación `stage-clamp-y`, sin saber
  que era de una mutación. La reproducción de la segunda ronda lo refutó.
- Segundo mayor: la prueba de «0,8 s» era tautológica (H-03).
- Menores: una aserción siempre verdadera en `SearchSignsUseCaseTest`, con el orden puesto por el fake (H-14 y H-19);
  el origen «lista», que su reproducción no confirmó (H-06); `ClearSearch` y «atrás» desde la búsqueda sin prueba
  (H-11); y `verbosSeDesplazaHastaElFinal` (H-08).
- Qué hizo: mutaciones con copias temporales y repeticiones sin caché de los módulos, que fueron estables.
- Qué no pudo comprobar:
  - No ejecutó instrumentadas, así que no reprodujo en el dispositivo el fallo de `StageErrorPopupTest` ni «0.8 s».
  - No pudo comprobar que «las siete clases pasaron una a una» tras el arranque en frío del AVD: solo encontró el XML
    de `StageErrorPopupTest`, y fallaba.
  - Tampoco comprobó en el dispositivo los 200 ms de la búsqueda, RNF-006 (15 fps sin negro) ni TalkBack.
  - No probó el flavor `unity`, ni que `mock` compile sin `core/unity/unityLibrary`.
  - No repitió `./gradlew -p build-logic test` ni revisó el manifiesto fusionado de release.

### Segunda ronda (2026-10-22, sobre `d9ba103` y `96201e6`)

Revisaron los arreglos de la primera ronda. Se copian sus conclusiones sin suavizarlas.

**Lente 1: NO CONFORME.** Leyó la constitución, `spec.md` y `plan.md` completos. Revisó uno a uno los diffs de
`74667a2`, `e896ee6`, `fe5aa25`, `b643022`, `0cbb768`, `1f3d2ed`, `eaffc65`, `b78048c`, `608909d`, `9d8828d`,
`d9ba103`, `2e6aef7` y `407934f`, y el código actual.

Lo que dio por corregido:

- **Búsqueda:** «Con la columna antigua, unida por espacios, CatalogEntitiesTest fallaría […]. El separador U+0301 no
  puede aparecer en ningún texto normalizado»; la migración tiene prueba.
- **Espera de la reproducción:** `waitForPlaybackIdle`, usado en los tres sitios.
- **Coma decimal:** las pruebas «fallarían con `Locale.getDefault`».
- **Origen:** resuelto con A-21.
- **«Acerca de»:** A-20 lo pasa a 005 RF-004, «que lo recoge».
- **Verbos:** la última seña y el informe del compilador.
- **Disponibilidad del motor:** «Un fallo antes de que nadie observe no se pierde» y «el plazo cuenta desde el
  arranque» fallarían con el cálculo por suscripción. Comprobó además que ningún gateway emite `Failed` inocuos antes
  de `ready`.
- **Seña retirada, búsqueda repetida y «atrás» tras la X:** por razonamiento, las seis pruebas nuevas fallan con el
  ViewModel anterior.
- **Notas del plan:** la de `restoreState` y A-22.
- **Pruebas de P4:** `ClearSearch` y «atrás».
- **Aserción siempre verdadera:** quitada, aunque queda la debilidad de H-19.
- **StageErrorPopupTest:** «sin corregir».

Comprobó que `2e6aef7`, `608909d`, `407934f` y `d9ba103` no rompen nada de la 003.

Ejecutó `./gradlew test lint detekt` (BUILD SUCCESSFUL; 522 casos JVM en los XML de todas las variantes, 0 fallos),
`tools/check_*.py` (0), `validate.py` (0 errores) y las dos auditorías (0 errores). Escribió tres pruebas temporales
que confirmaron H-17, H-19 y H-18, y las borró después.

Lo que no pudo comprobar:

- Ninguna instrumentada, porque no tenía dispositivo. Por eso no pudo ver `StageErrorPopupTest` en el AVD: no había XML
  posterior a las correcciones.
- La carrera de la siembra con Room en un dispositivo.
- Si Android restaura un detalle tras actualizar la app.
- P9, RNF-006, TalkBack, el flavor `unity` y el release.
- La existencia de la delegación de David.

Hallazgos:

- `StageErrorPopupTest` «sigue sin arreglar o, como mínimo, sin demostrar» (mayor; la reproducción lo refutó: H-15).
- Buscar «frente cuerpo» no encuentra la seña que se muestra con ese título (menor: H-17).
- La carrera de la siembra con un detalle restaurado (menor: H-18).
- `SearchSignsUseCaseTest` sigue sin demostrar el orden (menor: H-19).
- P10: «Los cambios de comportamiento y de datos llegaron sin la especificación» (menor: H-20).
- La delegación no se puede comprobar desde el repositorio (menor; la reproducción lo descartó: H-21).

**Lente 2: NO CONFORME.** Leyó la constitución 1.1.1, `spec.md` completa con A-01 a A-24 y `plan.md`. Revisó el
adaptador de Room, la migración, `SyncCatalogUseCase`, los casos de uso, `CatalogViewModel` completo, la interfaz con
sus textos, el monitor y los gateways. Ejecutó `sync_catalog.py` (salida 0 con `dbc15dc9`; el catálogo empaquetado es
idéntico al de Unity, 81 855 B) y contrastó el catálogo con el analizador y el lematizador del motor en
Rimaq (`SignTextParser.cs`, `SpanishLemmatizer.cs`, `SignLibrary.cs` y sus pruebas EditMode). Ejecutó
`./gradlew test lint detekt` (salida 0), las cuatro comprobaciones de `tools/`, `audit_modules` (21 módulos, 0
errores) y `validate.py` (0 errores).

Lo que no pudo comprobar:

- Nada con `adb`: RF-014 a RF-016 en el dispositivo, RNF-006, TalkBack, los 200 ms medidos, P9 y el informe del
  compilador. Para todo eso se basó en los resultados que le pasaron.
- El hallazgo del motor sale de leer el código C#, no de verlo con `unityDevDebug`.

Hallazgos:

- **Mayor (H-16):** «Con el motor real, 7 de las 859 señas del catálogo dbc15dc9 no se signan al pulsar
  “Reproducir”»: `el`, `tu`, `si`, `que` y `te` se deletrean; `como` se resuelve como `comer`; `frente_cuerpo` signa
  `delante` y luego `cuerpo`. Mientras tanto, la fila dice «Reproduciendo». «Ni la spec ni el plan recogen la
  limitación»; la reproducción precisa que el plan sí lo recoge, en términos generales.
- **Menor (H-17):** «frente cuerpo» y las 17 palabras con `_` («pasta dental» no encuentra `dentifrico`). La
  reproducción no lo confirmó como incumplimiento.
- **Menor (H-22):** ninguna prueba comprueba los orígenes `detail` del detalle y `list` de los resultados.

### Tercera ronda (2026-10-22, sobre `09abb1e`)

Revisaron los arreglos de la segunda ronda (`5ed4443..09abb1e`). Los dos verificadores dieron CONFORME, cada uno con
cuatro hallazgos menores. Se copian sus conclusiones sin suavizarlas.

**Lente 1: CONFORME (4 menores).**

Revisó cada commit de la 003 del rango (`b128553`, `494691e`, `6b8121a`, `9f0580e`, `b0daef8`, `ea52133`, `6f3aad2`,
`576e413` y `f4a293f`) y los de la 012 que tocan el catálogo (`3a5ef0f` y `b629b80`). Lo que dio por bueno:

- **P10:** «en todos los commits de comportamiento, spec.md y plan.md cambian en el mismo commit que el código».
- **A-25 (H-16):**
  - Comparó `EngineWord` con `SpanishLemmatizer.cs`, `SignTextParser.IsSeparator`, `SignVocabulary.Separators` y
    `SignLibrary.Register`.
  - Simuló el índice del motor: «solo `frente_cuerpo` no llega a su seña. No hay claves compartidas».
  - Las pruebas nuevas «fallarían sin el arreglo».
- **A-26 (H-17):** «el adaptador y el fake, que usan la misma consulta», el escape LIKE, `MIGRATION_2_3` y las 19
  entradas con «_» de 18 señas.
- **A-27 (H-18):** la lectura nueva «es correcta con Room, que confirma la transacción antes de avisar del cambio», y
  la prueba con `SeparateQueriesRepository` falla sin el arreglo.
- **A-28 (H-04):** «Las 63 duraciones de dos decimales del catálogo son todas x,x5».
- **A-29, H-19 y H-22:** corregidos. Las pruebas de orden «ahora fallan si se quita el orden», y el origen «se
  comprueba con literales en el mapeador, en el ViewModel y en la pantalla».
- **StageErrorPopupTest:** «en `maki_x86_64_api36`, sus dos pruebas se ejecutan con skipped=0 y pasan».

Ejecutó `./gradlew test lint detekt --continue` (BUILD SUCCESSFUL), `validate.py --feature 003` (0 errores),
`check_design_tokens.py`, `check_forbidden_imports.py` y `audit_modules.py`, todos limpios. Escribió una prueba JVM
temporal que demostró su hallazgo 1 y la borró.

Lo que no pudo comprobar:

- Ninguna ejecución en dispositivo: ni `RoomSignCatalogRepositoryTest`, ni la migración 2→3, ni las pruebas nuevas de
  `CatalogScreenTest`, ni la T50 con Unity.
- No leyó `tasks.md`, `verification.md` ni `evidencia.md`.
- «Ninguna prueba instrumentada comprueba en ART el redondeo de A-28».
- El seguimiento de `frente_cuerpo` «no deja rastro en la documentación» de Rimaq; no pudo mirar sus
  issues porque no hay `gh`.
- No compiló cada commit intermedio por separado.

Hallazgos: el mínimo de la búsqueda contado antes de leer el `_` (H-23), la prueba del catálogo empaquetado que no ve
una clave compartida (H-24), H-20 sin la salvedad en el plan (H-25) y A-29 sin trazar en los resúmenes del plan (H-26).

**Lente 2: CONFORME (4 menores).**

- Revisó el código del rango y el resto de la funcionalidad, desde `EngineWord` hasta `AnalyticsEventMapper`, y las
  migraciones 1→2→3.
- Comparó las reglas de `EngineWord` y de `PackagedCatalogPlaybackTest` con las fuentes de Rimaq, en su
  versión de hoy.
- Escribió un simulador del motor con esas fuentes, que reproduce la versión `dbc15dc9`. Con él confirmó «que A-25 es
  correcta para las 859 señas (salvo frente_cuerpo) y que no hay claves compartidas», y encontró sus hallazgos 1 y 2.
- Comprobó que `catalog.json` es idéntico byte a byte al de Unity (81 855 bytes) y que los recuentos de los escenarios
  cuadran.
- Comprobó P10 commit a commit.
- Pasaron `./gradlew test lint detekt`, las cuatro comprobaciones de `tools/`, `audit_modules` (21 módulos, 0
  errores), `audit_security` (0), `validate.py` (0) y `tools/tests` (33 OK).

Lo que no pudo comprobar:

- Nada en dispositivos: ni las instrumentadas, ni la grabación de RNF-006, ni TalkBack, ni el rendimiento en el moto
  g84.
- «Los hallazgos 1 y 2 sobre el motor salen de simular las fuentes C# de Rimaq […], no de una ejecución
  con unityDevDebug».
- No revisó a fondo `HeaderMetrics`, `AvatarHeader` ni `AvatarHost`.

Hallazgos: el aviso de RF-006 promete un deletreo que el motor no hace (H-27), las palabras con guion bajo que la fila
y el detalle muestran y que el motor no alcanza (H-28), el mínimo de la búsqueda (H-23, la misma que la lente 1) y la
prueba del catálogo empaquetado (H-24, la misma).

**La revisión de los arreglos de la tercera ronda** (otro subagente, antes de llevarlos a `develop`) encontró que el
evento de búsqueda seguía contando el mínimo como antes. Lo corrigió con A-33 en `e2041ba` (H-23) y llevó el caso
límite de §6 a A-25 y A-32 en `55875a9`.

### Cuarta ronda (2026-10-22, sobre el árbol de `55875a9`)

Un verificador por funcionalidad revisó los 13 commits de `09abb1e..55875a9`, en particular los seis de la 003
(`9d1d40c`, `817da8a`, `d29c285`, `5d40361`, `e2041ba` y `55875a9`, que entonces tenían otro hash). Cuatro subagentes
reprodujeron después sus hallazgos.

**Verificador de la 003: CONFORME (4 menores).** Se copia su conclusión sin suavizarla.

Estado de cada hallazgo de la tercera ronda:

1. «A-30, mínimo contado en searchQuery: arreglado». La mutación de `searches` hace fallar `SearchSignsUseCaseTest` y
   `CatalogViewModelTest`.
2. «Clave compartida entre dos señas: arreglado». Añadir «Mamá» a `comer` en una copia hace fallar la prueba nueva con
   «mama»: family/mama, verbs/comer.
3. «H-20: aceptado con su motivo en la fila P10 de §10 y en §11, por delegación y pendiente de revisión».
4. «A-29: trazado en la cabecera, en §3, en la fila P10 y en §11».
5. «Aviso de RF-006 (A-31): cambiado en strings.xml y en el literal de CatalogScreenTest», y el aviso nuevo es más
   corto que el anterior.
6. «Palabras con guion bajo (A-32): aceptado con su motivo en spec, plan §8 y §11 y en el caso límite».
7. «A-33: arreglado». La mutación del filtro hace fallar la prueba nueva con [2, 2, 3, 3] en lugar de [3].

Comprobó también:

- P10 commit a commit.
- Los recuentos contra `catalog.json`: 20 categorías, 859 señas, A-25, A-26, A-32, A-28 y «ninguna clave compartida,
  sobre 2 477 claves».
- Que los hashes citados en `spec.md` y `plan.md` están en `develop`.

En una copia de HEAD, `./gradlew test lint detekt --continue` dio BUILD SUCCESSFUL: 526 pruebas JVM, 0 fallos y 3
omitidas; `PackagedCatalogPlaybackTest` 3 de 3, `SearchSignsUseCaseTest` 4 de 4 y `CatalogViewModelTest` 50 de 50.
Pasaron también `validate.py`, las comprobaciones de `tools/` y `tools/tests` (36 OK).

Lo que no pudo comprobar:

- Nada en dispositivos.
- Con `unityDevDebug`, que «quiero» o «pasta dental» se comporten como dicen A-31 y A-32.
- No leyó `tasks.md`, `verification.md` ni `evidencia.md`.
- No compiló cada commit intermedio por separado.

Hallazgos: H-29 (refutado), H-30, H-31 y H-32.

**Verificador de la 012: CONFORME (4 menores),** ninguno sobre código del catálogo. Al limpiar su copia ejecutó
`./gradlew --stop`, que cortó la clase `CatalogFlowTest` de la ejecución final (sección 2).

### Primera revisión del arreglo de H-34 (2026-10-22, sobre `771247d`)

- **Quién:** un subagente independiente.
- **Qué revisó:** `c464d96` y `771247d` frente al código de `core/signavatar/` y de `app/src/unity`, frente a
  `spec.md` y frente al plan de la 012 y a la constitución.
- **Qué comprobó y dio por bueno:**
  - Los commits de la 003 en `core/signavatar/` son `7ce3f84`, `5227dfc`, `024abca` y `4f90767`. `407934f` y
    `d9ba103` son de la 012: lo confirman el P3 del plan de la 012 y la constitución 1.1.1. Otros dos commits que tocan
    ese módulo solo están en la rama `spike/avatar-flotante` y en una rama de respaldo, no en `develop`.
  - La fila P3 de §10 es correcta.
  - Los cuatro nombres de prueba citados existen tal cual en el código, y no queda ningún nombre antiguo.
  - `validate.py --feature 003`: 0 errores.
- **Resultado, copiado sin suavizarlo:** «No está corregido. Las dos pruebas renombradas y la atribución de
  '407934f' a la 012 están bien, pero quedan estos huecos y afirmaciones inexactas en
  'specs/003-catalogo-de-senas/plan.md'». Las líneas son las del plan en `771247d`:
  1. §2 (línea 45) no nombra el reajuste del encuadre ni `UnitySignAvatarGateway`, aunque el mensaje de `c464d96` dice
     que sí.
  2. §3 (línea 103) no recoge el cambio de firma de `UnityAvatarView`: recibe `gateway: SignAvatarGateway` desde
     `024abca` y falla con `checkNotNull` si no es `UnitySignAvatarGateway` desde `4f90767`. El plan no nombra en
     ningún sitio `app/src/unity/kotlin/com/makisimi/app/engine/EngineBindings.kt` (`024abca`), que le pasa
     `koinInject<SignAvatarGateway>()`.
  3. §3 (línea 106) dice que `UnityPlayerHolder` y `UnityEngineModule` «instalan UnityBackBridge por Activity».
     `UnityEngineModule` no instala nada: registra `WindowUnityBackBridgeFactory` y se lo pasa a `UnityPlayerHolder`.
  4. El árbol de §3 no lista los archivos de prueba, aunque el resto del árbol sí lo hace y el mensaje de `771247d`
     dice que lista cada archivo: `FakeUnityBackBridge.kt` (nuevo, `5227dfc`), `UnityPlayerHolderTest.kt`
     (`5227dfc`), `UnitySignAvatarGatewayTest.kt` (`024abca`) y `RefitOnResizeTest.kt` (nuevo, `4f90767`).
  5. §3 (línea 104) cita RF-006 para «Atrás», y RF-006 es «Sin resultados». Lo que el puente hace posible es el
     `BackHandler` del catálogo (D-09; RF-016) y cerrar el teclado (RF-015 y el caso límite «teclado de búsqueda»).
  6. Ninguna fila de §4 traza `UnityBackBridge`, y sus dos pruebas de `UnityPlayerHolderTest` («instala un puente de
     atras por Activity y retira el anterior» y «al destruirse la Activity retira el puente aunque el reproductor siga
     vivo») no se citan en ningún sitio.
  7. La fila RF-016 de §4 (línea 216) cita `UnitySignAvatarGatewayTest` y `RefitOnResizeTest`, pero no nombra lo que
     prueban: que `UnityAvatarView` pide `refitFraming()` al cambiar de tamaño con la cadencia de `RefitOnResize`.
  8. La fila P3 de §11 (línea 874) no nombra `RefitOnResize`, el reencuadre de `UnityAvatarView` ni
     `UnityEngineModule`, ni dice que `407934f` es de la 012.
  9. Las filas de las líneas 769 y 874 llaman «H-34» al hallazgo, y en el plan «H-34» ya es un hallazgo de la tercera
     auditoría (cabecera, línea 7, y §11, línea 805). Propone «hallazgo H-34 de la certificación del 2026-10-22».
     Además, esta revisión no tiene línea «Revisada tras…» en la cabecera ni párrafo propio en §11, como las rondas
     anteriores.
  10. Fuera de las secciones pedidas, y de antes de estos commits: la lista de pruebas JVM de §9 (líneas 727 a 742) no
      incluye `:core:signavatar`, y la línea 750 pone `UnitySignAvatarGatewayTest`, que es JVM, entre las de
      dispositivo.
- **Cómo se clasificó:** lo que dio por bueno (los nombres de §4, la fila P3 de §10 y la atribución de `407934f`)
  quedó corregido, y lo demás no. Ninguno de los diez puntos toca el código. H-34 quedó **corregido en parte**.
- **Qué se hizo:** `4ee61fc` corrige los diez puntos en `plan.md` y amplía el «Hecho cuando» de la T65 en `tasks.md`.
  Sus nombres de prueba se buscaron con `git grep -F`, y `validate.py --feature 003` dio 0 errores y 0 avisos.

### Segunda revisión del arreglo de H-34 (2026-10-22, sobre `4ee61fc`)

- **Quién:** otro subagente independiente.
- **Qué revisó:** `4ee61fc` frente al código de `7ce3f84`, `5227dfc`, `024abca` y `4f90767`, y frente a `plan.md`.
- **Qué comprobó y dio por bueno:**
  - Todos los nombres de prueba citados existen tal cual (`git grep -F`).
  - `UnitySignAvatarGatewayTest` corre en la JVM.
  - `validate.py --feature 003`: 0 errores y 0 avisos.
  - §2 y las líneas 104 a 110 y 155 de §3 cuadran con el código de esos cuatro commits.
- **Resultado, copiado sin suavizarlo:** «No está corregido». Las líneas son las del plan en `4ee61fc`; todos los
  puntos están en `plan.md` salvo el 6:
  1. **Líneas 105, 220 y 763 a 764 (mayor): se afirma una cobertura de pruebas que no existe.**
     - `WindowUnityBackBridge` no tiene ninguna prueba automática: ni el registro con `PRIORITY_OVERLAY`, ni el cierre
       del teclado, ni `onBackPressed`.
     - `UnityPlayerHolderTest` lo sustituye por `FakeUnityBackBridge` y solo prueba que el holder instala y retira el
       puente.
     - Las instrumentadas usan el flavor `mock`, así que tampoco lo cubren.
     - Aun así, la línea 105 da como «Prueba» `UnityPlayerHolderTest`. La columna «Prueba que lo demuestra» de RF-016
       (línea 220) solo cita esas dos pruebas para «con el motor real, «Atrás» llega al `BackHandler`…». La lista manual
       de §9 no menciona «Atrás».
     - Propone decir en la línea 105 que `WindowUnityBackBridge` no tiene prueba automática y se comprueba a mano con
       `unityDevDebug` en el moto g84 (§9). En la línea 220, añadir tras las dos pruebas de `UnityPlayerHolderTest` «(el
       ciclo de instalar y retirar, con un puente falso)» y la comprobación manual: «Atrás» cierra el teclado de la
       búsqueda y vuelve del detalle a la lista. En §9, añadir «Atrás» con el motor real a la lista manual.
  2. **Línea 773, fila P3 de §10: atribución inexacta e incompleta frente a §11.**
     - «(`RefitOnResize`, `024abca` y `4f90767`)» atribuye `RefitOnResize` a `024abca`, pero nace en `4f90767`.
       `024abca` trajo `UnitySignAvatarGateway.refitFraming` y la firma nueva de `UnityAvatarView`.
     - La fila no nombra ninguna de las dos cosas, y la fila P3 de §11 (línea 880) sí.
     - Propone: «el reajuste del encuadre al cambiar el visor (`UnitySignAvatarGateway.refitFraming` y el parámetro
       `gateway` de `UnityAvatarView`, `024abca`; su cadencia, `RefitOnResize`, y el `checkNotNull`, `4f90767`)».
  3. **Líneas 12 y 773: la aclaración sobre el número H-34 confunde en lugar de aclarar.**
     - La línea 12 dice «que no es el H-34 de la tercera auditoría». Pero la línea 4 llama «las tres auditorías del
       2026-10-20» a la serie E-01 a E-39, que no tiene ningún H-34.
     - La línea 773 dice «(no el H-34 de la tercera ronda de §11)». Pero §11 tiene a la vez «Tercera ronda
       (2026-10-19)» y «Revisión tras la tercera ronda de la certificación (2026-10-22)», que es la misma
       certificación.
     - Propone poner en las dos «(no el H-34 de la tercera ronda de las auditorías del 2026-10-19, «la ventana consume
       los toques», §11)». La línea 874 ya está bien.
  4. **Línea 66, árbol de §3: `docs/unity.md` está descrito a medias.** Solo dice «la superficie vuelve encima; el
     escenario pide fondo transparente». `024abca` y `4f90767` le añadieron el párrafo del reencuadre (`refitFraming`,
     100 ms y 300 ms, `RefitOnResize`), y `40f2271` (003, T30), la fila «Atrás» con `UnityBackBridge`.
  5. **Línea 12 (cosmético): falta el número de versión.** Las demás cabeceras de revisión lo llevan («novena
     versión», o el ordinal que corresponda).
  6. **Fuera del plan (opcional, un cambio cosmético de comentario):** el KDoc de `UnityBackBridge.kt` (línea 10) dice
     «(003 RF-006; corrección de la certificación)» y ahora contradice al plan. Propone «(003 D-09, RF-015 y RF-016;
     hallado al probar RF-006 en la certificación)».
- **Lo que comprobó quien redacta este documento:**
  - Los cinco puntos del plan existen en `4ee61fc`, en las líneas citadas.
  - `WindowUnityBackBridge` solo aparece en `UnityBackBridge.kt`, `UnityEngineModule.kt`, `UnityPlayerHolder.kt` y en
    los dos documentos de la 003. `core/signavatar` no tiene pruebas instrumentadas.
  - `RefitOnResize.kt` y `RefitOnResizeTest.kt` nacen en `4f90767`. `024abca` cambia `UnityAvatarView.kt`,
    `UnitySignAvatarGateway.kt`, `EngineBindings.kt` y `docs/unity.md`.
  - La fila «Atrás» de `docs/unity.md` entra en `40f2271`.
  - El KDoc dice lo que cita el punto 6.
  - Para el punto 1 hay una comprobación a mano con el motor real que el plan podría citar: la T30 de
    [evidencia.md](evidencia.md) («Problemas encontrados y corregidos», registro 22:49:15). Desde Familia, «atrás»
    vuelve a las categorías y, con el teclado abierto, lo cierra. No consta la vuelta del detalle a la lista con el
    motor real.
- **Cómo se clasifica:** la segunda revisión no vuelve a señalar ninguno de los diez huecos tal como estaba. Dos de
  sus puntos nacen de cómo se corrigieron: el 1 (la prueba del puente que citan ahora §3 y §4) y el 3 (la aclaración
  del número H-34). Ninguno de los cinco puntos del plan toca el código, y H-34 siguió **corregido en parte**. El punto
  6 era opcional. `75e2778` corrige los seis.

### Tercera a sexta revisión del arreglo de H-34 (2026-10-22, sobre `75e2778`, `731efa2`, `c236817` y `ceefa02`)

- **Quién y qué revisó:** cuatro subagentes independientes más, uno tras otro. Cada uno revisó el último commit del
  arreglo frente al código de `core/signavatar/` y de `app/src/unity`, a git, a `plan.md` y a `evidencia.md`. El commit
  siguiente aplicó lo que encontró, después de comprobarlo.
- **Resultados, en breve:**
  - **Tercera, sobre `75e2778`:** el plan citaba como evidencia manual de «Atrás» la sección «Revisión de H-34» de
    `evidencia.md`, que con sus `evidencia/h34-*` solo estaba en el árbol de trabajo. Lo demás, exacto. `731efa2` la
    versiona.
  - **Cuarta, sobre `731efa2`:** dos puntos. En esa sección solo el guion era un enlace, y el KDoc de
    `UnityBackBridge` situaba el fallo en la certificación, cuando apareció en la T30 (2026-10-19). Los corrige
    `c236817`.
  - **Quinta, sobre `c236817`:** «Quedan tres inexactitudes u omisiones materiales»: el hallazgo del puente citaba
    RF-006, que la T30 no probó; `UnityAvatarView` (el listener de reencuadre, el `checkNotNull` y `setZOrderOnTop`)
    no tiene prueba automática y el plan no lo decía; y el reencuadre sirve también a RF-014 y A-12, que la fila RF-014
    no trazaba. Los corrige `ceefa02`.
  - **Sexta, sobre `ceefa02`:** dos puntos «falsos o sin respaldo». El KDoc de `UnityBackBridge` afirmaba sin
    respaldo que por debajo de API 33 «el reproductor no intercepta nada»: allí no registra ningún callback, pero su
    vista tiene el foco y recibe «Atrás» como tecla. Y el plan no decía que «Atrás» con el motor real por debajo de
    API 33 no lo comprueba nada. Los aplica `749ffe1`, en el KDoc, en el árbol de §3, en la lista manual de §9, en §11
    y en la T65. Dio por exacto lo demás: §2, el árbol de §3, los nombres de prueba de `:core:signavatar`, las filas P3
    de §10 y §11, la sección «Revisión de H-34» con su guion y la fase 5.
- **Mejoras opcionales de la sexta, no aplicadas** (sus puntos 3 a 7, con las líneas del plan en `ceefa02`, que
  `749ffe1` no mueve):
  - 3: la línea 105 atribuye solo a la T30 la vuelta de Familia a las categorías y el cierre del teclado, que la
    revisión de H-34 volvió a comprobar con la cabecera actual.
  - 4: la fila RF-016 cita de `fase6-11` a `fase6-15` y describe cuatro encuadres, sin la cara al volver compacta.
  - 5: «manual» para el `checkNotNull` (líneas 12 y 220) da a entender que se comprueba a mano; solo se ve que con el
    motor real no falla.
  - 6: el paréntesis de la cabecera omite `setZOrderOnTop`.
  - 7: la línea 104 no dice que `7ce3f84` quitó `setZOrderMediaOverlay(true)` ni que el formato translúcido venía de
    la 002.
- **Evidencia manual nueva:** «Revisión de H-34» en [evidencia.md](evidencia.md), en git desde `731efa2`. Con el motor
  real (`unityDevDebug`, moto g84), «Atrás» vuelve del detalle a la lista y de la lista a las categorías, y cierra el
  teclado de la búsqueda. Guion y capturas: `evidencia/h34-*`.
- **Lo que comprobó quien redacta este documento:**
  - `749ffe1` aplica los dos puntos de la sexta revisión en esos cinco sitios.
  - Las mejoras 3 a 7 siguen sin aplicar en `749ffe1`.
  - `core/unity/unityLibrary` solo trae `arm64-v8a`.
  - En `core/signavatar`, `a7add0f..749ffe1` solo cambia líneas del KDoc.
  - `749ffe1` no pasó por otra revisión independiente.
- **Cómo se clasifica:** H-34 queda **corregido**. Cada revisión del arreglo encontró algo que el commit siguiente
  aplicó, y la sexta solo deja mejoras que su autor dio por opcionales y que no cuentan para el estado.

## 5. Hallazgos

Cada fila agrupa los hallazgos de varias lentes o rondas que describen el mismo defecto. La columna «Gravedad» da la
que le puso el verificador y, con una flecha, la de la reproducción cuando difiere. Los commits citados están en
`develop` (comprobado con `git merge-base --is-ancestor` con `749ffe1`, en el develop local). Todos están también en
`origin/develop`, que está en `c236817`, salvo `ceefa02` y `749ffe1`.

Una aclaración o una aceptación decidida por delegación de David lo dice en su estado; las de un hallazgo mayor solo
las puede dar David, así que constan como «aceptado por delegación de David, pendiente de su revisión».

| ID | Gravedad | Descripción | Estado |
|----|----------|-------------|--------|
| H-01 | mayor | **Búsqueda a caballo de dos entradas** (1.ª ronda: lente 1 n.º 1, mayor; lente 2 n.º 3, segundo efecto, menor). La columna `normalized` unía la glosa y las palabras con un espacio, y `LIKE '%q%'` casaba entre dos entradas. Con `dbc15dc9`, «no sé» encontraba `senos`, «lo sé» `facil`, «la escuela» `colegio` y «a m» devolvía 36 señas. Se rompía RF-005 y desaparecían el aviso y «Traducir» de RF-006. El fake buscaba entrada a entrada | corregido en `fe5aa25` (T44, A-24). `SearchNormalizer.searchText` une las entradas con U+0301, que `normalize` quita siempre, y la base pasa a la versión 2. `CatalogEntitiesTest` fallaba 2 de 2 antes del arreglo. Pruebas: `SearchNormalizerTest`, `CatalogEntitiesTest`, `FakesTest`, `RoomSignCatalogRepositoryTest` y `MakiDatabaseMigrationTest`; 17 de 17 en los dos dispositivos. La comprobación a mano de la T44 sobre una base de la versión 1 se hizo en la T56. La segunda ronda lo da por corregido |
| H-02 | mayor | **Disponibilidad del motor por suscripción** (1.ª ronda: lente 2 n.º 1). Un `Failed` anterior a abrir el catálogo se perdía y el plazo de 15 s empezaba al abrirlo | corregido en `b643022` (T45, D-12 revisada). Pruebas: `GatewayEngineAvailabilityMonitorTest` (7 casos; los 7 fallaban con un stub), `CatalogViewModelTest` › un fallo del motor antes de abrir el catálogo se ve en el acto, `KoinGraphTest` y `CatalogEngineStatesTest` › siElMotorCaeAntesDeAbrirElCatalogo… (7 de 7 en los dos dispositivos). La segunda ronda lo da por corregido |
| H-03 | mayor | **«0,8 s» con la configuración regional y prueba tautológica** (1.ª ronda: lente 1 n.º 3, menor; lente 2 n.º 2, menor; lente 3 n.º 2, mayor) | corregido en `0cbb768` (T46). Pruebas: `CatalogUiMappingTest` › la duración lleva coma decimal… (antes, `expected:<0[,]8> but was:<0[.]8>`); `CatalogScreenTest` con el literal «0,8 s» y conElSistemaEnInglesLaDuracionSigueConComaDecimal. La segunda ronda lo da por corregido |
| H-04 | menor | **Redondeo desigual de las duraciones con dos decimales** (1.ª ronda: lente 2 n.º 2, parte). 63 de las 859 duraciones tienen dos decimales; al redondear el `Float`, 0,55 y 0,65 daban «0,6» y 1,55 daba «1,5» | corregido en `b0daef8` (T53, A-28 por delegación, con la aprobación de David del 2026-10-24). `CatalogUiMappingTest` › la duración con dos decimales redondea la mitad hacia arriba como se lee en el catálogo (antes, `expected:<0,[7]> but was:<0,[6]>`). La tercera ronda lo da por corregido |
| H-05 | menor → mayor | **«Acerca de» de RF-009 sin construir ni aclarar** (1.ª ronda: lente 1 n.º 5). El marcador de Ajustes solo mostraba la versión de la app | resuelto en la especificación con A-20 (`eaffc65`, T48): RF-009 comprueba la versión guardada y «Acerca de» pasa a 005 RF-004. **Aceptado por delegación de David, con su aprobación del 2026-10-24.** La segunda ronda lo da por resuelto |
| H-06 | menor | **Origen «lista» frente a `list`** (1.ª ronda: lente 1 n.º 4 y lente 2 n.º 5, confirmados; lente 3 n.º 4, no confirmado) | corregido en la especificación con A-21 (`eaffc65`), por delegación, con la aprobación de David del 2026-10-24. Las pruebas con literales llegaron con H-22 |
| H-07 | menor | **`waitForIdle` tapado por el miembro** (1.ª ronda: lente 1 n.º 2). `reproducirMamaResaltaLaFilaYLaLiberaAlTerminar` no afirmaba la liberación | corregido en `1f3d2ed` (T47) con `waitForPlaybackIdle` |
| H-08 | menor | **`verbosSeDesplazaHastaElFinal` débil y «sin saltos» sin prueba** (1.ª ronda: lente 1 n.º 6 y lente 3 n.º 6) | corregido en `1f3d2ed` (T47): la prueba afirma que se ve el botón de la seña 130. «Sin saltos» lo cubren el informe del compilador y el pliegue medido fotograma a fotograma. La segunda ronda lo acepta |
| H-09 | menor | **Seña retirada en el detalle abierto y búsqueda que no seguía al catálogo** (1.ª ronda: lente 2 n.º 4) | corregido en `74667a2` (T42, A-23 por delegación, con la aprobación de David del 2026-10-24). Cinco pruebas de `CatalogViewModelTest` que fallaban antes del arreglo |
| H-10 | menor | **«Atrás» a una búsqueda vacía** (1.ª ronda: lente 2 n.º 7) | corregido en `74667a2`: `CatalogViewModelTest` › atrás desde un detalle tras borrar la búsqueda vuelve a las categorías |
| H-11 | menor | **`ClearSearch` y «atrás» desde la búsqueda sin prueba, contra P4** (1.ª ronda: lente 3 n.º 5) | corregido en `74667a2`: borrar la búsqueda vacía la consulta y vuelve a las categorías, y atrás desde la búsqueda vacía la consulta y vuelve a las categorías |
| H-12 | menor | **`restoreState` en el plan** (1.ª ronda: lente 2 n.º 6) | corregido en `eaffc65` (T48): nota en D-08, y §3 y §5 al día |
| H-13 | menor | **RNF-002 pedía un icono y la fila lleva un punto** (1.ª ronda: lente 2 n.º 8) | corregido con A-22 (`eaffc65`) y la fila RNF-002 del plan (`96201e6`), por delegación, con la aprobación de David del 2026-10-24 |
| H-14 | menor | **Aserción siempre verdadera en `SearchSignsUseCaseTest`** (1.ª ronda: lente 3 n.º 3, primera parte) | corregido en `e896ee6` (T43). La segunda parte se trató en H-19 |
| H-15 | mayor (1.ª ronda: confirmado, mayor) → descartado (2.ª ronda) | **`StageErrorPopupTest` sin ninguna ejecución que pase** (1.ª ronda: lente 3 n.º 1; 2.ª ronda: lente 1 n.º 1, «sigue sin arreglar o, como mínimo, sin demostrar»). La prueba es laTarjetaQueApareceConElTecladoDeLaHojaAbiertoQuedaCentradaEnElEscenarioAlCerrarse | descartado. La reproducción de la primera ronda lo confirmó como mayor con el XML de `suite-avd36-stageerror.xml`. La de la segunda ronda lo refutó: ese XML, el único que fallaba, era el de la mutación `stage-clamp-y` (sección 2). El resto de evidencia que quedaba abierto también se cerró: la prueba pasa sin omitirse en `maki_x86_64_api36`, con XML guardado de las 10:12 y las 10:14 (xml5, código de la segunda ronda), de la ejecución final (17:51) y de las repeticiones sobre `a7add0f` (cert4). La tercera ronda (lente 1) lo comprobó en esos XML. La otra prueba de la clase es intermitente en el AVD (observación abierta, sección 2) |
| H-16 | mayor → menor | **El lematizador del motor no signaba 7 de las 859 señas por su primera palabra** (2.ª ronda: lente 2 n.º 1). Con el motor real, `el`, `tu`, `si` y `que` (Preguntas y pronombres) y `te` (Comida) se deletreaban; `como` se resolvía como `comer`; `frente_cuerpo` se partía en el `_`. Mientras tanto, la fila decía «Reproduciendo». Lo mismo pasaba con «Reproducir todo» y con «Usar en el traductor» | corregido en `b128553` y `494691e` (T50, A-25) para las seis que tienen arreglo en la app: `EngineWord` envía la palabra con la tilde con la que el motor la signa, en «Reproducir», en «Reproducir todo» y en «Usar en el traductor». Pruebas: las siete nuevas de `PrepareSignPlaybackUseCaseTest`, la de `PrepareCategoryPlaybackUseCaseTest`, `PackagedCatalogPlaybackTest` y la de «usar en el traductor…» de `CatalogViewModelTest`; antes del arreglo fallaban con exactamente esas siete señas. Con el motor real, T50 en el moto g84: las seis dan un `span` `sign` con su glosa y Preguntas y pronombres signa sus 42 glosas. `frente_cuerpo` no tiene arreglo en la app, porque su única palabra lleva guion bajo: **aceptado por delegación de David, con su aprobación del 2026-10-24**, como limitación conocida de A-25, con seguimiento en Rimaq. La tercera ronda lo da por corregido |
| H-17 | menor | **Buscar el título que se ve no encontraba la seña** (1.ª ronda: lente 2 n.º 3; 2.ª ronda: lente 1 n.º 2, confirmado, y lente 2 n.º 2, no confirmado como incumplimiento). «frente cuerpo» no encontraba `frente_cuerpo` ni «pasta dental» `dentifrico` | corregido en `6b8121a` (T51, A-26): el guion bajo vale un espacio en la búsqueda, y la base pasa a la versión 3 con `MIGRATION_2_3`. Pruebas: `SearchNormalizerTest`, `RoomSignCatalogRepositorySearchTest`, `FakesTest`, `RoomSignCatalogRepositoryTest` y `MakiDatabaseMigrationTest` (de 2 a 3). Las JVM fallaban antes del arreglo. T56: encuentra las dos desde las bases 1 y 2. En la captura de la T56 las palabras de la fila aún llevaban el `_`, y de ahí salió A-29 (`576e413`, T57) |
| H-18 | menor | **Carrera de la siembra con un detalle restaurado** (2.ª ronda: lente 1 n.º 3, confirmado). Con Room, la versión y la seña llegan por consultas separadas, y si la versión llegaba antes, el detalle restaurado salía a su categoría | corregido en `9f0580e` (T52, A-27): una seña nula con versión no nula se confirma con una lectura nueva. `CatalogViewModelTest` › el detalle restaurado no sale si la versión de la siembra llega antes que su seña (antes, `expected:<Detail(signId=mama, …)> but was:<Category(id=family)>`) y el detalle restaurado sale si la siembra no trae su seña aunque su consulta llegue tarde. La tercera ronda lo da por corregido |
| H-19 | menor | **`SearchSignsUseCaseTest` no demostraba el orden del caso de uso** (1.ª ronda: lente 3 n.º 3, segunda parte; 2.ª ronda: lente 1 n.º 4). El fake ya ordenaba; `ObserveCategoriesUseCaseTest` tenía el mismo patrón | corregido en `ea52133` (T54): repositorios de la prueba que no ordenan. Con el `sortedBy` borrado, las dos fallan (`expected:<[family, colors]> but was:<[colors, family]>` y `expected:<[alphabet, family, colors]> but was:<[colors, alphabet, family]>`). La tercera ronda lo da por corregido |
| H-20 | menor | **P10: la especificación llegó después del código** (2.ª ronda: lente 1 n.º 5, confirmado). `74667a2` (A-23) y `fe5aa25` (A-24, base 2) no incluyen `spec.md`, que llegó en `96201e6` | **aceptado por delegación de David, con su aprobación del 2026-10-24**, como historia que no se reescribe: corregirlo exige reescribir `develop`. Consta en la fila P10 de §10 y en §11 del plan (`5d40361`, tras H-25). Desde la segunda ronda, cada cambio viaja con su código (sección 3). Como incumple P10, la aceptación por delegación no basta para CONFORME: va con H-33 a la decisión de David sobre el historial |
| H-21 | menor | **La delegación no se puede comprobar desde el repositorio** (2.ª ronda: lente 1 n.º 6) | descartado por la reproducción. David dio la delegación expresamente el 2026-10-22, hasta la 006; «pendiente de su revisión» es la revisión posterior que la propia delegación pidió anotar. Queda como nota para que David lo confirme al revisar (sección 6); lo aprobó el 2026-10-24 |
| H-22 | menor | **Los orígenes `detail` y `list` de las pantallas sin prueba** (2.ª ronda: lente 2 n.º 3, confirmado). Si se intercambiaban, todas las pruebas seguían en verde | corregido en `6f3aad2` (T55). Pruebas: `AnalyticsEventMapperTest` › el origen de sign_played es detail desde el detalle y list desde una fila (falla con `PlayOrigin.Detail` renombrado, `expected:<[]detail> but was:<[sign]detail>`); `CatalogViewModelTest` › reproducir desde el detalle y desde los resultados registra su origen; `CatalogScreenTest` › reproducirEnElDetalleLlevaElOrigenDetail, reproducirUnResultadoDeLaBusquedaLlevaElOrigenList. La tercera ronda lo da por corregido |
| H-23 | menor | **El mínimo de 2 caracteres se contaba antes de leer el guion bajo como espacio** (3.ª ronda: lente 1 n.º 1, confirmado; lente 2 n.º 3, la reproducción no lo confirmó como incumplimiento de la letra). «m_» y «_a» buscaban una sola letra, mientras «m » no busca. «__» mostraba «No hay una seña para “__”; el avatar la deletreará», aunque el motor toma el `_` como separador. El plan lo reconocía y `spec.md` no | corregido en `9d1d40c` (T58, A-30): el mínimo se cuenta en `SearchNormalizer.searchQuery`. `SearchSignsUseCaseTest` › el mínimo cuenta la consulta que se busca con el guion bajo como espacio (antes, `expected:<Idle> but was:<Found(...)>`). La revisión del arreglo vio que el evento de búsqueda seguía contando lo escrito y registraba esas consultas. Corregido en `e2041ba` (T62, A-33): `CatalogViewModelTest` › una consulta que no llega a buscar no registra la búsqueda (antes, `[2, 2, 3, 3]` en lugar de `[3]`). La cuarta ronda lo da por arreglado, con mutaciones |
| H-24 | menor | **`PackagedCatalogPlaybackTest` no veía una palabra o un id compartido por dos señas** (3.ª ronda: lente 1 n.º 2 y lente 2 n.º 4, confirmados). El índice del motor se queda con la última seña que registra la clave, y la prueba solo miraba las claves de la propia seña. Con `dbc15dc9` no hay ninguna compartida | corregido en `817da8a` (T59): ninguna palabra ni id del catálogo empaquetado activa dos señas distintas. Sobre una copia en la que `comer` también tiene `mama`, falla con `expected:<[]> but was:<[«mama»: family/mama, verbs/comer]>`. La cuarta ronda lo da por arreglado |
| H-25 | menor | **H-20 sin aceptar por escrito en `spec.md` ni en `plan.md`** (3.ª ronda: lente 1 n.º 3, confirmado). La fila P10 del plan decía que se cumplía, sin la salvedad | corregido en `5d40361` (T61): salvedad en la fila P10 de §10 y en la fila de principios de §11, con H-20 aceptado por delegación (véase H-20). La cuarta ronda lo da por aceptado |
| H-26 | menor | **A-29 sin trazar en los resúmenes del plan** (3.ª ronda: lente 1 n.º 4, confirmado). Faltaba en la cabecera, en §3, en la fila P10 y en §11 | corregido en `5d40361` (T61); `55875a9` añade el plan a los archivos de la T57. La cuarta ronda lo da por trazado |
| H-27 | menor | **El aviso de RF-006 prometía un deletreo que el motor no hace** (3.ª ronda: lente 2 n.º 1, confirmado). El motor signa formas que su lematizador lleva a una seña («quiero» → querer, «tengo» → tener, «caminando» → caminar), los id escritos sin ñ (`manana`, `senor`, `espana`…) y cada palabra de una consulta de varias. La búsqueda no encuentra nada y el aviso decía «el avatar la deletreará» | corregido en parte en `d29c285` (T60, A-31): el aviso dice solo «No hay una seña llamada “texto” en el catálogo». `CatalogScreenTest` › sinResultadosMuestraLaLupaElMensajeYElBotonPrincipal con el literal nuevo; `DockKeyboardTest` sigue dejando «Traducir» sobre el teclado. Que la búsqueda no copie el lematizador ni busque por id queda **aceptado por delegación de David, con su aprobación del 2026-10-24** (A-31; §11 del plan) |
| H-28 | menor | **Palabras con guion bajo que se muestran como palabras que activan la seña y que el motor no alcanza** (3.ª ronda: lente 2 n.º 2, confirmado). Son 18 palabras, una en cada una de 18 señas (`pasta_dental` en `dentifrico`, `hablar_decir` en `decir`, `cara_rostro` en `rostro`…). El motor parte el texto por el espacio y por el `_`: en el traductor, «pasta dental» se deletrea. A-25 solo recogía `frente_cuerpo` | **aceptado por delegación de David, con su aprobación del 2026-10-24** (A-32, `5d40361`; el caso límite de §6 remite a A-25 y A-32 desde `55875a9`). Son las palabras del catálogo, la app las muestra como llegan y las otras 17 señas tienen además una palabra sin separadores, que «Reproducir» usa. Seguimiento en Rimaq: que su analizador no parta una palabra que exista entera en el catálogo, o que el catálogo deje de traerlas como palabras |
| H-29 | menor → descartado | **RF-013 decía «la longitud del texto buscado» y A-33 registra la de lo escrito** (4.ª ronda, n.º 1). Con «_ma», el texto que se busca es «ma» (2) y se registra 3 | descartado por la reproducción. La spec usa «el texto buscado» para lo que escribió el usuario (RNF-004, A-05, A-30), distinto de «el texto que se busca» de RF-005 y A-30. A-33, que RF-013 cita, lo precisa con el ejemplo de «_ma». La reproducción lo deja, como mucho, en una mejora de redacción opcional |
| H-30 | menor | **La misma búsqueda escrita otra vez tras la X no se registraba** (4.ª ronda, n.º 2, confirmado). `distinctUntilChanged()` iba después del filtro de las consultas que buscan, así que comparaba con la última búsqueda registrada. «mama», la X y «mama» registraban una sola, aunque se buscó dos veces | corregido en `8c1870d` (T63, A-34): los repetidos se quitan tras el `debounce` y antes del filtro. `CatalogViewModelTest` › la misma búsqueda se registra otra vez si entre medias se asentó otra consulta (antes, `expected:<[CatalogSearched(queryLength=4), CatalogSearched(queryLength=4), CatalogSearched(queryLength=4)]> but was:<[CatalogSearched(queryLength=4)]>`); 51 de 51 en la clase |
| H-31 | menor | **Recuentos de §11 del plan** (4.ª ronda, n.º 3, confirmado). La fila de casos límite decía «doce» (son catorce) y la de alcance citaba A-01 a A-17 | corregido en `a7add0f` (T64): «catorce casos límite» y «A-01 a A-34» |
| H-32 | menor | **El mensaje del commit de A-33 citaba un hash que no está en `develop`** (4.ª ronda, n.º 4, confirmado). El commit que revisó la cuarta ronda, «fix(catalog): log a search only when the query searches», citaba el arreglo de A-30 por el hash que tenía antes de un rebase | corregido: el commit que llegó a `develop`, `e2041ba`, cita `9d1d40c`, que sí está en `develop`. Ningún documento cita los hashes de los worktrees, y las tareas de la fase 10 nombran sus commits por el asunto |
| H-33 | bloqueante | **P10: `develop` recibe los cambios sin PR** (revisión de este documento). P10 dice: «`main` y `develop` solo reciben cambios por PR». La integración es por push directo: 314 commits en `develop` hasta `749ffe1` (`git rev-list --count 749ffe1`) y ninguna fusión (`git rev-list --merges --count 749ffe1` → 0). `origin/develop` está en `c236817`, adonde llegó a las 20:09 por push directo con los 24 commits de `09abb1e..c236817`. Solo `ceefa02` y `749ffe1` están únicamente en el `develop` local (`git rev-list --count origin/develop..749ffe1` → 2). Es la práctica de todo el historial, no solo de la 003: afecta igual a la 012, que la recoge como el H-34 de su certificación, y la 001 y la 002 se certificaron con ella sin que se señalara. H-20 también incumple P10 | **abierto.** Según `07-verify.md`, un principio incumplido es un hallazgo bloqueante, y un bloqueante impide CONFORME y no se acepta. Es lo único que impide CONFORME. Falta la decisión de David entre dos salidas: (a), la recomendada, integrar en `develop` por un PR los 2 commits locales de `origin/develop..749ffe1` y el que versiona estas certificaciones, y decidir sobre el historial (los commits que ya llegaron sin PR, entre ellos los 24 de `09abb1e..c236817`, y H-20); en cuanto David esté de acuerdo, el agente principal puede publicar una rama y abrir el PR. (b) Enmendar P10 para que se ajuste al flujo de trabajo de una sola persona |
| H-34 | mayor | **`plan.md` no describe todo lo construido** (revisión de este documento; observaciones 3 y 4 de la sección 1). La fila P3 de §10 decía que «el único cambio en `:core:signavatar` es el orden de la superficie». El árbol de §3 no nombraba `UnityBackBridge` (`5227dfc`), el reajuste del encuadre (`refitFraming`, `024abca`, y `RefitOnResize`, `4f90767`) ni la regla de recursos de `407934f` (`signavatar_keep.xml`). En §4, dos nombres no coincidían con las pruebas: «stopped durante la cola la vacía» es «stopped vacía la cola», y «el archivo empaquetado se parsea con su versión» es «… a 20 categorías y 859 señas con su versión». No cambia ningún comportamiento especificado, pero `07-verify.md` cuenta una desviación del plan como hallazgo mayor. Las revisiones del arreglo añadieron que el plan tampoco decía bien cómo se prueba: daba por probado con `UnityPlayerHolderTest` el puente de «Atrás» del motor real y no decía qué no tiene prueba automática ni qué no se ha comprobado | **corregido** en `c464d96`, `771247d`, `4ee61fc`, `75e2778`, `731efa2`, `c236817`, `ceefa02` y `749ffe1` (T65). Cambian `plan.md` y `tasks.md`; `731efa2` y `c236817`, también la sección «Revisión de H-34» de [evidencia.md](evidencia.md) y sus `evidencia/h34-*`; y `75e2778`, `c236817`, `ceefa02` y `749ffe1`, el texto del KDoc de `UnityBackBridge.kt`. Ninguno cambia código. `c464d96` y `771247d` nombran `UnityBackBridge`, `refitFraming` y `RefitOnResize` en §2, en el árbol de §3 y en las filas P3, y ponen en §4 los nombres reales de las dos pruebas. Después, seis revisiones independientes del arreglo, una tras otra (sección 4), encontraron lo que corrige cada commit siguiente: `4ee61fc`, los diez huecos de la primera (la firma de `UnityAvatarView`, `EngineBindings.kt`, lo que hacen `UnityPlayerHolder` y `UnityEngineModule`, los archivos de prueba, la cita de RF-006, `UnityBackBridge` en §4, la fila P3 de §11, el número del hallazgo y §9); `75e2778`, los de la segunda (la prueba del puente que no existe, la atribución de la fila P3 de §10, la aclaración del número H-34, `docs/unity.md` y el ordinal de la cabecera, y el KDoc); `731efa2`, la evidencia manual citada que no estaba en git; `c236817`, sus enlaces y dónde se halló el fallo; `ceefa02`, RF-006 fuera del KDoc y del árbol, `UnityAvatarView` sin prueba automática y el reencuadre trazado en RF-014; y `749ffe1`, los dos puntos falsos o sin respaldo de la sexta, sobre `ceefa02`: el KDoc y el plan dicen ahora que por debajo de API 33 el puente no hace nada y que «Atrás» con el motor real no está comprobado. Hoy el plan dice que `WindowUnityBackBridge` y `UnityAvatarView` no tienen prueba automática y se comprueban a mano con `unityDevDebug` en el moto g84 (la T30, la revisión de H-34 y la segunda revisión de la fase 6 de la evidencia). La sexta revisión solo deja mejoras opcionales (sus puntos 3 a 7), que no se aplicaron y no cuentan para el estado |

**Hallazgos de la 012 sobre código del catálogo.** Se certifican en
[../012-identidad-visual/verification.md](../012-identidad-visual/verification.md). Se anotan aquí porque cambian
pantallas de la 003:

- La cabecera de la lista perdía el recuento con un nombre largo: corregido en `3a5ef0f` (012 A-12; `ListHeaderTest`,
  `CatalogScreenTest` › conUnNombreLargo… y tres pruebas de `FontScaleTest`).
- El recorte de la cara compacta usaba `CircleShape`: corregido en `b629b80` (P5).
- La etiqueta de carga sobre la escena de la cabecera tenía poco contraste: corregido en `e5a0230`.
- El campo de búsqueda perdía la píldora con la letra grande: corregido en `3634955`.
- La insignia de entorno tapa parte del botón de limpiar la búsqueda en dev y qa: aceptado en la 012 (H-17), por
  delegación.

## 6. Desviaciones respecto a la especificación

**Decisiones tomadas por delegación de David el 2026-10-22, con su aprobación del 2026-10-24.** Todas constan así en su
texto.

- **Aclaraciones de `spec.md`:**
  - **A-20:** «Acerca de» con la versión del catálogo pasa a 005 RF-004, y RF-009 comprueba la versión guardada.
    Cierra H-05, que es mayor.
  - **A-21:** el origen es `list` o `detail`.
  - **A-22:** la fila en curso se distingue por el punto «Reproduciendo».
  - **A-23:** qué pasa con una seña retirada y adónde lleva «atrás». Añade un caso límite en §6.
  - **A-24:** la búsqueda casa dentro de una sola entrada.
  - **A-25:** se envía la palabra con la que el motor signa la seña, con tilde si hace falta. Revisa A-02, RF-003 y
    RF-012. Deja `frente_cuerpo` como limitación conocida, que cierra el resto de H-16 (mayor).
  - **A-26:** en la búsqueda el guion bajo vale un espacio.
  - **A-27:** la retirada de una seña se confirma con una lectura nueva.
  - **A-28:** la duración se redondea la mitad hacia arriba desde el decimal.
  - **A-29:** las palabras con guion bajo se muestran con espacio.
  - **A-30:** el mínimo de 2 caracteres se cuenta en lo que se busca.
  - **A-31:** el aviso sin resultados dice solo lo que sabe el catálogo. Revisa RF-006 y su escenario, y acepta que la
    búsqueda no copie el lematizador ni busque por id (H-27).
  - **A-32:** las palabras con guion bajo que el motor no alcanza quedan como limitación conocida (H-28).
  - **A-33:** solo se registra la búsqueda que busca.
  - **A-34:** la misma búsqueda se registra otra vez si entre medias se asentó otra consulta.
- **Revisiones del plan**, de la quinta a la octava versión:
  - **D-04:** búsqueda por entradas (A-24), guion bajo (A-26), mínimo y evento de búsqueda (A-30, A-33) y búsqueda
    repetida (A-34).
  - **D-05:** `EngineWord` (A-25).
  - **D-08:** nota sobre `restoreState`.
  - **D-09:** salida del detalle de una seña retirada (A-23) y lectura nueva (A-27).
  - **D-12:** `EngineAvailabilityMonitor`, contado desde el arranque y reutilizable por la 004.
  - **§6:** la base en la versión 2 y después en la 3. `MIGRATION_1_2` y `MIGRATION_2_3` vacían el catálogo de las
    instalaciones que se actualizan, y la siembra lo rehace desde el archivo empaquetado.
  - **§8:** las filas del lematizador, del guion bajo y de la clave compartida.
  - **§10:** la salvedad de P10 (H-20).
- **Constitución:**
  - **1.1.1:** P8 admite la regla de recursos de Unity de `407934f`.
  - **1.1.2** (`6a00149`): P8 admite el servicio de voz del sistema. Es de la 006 y se cita solo como contexto.
- **Hallazgos aceptados por delegación:**
  - H-05 (mayor, A-20).
  - El resto de H-16 (`frente_cuerpo`, mayor según el verificador, A-25).
  - H-20 (menor, P10 en el historial). Como incumple P10, la aceptación no basta: va con H-33 a la decisión de David.
  - La parte de H-27 que no cambia la búsqueda (menor, A-31).
  - H-28 (menor, A-32).
  - H-21 se descartó, pero David puede confirmar la delegación al revisar.
- **De la 012, con efecto en el catálogo:**
  - **A-11:** la cuadrícula pasa a una columna cuando un nombre no cabe en dos líneas (`b78048c`).
  - **A-12:** la cabecera de la lista con el recuento en el mismo texto y «Reproducir todo» debajo cuando no cabe al
    lado (`3a5ef0f`).
- **Tareas:** la T48 a la T51 y la T60 a la T63 están marcadas, aunque su «Hecho cuando» pide que David revise estas
  decisiones.

**Comprobaciones pendientes de David.**

- Escuchar la app con TalkBack de verdad (RNF-005). Lo piden las fases 1, 5 y 6 de la evidencia; lo automatizado y el
  orden de ventanas de la T39 pasan.
- La nota de la T53 de la 012 sobre el resalte de la píldora con el motor real (abajo).
- El seguimiento en Rimaq:
  - `frente_cuerpo` y las palabras con guion bajo (A-25, A-32).
  - Las tildes del catálogo (A-14).
  - Que el generador avise de las glosas repetidas (§8).
  - Que avise a la app si cambian las reglas que copian `EngineWord` y `PackagedCatalogPlaybackTest`.

  La tercera ronda no encontró rastro de él en ese repositorio.
- **H-33 (bloqueante, P10). Es lo único que impide CONFORME.** Es la práctica de integrar en `develop` por push
  directo, sin PR, que P10 no admite. Viene de todo el historial (314 commits hasta `749ffe1`, ninguna fusión), no
  solo de la 003: afecta igual a la 012 (el H-34 de su certificación), y la 001 y la 002 se certificaron con ella sin
  que se señalara. `origin/develop` recibió así, a las 20:09, los 24 commits de `09abb1e..c236817`, y solo `ceefa02` y
  `749ffe1` están únicamente en local. David tiene dos salidas:
  - **(a), la recomendada:** que esos 2 commits y el que versiona estas certificaciones entren en `develop` por un PR
    y decidir sobre el historial (los commits que ya llegaron sin PR y H-20). En cuanto David esté de acuerdo, el
    agente principal puede publicar una rama y abrir el PR.
  - **(b):** enmendar P10 para que se ajuste al flujo de trabajo de una sola persona.
- Las dos sospechas de la primera ronda (lente 2), sin reproducir ni descartar (sección 4):
  - «Traducir “…”» con una consulta larga, la letra al 200 % y el teclado abierto.
  - La cabecera que puede volver a expandirse al desplazar hacia abajo con el teclado abierto.

**Observaciones abiertas.**

- **«Atrás» con el motor real por debajo de API 33 no se ha comprobado nunca** (el minSdk es 26).
  - El motor real solo ha corrido en el moto g84 (Android 15). `unityLibrary` solo trae `arm64-v8a`, así que no corre
    en los AVD x86_64, y la fila del AVD de API 29 de la T39 se hizo con `mockDevDebug`.
  - Por debajo de API 33 no hay `OnBackInvokedDispatcher`: el reproductor no registra ningún callback y
    `UnityBackBridge` no hace nada. La vista del reproductor, que tiene el foco, recibe «Atrás» como tecla
    (`onKeyDown`/`onKeyUp`, `UnityPlayer.injectEvent`), y no se sabe si se la queda.
  - Si se la quedara, en esas versiones «Atrás» podría no llegar al `BackHandler` del catálogo ni cerrar el teclado
    (D-09, RF-015 y RF-016). Comprobarlo pide un dispositivo `arm64-v8a` con Android 8 a 12L y `unityDevDebug`.
  - Lo dicen, desde `749ffe1`, el KDoc de `UnityBackBridge`, el árbol de §3, la lista manual de §9 y §11 del plan.
- **`StageErrorPopupTest` › reintentarEnElTraductor… es intermitente solo en `maki_x86_64_api36`.**
  - Falló cuatro veces hoy con el tiempo agotado de 5 s: hacia la 01:23, en la suite completa de madrugada, y a las
    09:27, 09:56 y 17:51.
  - También falló el 2026-10-21, una de esas veces ejecutada sola.
  - Repetida en aislamiento con el AVD asentado, pasó 16 de 16 con el código actual (y 8 de 8 con el de `96201e6`).
  - Nunca falló en el moto g84 (sección 2).
  - Los tiempos agotados de las 11:11 (laTarjeta…) y de las 17:51 llegaron con el AVD asentado y no se explican.
  - No se investigó la causa.
- **`:core:datastore` en los worktrees.** «el estado de la cabecera se guarda y se lee» falla allí con `Unable to
  rename` y pasa en el checkout principal (sección 2).
- **`KoinGraphTest`** › «AppInfo refleja el flavor y la version del catalogo» promete más de lo que afirma
  (observación 2).
- **Sin versionar.** Este documento, el de la 012, las capturas de modo avión
  (`specs/012-identidad-visual/evidencia/modo-avion-*.png`) y las marcas de las fases 10 a 13 de la 012 están en el
  árbol de trabajo sin commit. Las de la 003 (la T56 y de la T58 a la T65) entraron en `771247d`, y el «Hecho
  cuando» de la T65 se amplió en cada commit del arreglo hasta `749ffe1`. La sección «Revisión de H-34» de
  `evidencia.md` y sus `evidencia/h34-*` entraron en `731efa2`.

**Nota de la T53 de la 012 sobre el resalte de la píldora con el motor real.**

- Desde `2e6aef7`, el resalte llega a su sitio en 200 a 250 ms con el motor simulado en la versión de tienda.
- Con Lucía tarda más: 250 a 333 ms en `unityDevRelease` y unos 420 ms en `unityDevDebug`. La superficie de Unity
  cambia de tamaño en esos fotogramas y el primero de la sección nueva puede tapar el deslizamiento.
- Bajar de 250 ms con el motor real pide que la entrada al traductor no cree ventanas, es decir, conservar las de sus
  tres `Popup` entre secciones. Es un cambio de diseño de la 003 (D-02) que se propone a David y que ahorraría unos
  50 ms; el resto es la superficie de Unity.
- `608909d`, posterior a esa medida, deja los `Popup` sin contenido durante el fundido. No consta una medida nueva con
  el motor real.

**Tirones en los cambios de sección con el motor real.**

- No hay negro (RNF-006 se cumple) y la animación es corta (RF-016).
- El encuadre de la sección nueva llega unos 100 ms antes de que el rectángulo se mueva.
- Al volver al traductor, Lucía se ve estirada unos 470 ms; al ir al catálogo, aplastada unos 200 ms (012 T53,
  `unityDevRelease`).
- Al entrar al catálogo, el escenario se queda de 270 a 330 ms en el rectángulo del traductor antes de encogerse
  (evidencia T39).
- El «Hecho cuando» de T39 pedía grabaciones «sin tirones». Su segunda revisión lo deja fuera del plan B de §8 y para
  el juicio de la certificación: se juzga como desviación pendiente de David, no como incumplimiento de un requisito.

**La ventana flotante pasó a ser una cabecera colapsable (A-16 y A-17, 2026-10-20).**

- La ventana aprobada en A-08, A-11, A-13 y A-15 resultó intrusiva en el teléfono (evidencia T30).
- RF-014 a RF-016 se reescribieron en `spec.md` (`05d5524`), y D-07 y D-12 en `plan.md` (`1a075d8`), antes del código
  de la fase 6. La constitución 1.1.0 dejó la app solo en vertical.
- T21, T23, T25, T29 y la parte de la ventana de T30 quedan como historia; su código se retiró en T36 y T40.

**Revisiones de la 012 sobre la 003.**

- A-18: las tarjetas dicen «n señas».
- A-19: la franja crece con la letra grande.
- A-11 y A-12: la cuadrícula a una columna y la cabecera de la lista con el recuento.
- La píldora del menú sustituye a la barra inferior. En el AVD de 5,5 pulgadas se ven 3 filas de Familia con la
  cabecera expandida, una menos que antes; el primer desplazamiento la pliega.
- `b78048c`: las palabras de la fila pasan a otra línea con la letra grande.

**Textos sin tildes (A-14).** El catálogo `dbc15dc9` trae las glosas y las palabras sin tildes, y las pruebas usan los
textos reales. Por eso la app envía al motor la forma con tilde de las seis señas de A-25. El seguimiento en
Rimaq sigue abierto.

**Caso límite de la lista corta.** `spec.md` pone de ejemplo Colores, pero en el moto g84 Colores no cabe, así que la
prueba usa Saludos (revisión de la fase 6, T38).

**`:core:signavatar` más allá de lo que decía el plan (P3; H-34, corregido de `c464d96` a `749ffe1`).** Desde esos
ocho commits, §2, el árbol de §3, §4, §9 y las filas P3 de §10 y de §11 describen:

- `UnityBackBridge` (`5227dfc`), porque el reproductor de Unity se quedaba con «Atrás». Antes no figuraba en `plan.md`.
- `UnitySignAvatarGateway.refitFraming` y la firma nueva de `UnityAvatarView` (`024abca`), y `RefitOnResize`
  (`4f90767`), que `UnityAvatarView` usa al cambiar de tamaño. Estaba ya en la fila RF-016 de §4 y en §8 del plan.
- La regla de recursos de `407934f`, admitida por la enmienda 1.1.1. Es de la 012, como dicen ahora las filas P3.

- Qué no tiene prueba automática y cómo se comprueba a mano con el motor real: `WindowUnityBackBridge` (la T30 y la
  revisión de H-34 de la evidencia) y `UnityAvatarView` (la segunda revisión de la fase 6), y que «Atrás» por debajo
  de API 33 no está comprobado (observación abierta de arriba).

Las seis revisiones del arreglo y lo que corrigió cada commit están en la sección 4 y en la sección 5, H-34.

**Siembra inicial por encima de lo que fijó la T30.** Su «Hecho cuando» pedía menos de 300 ms, y se midieron 952 a
1 459 ms con `unityDevDebug` y 517 a 1 027 ms con `mockDevDebug`. Ningún requisito fija ese tiempo. No consta la
decisión de David entre relajar el criterio y optimizar.

**Evidencia de los AVD.** Las filas de `maki_x86_64_55in` y `Pixel_4_-_API_29_-_10` de la T39 se grabaron sobre
`2ba8f1d` y `2e6aef7`. Las suites de `maki_x86_64_55in` se repitieron hoy sobre el código final (sección 2).

**Arranque en modo avión (P9).** Se hizo con `mockDevDebug` sobre el código de `d9ba103`. Con el motor real solo
consta el arranque de `unityDevRelease` con red (012 T53).

# Decisiones tomadas por delegación el 2026-10-24

> Listado para la revisión de David Bernardo, que aprobó todas estas decisiones el 2026-10-24. Ese día pidió que se generaran los planes y las tareas de las funcionalidades 007 a 010 sin detenerse y que cualquier duda se resolviera «con la mejor alternativa». Todo lo que sigue está marcado en su sitio como «por delegación de David Bernardo», con su aprobación del 2026-10-24: las aclaraciones nuevas (`A-NN`) en cada `spec.md`, las decisiones de diseño (`D-NN`) en cada `plan.md`, y los estados «Aprobado» de las cabeceras de `spec.md`, `plan.md` y `tasks.md`. Revocar una decisión es editar su fila o su sección y, si ya hay código, volver a la especificación como manda P10.

## Lo que se aprobó

| Funcionalidad | spec.md | plan.md (auditoría §11) | tasks.md |
|---------------|---------|-------------------------|----------|
| 007 Entrada por imagen | Aprobada por David (gate 1) · A-04 a A-11 nuevas | Aprobado por delegación · APROBADA | 42 tareas en 9 fases |
| 008 Historial y favoritos | Aprobada por David (gate 1) · A-05 a A-11 nuevas · RF-001, RF-002, RF-004, RF-006 y RF-007 precisados | Aprobado por delegación · APROBADA (14 hallazgos resueltos) | 50 tareas en 9 fases |
| 009 Práctica | Aprobada por David (gate 1) · A-05 a A-11 nuevas · RF-002 y RF-010 precisados | Aprobado por delegación · APROBADA (H-01 a H-10) | 47 tareas en 9 fases |
| 010 Primer arranque | Aprobada por David (gate 1) · A-04 a A-17 nuevas · RF-007 precisado | Aprobado por delegación · APROBADA | 34 tareas en 6 fases |

`python .claude/skills/sdd-workflow/scripts/validate.py`: 12 funcionalidades revisadas, 0 errores, 0 avisos.

## Decisiones transversales (afectan a más de una funcionalidad)

1. **Orden de implementación:** 007 → 008 → 009 → 010. La 009 necesita la versión de Room y la sección «Guardado» que deja la 008; la 010 nombra «fotografía» en su página «cómo se usa», así que su T01 se detiene si la 007 no está implementada. Cada T01 es una puerta que comprueba los nombres heredados antes de escribir código.
2. **La píldora del menú** pasa de tres a cinco ítems: Traductor, Catálogo, **Guardado** (008, siempre), **Práctica** (009, solo con `feature_practice` activa) y Ajustes (008 A-10, 009 A-11). La spec 009 decía «cuarta sección» cuando la píldora tenía tres; la 009 mide el ancho con la letra al 200 % (T35) y, si no cabe, el rótulo pasa a `Ellipsis` dentro de `MakiDock`.
3. **Room:** la 008 sube `MakiDatabase` a la versión 4 (`MIGRATION_3_4`: `history_entries` y `favorite_signs`); la 009 a la 5 (`practice_progress`). `maki.db` queda excluida de las copias de seguridad de Android de forma explícita (008 D-11); el progreso de la práctica sigue esa misma regla (009 A-10). DataStore sí sigue entrando en la copia, y por eso la 010 trata una copia restaurada como el mismo usuario (010 A-05).
4. **Referencia visual:** el lienzo «Maki Simi: dirección visual B» (traductor, catálogo, detalle, ajustes, menús e iconos), ya llevado al código por la 012 y documentado en `docs/diseno.md`. No tiene tableros de Guardado, Práctica ni la introducción: las cuatro funcionalidades se limitan a `MakiTheme`, los componentes `Maki*` y esas reglas, y añaden al sistema de diseño solo lo que falta (`MakiCheckbox`, `MakiTabRow`, `MakiPageIndicator`, `MakiIllustration` e iconos de trazo nuevos).
5. **Nada de «rotación»:** la app es solo vertical (constitución §2), así que RF-010 de la 009 y RF-007 de la 010 se reescribieron como recreación de la Activity (tamaño de letra) o del proceso.
6. **Analítica sin contenido** en los cuatro casos: `image_input_finished`, `history_replay`, `favorite_changed`, `practice_answered`, `practice_finished`; nunca texto, imagen ni frase.

## Riesgos que conviene que David mire

- **007:** el modelo latino de ML Kit ronda los 4 MB (RNF-003 pide menos de 5): la T41 mide el APK y se detiene si lo supera. Los 3 s con 12 MP dependen del muestreo a 2048 px; si en el moto g84 no llega, bajaría a 1600 px como decisión nueva. La licencia de ML Kit es la del SDK de Android (condiciones del proveedor): la T03 se detiene si `transitivas.py` encuentra otra no prevista. La política de privacidad cambia (hoy dice que la app usa la cámara, y no la usa).
- **008:** RF-001 cambia de «idéntica a la última» a «una frase, una entrada» (A-05). «Reproducir» una seña favorita abre el catálogo en lugar de signar dentro de Guardado (A-08). No hay atajo a Guardado dentro del traductor (A-10). `CatalogRoute` pasa a llevar argumentos.
- **009:** si el proceso muere en plena seña a 0,5×, el motor puede quedar lento hasta el siguiente arranque, cuando el traductor vuelve a mandar la velocidad guardada (D-04). `docs/arquitectura.md` decía que la 009 añade una entrada en Ajustes; RF-001 dice lo contrario y la T44 corrige la frase.
- **010:** un usuario anterior a la 010 con consentimiento desconocido nunca ve la pregunta de analítica (puede activarla en «Privacidad»); una copia restaurada no ve la introducción y manda el consentimiento restaurado. Si prefiere preguntarles, es un cambio de RF-001 o de A-05.


## 007 Entrada por imagen

### Aclaraciones añadidas a `spec.md`

| ID | Pregunta | Decisión |
|----|----------|----------|
| A-04 | ¿Cómo se detecta el alfabeto no latino? | No se puede: el modelo latino de ML Kit no informa del alfabeto. El aviso de «sin texto» lleva siempre la línea de apoyo «Solo se reconoce texto en alfabeto latino», así cubre ese caso sin detectarlo (plan, D-07). |
| A-05 | ¿La «pantalla de selección» es un destino propio? | No: es una hoja inferior del traductor, como la hoja de escritura, con su estado en el mismo ViewModel (plan, D-04). |
| A-06 | ¿Dónde está el botón de imagen? | Un solo flotante «Imagen» en la columna del lápiz, encima de «Dictar» (o del lápiz si no se ofrece la voz); no hay segundo botón en la hoja de escritura. |
| A-07 | ¿TalkBack desactiva la traducción automática, como en la voz (006, A-24)? | No: aquella excepción protegía el micrófono abierto y aquí no hay micrófono. Con la opción activa y el motor listo, el texto elegido se traduce también con TalkBack. |
| A-08 | ¿«Repetir foto» sin app de cámara? | Sin app de cámara solo se ofrece «Elegir otra», tanto en la hoja de origen (RF-002) como en el aviso de RF-007. |
| A-09 | ¿Qué registra RF-011 si el usuario sale durante el reconocimiento? | Un `image_input_finished` con resultado `cancelled`, como `voice_input_finished` en la 006: un solo evento por reconocimiento, siempre. |
| A-10 | ¿La fuente del campo si se combinan imagen, voz y teclado? | Gana la última entrada que llegó (imagen o voz), aunque después se edite, como decidió la 006 (A-08); vaciar el campo, «Limpiar» o traducir devuelven la fuente a teclado. |
| A-11 | ¿Se recortan las líneas al editar en la selección? | No: las líneas conservan su texto completo; el límite lo hacen cumplir el contador en rojo y «Traducir» deshabilitado (RF-008). |

### Decisiones de diseño de `plan.md`

- D-01: Dos puertos, `TextRecognitionGateway` y `PhotoCaptureGateway`, con tipos sin Android
- D-02: El adaptador `:core:ocr` con ML Kit empaquetado y la carga de la imagen propia
- D-03: La captura con la cámara del sistema sobre un `FileProvider` del adaptador, y la galería con el selector de fotos
- D-04: La selección de líneas es una hoja del traductor, no un destino del grafo
- D-05: La Route lanza la cámara y el selector, y recuerda la captura en vuelo
- D-06: La disponibilidad de la vía es la bandera; la de la cámara se mira al abrir las opciones
- D-07: Sin texto, sin poder abrir y con fallo, la misma hoja con el motivo y las dos acciones
- D-08: La fuente del borrador es un valor, no una bandera (revisa 006 D-09)
- D-09: El texto elegido sustituye el borrador y se traduce solo con la opción activa, también con TalkBack (A-07)
- D-10: Un solo `image_input_finished`, también al cancelar, y nada del contenido
- D-11: Plazo de 10 s y el reconocimiento fuera del hilo principal
- D-12: `MakiCheckbox` y los iconos `camera` e `image` entran en el sistema de diseño
- D-13: Pruebas con los puertos falsos y los diálogos del sistema falsos; ML Kit real solo en el adaptador
- D-14: La política corrige el apartado de permisos y «Licencias» gana ML Kit

## 008 Historial y favoritos

### Aclaraciones añadidas a `spec.md`

| ID | Pregunta | Decisión |
|----|----------|----------|
| A-05 | ¿Qué pasa si se traduce una frase que ya está en el historial, aunque no sea la última? | Una frase solo tiene una entrada: se actualiza su fecha (sube al principio) y conserva su fuente y su estrella. Así la estrella del traductor y la de Guardado hablan de la misma entrada, y repetir desde Guardado no necesita otra regla. |
| A-06 | ¿El tope de 200 cuenta las favoritas? | No: hay como máximo 200 entradas no favoritas; las favoritas se suman aparte y nunca se borran por el tope ni por «Borrar historial». |
| A-07 | ¿Cómo llega una frase de Guardado al traductor y qué registra «Repetir»? | Guardado manda al traductor el identificador de la entrada (no el texto) por la ruta; el traductor la lee, la pone en el campo y la envía con su fuente original; al confirmar el inicio, la entrada sube al principio. Con el motor no listo, se queda en el campo sin enviarse. «Repetir» del propio traductor no toca el historial. |
| A-08 | ¿Guardado reproduce con un avatar propio? | No: Guardado no compone el hueco del avatar. Una frase se repite en el traductor (RF-004) y «Reproducir» de una seña favorita abre el catálogo en el detalle de esa seña y la reproduce allí, con la cabecera y los estados del motor que el catálogo ya tiene. |
| A-09 | ¿Cuál es la alternativa al deslizamiento para borrar (RNF-003)? | Una pulsación larga sobre la entrada abre una hoja con «Borrar», y la misma acción se ofrece a TalkBack como acción personalizada de la fila. |
| A-10 | ¿Dónde va «Guardado» en la píldora y cómo se entra desde el traductor? | Cuarto ítem de la píldora: Traductor, Catálogo, Guardado, Ajustes (Práctica, 009, entrará entre Guardado y Ajustes cuando su bandera esté activa). Desde el traductor se entra por la píldora; la estrella sobre la frase confirmada es el único mando de Guardado dentro del traductor. |
| A-11 | ¿En qué orden van las frases favoritas y qué se mide al desmarcar? | Favoritos > Frases ordena por la fecha en que se marcó la estrella, la más reciente primero; Favoritos > Señas, igual. Marcar y desmarcar registran el mismo evento con el estado nuevo (`on` u `off`). |

### Decisiones de diseño de `plan.md`

- D-01: Dos puertos por rol, y la estrella de una frase es una fecha de la propia entrada
- D-02: El traductor guarda al confirmar el inicio, con casos de uso propios en su dominio
- D-03: Repetir una entrada viaja por la ruta como identificador, no como texto
- D-04: Guardado no compone el avatar: las frases van al traductor y las señas al catálogo
- D-05: Las dos tablas en `MakiDatabase`, versión 4, con una migración que crea tablas
- D-06: Borrar con deshacer es un borrado diferido en memoria
- D-07: La búsqueda filtra en memoria con `SearchNormalizer`
- D-08: El tiempo entra por el dominio: reloj y zona inyectados, instantes en los puertos
- D-09: Guardado es el cuarto ítem de la píldora, con iconos de trazo nuevos
- D-10: Analítica: `history_replay` sin parámetros y `favorite_changed` con tipo, estado e identificador de seña
- D-11: Las copias de seguridad excluyen la base de forma explícita

## 009 Práctica

### Aclaraciones añadidas a `spec.md`

| ID | Pregunta | Decisión |
|----|----------|----------|
| A-05 | En una sesión de «Todas las categorías», ¿a qué categoría se suma el progreso? | Cada respuesta se suma a la categoría de la seña preguntada; «Todas» muestra la suma de todas las categorías y no guarda totales propios. |
| A-06 | ¿Cambiar de sección desde la píldora con una sesión a medias cuenta como «salir» (RF-008)? | No: la sesión se conserva y al volver sigue la misma pregunta («Repetir» vuelve a signarla si otra sección usó el avatar). Solo Atrás pide confirmación. |
| A-07 | RF-010 hablaba de rotación, pero la app es solo vertical (constitución §2). ¿Qué se conserva y cuándo? | La sesión completa (pregunta, opciones, respuesta, puntos, racha) ante la recreación de la Activity (tamaño de letra) y del proceso (cerrado en segundo plano), guardada en el estado de la pantalla; RF-010 reescrito. |
| A-08 | ¿Qué es una seña «jugable» y qué pasa si RF-003 (distractores de la misma categoría) y RNF-003 (sin palabras compartidas) no se pueden cumplir a la vez? | Jugable es una seña con una palabra que el motor signa (la misma regla con la que el catálogo la reproduce); las categorías cuentan solo esas. Los distractores se eligen primero de la misma categoría sin palabras compartidas ni glosas repetidas, después de cualquier categoría y, solo si aun así no hay tres, se admiten los que comparten palabra: nunca hay menos de cuatro opciones. RF-002 precisado. |
| A-09 | ¿Qué `category_id` lleva la analítica de una sesión de «Todas»? | `practice_answered` lleva la categoría de la seña preguntada; `practice_finished` lleva `all`. |
| A-10 | ¿El progreso entra en la copia de seguridad de Android? | Sigue la regla de la base de datos `maki.db`, que fija la 008 (hoy excluida de las copias por su RF-011); no se trata aparte. |
| A-11 | A-04 la llama «cuarta sección», pero la 008 añade «Guardado» como cuarta (008 A-10). ¿Dónde va Práctica? | Entre «Guardado» y «Ajustes»: Traductor, Catálogo, Guardado, Práctica (solo con la bandera activa) y Ajustes. «Cuarta» en A-04 describía la píldora de tres ítems de entonces; manda este orden, el mismo que fija la 008 en su A-10. |

### Decisiones de diseño de `plan.md`

- D-01: La sesión es un reductor puro con el azar inyectado
- D-02: `EngineWord` se muda a `:core:model` y las dos features lo usan desde allí
- D-03: Distractores de la misma categoría, sin glosas repetidas ni palabras compartidas, con dos respaldos ordenados
- D-04: «Despacio» manda la velocidad lenta directamente al motor y restaura la guardada, sin tocar la preferencia
- D-05: El progreso es una tabla por categoría en `MakiDatabase`; los totales se suman
- D-06: La práctica es un ítem de la píldora que solo se compone con la bandera activa; sin entrada en Ajustes
- D-07: Las tres vistas son estado del ViewModel y la sesión vive en `SavedStateHandle`; cambiar de sección no la descarta, Atrás pregunta
- D-08: Qué suena y cuándo termina se pliega con un reductor propio, con el texto publicado antes de la orden
- D-09: Con el motor caído la sesión se pausa con una capa que ofrece «Reintentar» y «Salir»
- D-10: Analítica con dos eventos y `all` para las sesiones mezcladas
- D-11: Pruebas con la bandera y el progreso fijados por puertos; la recreación se provoca con el tamaño de letra

## 010 Primer arranque

### Aclaraciones añadidas a `spec.md`

| ID | Pregunta | Decisión |
|----|----------|----------|
| A-04 | ¿Dónde vive la introducción? | En `:feature:launch` (la puerta de entrada), como una pantalla más: la puerta ya decide qué se compone primero y ya aplica el consentimiento. Sin módulo nuevo. (plan D-01). |
| A-05 | ¿Cómo se reconoce a un usuario anterior a la 010 y qué pasa con una copia de seguridad restaurada? | La preferencia `onboarding_completed` manda si existe. Si no existe, la introducción se considera completada («heredada») cuando el archivo de preferencias tiene alguna clave que solo escribe una acción del usuario (tema, consentimiento, velocidad, encuadre, cabecera, avatar, fondo, «Traducir al terminar de dictar»); las que la vía del motor puede escribir sola al arrancar (brillo, vida en reposo, modo) no cuentan. La puerta la marca entonces como completada una sola vez. Una copia de seguridad restaurada trae esas claves y la marca, así que es el mismo usuario y no ve la introducción; el consentimiento restaurado manda, como ya aceptó la 005. A un usuario heredado con el consentimiento desconocido no se le pregunta (caso límite): puede activarlo en «Privacidad». (plan D-02). |
| A-06 | ¿Dónde está «Ver introducción» en Ajustes? | Es la primera fila de «Más» en la pantalla «Acerca de», que es una pantalla de la sección Ajustes (005 A-04, que se enmienda en el commit del código). Sin tarjeta nueva en Ajustes: el boceto de cuatro tarjetas aprobado en la 012 no cambia. (plan D-06). |
| A-07 | ¿Qué vías nombra la página «cómo se usa» y qué pasa si la 007 no está hecha? | El título tiene cuatro variantes: «Escribe», «Escribe o dicta», «Escribe o fotografía» y «Escribe, dicta o fotografía». La voz se nombra con la misma regla con que se ofrece «Dictar» (bandera `feature_voice_input` y servicio de reconocimiento, 006 D-13); la imagen, con la bandera `feature_image_input`. La hoja de ruta implementa la 007 antes que la 010; la primera tarea lo comprueba y se para si no está. (plan D-08). |
| A-08 | ¿Qué hace Atrás en cada página y en el repaso? | En las páginas 2 y 3 vuelve a la anterior; en la de analítica vuelve a la 3 sin decidir; en la página 1 no se intercepta: en el primer arranque cierra la app y en el repaso vuelve a «Acerca de». Si el proceso muere durante el repaso, al volver se ve el repaso desde la página 1 dentro de Ajustes; se acepta. (plan D-05). |
| A-09 | ¿Qué pasa si no se puede guardar? | Si el consentimiento no se guarda, la pantalla se queda en la página de analítica y avisa «No se pudo guardar tu elección. Inténtalo de nuevo». Si el consentimiento se guardó y la marca de la introducción no, se entra igual (la introducción puede volver a salir en el siguiente arranque) y el fallo se registra. (plan D-09). |
| A-10 | ¿Qué texto lleva la página de analítica y cómo se indica que se puede cambiar en Ajustes? | Un texto propio de menos de 60 palabras, coherente con la explicación de «Privacidad» y con la política: qué se envía (qué funciones usas, con un identificador aleatorio de la instalación), qué no (nunca lo que escribes, dictas o fotografías), que los informes de fallos se envían siempre y sin tu texto, y que se puede cambiar cuando se quiera en Ajustes › Privacidad. Esa última frase es la indicación de RF-004: no hay aviso después de «Ahora no» ni enlace a la política desde la introducción. (plan D-08). |
| A-11 | RF-007 hablaba de rotación en una app solo vertical. | Se redacta como recreación de la Activity sin muerte del proceso. La página actual vive en el ViewModel, no en `SavedStateHandle`, para que una recreación la conserve y la muerte del proceso empiece de cero. (plan D-04). |
| A-12 | ¿Cómo son las ilustraciones y su versión oscura? | Tres dibujos vectoriales con los papeles del tema, en `:core:designsystem` (`MakiIllustration`), decorativos (sin descripción); sin mapas de bits ni drawables por tema. Con la letra grande el texto se desplaza y la ilustración mantiene su tamaño. (plan D-07). |
| A-13 | ¿Se ve la píldora del menú durante la introducción o el repaso? | No: la introducción ocupa toda la pantalla en los dos casos. La insignia de entorno sigue visible fuera de producción. El escenario del avatar sigue compuesto debajo en su hueco mínimo, cargando (RNF-003). (plan D-03). |
| A-14 | ¿Cómo se prueba un primer arranque en el teléfono? | Con `adb shell pm clear com.makisimi.app.dev`, que entra en AGENTS.md. Las pruebas instrumentadas existentes dan la introducción por completada antes de lanzar la Activity, y las de la introducción usan preferencias falsas para no escribir en el teléfono. (plan D-10). |
| A-15 | ¿Cambia la política de privacidad? | Su apartado 9 («Lo que se guarda en el teléfono») nombra que también se guarda si ya viste la introducción, con fecha nueva. Nada más cambia: la introducción no registra ni envía nada. |
| A-16 | ¿Se registra `app_opened` cuando el usuario acepta en la introducción? | No en esa sesión: la app arrancó con la analítica apagada y la apertura solo se registra si estaba activa al arrancar (001, su requisito 20; 005 A-10). Se registra desde el siguiente arranque. |
| A-17 | ¿Qué hace «Siguiente» en la tercera página del repaso y qué cuenta como página para RF-008? | En el repaso el botón dice «Listo» y vuelve a «Acerca de», y «Saltar» hace lo mismo. Para las 60 palabras se cuentan el título y el texto de cada página (la página 2 con cada variante de su título), no las etiquetas de los botones; lo comprueba una prueba JVM que lee los recursos. (plan D-05, D-08). |

### Decisiones de diseño de `plan.md`

- D-01: La introducción vive en `:feature:launch`, como una pantalla más de la puerta de entrada (A-04)
- D-02: La preferencia tiene tres lecturas y lo heredado se infiere de las claves que solo escribe el usuario (A-05)
- D-03: La introducción es un destino raíz del gráfico, con la píldora oculta; el repaso, un destino de `SettingsGraph` (A-13)
- D-04: La página actual vive en el ViewModel, no en `SavedStateHandle` (A-11)
- D-05: Una pantalla, dos modos; el ViewModel manda sobre el pager (A-08)
- D-06: «Ver introducción» es la primera fila de «Más» en «Acerca de» (A-06)
- D-07: El sistema de diseño gana el indicador de páginas, la ilustración vectorial y un tamaño (A-12)
- D-08: Textos propios de menos de 60 palabras, contados por una prueba; el título de «cómo se usa» tiene cuatro variantes (A-07, A-10)
- D-09: Los fallos de escritura: el consentimiento detiene, la marca no (A-09)
- D-10: Las instrumentadas marcan la introducción completada antes de lanzar la Activity, y las de la introducción usan un fake
- D-11: El fake arranca como «completada» (A-05)

## Decisiones durante la implementación

### 007

- Implementada sin Gradle (sin SDK de Android ni `dl.google.com` en la sesión): el código y las pruebas están escritos y subidos; los módulos Kotlin puro y la lógica del traductor (contrato, ViewModel y controladores, con dobles de `androidx.lifecycle`) pasaron sus pruebas en un build auxiliar sin AGP; las tareas quedan sin marcar con una nota cada una, porque `validate.py` no admite tareas hechas en una fase con una anterior abierta y las fases 1 a 3 dependen de Gradle y del teléfono (`docs/pendientes.md`, «007»).
- `PhotoTaken(saved, uri)`: la Route entrega también el destino que recuerda en `rememberSaveable`, para que el controlador recién creado tras la muerte del proceso reconozca y descarte la foto correcta (plan D-05, ajuste).
- `ON_STOP` solo interrumpe un reconocimiento en curso: con la cámara o el selector delante la app sale del primer plano por diseño, y una selección abierta sobrevive a una salida breve (plan D-05, ajuste).
- Sin `LocalCameraAvailability`: la cámara la fija `FakePhotoCaptureGateway.cameraAvailable` en las instrumentadas (plan D-13, ajuste).
- Las líneas reconocidas se ordenan por posición (centro vertical y después borde izquierdo), porque ML Kit no garantiza el orden de lectura entre bloques (`MlKitTextRecognitionGateway`).
- `ImageLoader` captura también `SecurityException` (un `Uri` del selector ya no concedido tras la muerte del proceso), registrada sin la ruta y convertida en `CannotOpen`.
- `MakiCheckbox` es un `Box` pulsable de 48 dp con `Role.Checkbox` y el `Checkbox` de Material solo pintado dentro, como `MakiSwitchRow`.
- `ImageSourceSheet` lleva título «Imagen», dos botones `Secondary` con icono y «Cancelar» como botón de texto; `ImageTextSheet` lleva el aviso con `MakiStateMessage` sin acción y los dos botones debajo en un `FlowRow`, porque el componente admite una sola acción.
- «Texto de la imagen» no reutiliza `LocalCameraAvailability` ni nuevos tokens: solo `MakiCheckbox`, `camera` e `image` entran en el sistema de diseño (plan D-12).

### 008
- La búsqueda de Guardado trata la ñ de forma asimétrica: una consulta sin ñ encuentra también la ñ («bano» → «baño», RF-008) y una con ñ la exige («uña» no es «una»); el catálogo sigue con su regla (plan D-07, ajuste de la T14).
- El componente de registro de los fallos de escritura de Guardado es `saved`, con la operación (`delete`, `clear`, `setFavorite`, `remove`), sin causa ni texto.
- Borrado diferido: `PendingDeletions` sin reloj y el plazo en una corrutina del ViewModel; `Left` confirma, no `onCleared`; el aviso «Deshacer» es indefinido y se cierra cuando no quedan entradas ocultas (plan D-06, ajuste de T27/T29).
- El chip de categoría de una seña favorita va con contorno y sin el color de su familia: la tabla de familias vive en `:feature:catalog:presentation` y Guardado no puede importarla (P2).

### 009

- Implementada sin Gradle, como la 007 y la 008: T01 a T04 marcadas (verificadas aquí) y las demás con nota; el dominio, el estado guardado, el mapeo y el ViewModel pasaron sus pruebas en el build auxiliar (39 + 37 pruebas); Room, Compose y `:app` quedan sin compilar (`docs/pendientes.md`, «009»).
- `RoomPracticeProgressRepository` registra como `RoomPracticeProgressRepository`/`add` (molde de la 008) y el caso de uso como `practice`/`addProgress` (plan D-05, ajuste).
- `allPlayable` de «Todas» cuenta también las categorías con menos de cuatro señas, porque «Todas» las practica igual.
- La pregunta usa la escena neutra de panel, no la familia de la categoría: la tabla de familias vive en el catálogo (P2), como el chip de Guardado (plan D-07, ajuste).
- La fila «Todas» no lleva nombre en el estado: lo pone la pantalla desde `strings.xml`.
- `practiceModule` construye el ViewModel a mano (`viewModel { PracticeViewModel(get(), get()) }`): `Random` es un parámetro por defecto que no entra en el grafo (004 H-63).
- `EnginePausedOverlay` sustituye a las opciones dentro de la pregunta (no las cubre), con «Reintentar» y «Salir».
- El icono `practice` (un objetivo con su diana) va tras `settings` en `MakiIcons.Ui`, con los de la píldora: 31 iconos.
- Hallazgo ajeno corregido de paso: `app/build.gradle.kts` no declaraba `:feature:saved:domain` ni `:feature:saved:presentation`, que `MakiSimiApplication` registra desde la 008; sin ellos la app no compila.

### 010

- Implementada sin Gradle, como la 007, la 008 y la 009: T02 y T03 marcadas (verificadas aquí) y las demás con nota; el dominio de la puerta, la lógica de la introducción (contrato, ViewModel, textos y el recuento de palabras) y la cadena del consentimiento pasaron sus pruebas en el build auxiliar; DataStore, Compose y `:app` quedan sin compilar (`docs/pendientes.md`, «010»).
- La 007, la 008 y la 009 se dan por implementadas aunque `status.py` no las muestre cerradas (sus tareas esperan a Gradle y al teléfono): la T01 lo anota y sigue, por decisión de David.
- `IntroductionTexts.howToUseTitle` devuelve un enum puro (`HowToUseTitle`) y la pantalla lo traduce al recurso (plan D-08, ajuste): la regla se prueba sin `R`.
- El destino raíz de la introducción en `:app` se llama `FirstRunRoute` (no `OnboardingRoute`, que es el composable de la feature) y `MainScaffold(firstRun = false)` conserva su firma para las instrumentadas (plan D-03, ajuste).
- Las fechas de la política no cambian: la 007 ya las había puesto a 2026-10-24, el mismo día, y el apartado 9 gana «si ya viste la introducción» con esa fecha (plan D-02, T27).
- `FirstRunRule` entra en las 15 clases instrumentadas que lanzan `MainActivity` sin `launchApp` ni `resetSettings()`; `launchApp` escribe la marca solo con las preferencias reales (con un fake manda lo que fijó la prueba).

## Orden para la máquina de David (2026-10-24)

Todo el código de la 007 a la 010 está escrito y subido a `claude/loving-thompson-eagw10` (36 commits sobre la fusión con `develop`), con las pruebas JVM en verde en el entorno de la nube y las comprobaciones Python a cero. Nada de Android, Compose, Room ni `:app` ha compilado todavía: este es el orden para la primera pasada local. El detalle de cada funcionalidad está en su `evidencia.md` y en `docs/pendientes.md`.

1. Con `core/unity/unityLibrary` sincronizado y `app/google-services.json`: `./gradlew --write-verification-metadata sha256 :app:assembleMockDevDebug :app:assembleUnityDevDebug :app:assembleMockDevDebugAndroidTest :core:database:assembleDebugAndroidTest :core:ocr:assembleDebugAndroidTest test lint detekt` (ML Kit es la única dependencia nueva, 007 T02); revisar que `gradle/verification-metadata.xml` solo añade entradas.
2. `./gradlew :core:database:compileDebugKotlin` y commitear `schemas/…/4.json` y `5.json` (008 T09, 009 T06); si una migración no cuadra con el `createSql` exportado, corregir `MIGRATION_3_4` o `MIGRATION_4_5`.
3. `./gradlew test lint detekt` y `./gradlew :app:assembleMockDevDebug`: corregir los errores de compilación de la primera pasada (esperables en `:core:ocr`, `:feature:saved:presentation`, `:feature:practice:presentation`, `:feature:launch:presentation`, `:app`). Después `python .claude/skills/android-architecture/scripts/audit_modules.py .` y `./gradlew -p build-logic test`.
4. Licencia de ML Kit: `./gradlew :app:dependencies --configuration mockProdReleaseRuntimeClasspath` y `unityProdReleaseRuntimeClasspath` → `python specs/005-ajustes-y-acerca-de/evidencia/transitivas.py` (007 T03).
5. Instrumentadas de adaptadores: `./gradlew :core:database:connectedDebugAndroidTest` (migraciones 3→4 y 4→5, repositorios) y `./gradlew :core:ocr:connectedDebugAndroidTest`.
6. `./gradlew :app:connectedMockDevDebugAndroidTest` en el moto g84 y en `maki_x86_64_api36`; `FontScaleTest` y `PracticeDockTest` también en `maki_x86_64_55in`; la 010 pide además la suite entera en un emulador recién creado (`adb shell pm clear com.makisimi.app.dev`).
7. Comprobaciones manuales por funcionalidad (modo avión, foto de 12 MP < 3 s y tamaño del APK, TalkBack, 200 %, DebugView, capturas): listas en cada `evidencia.md`.
8. Marcar las tareas por fases en cada `tasks.md` conforme pasen, y `git push origin develop`.

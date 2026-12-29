# Plan técnico 006: Entrada por voz

> **Estado:** Aprobado
> **Desglose antes de implementar la 004 y la 005 (T01, 2026-10-23):** las tareas se desglosaron antes de implementar la 004 y la 005, «con la T01 como puerta», decidido por delegación de David, con su aprobación del 2026-10-24. La T01 comprobó los nombres que la 006 toma de ellas: ninguno cambió; el ajuste del `font_scale` real de `SettingsTestSupport` es `SystemFontScale`.
> **Especificación:** [spec.md](spec.md) · **Constitución:** `docs/constitution.md`
> **Versión 3 (2026-10-22):** aprobada el 2026-10-22 por delegación de David, con su aprobación del 2026-10-24, tras la segunda ronda de la puerta 2 del mismo día (tres enfoques independientes sobre la versión 2, ya con la spec y la constitución enmendadas: cobertura y pruebas (L1), arquitectura y simplicidad (L2), y fallos en la ejecución (L3)): 35 hallazgos, ninguno bloqueante, 9 mayores y 26 menores, en H-66 a H-100 (§11), con sus resoluciones incorporadas. La spec gana A-21 a A-25, por la misma delegación. Cambia sobre todo:
> - La política reescribe también su apartado 3, que prometía que lo dictado no se guarda en ningún servidor, y su apartado 4 dice que el proveedor del servicio puede guardar el audio según la cuenta (D-16, A-21, H-81).
> - Con TalkBack activo, el resultado no se traduce solo; el estado se lee igual al preparar y al escuchar; los avisos del traductor esperan al final del dictado; y la espera de 700 ms y el anuncio final se comprueban antes de cerrar [B4] (D-11, A-24, A-25, H-70, H-91, H-92).
> - Un error 9 con el permiso de Maki Simi concedido es el permiso del servicio, con su propio aviso y sin recordarlo como una negativa de Maki Simi (D-05, A-23, H-90).
> - El permiso son tres casos de uso con `invoke`, y desaparecen `MicrophonePermissionPolicy` y `MicrophonePermissionUseCase`; abrir la ficha olvida la definitiva dentro de su propio caso de uso (D-05, D-06, H-82).
> - Las instrumentadas: la regla del puerto pone también una memoria de las negativas nueva; `launchApp` restaura cualquier tipo que sustituya; la hoja y los diálogos con letra grande se prueban con el `font_scale` real en las clases que usan `launchApp`; y el permiso vuelve de verdad a su estado inicial, marcas incluidas, antes de cada secuencia manual (D-18, §9, H-66, H-67, H-68, H-93).
> - El campo no puede tener el foco mientras se dicta, el canal de «Terminar» es de cada dictado, «Continuar» pide una sola vez, el contador cuenta lo que se ve y Ajustes no compone «Voz» hasta saber si se ofrece (D-04, D-05, D-10, D-15, H-71 a H-73, H-83, H-96).
> - Se simplifica: la sobrecarga de `String` del campo no cambia, el anunciador no tiene token, la Activity de la exploración es una `Activity` sin dependencias nuevas y la certificación no usa la pantalla dividida (D-10, D-11, D-18, §9, H-74, H-84, H-88, H-89).
> - Las anotaciones «Revisada por la 006» se hacen en la T01, con la 004 y la 005 ya certificadas, y [B1] no empieza sin la confirmación explícita de David del parche 1.1.2 (cabecera, H-85, H-86).
>
> **Versión 2 (2026-10-22):** incorpora la primera ronda de la puerta 2 del mismo día (tres enfoques independientes sobre la versión 1: cobertura y pruebas (L1), arquitectura y simplicidad (L2), y fallos en la ejecución (L3)), que la RECHAZÓ con 46 hallazgos, 2 bloqueantes, 20 mayores y 24 menores, en H-20 a H-65 (§11). Cambia sobre todo:
> - La política sigue el modelo de la versión 3 de la 005: sus dos fechas, la referencia de las pruebas del teléfono y las versiones publicadas en `docs/privacidad/`, sin registro de huellas (D-16, H-20).
> - «Terminar» y los 30 s llegan de verdad al reconocedor: el adaptador guarda la escucha en curso y `finishListening()` la alcanza en el hilo principal, sin un flujo intermedio que pueda perder la señal. Ninguna llamada al reconocedor deja escapar una excepción (D-02, H-22, H-38, H-39, H-49).
> - Los fallos del servicio son las categorías de A-13 y desaparece `DictationProblem`. Un «ocupado» o un error inesperado antes de estar listo se reintenta una vez, y el rechazo del idioma tiene regla también cuando llega tarde (D-01, D-03, D-19, H-32, H-44, H-52).
> - El permiso: lo que se sabe de las negativas dura lo que el proceso; abrir los ajustes deja volver a preguntar; dos cierres sin responder se tratan como definitiva; y la explicación posible se lee por una costura que las pruebas controlan (D-05, D-18, H-24 a H-26, H-54, H-56, H-61, H-62).
> - El estado de la voz es un tipo sellado, la hoja dice qué pide el campo y el foco sin teclado se consume una sola vez (§5, D-10, H-29, H-35, H-40, H-63).
> - TalkBack: la escucha se pide tras una espera fija, y el anunciador tiene tamaño y vive en la pantalla (D-11, H-33, H-53).
> - Las instrumentadas fijan el puerto de voz, la explicación y el registro de resultados, así que no dependen del teléfono. La exploración del servicio real corre con una Activity en primer plano y sigue un guion que puede cambiar A-11 a A-13 antes de [B2] (D-03, D-18, H-23, H-50, H-51, H-59).
> - El parche de P8 deja la regla del texto como estaba y solo añade la excepción del audio del dictado (§12.9, D-17, H-41).
>
> §12 recoge también los cambios de la spec que salen de esta ronda (§12.11). Ningún hallazgo se descarta entero; H-45 se descarta en su propuesta principal (quitar la exploración antes de [B2]) y se aplican sus otras dos. Se descartan, con su motivo, alternativas concretas que algunos proponían (§11).
> **Versión 1 (2026-10-22):** primer borrador. Se apoya en la spec en borrador (A-01 a A-03) y en la auditoría de la spec del mismo día: 19 hallazgos (4 bloqueantes, 13 mayores y 2 menores), numerados de H-01 a H-19 en el orden en que llegaron (§12.11). El plan está escrito sobre la spec que resulta de aplicarlos. Ese texto, con los requisitos y los escenarios exactos, está en §12. RF-012 a RF-026 y RNF-004 solo existen en §12 hasta que entren en `spec.md`. Lo que este plan decide por la delegación que David dio el 2026-10-22 se anota «decidido por delegación de David, pendiente de su revisión».
> **Antes de repetir la puerta 2 (H-37, cerrado el 2026-10-22):** los pasos 1 a 4 se hicieron el 2026-10-22, por la delegación de David y con su aprobación del 2026-10-24; la segunda ronda (paso 6) se hizo el mismo día y aprobó la versión 3.
> 1. Hecho: §12.1 a §12.8 están en `spec.md`, con `> **Estado:** Aprobado` por la delegación de David, anotado como decisión por delegación, con la aprobación de David del 2026-10-24. La revisión de la puerta 1 sobre los textos aplicados añadió A-20, que lleva a RF-022 la excepción de A-10 y §6 con un escenario, y partió en dos el escenario de RF-018, que tenía dos «Cuando» (§12).
> 2. Hecho: el parche 1.1.2 de la constitución (§12.9, con la redacción acotada de H-41) está en `docs/constitution.md`. Con el P8 anterior («nunca sale del dispositivo»), D-02 y D-17 lo incumplían (H-04, D-17).
> 3. Hecho: §12.1 a §12.9 son una nota que remite a `spec.md` y a la constitución, para que no haya dos versiones que puedan divergir. Se conservan §12.10, que viaja con el código (P10), y §12.11 como registro de H-01 a H-19, que la spec cita.
> 4. Hecho: `validate.py --feature 006` con una copia del plan puesta provisionalmente en Aprobado da solo el error esperado, el de la auditoría sin «APROBADA»: el plan nombra RF-001 a RF-026 y ningún requisito que no exista.
> 5. Pendiente: el commit propio (`docs(specs): …`) con `spec.md`, `docs/constitution.md` y este plan.
> 6. Hecho: la segunda ronda de la puerta 2 sobre los textos ya aplicados, con 35 hallazgos (H-66 a H-100) y ninguno bloqueante; sus cambios de la spec entraron en `spec.md` como A-21 a A-25, y la auditoría quedó APROBADA (§11).
>
> **Para la revisión explícita de David** (todo decidido por su delegación del 2026-10-22, con su aprobación del 2026-10-24):
> - el parche 1.1.2 de P8, porque cambia una promesa de privacidad, aunque solo para el audio del dictado (§12.9, H-41);
> - que dos cierres sin responder del diálogo del sistema en el mismo proceso se traten como denegación definitiva (A-10, H-24);
> - la espera de 700 ms con TalkBack antes de abrir el micrófono (A-11, H-53);
> - el reintento de un «ocupado» antes de que el servicio esté listo (A-13, H-32);
> - que, si el proceso muere con el diálogo del sistema abierto, conceder no empiece la escucha sola (§6, H-62);
> - que, con TalkBack activo, el resultado no se traduzca solo aunque la opción esté activa (A-24, H-91);
> - que el estado se lea «Dictado en curso» al preparar y al escuchar, y que los avisos del traductor esperen al final del dictado (A-25, H-70, H-92);
> - la redacción nueva de los apartados 3 y 4 de la política (A-21, H-81);
> - la esquina de la tarjeta «Voz» (D-15) y las capturas sin boceto (A-04).
>
> **Depende de:** primero, la confirmación explícita de David del parche 1.1.2 de P8 y de la redacción de la política (A-07, A-21) antes de empezar [B1], porque D-02 y D-17 solo cumplen P8 con él; si la rechaza, la 006 vuelve a la puerta 1 antes de escribir código (H-85). Después, que la 005 esté certificada. De ella salen:
> - el puerto `ExternalAppLauncher`, su adaptador `IntentExternalAppLauncher`, `FakeExternalAppLauncher` e `IntentExternalAppLauncherTest` (005 D-05);
> - `:feature:settings:domain` y `:presentation`, `SettingsUseCases`, `SettingsPreferencesUi`, `SettingSaveResult`, el `Mutex` de las escrituras y el aviso `SaveFailed` (005 D-01, D-10, D-17);
> - `PreferenceWriteFailure` y las escrituras de Ajustes que devuelven `AppResult<Unit, PreferenceWriteFailure>`, con `failWrites` que devuelve `Failure(Storage)` (005 D-10 y 005 H-83);
> - `AppSettingsScreen` con el sitio marcado para «Voz» (005 D-18), y `SettingsTestSupport` con `launchApp(overrides)` y `resetSettings()`, más la comprobación de `KoinGraphTest` de los puertos que se sustituyen (005 D-20);
> - la política de privacidad en `legal_privacy_policy.xml`, con `legal_policy_date` y `legal_policy_date_label`; `scripts/export_privacy_policy.py`; la referencia `app/src/androidTest/assets/legal/privacy_policy.txt` con `LegalDocumentTest`; y `tools/check_licenses.py` (005 D-04).
>
> Y de la 004, a través de la 005: `MakiSwitchRow`, `MakiConfirmDialog`, `SettingChanged` con `SettingChange` y la regla «ninguna escritura lanza» con `FakeUserPreferencesRepository.failWrites` (004 D-12, D-18). También de que la 012 esté certificada, porque aquí se adaptan sus pruebas del traductor (§3). Si la 004 o la 005 cambian algún nombre al implementarse, este plan se ajusta antes de desglosar las tareas.
> **Revisa decisiones de otras funcionalidades:**
> - 002 D-12: la fuente de `translation_requested` deja de ser siempre `keyboard`: es `voice` si el borrador recibió un dictado (D-09).
> - 002 D-15: «Dictar» está deshabilitado mientras se espera el inicio; la espera, la fuente y su registro salen del ViewModel a `PendingTranslation`, sin cambiar su comportamiento (D-04).
> - 002 D-19: `composerOpen` pasa a `composer: ComposerVisibility`, que dice qué pide el campo de la hoja abierta: con el lápiz, foco y teclado; con el «Dictar» flotante, nada; tras un resultado, el foco sin teclado una vez. Cerrar la hoja durante la escucha la cancela (§5, D-07, D-10, D-12).
> - 002 D-09 y `changeText`: el texto dictado no pasa por `changeText`, pero usa su techo; los parciales nunca se guardan en `field_text` (D-08).
> - 002 RNF-002, de su spec: la región viva de la palabra en curso calla mientras se dicta; la enmienda viaja con el código (§12.10, D-11, H-75).
> - 004 D-10: `MakiConfirmDialog` gana `confirmClickLabel`, opcional y nulo por defecto, para que «Abrir ajustes» diga que abre los ajustes del teléfono; ninguna llamada de la 004 ni de la 005 cambia (D-06, D-11, H-76).
> - 004 D-18, como ya hizo 005 D-10: `setVoiceAutoTranslate` devuelve `AppResult<Unit, PreferenceWriteFailure>`, igual que `setTheme` y `setAnalyticsConsent` (D-15).
> - 005 D-05: `ExternalRequest` gana `AppSettings`, la ficha de la app en los ajustes del sistema (D-06).
> - 005 D-18 y D-01: la tarjeta «Voz» entra en su sitio y `SettingsUseCases` gana tres campos, sin cambiar el constructor de `SettingsViewModel` (D-15).
> - 005 D-10: `SettingsPreferencesUi.Loading` dura también hasta la primera comprobación de la voz, y `Loaded.voiceAutoTranslate` es nulo cuando no se ofrece, así que «Voz» entra una sola vez, con las demás opciones (D-15, H-83).
> - 005 D-20: `launchApp` guarda y vuelve a declarar cualquier tipo que sustituya, no solo los tres de la 005; `resetSettings()` devuelve también «Traducir al terminar de dictar» a activado; y la comprobación de `KoinGraphTest` gana los tipos que sustituyen las pruebas de la voz (D-18, H-67).
> - 005 §3: la copia de la política cambia sus dos fechas, reescribe el apartado 3 para lo dictado y gana los dictados, la opción nueva y lo que el proveedor del servicio puede guardar (D-16, H-81).
> - 012 D-04: `MakiTextField` gana una sobrecarga con `TextFieldValue`, `readOnly` y `showKeyboardOnFocus`; la de `String` no cambia (D-10, H-74).
> - 012 D-10: `MakiIcons.Ui` gana `mic`, el primer icono de interfaz después de la 012 (D-07).
> - 012 D-12: la ventana del lápiz pasa a llevar «Dictar» encima del lápiz (D-07).
>
> Cada revisión se anota como «Revisada por la 006» en el plan revisado en la T02 de la 006 (con un commit `docs(specs)`, justo detrás de la puerta de los nombres), con la 004 y la 005 ya implementadas; hasta entonces, esta lista es la única constancia, para no mezclar piezas de la 006 en planes que están por implementarse (H-86). Ninguna cambia la spec de otra funcionalidad salvo las enmiendas que la propia spec de la 006 pide (005 RF-019 y A-15, y 002 RNF-002, §12.10), que viajan en el mismo commit que el código (P10). La 007 revisa su A-03 en su propia spec (A-18).
> **Sin boceto:** ningún boceto de la 012 dibuja el micrófono. La hoja durante la escucha, los dos diálogos del permiso y la tarjeta «Voz» se construyen solo con componentes `Maki*`, y David revisa las capturas claras y oscuras en la certificación (A-04).

## 1. Resumen del enfoque

Un adaptador nuevo, `:core:speech`, envuelve el `SpeechRecognizer` del sistema detrás de un puerto de `:core:model`, `SpeechRecognitionGateway`. El dominio del traductor convierte un dictado en un flujo de estados con todas sus reglas, y la pantalla del traductor lo presenta con dos botones «Dictar». Ajustes gana la tarjeta «Voz» en el sitio que dejó la 005.

**El puerto.** `SpeechRecognitionGateway` dice si hay servicio y si el permiso está concedido. `listen(request)` es un `Flow` frío de eventos tipados: listo, parcial, final o fallo, este con las categorías de A-13 y sin constantes de Android. `finishListening()` pide a la escucha en curso que termine quedándose con lo reconocido. El idioma viaja como un enum del dominio, nunca como `Locale` (D-01).

**El adaptador.** `SystemSpeechRecognitionGateway` crea el reconocedor en el hilo principal dentro de un `callbackFlow` y lo guarda como la escucha en curso, que es la que alcanza `finishListening()`. Traduce cada llamada del `RecognitionListener` a un evento, con la primera alternativa, e ignora el audio que el servicio pudiera ofrecer. Al cerrarse la recogida cancela y destruye el reconocedor sin dejar escapar ninguna excepción, así que el micrófono nunca queda abierto. Su manifiesto declara `RECORD_AUDIO`, el micrófono como característica no obligatoria y la consulta de `android.speech.RecognitionService` en `<queries>`, sin la que desde Android 11 el sistema contesta que no hay servicio (D-02).

**El dominio.** `DictateUseCase` hace un dictado completo (D-03):

- pide `es-PE` y, si el servicio lo rechaza antes de reconocer nada, repite una sola vez con `es` (D-19);
- repite una vez un «ocupado» o un error inesperado que llega antes de estar listo, porque el servicio puede tardar en soltar la escucha anterior;
- pone los plazos: 5 s para que el servicio esté listo, 30 s de escucha y 5 s de gracia tras pedir que termine;
- se queda con el último parcial si el final llega vacío;
- clasifica los fallos según la tabla de A-13;
- registra un solo `voice_input_finished` con el tramo de la duración y el resultado, también al cancelarse.

El tiempo se mide con un `TimeSource` inyectado, así que las pruebas usan el reloj virtual. Hay además una función pura, `DictationText`, que junta el borrador y lo dictado con el techo de la 002. El permiso son tres casos de uso con `invoke`: comprobar al tocar, clasificar la respuesta del sistema y abrir los ajustes. Lo que el proceso sabe de las negativas vive en un `single` del dominio, no en el ViewModel (D-05).

**La pantalla.** El «Dictar» flotante va encima del lápiz, en su misma ventana, y abre la hoja sin teclado. El «Dictar» de la hoja va al principio de la fila de «Traducir» (D-07). Mientras se prepara o escucha:

- el campo es de solo lectura y muestra el borrador más el parcial;
- «Limpiar», la vista previa y la fila de «Dictar» y «Traducir» se ocultan;
- se ven el estado, «Terminar» y «Cancelar».

Mientras se dicta, el campo no puede tener el foco. Al terminar, queda enfocado con el cursor al final y sin teclado, con una petición que la hoja atiende una sola vez (D-10). El estado de la voz es un tipo sellado en el que cada fase lleva solo lo suyo. La lógica del dictado vive en un controlador de presentación, `DictationController`, que el ViewModel cablea. Para no pasar el límite de funciones de detekt, la espera del inicio de la 002 sale del ViewModel a una clase propia sin cambiar su comportamiento (D-04).

**El permiso.** Lo pide la Route con un lanzador de resultados. Le pasa al ViewModel la respuesta y lo que dice `shouldShowRequestPermissionRationale` antes y después, leído por una costura que las pruebas sustituyen. El dominio clasifica la respuesta y la recuerda mientras vive el proceso, y solo hay una petición en curso a la vez (D-05). «Abrir ajustes» usa el lanzador de la 005 con una petición nueva y, si la ficha se abrió, el siguiente toque vuelve a preguntar (D-06).

**Interrupciones.** La escucha se cancela con «Cancelar», al cerrar la hoja y con el `ON_STOP` de la entrada de navegación, que cubre ir a otra app, apagar la pantalla y una llamada en pantalla completa. Cambiar de sección exige cerrar antes la hoja. Nada del dictado se guarda en `SavedStateHandle` (D-12).

**Accesibilidad.** Mientras se dicta, nada de la app habla: el campo no se lee, el estado se lee igual al preparar y al escuchar y no es región viva, la franja de la 002 calla y los avisos del traductor esperan al final. Con TalkBack activo, la escucha se pide tras una espera, para que TalkBack termine de leer antes de abrir el micrófono, y el resultado no se traduce solo: queda en el campo para oírlo y corregirlo. Al terminar se anuncia una vez «Dictado terminado», o solo el aviso si lo hay (D-11).

**Traducir al terminar.** Con la opción activa y sin TalkBack, el resultado se traduce como lo haría «Traducir», con la fuente voz. Con el motor sin listo, el texto recortado o TalkBack activo, se queda en el campo (D-08, D-09, D-11).

**Ajustes y documentos.** La opción vive en DataStore (`voice_auto_translate`) y se elige en la tarjeta «Voz» con las reglas de guardado de la 005: su escritura devuelve el resultado (D-15). La política de privacidad dice qué pasa con lo dictado (apartados 3 y 4) y gana los dictados y la opción, con sus dos fechas nuevas y la referencia de las pruebas del teléfono regenerada (D-16). La constitución recibe el parche 1.1.2 de P8, que solo añade la excepción del audio del dictado, y `check_forbidden_imports.py` confina `android.speech` a `core/speech/` y prohíbe `AudioRecord` y `MediaRecorder` (D-17).

**Pruebas.** El fake del puerto vive en `:core:testing`. Las instrumentadas fijan el puerto de voz, la memoria de las negativas, la lectura de la explicación y el registro de resultados del permiso, sin dependencias nuevas, así que no dependen del servicio ni del permiso del teléfono. El reconocedor real se explora al cerrar [B1], con una Activity en primer plano y un guion cuyo resultado puede cambiar A-11 a A-13 antes de [B2], y se certifica a mano en el moto g84 (D-18).

## 2. Componentes existentes a reutilizar

| Componente existente | Ubicación | Para qué se usa aquí |
|----------------------|-----------|----------------------|
| `AppConfig.voiceInputEnabled` (por defecto `true`), `RemoteConfigKey.FEATURE_VOICE_INPUT` con su valor en `remote_config_defaults.xml`, `AppConfigRepository.config` (cambia solo al activarse en el arranque, 001 D-07), `FakeAppConfigRepository.current` | `core/model/.../config/`, `core/remoteconfig/`, `core/testing/` | La bandera de RF-001 y RF-012, sin claves nuevas. `check_remote_config.py` ya la vigila |
| `ObserveTextLimitUseCase` (`config.map { … }.distinctUntilChanged()`) | `feature/translate/domain/` | Patrón de los dos `CheckVoiceInputUseCase`, el del traductor y su copia de Ajustes |
| `InputSource.Voice`, `AnalyticsEvent.TranslationRequested`, `TrackTranslationUseCase`, `AnalyticsEventMapper` (lista cerrada), `FakeAnalyticsTracker` (`ALLOWED_PARAMETERS`, `parametersOf`), `SettingChanged` con `SettingChange` (004 D-12; la 005 añade `Theme`) | `core/model/.../analytics/`, `core/analytics/`, `core/testing/`, `feature/translate/domain/` | La fuente voz de RF-017 y RF-006, `voice_input_finished` (RF-011) y `setting_changed` con `voice_auto_translate` (RF-013) |
| `TranslateViewModel` (`changeText`, `translate`, `request`, la espera del inicio de 002 D-15, el cierre de la hoja de D-19, `SavedStateHandle` con `field_text`, `composer_open` y `append_id`), `TranslateUseCases` (002 D-17), `TextAppended` (003 D-08) | `feature/translate/presentation/`, `feature/translate/domain/` | El resultado del dictado entra al borrador como el texto del catálogo y se traduce por el mismo `request`. `TranslateUseCases` no cambia: los casos de uso de la voz van en un segundo grupo (D-04) |
| `TextLimiter.limit(text, max)` y `TranslateNotice.Trimmed(maxChars)` con `translate_notice_trimmed` | `feature/translate/domain/`, `feature/translate/presentation/` | El recorte y su aviso de RF-023, sin otro texto |
| `ComposerSheet` (`MakiBottomSheet`, pide el foco y el teclado al abrirse, `MakiSnackbarHost` propio), `ComposerSheetContent`, `TranslateInput` (`MakiTextField`, fila de «Traducir» con `MakiButton(loading = awaitingStart, elevated = false)`), `EngineStatus` | `feature/translate/presentation/.../components/` | La hoja gana el estado de la escucha y el «Dictar» de la fila; los avisos de voz salen en su anfitrión, como los de la 002 (D-19) |
| `TranslateScreen.StageOverlays`: la ventana del lápiz (`OverlayWindow` en `BottomEnd` con `ShadowRoom` del halo `accent`), `overlaysVisible` (012 T53), `ComposeButton` | `feature/translate/presentation/` | El «Dictar» flotante va en la misma ventana, encima del lápiz (D-07). La visibilidad durante el fundido de sección no cambia |
| `PhraseStrip` con la región viva `CURRENT_WORD` (002 RNF-002) | `feature/translate/presentation/.../components/` | Gana un parámetro para callar mientras se dicta (D-11) |
| `ExternalAppLauncher`, `ExternalRequest`, `ExternalOutcome`, `IntentExternalAppLauncher` (sigue la Activity reanudada), `FakeExternalAppLauncher(answer)`, `IntentExternalAppLauncherTest` con `ActivityMonitor` (005 D-05) | `core/model/.../external/`, `app/.../external/`, `core/testing/`, `app/src/androidTest/` | «Abrir ajustes» (RF-016) con una petición nueva, sin otro puerto ni otra prueba de adaptador |
| `UserPreferencesRepository`, `DataStoreUserPreferencesRepository` (claves `booleanPreferencesKey`, `distinctUntilChanged`, `IOException` de lectura → vacío; ninguna escritura lanza, 004 D-18; las de Ajustes devuelven `AppResult<Unit, PreferenceWriteFailure>`, 005 D-10), `FakeUserPreferencesRepository` (`failWrites`, que en esas escrituras devuelve `Failure(Storage)`) | `core/model/.../preferences/`, `core/datastore/`, `core/testing/` | La preferencia `voice_auto_translate` (RF-012 a RF-014), con una escritura que devuelve su resultado, como las de la 005 (D-15) |
| `SettingsUseCases`, `SettingsViewModel` (estado sellado `Loading` y `Loaded`, `Mutex`, «conmutar» resuelto contra lo guardado), `SettingSaveResult`, `SelectThemeUseCase` (`Unchanged` con `first()`; `Saved` o `Failed` según el resultado de la escritura), `SaveFailed`, `AppSettingsScreen` con el KDoc del sitio de «Voz», `MakiCard`, `MakiSwitchRow` (004), `SettingsTestTags`, `SettingsTestSupport` (`launchApp(overrides)`, `resetSettings()` y el ajuste del `font_scale` real del sistema, que la 005 muda desde `FontScaleTest`) (005 D-01, D-10, D-17, D-18, D-20) | `feature/settings/`, `core/designsystem/`, `app/src/androidTest/` | La tarjeta «Voz», con la misma forma que el interruptor de la analítica. `resetSettings()` gana la opción de la voz, `launchApp` restaura cualquier tipo que sustituya y el ajuste del `font_scale` sirve a la hoja y a los diálogos con letra grande (D-18) |
| `MakiConfirmDialog` (004; sin `modifier`) | `core/designsystem/.../components/` | La explicación (RF-002) y la denegación definitiva (RF-016). Las pruebas buscan cada diálogo por su título (D-11). Gana `confirmClickLabel`, opcional, para que «Abrir ajustes» diga a dónde lleva (D-06, H-76) |
| `MakiFloatingButton` (neutro, 48 dp, con sombra, siempre en un `Popup` con margen), `MakiIconButton` (`Tonal`), `MakiButton` (`Secondary`, `Text`; sin `contentDescription`), `MakiTextField`, `MakiIcons.Ui` con `strokeIcon`, `MakiMotion`, `MakiSizes`, `@MakiPreviews` | `core/designsystem/` | Los dos «Dictar», «Terminar», «Cancelar» y el campo; los nombres «Terminar dictado» y «Cancelar dictado» van con `Modifier.semantics`. Se añaden el icono `mic`, un indicador de escucha con un token de movimiento, un anunciador con su tamaño en una constante privada y una sobrecarga del campo (D-07, D-10, D-11) |
| `MakiLoadingIndicator` (texto con `liveRegion`, que anuncia aunque se oculte la etiqueta porque su nodo tiene el tamaño del icono) | `core/designsystem/` | Precedente de `MakiAnnouncer`, que anuncia «Dictado terminado» sin nada visible y por la misma razón tiene un tamaño propio (D-11) |
| `AppLogger.error(component, operation, cause)`, `FakeAppLogger` | `core/model/.../logging/`, `core/analytics/`, `core/testing/` | Solo lo inesperado (A-14): las excepciones del reconocedor, que registra el adaptador, y el final con un código inesperado o sin aviso de listo, que registra el dominio (D-03) |
| `DispatcherProvider` (`main`, `io`) | `core/common/` | El reconocedor en el hilo principal y la consulta del servicio fuera de él |
| `AnalyticsModule` (`single<Port> { … androidContext() … }`), `core/analytics/src/main/AndroidManifest.xml` (los permisos del adaptador en su propio manifiesto), `makisimi.android.library` (`explicitApi`, `isReturnDefaultValues`, runner de AndroidX) | `core/analytics/`, `build-logic/` | Forma de `:core:speech`: su módulo Koin, su manifiesto y sus pruebas JVM de funciones puras |
| `core/signavatar/protocol/` (lo puro se prueba sin Unity), `RoomSignCatalogRepository(clock)` (reloj inyectado) | `core/signavatar/`, `core/database/` | Patrones de `SpeechErrorCodes`, que se prueba en la JVM, y del `TimeSource` inyectado en `DictateUseCase` |
| `TranslationReducer`, `CatalogPlaybackReducer`, `ExternalActionsHandler` (005: clase interna de presentación con el `CoroutineScope` del ViewModel) | `feature/translate/domain/`, `feature/catalog/domain/`, `feature/settings/presentation/` | Patrones de `DictateUseCase` (reglas en el dominio) y de `DictationController` (cableado en presentación) |
| `CatalogDomainModuleTest` (`koinApplication` con los fakes y el módulo real) | `feature/catalog/domain/src/test/` | Patrón de `TranslateDomainModuleTest`, que resuelve de verdad `DictateUseCase`, construido a mano (lección de 004 H-63) |
| `KoinGraphTest` (`verify(extraTypes = handBuilt)` y la comprobación de 005 D-20: «ningún single creado bajo demanda recibe un puerto que las instrumentadas sustituyen») | `app/src/test/` | Gana `TimeSource.WithComparableMarks` (y `Context` si aún no está), y la comprobación gana `SpeechRecognitionGateway`, `AppConfigRepository`, `AnalyticsTracker` y `MicrophoneDenialMemory` (D-18) |
| `TranslatorTestSupport` (`openComposer`, `isKeyboardVisible`, `waitForLiveText`, `showAppReadingTheme`, que vuelve a llamar a `setContent`, `screenCenter` y `tapOnScreen`, que atraviesa el orden de las ventanas), `CatalogTestSupport.millisBetweenNodes` (sondea sin esperar al reposo de Compose), `CatalogEngineStatesTest` (carga el motor falso y su monitor con `loadKoinModules` antes de lanzar la Activity y vuelve a cargar `engineAvailabilityModule` al terminar), `UiModeTest` (`setApplicationNightMode`), `TranslateScreenTest`, `TranslatorKeyboardTest`, `PopupAccessibilityTest`, `IdentityShadowsTest`, `DockKeyboardTest`, `FontScaleTest`, `MakiComponentsTest` | `app/src/androidTest/` | `VoiceTestSupport` fija el puerto de voz y una memoria de las negativas nueva con `launchApp(overrides)` de la 005 o con una regla que corre antes de la de la Activity, y provee el registro de resultados y la lectura de la explicación falsos al volver a poner el contenido. `millisBetweenNodes` gana las raíces de las demás ventanas y una variante con el inicio marcado en el hilo principal. Las pruebas afectadas se adaptan (D-18) |
| `tools/check_forbidden_imports.py` y `tools/tests/` | `tools/` | Dos reglas nuevas (D-17) con sus casos |
| `docs/firebase.md` (eventos, «Permisos esperados en el manifiesto fusionado», lista de publicación); `scripts/export_privacy_policy.py` (sin opciones comprueba y reescribe la referencia de las pruebas del teléfono; con `--publish`, al publicar, escribe `docs/privacidad/<fecha>.html`); `app/src/androidTest/assets/legal/privacy_policy.txt` con `LegalDocumentTest.losTextosLegalesSonIgualesASusReferencias`; `tools/check_licenses.py` (las dos fechas son la misma) (005 D-04) | `docs/`, `scripts/`, `app/src/androidTest/`, `tools/` | El evento, el ajuste, el permiso, la característica y la consulta nuevos; las fechas nuevas de la política y su referencia regenerada (RNF-004, D-16) |

No hace falta ninguna librería nueva: `SpeechRecognizer`, `RecognitionListener`, `RecognizerIntent` y `AccessibilityManager` son del SDK, y `rememberLauncherForActivityResult`, `LocalActivity`, `LocalActivityResultRegistryOwner` y `LifecycleEventEffect` vienen con Activity Compose 1.13 y Lifecycle 2.11, que ya están en el catálogo (constitución §3). `:feature:translate:presentation` pasa a declarar `androidx-activity-compose`, que hasta ahora le llegaba de forma transitiva por Navigation (H-47).

## 3. Diseño

Cada archivo lleva el bloque en que cambia:

- **[B1]** puerto, adaptador `:core:speech`, manifiesto, analítica, preferencia, petición del lanzador, fakes, reglas de imports y exploración en el teléfono;
- **[B2]** dominio del traductor y de Ajustes;
- **[B3]** sistema de diseño;
- **[B4]** pantallas del traductor y de Ajustes, y sus pruebas;
- **[B5]** política, documentos y certificación.

```text
docs/constitution.md                                           (modificado antes de la puerta 2) parche 1.1.2 de P8 (§12.9, D-17)
specs/006-entrada-por-voz/spec.md                              (modificado antes de la puerta 2) §12; (tras la segunda ronda) A-21 a A-25 y los textos que cambian
settings.gradle.kts                                            [B1] (modificado) include(":core:speech")
app/build.gradle.kts                                           [B1] (modificado) implementation(project(":core:speech")), para los dos motores

core/model/src/main/kotlin/com/makisimi/core/model/
├── speech/SpeechRecognitionGateway.kt                         [B1] (nuevo) puerto, SpeechLanguage, SpeechRequest, SpeechEvent y SpeechFailure con las categorías de A-13 (D-01)
├── analytics/AnalyticsEvent.kt                                [B1] (modificado) VoiceInputFinished; SettingChange.VoiceAutoTranslate, en la jerarquía de la 004
├── analytics/VoiceInput.kt                                    [B1] (nuevo) VoiceDurationRange, con of(duration), y VoiceInputResult (A-14)
├── preferences/UserPreferencesRepository.kt                   [B1] (modificado) voiceAutoTranslate y setVoiceAutoTranslate, que devuelve AppResult<Unit, PreferenceWriteFailure> (D-15)
└── external/ExternalAppLauncher.kt                            [B1] (modificado, de la 005) ExternalRequest.AppSettings (D-06)
core/model/src/test/kotlin/.../VoiceDurationRangeTest.kt       [B1] (nuevo)

core/speech/                                                   [B1] (nuevo, makisimi.android.library, sin Compose)
├── build.gradle.kts                                           solo namespace "com.makisimi.core.speech" y dependencias: :core:model, :core:common, BOM de Koin y
│                                                              koin-android; :core:testing en pruebas; las de prueba instrumentada, las mismas que :core:database
├── src/main/AndroidManifest.xml                               RECORD_AUDIO, el micrófono con required="false" y <queries> de android.speech.RecognitionService (D-02);
│                                                              ACCESS_NETWORK_STATE, que la app ya tenía por :core:analytics (A-26)
├── src/main/kotlin/com/makisimi/core/speech/
│   ├── SystemSpeechRecognitionGateway.kt                      adaptador internal del puerto: reconocedor en el hilo principal, callbackFlow, escucha en curso, cancel y destroy protegidos
│   ├── ActiveRecognition.kt                                   la escucha en curso, que alcanza finishListening(); una escucha vieja que se cierra no borra la nueva (D-02)
│   ├── RecognitionListenerBridge.kt                           RecognitionListener → SpeechEvent, con la primera alternativa y, en los parciales, la cola (A-27); ignora el audio
│   ├── SpeechErrorCodes.kt                                    función pura: código ERROR_* → categoría de SpeechFailure; 12 y 13 sin red → Network (A-26)
│   ├── NetworkStatus.kt                                       si hay red con Internet, con ConnectivityManager (A-26)
│   ├── RecognizerIntents.kt                                   el Intent de una petición, con una lista cerrada de cinco extras (seis desde Android 13, A-32)
│   └── SpeechModule.kt                                        speechModule: single<SpeechRecognitionGateway>
├── src/test/kotlin/com/makisimi/core/speech/                  SpeechErrorCodesTest y ActiveRecognitionTest
└── src/androidTest/
    ├── AndroidManifest.xml                                    ExplorationActivity, que solo existe en el APK de prueba (D-18)
    └── kotlin/com/makisimi/core/speech/
        ├── RecognitionListenerBridgeTest.kt                   con Bundle reales, sin servicio
        ├── RecognizerIntentsTest.kt                           los extras son exactamente los permitidos
        ├── SystemSpeechRecognitionGatewayTest.kt              el adaptador real con el servicio del teléfono, sin nadie que hable y sin Activity (T13)
        ├── ExplorationActivity.kt                             android.app.Activity con un EditText y un botón creados en código, en primer plano durante la exploración (H-89)
        └── SpeechExplorationTest.kt                           manual, con el servicio real y alguien que hable; fuera de la suite (D-03, D-18)

core/datastore/src/main/kotlin/.../DataStoreUserPreferencesRepository.kt   [B1] (modificado) clave voice_auto_translate; su escritura registra la IOException y devuelve Success o Failure(Storage)
core/datastore/src/test/kotlin/.../DataStoreUserPreferencesRepositoryTest.kt [B1] (modificado)
core/analytics/src/main/kotlin/com/makisimi/core/analytics/AnalyticsEventMapper.kt  [B1] (modificado) voice_input_finished; setting_changed con voice_auto_translate
core/analytics/src/test/kotlin/.../AnalyticsEventMapperTest.kt [B1] (modificado)
core/testing/src/main/kotlin/com/makisimi/core/testing/
├── FakeSpeechRecognitionGateway.kt                            [B1] (nuevo) contesta lo programado, anota peticiones, finales y cancelaciones
├── FakeUserPreferencesRepository.kt                           [B1] (modificado) voiceAutoTranslateState; con failWrites, setVoiceAutoTranslate devuelve Failure(Storage) y no cambia nada
└── FakeAnalyticsTracker.kt                                    [B1] (modificado) duration_range y result en ALLOWED_PARAMETERS; parametersOf
core/testing/src/test/kotlin/.../FakesTest.kt                  [B1] (modificado)
app/src/main/kotlin/com/makisimi/app/external/IntentExternalAppLauncher.kt  [B1] (modificado, de la 005) AppSettings → ACTION_APPLICATION_DETAILS_SETTINGS
app/src/main/kotlin/com/makisimi/app/MakiSimiApplication.kt    [B1] (modificado) speechModule en koinModules()
app/src/test/kotlin/com/makisimi/app/KoinGraphTest.kt          [B1] (modificado) TimeSource.WithComparableMarks en handBuilt; el grafo resuelve el puerto con los dos motores;
                                                               la comprobación de 005 D-20 gana SpeechRecognitionGateway, AppConfigRepository, AnalyticsTracker y MicrophoneDenialMemory (D-18)
app/src/androidTest/kotlin/com/makisimi/app/IntentExternalAppLauncherTest.kt  [B1] (modificado, de la 005) el intent de AppSettings
tools/check_forbidden_imports.py                               [B1] (modificado) android.speech solo en core/speech/; android.media.AudioRecord y MediaRecorder en ningún sitio,
                                                               también con import android.media.* o con el nombre completo fuera de un comentario (D-17)
tools/tests/test_checks.py y tools/tests/fixtures/             [B1] (modificados) sus casos

feature/translate/domain/src/main/kotlin/com/makisimi/feature/translate/domain/
├── Dictation.kt                                               [B2] (nuevo) DictationUpdate, DictationEnd y las constantes de plazo, de reintento y de TalkBack
├── DictateUseCase.kt                                          [B2] (nuevo) un dictado completo (D-03)
├── DictationText.kt                                           [B2] (nuevo) borrador + dictado, con espacio y con el techo de la 002 (D-08)
├── MicrophonePermission.kt                                    [B2] (nuevo) PermissionAnswer, DictateStep y MicrophoneDenialMemory (D-05)
├── CheckMicrophoneUseCase.kt                                  [B2] (nuevo) qué toca al tocar «Dictar»; con el permiso concedido olvida lo sabido (D-05, H-82)
├── AnswerMicrophonePermissionUseCase.kt                       [B2] (nuevo) clasifica la respuesta del sistema con la tabla de D-05 y la recuerda (H-82)
├── CheckVoiceInputUseCase.kt                                  [B2] (nuevo) bandera y servicio (RF-001, A-17)
├── ObserveVoiceAutoTranslateUseCase.kt                        [B2] (nuevo)
├── OpenAppSettingsUseCase.kt                                  [B2] (nuevo) abre la ficha y, si se abrió, olvida la definitiva conocida (D-06, H-82)
├── DictationUseCases.kt                                       [B2] (nuevo) los seis casos de uso de la voz, agrupados
└── TranslateDomainModule.kt                                   [B2] (modificado) factory a mano de DictateUseCase con TimeSource.Monotonic; single de MicrophoneDenialMemory;
                                                               factoryOf de los demás y de DictationUseCases; su KDoc nombra la memoria, el primer single con estado del módulo (H-82)
feature/translate/domain/src/test/kotlin/...                   [B2] DictateUseCaseTest, DictationTextTest, CheckMicrophoneUseCaseTest, AnswerMicrophonePermissionUseCaseTest,
                                                               CheckVoiceInputUseCaseTest, OpenAppSettingsUseCaseTest y TranslateDomainModuleTest (nuevas)

feature/settings/domain/src/main/kotlin/com/makisimi/feature/settings/domain/   (de la 005)
├── ObserveVoiceAutoTranslateUseCase.kt                        [B2] (nuevo; copia de Ajustes con el mismo nombre, P2)
├── SetVoiceAutoTranslateUseCase.kt                            [B2] (nuevo) guarda si cambia y registra solo con Success (RF-013, RF-014)
├── CheckVoiceInputUseCase.kt                                  [B2] (nuevo; copia de Ajustes con el mismo nombre y los mismos casos de prueba, P2, D-13)
├── SettingsUseCases.kt                                        [B2] (modificado) tres campos más
└── SettingsDomainModule.kt                                    [B2] (modificado)
feature/settings/domain/src/test/kotlin/...                    [B2] SetVoiceAutoTranslateUseCaseTest y CheckVoiceInputUseCaseTest (nuevas)

core/designsystem/src/main/kotlin/com/makisimi/core/designsystem/
├── icons/MakiIcons.kt                                         [B3] (modificado) Ui.mic, en entries y con su KDoc
├── components/MakiTextField.kt                                [B3] (modificado) sobrecarga con TextFieldValue, readOnly y showKeyboardOnFocus; la de String no cambia (D-10, H-74)
├── components/MakiConfirmDialog.kt                            [B3] (modificado, de la 004) confirmClickLabel opcional, nulo por defecto: ninguna llamada de la 004 ni de la 005 cambia (D-06, H-76)
├── components/MakiListeningIndicator.kt                       [B3] (nuevo) el estado en texto y, activo, el pulso (D-11)
├── components/MakiAnnouncer.kt                                [B3] (nuevo) región viva educada sin nada visible, con su tamaño en una constante privada (D-11, H-88)
└── theme/Tokens.kt                                            [B3] (modificado) MakiMotion.pulse
core/designsystem/src/test/kotlin/.../MakiIconsTest.kt         [B3] (modificado) «hay veintidós iconos de interfaz»
core/designsystem/src/test/kotlin/.../MakiTokensTest.kt        [B3] (modificado) el token nuevo, MakiMotion.pulse
app/src/androidTest/kotlin/com/makisimi/app/MakiComponentsTest.kt  [B3] (modificado) el campo de solo lectura, el foco sin teclado, el indicador, el anunciador y la etiqueta de confirmar del diálogo

feature/translate/presentation/
├── build.gradle.kts                                           [B4] (modificado) implementation(libs.androidx.activity.compose), ya en el catálogo (H-47)
└── src/main/kotlin/com/makisimi/feature/translate/presentation/
    ├── TranslateContract.kt                                   [B4] (modificado) VoiceUi y DictationUi sellados, ComposerVisibility con FieldFocus, intents, avisos y efectos de la voz;
    │                                                          derivados canDictate e isDictating (§5)
    ├── TranslateViewModel.kt                                  [B4] (modificado) recibe DictationUseCases, crea DictationController y aplica su resultado; la fuente voz
    ├── PendingTranslation.kt                                  [B4] (nuevo) la espera del inicio, la fuente y su registro, sacados del ViewModel sin cambios (D-04)
    ├── voice/DictationController.kt                           [B4] (nuevo) permiso, escucha, parciales, espera con TalkBack e interrupciones; un canal de «Terminar» por dictado (D-04, H-73)
    ├── voice/VoiceDialogs.kt                                  [B4] (nuevo) explicación y denegación definitiva con MakiConfirmDialog
    ├── voice/DictationBar.kt                                  [B4] (nuevo) estado, que se lee «Dictado en curso» en las dos fases, «Terminar» y «Cancelar»; baja de línea con letra grande (H-92)
    ├── voice/MicrophoneRationale.kt                           [B4] (nuevo) LocalMicrophoneRationale, la costura de la explicación posible (D-05)
    ├── TranslateRoute.kt                                      [B4] (modificado) lanzador del permiso, con una sola petición en curso, ON_START, ON_STOP y onDispose, TalkBack, efectos de la voz (H-96)
    ├── TranslateScreen.kt                                     [B4] (modificado) EntryButtons en la ventana del lápiz; VoiceDialogs después de ComposerSheet; MakiAnnouncer;
    │                                                          la franja calla mientras se dicta
    ├── components/FloatingControls.kt                         [B4] (modificado) EntryButtons: «Dictar» encima del lápiz (sustituye a ComposeButton)
    ├── components/ComposerSheet.kt                            [B4] (modificado) foco y teclado al abrirse solo con Open(Keyboard); DictationBar
    ├── components/TranslateInput.kt                           [B4] (modificado) TextFieldValue con el eco de lo escrito; foco sin teclado una vez; solo lectura y sin foco mientras se dicta; el contador cuenta lo que se ve (H-71, H-72);
    │                                                          «Dictar» al principio de la fila y «Traducir» siempre al final (H-69)
    ├── components/PhraseStrip.kt                              [B4] (modificado) announce: la región viva solo cuando no se dicta
    ├── TranslateTestTags.kt                                   [B4] (modificado) DICTATE, SHEET_DICTATE, DICTATION_STATUS, DICTATION_FINISH, DICTATION_CANCEL, DICTATION_ANNOUNCER
    └── (res/values/strings.xml)                               [B4] (modificado) textos de §5
feature/translate/presentation/src/test/kotlin/...             [B4] DictationControllerTest y TranslateViewModelVoiceTest (nuevas); TranslateViewModelTest
                                                               (adaptada: el constructor recibe DictationUseCases con los fakes); AnchoredPositionProviderTest (sin cambios)

feature/settings/presentation/src/main/kotlin/com/makisimi/feature/settings/presentation/   (de la 005)
├── settings/SettingsContract.kt                               [B4] (modificado) Loaded gana voiceAutoTranslate: Boolean?, nulo sin voz; VoiceAutoTranslateToggled y ScreenStarted (H-83)
├── settings/SettingsViewModel.kt                              [B4] (modificado) la opción en el Mutex, como el consentimiento; Loading hasta la primera lectura y la primera comprobación de la voz; vuelve a comprobar la voz con ScreenStarted (H-83)
├── settings/AppSettingsRoute.kt                               [B4] (modificado) LifecycleEventEffect(ON_START) → ScreenStarted
├── settings/AppSettingsScreen.kt                              [B4] (modificado) la tarjeta «Voz» en el sitio del KDoc
├── settings/components/VoiceCard.kt                           [B4] (nuevo) MakiCard BottomStart: «Voz» y MakiSwitchRow
├── SettingsTestTags.kt                                        [B4] (modificado) VOICE y VOICE_AUTO_TRANSLATE
└── (res/values/strings.xml)                                   [B4] (modificado) settings_voice, settings_voice_auto_translate y su apoyo
feature/settings/presentation/src/test/kotlin/.../SettingsViewModelTest.kt  [B4] (modificado)

app/src/androidTest/kotlin/com/makisimi/app/
├── VoiceTestSupport.kt                                        [B4] (nuevo) SpeechGatewayRule, las sustituciones de launchApp, el registro de resultados y la explicación falsos,
│                                                              una MicrophoneDenialMemory nueva en cada caso, también con la regla, y RealPermissionSpeechGateway para la prueba manual (D-18, H-66, H-99)
├── TranslatorVoiceTest.kt                                     [B4] (nuevo) botones, escucha, resultado, errores, interrupciones, tiempos, accesibilidad y la hoja con el font_scale real (H-68)
├── TranslatorVoicePermissionTest.kt                           [B4] (nuevo) explicación, cada fila de la tabla de D-05, ajustes y concesión; los dos diálogos con el font_scale real (H-66)
├── VoicePermissionManualTest.kt                               [B4] (nuevo) manual y fuera de la suite: el diálogo real del sistema con el puerto falso disponible (D-18)
├── TranslateScreenTest.kt                                     [B4] (modificado) estados de la voz; sin voz, «Traducir» al final de la fila; el contador con un parcial (H-69, H-72)
├── TranslatorKeyboardTest.kt                                  [B4] (modificado) SpeechGatewayRule; la hoja abierta por «Dictar» no abre el teclado; un toque tras «Ahora no» o tras un aviso sí;
│                                                              el cursor al escribir en medio del texto; tocar el campo durante la escucha; la memoria de las negativas vacía al empezar (H-66, H-71)
├── PopupAccessibilityTest.kt, IdentityShadowsTest.kt, DockKeyboardTest.kt  [B4] (modificados) SpeechGatewayRule; la ventana del lápiz con «Dictar»
├── FontScaleTest.kt                                           [B4] (modificado) SpeechGatewayRule con el servicio disponible: la ventana del lápiz con «Dictar» y la tarjeta «Voz» de Ajustes al 130 % y al 200 %; la hoja y los diálogos pasan a las dos clases de la voz (H-66, H-68, H-77)
├── SettingsTest.kt                                            [B4] (modificado, de la 005) launchApp con el puerto de voz fijado; la tarjeta «Voz», su texto de apoyo, cómo se anuncia y el orden con ella y sin ella (H-77, H-78)
├── MainActivityMockTest.kt                                    [B4] (modificado, de la 005) SpeechGatewayRule; las cinco tarjetas con la voz
├── SettingsTestSupport.kt                                     [B4] (modificado, de la 005) launchApp guarda y vuelve a declarar cualquier tipo que sustituya (H-67); resetSettings() devuelve voice_auto_translate a verdadero en @Before y en @After (H-28)
├── SettingsTestSupportTest.kt                                 [B4] (modificado, de la 005) la restauración también con los cuatro tipos que sustituye la 006 (H-67)
├── CatalogTestSupport.kt                                      [B4] (modificado) millisBetweenNodes sondea también las raíces de las demás ventanas, y millisUntilNode parte de una marca del hilo principal (RNF-002, H-57, H-97)
└── LegalDocumentTest.kt                                       [B5] (modificado, de la 005) la fecha nueva y lo que pasa con lo dictado (H-81)
app/src/androidTest/assets/legal/privacy_policy.txt            [B5] (modificado, de la 005; lo reescribe export_privacy_policy.py sin opciones) los bloques nuevos (D-16)

feature/settings/presentation/src/main/res/values/legal_privacy_policy.xml  [B5] (modificado, de la 005) legal_policy_date y legal_policy_date_label nuevas; apartados 3, 4, 6, 9 y 10 (D-16, H-81)
feature/settings/presentation/src/main/res/values/strings.xml  [B5] (modificado, de la 005) settings_analytics_explanation con «dictados» (A-07)
docs/privacidad/                                               (sin cambios en la 006) David escribe <fecha nueva>.html con --publish al publicar el bundle de tienda que la lleva (D-16)
docs/arquitectura.md                                           [B5] (modificado) :core:speech, el puerto, speechModule, DictationUseCases, la memoria de las negativas (el primer single con estado de un dominio, H-82), la tarjeta «Voz»
docs/diseno.md                                                 [B5] (modificado) el icono mic, el «Dictar» flotante, el campo de solo lectura, el indicador y su token, el anunciador y la etiqueta de confirmar de MakiConfirmDialog
docs/firebase.md                                               [B5] (modificado) voice_input_finished, voice_auto_translate, RECORD_AUDIO, el micrófono no obligatorio, la consulta de <queries>
                                                               y las respuestas del formulario de seguridad de los datos de Play (H-42)
AGENTS.md                                                      [B5] (modificado) :core:speech:connectedDebugAndroidTest, cómo se lanzan las dos pruebas manuales y el límite de android.speech,
                                                               AudioRecord y MediaRecorder; cómo se devuelve el permiso de micrófono a su estado inicial, marcas incluidas (H-93)
specs/002-traductor/spec.md                                    (modificado en el commit del código, P10) RNF-002 (§12.10, H-75)
specs/005-ajustes-y-acerca-de/spec.md                          (modificado en el commit del código, P10) RF-019 con su escenario y A-15 (§12.10)
specs/002-traductor/plan.md, specs/004-avatar-y-apariencia/plan.md, specs/005-ajustes-y-acerca-de/plan.md, specs/012-identidad-visual/plan.md
                                                               (modificados en la T02 de la 006, con la 004 y la 005 cerradas) «Revisada por la 006» (H-86)
```

**Cómo se relacionan.**

**El cableado.** `:app` añade `speechModule` a `koinModules()` en los dos motores, porque la voz no depende del avatar. `translateDomainModule` gana los casos de uso de la voz, `DictationUseCases` y un `single` de `MicrophoneDenialMemory`, que dura lo que el proceso. `viewModelOf(::TranslateViewModel)` resuelve solo el tercer parámetro. `settingsDomainModule` gana los tres de Ajustes. Ninguna feature conoce a la otra: la de Ajustes tiene su propia copia de la lectura de la bandera y de la opción, con los mismos nombres, como la 005 con la versión del catálogo (005 D-12).

**De la ventana al servicio.** El traductor sigue este orden:

1. **Disponibilidad.** `DictationController` pregunta a `CheckVoiceInputUseCase` si se ofrece la voz al crearse y con cada `ScreenStarted`, que la Route manda en `ON_START`. `VoiceUi.offered` enseña o esconde los dos «Dictar» (RF-001). Hasta la primera respuesta es falso, y «Dictar» aparece cuando llega (D-07, H-83).
2. **El toque.** `DictateClicked` llega al ViewModel. Si la hoja está cerrada, la abre como `Open(FieldFocus.None)`, sin foco ni teclado (RF-015). Después llama a `DictationController.dictate(borrador, máximo)`, que ignora el toque si no está en `Idle` sin diálogo.
3. **El permiso.** El controlador pregunta a `CheckMicrophoneUseCase` qué toca (D-05):
   - permiso real concedido: pasa en el acto a `Preparing` y lanza la escucha (RF-022);
   - no concedido con la denegación definitiva conocida en este proceso: abre `VoiceDialogUi.Denied` (RF-016);
   - si no: abre `VoiceDialogUi.Rationale` (RF-002).
4. **La petición.** «Continuar» hace que el ViewModel emita `RequestMicrophonePermission`. La Route, si no tiene ya una petición en curso, anota la explicación posible con `LocalMicrophoneRationale` y lanza `RequestPermission()` (H-96). En la respuesta vuelve a leerla y manda `MicrophonePermissionAnswered(granted, rationaleBefore, rationaleAfter)`. `AnswerMicrophonePermissionUseCase` la clasifica con la tabla de D-05 y la recuerda en `MicrophoneDenialMemory`:
   - concedido, con un dictado pendiente: escucha sin otro toque (RF-022);
   - denegación: aviso (RF-003);
   - denegación definitiva: el diálogo (RF-016).
5. **La escucha.** El controlador pasa a `Preparing` y, con TalkBack activo, espera `DICTATION_SCREEN_READER_DELAY_MILLIS` (D-11). Después recoge `DictateUseCase(finishRequests)` en el `viewModelScope`, con un canal de peticiones de terminar nuevo para ese dictado (H-73):
   - `Listening` muestra «Escuchando…» (RF-019);
   - cada `Heard(texto)` pone en `DictationUi.Listening.heard` el borrador más el parcial, recortado al techo sin aviso (RF-004);
   - «Terminar» manda una petición a ese canal (RF-020); las que llegan antes de `Listening` se descartan;
   - un `Preparing` después de `Listening` es el respaldo de idioma (D-19);
   - `Ended` vuelve a `Idle` y produce un resultado: `Recognized` o un aviso. Un `PermissionMissing` con el permiso de Maki Simi concedido es el del servicio (A-23). Al volver a `Idle`, el ViewModel muestra el aviso del traductor que retuvo durante el dictado, si lo hay (D-11, H-70).
6. **El resultado.** Con `Recognized`, el ViewModel aplica el resultado una sola vez:
   - guarda en `field_text` el texto compuesto y marca `field_dictated` (D-09);
   - pone la hoja en `Open(FieldFocus.Quiet)`: cuando ya no se dicta, el campo pide el foco sin teclado y manda `FieldFocusHandled` (D-10);
   - si se recortó, avisa `Trimmed` con el techo y no traduce (RF-023);
   - si no, con la opción activa y TalkBack inactivo, traduce con `request(source = Voice)` cuando el motor está listo (RF-017, A-24). Si el motor no está listo, no hace nada más (RF-018);
   - si no hubo aviso del recorte, emite el anuncio «Dictado terminado» (D-11).
7. **La traducción.** Sale por el `request` de siempre, con su espera, el cierre de la hoja al confirmarse y el registro de `translation_requested`, ahora con la fuente que diga `field_dictated`.

**Interrupciones.** El controlador cancela la escucha (RF-009, D-12):

- con «Cancelar»;
- con `ComposerDismissed`, que el ViewModel recibe al cerrar la hoja;
- con `ScreenStopped`, que la Route manda en el `ON_STOP` de su entrada de navegación y en el `onDispose` de su composición.

Cancelar la recogida cierra el `callbackFlow` del adaptador, que cancela y destruye el reconocedor, y `DictateUseCase` registra `cancelled`.

**Dentro del adaptador.** `listen` hace esto, todo en `dispatchers.main` (D-02):

1. comprueba que hay servicio; si no, emite `ServiceMissing` y termina;
2. crea el reconocedor y lo guarda en `ActiveRecognition` como la escucha en curso;
3. le pone `RecognitionListenerBridge`, que traduce cada llamada con `SpeechErrorCodes` y la primera alternativa e ignora `onBufferReceived`;
4. pide la escucha con el intent de `RecognizerIntents`;
5. en `awaitClose`, deja de tenerlo como la escucha en curso y lo cancela y destruye, cada llamada protegida y `destroy()` aunque `cancel()` falle.

`finishListening()` vuelve al hilo principal y llama a `stopListening()` sobre la escucha en curso, si la hay.

**Ajustes.** `SettingsViewModel` sigue en `Loading` hasta tener la primera lectura de las preferencias y la primera respuesta de su `CheckVoiceInputUseCase`, y vuelve a preguntar con cada `ScreenStarted`, que `AppSettingsRoute` manda en `ON_START`. Con `Loaded.voiceAutoTranslate` no nulo, `AppSettingsScreen` compone `VoiceCard` entre «Avatar» y «Privacidad» (RF-012, H-83). El interruptor manda `VoiceAutoTranslateToggled`. Dentro del `Mutex`, el ViewModel pide el contrario de lo guardado a `SetVoiceAutoTranslateUseCase`: con `Success` de la escritura registra `setting_changed` y devuelve `Saved` (RF-013); con `Failure` devuelve `Failed` sin registrar, y se avisa con `SaveFailed` (RF-014).

**Bloques.**

- **[B1]** deja el puerto, el adaptador, el manifiesto, el fake, la analítica, la preferencia, la petición nueva del lanzador y las reglas de imports, sin cambiar nada de lo que se ve. Termina con la lista de los servicios de reconocimiento de cada dispositivo (§9) y con la exploración del reconocedor real en el moto g84, con el guion de D-03. Si lo que encuentra contradice A-11, A-12, A-13 o RF-025, la tabla y la aclaración cambian antes de [B2]. Se cierra con `./gradlew test`, `./gradlew lint detekt`, `audit_modules.py` (módulo nuevo), `audit_security.py` (manifiesto), la revisión con `grep` del manifiesto fusionado y `check_forbidden_imports.py`.
- **[B2]** crea el dominio del traductor y de Ajustes con sus pruebas JVM.
- **[B3]** amplía el sistema de diseño, con `MakiComponentsTest` y el skill `android-compose-animations` (`scripts/audit_animations.py`) para el pulso. Su puerta son los casos del foco sin teclado de `MakiComponentsTest` en el moto g84, `maki_x86_64_api36` y `maki_x86_64_api26`; la sobrecarga de `String` no cambia, así que la búsqueda del catálogo no se toca (D-10, H-74).
- **[B4]** construye la pantalla, la hoja, los diálogos y la tarjeta, adapta las pruebas de la 002, la 005 y la 012 en el mismo commit que cada cambio, y pasa las instrumentadas en el moto g84 y en `maki_x86_64_api36`, `FontScaleTest` y los casos de letra grande de `TranslatorVoiceTest` y `TranslatorVoicePermissionTest` también en `maki_x86_64_55in`, y `TranslatorVoicePermissionTest`, `TranslatorKeyboardTest` y `MakiComponentsTest` también en `maki_x86_64_api26` (§9). Su puerta incluye los casos del lápiz y del foco de `TranslatorKeyboardTest` en esos tres dispositivos, porque aquí `TranslateInput` pasa a la sobrecarga nueva (D-10, H-74). Antes de cerrarlo, una comprobación con TalkBack en el moto g84 fija la espera de A-11 y el anuncio final (D-11, H-92).
- **[B5]** actualiza la política y los documentos y certifica.

## 4. Trazabilidad

En las instrumentadas, el texto entre comillas es la frase que da nombre al método en camelCase, como en las pruebas existentes. Las demás son de la JVM y llevan el nombre entre comillas invertidas; las de Python van en snake_case. Los requisitos son los de `spec.md`, con las aclaraciones A-04 a A-25 (H-80). Toda instrumentada que mira la voz fija el puerto de voz (D-18). Lo que no es una prueba sino una garantía de estructura se dice como tal.

| Requisito | Componentes que lo implementan | Prueba que lo demuestra |
|-----------|--------------------------------|-------------------------|
| RF-001 | `CheckVoiceInputUseCase` (bandera y `isAvailable`), `DictationController.onStarted` (al crearse y con cada `ScreenStarted`), `VoiceUi.offered`; `EntryButtons` (el «Dictar» flotante encima del lápiz, en la ventana `COMPOSE_WINDOW`) y `TranslateInput` («Dictar» al principio de la fila); `SystemSpeechRecognitionGateway.isAvailable` con la consulta de `<queries>` (D-02, D-07, D-13) | `CheckVoiceInputUseCaseTest`, en el traductor y en Ajustes con los mismos casos: «con la bandera apagada da falso sin preguntar al servicio», «con la bandera activa da lo que diga el servicio». `DictationControllerTest`: «al volver a primer plano vuelve a comprobar la bandera y el servicio». `TranslatorVoiceTest`: «dictarSeVeEncimaDelLapizYEnLaFilaDeTraducir», «conLaBanderaApagadaNoHayDictarEnNingunSitio», «sinServicioNoHayDictarEnNingunSitio», «alVolverAPrimerPlanoSinServicioDictarDesaparece». Certificación: «Dictar» con el servicio del moto g84 y la consulta en el manifiesto fusionado; sin «Dictar» en el dispositivo que la lista de §9 dé sin servicio o, si todos lo tienen, solo la prueba con el puerto falso, y así se escribe |
| RF-002 | `CheckMicrophoneUseCase` (sin permiso y sin definitiva conocida → `ShowRationale`), `DictationController.dictate` → `VoiceDialogUi.Rationale`, `confirmRationale` (solo con la explicación abierta → `RequestMicrophonePermission`, una vez, H-96), `dismissRationale`; `VoiceDialogs` con `MakiConfirmDialog`, compuesto después de `ComposerSheet` (D-07); `TranslateRoute` lanza `RequestPermission()`, con una sola petición en curso (H-96) | `DictationControllerTest`: «tocar Dictar sin permiso abre la explicación y no pide la escucha», «Continuar emite pedir el permiso», «Ahora no cierra la explicación sin pedir nada», «la explicación se repite en cada toque sin permiso», «dos Continuar seguidos piden el permiso una sola vez» (H-96). `TranslatorVoicePermissionTest`: «sinPermisoDictarMuestraLaExplicacionConContinuarYAhoraNo» (busca el diálogo por su título y compara su texto entero con el de RF-002, H-78), «continuarLanzaLaPeticionDelPermisoDeMicrofono» (el registro falso anota `RECORD_AUDIO`), «ahoraNoCierraSinPedirNadaYConservaElBorrador», «conElDictarFlotanteLaExplicacionQuedaEncimaDeLaHoja» (pulsa «Continuar» con `tapOnScreen`, H-31). Certificación: el diálogo real del sistema en el moto g84 y la captura de la explicación encima de la hoja abierta con el flotante |
| RF-003 | `AnswerMicrophonePermissionUseCase` (`Denied`), `DictationController.permissionAnswered` → aviso `VoiceNotice.MicrophoneDenied`; el borrador no se toca | `AnswerMicrophonePermissionUseCaseTest`: «la primera denegación con explicación posterior no es definitiva», «cerrar el diálogo sin responder la primera vez en el proceso no es definitivo». `DictationControllerTest`: «una denegación no definitiva avisa Sin micrófono y no escucha». `TranslatorVoicePermissionTest`, con la explicación fijada por `VoiceTestSupport` (D-18): «denegarAvisaSinMicrofonoYConservaElBorrador», «cerrarElDialogoSinResponderLaPrimeraVezAvisaYVuelveAExplicar». Certificación: denegar una vez en el moto g84, desde el estado inicial del permiso, y volver a tocar «Dictar» (H-93) |
| RF-004 | `DictateUseCase` (`Heard` con cada parcial con texto), `DictationController` (`DictationUi.Listening.heard` = `DictationText.compose(borrador, parcial, máximo).text`), `TranslateInput` (muestra `fieldDisplay`, y el contador lo cuenta, H-72) | `DictateUseCaseTest`: «cada parcial con texto se emite y los vacíos no». `DictationTextTest`: «con el borrador Hola y buenos días da Hola buenos días». `DictationControllerTest`: «el parcial se muestra tras el borrador y sustituye al anterior». `TranslatorVoiceTest`: «losParcialesSeVenTrasElBorradorYSustituyenAlAnterior». `TranslateScreenTest`: «duranteLaEscuchaElContadorCuentaElBorradorYElParcial» (H-72). `RecognitionListenerBridgeTest`: «elParcialEsElTextoEstableSeguidoDeLaColaProvisional», «laColaProvisionalComoTextoSueltoTambienEntraEnElParcial», «elFinalSoloUsaElTextoEstable» (A-27) |
| RF-005 | `DictateUseCase` (`Recognized`), `DictationController` → `DictationOutcome.Recognized`; `TranslateViewModel.applyDictation` (`field_text`, `field_dictated`, la hoja en `Open(FieldFocus.Quiet)`); `TranslateInput` con `TextFieldValue`, la selección al final y el foco sin teclado una sola vez (`FieldFocusHandled`); `MakiTextField(showKeyboardOnFocus = false)` solo mientras se atiende, y `Quiet` solo sin dictado, con el campo sin foco durante la escucha (D-10, H-71) | `DictateUseCaseTest`: «el final con texto termina con Recognized». `TranslateViewModelVoiceTest`: «el resultado se guarda como borrador tras el borrador anterior y pide el foco sin teclado una vez», «FieldFocusHandled consume la petición y cerrar la hoja la descarta». `MakiComponentsTest`: «elCampoSinTecladoAlEnfocarseNoLoAbreYAlTocarloSi», «devolverElTecladoAlEnfoqueConElCampoEnfocadoNoLoAbre». `TranslatorKeyboardTest`: «tocarElCampoDuranteLaEscuchaYTerminarNoAbreElTeclado» (también en `maki_x86_64_api26`, H-71). `TranslatorVoiceTest`: «conLaOpcionDesactivadaElResultadoQuedaConElCursorAlFinalYSinTeclado» (comprueba el campo enfocado con `assertIsFocused()`, lee `TextSelectionRange` del campo y `isKeyboardVisible()` tras esperar un tiempo fijo después de un control positivo en el mismo dispositivo, H-63) |
| RF-006 | `ObserveVoiceAutoTranslateUseCase` (falso), o TalkBack activo (A-24), en el controlador: `Recognized.autoTranslate` falso; `applyDictation` no traduce; `translate()` usa la fuente de `field_dictated` (D-09) | `DictationControllerTest`: «con TalkBack activo el resultado no pide traducir aunque la opción esté activa» (H-91). `TranslateViewModelVoiceTest`: «con la opción desactivada el resultado queda en el campo y Traducir lo envía con fuente voz», «tras editar un texto dictado la fuente sigue siendo voz». `TranslatorVoiceTest`: «conLaOpcionDesactivadaElResultadoQuedaConElCursorAlFinalYSinTeclado», «corregirYTraducirRegistraLaFuenteVoz» (con `FakeAnalyticsTracker` sustituido, D-18). Certificación con TalkBack y la opción activa: el resultado queda en la hoja (A-24) |
| RF-007 | `DictateUseCase`: `NoMatch` sin parciales, o un final vacío sin parciales → `NothingHeard` → aviso `VoiceNotice.NotHeard`; el campo nunca cambió porque los parciales no son borrador | `DictateUseCaseTest`: «silencio o sin coincidencia sin parciales termina con NothingHeard», «un final vacío sin parciales termina con NothingHeard». `DictationControllerTest`: «sin nada reconocido avisa No te escuché bien y no toca el borrador». `TranslatorVoiceTest`: «silencioSinParcialesAvisaYDevuelveElBorrador». Exploración y certificación con el interruptor de privacidad del micrófono (H-55) |
| RF-008 | `SpeechErrorCodes` (código → categoría de `SpeechFailure`), `DictateUseCase` (`DictationEnd.Failed(failure)` con la tabla de A-13, y el reintento de un «ocupado» o un inesperado antes de estar listo), `DictationController` (`SpeechFailure` → `VoiceNotice`; un `PermissionMissing` con el permiso de Maki Simi concedido, según `CheckMicrophoneUseCase`, es el del servicio: `ServiceMicrophoneDenied`, A-23), `TranslateRoute` (texto) | `SpeechErrorCodesTest`: «cada código del servicio da su categoría», «un código desconocido es inesperado y conserva su número». `DictateUseCaseTest`: «cada fallo del servicio termina con su fallo según A-13», «un ocupado antes de estar listo se reintenta una vez y el segundo avisa», «un inesperado tras estar listo no se reintenta». `DictationControllerTest`: «cada fallo del dictado da su aviso y devuelve el borrador», «sin permiso del servicio con el de Maki Simi concedido avisa que el servicio no tiene micrófono y no lo recuerda como una negativa» (H-90). `TranslatorVoiceTest`: «cadaErrorDelServicioAvisaYDevuelveElBorrador» (los cuatro ejemplos de la spec). Exploración: los códigos del moto g84 en modo avión con `es-PE` y con `es`, y con el micrófono quitado al servicio (D-03, H-90). Certificación: modo avión (el resultado depende del servicio, A-13) y el servicio sin micrófono (H-90) |
| RF-009 | `DictationController.cancel` desde «Cancelar» (`CancelDictationClicked`), desde `ComposerDismissed` y desde `ScreenStopped` (la Route, con `LifecycleEventEffect(ON_STOP)` y con el `onDispose` de un `DisposableEffect`); cambiar de sección exige cerrar antes la hoja, cuyo velo tapa la píldora; cancelar la recogida cierra el `callbackFlow` del adaptador (`cancel()` y `destroy()`); nada del dictado en `SavedStateHandle` (D-12) | `DictationControllerTest`: «cancelar deja el campo como estaba y descarta lo que llegue después». `TranslateViewModelVoiceTest`: «cerrar la hoja durante la escucha la cancela y conserva el borrador», «ScreenStopped durante la escucha la cancela». `FakesTest`: «el reconocedor falso anota la cancelación al dejar de recogerlo». `TranslatorVoiceTest`: «cancelarDevuelveElBorrador», «cerrarLaHojaDuranteLaEscuchaLaCancela» (el único camino del usuario hacia otra sección, H-36), «pasarASegundoPlanoDuranteLaEscuchaLaCancela» (`ActivityScenario.moveToState(CREATED)`). Garantía de estructura: el `onDispose` también manda `ScreenStopped`. Certificación: Inicio, pantalla apagada y una llamada en pantalla completa durante la escucha en el moto g84; el indicador de privacidad del micrófono desaparece |
| RF-010 | `DictateUseCase` pide `SpeechRequest(SpeechLanguage.Peru)`; `RecognizerIntents` pone `EXTRA_LANGUAGE` con la etiqueta, sin elegir servicio ni paquetes | `DictateUseCaseTest`: «pide es-PE y emite Preparando y Escuchando al avisar el servicio». `RecognizerIntentsTest`: «laPeticionLlevaModeloLibreIdiomaParcialesUnaAlternativaYElPaquete», «losExtrasDeLaPeticionSonExactamenteLosPermitidos». Exploración y certificación con el servicio del moto g84 |
| RF-011 | `DictateUseCase` registra `VoiceInputFinished(VoiceDurationRange.of(duración), resultado)` una vez, también al cancelarse; `AnalyticsEventMapper` | `VoiceDurationRangeTest`: «4,9 s, 5 s, 15 s y 15,1 s dan lt_5s, 5_15s, 5_15s y gt_15s». `DictateUseCaseTest`: «registra voice_input_finished una vez con su tramo y su resultado», «cancelar la recogida registra cancelled», «el respaldo de idioma y el reintento no registran un segundo evento», «la duración cuenta desde la primera petición». `DictationControllerTest`: «la explicación y la denegación no registran nada». `AnalyticsEventMapperTest`: «el fin de un dictado viaja como voice_input_finished con duration_range y result». DebugView en la certificación |
| RF-012 | `UserPreferencesRepository.voiceAutoTranslate` (verdadero sin guardar), `CheckVoiceInputUseCase` y `ObserveVoiceAutoTranslateUseCase` de Ajustes, `SettingsViewModel` (`Loading` hasta la primera lectura y la primera comprobación de la voz; `Loaded.voiceAutoTranslate`, nulo sin voz, H-83), `VoiceCard` con `MakiSwitchRow` entre «Avatar» y «Privacidad» | `DataStoreUserPreferencesRepositoryTest`: «traducir al terminar de dictar vale activado sin guardar». `CheckVoiceInputUseCaseTest` (Ajustes): «con la bandera apagada o sin servicio da falso». `SettingsViewModelTest`: «con la voz ofrecida el estado lleva la opción guardada», «al volver a Ajustes vuelve a comprobar si se ofrece la voz», «hasta saber si se ofrece la voz sigue cargando y la opción llega con las demás» (H-83). `SettingsTest`, con el puerto fijado: «laTarjetaVozVaEntreAvatarYPrivacidadConLaOpcionActivada» (con el texto de apoyo entero de RF-012, H-78), «sinVozNoHayTarjetaVozYElOrdenEsElDeLa005», «elInterruptorDeLaVozSeAnunciaConSuNombreSuTextoDeApoyoYSuEstado» (H-77). `FontScaleTest`, con `SpeechGatewayRule` y el servicio disponible: el caso de Ajustes de la 005 comprueba la tarjeta «Voz» entera al 130 % y al 200 % (H-77). `MainActivityMockTest`, con `SpeechGatewayRule`: «ajustesMuestraLasCincoTarjetasEnOrdenConLaVoz» (adaptada de la 005). Certificación con TalkBack: el nombre, el texto de apoyo y el estado de la tarjeta (H-77) |
| RF-013 | `SetVoiceAutoTranslateUseCase` (guarda si cambia y, con `Success`, registra `SettingChanged(SettingChange.VoiceAutoTranslate(enabled))`), `SettingsViewModel` (`VoiceAutoTranslateToggled` en el `Mutex`), `AnalyticsEventMapper` | `SetVoiceAutoTranslateUseCaseTest`: «desactivar guarda y registra voice_auto_translate off», «la opción ya guardada no guarda ni registra». `SettingsViewModelTest`: «conmutar la opción la desactiva cuando se guarda», «dos conmutaciones seguidas desactivan y activan». `AnalyticsEventMapperTest`: «la opción de la voz viaja como setting_changed con voice_auto_translate y on u off». `SettingsTest`: «desactivarLaOpcionSeGuardaTrasReiniciar» (`resetSettings()` la vuelve a activar antes y después, H-28). DebugView en la certificación |
| RF-014 | `setVoiceAutoTranslate` devuelve `Failure(Storage)`; `SetVoiceAutoTranslateUseCase` devuelve `Failed` sin registrar; `SettingsViewModel` emite `SaveFailed`; el interruptor sigue a lo guardado | `DataStoreUserPreferencesRepositoryTest`: «una escritura fallida de la opción devuelve el fallo y no lanza». `SetVoiceAutoTranslateUseCaseTest`: «si la escritura falla devuelve fallo y no registra», con `failWrites`. `SettingsViewModelTest`: «una escritura fallida de la opción la deja como estaba y avisa una vez». `SettingsTest`: «siNoSePuedeGuardarLaOpcionSigueActivadaYSeAvisa» |
| RF-015 | `TranslateViewModel` con `DictateClicked` y la hoja cerrada: la abre como `Open(FieldFocus.None)` antes de `dictate`; `ComposerSheet` solo pide foco y teclado con `Open(FieldFocus.Keyboard)` | `TranslateViewModelVoiceTest`: «Dictar con la hoja cerrada la abre sin teclado». `TranslatorVoiceTest`: «dictarConLaHojaCerradaLaAbreSinTecladoYMuestraPreparando». `TranslatorKeyboardTest`: «abrirLaHojaConDictarNoAbreElTeclado», «trasAhoraNoConLaHojaAbiertaPorDictarUnToqueEnElCampoAbreElTeclado», «trasUnAvisoConLaHojaAbiertaPorDictarUnToqueEnElCampoAbreElTeclado» (también en `maki_x86_64_api26`, H-29) |
| RF-016 | `AnswerMicrophonePermissionUseCase` (`DeniedPermanently`, recordada en `MicrophoneDenialMemory`), `CheckMicrophoneUseCase` (la definitiva conocida → `ShowDenied`), `DictationController` (`VoiceDialogUi.Denied`; `openAppSettings`), `OpenAppSettingsUseCase` → `ExternalRequest.AppSettings`, que con `Opened` olvida la definitiva; «Abrir ajustes» con `confirmClickLabel` (H-76); `IntentExternalAppLauncher` (`ACTION_APPLICATION_DETAILS_SETTINGS` con el paquete del entorno) | `AnswerMicrophonePermissionUseCaseTest`: «denegar tras haber podido explicar es definitiva», «denegar sin explicación tras otra negativa en el proceso es definitiva», «cerrar el diálogo dos veces seguidas sin responder es definitiva» (H-24). `CheckMicrophoneUseCaseTest`: «la definitiva conocida muestra su diálogo sin preguntar», «con el permiso concedido olvida lo sabido de las negativas». `TranslateDomainModuleTest`: «los tres casos de uso del permiso comparten la memoria de las negativas» (H-82). `DictationControllerTest`: «una denegación definitiva abre su diálogo y el siguiente toque lo repite sin explicación», «Abrir ajustes cierra el diálogo si se abrió y si no lo deja abierto», «tras abrir los ajustes el siguiente toque vuelve a explicar y a preguntar» (H-54). `OpenAppSettingsUseCaseTest`: «pide la ficha de la app y dice si se abrió», «abrir los ajustes olvida la definitiva pero no la negativa», «si la ficha no se abre no olvida nada» (H-82). `TranslatorVoicePermissionTest`: «unaSegundaDenegacionAbreElDialogoDeAjustesYElSiguienteToqueLoRepite» (con el texto entero de RF-016, H-78), «laDefinitivaDeAndroidOchoADiezAbreElDialogoDeAjustes» (explicación antes verdadera y después falsa), «abrirAjustesPideLaFichaDeLaApp», «abrirAjustesSeAnunciaComoAbrirLosAjustesDelTelefono» (H-76), «trasAbrirAjustesElSiguienteToqueVuelveAPreguntar». `IntentExternalAppLauncherTest`: «laFichaDeLaAppLanzaApplicationDetailsSettingsConElPaqueteDelEntorno». Certificación, cada secuencia desde el estado inicial del permiso (§9, H-93): segunda denegación en el moto g84 (Android 11 o más), «Preguntar siempre» desde la ficha y vuelta, y «No volver a preguntar» en Android 8 a 10 con `VoicePermissionManualTest` |
| RF-017 | `ObserveVoiceAutoTranslateUseCase` (verdadero) y TalkBack inactivo (A-24), `applyDictation` → `request(text, source = InputSource.Voice, closeComposer = true)` si el motor está listo y no se recortó; la espera y el cierre de 002 D-15 y D-19 | `TranslateViewModelVoiceTest`: «con la opción activa y el motor listo el resultado se traduce con fuente voz y la hoja se cierra con el campo vacío», «con otra frase signándose la nueva la sustituye», «con la opción activa y sin señas avisa No hay señas y la hoja queda abierta con el texto» (A-09, H-78). `TranslatorVoiceTest`: «elResultadoSeTraduceSoloYLaHojaSeCierraConElCampoVacio» (con `FakeAnalyticsTracker` sustituido: `source = voice`, D-18) |
| RF-018 | `applyDictation` no traduce con el motor sin listo; `EngineStatus` de la 002 ya muestra el motivo; nada vuelve a intentarlo | `TranslateViewModelVoiceTest`: «con el motor cargando el resultado queda en el campo y no se envía al quedar listo». `TranslatorVoiceTest`: «conElMotorCargandoElResultadoQuedaEnLaHoja» (con `FakeSignAvatarGateway` sin listo y su monitor, con el patrón de `CatalogEngineStatesTest`, D-18) |
| RF-019 | `DictateUseCase` (`Listening` con `Ready`, o con el primer parcial si el servicio no avisa), `DictationController` (`DictationUi.Listening`), `DictationBar` (`MakiListeningIndicator(active = true)`, «Terminar», «Cancelar»), `TranslateInput` (solo lectura y sin foco, sin «Limpiar», H-71), `ComposerSheetContent` (sin vista previa ni fila de «Traducir») | `DictateUseCaseTest`: «un parcial antes del aviso de listo cuenta como listo». `TranslateViewModelVoiceTest`: «durante la escucha Traducir y Limpiar están deshabilitados y no se pide la vista previa». `MakiComponentsTest`: «elCampoDeSoloLecturaNoAbreElTecladoNiCambiaSuTexto». `TranslatorVoiceTest`: «alAvisarListoSeVeEscuchandoConTerminarYCancelarSinLimpiarNiVistaPrevia», «elCampoNoSeEditaMientrasEscucha» |
| RF-020 | «Terminar» → `FinishDictationClicked` → `DictationController.finish` → el canal de ese dictado → `DictateUseCase`, que solo atiende las peticiones desde `Listening` (H-73), llama a `finishListening()` y abre la gracia de 5 s; el adaptador llama en el hilo principal a `stopListening()` sobre la escucha en curso de `ActiveRecognition` (D-02) | `DictateUseCaseTest`: «terminar pide finishListening y se queda con el final», «si tras terminar el servicio no entrega nada en 5 s termina con el último parcial», «una petición de terminar antes de Escuchando se descarta» (H-73). `ActiveRecognitionTest`: «terminar con una escucha activa la alcanza», «sin escucha no alcanza nada», «cerrar una escucha anterior no borra la actual». `DictationControllerTest`: «Terminar en Preparando no hace nada», «un Terminar tardío no termina el dictado siguiente» (H-73). `TranslatorVoiceTest`: «terminarSeQuedaConLoReconocido». Exploración (paso obligatorio de D-03) y certificación: con «Terminar» antes de 5 s, el final del servicio llega en menos de 1 s, no a los 5 s de la gracia (H-22) |
| RF-021 | `DictateUseCase`: `LanguageRejected` con `Peru` antes de cualquier parcial con texto → vuelve a `Preparing` y hace una sola petición más con `Spanish`; rechazada otra vez, o tras un parcial con texto → `Failed(LanguageRejected)` (D-19) | `DictateUseCaseTest`: «es-PE rechazado repite una sola vez con es», «es-PE y es rechazados terminan sin español tras dos peticiones», «un rechazo tras estar listo y sin texto vuelve a Preparando y el plazo de 30 s empieza con el segundo listo», «un rechazo tras un parcial con texto no repite». `TranslatorVoiceTest`: «respaldoDeIdiomaPideEsYEscucha», «sinEspanolAvisaTrasDosPeticiones». Sin red (A-26): `SpeechErrorCodesTest`: «un rechazo del idioma sin red es un fallo de red», «un rechazo del idioma con red sigue siendo del idioma», «los demás códigos no preguntan por la red y dan su categoría»; `RecognitionListenerBridgeTest`: «unRechazoDelIdiomaConRedEsDelIdiomaYSinRedEsDeRed»; `ConnectivityNetworkStatusTest`: «elPermisoDelEstadoDeLaRedEstaConcedido», «hayRedSiLaRedActivaTieneInternet»; el dominio ya termina un `Network` sin respaldo («cada fallo del servicio termina con su fallo según A-13»). Exploración: si el servicio acepta `es` y en qué orden llegan el listo y el rechazo (D-03) |
| RF-022 | `CheckMicrophoneUseCase` (`Listen`) y `permissionAnswered(Granted)` con un dictado pendiente: `Preparing` en el acto y la recogida de `DictateUseCase`; `ComposerSheet` cierra el teclado y quita el foco al pasar a `Preparing` | `DictationControllerTest`: «con el permiso concedido el toque pasa a Preparando y pide la escucha», «conceder el permiso pide la escucha sin otro toque», «con el permiso concedido de nuevo el siguiente toque escucha aunque antes fuera definitiva», «una respuesta sin dictado pendiente no escucha y recuerda la negativa» (H-62). `TranslatorVoiceTest`: «dictarConElTecladoAbiertoLoCierraYMuestraPreparando». `TranslatorVoicePermissionTest`: «concederEmpiezaLaEscuchaSinOtroToque», «conElPermisoConcedidoDespuesDeAjustesDictarEscuchaSinExplicacion». Certificación: conceder en el diálogo real y que la escucha empiece sola, sin que el teclado vuelva al devolver el foco a la hoja (H-59) |
| RF-023 | `DictationText.compose` (recorta al techo de la 002 y dice cuánto quitó y a cuánto); `applyDictation` avisa `Trimmed(techo)` una vez, no anuncia «Dictado terminado» y no traduce | `DictationTextTest`: «lo que no cabe en el máximo se recorta y dice cuánto se quitó», «con el borrador por encima del máximo el techo es el borrador y lo dictado no cabe» (H-34). `TranslateViewModelVoiceTest`: «un dictado recortado avisa una vez y no se traduce solo», «un dictado recortado anuncia solo el aviso del recorte» (H-33), «los parciales que no caben se recortan sin aviso». `TranslatorVoiceTest`: «unDictadoRecortadoAvisaUnaVezYNoSeTraduce» |
| RF-024 | `DictateUseCase`: a los `DICTATION_LISTEN_LIMIT_MILLIS` desde `Ready` llama a `finishListening()` y sigue como con «Terminar» | `DictateUseCaseTest`: «a los 30 s desde Escuchando pide terminar y se queda con lo reconocido», «el plazo de 30 s empieza al avisar listo, no al pedir la escucha» (reloj virtual). Certificación: hablar más de 30 s en el moto g84, con el final en menos de 1 s tras los 30 s |
| RF-025 | `DictateUseCase`: final vacío o `NoMatch` después de un parcial con texto → `Recognized(último parcial)` | `DictateUseCaseTest`: «un final vacío tras un parcial termina con el último parcial», «sin coincidencia tras un parcial termina con el último parcial». `TranslatorVoiceTest`: «unFinalVacioTrasUnParcialSeQuedaConElParcial» |
| RF-026 | `CheckVoiceInputUseCase` en cada `ON_START`; `SystemSpeechRecognitionGateway.listen` comprueba el servicio y emite `ServiceMissing`; `DictateUseCase` → `Failed(ServiceMissing)`; `DictationController` avisa `VoiceNotice.Unavailable` y pone `offered` en falso | `DictateUseCaseTest`: «sin servicio al pedir la escucha termina con ServiceMissing y registra error_unavailable». `DictationControllerTest`: «el servicio ausente al pedir la escucha avisa y oculta Dictar». `TranslatorVoiceTest`: «servicioAusenteAlDictarAvisaYOcultaDictar». Exploración: qué servicio toma el relevo al desactivar la app de Google en el moto g84, y qué dan la comprobación y la escucha si no se reasigna (H-98); certificación quitando el servicio con `adb`, con la app en primer plano (§9, H-84) |
| RNF-001 | `core/speech/src/main/AndroidManifest.xml` (solo `RECORD_AUDIO`, el micrófono con `required="false"`, la consulta del servicio y `ACCESS_NETWORK_STATE`, que la app ya declaraba, A-26); `RecognizerIntents` con una lista cerrada de extras; `RecognitionListenerBridge` ignora `onBufferReceived`; `check_forbidden_imports.py` (`android.speech` solo en `core/speech/`; `AudioRecord` y `MediaRecorder` en ningún sitio del código de producción, también con comodín o nombre completo); la analítica solo lleva tramos y resultados. Garantía de estructura: ningún tipo del puerto ni del dominio lleva audio | `RecognizerIntentsTest`: «losExtrasDeLaPeticionSonExactamenteLosPermitidos». `RecognitionListenerBridgeTest`: «unBufferDeAudioNoProduceEvento». `test_checks.py`: «test_android_speech_fuera_de_core_speech_termina_con_1», «test_audiorecord_o_mediarecorder_en_cualquier_sitio_termina_con_1», «test_audiorecord_con_import_comodin_o_nombre_completo_termina_con_1». `FakeAnalyticsTracker` falla ante cualquier parámetro fuera de la lista. Revisión con `grep` del manifiesto fusionado de release (`uses-permission`, `uses-feature` y `<queries>`) frente a la lista de `docs/firebase.md` en [B1] y en la certificación; `audit_security.py`, para los componentes exportados (H-64) |
| RNF-002 | `DictationController` pasa a `Preparing` en el acto, sin esperar a ninguna consulta (la espera de TalkBack va después de mostrar «Preparando…»); cada parcial solo cambia `DictationUi.Listening.heard`, que solo lee `TranslateInput` (002 RNF-001) | `DictationControllerTest`: «con el permiso concedido el toque pasa a Preparando y pide la escucha». `TranslatorVoiceTest`, en el moto g84: «preparandoSeVeEnMenosDe100MsDesdeElToque», «cadaParcialSeVeEnMenosDe300MsEnLaMediana» (con `millisUntilNode`, que sondea también la ventana de la hoja y empieza en una marca de `SystemClock.elapsedRealtime()` tomada en el hilo principal, en el mismo `Runnable` que despacha el toque o que llama a `fake.emit`, H-97; un dictado de calentamiento y la mediana de cinco medidas, como la 003, H-57) |
| RNF-003 | Nombres «Dictar», «Terminar dictado» y «Cancelar dictado» (los dos últimos con `Modifier.semantics`); `MakiListeningIndicator` sin región viva y con el texto siempre visible; `TranslateInput` oculto a la accesibilidad mientras escucha; `PhraseStrip(announce = !isDictating)`; con TalkBack, la escucha se pide tras `DICTATION_SCREEN_READER_DELAY_MILLIS`; `MakiAnnouncer` en la pantalla («Dictado terminado» una vez, solo sin aviso); `DictationBar` con `FlowRow` y el estado leído «Dictado en curso» en las dos fases (A-25); los avisos del traductor retenidos hasta `Idle` (A-25); con TalkBack, el resultado en el campo (A-24); los diálogos con `MakiConfirmDialog`, y «Abrir ajustes» con `confirmClickLabel` (D-11, H-76) | `MakiComponentsTest`: «elIndicadorDeEscuchaMuestraSuTextoYNoEsRegionViva», «elAnunciadorEstaEnElArbolDeAccesibilidadConLimitesNoVacios». `DictationControllerTest`: «con TalkBack activo Preparando se ve en el acto y la escucha se pide tras la espera». `TranslatorVoiceTest`: «losBotonesDelDictadoTienenSuNombre», «mientrasEscuchaLaFranjaNoEsRegionVivaYElCampoNoSeLee», «elEstadoSeLeeIgualAlPrepararYAlEscuchar» (H-92), «alTerminarSeAnunciaDictadoTerminadoUnaVez» y, con el `font_scale` real del sistema puesto antes de `launchApp`, «conLaLetraAlCientoTreintaYAlDoscientosLaHojaDuranteLaEscuchaSeLeeEntera», que antes de medir comprueba que el estado se maquetó con la escala pedida (`layoutInput.density.fontScale`), porque la hoja es una ventana propia y `LocalDensity` no le llega (H-68). `TranslatorVoicePermissionTest`, con el `font_scale` real a 2,0 y el registro y la explicación falsos: «conLaLetraAlDoscientosLosDosDialogosDelMicrofonoSeLeenEnteros» (H-66). `TranslateViewModelVoiceTest`: «un aviso del motor durante la escucha no se muestra hasta terminar» (H-70). `DictationControllerTest`: «con TalkBack activo el resultado no pide traducir aunque la opción esté activa» (H-91). Los casos de letra grande, también en `maki_x86_64_55in`. Certificación: TalkBack en el moto g84 con los dos «Dictar», la opción activa y desactivada, y «Quitar animaciones» activado y desactivado; antes de cerrar [B4], a la velocidad por defecto y en las dos entradas, si TalkBack sigue hablando al abrirse el micrófono, si lee el cambio del estado y si «Dictado terminado» se oye (H-92); enfocar y pulsar «Terminar» durante la escucha y anotar si su nombre entra en el resultado (H-91); «Abrir ajustes» anunciado como abrir los ajustes del teléfono (H-76) |
| RNF-004 | `legal_privacy_policy.xml` con `legal_policy_date` y `legal_policy_date_label` nuevas y los apartados 3, 4, 6, 9 y 10 (D-16, A-21); `app/src/androidTest/assets/legal/privacy_policy.txt`, regenerado con `export_privacy_policy.py` sin opciones; `settings_analytics_explanation`; `docs/firebase.md` | `LegalDocumentTest` (de la 005): «losTextosLegalesSonIgualesASusReferencias», que compara la copia de la app con la referencia regenerada bloque a bloque, y «laPoliticaMuestraLaFechaNuevaYLoQuePasaConLoDictado», con las frases nuevas de los apartados 3 y 4 (H-81), sin red. `test_export_privacy_policy.py` (de la 005): «test_la_referencia_de_las_pruebas_del_telefono_esta_al_dia». `check_licenses.py` sobre los recursos reales: las dos fechas son la misma, regla que vigila «test_la_fecha_legible_distinta_de_la_iso_termina_con_1» (H-20). Si la versión de la 005 ya está en `docs/privacidad/`, el script sin opciones solo termina con 0 porque la fecha es otra. `SettingsTest` (de la 005): la explicación con «dictados». Certificación en modo avión y, si David ya publicó, la página subida es `docs/privacidad/<fecha nueva>.html`; la respuesta del formulario sobre el audio, contrastada con la definición de «recogida» de Play y con la fuente en el commit (H-81) |
| Caso límite: micrófono en uso por otra app | A-13: el «ocupado» y el error de audio son `MicrophoneBusy`, con un reintento antes de estar listo; silencio → RF-007 | `DictateUseCaseTest`: «cada fallo del servicio termina con su fallo según A-13», «un ocupado antes de estar listo se reintenta una vez y el segundo avisa». Certificación: grabar con otra app (o un vídeo en la cámara) y dictar en el moto g84 |
| Caso límite: final vacío con parciales previos | RF-025 | Las de RF-025 |
| Caso límite: dictado más largo que el límite, o borrador ya en el máximo o por encima | RF-023, con el techo de la 002 (D-08) | Las de RF-023 y `DictationTextTest`: «con el borrador lleno no cabe nada y se quita todo lo dictado» |
| Caso límite: bandera desactivada | `AppConfigRepository` solo cambia al activarse en el arranque (001 D-07) | `CheckVoiceInputUseCaseTest` y `TranslatorVoiceTest`: «conLaBanderaApagadaNoHayDictarEnNingunSitio». Garantía de estructura: ninguna pieza de la 006 activa la configuración |
| Caso límite: varios servicios de voz instalados | `SpeechRecognizer.createSpeechRecognizer(context)`, sin `ComponentName`: el predeterminado del sistema | Garantía de estructura. Exploración: el servicio predeterminado del moto g84 y su versión, anotados en D-03 y en `verification.md` |
| Caso límite: números y puntuación | El texto se envía tal cual; el motor decide | `DictationTextTest`: «el dictado se añade sin cambiar su texto» |
| Caso límite: muerte del proceso durante la escucha | Los parciales viven en `DictationUi`, nunca en `field_text`; `field_dictated` solo cambia al aplicar un resultado | `TranslateViewModelVoiceTest`: «tras la muerte del proceso durante la escucha el borrador es el de antes de dictar» (un `SavedStateHandle` con lo que quedó guardado). Certificación: `adb shell am kill` con la app en segundo plano tras empezar a dictar |
| Caso límite: muerte del proceso con el diálogo de permiso del sistema abierto | La respuesta se pierde (A-10, A-31, D-05): el sistema guarda el permiso elegido, pero la app no se recrea, no recibe la respuesta, no la clasifica ni la recuerda y no empieza la escucha; el siguiente toque comprueba el permiso real. Si algún sistema la entregara, sin dictado pendiente no empieza nada (H-62) | `DictationControllerTest`: «una respuesta sin dictado pendiente no escucha y recuerda la negativa» (el caso de un sistema que sí la entregue). Garantía de estructura: el controlador nuevo no tiene borrador ni máximo guardados. Certificación (T148, hecha): en el moto g84, con `adb shell run-as com.makisimi.app.dev kill <pid>` y el diálogo abierto, se concedió; la respuesta no llegó y la escucha no empezó, así que A-10 y §6 pasaron a «la respuesta se pierde» (A-31, H-100) |
| Caso límite: cambio del modo oscuro durante la escucha | `MainActivity` no se recrea (`configChanges` con `uiMode`); nada de la 006 escucha la configuración | `TranslatorVoiceTest`: «cambiarElModoOscuroDuranteLaEscuchaNoLaInterrumpe», que simula el cambio con `UiModeManager.setApplicationNightMode(MODE_NIGHT_YES)`, como `UiModeTest`, con `assumeTrue` de la API 31 y su motivo; `resetSettings()` lo devuelve a `MODE_NIGHT_AUTO` en `@After` (H-27) |
| Caso límite: segundo toque durante «Preparando…» | `DictationController.dictate` ignora el toque fuera de `Idle`; los dos «Dictar» se ocultan o se deshabilitan | `DictationControllerTest`: «un segundo toque durante Preparando se ignora» |
| Caso límite: tocar el campo durante la escucha | `MakiTextField(readOnly = true)` y, mientras se dicta, sin poder tener el foco (`focusProperties { canFocus = false }`); `Quiet` solo se atiende sin dictado (D-10, H-71) | `MakiComponentsTest` y `TranslatorVoiceTest`: «elCampoNoSeEditaMientrasEscucha». `TranslatorKeyboardTest`: «tocarElCampoDuranteLaEscuchaYTerminarNoAbreElTeclado» |
| Caso límite: el dictado del teclado activo al tocar «Dictar» | `ComposerSheet` cierra el teclado y quita el foco al pasar a `Preparing`; si el servicio responde ocupado, el reintento y RF-008 | `TranslatorVoiceTest`: «dictarConElTecladoAbiertoLoCierraYMuestraPreparando». Exploración y certificación: el dictado de Gboard abierto en el moto g84 |
| Caso límite: una alarma u otra app toma el audio | Lo que informe el servicio (RF-008) o silencio (RF-007) | Las de RF-008 y RF-007. Certificación con una alarma |
| Caso límite: el interruptor de privacidad del micrófono bloqueado (Android 12 o más) | Su diálogo de desbloqueo solo pausa la app: la escucha sigue y se aplica lo que informe el servicio (RF-007 o RF-008); el borrador no cambia (A-16, H-55) | Las de RF-007 y RF-008. Exploración: qué entrega el servicio y si avisa de listo; si no avisa, el plazo de listo da «No se pudo usar…» con un no fatal, y se acepta (§8). Certificación en el moto g84 |
| Caso límite: la vista previa durante la escucha | La vista previa sigue a `fieldText`, que no cambia hasta el resultado | `TranslateViewModelVoiceTest`: «durante la escucha Traducir y Limpiar están deshabilitados y no se pide la vista previa» |
| Caso límite: lo que llega después de «Cancelar» | La recogida está cancelada y el `callbackFlow` cerrado | `DictationControllerTest`: «cancelar deja el campo como estaba y descarta lo que llegue después» |
| Caso límite: varias alternativas | `RecognitionListenerBridge` toma la primera; `RecognizerIntents` pide una | `RecognitionListenerBridgeTest`: «listoParcialYFinalSeConviertenEnSusEventosConLaPrimeraAlternativa» |
| Caso límite: palabras tapadas con asteriscos | Se envían tal cual; la app no toca el filtro del servicio | `RecognizerIntentsTest`: «losExtrasDeLaPeticionSonExactamenteLosPermitidos», sin ninguno de filtro |
| Caso límite: sonidos y micrófono de auriculares | Los decide el servicio | Certificación con auriculares Bluetooth si hay unos a mano |
| Caso límite: «Solo esta vez» y restablecimiento automático | Cada toque comprueba el permiso real; ninguna de las dos cosas marca la denegación definitiva | `DictationControllerTest`: «con el permiso concedido de nuevo el siguiente toque escucha aunque antes fuera definitiva», «perder el permiso concedido vuelve a mostrar la explicación». Certificación: «Solo esta vez» en el moto g84 |
| Caso límite: cerrar el diálogo del sistema sin responder | `AnswerMicrophonePermissionUseCase`: la primera vez en el proceso no es definitiva → RF-003; con otra negativa ya vista en el proceso se trata como definitiva → RF-016, y «Abrir ajustes» deja volver a preguntar (A-10, H-24) | `AnswerMicrophonePermissionUseCaseTest`: «cerrar el diálogo sin responder la primera vez en el proceso no es definitivo», «cerrar el diálogo dos veces seguidas sin responder es definitiva». `TranslatorVoicePermissionTest`: «cerrarElDialogoSinResponderLaPrimeraVezAvisaYVuelveAExplicar». Certificación: cerrar el diálogo tocando fuera, una vez y dos, en el moto g84, desde el estado inicial del permiso (H-93) |
| Caso límite: volver de los ajustes del teléfono sin conceder | `OpenAppSettingsUseCase` olvida la definitiva al abrirse la ficha; el siguiente toque sigue RF-002 (A-10, H-54) | `DictationControllerTest`: «tras abrir los ajustes el siguiente toque vuelve a explicar y a preguntar». `TranslatorVoicePermissionTest`: «trasAbrirAjustesElSiguienteToqueVuelveAPreguntar». Certificación: «Preguntar siempre» en la ficha del moto g84 |
| Caso límite: el servicio desaparece entre la comprobación y el toque | RF-026 | Las de RF-026 |
| Caso límite: otra frase signándose o en espera | `canDictate` falso con `awaitingStart`; la nueva frase sustituye a la que suena, como con «Traducir» | `TranslateViewModelVoiceTest`: «Dictar está deshabilitado mientras se espera el inicio», «con otra frase signándose la nueva la sustituye» |
| Caso límite: sin red (modo avión) | «Dictar» no depende de la red; el resultado lo decide el servicio (A-13) | Exploración: los códigos en modo avión (D-03). Certificación en modo avión (P9) |
| Caso límite: «Ahora no» con la hoja abierta por el «Dictar» flotante | La hoja queda abierta sin teclado; tocar el campo lo abre, porque `showKeyboardOnFocus` solo es falso mientras se atiende un resultado (D-10) | `TranslatorVoicePermissionTest`: «ahoraNoCierraSinPedirNadaYConservaElBorrador», que pulsa con `tapOnScreen`. `TranslatorKeyboardTest`: «trasAhoraNoConLaHojaAbiertaPorDictarUnToqueEnElCampoAbreElTeclado» |
| Caso límite: el servicio de voz sin permiso de micrófono, con el de Maki Simi concedido | A-23: `ServiceMicrophoneDenied`, sin recordarlo como una negativa (D-05) | Las de RF-008 de H-90 |
| Caso límite: un aviso del traductor durante la escucha | A-25: `notify` lo retiene hasta `Idle` (D-11) | `TranslateViewModelVoiceTest`: «un aviso del motor durante la escucha no se muestra hasta terminar» |
| Caso límite: TalkBack activo con la opción activa | A-24: el resultado queda en el campo (D-11) | Las de RF-006 de H-91 |

## 5. Contratos

```kotlin
// :core:model — speech/SpeechRecognitionGateway.kt (D-01)
/** El idioma que se pide al servicio (A-12). El adaptador lo pasa como etiqueta BCP 47; nunca un Locale de Android. */
public enum class SpeechLanguage(public val tag: String) { Peru("es-PE"), Spanish("es") }
public data class SpeechRequest(val language: SpeechLanguage)

/** Lo que informa el servicio durante una escucha. Final y Failed la terminan. */
public sealed interface SpeechEvent {
    public data object Ready : SpeechEvent                                    // listo para escuchar
    public data class Partial(val text: String) : SpeechEvent                 // primera alternativa; puede venir vacía
    public data class Final(val text: String) : SpeechEvent                   // primera alternativa; puede venir vacía
    public data class Failed(val failure: SpeechFailure) : SpeechEvent
}

/** Los fallos del servicio con las categorías de A-13, sin las constantes de Android (H-44). */
public sealed interface SpeechFailure {
    public data object Network : SpeechFailure                                // red o red lenta
    public data object NotResponding : SpeechFailure                          // servidor, servidor desconectado o demasiadas peticiones
    public data object MicrophoneBusy : SpeechFailure                         // ocupado o error de audio
    public data object NoMatch : SpeechFailure                                // sin coincidencia o silencio
    public data object LanguageRejected : SpeechFailure                       // no admite el idioma o no lo tiene; solo desde Android 12
    public data object PermissionMissing : SpeechFailure                      // sin permiso al escuchar
    public data object ServiceMissing : SpeechFailure                         // sin servicio al pedir la escucha
    /** Cliente o código desconocido, con su código; sin código, el reconocedor no se pudo crear o empezar (el adaptador ya
     *  registró la excepción) o el dominio no recibió el aviso de listo a tiempo. */
    public data class Unexpected(val code: Int?) : SpeechFailure
}

/**
 * El reconocimiento de voz del sistema (spec 006). Nunca lanza: los fallos llegan como [SpeechEvent.Failed] (P6).
 * No entrega, graba ni guarda audio: solo texto (P8).
 */
public interface SpeechRecognitionGateway {
    /** Si hay un servicio de reconocimiento que la app pueda usar (A-17). Fuera del hilo principal. */
    public suspend fun isAvailable(): Boolean

    /** Si el permiso de micrófono está concedido ahora (A-10). */
    public fun hasRecordPermission(): Boolean

    /**
     * Una escucha. Frío: al recogerlo crea el reconocedor en el hilo principal y pide la escucha; termina tras
     * [SpeechEvent.Final] o [SpeechEvent.Failed]. Cancelar la recogida cancela y destruye el reconocedor, y lo que llegue
     * después se descarta (RF-009). Una escucha a la vez: quien llama no pide otra mientras una sigue abierta
     * (DictationController y DictateUseCase lo garantizan).
     */
    public fun listen(request: SpeechRequest): Flow<SpeechEvent>

    /** Pide a la escucha en curso que termine y entregue lo reconocido (RF-020, RF-024). Sin escucha, no hace nada. */
    public suspend fun finishListening()
}

// :core:model — analytics (A-14; dentro de AnalyticsEvent y de SettingChange, como los existentes)
public data class VoiceInputFinished(val duration: VoiceDurationRange, val result: VoiceInputResult) : AnalyticsEvent
public enum class VoiceDurationRange {
    UnderFive, FiveToFifteen, OverFifteen;
    public companion object { public fun of(duration: Duration): VoiceDurationRange }   // < 5 s; de 5 a 15 s, ambos incluidos; > 15 s
}
public enum class VoiceInputResult { Text, NoMatch, Cancelled, ErrorNetwork, ErrorBusy, ErrorLanguage, ErrorUnavailable, ErrorPermission, ErrorOther }
public data class VoiceAutoTranslate(val enabled: Boolean) : SettingChange
// AnalyticsEventMapper (con su propio when, nunca name.lowercase(), porque «5_15s» no es un identificador):
//   voice_input_finished · duration_range → lt_5s, 5_15s o gt_15s · result → text, no_match, cancelled, error_network,
//   error_busy, error_language, error_unavailable, error_permission o error_other
//   setting_changed · setting = voice_auto_translate · setting_value = on u off
// FakeAnalyticsTracker.ALLOWED_PARAMETERS gana duration_range y result

// :core:model — preferences/UserPreferencesRepository.kt (añadido; revisa 004 D-18 como 005 D-10)
/** «Traducir al terminar de dictar» (spec 006, A-05); verdadero mientras el usuario no lo cambie. Solo de la voz (A-18). */
public val voiceAutoTranslate: Flow<Boolean>
/** No lanza: el adaptador captura la IOException, la registra como en 004 D-18 y devuelve Failure(Storage) (005 D-10, H-21). */
public suspend fun setVoiceAutoTranslate(enabled: Boolean): AppResult<Unit, PreferenceWriteFailure>

// :core:model — external/ExternalAppLauncher.kt (de la 005, añadido; D-06)
public data object AppSettings : ExternalRequest   // la ficha de esta app en los ajustes del sistema (A-10)

// :core:testing
public class FakeSpeechRecognitionGateway(
    public var available: Boolean = true,
    public var permissionGranted: Boolean = true,
) : SpeechRecognitionGateway {
    /** Lo que contesta cada petición en cuanto se recoge; por defecto, Ready. Después, emit. */
    public var onListen: (SpeechRequest) -> List<SpeechEvent> = { listOf(SpeechEvent.Ready) }
    public val requests: List<SpeechRequest>          // en orden de llegada
    public val finishCalls: Int
    public val cancellations: Int                     // escuchas cerradas por quien recoge, sin Final ni Failed
    public val listening: StateFlow<Boolean>          // hay una escucha recogiéndose
    public fun emit(event: SpeechEvent)               // a la escucha en curso; Final y Failed la cierran
}
// app/src/androidTest, VoiceTestSupport: RealPermissionSpeechGateway(fake, context) : SpeechRecognitionGateway by fake, con
//   hasRecordPermission() = checkSelfPermission(RECORD_AUDIO) == PERMISSION_GRANTED; solo para VoicePermissionManualTest (H-99)
// FakeUserPreferencesRepository gana voiceAutoTranslateState: MutableStateFlow<Boolean> (true); con failWrites,
// setVoiceAutoTranslate devuelve Failure(Storage) y no cambia nada (H-21)

// :core:speech (internal; D-02)
internal class SystemSpeechRecognitionGateway(context: Context, dispatchers: DispatcherProvider, logger: AppLogger) : SpeechRecognitionGateway
// isAvailable: withContext(dispatchers.io) { SpeechRecognizer.isRecognitionAvailable(context) }
// hasRecordPermission: context.checkSelfPermission(RECORD_AUDIO) == PERMISSION_GRANTED
// listen: callbackFlow {
//   sin servicio → Failed(ServiceMissing) y close();
//   createSpeechRecognizer(context), setRecognitionListener(RecognitionListenerBridge(::trySend)) y
//     startListening(RecognizerIntents.forRequest(request, context.packageName)), con active.begin(recognizer) antes de
//     startListening; una de las tres excepciones esperadas → logger.error(COMPONENT, "start", e), Failed(Unexpected(null)) y close();
//   Final o Failed → close();
//   awaitClose { active.end(recognizer); release(recognizer) } }.flowOn(dispatchers.main)
// finishListening: withContext(dispatchers.main) { active.current?.let(::stop) }
// stop y release: cada llamada (stopListening, cancel, destroy) captura SecurityException, IllegalStateException e
//   IllegalArgumentException, la registra con logger.error(COMPONENT, "stop", "cancel" o "destroy", e) y no la relanza;
//   destroy() va en un finally, así que se llama aunque cancel() falle (H-39)
internal class ActiveRecognition<T : Any> {           // la escucha en curso; solo se toca en el hilo principal; prueba JVM (H-22)
    val current: T?
    fun begin(session: T)
    fun end(session: T)                                 // solo la olvida si sigue siendo la actual
}
internal class RecognitionListenerBridge(network: NetworkStatus, send: (SpeechEvent) -> Unit) : RecognitionListener
// onReadyForSpeech → Ready; onPartialResults → Partial(primera estable + " " + cola de UNSTABLE_TEXT, A-27); onResults → Final(primera);
// onError(code) → Failed(SpeechErrorCodes.toFailure(code, network::isOnline)) (A-26);
// onBufferReceived se ignora y su ByteArray no se copia ni se guarda (H-43); los demás callbacks, nada.
// Primera alternativa: getStringArrayList(RESULTS_RECOGNITION)?.firstOrNull().orEmpty()
internal object SpeechErrorCodes {
    fun toFailure(code: Int): SpeechFailure
    // NETWORK 2 y NETWORK_TIMEOUT 1 → Network; SERVER 4, SERVER_DISCONNECTED 11 y TOO_MANY_REQUESTS 10 → NotResponding;
    // RECOGNIZER_BUSY 8 y AUDIO 3 → MicrophoneBusy; NO_MATCH 7 y SPEECH_TIMEOUT 6 → NoMatch;
    // LANGUAGE_NOT_SUPPORTED 12 y LANGUAGE_UNAVAILABLE 13 → LanguageRejected; INSUFFICIENT_PERMISSIONS 9 → PermissionMissing;
    // CLIENT 5 y cualquier otro → Unexpected(code)
    fun toFailure(code: Int, isOnline: () -> Boolean): SpeechFailure
    // como toFailure(code), pero 12 y 13 sin red → Network; isOnline solo se pregunta con esos dos (A-26)
}
internal fun interface NetworkStatus { fun isOnline(): Boolean }
internal class ConnectivityNetworkStatus(context: Context) : NetworkStatus
// la red activa con NET_CAPABILITY_INTERNET; con SecurityException, verdadero (el rechazo sigue siendo del idioma)
internal object RecognizerIntents {
    fun forRequest(request: SpeechRequest, callingPackage: String): Intent // = forRequest(request, callingPackage, Build.VERSION.SDK_INT)
    fun forRequest(request: SpeechRequest, callingPackage: String, sdkInt: Int): Intent
    // ACTION_RECOGNIZE_SPEECH y exactamente estos cinco extras, una lista cerrada (H-43): EXTRA_LANGUAGE_MODEL = LANGUAGE_MODEL_FREE_FORM;
    // EXTRA_LANGUAGE = request.language.tag; EXTRA_PARTIAL_RESULTS = true; EXTRA_MAX_RESULTS = 1; EXTRA_CALLING_PACKAGE = callingPackage.
    // Con sdkInt >= 33 (TIRAMISU), un sexto: EXTRA_ENABLE_FORMATTING = FORMATTING_OPTIMIZE_QUALITY, la puntuación del servicio (A-32);
    // la primera alternativa es entonces la formateada. La app no edita el texto: si el servicio lo ignora, llega igual.
    // Así nunca van EXTRA_PREFER_OFFLINE, EXTRA_AUDIO_SOURCE, EXTRA_SEGMENTED_SESSION, GET_AUDIO, GET_AUDIO_FORMAT ni extras de silencio o de filtro
}
public val speechModule: Module = module {
    single<SpeechRecognitionGateway> {
        SystemSpeechRecognitionGateway(androidContext(), dispatchers = get(), logger = get(), network = ConnectivityNetworkStatus(androidContext()))
    }
}
```

```xml
<!-- core/speech/src/main/AndroidManifest.xml (D-02, RNF-001) -->
<manifest xmlns:android="http://schemas.android.com/apk/res/android">
    <!-- El micrófono, pedido en contexto al tocar «Dictar» (P8, A-10) -->
    <uses-permission android:name="android.permission.RECORD_AUDIO" />
    <!-- Sin esto, Google Play daría el micrófono por obligatorio por el permiso; sin voz, la app funciona (RF-001, H-42) -->
    <uses-feature android:name="android.hardware.microphone" android:required="false" />
    <!-- Desde Android 11, sin esta consulta el sistema dice que no hay servicio de reconocimiento (A-17) -->
    <queries>
        <intent>
            <action android:name="android.speech.RecognitionService" />
        </intent>
    </queries>
</manifest>
```

```kotlin
// :feature:translate:domain — Dictation.kt (D-03)
public const val DICTATION_LISTEN_LIMIT_MILLIS: Long = 30_000L        // RF-024, A-03
public const val DICTATION_READY_TIMEOUT_MILLIS: Long = 5_000L        // A-11; la exploración de [B1] lo contrasta
public const val DICTATION_FINISH_GRACE_MILLIS: Long = 5_000L         // A-11; ídem
public const val DICTATION_RETRY_DELAY_MILLIS: Long = 300L            // A-13; ídem (H-32, H-52)
public const val DICTATION_SCREEN_READER_DELAY_MILLIS: Long = 700L    // A-11, solo con TalkBack (H-53); lo fija la comprobación con TalkBack de [B4] (H-92)
public sealed interface DictationUpdate {
    public data object Preparing : DictationUpdate                      // al pedir y otra vez con el respaldo de idioma (D-19)
    public data object Listening : DictationUpdate
    public data class Heard(val text: String) : DictationUpdate         // el último parcial con texto
    public data class Ended(val end: DictationEnd) : DictationUpdate
}
public sealed interface DictationEnd {
    public data class Recognized(val text: String) : DictationEnd
    public data object NothingHeard : DictationEnd
    /** Nunca NoMatch, que es NothingHeard o Recognized. El plazo de listo vencido es Unexpected(null). */
    public data class Failed(val failure: SpeechFailure) : DictationEnd
}

// :feature:translate:domain — DictateUseCase.kt (D-03)
public class DictateUseCase(
    private val speech: SpeechRecognitionGateway,
    private val analytics: AnalyticsTracker,
    private val logger: AppLogger,
    private val timeSource: TimeSource.WithComparableMarks,
) {
    /**
     * Un dictado (A-11 a A-14). Frío: emite Preparing y pide es-PE. Listening llega con Ready o con el primer parcial; desde
     * ahí corre el plazo de 30 s. Cada parcial con texto da Heard. Una petición en [finishRequests] recibida en Listening,
     * o los 30 s, llaman a finishListening() y abren la gracia de 5 s, tras la que termina con el último parcial o
     * NothingHeard; las peticiones anteriores a Listening se descartan (H-73). Cada petición al
     * servicio tiene su plazo de listo de 5 s; vencido, Failed(Unexpected(null)), registrado con AppLogger.
     * Como mucho un reintento de cada clase por dictado (D-03, D-19):
     * - LanguageRejected con Peru antes de cualquier parcial con texto: vuelve a Preparing y repite con Spanish; tras un
     *   parcial con texto, o con Spanish, termina con Failed(LanguageRejected);
     * - MicrophoneBusy o Unexpected del servicio antes de Ready y de cualquier parcial: sigue en Preparing, espera
     *   DICTATION_RETRY_DELAY_MILLIS y repite con el mismo idioma.
     * Termina con un solo Ended y registra un solo VoiceInputFinished, con la duración desde la primera petición; si la
     * recogida se cancela antes, registra Cancelled. Un final con Failed(Unexpected(code)) con código se registra con
     * AppLogger, con el código en la operación y nunca texto (A-14).
     */
    public operator fun invoke(finishRequests: Flow<Unit>): Flow<DictationUpdate>
}
// Final con texto → Recognized(texto). Final vacío o NoMatch → Recognized(último parcial) o NothingHeard.
// Resultado del evento: Recognized → text; NothingHeard → no_match; Network y NotResponding → error_network;
// MicrophoneBusy → error_busy; LanguageRejected → error_language; PermissionMissing → error_permission;
// ServiceMissing → error_unavailable; Unexpected → error_other; recogida cancelada → cancelled.

// :feature:translate:domain — DictationText.kt (D-08)
public object DictationText {
    /** limit: el techo usado, que es el que dice el aviso del recorte. */
    public data class Composed(val text: String, val removed: Int, val limit: Int)
    /** draft.trimEnd(), un espacio si el borrador no queda vacío, dictated.trim(); por TextLimiter con el techo de la 002,
     *  maxOf(maxChars, draft.length), que nunca recorta el borrador (H-34). */
    public fun compose(draft: String, dictated: String, maxChars: Int): Composed
}

// :feature:translate:domain — MicrophonePermission.kt y los tres casos de uso del permiso (D-05, H-82)
public enum class PermissionAnswer { Granted, Denied, DeniedPermanently }
public enum class DictateStep { Listen, ShowRationale, ShowDenied }
/** Lo que el proceso sabe de las negativas del micrófono (A-10): single de translateDomainModule, el primero con estado del
 *  módulo, que dura lo que el proceso y no lo que el ViewModel del traductor (H-26, H-82). Solo en memoria; solo lo tocan
 *  los tres casos de uso del permiso. */
public class MicrophoneDenialMemory {
    public val deniedInProcess: Boolean               // hubo una negativa, definitiva o no
    public val permanentKnown: Boolean                // la última clasificación fue definitiva y no se abrió la ficha después
    internal fun remember(answer: PermissionAnswer)
    internal fun forgetPermanent()
    internal fun forgetAll()
}
public class CheckMicrophoneUseCase(speech: SpeechRecognitionGateway, memory: MicrophoneDenialMemory) {
    /** Al tocar «Dictar», y ante un PermissionMissing del servicio (A-23): permiso real concedido → Listen, y la memoria
     *  olvida lo sabido, porque el usuario lo concedió; definitiva conocida → ShowDenied; si no, ShowRationale. */
    public operator fun invoke(): DictateStep
}
public class AnswerMicrophonePermissionUseCase(memory: MicrophoneDenialMemory) {
    /** Clasifica la respuesta del sistema con una función privada y pura, y la recuerda: granted → Granted;
     *  !rationaleAfter && (rationaleBefore || deniedInProcess) → DeniedPermanently; si no, Denied (tabla de D-05). */
    public operator fun invoke(granted: Boolean, rationaleBefore: Boolean, rationaleAfter: Boolean): PermissionAnswer
}

// :feature:translate:domain — casos de uso de la voz
public class CheckVoiceInputUseCase(config: AppConfigRepository, speech: SpeechRecognitionGateway) {
    public suspend operator fun invoke(): Boolean        // config.first().voiceInputEnabled && speech.isAvailable(), sin preguntar al servicio con la bandera apagada
}
public class ObserveVoiceAutoTranslateUseCase(preferences: UserPreferencesRepository) { public operator fun invoke(): Flow<Boolean> }
public class OpenAppSettingsUseCase(launcher: ExternalAppLauncher, memory: MicrophoneDenialMemory) {
    /** launcher.open(ExternalRequest.AppSettings) == Opened; si se abrió, olvida la definitiva conocida, no la negativa del
     *  proceso (H-54, H-82). */
    public operator fun invoke(): Boolean
}
/** Los casos de uso de la voz, aparte de TranslateUseCases (002 D-17), que ya tiene diez (D-04). */
public data class DictationUseCases(
    val checkVoiceInput: CheckVoiceInputUseCase,
    val checkMicrophone: CheckMicrophoneUseCase,
    val answerMicrophonePermission: AnswerMicrophonePermissionUseCase,
    val dictate: DictateUseCase,
    val observeAutoTranslate: ObserveVoiceAutoTranslateUseCase,
    val openAppSettings: OpenAppSettingsUseCase,
)
// translateDomainModule: factory { DictateUseCase(speech = get(), analytics = get(), logger = get(), timeSource = TimeSource.Monotonic) }
//                        (a mano, sin parámetros con valor por defecto en factoryOf: lección de 004 H-63);
//                        single { MicrophoneDenialMemory() }; factoryOf de los otros cinco y de DictationUseCases; el KDoc del
//                        módulo deja de decir «sin estado» y nombra la memoria, que dura lo que el proceso (H-82)

// :feature:translate:presentation — TranslateContract.kt (P4; H-40)
/** La fase del dictado: solo Idle puede tener un diálogo del micrófono, y solo Listening lleva lo oído. */
@Immutable public sealed interface DictationUi {
    public data class Idle(val dialog: VoiceDialogUi? = null) : DictationUi
    public data object Preparing : DictationUi
    public data class Listening(val heard: String? = null) : DictationUi   // borrador + parcial recortado; nulo hasta el primer parcial
}
@Immutable public sealed interface VoiceDialogUi {
    public data object Rationale : VoiceDialogUi        // RF-002
    public data object Denied : VoiceDialogUi           // RF-016
}
@Immutable public data class VoiceUi(
    val offered: Boolean = false,                        // bandera y servicio (RF-001)
    val dictation: DictationUi = DictationUi.Idle(),
)
/** Qué pide el campo de la hoja abierta (002 D-19; D-07, D-10). */
public enum class FieldFocus {
    Keyboard,                                            // abierta con el lápiz o restaurada: foco y teclado al abrirse (002 D-19)
    None,                                                // abierta con el «Dictar» flotante, o ya atendida la petición
    Quiet,                                               // tras aplicar un resultado: foco sin teclado una sola vez; FieldFocusHandled la consume
}
@Immutable public sealed interface ComposerVisibility {
    public data object Closed : ComposerVisibility
    public data class Open(val fieldFocus: FieldFocus) : ComposerVisibility
}
// TranslateUiState:
//   gana voice: VoiceUi = VoiceUi()
//   composerOpen: Boolean (002) pasa a composer: ComposerVisibility, con val composerOpen get() = composer is Open, así que las
//   pruebas de la 002 que lo leen no cambian. composer_open sigue en SavedStateHandle: restaurada, la hoja es Open(Keyboard),
//   como hoy. Cerrarla da Closed, que descarta un Quiet pendiente.
//   isDictating = voice.dictation !is Idle; canDictate = voice.offered && voice.dictation == Idle() && !awaitingStart
//   fieldDisplay = (voice.dictation as? Listening)?.heard ?: fieldText; charCount pasa a fieldDisplay.length, así que el
//   contador cuenta lo que se ve (H-72); canTranslate y canClear ganan «&& !isDictating»
// TranslateUiIntent gana:
public data object DictateClicked : TranslateUiIntent                       // los dos «Dictar»
public data object FinishDictationClicked : TranslateUiIntent               // «Terminar»
public data object CancelDictationClicked : TranslateUiIntent               // «Cancelar»
public data object RationaleConfirmed : TranslateUiIntent                   // «Continuar»
public data object RationaleDismissed : TranslateUiIntent                   // «Ahora no» o fuera del diálogo
public data class MicrophonePermissionAnswered(val granted: Boolean, val rationaleBefore: Boolean, val rationaleAfter: Boolean) : TranslateUiIntent
public data object OpenAppSettingsClicked : TranslateUiIntent               // «Abrir ajustes»
public data object DeniedDialogDismissed : TranslateUiIntent                // «Cerrar»
public data object FieldFocusHandled : TranslateUiIntent                    // la hoja atendió el foco sin teclado (D-10)
public data class ScreenReaderChanged(val active: Boolean) : TranslateUiIntent   // TalkBack, al empezar y al cambiar (D-11)
public data object ScreenStarted : TranslateUiIntent                        // ON_START: vuelve a comprobar la voz (A-17)
public data object ScreenStopped : TranslateUiIntent                        // ON_STOP y onDispose: cancela la escucha (RF-009)
// TranslateNotice gana Voice(notice: VoiceNotice), y el when de la Route sigue siendo exhaustivo:
public enum class VoiceNotice { MicrophoneDenied, ServiceMicrophoneDenied, NotHeard, NeedsConnection, NotResponding, MicrophoneBusy, NoSpanish, Unavailable, Failed }
// Mientras isDictating, notify retiene el último TranslateNotice (NoSigns, WordNotSignable, PlaybackFailed) y la recogida de
// state lo emite al volver a Idle, antes del resultado del dictado (D-11, A-25, H-70)
// TranslateUiEffect gana:
public data object RequestMicrophonePermission : TranslateUiEffect
public data object AnnounceDictationFinished : TranslateUiEffect            // solo sin aviso del recorte (H-33)
public class TranslateViewModel(savedStateHandle: SavedStateHandle, useCases: TranslateUseCases, dictationUseCases: DictationUseCases) : ViewModel()
// SavedStateHandle gana field_dictated (Boolean): el borrador recibió un dictado desde la última traducción, «Limpiar» o el campo vacío (D-09)

// :feature:translate:presentation — voice/DictationController.kt (internal; D-04)
internal class DictationController(scope: CoroutineScope, useCases: DictationUseCases) {
    val state: StateFlow<VoiceUi>
    val outcomes: Flow<DictationOutcome>                 // Channel(BUFFERED) + receiveAsFlow
    fun onStarted()                                      // comprueba la voz; también al crearse
    fun screenReaderChanged(active: Boolean)             // con TalkBack, la escucha espera DICTATION_SCREEN_READER_DELAY_MILLIS (D-11)
    fun dictate(draft: String, maxChars: Int)            // ignora el toque fuera de Idle sin diálogo
    fun confirmRationale()                               // solo con Rationale abierto: lo cierra y pide el permiso una vez (H-96)
    fun dismissRationale()
    fun permissionAnswered(granted: Boolean, rationaleBefore: Boolean, rationaleAfter: Boolean)   // sin dictado pendiente: clasifica y recuerda, pero no escucha (H-62)
    fun openAppSettings()                                // abierta la ficha (el caso de uso ya olvidó la definitiva) → cierra el diálogo; si no, lo deja abierto
    fun dismissDenied()
    fun finish()                                         // solo en Listening, al canal de ese dictado (H-73)
    fun cancel()                                         // cancela la recogida; Idle; los diálogos no cambian
}
internal sealed interface DictationOutcome {
    data object RequestPermission : DictationOutcome
    data class Recognized(val text: String, val removed: Int, val limit: Int, val autoTranslate: Boolean) : DictationOutcome   // text ya compuesto con el borrador; autoTranslate = opción && !TalkBack (A-24)
    data class Notice(val notice: VoiceNotice) : DictationOutcome
}
// SpeechFailure → VoiceNotice: Network → NeedsConnection; NotResponding → NotResponding; MicrophoneBusy → MicrophoneBusy;
// LanguageRejected → NoSpanish; PermissionMissing → MicrophoneDenied, o ServiceMicrophoneDenied si checkMicrophone() da Listen,
// porque entonces el permiso que falta es el del servicio (A-23, H-90), sin recordarlo como una negativa; ServiceMissing → Unavailable
// (y offered falso); Unexpected → Failed
// En memoria: el borrador y el máximo del dictado pendiente o en curso, si TalkBack está activo, el último valor de la opción
// (observeAutoTranslate), el Job de la escucha y el canal de «Terminar» de ese dictado, nuevo en cada uno y cerrado al terminar (H-73). Las negativas, en MicrophoneDenialMemory (D-05). Nada en SavedStateHandle (D-12)

// :feature:translate:presentation — PendingTranslation.kt (internal; D-04, sin cambios de comportamiento)
internal class PendingTranslation(trackTranslation: TrackTranslationUseCase) {
    fun open(text: String, source: InputSource?, closeComposer: Boolean)   // lo que hoy hace request() antes de enviar
    fun outcome(update: TranslationUpdate, awaiting: Boolean): WaitOutcome  // hoy waitOutcome()
    fun release()                                                           // hoy releaseWait()
    fun trackIfKnown(state: TranslationState, awaiting: Boolean)            // hoy trackIfKnown()
    val closeOnStart: Boolean
}

// :feature:translate:presentation — voice/MicrophoneRationale.kt (D-05, D-18)
/** Si el sistema dejaría explicar ahora el permiso de micrófono. Nulo: shouldShowRequestPermissionRationale(RECORD_AUDIO) de
 *  LocalActivity. Público solo para que las instrumentadas fijen cada caso de la tabla de D-05 (H-25). */
public val LocalMicrophoneRationale: ProvidableCompositionLocal<(() -> Boolean)?> = staticCompositionLocalOf { null }

// :feature:translate:presentation — Route y pantalla
// TranslateRoute: rememberLauncherForActivityResult(RequestPermission()); RequestMicrophonePermission → si no hay una petición
//   en curso (rememberSaveable), la marca, anota la explicación posible (LocalMicrophoneRationale o, si es nulo, la de
//   LocalActivity; rememberSaveable) y lanza; con una en curso, el efecto se ignora (H-96); en la respuesta quita la marca,
//   vuelve a leer la explicación y manda MicrophonePermissionAnswered. LifecycleEventEffect(ON_START) → ScreenStarted; LifecycleEventEffect(ON_STOP)
//   y el onDispose de un DisposableEffect → ScreenStopped. AccessibilityManager.isTouchExplorationEnabled y su oyente →
//   ScreenReaderChanged. AnnounceDictationFinished → «Dictado terminado» en MakiAnnouncer durante 2 s
@Immutable public data class EntryButtonsUi(val dictateVisible: Boolean, val dictateEnabled: Boolean)
@Composable public fun EntryButtons(entries: EntryButtonsUi, onIntent: (TranslateUiIntent) -> Unit, modifier: Modifier = Modifier)
// Column alineada al final: MakiFloatingButton(MakiIcons.Ui.mic, «Dictar», Neutral) encima del lápiz de siempre
@Composable internal fun DictationBar(dictation: DictationUi, onIntent: (TranslateUiIntent) -> Unit, modifier: Modifier = Modifier)
// MakiListeningIndicator(«Preparando…» o «Escuchando…», active = Listening), con clearAndSetSemantics { contentDescription =
// «Dictado en curso» } en las dos fases (A-25, H-92), y un FlowRow al final con MakiButton(Secondary)
// «Terminar» (enabled en Listening) y MakiButton(Text) «Cancelar». Sus nombres, «Terminar dictado» y «Cancelar dictado», van con
// Modifier.semantics { contentDescription = … }, porque MakiButton no tiene ese parámetro (H-30)
@Composable internal fun VoiceDialogs(dialog: VoiceDialogUi?, onIntent: (TranslateUiIntent) -> Unit)
// en TranslateScreen, después de ComposerSheet: su ventana se añade después de la de la hoja y queda encima (D-07, H-31)
@Composable public fun PhraseStrip(phrase: PhraseUi, onIntent: (TranslateUiIntent) -> Unit, modifier: Modifier = Modifier, announce: Boolean = true)
// TranslateInput: TextFieldValue local y el último texto que mandó con TextChanged. Solo reacciona cuando cambia el fieldText
// que llega: igual al último que mandó, es el eco de lo escrito y conserva la selección; otro, llega de fuera y pone el cursor
// al final (D-10, H-35). Mientras se dicta: readOnly y Modifier.focusProperties { canFocus = false } (H-71). Con Open(Quiet)
// y sin dictado: showKeyboardOnFocus = false, un LaunchedEffect pide el foco y, con el foco o si ya lo tenía, manda
// FieldFocusHandled y vuelve a verdadero; el resto del tiempo es verdadero (H-29, H-71). La fila, con Arrangement.End: con la
// voz ofrecida, «Dictar», Spacer(Modifier.weight(1f)) y «Traducir»; sin voz, solo «Traducir» (H-69)

// :feature:settings:domain (de la 005; D-15)
public class ObserveVoiceAutoTranslateUseCase(preferences: UserPreferencesRepository) { public operator fun invoke(): Flow<Boolean> }
public class SetVoiceAutoTranslateUseCase(preferences: UserPreferencesRepository, tracker: AnalyticsTracker) {
    /** Igual a lo guardado (first()): Unchanged, sin escribir ni registrar. Si no, setVoiceAutoTranslate: con Success registra
     *  SettingChanged(SettingChange.VoiceAutoTranslate(enabled)) y devuelve Saved; con Failure devuelve Failed sin registrar
     *  (005 D-10, H-21). */
    public suspend operator fun invoke(enabled: Boolean): SettingSaveResult
}
/** Copia de la del traductor, con el mismo nombre y los mismos casos de prueba (P2; D-13, H-46). */
public class CheckVoiceInputUseCase(config: AppConfigRepository, speech: SpeechRecognitionGateway) { public suspend operator fun invoke(): Boolean }
// SettingsUseCases gana observeVoiceAutoTranslate, setVoiceAutoTranslate y checkVoiceInput

// :feature:settings:presentation (de la 005)
// SettingsPreferencesUi.Loading dura hasta la primera lectura de las preferencias y la primera comprobación de la voz (H-83)
// SettingsPreferencesUi.Loaded(theme, analyticsSharing, voiceAutoTranslate: Boolean?): nulo, la voz no se ofrece y no hay
//   tarjeta; las comprobaciones de ScreenStarted lo cambian en su sitio
// SettingsUiIntent gana VoiceAutoTranslateToggled (con Loading o con la opción nula se ignora; en el Mutex, el contrario de lo
//   guardado) y ScreenStarted
@Composable internal fun VoiceCard(enabled: Boolean, onToggle: () -> Unit, modifier: Modifier = Modifier)
// MakiCard(corner = MakiHeroCorner.BottomStart): título «Voz» y MakiSwitchRow con su texto de apoyo

// :core:designsystem (P5; D-07, D-10, D-11)
// MakiIcons.Ui gana public val mic: ImageVector = strokeIcon("Ui.mic") { … }: micrófono de trazo en la rejilla de 24,
// trazo de 2 redondeado y sin relleno; entra en entries y MakiIconsTest pasa a «hay veintidós iconos de interfaz»
@Composable public fun MakiTextField(
    value: TextFieldValue, onValueChange: (TextFieldValue) -> Unit, modifier: Modifier = Modifier,
    placeholder: String? = null, supportingText: String? = null, isError: Boolean = false, enabled: Boolean = true,
    readOnly: Boolean = false, showKeyboardOnFocus: Boolean = true, minLines: Int = 1, maxLines: Int = …,
    onClear: (() -> Unit)? = null, clearContentDescription: String? = null, leadingIcon: ImageVector? = null, elevated: Boolean = false,
)   // la de String no cambia: sigue llamando a la de String de Material y comparte con esta solo el estilo (H-74);
    // showKeyboardOnFocus va a KeyboardOptions
@Composable public fun MakiListeningIndicator(label: String, active: Boolean, modifier: Modifier = Modifier)
// el texto siempre visible, en bodyMedium; activo, tres barras que laten con MakiMotion.pulse (rememberInfiniteTransition);
// sin liveRegion; con la escala de animación a cero no se mueve
@Composable public fun MakiAnnouncer(text: String?, modifier: Modifier = Modifier)
// Box de 1 dp, una constante privada de su archivo (H-88), sin nada que pintar: liveRegion Polite y contentDescription mientras text no es nulo. Tiene
// tamaño porque Compose deja fuera del árbol de accesibilidad los nodos sin límites (H-53)
// MakiMotion gana pulse = 1200 (un latido de la escucha)
@Composable public fun MakiConfirmDialog(title: String, text: String, confirmLabel: String, dismissLabel: String,
                                         onConfirm: () -> Unit, onDismiss: () -> Unit, confirmClickLabel: String? = null)
// de la 004; con la etiqueta, el botón de confirmar lleva onClick(label = confirmClickLabel) en su semántica (H-76)
```

**Textos del traductor** (`strings.xml`, en español):

- **Botones:** `translate_action_dictate` «Dictar»; `translate_dictation_finish` «Terminar»; `translate_dictation_finish_description` «Terminar dictado»; `translate_dictation_cancel` «Cancelar»; `translate_dictation_cancel_description` «Cancelar dictado».
- **Estado:** `translate_dictation_preparing` «Preparando…»; `translate_dictation_listening` «Escuchando…»; `translate_dictation_finished` «Dictado terminado»; `translate_dictation_status_description` «Dictado en curso» (A-25).
- **Explicación:** `translate_voice_rationale_title` «Dictar con el micrófono»; `translate_voice_rationale_text` «Para dictar, Maki Simi necesita usar el micrófono. Lo que dices lo reconoce el servicio de voz del teléfono; Maki Simi no graba ni guarda el audio.»; `translate_voice_rationale_continue` «Continuar»; `translate_voice_rationale_not_now` «Ahora no».
- **Denegación definitiva:** `translate_voice_denied_title` «Sin micrófono no se puede dictar»; `translate_voice_denied_text` «Actívalo en los ajustes del teléfono, en los permisos de Maki Simi.»; `translate_voice_denied_open_settings` «Abrir ajustes»; `translate_voice_denied_open_settings_action` «abrir los ajustes del teléfono» (H-76); `translate_voice_denied_close` «Cerrar».
- **Avisos:** `translate_notice_microphone_denied` «Sin micrófono no se puede dictar»; `translate_notice_voice_service_microphone` «El servicio de voz del teléfono no tiene permiso para usar el micrófono» (A-23); `translate_notice_voice_not_heard` «No te escuché bien, inténtalo de nuevo»; `translate_notice_voice_needs_connection` «El reconocimiento de voz necesita conexión en este teléfono»; `translate_notice_voice_not_responding` «El servicio de voz no responde. Inténtalo más tarde.»; `translate_notice_microphone_busy` «El micrófono está ocupado. Inténtalo de nuevo.»; `translate_notice_voice_no_spanish` «El servicio de voz de este teléfono no reconoce español»; `translate_notice_voice_unavailable` «Este teléfono no tiene reconocimiento de voz»; `translate_notice_voice_failed` «No se pudo usar el reconocimiento de voz. Inténtalo de nuevo.». El recorte usa el `translate_notice_trimmed` de la 002.

**Textos de Ajustes:** `settings_voice` «Voz»; `settings_voice_auto_translate` «Traducir al terminar de dictar»; `settings_voice_auto_translate_support` «Si lo desactivas, revisas el texto antes de traducirlo». `settings_analytics_explanation` (005 A-15) cambia «(traducciones, señas reproducidas, búsquedas y ajustes)» por «(traducciones, señas reproducidas, búsquedas, dictados y ajustes)».

## 6. Modelo de datos

**DataStore.** Una clave nueva, `voice_auto_translate` (`booleanPreferencesKey`). Ausente vale `true` (A-05). Su escritura sigue la regla de la 005 para las de Ajustes: no lanza, registra la `IOException` y devuelve `AppResult<Unit, PreferenceWriteFailure>`, así que un fallo no cambia nada y Ajustes lo sabe sin releer (005 D-10, H-21). Entra en la copia de seguridad del teléfono con el resto de `datastore/` (`data_extraction_rules.xml`, sin cambios). `resetAppearance` de la 004 no la toca. Room no cambia.

**Estado guardado del traductor.** `SavedStateHandle` gana `field_dictated` (`Boolean`), que dice si el borrador recibió un dictado desde la última traducción, el último «Limpiar» o la última vez que quedó vacío (D-09). `field_text` solo cambia al aplicar un resultado: los parciales nunca se guardan (A-08, A-16). `composer_open` no cambia de significado; restaurada, la hoja vuelve como `Open(Keyboard)`, como hoy. Qué pide el campo (`FieldFocus`) no se guarda: solo importa en la apertura y en el resultado que lo ponen.

**Manifiesto.** `core/speech` aporta `RECORD_AUDIO`, `<uses-feature android:name="android.hardware.microphone" android:required="false" />` y una consulta en `<queries>` (`android.speech.RecognitionService`). Se fusionan en `:app` con el `<queries>` de `market` de la 001. Ningún componente nuevo ni exportado: `ExplorationActivity` solo se declara en el manifiesto de `androidTest` de `:core:speech`, que no llega a la app.

**Analítica.** Un evento nuevo, `voice_input_finished` (`duration_range`, `result`), y un valor nuevo de `setting_changed` (`voice_auto_translate`, con `on` u `off`). Ningún parámetro lleva texto, audio ni identificadores.

**Recursos legales.** `legal_policy_date` (ISO) y `legal_policy_date_label` (en palabras) pasan a la misma fecha nueva, `legal_policy_blocks` reescribe el apartado 3 y gana las frases de D-16, y `app/src/androidTest/assets/legal/privacy_policy.txt` se reescribe con `python scripts/export_privacy_policy.py` sin opciones. `docs/privacidad/` no cambia en la 006: `--publish` lo hace David al publicar el bundle de tienda que lleva esta versión (005 D-04).

**En memoria.** En el controlador viven el estado de la voz, el borrador y el máximo del dictado pendiente o en curso, si TalkBack está activo, el último valor de la opción y el canal de «Terminar» de cada dictado. En el ViewModel, el último aviso del traductor retenido durante el dictado (H-70). En `MicrophoneDenialMemory`, un `single` del dominio que dura lo que el proceso, la negativa ya vista y la definitiva conocida (A-10). En la Route, `rationaleBefore` y si hay una petición del permiso en curso, con `rememberSaveable` (H-96). En el adaptador, la escucha en curso (`ActiveRecognition`), que solo se toca en el hilo principal. Nada se persiste fuera de lo dicho.

## 7. Decisiones

### D-01: Un puerto `SpeechRecognitionGateway` con un flujo frío de eventos por escucha

- **Elegido:** el puerto, en `:core:model` (`speech/`), nombrado por su papel. Tiene cuatro miembros:
  - `isAvailable()`, `suspend` porque consulta al gestor de paquetes;
  - `hasRecordPermission()`;
  - `listen(request)`, un `Flow` frío que termina con `Final` o `Failed`, y cuya cancelación libera el reconocedor;
  - `finishListening()`, `suspend`, para «Terminar» y los 30 s: el adaptador la lleva al hilo principal (D-02).

  Los fallos son un tipo sellado con las categorías que distingue A-13, más `ServiceMissing` y `Unexpected(code)` (H-44). Así el dominio decide avisos, reintentos y analítica sin conocer las constantes de Android, y el código solo viaja en `Unexpected`, para el registro. El idioma es un enum del dominio con su etiqueta. El permiso se consulta por el puerto porque el adaptador ya tiene `Context`; pedirlo no, porque solo puede hacerlo una pantalla (D-05).
- **Descartado:**
  - un puerto con `start()` y `stop()` y un `SharedFlow` de eventos, como `SignAvatarGateway`: aquí cada escucha tiene principio y fin, y un flujo por escucha hace que cancelar la recogida sea cancelar la escucha, sin estados colgados;
  - un objeto sesión devuelto por `start()`: otra clase más con su ciclo de vida, cuando `finishListening()` sobre la escucha en curso basta porque solo hay una a la vez;
  - un fallo por cada constante de Android, con `DictationProblem` en el dominio (versión 1): cuatro taxonomías paralelas para una sola tabla, y el dominio trataba igual cada grupo (H-44);
  - `Locale` o `Intent` en las firmas (P1);
  - un puerto aparte para el permiso: una sola pregunta, sobre el mismo recurso que usa la escucha;
  - devolver el error como `AppResult`: la escucha emite varios eventos antes de fallar, y un evento tipado es lo que P6 admite para los flujos.
- **Motivo:** P1, P6 y una prueba sencilla con el fake: cada caso se escribe como la lista de eventos que contesta el servicio.

### D-02: El adaptador `:core:speech`, con el reconocedor en el hilo principal, la escucha en curso guardada y su propio manifiesto

- **Elegido:**
  - **Módulo.** `:core:speech` (`makisimi.android.library`, sin Compose), con `speechModule` y el adaptador `internal` `SystemSpeechRecognitionGateway`, nombrado por su tecnología: el servicio de voz del sistema (H-46).
  - **El reconocedor.** `listen` es un `callbackFlow` con `flowOn(dispatchers.main)`: el reconocedor se crea, se usa, se cancela y se destruye en el hilo principal, como exige `SpeechRecognizer`. `awaitClose` llama a `cancel()` y `destroy()`, así que cualquier salida (fin, error, «Cancelar», `ON_STOP`, el `viewModelScope` que muere) suelta el micrófono.
  - **Terminar (H-22, H-38, H-49).** Al crearlo, el adaptador guarda el reconocedor como la escucha en curso en `ActiveRecognition`, y en `awaitClose` lo olvida solo si sigue siendo el suyo. `finishListening()` es `suspend`: pasa al hilo principal con `withContext(dispatchers.main)` y llama a `stopListening()` sobre la escucha en curso, si la hay. No hay ningún flujo intermedio que pueda perder la señal. La versión 1 usaba un `MutableSharedFlow` sin búfer, cuyo `tryEmit` devuelve falso con la escucha recogiendo, así que «Terminar» y los 30 s nunca habrían llegado al servicio, y la gracia de 5 s lo habría disimulado como «tarda 5 s». La petición siempre llega con el reconocedor ya creado, porque el dominio solo pide terminar tras `Listening`. `ActiveRecognition` es pura y tiene su prueba JVM. Que el final llegue de verdad lo comprueban la exploración, en un paso obligatorio, y la certificación: con «Terminar» antes de 5 s, el final llega en menos de 1 s (D-03).
  - **Una escucha a la vez.** El KDoc del puerto dice que quien llama no pide otra mientras una sigue abierta. Es lo que ya hacen el controlador, que ignora los toques fuera de `Idle`, y `DictateUseCase`, que solo repite una petición después de cerrarse la anterior.
  - **El servicio.** `createSpeechRecognizer(context)` usa el contexto de la aplicación y el servicio predeterminado, sin `ComponentName`. Antes de crearlo, `isRecognitionAvailable`: si no hay, `Failed(ServiceMissing)`.
  - **Lo puro.** `SpeechErrorCodes`, la primera alternativa y `ActiveRecognition` tienen prueba JVM. `RecognitionListenerBridge` y `RecognizerIntents` se prueban instrumentados con `Bundle` e `Intent` reales, sin servicio, en `:core:speech:connectedDebugAndroidTest`.
  - **El audio (H-43).** `onBufferReceived(ByteArray)` es el único callback que entrega audio a la app: el puente lo ignora y no copia ni guarda el búfer. `RecognizerIntents` pone exactamente cinco extras, de una lista cerrada (seis desde Android 13, con el formato de A-32, que no pide audio), así que nunca pide el audio al servicio (`android.speech.extra.GET_AUDIO`, `GET_AUDIO_FORMAT`) ni el reconocimiento sin conexión.
  - **Excepciones (H-39).** Cada llamada al reconocedor (`createSpeechRecognizer`, `setRecognitionListener`, `startListening`, `stopListening`, `cancel` y `destroy`) captura solo `SecurityException`, `IllegalStateException` e `IllegalArgumentException` (P6, detekt `TooGenericExceptionCaught`), las registra con `AppLogger.error(COMPONENT, operación, e)` y no las relanza. Al empezar, dan `Failed(Unexpected(null))`. `destroy()` va en un `finally`, así que se llama aunque `cancel()` falle. En algunos teléfonos, `destroy()` lanza `IllegalArgumentException: Service not registered` cuando el enlace con el servicio falló, por ejemplo con el servicio desactivado entre la comprobación y el toque (RF-026). Sin esto, la excepción saldría por `awaitClose` hasta el `viewModelScope` del traductor y cerraría la app, aunque el KDoc del puerto promete que nunca lanza.
  - **Manifiesto.** Lo declara el propio módulo, como `:core:analytics` declara los suyos: `RECORD_AUDIO`, el micrófono como característica no obligatoria y la consulta de `android.speech.RecognitionService`. Desde Android 11, sin la consulta, `isRecognitionAvailable` da falso y `createSpeechRecognizer` no enlaza el servicio. Sin `required="false"`, Google Play daría el micrófono por obligatorio por el permiso y dejaría de ofrecer la app a los dispositivos sin él, aunque sin voz la app funciona (RF-001, H-42).
- **Descartado:**
  - el adaptador en `:app`, como el lanzador de la 005: aquí no hace falta ninguna Activity, y AGENTS.md y `docs/arquitectura.md` ya reservan `:core:speech`;
  - un `Channel(CONFLATED)` o un `MutableSharedFlow(extraBufferCapacity = 1)` por escucha para la señal de terminar: funciona, pero es más fontanería que guardar la escucha en curso, que solo se toca en el hilo principal (H-22, H-49);
  - prometer en el KDoc que una escucha nueva cancela la anterior (versión 1): el adaptador no lo hacía, y quien llama ya lo garantiza (H-38);
  - `AndroidSpeechRecognitionGateway` (versión 1): todos los adaptadores son de Android, y la convención los nombra por su tecnología;
  - el `Intent` `ACTION_RECOGNIZE_SPEECH` con `startActivityForResult`: abre la interfaz del proveedor, sin parciales en el campo ni «Cancelar» propio;
  - el permiso y la consulta en el manifiesto de `:app`: los declara quien los necesita, y desaparecen si el módulo se quita;
  - una consulta de idiomas con `checkRecognitionSupport` (API 33): A-12 la descarta;
  - `EXTRA_PREFER_OFFLINE`: forzar el reconocimiento dentro del teléfono está fuera de alcance (§7).
- **Motivo:** RF-001, RF-009, RF-010, RF-020, RF-024, A-17, RNF-001, P2, P6 y P8.

### D-03: Un dictado es un caso de uso del dominio con sus plazos, sus reintentos, la tabla de errores y su evento

- **Elegido:**
  - **El caso de uso.** `DictateUseCase` devuelve un `channelFlow` frío de `DictationUpdate`. Concentra todas las reglas de A-11 a A-14:
    - los tres plazos (listo, escucha y gracia);
    - el parcial como resultado;
    - el respaldo a `es` (D-19);
    - el reintento de un «ocupado» o un inesperado antes de estar listo;
    - la tabla de errores;
    - el evento de analítica.

    Así se prueban en la JVM con `FakeSpeechRecognitionGateway` y el reloj virtual de `runTest`.
  - **El reintento (H-32, H-52).** Con el servicio de Google, crear un reconocedor justo después de destruir otro suele dar `ERROR_RECOGNIZER_BUSY` o `ERROR_CLIENT`, porque el servicio aún no ha soltado la escucha anterior. Pasa con el respaldo de idioma, con «Cancelar» y «Dictar» seguidos y con «Dictar» justo tras un error. Por eso un `MicrophoneBusy` o un `Unexpected` del servicio que llega antes de `Ready` y de cualquier parcial se repite una sola vez por dictado, con el mismo idioma, tras `DICTATION_RETRY_DELAY_MILLIS` (300 ms), sin salir de `Preparing`. Un «ocupado» de verdad (otra app graba) cuesta 300 ms más y después avisa como siempre. A-13 lo dice.
  - **El tiempo.** Un `TimeSource.WithComparableMarks`: `TimeSource.Monotonic` en producción y `testScheduler.timeSource` en las pruebas. La duración va desde la primera petición hasta el final, el error o la cancelación, aunque haya reintentos (A-14). Cada petición tiene su plazo de listo.
  - **Un solo evento.** El evento se registra al emitir `Ended` o, si la recogida se cancela antes, en `onCompletion` con `Cancelled`. Una marca impide registrar dos veces.
  - **Lo que registra el dominio.** Con `AppLogger`, el plazo de listo vencido y el final con `Unexpected(code)` con código, con el código en la operación y nunca texto. Un inesperado que el reintento supera no se registra. Las excepciones las registra el adaptador, que es quien las ve (D-02), aunque el reintento las supere, y A-14 lo dice (H-44).
  - **Los plazos (T26).** Medidos en el moto g84 el 2026-10-23 y decididos con la regla fija de la T26 (por delegación de David, con su aprobación del 2026-10-24), los tres se mantienen y A-11 no cambia:
    - **listo, 5 s:** el peor tiempo hasta listo fue 636 ms, en frío tras reiniciar el teléfono; 636 ms × 1,5 = 954 ms ≤ 5 000 ms;
    - **gracia tras «Terminar» o los 30 s, 5 s:** el peor final tras «Terminar» fue 163 ms; 163 ms × 1,5 = 244,5 ms ≤ 5 000 ms. Ni la red lenta (T158) ni el final a los 30 s se pudieron provocar, así que la gracia se decide solo con la T19, como prevé la T158; con la red normal, de `onEndOfSpeech` a `onResults` pasaron de 106 a 137 ms;
    - **espera antes de recrear, 300 ms:** ninguno de los diez intentos da 8 ni 5, ni con «Cancelar» y «Dictar» seguidos ni con el respaldo forzado (tampoco sin espera).
  - **La exploración (H-50, H-51).** Al cerrar [B1], `SpeechExplorationTest` (D-18) sigue este guion en el moto g84 y anota el resultado aquí y en `verification.md`:
    1. qué servicio es el predeterminado y en qué versión (`settings get secure voice_recognition_service` y `dumpsys package` de su paquete): la app de Google o el reconocedor de `com.google.android.tts`;
    2. que llega `onReadyForSpeech` sin el error 9, con la Activity de la exploración en primer plano; un 9 con el permiso concedido se contrasta con el paso 11 antes de atribuirlo al primer plano (H-90);
    3. el tiempo hasta listo con el servicio en caliente y en frío (tras reiniciar el teléfono o tras `am force-stop` del paquete del servicio), que es el caso del plazo de 5 s;
    4. «Terminar» antes de 5 s: el final llega en menos de 1 s, no a los 5 s de la gracia; y lo mismo con los 30 s;
    5. los códigos en modo avión con `es-PE` y con `es`: un 13 haría saltar el respaldo y acabaría en «no reconoce español» en vez de «necesita conexión», y un 11 daría «no responde»;
    6. si el servicio acepta la etiqueta suelta `es`, y qué hace con una que no admite (por ejemplo `tlh`), que fuerza el respaldo;
    7. si `onReadyForSpeech` llega antes que el rechazo del idioma;
    8. errores antes de estar listo (`NO_MATCH` inmediato) o después de `onResults`;
    9. «Cancelar» y «Dictar» en el acto, y el respaldo forzado: si aparecen el 8 o el 5 y si 300 ms bastan;
    10. con el dictado de Gboard abierto en el `EditText` de la Activity, con música y con el interruptor de privacidad del micrófono bloqueado: qué entrega el servicio y si avisa de listo;
    11. con el micrófono quitado al paquete del servicio predeterminado (desde sus ajustes o con `adb shell pm revoke <paquete> android.permission.RECORD_AUDIO`, si el sistema lo deja) y el de la exploración concedido: qué código llega; después se le devuelve con `pm grant` (H-90);
    12. con TalkBack activo, enfocar el botón de la Activity durante la escucha y pulsarlo: si TalkBack habla con el micrófono abierto y si lo que dice entra en el resultado, que se anota solo como «entra» o «no entra» (H-91);
    13. si los parciales traen la cola inestable aparte (`android.speech.extra.UNSTABLE_TEXT`), con `RESULTS_RECOGNITION` atrasado o vacío: se anotan solo los nombres de las claves del `Bundle` y las longitudes (H-98);
    14. si llega `NO_MATCH` o `SPEECH_TIMEOUT` justo después de `onReadyForSpeech` sin que nadie hable, y, con red lenta, cuánto pasa entre `onEndOfSpeech` y `onResults` (H-98);
    15. con la app de Google desactivada y `voice_recognition_service` sin reasignar, qué dan `isRecognitionAvailable` y `startListening` (H-98).

    Registra en logcat solo tiempos, códigos y, en el paso 13, nombres de claves y longitudes, nunca el texto reconocido (P8). La Activity enseña el resultado en su `EditText` sin registrarlo, para el paso 12.
  - **Lo que encontró la exploración (T17 a T25, T157 y T158).** En el moto g84 (Android 15) el 2026-10-23, hablando David Bernardo; los datos, en `evidencia.md` («Exploración en el moto g84»). Por paso del guion:
    1. el servicio es `com.google.android.tts/com.google.android.apps.speech.tts.googletts.service.GoogleTTSRecognitionService`, de `com.google.android.tts` en la versión `googletts.google-speech-apk_20260914.02_p2.986315744`; también está instalado `com.google.android.as/…AiAiSpeechRecognitionService` (`V.41.playstore.oemfull.843410720`);
    2. listo sin el error 9 en 3 de 3 (de 67 a 127 ms), en el orden listo, inicio del habla, parciales, fin del habla y resultado;
    3. hasta listo, de 57 a 126 ms en caliente, 317 y 357 ms tras `am force-stop` y 636 ms tras reiniciar: el peor, 636 ms;
    4. el final tras «Terminar» a los 2 s llega en 128 a 163 ms (5 de 5, todos `Final`), muy por debajo de 1 s. El de los 30 s no se pudo provocar: con pausas el servicio cierra solo antes (a unos 6 y 11 s de listo), y con habla continua siguió 19 s sin cerrar. El límite de 30 s casi nunca actuará con este servicio, sin contradecir A-11;
    5. en modo avión, el 12 (`ERROR_LANGUAGE_NOT_SUPPORTED`) tras listo, con `es-PE` y con `es`, nunca el 2 ni el 1: con la tabla de antes saltaba el respaldo y acababa en «no reconoce español». Lo resuelve A-26, decidida por David;
    6. la etiqueta suelta `es` se acepta; `tlh` no se rechaza: el servicio la ignora y reconoce. El respaldo de idioma forzado no se puede provocar con este servicio y lo prueban solo el puerto falso y `DictateUseCaseTest`;
    7. el rechazo del idioma llega siempre después de listo (modo avión y servicio reasignado); sin micrófono en el servicio llega sin listo. A-12 ya prevé los dos órdenes;
    8. ningún error antes de listo ni en los 3 s tras el resultado; sin hablar, el 7 a los 3,5 a 6,7 s;
    9. recrear en el acto: 0 de 10 con 8 o 5, sin espera y con 300 ms, en «Cancelar» y «Dictar» y en el respaldo forzado;
    10. con el dictado de Gboard abierto, listo y el 7 a 5,2 s (no recibe audio); con música, la transcribe 20 s sin final ni error; con el interruptor de privacidad bloqueado, listo y el 7 a 5,2 s, como silencio (RF-007, como dice A-13 para otra app que graba);
    11. con el micrófono quitado al servicio, el 12 a 367 ms sin listo, no el 9 (H-90). Con red, A-26 lo trata como un rechazo del idioma: respaldo a `es` y, si se repite, «no reconoce español»; el aviso de A-23 no sale en este teléfono. Queda anotado para la certificación y la revisión de David;
    12. TalkBack: el servicio cerró solo por fin del habla (a 3,7, 4,3 y 11 s) antes de que David pudiera pulsar «Terminar» con TalkBack, así que «entra / no entra» queda sin comprobar y pasa al recorrido con TalkBack de la app real (T129 y T151);
    13. cada parcial trae `android.speech.extra.UNSTABLE_TEXT`, `current_locale` y `results_recognition`; los primeros, `results_recognition` vacío y el texto solo en la cola (4 a 10 caracteres); después la cola lleva de 0 a 24 caracteres, y la longitud estable puede bajar entre parciales. El final trae `confidence_scores`, `current_locale` y `results_recognition`, sin cola. Lo resuelve A-27, decidida por David: el parcial es el texto estable seguido de la cola;
    14. en silencio tras listo, el 7 a unos 5,1 s (3 de 3), nunca el 6 ni inmediato. La red lenta no se pudo poner en el moto: caso no provocable (T158);
    15. con `com.google.android.tts` desactivado, el sistema reasigna `voice_recognition_service` a `com.google.android.as/…AiAiSpeechRecognitionService`; `isRecognitionAvailable` da verdadero, listo a 751 ms y el 12 a 2,5 s. Al reactivarlo, `voice_recognition_service` no vuelve solo y se restauró a mano.
  - **El 12 y el 13 sin red (A-26).** `SpeechErrorCodes.toFailure(code, isOnline)` sigue siendo puro: con 12 o 13 pregunta a `isOnline` y, sin red, da `Network`; con los demás códigos no pregunta. El adaptador le pasa `NetworkStatus`, cuya implementación `ConnectivityNetworkStatus` mira si la red activa tiene `NET_CAPABILITY_INTERNET` con `ConnectivityManager`; si el sistema niega la consulta, da que hay red, como antes. `ACCESS_NETWORK_STATE` entra en el manifiesto de `:core:speech`, pero el fusionado de la app no cambia: ya lo declaraba `:core:analytics` y lo lista `docs/firebase.md`. El dominio no cambia: un `Network` ya termina con `error_network` sin respaldo.
  - **La regla de la exploración.** Si un código o un orden contradice A-11, A-12, A-13 o RF-025, también en los pasos 11 a 15 (H-98), la tabla (`SpeechErrorCodes` y `DictateUseCase`) y la aclaración cambian antes de [B2], con su caso en `DictateUseCaseTest`, por delegación de David y con su aprobación del 2026-10-24.
  - **Koin.** Se registra con un `factory` a mano, porque recibe `TimeSource.Monotonic` (lección de 004 H-63: nada de parámetros con valor por defecto en `factoryOf`). `TranslateDomainModuleTest` lo resuelve con el grafo real, como `CatalogDomainModuleTest`, y `KoinGraphTest` añade el tipo a `handBuilt`.
- **Descartado:**
  - un reductor puro con los temporizadores en el ViewModel: el ViewModel ya está en el límite de funciones (D-04) y los plazos se probarían peor;
  - medir la duración en el adaptador: el respaldo de idioma y el reintento son varias escuchas para un solo dictado, y solo el dominio las ve juntas;
  - reutilizar el mismo reconocedor para la segunda petición (H-32, H-52): obligaría al adaptador a mantener un reconocedor vivo entre dos flujos, y no cubre «Cancelar» y «Dictar» seguidos;
  - el reintento dentro del adaptador: invisible para el dominio y sin prueba con el reloj virtual;
  - `System.nanoTime()` en el dominio: las pruebas no podrían fijar 4,9 s ni 15,1 s;
  - un puerto de reloj en `:core:model`: `TimeSource` es de la biblioteca estándar y ya es una abstracción;
  - un evento por cada petición al servicio: contaría dos dictados cuando el usuario hizo uno (A-14);
  - no poner plazo de listo: un servicio colgado dejaría «Preparando…» para siempre.
- **Motivo:** RF-007, RF-008, RF-011, RF-019 a RF-021, RF-024 a RF-026 y P1.

### D-04: El dictado se presenta con un controlador aparte y la espera del inicio sale del ViewModel

- **Elegido:**
  - **El controlador.** `DictationController` es una clase `internal` de presentación que el ViewModel crea con su `viewModelScope` y `DictationUseCases`, como `ExternalActionsHandler` de la 005. Lleva:
    - la secuencia del permiso, con los tres casos de uso del permiso (D-05);
    - la espera con TalkBack (D-11);
    - la recogida de `DictateUseCase` con un canal de peticiones de terminar nuevo en cada dictado y cerrado al terminar, para que un «Terminar» pulsado justo cuando llega el final no termine el dictado siguiente (H-73);
    - el parcial compuesto con el borrador;
    - la cancelación;
    - la disponibilidad.

    Expone `state: StateFlow<VoiceUi>` y `outcomes`.
  - **El ViewModel.** Cada intent nuevo es una línea del `when` de `onIntent`. Las dos recogidas del `init` copian `state` a `TranslateUiState.voice` y traducen `outcomes` a efectos y avisos. La única función nueva es `applyDictation`, que guarda el texto, marca `field_dictated`, pone la hoja en `Open(Quiet)`, avisa del recorte o anuncia el final y decide si traduce, porque necesita el `request` de la 002. Mientras se dicta, `notify` retiene el último aviso del traductor, y la recogida de `state` lo emite al volver a `Idle` (D-11, H-70), sin función nueva.
  - **El límite de detekt.** El ViewModel tiene hoy 19 funciones y `TooManyFunctions` salta con 20 (`config/detekt/detekt.yml`). Por eso la espera del inicio de 002 D-15 (`pendingSource`, `pendingText`, `closeComposerOnStart`, `waitOutcome`, `releaseWait` y `trackIfKnown`) pasa a `PendingTranslation`, sin cambiar su comportamiento. Las pruebas de `TranslateViewModelTest` siguen igual, salvo el constructor. El ViewModel queda en 17 funciones.
  - **Los casos de uso.** Van en un segundo grupo, `DictationUseCases`, como tercer parámetro del ViewModel. `TranslateUseCases` ya tiene diez y es de la 002.
- **Descartado:**
  - toda la lógica en el ViewModel: pasa el límite y mezcla dos máquinas de estados;
  - un `@Suppress("TooManyFunctions")` o subir el umbral, que la 002 evitó a propósito (002 D-17);
  - añadir los seis campos a `TranslateUseCases`: obliga a tocar cada prueba de la 002 que lo construye, y el grupo pierde su sentido;
  - el controlador en el dominio: maneja diálogos y avisos de la pantalla, y el dominio no sabe de diálogos;
  - un ViewModel propio para la voz: la hoja, el borrador y la traducción son del traductor, y dos ViewModels compartirían `SavedStateHandle`.
- **Motivo:** P4, la configuración de detekt sin excepciones y RF-002 a RF-009 y RF-015 a RF-026 probados en la JVM.

### D-05: El permiso lo pide la Route; la regla de la denegación definitiva es pura y lo sabido vive en el proceso (A-10)

- **Elegido:**
  - **Pedir.** Solo puede pedir el permiso una pantalla. La Route usa `rememberLauncherForActivityResult(RequestPermission())`. Antes de lanzarlo guarda si el sistema dejaría explicar el permiso y, en la respuesta, lo vuelve a leer. Manda los tres hechos al ViewModel y no decide nada.
  - **La costura (H-25, H-56).** La Route lee la explicación posible de `LocalMicrophoneRationale`, que por defecto llama a `shouldShowRequestPermissionRationale(RECORD_AUDIO)` de la `LocalActivity`. Las instrumentadas la sustituyen, junto al registro de resultados falso, y fijan «antes» y «después» en cada caso de la tabla. Sin ella, las pruebas dependerían del historial del permiso en el teléfono: el paquete de pruebas es el mismo `com.makisimi.app.dev` que David certifica a mano, y entre una ejecución y otra puede quedar instalado con las marcas del permiso de la última certificación. Según la documentación de AGP, `connectedAndroidTest` desinstala los APK al terminar; la primera tarea de [B4] lo comprueba en el moto g84 con `adb shell pm list packages` y lo anota aquí, y la costura vale en los dos casos (H-93). La T57 deja escrita la comprobación; lo que diga `pm list packages` en el moto g84 tras la suite, y si la instalación concedió el micrófono (`dumpsys package com.makisimi.app.dev | grep RECORD_AUDIO`), se anota aquí al ejecutarla, porque el modo rápido de 2026-10-23 aplaza las ejecuciones en dispositivos.
  - **La regla.** `AnswerMicrophonePermissionUseCase` clasifica con una función privada y pura y recuerda el resultado (H-82):
    - concedido es `Granted`;
    - sin explicación posible después, con explicación posible antes o con otra negativa ya vista en este proceso, es `DeniedPermanently`;
    - todo lo demás es `Denied`.

    La tabla cubre:

    | Caso | Antes | Después | ¿Negativa en el proceso? | Resultado |
    |------|-------|---------|--------------------------|-----------|
    | Android 11 o más, segunda denegación | verdadero | falso | — | definitiva |
    | Android 8 a 10, «No volver a preguntar» (solo aparece desde la segunda petición) | verdadero | falso | — | definitiva |
    | Primera denegación | falso | verdadero | no | no definitiva |
    | Diálogo cerrado sin responder la primera vez | falso | falso | no | no definitiva |
    | Respuesta sin diálogo tras otra negativa en el mismo proceso | falso | falso | sí | definitiva |
    | Diálogo cerrado sin responder tras otra negativa en el mismo proceso | falso | falso | sí | definitiva (se acepta, abajo) |

  - **Dos cierres sin responder (H-24).** Desde Android 11, cerrar el diálogo no cuenta como denegación y el sistema lo seguiría mostrando. Pero la app no puede distinguir un segundo cierre de la respuesta sin diálogo que da el sistema tras una definitiva: los dos llegan con falso antes y después. Se acepta tratarlo como definitiva, decidido por delegación de David y con su aprobación del 2026-10-24: es raro cerrar dos veces seguidas, el diálogo de ajustes dice dónde está el permiso y «Abrir ajustes» deja volver a preguntar (abajo). A-10 y §6 de `spec.md` lo dicen (H-80).
  - **La memoria (H-26, H-61).** Lo sabido vive en `MicrophoneDenialMemory`, un `single` de `translateDomainModule` que dura lo que el proceso: la negativa ya vista y la definitiva conocida. El controlador la usa solo a través de los tres casos de uso del permiso: `CheckMicrophoneUseCase`, `AnswerMicrophonePermissionUseCase` y `OpenAppSettingsUseCase` (H-82). No vive en el ViewModel porque este se pierde aunque el proceso siga: de Android 8 a 11, Atrás en el destino de inicio termina `MainActivity` y limpia su `ViewModelStore`. No se guarda en disco: una copia restaurada en otro teléfono nunca enseña «Abrir ajustes» sin haber pedido (A-10).
  - **Cada toque.** Cada toque vuelve a mirar el permiso real con el puerto. Un permiso concedido en los ajustes, «Solo esta vez» o el restablecimiento automático se tratan como lo que dice el sistema en ese momento. Con el permiso concedido, la memoria olvida lo sabido de las negativas: si después se pierde, el siguiente toque vuelve a la explicación.
  - **Concedido.** Con la respuesta concedida y un dictado pendiente, la escucha empieza sin otro toque (RF-022).
  - **Sin dictado pendiente (H-62).** Si el proceso muere con el diálogo del sistema abierto, la respuesta se pierde: en el moto g84 (T148, A-31) el sistema deja el permiso concedido, pero la app no se recrea y no recibe la respuesta, así que no clasifica ni recuerda nada y no empieza la escucha; el siguiente toque comprueba el permiso real. Si algún sistema la entregara a un controlador nuevo, sin borrador ni máximo guardados, se clasifica y se recuerda, una negativa avisa como siempre y conceder no empieza la escucha: el usuario vuelve a tocar «Dictar». Abrir el micrófono en una pantalla recién reconstruida, sin un toque, sorprendería (P8). Decidido por delegación de David, con su aprobación del 2026-10-24; §6 de `spec.md` y RF-022 (A-20) lo dicen (H-80). La certificación lo intenta una vez (§9, H-100).
  - **Abrir ajustes (H-54, H-82).** Cuando «Abrir ajustes» abre la ficha (`Opened`), `OpenAppSettingsUseCase` olvida la definitiva conocida, pero no la negativa del proceso. Desde Android 11, el usuario puede elegir allí «Preguntar siempre» sin conceder, y el sistema vuelve a mostrar su diálogo. El siguiente toque sin permiso sigue RF-002: la explicación y la petición. Si el sistema contesta sin diálogo, la regla vuelve a darla por definitiva y aparece el diálogo de ajustes; si muestra el suyo, el usuario responde. A-10 y RF-016 de `spec.md` lo dicen (H-80).
  - **Una petición a la vez (H-96).** `confirmRationale` solo actúa con la explicación abierta: la cierra y pide el permiso una vez, así que un doble toque en «Continuar» no da dos peticiones. La Route guarda con `rememberSaveable` que hay una petición en curso e ignora otro efecto hasta la respuesta: con dos peticiones a la vez, el sistema contesta la segunda en el acto con una lista vacía, que `RequestPermission` convierte en una negativa falsa que se recordaría.
  - **El servicio sin permiso (A-23, H-90).** Desde la API 31, el error 9 también llega cuando el permiso de Maki Simi está concedido pero el servicio de voz no tiene el suyo (por ejemplo, la app de Google sin micrófono). Con `PermissionMissing`, el controlador pregunta a `CheckMicrophoneUseCase`: con `Listen`, el permiso que falta es el del servicio y avisa `ServiceMicrophoneDenied`; si no, `MicrophoneDenied`, como hasta ahora. Ninguno de los dos se recuerda como una negativa, porque no es una respuesta del sistema a la petición de Maki Simi. Sin esto, el usuario abriría la ficha de Maki Simi, vería el micrófono concedido y cada toque repetiría «Sin micrófono no se puede dictar». Los dos se registran como `error_permission` (A-14).
- **Descartado:**
  - guardar en DataStore que ya se pidió: sobrevive a la copia de seguridad y se equivoca tras restaurarla;
  - la memoria en el controlador, que vive lo que el ViewModel (versión 1, H-26);
  - deducir que no hubo diálogo por el ciclo de vida (la Activity no se pausa): el diálogo del sistema es otra Activity translúcida que también pausa en el caso sin diálogo en algunas versiones, así que no es fiable;
  - distinguir el cierre de la respuesta sin diálogo midiendo cuánto tarda la respuesta (opción (a) de H-24): un umbral de tiempo que habría que calibrar en cada teléfono, para un caso raro que ya tiene salida;
  - tras abrir los ajustes, pedir al sistema sin la explicación, como proponía H-54: RF-002 pide la explicación siempre que no haya una definitiva conocida, y el usuario pudo cambiar el permiso;
  - empezar la escucha con el borrador y el máximo actuales tras la muerte del proceso (H-62): un micrófono que se abre sin un toque en una pantalla reconstruida;
  - leer la explicación real en las instrumentadas (versión 1), o saltarlas con `assumeTrue` si el permiso no está en su estado inicial: el resultado dependía del historial del teléfono, o se saltarían en el que David certifica (H-25, H-56);
  - un puerto de permisos con su adaptador en `:app` que siga la Activity reanudada: más piezas para lo que la Route ya tiene a mano, y el lanzador de resultados exige registrarse en la composición;
  - la regla en la Route: no tendría prueba JVM;
  - `MicrophonePermissionPolicy` y `MicrophonePermissionUseCase` con métodos con nombre (versión 2): no seguían la convención de `invoke`, repartían la regla en cinco tipos y dejaban al controlador acordarse de avisar al abrir la ficha (H-82);
  - `RequestMultiplePermissions` para reconocer una respuesta vacía y descartarla (H-96): con la guardia de la Route ya no hay dos peticiones a la vez;
  - un aviso genérico (`error_other`) para el servicio sin permiso, cuyo «Inténtalo de nuevo» no sirve porque el siguiente toque falla igual, o clasificar el error 9 en el adaptador, cuando la regla es del dominio y el caso de uso que mira el permiso ya existe (H-90).
- **Motivo:** RF-002, RF-003, RF-016 y RF-022, P4 (el ViewModel no ve `Context`) y P8 (permiso en contexto). El peor caso, tras la muerte del proceso con la denegación ya definitiva, es una denegación inmediata más (aviso de RF-003) antes del diálogo de ajustes, y se acepta (§8).

### D-06: «Abrir ajustes» usa el lanzador de la 005 con una petición nueva (revisa 005 D-05)

- **Elegido:** `ExternalRequest.AppSettings`. `IntentExternalAppLauncher.intentFor` la convierte en `Intent(Settings.ACTION_APPLICATION_DETAILS_SETTINGS, Uri.fromParts("package", activity.packageName, null))`, con el paquete de la variante (`.dev`, `.qa`) y sin flags de tarea nueva, como las demás. `OpenAppSettingsUseCase` devuelve si se abrió:
  - con `Opened`, el propio caso de uso olvida la definitiva conocida en `MicrophoneDenialMemory` y el controlador cierra el diálogo (D-05, H-82);
  - con `NoApp` o `Failed`, lo deja abierto, porque su texto ya dice dónde está el ajuste (A-10).

  `IntentExternalAppLauncherTest` gana el caso con `ActivityMonitor`.

  «Abrir ajustes» se anuncia con la acción «abrir los ajustes del teléfono», con el `confirmClickLabel` que `MakiConfirmDialog` gana en [B3] (revisa 004 D-10): 005 RNF-001 pide que las acciones que abren otra app lo digan, y así no se confunde con la sección Ajustes de Maki Simi. A diferencia del `modifier` que descartó H-30, que solo servía a las pruebas, la etiqueta la pide un requisito, como el `onClickLabel` que la 005 dio a `MakiNavigationRow` y `MakiCard` (H-76).
- **Descartado:** dejar que el texto del diálogo («en los ajustes del teléfono») diga a dónde lleva el botón, porque TalkBack lee el botón solo al llegar a él (H-76); abrir los ajustes desde la Route con `startActivity`, que deja la acción sin prueba JVM y repite lo que el lanzador ya hace; un respaldo a `ACTION_SETTINGS`, otra petición para un caso que ningún teléfono con Play tiene; un caso de uso de Ajustes que la feature del traductor importe (P2).
- **Motivo:** RF-016, P2 y P6 con el puerto que ya existe.

### D-07: Dos «Dictar»: uno flotante encima del lápiz, en su misma ventana, y otro al principio de la fila de «Traducir» (A-04)

- **Elegido:**
  - **El flotante.** `EntryButtons` sustituye a `ComposeButton` en la ventana `COMPOSE_WINDOW`: una `Column` alineada al final con `MakiFloatingButton(MakiIcons.Ui.mic, «Dictar», Neutral)` de 48 dp encima del lápiz de 68 dp, separados `spacing.small`. El margen de la ventana sigue siendo el del halo `accent` del lápiz, que es mayor que la sombra de un flotante neutro y la cubre. `IdentityShadowsTest` lo comprueba. La 007 apilará su botón encima, en la misma columna (002 A-16).
  - **El de la hoja.** `MakiIconButton(MakiIcons.Ui.mic, «Dictar», Tonal, elevated = false)` al principio de la fila de «Traducir». La fila sigue con `Arrangement.End` y, con la voz ofrecida, pone «Dictar», un `Spacer(Modifier.weight(1f))` y «Traducir», así que sin voz «Traducir» sigue al final; `TranslateScreenTest` lo comprueba con los límites (H-69).
  - **Visibles y habilitados.** Los dos se ven si `voice.offered`, y están habilitados con `canDictate`. «Dictar» aparece en cuanto se sabe que se ofrece; hasta entonces la ventana del lápiz solo tiene el lápiz, que no se mueve, porque la columna crece hacia arriba. Se acepta, y las pruebas de la ventana esperan al nodo `DICTATE` antes de medir (H-83).
  - **Sin teclado.** El flotante abre la hoja como `Open(FieldFocus.None)`, así que `ComposerSheet` no pide el foco ni el teclado; el lápiz la abre como `Open(Keyboard)`, igual que hoy (revisa 002 D-19).
  - **Mientras se prepara o escucha.** La hoja cambia la fila por `DictationBar` y oculta «Limpiar» y la vista previa. Al pasar a `Preparing`, cierra el teclado y quita el foco, lo que también cierra el dictado del propio teclado.
  - **Los diálogos, encima de la hoja (H-31, H-48).** El flotante sin permiso abre en el mismo fotograma la hoja (`ModalBottomSheet`, con su propia ventana) y la explicación (`MakiConfirmDialog`, otra ventana). `VoiceDialogs` se compone en `TranslateScreen` después de `ComposerSheet`, así que su ventana se añade después y queda encima. Las pruebas del flotante pulsan «Continuar» y «Ahora no» con `tapOnScreen`, que atraviesa el orden de las ventanas, porque `performClick` inyecta el toque en la ventana del propio nodo y no vería una explicación tapada. La certificación lo captura.
  - **El icono.** `mic` entra en `MakiIcons.Ui` según «Cómo añadir un icono» de `docs/diseno.md`, porque esta spec lo pide.
- **Descartado:**
  - el micrófono solo dentro de la hoja: la spec quiere dictar sin teclear, y abrir la hoja para dictar añadiría un toque;
  - solo flotante: tras «No te escuché bien» la hoja tapa los flotantes con su velo y no habría micrófono a mano;
  - una segunda ventana `Popup` para el flotante: dos ventanas que colocar y que vigilar en el fundido de sección (012 T53), cuando la columna cabe en la del lápiz;
  - el micrófono como icono final del campo: `MakiTextField` solo tiene el de limpiar, y en un campo de solo lectura durante la escucha no se podría pulsar «Terminar»;
  - componer `VoiceDialogs` dentro de la hoja: los diálogos dependerían de que la hoja exista, y el orden ya lo da componerlos después de ella;
  - `Arrangement.SpaceBetween` (versión 2): con un solo hijo lo pone al principio, y sin voz «Traducir» saltaría a la izquierda (H-69);
  - `VoiceUi.offered: Boolean?` para distinguir «aún no se sabe» (H-83): el traductor pinta lo mismo en los dos casos, sin «Dictar».
- **Motivo:** RF-001, RF-002, RF-015, RF-019, 002 A-16 y P5.

### D-08: El dictado se añade al borrador, los parciales nunca son borrador y el final pasa por el techo de la 002 (revisa 002 `changeText`; A-08)

- **Elegido:**
  - **Juntar.** `DictationText.compose(draft, dictated, maxChars)` junta el borrador sin espacios finales, un espacio si no queda vacío y lo dictado sin espacios en los extremos, y lo pasa por `TextLimiter`, igual que `TextAppended` (002 A-20).
  - **El techo (H-34).** El límite es el de `changeText`, `maxOf(maxChars, draft.length)`. Si el máximo remoto bajó entre arranques y el borrador restaurado ya lo supera (caso límite de la 002, que no recorta lo ya escrito), el borrador se conserva entero, no cabe nada dictado y se avisa del recorte con ese techo. `Composed` devuelve el techo usado, que es el del aviso.
  - **Los parciales.** Se componen igual y van a `DictationUi.Listening.heard` sin aviso.
  - **El final.** El resultado no pasa por `changeText`, cuya regla de «pegado» no avisaría si el final sustituye a un parcial casi igual de largo. `applyDictation` lo guarda en `field_text` y avisa una sola vez si se recortó.
  - **Traducir al terminar.** Envía el campo entero. Un texto recortado no se traduce solo (RF-023), porque el usuario no sabría qué parte se perdió.
- **Descartado:** sustituir el borrador (RF-007 y RF-009 hablan de volver al borrador, y el catálogo ya añade); que cada parcial pase por `changeText` (avisos repetidos y vista previa en cada parcial); guardar el parcial en `field_text` (la muerte del proceso dejaría medio dictado como borrador, A-16); el máximo remoto sin el techo (versión 1), que recortaba un borrador que la 002 conserva (H-34).
- **Motivo:** RF-004, RF-005, RF-023 y 002 RF-004 y RF-017.

### D-09: La fuente de la traducción es voz si el borrador recibió un dictado (revisa 002 D-12)

- **Elegido:** `field_dictated` en `SavedStateHandle`:
  - pasa a verdadero al aplicar un resultado;
  - vuelve a falso al pulsar «Limpiar», cuando el campo queda vacío por cualquier camino (al traducir, al editarlo) y al vaciarse la hoja por el inicio confirmado.

  `translate()` pide `InputSource.Voice` si está a verdadero; si no, `Keyboard`. `applyDictation` traduce siempre con `Voice`. Un texto que llega del catálogo no cambia la marca.
- **Descartado:** voz solo si el texto no se editó, que obligaría a comparar textos y daría `keyboard` por corregir una coma (RF-006 dice «con fuente voz»); una marca que no sobreviva a la muerte del proceso (el borrador sí sobrevive, 002 RF-017).
- **Motivo:** RF-006, RF-017, A-08 y 002 RF-019.
- **Revisada por la 007** (D-08 de su plan, 2026-10-24): `field_dictated` pasa a `field_source`, un `InputSource` (`keyboard`, `voice` o `image`): un dictado deja `voice`, el texto elegido en una imagen deja `image`, y «Limpiar», el campo vacío y el inicio confirmado lo devuelven a `keyboard`. La regla de D-09 no cambia: gana la última entrada que llegó, aunque después se edite.

### D-10: El campo usa `TextFieldValue`, es de solo lectura y sin foco mientras escucha y queda enfocado sin teclado al terminar, una sola vez (revisa 012 D-04 y 002 D-19)

- **Elegido:**
  - **El sistema de diseño.** `MakiTextField` gana una sobrecarga con `TextFieldValue`, `readOnly` y `showKeyboardOnFocus`. La de `String` no cambia: sigue llamando a la sobrecarga de `String` de Material, que conserva la selección y la composición del teclado de la búsqueda del catálogo, y comparte con la nueva solo el estilo (H-74).
  - **La selección (H-35).** `TranslateInput` lleva un `TextFieldValue` local y recuerda el último texto que mandó con `TextChanged`. Solo reacciona cuando cambia el `fieldText` que llega. Si es igual al último que mandó, es el eco de lo que el usuario escribe y conserva su selección. Si es otro, llega de fuera (un resultado, el catálogo, el recorte, «Limpiar») y pone el cursor al final. Así, un estado que llega un fotograma tarde mientras se escribe en mitad del texto no mueve el cursor ni pierde una letra, y el cursor queda al final también con el campo vacío antes, que con `value: String` se quedaría al principio.
  - **Durante la escucha.** `readOnly = true`, el campo no puede tener el foco (`Modifier.focusProperties { canFocus = false }`, porque `readOnly` no lo impide) y se oculta a la accesibilidad (D-11). Así, tocarlo no lo enfoca, como pide RF-019, y al terminar no queda un campo enfocado que pase a editable con el teclado permitido (H-71). El contador cuenta `fieldDisplay`, lo que se ve (H-72).
  - **Al terminar (H-29, H-40, H-63).** `applyDictation` pone la hoja en `Open(FieldFocus.Quiet)`. `TranslateInput` atiende `Quiet` solo cuando ya no se dicta, porque el estado de la voz y el resultado llegan por dos recogidas y pueden caer en fotogramas distintos (H-71): pone `showKeyboardOnFocus = false` y pide el foco con un `LaunchedEffect`. Cuando el campo informa el foco, o si ya lo tenía, manda `FieldFocusHandled`, que deja la hoja en `Open(None)`, y vuelve a poner `showKeyboardOnFocus = true`. El cursor queda al final y sin teclado. El resto del tiempo `showKeyboardOnFocus` es verdadero, así que un toque en el campo sin foco lo enfoca y abre el teclado, también tras «Ahora no» o tras un aviso con la hoja abierta por el flotante; un toque en el campo ya enfocado también lo abre. Como la petición se consume, volver a abrir la hoja con el lápiz no la repite ni compite con su foco y su teclado, y cerrar la hoja la descarta (`Closed`).
  - **El lápiz.** La apertura normal sigue mostrando el teclado, porque `ComposerSheet` lo pide de forma explícita con `Open(Keyboard)` (002 D-19).
  - **El teclado retenido (A-33, 2026-10-23).** La sobrecarga de `TextFieldValue` de `BasicTextField` no atiende `showKeyboardOnFocus`: toda sesión de entrada que empieza abre el teclado. El arreglo de `4df650f` lo cerraba un fotograma después, y la certificación vio el parpadeo. Ahora `MakiTextField` envuelve el campo con `InterceptPlatformTextInput` y con su propio `LocalSoftwareKeyboardController`: queda armado mientras `showKeyboardOnFocus` es falso o es de solo lectura, y la sesión que empieza armada espera, sin llegar al `InputMethodManager`, hasta que alguien pide el teclado. Tocar el campo ya enfocado, con el dedo o con el doble toque de TalkBack, llama a `show()` en los dos caminos del campo, así que la suelta y el teclado se abre con la sesión. Lo desarman ese toque o perder el foco sin ninguna de las dos condiciones. Hace falta lo de solo lectura porque, al terminar el dictado, el campo puede recibir el foco antes de que `TranslateInput` quite el teclado del foco. `KeyboardFlashWatcher` (androidTest) mira el teclado en cada fotograma; con el arreglo anterior, la prueba del componente fallaba.
  - **Qué se comprueba.** `MakiComponentsTest` comprueba en el moto g84, `maki_x86_64_api36` y `maki_x86_64_api26` que el campo sin teclado al enfocarse no lo abre, que al tocarlo sí, y que devolver `showKeyboardOnFocus` a verdadero con el campo enfocado no lo abre. Desde A-33 suma «elCampoSinTecladoAlEnfocarseNoAbreElTecladoNiUnInstante», «dejarDeSerDeSoloLecturaConElFocoNoAbreElTecladoHastaElToque» y «conElTecladoAbiertoPorUnToqueSeEscribe», y «tocarElCampoTrasDictarAbreElTeclado» de `TranslatorKeyboardTest` mira cada fotograma entre el final del dictado y el toque. Esos casos son la puerta de [B3]; los del lápiz y del foco de `TranslatorKeyboardTest`, con «tocarElCampoDuranteLaEscuchaYTerminarNoAbreElTeclado», son la de [B4], cuando `TranslateInput` pasa a la sobrecarga nueva (H-71, H-74). Las aserciones negativas («no abre el teclado») esperan un tiempo fijo después de un control positivo en el mismo dispositivo, como el `assumeTrue(keyboardShown)` que ya existe, para no pasar solo por no haber esperado.
- **Descartado:**
  - dejar el campo sin foco y solo con la selección al final: el cursor no se ve, y el primer toque lo movería donde se toca;
  - abrir el teclado al terminar: A-04 lo descarta, porque con la traducción automática se abriría para cerrarse en el acto;
  - `enabled = false` durante la escucha: se pintaría como deshabilitado y TalkBack lo anunciaría así;
  - `showKeyboardOnFocus = false` siempre en el campo del traductor: un toque en el campo sin foco solo lo enfocaría (H-29);
  - un contador `fieldFocusRequest` en el estado (versión 1): un evento guardado como estado, que se repetía al volver a crear la hoja y competía con el foco del lápiz (H-40);
  - un efecto de una sola vez que la Route aplique con un `FocusRequester` propio (H-40): no se prueba en la JVM y la Route no ve cuándo el campo quedó enfocado;
  - un contador de «texto de fuera» en el ViewModel (H-35): otra pieza de estado para lo que el campo ya sabe;
  - que la sobrecarga de `String` delegue en la nueva (versión 2): tendría que conservar la selección y la composición del teclado de la búsqueda del catálogo, que ninguna prueba mira (H-74);
  - aplicar `Idle` y `Open(Quiet)` en una sola actualización, o que el controlador publique `Idle` antes del resultado: el estado de la voz llega por otra recogida y el orden de los fotogramas no está garantizado; con el campo sin foco durante la escucha, deja de importar (H-71);
  - ocultar el contador mientras se dicta: va dentro del campo, que ya se oculta a la accesibilidad, y decir lo que ocupa lo que se ve es más claro (H-72).
- **Motivo:** RF-005, RF-006, RF-015, RF-019 y A-04. Si `showKeyboardOnFocus` no se respeta en alguna versión, el plan B de §8 se aplica antes de [B4].

### D-11: El estado de la escucha se ve en texto, la app calla mientras el micrófono está abierto y espera a TalkBack (A-15, A-24, A-25)

- **Elegido:**
  - **El indicador.** `MakiListeningIndicator` muestra siempre el texto y, en `Listening`, tres barras que laten con un token nuevo, `MakiMotion.pulse` (1200 ms). No es región viva. La animación usa `rememberInfiniteTransition`, que Compose detiene con la escala de animación del sistema a cero («Quitar animaciones»). Se revisa con el skill `android-compose-animations`.
  - **Silencio.** Mientras `isDictating`:
    - el campo lleva `hideFromAccessibility()`, así que sus cambios no se leen;
    - `PhraseStrip` recibe `announce = false` y quita su `liveRegion` (002 RNF-002);
    - los avisos del traductor (`NoSigns`, `WordNotSignable`, `PlaybackFailed`), que pueden llegar de una frase que suena mientras se dicta (A-09), no se muestran: `notify` retiene el último y la recogida de `state` lo emite al volver a `Idle`, antes de lo que anuncia el final del dictado, que sigue la regla de H-33; los de la voz solo llegan al terminar (A-25, H-70);
    - el estado se lee «Dictado en curso» en las dos fases, con `clearAndSetSemantics` sobre el indicador, aunque el texto visible pase de «Preparando…» a «Escuchando…»: si el foco de TalkBack está en el estado, su cambio al abrirse el micrófono no se vuelve a leer (A-25, H-92).
  - **Con TalkBack (H-53).** Al activar con TalkBack el «Dictar» de la hoja, el botón desaparece porque la fila se cambia por `DictationBar`, y TalkBack mueve su foco a otro nodo y lo lee justo cuando se abre el micrófono; con el flotante, además, anuncia la hoja. Por eso la Route lee `AccessibilityManager.isTouchExplorationEnabled`, se suscribe a sus cambios y manda `ScreenReaderChanged`. Con TalkBack activo, el controlador pasa a `Preparing` en el acto y pide la escucha `DICTATION_SCREEN_READER_DELAY_MILLIS` (700 ms) después, en las dos entradas. Así, lo que TalkBack lea por el cambio de foco termina antes de abrir el micrófono. Los 700 ms son provisionales: antes de cerrar [B4], una comprobación con TalkBack en el moto g84, a la velocidad por defecto y en las dos entradas, mira si TalkBack sigue hablando al abrirse el micrófono; con A-24, lo que diga queda a la vista en el campo. Si habla, la constante y A-11 pasan a la duración medida con un margen, por delegación de David (A-25, H-92). Sin TalkBack no hay espera, y «Preparando…» sigue viéndose en menos de 100 ms (RNF-002). A-11 lo dice.
  - **Con TalkBack, sin traducir solo (A-24, H-91).** Durante la escucha el campo no se lee, y para pulsar «Terminar» o «Cancelar» el usuario de TalkBack lleva el foco hasta ellos, y TalkBack los lee por el altavoz con el micrófono abierto. Lo que dice puede entrar en el resultado, y con la opción activa se signaría sin que el usuario lo oyera. Por eso, con TalkBack activo, el controlador emite `Recognized` con `autoTranslate` falso aunque la opción esté activa: el resultado queda en el campo, que TalkBack lee al enfocarlo, para corregirlo y pulsar «Traducir». El paso 12 de la exploración y la certificación anotan si TalkBack habla y si lo que dice entra en el resultado.
  - **El anuncio final (H-33, H-53).** Con un resultado sin recortar, la Route recibe `AnnounceDictationFinished` y pone «Dictado terminado» durante 2 s en `MakiAnnouncer`. Es un componente nuevo del sistema de diseño: un nodo sin nada que pintar, con `liveRegion = Polite` y un tamaño de 1 dp en una constante privada de su archivo (H-88), porque Compose deja fuera del árbol de accesibilidad los nodos sin límites. Vive en `TranslateScreen`, no en la hoja, porque con la traducción automática la hoja se cierra en cuanto empieza la frase. Con un recorte no se emite: el aviso ya es región viva, y así TalkBack dice una sola cosa. Los errores se anuncian con su aviso. Al terminar vuelve la región viva de la franja; las dos son educadas, así que TalkBack las encola: primero «Dictado terminado» y después la palabra en curso. Con A-24, cuando TalkBack está activo el anuncio siempre llega con la hoja abierta. Si la comprobación de [B4] muestra que no se oye porque TalkBack calla lo pasivo mientras detecta una grabación, la Route lo pone 500 ms después de `Ended`, con un cambio de D-11 antes de cerrar [B4] (A-25, H-92).
  - **Nombres.** «Dictar», «Terminar dictado» y «Cancelar dictado». Los dos últimos van con `Modifier.semantics { contentDescription = … }` sobre `MakiButton`, que no tiene ese parámetro, y las pruebas buscan los dos diálogos por su título, porque `MakiConfirmDialog` no tiene `modifier` (H-30). «Abrir ajustes» se anuncia con la acción «abrir los ajustes del teléfono» (D-06, H-76).
  - **Letra grande.** `DictationBar` usa un `FlowRow`, así que con la letra al 200 % «Terminar» y «Cancelar» bajan de línea.
- **Descartado:**
  - anunciar «Escuchando…» como región viva, como pedía la RNF-003 original: TalkBack habla por el altavoz y el servicio lo transcribiría;
  - `View.announceForAccessibility`, obsoleto desde Android 16;
  - que «Terminar» ocupe el sitio y la identidad del nodo de «Dictar», o mover el foco de TalkBack al estado (H-53): son dos componentes distintos y Compose no tiene una forma pública de mover el foco de accesibilidad; la espera cubre los dos casos;
  - la espera solo como plan B y solo con el flotante (versión 1);
  - el anunciador dentro de la hoja y sin tamaño (versión 1): desaparecía al cerrarse la hoja y, sin límites, no llegaba a TalkBack;
  - ampliar `MakiButton` con `contentDescription` y `MakiConfirmDialog` con `modifier` (H-30): un cambio del sistema de diseño para un solo uso, como ya descartó la 005 con `MakiButton` (005 H-24);
  - una animación sin token (P5);
  - un pulso del botón en vez de un indicador con texto: el estado no puede depender solo de la animación;
  - con TalkBack, dar el foco de entrada a «Terminar» al pasar a «Preparando…», para que lo lea antes de abrir el micrófono (opción (a) de H-91): «Terminar» está deshabilitado hasta `Listening`, y que TalkBack siga al foco de entrada de un botón de Compose no está garantizado; con el resultado en el campo, lo que TalkBack diga se corrige antes de traducir;
  - leer «Preparando…» y «Escuchando…» al enfocar el estado, como decía RNF-003: con el foco en el estado, TalkBack lo volvería a leer con el micrófono abierto (H-92);
  - contar la espera desde el fin de la animación de apertura de la hoja (H-92): no cubre el «Dictar» de la hoja, y la medida fija el valor en las dos entradas;
  - no emitir los avisos del traductor que llegan durante el dictado (H-70): el usuario no sabría que la frase que sonaba falló;
  - un token `MakiSizes.announcer` (versión 2): API pública del tema para un valor que solo usa el anunciador; los componentes ya guardan esos valores en constantes privadas, como `MakiChip.DASH` (H-88).
- **Motivo:** RNF-003, RF-019 y P5. Lo que TalkBack lee porque el usuario enfoca algo durante la escucha puede entrar en el dictado; con TalkBack, el resultado queda en el campo para corregirlo (A-15, A-24, §8).

### D-12: Qué interrumpe la escucha: «Cancelar», cerrar la hoja y el `ON_STOP` de la entrada (A-16)

- **Elegido:**
  - **Los caminos.** El controlador cancela la recogida con «Cancelar», con `ComposerDismissed` (gesto, velo o Atrás) y con `ScreenStopped`. La Route lo manda en el `ON_STOP` de su `LifecycleOwner`, la entrada de navegación del traductor, que llega al dejar de estar en primer plano (pantalla apagada, otra app, la pantalla de una llamada).
  - **Cambiar de sección (H-36, H-60).** Solo se escucha con la hoja abierta, y su velo modal tapa la píldora, así que el usuario no puede cambiar de sección sin cerrar antes la hoja, que ya cancela. Como resguardo barato, la Route manda también `ScreenStopped` en el `onDispose` de un `DisposableEffect`: al salir de la sección, la Route deja la composición al final del fundido, y su `LifecycleEventEffect` podría desecharse antes de que la entrada pase a `CREATED`.
  - **El estado guardado.** Nada del dictado va a `SavedStateHandle`, así que tras la muerte del proceso vuelve el borrador de antes.
  - **Lo que no interrumpe.** El diálogo de permiso del sistema solo pausa (`ON_PAUSE`) y no interrumpe nada; tampoco el diálogo de desbloqueo del interruptor de privacidad del micrófono (A-16) ni una llamada en aviso emergente. Un cambio de modo oscuro no recrea la Activity (`configChanges`).
- **Descartado:** `ON_PAUSE` (cancelaría con cualquier ventana del sistema por encima, también en multiventana); el `DisposableEffect` solo (no ve la pantalla apagada); guardar la fase para retomarla (un reconocedor no sobrevive a la Activity parada, y la spec pide volver al borrador); una prueba que toque la píldora durante la escucha (versión 1): el toque atravesaría la ventana de la hoja por un camino imposible para el usuario y pasaría por `ComposerDismissed`, sin probar el `ON_STOP` (H-36).
- **Motivo:** RF-009, A-16 y la constitución §2.

### D-13: La disponibilidad es la bandera y el servicio, y se comprueba al abrir y en cada `ON_START` (A-17)

- **Elegido:** `CheckVoiceInputUseCase` lee `voiceInputEnabled` del primer valor de la configuración y, solo si está activa, pregunta al servicio. El controlador lo llama al crearse y con cada `ScreenStarted`. La bandera solo cambia de un arranque a otro (001 D-07), así que no hace falta observarla. Ajustes tiene su propia copia, con el mismo nombre en su paquete y los mismos casos de prueba (P2, como 005 D-12), igual que `ObserveVoiceAutoTranslateUseCase` (H-46). Si el servicio desaparece entre una comprobación y el toque, lo dice la escucha (RF-026).
- **Descartado:** comprobar el servicio en cada toque antes del permiso (otra consulta en el camino de los 100 ms de RNF-002, y la escucha ya lo comprueba); observar el paquete con un `BroadcastReceiver` de paquetes (un componente más para un caso raro, y P8 pide mínimos); importar el caso de uso del traductor en Ajustes (P2); un nombre distinto para la copia de Ajustes (`IsVoiceInputOfferedUseCase`, versión 1), que confundía al buscar y al revisar (H-46).
- **Motivo:** RF-001, RF-012, RF-026 y A-17.

### D-14: Analítica: `voice_input_finished` con tramos y resultado, y `setting_changed` con `voice_auto_translate` (A-05, A-14)

- **Elegido:** `AnalyticsEvent.VoiceInputFinished(duration, result)` con dos enums tipados en `:core:model`. `VoiceDurationRange.of` es pura: menos de 5 s; de 5 a 15 s, ambos incluidos; más de 15 s. El mapper fija los nombres con su propio `when`. `SettingChange.VoiceAutoTranslate(enabled)` sigue la forma de la 004 y la 005. Los errores esperados solo van en el evento. `AppLogger` recibe solo lo inesperado, y lo registra quien lo ve: el adaptador, las excepciones del reconocedor; el dominio, el plazo de listo y el final con un código inesperado (D-03). La recogida sigue gobernada por el consentimiento (001 RF-021). **Encaja en P8 (H-79):** P8 dice que la analítica recibe «solo longitudes, identificadores de seña, categorías y ajustes». `duration_range` es una longitud en el tiempo, en tres tramos, y `result`, una categoría cerrada sin contenido, como ya lo son `source`, `origin` y `environment`; ninguno lleva lo dicho ni deja deducirlo.
- **Descartado:** el texto, la longitud de lo dictado o el idioma usado en el evento (`translation_requested` ya lleva la longitud de lo que se traduce); un parámetro `value` (004 A-20); registrar cada error como no fatal (P6 reserva Crashlytics para lo inesperado, 005 A-14); un evento al denegar el permiso (A-14); proponer ahora una enmienda de P8 que nombre los metadatos sin contenido: los precedentes ya leen la lista así, y David puede pedirla al revisar el parche 1.1.2 (H-79); registrar en el adaptador los códigos inesperados (versión 1), que habría registrado también los que el reintento supera (H-44).
- **Motivo:** RF-011, RF-013 y P8.

### D-15: La opción vive en DataStore y se elige en la tarjeta «Voz», con las reglas de guardado de la 005 (A-05; 005 D-10 y D-18)

- **Elegido:**
  - **La preferencia.** `voiceAutoTranslate` en `UserPreferencesRepository`, con clave `voice_auto_translate` y `true` por defecto. El traductor la observa con su caso de uso, y el controlador guarda el último valor.
  - **La escritura (H-21).** `setVoiceAutoTranslate` devuelve `AppResult<Unit, PreferenceWriteFailure>`, como `setTheme` y `setAnalyticsConsent` desde la 005: no lanza; el adaptador registra la `IOException` y devuelve `Failure(Storage)`. Con `failWrites`, el fake devuelve `Failure(Storage)` y no cambia nada. Revisa 004 D-18, como hizo 005 D-10, y se anota «Revisada por la 006» bajo 004 D-18 en la T02 (H-86).
  - **Ajustes.** Ganan `ObserveVoiceAutoTranslateUseCase`, `SetVoiceAutoTranslateUseCase` y `CheckVoiceInputUseCase` como campos de `SettingsUseCases`, sin cambiar el constructor de `SettingsViewModel`, como previó la 005.
  - **Guardar.** `SetVoiceAutoTranslateUseCase` sigue a `SelectThemeUseCase`: igual a lo guardado (`first()`), `Unchanged` sin escribir ni registrar; si no, escribe; con `Success` registra `setting_changed` y devuelve `Saved`; con `Failure` devuelve `Failed` sin registrar.
  - **El estado (H-83).** `Loading` dura hasta la primera lectura de las preferencias y la primera comprobación de la voz, y `Loaded` gana `voiceAutoTranslate: Boolean?`, nulo cuando la voz no se ofrece. Así el sitio de «Voz» se decide una sola vez, en el mismo fotograma que las demás opciones, en vez de componer cuatro tarjetas y meter después la quinta entre ellas, el estado parcial que la 005 quitó con H-44 y H-71. Las comprobaciones de `ScreenStarted` lo cambian en su sitio. El intent de la opción se ignora con `Loading` o con la opción nula.
  - **El interruptor.** Manda `VoiceAutoTranslateToggled`, que dentro del `Mutex` se resuelve como el contrario de lo guardado. `SaveFailed` reutiliza el aviso de la 005.
  - **La tarjeta.** `VoiceCard` es una `MakiCard` con la esquina protagonista abajo a la izquierda, como «Apariencia», porque ninguna esquina queda libre y así no repite la de sus vecinas («Avatar» abajo a la derecha y «Privacidad» arriba a la derecha). Decidido por delegación de David, con su aprobación del 2026-10-24 en las capturas.
  - **Volver a Ajustes.** `AppSettingsRoute` manda `ScreenStarted` en `ON_START` para volver a comprobar la voz (A-17).
- **Descartado:** `voiceOffered: Boolean = false` en `SettingsUiState` (versión 2), que confundía «aún no se sabe» con «no se ofrece», y un `VoiceOptionUi` sellado, un tipo más para lo que dice un nulo (H-83); una opción común con la imagen (A-18); la tarjeta siempre visible con el interruptor deshabilitado sin voz (una opción que no hace nada); un `ExternalActionsHandler` o un caso de uso de la feature del traductor (P2); comprobar la escritura releyendo (versión 1), que la 005 ya descartó (005 H-83) y que podía dar «guardado» en falso, porque si la lectura falla DataStore entrega el valor por defecto, verdadero, que coincide con lo pedido al activar la opción (H-21).
- **Motivo:** RF-012 a RF-014, 005 D-01, D-10 y D-18.

### D-16: La política de privacidad dice qué pasa con lo dictado y cuenta los dictados y la opción, con sus dos fechas nuevas (A-07, A-21; revisa 005 §3)

- **Elegido:** en [B5], la tarea que toca `legal_privacy_policy.xml` sigue el modelo de 005 D-04 (H-20):
  - cambia `legal_policy_date` (ISO) y `legal_policy_date_label` (en palabras) por la del día en que se fija el texto, la misma en las dos, como comprueba `check_licenses.py`;
  - reescribe el apartado 3 (A-21, H-81): «Lo que escribes o fotografías no sale del teléfono hacia Maki Simi, no se guarda en ningún servidor y nunca va a la analítica ni a los informes de fallos. Lo que dictas lo reconoce el servicio de voz del teléfono (apartado 4); Maki Simi solo recibe el texto, que no sale del teléfono hacia Maki Simi ni va a la analítica ni a los informes de fallos.»;
  - en el apartado 4 añade «Maki Simi no graba ni guarda el audio y no se lo pide al servicio» y que, según la configuración de tu cuenta con el proveedor del servicio, este puede guardar el audio (A-06, A-21);
  - en el 6, «los dictados: cuánto duraron, en tramos, y cómo terminaron, nunca lo dicho»;
  - en el 9, «Traducir al terminar de dictar» entre los ajustes guardados;
  - contrasta el 10 con el manifiesto fusionado de release, que ya incluye el micrófono y la consulta del servicio.

  Después ejecuta `python scripts/export_privacy_policy.py` sin opciones, que comprueba y reescribe `app/src/androidTest/assets/legal/privacy_policy.txt`, y lo incluye en el mismo commit. Así `LegalDocumentTest.losTextosLegalesSonIgualesASusReferencias` compara la copia nueva bloque a bloque, y `test_export_privacy_policy.py` comprueba que la referencia está al día. `settings_analytics_explanation` (005 A-15) añade «dictados». La 006 enmienda en su commit 005 A-15, que 005 RF-003 cita sin repetirla (§12.10, A-22). `LegalDocumentTest` gana «laPoliticaMuestraLaFechaNuevaYLoQuePasaConLoDictado», que busca las frases nuevas de los apartados 3 y 4 (H-81).
- **Si la versión de la 005 ya está publicada.** Si existe `docs/privacidad/<fecha de la 005>.html`, la fecha nueva es además obligatoria: con la misma fecha, el script terminaría con 2, porque una versión publicada no puede cambiar. Si no existe, la versión de la 005 fue un borrador: su fecha no tendrá página y el índice no la enlaza. En los dos casos la 006 no escribe nada en `docs/privacidad/`. `--publish` lo hace David al publicar el bundle de tienda que lleva esta versión (lista de publicación de `docs/firebase.md`), y revisa entonces el formulario de seguridad de los datos de Play con las respuestas que deja escritas `docs/firebase.md`: el audio no lo recoge ni lo transmite la app, sino el servicio del sistema, respuesta que la tarea contrasta con la definición de «recogida» de la ayuda de Play Console y cuya fuente cita en el commit (H-81); el texto no sale del teléfono; `voice_input_finished` entra en las interacciones con la app; y ni `RECORD_AUDIO` ni la consulta de `RecognitionService` piden el formulario de declaración de permisos de Play Console, según la política de Play vigente, que la tarea confirma al escribirlo (H-42).
- **Descartado:**
  - mantener la fecha si la versión de la 005 no se llegó a publicar, que 005 D-04 permitiría: RNF-004 y A-07 piden una fecha nueva, y la fecha es la del día en que se fija el texto;
  - registrar la fecha con `--register` y una huella en `scripts/privacy_policy_versions.txt` (versión 1): es el mecanismo que la versión 3 de la 005 quitó (005 H-84), y con él fallarían `LegalDocumentTest`, `test_export_privacy_policy.py` y `check_licenses.py` (H-20);
  - esperar a la 007 para un solo cambio: cada versión de la app lleva la copia de su fecha;
  - cambiar el apartado 4 para prometer que el audio no sale del teléfono: no se puede cumplir (A-06);
  - dejar el apartado 3 como está porque dice «hacia Maki Simi»: su «no se guarda en ningún servidor» no está acotado, y el apartado 4 diría lo contrario (H-81).
- **Motivo:** RNF-004, P8, 005 A-05 y 005 A-20.

### D-17: Parche 1.1.2 de la constitución: una excepción acotada al audio del dictado y dos reglas nuevas de imports (A-06)

- **Elegido:** la redacción de P8 que está en `docs/constitution.md` desde el parche 1.1.2 (antes §12.9; H-41, H-80). La regla del texto no cambia: el texto que el usuario traduce, dicta o fotografía nunca sale del dispositivo ni se registra. Se añade una sola excepción, acotada al audio del dictado: lo reconoce el servicio de voz del sistema (§3), que puede procesarlo en los servidores de su proveedor; la app no graba, guarda ni envía audio, no se lo pide al servicio y solo recibe el texto. Es un parche porque no redefine el principio ni lo debilita para el texto: aclara cómo se aplica al servicio de voz que la propia §3 ya autoriza («`SpeechRecognizer` del sistema») y que la letra de P8 parecía prohibir. Su verificación gana `tools/check_forbidden_imports.py`, con dos reglas nuevas en el código de producción de `app/`, `core/` y `feature/` (H-43):
  - `android.speech` solo en `core/speech/`, sea en un `import` o con el nombre completo, como Unity en `core/signavatar/`;
  - `android.media.AudioRecord` o `android.media.MediaRecorder` en ningún sitio, en cualquier línea que no sea un comentario (`\bandroid\.media\.(AudioRecord|MediaRecorder)\b`), y tampoco `import android.media.*`.

  Cada una lleva sus casos en `tools/tests/`. Entra por la delegación de David, con su aprobación del 2026-10-24, como la 1.1.1, y encabeza su lista de revisión explícita, porque cambia una promesa de privacidad. Su confirmación explícita es condición para empezar [B1]: si David la rechaza, la 006 vuelve a la puerta 1 antes de escribir código (H-85).
- **Descartado:**
  - la redacción de la versión 1 («nunca sale del dispositivo por obra de la app» para las tres fuentes): debilitaba la garantía también para el texto escrito y el fotografiado, que no la necesitan, y una funcionalidad futura que pasara el texto escrito a un servicio del sistema la cumpliría (H-41);
  - una enmienda menor (1.2.0) con esa redacción amplia: con la excepción acotada no se añade, quita ni redefine ningún principio;
  - interpretar P8 en el plan («sin envío por parte de la app»), que la guía de la etapa prohíbe;
  - forzar el reconocimiento sin conexión para cumplir la letra de P8 (`EXTRA_PREFER_OFFLINE` no lo garantiza, deja sin voz a quien no tiene el paquete y A-02 eligió el servicio del sistema);
  - mirar solo las líneas `import android.media.AudioRecord` (versión 1): se saltaba con un comodín o con el nombre completo (H-43);
  - vigilar `AudioRecord` y `MediaRecorder` solo a mano: RNF-001 los nombra y el script ya existe.
- **Motivo:** P8 y RNF-001, sin resolver un conflicto con la constitución interpretándola.

### D-18: Pruebas con el puerto falso, la explicación y el registro de resultados fijados; el servicio real, explorado y certificado a mano

- **Elegido:**
  - **JVM.** Todo lo que decide va con `FakeSpeechRecognitionGateway`: el dominio, el controlador, el ViewModel y Ajustes.
  - **Instrumentadas de la app: el puerto siempre fijado (H-23).** Ninguna instrumentada depende de que el teléfono o el AVD traigan un servicio de reconocimiento. `VoiceTestSupport` da dos formas de fijar `SpeechRecognitionGateway` con `FakeSpeechRecognitionGateway` (`available` verdadero o falso, según el caso):
    - `launchApp(overrides)` de 005 D-20, en las clases que lanzan la Activity en cada caso: `TranslatorVoiceTest`, `TranslatorVoicePermissionTest` y `SettingsTest`;
    - `SpeechGatewayRule`, una regla con `@get:Rule(order = 0)` que carga el fake y una `MicrophoneDenialMemory` nueva antes de que la regla de la Activity (`order = 1`) la lance, guarda las dos instancias originales y las vuelve a declarar al terminar (H-66), en las que siguen con `createAndroidComposeRule<MainActivity>`: `MainActivityMockTest`, `PopupAccessibilityTest`, `IdentityShadowsTest`, `DockKeyboardTest`, `FontScaleTest` y `TranslatorKeyboardTest`.

    Ninguna clase deja lo sabido de las negativas a la siguiente, y `TranslatorKeyboardTest` comprueba en `@Before` que su memoria está vacía (H-66). **Ajuste de la T57 (auditoría del desglose, versión 2 de las tareas; decidido por delegación de David, con su aprobación del 2026-10-24):** toda instrumentada que lanza `MainActivity` fija el puerto de voz. Con `launchApp`, sin servicio y con una memoria nueva salvo que el caso pida otra cosa; con `SpeechGatewayRule` en las demás, también en las que no miran «Dictar», la ventana del lápiz ni la tarjeta (T58, T159 y T160), para que el teléfono con servicio y el AVD sin él les enseñen la misma pantalla. El servicio real solo se certifica a mano.
  - **Qué más se sustituye (H-23, H-65).** Según el caso, `launchApp` sustituye también `ExternalAppLauncher`, `AppConfigRepository` (la bandera), `AnalyticsTracker` (con `FakeAnalyticsTracker`, para `source = voice` y `voice_input_finished`) y `MicrophoneDenialMemory`, nueva en cada caso, porque es un `single` que dura lo que el proceso de la instrumentación. 005 D-20 fija `launchApp` con una lista cerrada de tres puertos; la 006 lo amplía para que guarde y vuelva a declarar cualquier tipo que sustituya, y `SettingsTestSupportTest` («trasRestaurarElGrafoVuelveALasInstanciasOriginales», de la 005) lo comprueba también con `AnalyticsTracker`, `SpeechRecognitionGateway`, `AppConfigRepository` y `MicrophoneDenialMemory` (H-67). `KoinGraphTest` añade `SpeechRecognitionGateway`, `AppConfigRepository`, `AnalyticsTracker` y `MicrophoneDenialMemory` a la comprobación de 005 D-20 («ningún single creado bajo demanda recibe un puerto que las instrumentadas sustituyen»); si encuentra uno, ese tipo no se sustituye y la prueba que lo necesitaba se rehace. `SignAvatarGateway` no entra en `launchApp`, como ya decidió la 005 (005 H-73): «conElMotorCargandoElResultadoQuedaEnLaHoja» lo sustituye con el patrón de `CatalogEngineStatesTest`, junto con su `EngineAvailabilityMonitor`, que se crea al arrancar, y en `@After` vuelve a cargar `EngineBindings.engineModule` y `engineAvailabilityModule`.
  - **El permiso (H-25, H-56).** `VoiceTestSupport` vuelve a poner el contenido de `MainActivity`, como `showAppReadingTheme`, dentro de un `CompositionLocalProvider` con dos sustituciones:
    - `LocalActivityResultRegistryOwner`, con un `ActivityResultRegistry` que contesta en `onLaunch` lo que pida la prueba y anota la petición;
    - `LocalMicrophoneRationale`, con los valores de «antes» y «después» que fija cada caso.

    Así se prueban la explicación, la petición de `RECORD_AUDIO`, cada fila de la tabla de D-05 y la concesión, sin el diálogo del sistema y sin depender del historial del permiso en el teléfono. Si el permiso está concedido o no lo dice el fake (`permissionGranted`).
  - **Letra grande (H-66, H-68).** La hoja y los diálogos son ventanas propias, que toman la escala de su ventana y no la de `LocalDensity`, así que `showAtFontScale` de `FontScaleTest` no les llega. Como hizo la 005 con el diálogo de copiar (005 H-78), sus casos van en las clases que lanzan con `launchApp`: «conLaLetraAlCientoTreintaYAlDoscientosLaHojaDuranteLaEscuchaSeLeeEntera» en `TranslatorVoiceTest`, y «conLaLetraAlDoscientosLosDosDialogosDelMicrofonoSeLeenEnteros» en `TranslatorVoicePermissionTest`, con el registro y la explicación falsos. Ponen el `font_scale` real con el ajuste de `SettingsTestSupport`, que la 005 muda desde `FontScaleTest` (005 D-20, H-78), antes de `launchApp` y lo restauran en `@After`; antes de medir, comprueban que el texto del estado o del diálogo se maquetó con la escala pedida (`layoutInput.density.fontScale`) y, si la Activity arrancó antes de recibirla, la recrean, como `al200LaVelocidad125YLosFlotantesNoDesbordanNiSeSuperponen`. `FontScaleTest` se queda con `SpeechGatewayRule` y el servicio disponible, para la ventana del lápiz con «Dictar» y la tarjeta «Voz» de su caso de Ajustes (H-77).
  - **Ajustes (H-28).** `resetSettings()` de la 005 devuelve también `voice_auto_translate` a verdadero en `@Before` y en `@After`, así que una prueba que desactive la opción no cambia el resultado de otra.
  - **El modo oscuro (H-27, H-58).** Se simula con `setApplicationNightMode`, como `UiModeTest`, desde la API 31, y `resetSettings()` lo devuelve a `AUTO`; nunca con `cmd uimode`, que cambia el modo real del teléfono de David y que 005 D-20 ya descartó.
  - **El adaptador sin servicio.** `RecognitionListenerBridgeTest` y `RecognizerIntentsTest`, en `:core:speech:connectedDebugAndroidTest`. Además, `SystemSpeechRecognitionGatewayTest` prueba el adaptador real con el servicio del moto g84, sin nadie que hable y sin Activity: terminar sin escucha no lanza, ve el servicio y el permiso del sistema, una escucha termina como mucho con un evento final y se completa, y cancelar una escucha y pedir otra no lanza ni registra errores (T13, decidido por delegación de David, con su aprobación del 2026-10-24).
  - **El servicio real (H-45, H-50).** Al cerrar [B1], `SpeechExplorationTest`, fuera de la suite (se salta con `assumeTrue` y su motivo salvo con el argumento `speechExploration=true`), sigue el guion de D-03. Lanza con `ActivityScenario` y mantiene reanudada `ExplorationActivity`, una `android.app.Activity` declarada en el manifiesto de `androidTest` de `:core:speech`, con un `EditText` y un botón creados en código para los pasos de Gboard y de TalkBack; no necesita `androidx.activity`, que las dependencias instrumentadas de `:core:database` no traen (H-89). Hace falta porque desde Android 11 el micrófono es «solo mientras se usa la app» y, desde la API 31, `RecognitionService` comprueba el permiso y la operación del cliente con su `AttributionSource`: sin una Activity en primer plano, lo esperable es el error 9 o silencio, y los tiempos saldrían falsos. La prueba crea la escucha desde el hilo principal de esa Activity y da el permiso con `uiAutomation.grantRuntimePermission` al paquete de prueba, no a la app instalada. Su primera comprobación es que llega `onReadyForSpeech` sin el error 9. Registra en logcat solo tiempos y códigos, nunca el texto reconocido (P8). `AGENTS.md` dice cómo se lanza.
  - **El diálogo real del sistema (H-59).** `VoicePermissionManualTest`, también fuera de la suite (`permissionExploration=true`), lanza la app con `RealPermissionSpeechGateway` de `VoiceTestSupport`, que delega con `by` en un `FakeSpeechRecognitionGateway` disponible y lee el permiso real con `checkSelfPermission` (H-99), y sin el registro ni la explicación falsos, así que aparece el diálogo del sistema aunque el dispositivo no tenga servicio. Sirve para «No volver a preguntar» en Android 8 a 10. Antes de lanzarla, David devuelve el permiso a su estado inicial, marcas incluidas, con el procedimiento de §9 (H-93); la prueba no lo hace, porque revocar mataría su proceso. `AGENTS.md` dice cómo se lanza.
- **Descartado:**
  - `GrantPermissionRule` y UiAutomator, que no están en el catálogo (constitución §3);
  - `pm revoke` dentro de las pruebas: revocar mata el proceso, también el de la instrumentación;
  - un `SpeechRecognizer` falso dentro del adaptador: la clase no se puede heredar fuera del SDK;
  - depender del servicio de los emuladores `maki_x86_64_*` o del teléfono en las clases existentes (versión 1): el resultado cambiaba según el dispositivo, y en uno sin servicio podían pasar sin comprobar nada (H-23);
  - sustituir `SignAvatarGateway` en `launchApp`, que la 005 ya descartó (005 H-73) y que obligaría a sustituir también su monitor, creado al arrancar (H-65);
  - quitar la exploración como requisito de [B2] y calibrar los plazos en la certificación de [B4], como proponía H-45: lo que la exploración puede encontrar (los códigos del modo avión, el orden del rechazo del idioma, el error 8 al recrear el reconocedor) cambia el dominio y las aclaraciones, y descubrirlo en [B4] obligaría a rehacer [B2] (H-50, H-51);
  - los diálogos con letra grande en `FontScaleTest`, con su `setContent` y la memoria marcada a mano: `remember` es interna del dominio, y la clase no lanza con `launchApp` (H-66, H-94);
  - `permissionGranted` como función en `FakeSpeechRecognitionGateway`: cambia el fake de todas las pruebas por una sola manual (H-99);
  - mocks (constitución §3).
- **Motivo:** RF-001 a RF-026 probados de forma reproducible, P3 (todo en `mock`) y el stack autorizado.

### D-19: Idioma `es-PE` con un solo respaldo a `es`, sin consultar antes (A-12)

- **Elegido:** `DictateUseCase` pide `SpeechLanguage.Peru`. Con `LanguageRejected`, que solo existe desde Android 12 (H-32, H-51):
  - **antes de cualquier parcial con texto**, haya llegado o no `Ready`, repite una sola vez con `Spanish`: vuelve a `Preparing` sin tocar el borrador, el plazo de listo empieza con la segunda petición, y el de 30 s y la gracia, con su `Ready`. La duración del evento sigue contando desde la primera petición;
  - **tras un parcial con texto** no repite, porque el servicio ya reconoció algo y repetir perdería lo dicho: termina con `Failed(LanguageRejected)`, el aviso de A-12 y el borrador de antes.

  Un segundo rechazo da `Failed(LanguageRejected)`. De Android 8 a 11 el servicio decide. `EXTRA_LANGUAGE` lleva la etiqueta. Si la exploración ve que el servicio no acepta la etiqueta suelta `es`, el respaldo no sirve, y A-12 cambia antes de [B2] (D-03). La exploración del moto g84 vio que acepta `es` y que no rechaza `tlh`, y que da el 12 también sin red; un rechazo sin red llega al dominio como `Network`, sin respaldo (A-26, D-03).
- **Descartado:** `checkRecognitionSupport` (API 33) antes de cada escucha, que añade una consulta y no existe antes de Android 13; `EXTRA_LANGUAGE_PREFERENCE` o el idioma del sistema; repetir con más variantes (`es-419`, `es-ES`), sin fin claro; repetir también tras un parcial con texto, que perdería lo que el usuario ya vio reconocido.
- **Motivo:** RF-010, RF-021 y A-12.

## 8. Riesgos

| Riesgo | Impacto | Mitigación |
|--------|---------|------------|
| Sin la consulta de `android.speech.RecognitionService` en `<queries>`, el sistema dice desde Android 11 que no hay servicio | «Dictar» no aparece en el moto g84 | D-02: el manifiesto de `:core:speech` la declara. La revisión con `grep` del manifiesto fusionado de [B1] y `SpeechExplorationTest` en el moto g84 la comprueban antes de seguir. `docs/firebase.md` la lista |
| Con `RECORD_AUDIO`, Google Play da el micrófono por obligatorio | La app deja de ofrecerse a los dispositivos sin micrófono, aunque sin voz funciona | `uses-feature` del micrófono con `required="false"` en el manifiesto de `:core:speech`, revisado en el manifiesto fusionado y listado en `docs/firebase.md` (D-02, H-42) |
| El servicio predeterminado (Google o el del fabricante) no envía parciales, ignora `stopListening`, tarda más de 5 s en estar listo, usa otros códigos o los da en otro orden | Campo quieto, «Terminar» que no termina, avisos equivocados | El guion de la exploración de D-03, al cerrar [B1] en el moto g84 con el servicio que traiga y con una Activity en primer plano; si contradice A-11 a A-13, la tabla y las aclaraciones cambian antes de [B2] (H-50, H-51). La gracia de 5 s termina con el último parcial si el final no llega. Sin parciales, el campo no cambia hasta el final (A-11). Los códigos desconocidos dan `error_other` y se registran |
| «Terminar» y los 30 s no llegan al reconocedor | La gracia de 5 s lo disimula: «Terminar» tarda 5 s y se queda con el último parcial en vez de con el final | D-02: la escucha en curso en `ActiveRecognition`, sin flujo intermedio, con `ActiveRecognitionTest`; un paso obligatorio de la exploración y de la certificación exige el final en menos de 1 s tras «Terminar» (H-22, H-38, H-49) |
| El servicio se cuelga: no avisa de listo o no contesta tras pedir que termine | «Preparando…» o «Escuchando…» para siempre | Plazo de listo de 5 s por petición (`error_other`) y gracia de 5 s, probados con el reloj virtual (`DictateUseCaseTest`) |
| Crear el reconocedor justo tras destruir otro (respaldo de idioma, «Cancelar» y «Dictar» seguidos, «Dictar» tras un error) da `ERROR_RECOGNIZER_BUSY` o `ERROR_CLIENT` | «El micrófono está ocupado» falso, o «No se pudo usar…» con un no fatal | D-03: un reintento a los 300 ms antes de estar listo, probado con el reloj virtual y anotado en A-13; la exploración mide si 300 ms bastan y, si no, el valor cambia antes de [B2] (H-32, H-52) |
| El micrófono queda abierto tras salir, o una excepción al soltar el reconocedor cierra la app | Indicador de privacidad encendido y batería (P8); cierre al destruir con el servicio desactivado | `awaitClose` llama siempre a `cancel()` y `destroy()`, cada llamada protegida y `destroy()` en un `finally` (D-02, H-39). El `ON_STOP` cancela, y la muerte del `viewModelScope` también. `FakesTest` comprueba que la cancelación llega al puerto. Certificación: el indicador del micrófono de Android 12 o más se apaga tras «Cancelar», Inicio, cerrar la hoja y pantalla apagada |
| `SpeechRecognizer` usado fuera del hilo principal | Excepción o comportamiento indefinido | `flowOn(dispatchers.main)` en `listen` y `withContext(dispatchers.main)` en `finishListening` (D-02) |
| `ERROR_CLIENT` o resultados que llegan tras `cancel()` en algunos servicios | Avisos tras «Cancelar» o un evento de más | Con la recogida cancelada, el `callbackFlow` está cerrado y `trySend` no entrega nada. El evento ya se registró como `cancelled` y la marca impide otro |
| TalkBack habla durante la escucha y el servicio lo transcribe | Texto ajeno en el campo, que la traducción automática signaría sin que el usuario lo oyera | D-11: nada de la app habla mientras se dicta, el estado se lee igual en las dos fases y los avisos esperan (A-25); con TalkBack la escucha espera tras «Preparando…» para que termine de leer lo que enfocó (H-53), y el valor se mide antes de cerrar [B4] (H-92). Lo que el usuario enfoca después sí se lee: con TalkBack, el resultado no se traduce solo y queda en el campo para oírlo y corregirlo (A-24, H-91). Paso 12 de la exploración y certificación con TalkBack en los dos «Dictar», con la opción activa y desactivada, enfocando y pulsando «Terminar» |
| TalkBack no anuncia la región viva de la ventana de la Activity mientras la hoja modal está abierta, o calla lo pasivo mientras detecta una grabación | «Dictado terminado» no se oye; con TalkBack, el anuncio llega siempre con la hoja abierta (A-24) | El anunciador tiene tamaño y vive en la ventana de la Activity, que sigue visible bajo la hoja (D-11). La comprobación con TalkBack antes de cerrar [B4] mira si se oye con la hoja abierta. Si no se oye por la hoja, el anunciador se compone dentro de ella mientras está abierta; si no se oye por la grabación, se pone 500 ms después de `Ended`; cada uno, con un cambio de D-11 antes de cerrar [B4] (H-92) |
| El dictado del teclado (Gboard) o el teclado abierto compiten con la escucha | Error de ocupado o dos micrófonos | El teclado se cierra y el campo pierde el foco al pasar a `Preparing` (D-07). Si el servicio responde ocupado, el reintento y después el aviso de A-13. Exploración y certificación con el dictado de Gboard abierto |
| El teclado vuelve cuando el diálogo real del sistema devuelve el foco a la ventana de la hoja | Teclado abierto durante la escucha | Con la respuesta concedida, `Preparing` cierra el teclado y quita el foco del campo, así que no queda un editor que restaurar. El registro falso no cambia de ventana, así que se certifica con el diálogo real en el moto g84 (H-59) |
| Desde Android 10, si otra app ya graba, el sistema entrega silencio en vez de un error | «No te escuché bien» en vez de «ocupado» | Se acepta y la spec lo dice (A-13, §6). Certificación con otra app grabando |
| El interruptor de privacidad del micrófono (Android 12 o más) lo bloquea con el permiso concedido | El servicio graba silencio y sale «No te escuché bien»; o no avisa de listo y el plazo da «No se pudo usar…» con un no fatal | Se acepta y la spec lo dice (§6, A-16): la app no lo distingue de un servicio colgado. La exploración mide cuál de los dos ocurre y la certificación lo prueba en el moto g84 (H-55) |
| La denegación definitiva se clasifica mal tras la muerte del proceso o al cerrar el diálogo sin responder | Tras la muerte del proceso, una denegación inmediata más hasta ver «Abrir ajustes»; dos cierres sin responder en el mismo proceso dan «Abrir ajustes» aunque el sistema aún preguntaría | D-05: la memoria del proceso; la segunda negativa en el proceso ya es definitiva; «Abrir ajustes» olvida la definitiva y el siguiente toque vuelve a preguntar (H-24, H-54). A-10 lo dice. `AnswerMicrophonePermissionUseCaseTest` cubre la tabla. Certificación, cada secuencia desde el estado inicial del permiso (§9, H-93): Android 11 o más en el moto g84 (dos denegaciones, «Abrir ajustes» y «Preguntar siempre»), «No volver a preguntar» en Android 8 a 10 con `VoicePermissionManualTest`, y cerrar el diálogo tocando fuera una vez y dos |
| Muerte del proceso con el diálogo del sistema abierto | Conceder no empieza la escucha | Se acepta y la spec lo dice (§6, RF-022, D-05, H-62): un toque más, a cambio de no abrir el micrófono sin un toque. La certificación lo intenta una vez con `run-as … kill`; si la respuesta no llega, A-10 y §6 se ajustan (H-100) |
| Las instrumentadas dependen del servicio, del permiso o del modo del teléfono | Resultados distintos según el dispositivo, o pruebas que pasan sin comprobar nada | D-18: el puerto, la explicación, el registro de resultados y la memoria de las negativas, fijados en cada caso; la comprobación de `KoinGraphTest` vigila que las sustituciones lleguen. El diálogo del sistema, el servicio y el indicador del micrófono se certifican a mano en el moto g84 (H-23, H-25, H-65) |
| `showKeyboardOnFocus` o `readOnly` se comportan distinto según la versión o el teclado | Teclado que se abre al terminar, campo editable durante la escucha, o un lápiz que deja de abrir el teclado | `showKeyboardOnFocus` solo es falso mientras se atiende el foco de un resultado, y el campo no puede tener el foco mientras se dicta (D-10, H-71). `MakiComponentsTest` es la puerta de [B3], y los casos del lápiz y del foco de `TranslatorKeyboardTest`, la de [B4], en el moto g84, `maki_x86_64_api36` y `maki_x86_64_api26` (H-74). **Plan B:** al terminar no se pide el foco; la selección queda al final y RF-005 pasa a «con el texto completo visible», con un cambio en A-04, antes de [B4] (H-63) |
| El ViewModel pasa el límite de `TooManyFunctions` | detekt en rojo | D-04: `PendingTranslation` sale antes de añadir nada, en una tarea propia con `TranslateViewModelTest` en verde y sin cambios de comportamiento; `./gradlew detekt` en cada tarea |
| La ventana del lápiz cambia de tamaño con «Dictar» encima | Sombras recortadas, toques robados a la píldora o al avatar, pruebas de la 012 en rojo | D-07: el margen sigue siendo el del halo del lápiz. La misma tarea adapta `IdentityShadowsTest`, `PopupAccessibilityTest` y `DockKeyboardTest`, con el puerto fijado. `AnchoredPositionProviderTest` no cambia, porque el anclaje es el mismo |
| La explicación queda debajo de la hoja al abrirse las dos con el «Dictar» flotante | El usuario no ve «Continuar» | `VoiceDialogs` se compone después de `ComposerSheet` (D-07); la prueba pulsa con `tapOnScreen` y la certificación lo captura (H-31) |
| Un dictado de 30 s supera con facilidad los 300 caracteres | El texto se recorta y no se traduce solo | Se avisa del recorte (RF-023) y el texto queda para revisar. Es lo que pide la spec; el límite es remoto (`translate_max_chars`) si hiciera falta subirlo |
| De Android 8 a 11 el servicio no informa de que no admite el idioma | Reconoce mal o devuelve nada con `es-PE` | A-12 lo acepta: el servicio decide, y lo que devuelve sigue RF-007 o RF-008. Certificación en Android 8 a 10 si algún dispositivo de la lista de §9 trae servicio |
| El servicio desaparece (app de Google desactivada) entre la comprobación y el toque | Escucha que no empieza, o una excepción al destruir | `listen` comprueba primero y da `ServiceMissing` (RF-026); `ON_START` vuelve a comprobar; `destroy()` protegido (D-02). La exploración anota qué servicio toma el relevo al desactivar la app de Google (§9) |
| Unity y el micrófono: el reproductor o su audio compiten con el reconocedor | Errores de audio con el motor real | El avatar no reproduce audio. La certificación dicta con `unityDevDebug` mientras Lucía signa y con ella en reposo |
| La animación continua gasta batería o no respeta «Quitar animaciones» | Consumo, o movimiento con las animaciones quitadas | Solo late en `Listening` (como mucho 30 s). Compose aplica la escala de animación del sistema, y el texto no depende de ella. Se revisa con `audit_animations.py` y a mano con «Quitar animaciones» en la certificación |
| La 004 o la 005 cambian nombres al implementarse (`ExternalAppLauncher`, `SettingsUseCases`, `MakiSwitchRow`, `MakiConfirmDialog`, `SettingChange`, `SettingsTestSupport`, `PreferenceWriteFailure`) | El plan no encaja | La 006 no se desglosa hasta que la 005 esté certificada; si algo cambió, se ajustan §2 y §5 antes de las tareas, y la T02 anota entonces las revisiones en sus planes (H-86). Las tareas se desglosaron antes de implementar la 004 y la 005, «con la T01 como puerta», decidido por delegación de David, con su aprobación del 2026-10-24; la T01 (2026-10-23) no encontró nombres cambiados |
| La copia de la política cambia sin regenerar su referencia, o sus dos fechas no coinciden | `LegalDocumentTest`, `test_export_privacy_policy.py` o `check_licenses.py` en rojo; RNF-004 incumplido | D-16: la tarea cambia las dos fechas y ejecuta `export_privacy_policy.py` sin opciones en el mismo commit; si la versión de la 005 ya está publicada, el script exige la fecha nueva (005 D-04, H-20). La certificación comprueba que lo subido es `docs/privacidad/<fecha nueva>.html` |
| El audio sale del teléfono hacia el proveedor del servicio | Expectativa de privacidad rota si no se dice | A-06, la excepción acotada del parche 1.1.2 de P8, la explicación de RF-002 y el apartado 4 de la política lo dicen sin prometer de más. Forzar el reconocimiento sin conexión queda fuera de alcance |
| Las mediciones de RNF-002 no ven la ventana de la hoja, o se inflan esperando al reposo de Compose | Pruebas inestables, o que miden otra cosa | `millisBetweenNodes` sondea también las raíces de las demás ventanas y no espera al reposo; un dictado de calentamiento y la mediana de cinco medidas, como la 003 (H-57) |
| Las pruebas dejan cambiado el teléfono de David (modo oscuro, permisos, ajustes de animación, la opción de la voz) | Estado ajeno en el g84 | Las instrumentadas no conceden ni revocan permisos. Las que tocan el modo lo simulan con `setApplicationNightMode`, sin `cmd uimode`, y `resetSettings()` lo devuelve a `AUTO`; también devuelve la opción de la voz a activada (H-27, H-28). «Quitar animaciones» se prueba a mano y se devuelve. `SpeechExplorationTest` concede el permiso al paquete de prueba, no a la app instalada, y David devuelve el permiso a su estado inicial, marcas incluidas, con el procedimiento de §9 (H-93) |
| El servicio de voz no tiene el permiso de micrófono y Maki Simi sí (error 9) | «Sin micrófono no se puede dictar» en bucle, con la ficha de Maki Simi diciendo concedido | D-05: con `PermissionMissing` y el permiso de Maki Simi concedido, su propio aviso, sin recordarlo como una negativa (A-23, H-90). La exploración lo provoca quitando el micrófono al servicio, y la certificación lo repite |
| Un doble toque en «Continuar» lanza dos peticiones | El sistema contesta la segunda en el acto vacía, y se recordaría una negativa falsa | `confirmRationale` solo con la explicación abierta y una sola petición en curso en la Route (D-05, H-96) |
| Las secuencias manuales del permiso empiezan con las marcas de otra | Una certificación que da por buena la fila equivocada de la tabla de D-05 | §9: antes de cada secuencia, `pm revoke` y `pm clear-permission-flags … user-set user-fixed` (API 30 o más) o desinstalar e instalar, comprobado con `dumpsys package` (H-93) |
| El servicio manda la cola de los parciales aparte, da un sin coincidencia en falso tras listo, tarda en entregar el final con red lenta o desaparece sin que el sistema lo reasigne | Palabras perdidas, avisos en falso, «Escuchando…» largo o «No se pudo usar…» en cada toque | Pasos 13 a 15 del guion de D-03; si contradicen A-11 a A-13 o RF-025, cambian antes de [B2] (H-98) |
| Un «Terminar» pulsado justo cuando llega el final queda para el dictado siguiente | El siguiente dictado termina nada más estar listo | Un canal por dictado y las peticiones anteriores a `Listening` descartadas (D-04, H-73) |

## 9. Estrategia de pruebas

**Unitarias (JVM, `./gradlew test`).** Una clase sola se lanza así: `./gradlew :feature:translate:domain:test --tests "*DictateUseCaseTest*"`.

- **`:core:model`:** `VoiceDurationRangeTest`: «4,9 s, 5 s, 15 s y 15,1 s dan lt_5s, 5_15s, 5_15s y gt_15s», «cero segundos es lt_5s».
- **`:core:speech`:** `SpeechErrorCodesTest`: «cada código del servicio da su categoría», «un código desconocido es inesperado y conserva su número», «un rechazo del idioma sin red es un fallo de red», «un rechazo del idioma con red sigue siendo del idioma», «los demás códigos no preguntan por la red y dan su categoría» (A-26). `ActiveRecognitionTest`: «terminar con una escucha activa la alcanza», «sin escucha no alcanza nada», «cerrar una escucha anterior no borra la actual».
- **`:core:analytics`:** `AnalyticsEventMapperTest`, con las dos filas de la 006.
- **`:core:datastore`:** `DataStoreUserPreferencesRepositoryTest`: «traducir al terminar de dictar vale activado sin guardar y se guarda desactivado», «una escritura fallida de la opción devuelve el fallo y no lanza».
- **`:core:testing`:** `FakesTest`: «el reconocedor falso entrega lo programado y anota peticiones, finales y cancelaciones», «el reconocedor falso anota la cancelación al dejar de recogerlo», «con failWrites la opción de la voz devuelve el fallo y no cambia».
- **`:feature:translate:domain`**, con `runTest`, el reloj virtual (`testScheduler.timeSource`), Turbine, `FakeSpeechRecognitionGateway`, `FakeAnalyticsTracker`, `FakeAppLogger`, `FakeAppConfigRepository`, `FakeUserPreferencesRepository` y `FakeExternalAppLauncher`:
  - `DictateUseCaseTest`, con los casos de §4 y además «la gracia empieza una sola vez aunque se pida terminar dos veces», «sin listo en 5 s termina con Unexpected y lo registra sin texto», «un final con un código inesperado se registra con el código» y «un inesperado que el reintento supera no se registra»;
  - `DictationTextTest`, `AnswerMicrophonePermissionUseCaseTest` (la tabla de D-05, con los dos cierres sin responder), `CheckMicrophoneUseCaseTest`, `CheckVoiceInputUseCaseTest` y `OpenAppSettingsUseCaseTest` (abrir la ficha olvida la definitiva);
  - `TranslateDomainModuleTest`: «cada caso de uso de la voz se resuelve con el grafo real», «los tres casos de uso del permiso comparten la memoria de las negativas».
- **`:feature:translate:presentation`**, con `MainDispatcherRule` y los casos de uso reales sobre los fakes:
  - `DictationControllerTest`, con los casos de §4;
  - `TranslateViewModelVoiceTest`, con los casos de §4 y «la fuente vuelve a ser teclado tras Limpiar, tras traducir o con el campo vacío»;
  - `TranslateViewModelTest`, adaptada solo en el constructor.
- **`:feature:settings:domain`:** `SetVoiceAutoTranslateUseCaseTest` y `CheckVoiceInputUseCaseTest`, este con los mismos casos que el del traductor.
- **`:feature:settings:presentation`:** `SettingsViewModelTest`, con los casos de §4 y «mientras no llegan la primera lectura y la primera comprobación de la voz sigue cargando y su intent no guarda nada» (H-83).
- **`:app`:** `KoinGraphTest`: «el grafo resuelve el reconocimiento de voz en los dos motores», con `TimeSource.WithComparableMarks` en `handBuilt`, y la comprobación de 005 D-20 con los cuatro tipos nuevos (D-18).

**Scripts (`python -m unittest discover -s tools/tests`).** `test_checks.py` gana «test_android_speech_fuera_de_core_speech_termina_con_1», «test_android_speech_en_core_speech_termina_con_0», «test_audiorecord_o_mediarecorder_en_cualquier_sitio_termina_con_1», «test_audiorecord_con_import_comodin_o_nombre_completo_termina_con_1» y «test_audiorecord_en_un_comentario_termina_con_0», con sus fixtures. `test_export_privacy_policy.py` y `test_check_licenses.py`, de la 005, se pasan con la política nueva: la referencia de las pruebas del teléfono está al día y las dos fechas coinciden.

**Integración del adaptador (dispositivo, `./gradlew :core:speech:connectedDebugAndroidTest`).**

- `RecognitionListenerBridgeTest`: «listoParcialYFinalSeConviertenEnSusEventosConLaPrimeraAlternativa», «unResultadoSinAlternativasDaUnFinalVacio», «unErrorSeConvierteEnSuFallo», «unBufferDeAudioNoProduceEvento», «elParcialEsElTextoEstableSeguidoDeLaColaProvisional», «laColaProvisionalComoTextoSueltoTambienEntraEnElParcial», «elFinalSoloUsaElTextoEstable» (A-27) y «unRechazoDelIdiomaConRedEsDelIdiomaYSinRedEsDeRed» (A-26). Llama a los métodos del puente con `Bundle` reales. `ConnectivityNetworkStatusTest` comprueba la consulta de la red con el sistema real (A-26).
- `RecognizerIntentsTest`: «laPeticionLlevaModeloLibreIdiomaParcialesUnaAlternativaYElPaquete», «losExtrasDeLaPeticionSonExactamenteLosPermitidos» (con las versiones 26, 32, 33 y la del dispositivo), «desdeAndroid13PideFormatoOptimizadoParaLaCalidadYAntesNo» (A-32).
- `SpeechExplorationTest` (manual, `-Pandroid.testInstrumentationRunnerArguments.speechExploration=true`, solo en el moto g84, con alguien que hable y con `ExplorationActivity` en primer plano). Sigue el guion de D-03 y registra solo tiempos y códigos. El resultado va a D-03 y a `verification.md`.

**Integración de la app (dispositivo, motor simulado, `./gradlew :app:connectedMockDevDebugAndroidTest`).** Para una sola clase: `-Pandroid.testInstrumentationRunnerArguments.class=com.makisimi.app.TranslatorVoiceTest`.

- **Componentes, con `createComposeRule`:** `MakiComponentsTest`, con el campo de solo lectura, el foco sin teclado, devolver el teclado al enfoque con el campo enfocado, el indicador, el anunciador y la etiqueta de confirmar de `MakiConfirmDialog` (H-76). `TranslateScreenTest`, con los estados de la voz: sin voz, ofrecida, preparando, escuchando con parcial (con el contador, H-72), con cada diálogo, y «sinVozTraducirSigueAlFinalDeLaFila» (H-69).
- **La app, con el puerto fijado (D-18):**
  - `TranslatorVoiceTest` y `TranslatorVoicePermissionTest`, con `launchApp` y los casos de §4;
  - `TranslatorKeyboardTest`, con `SpeechGatewayRule` y la memoria vacía comprobada en `@Before` (H-66): «abrirLaHojaConDictarNoAbreElTeclado», «tocarElCampoDuranteLaEscuchaYTerminarNoAbreElTeclado» (H-71), «tocarElCampoTrasDictarAbreElTeclado», «trasAhoraNoConLaHojaAbiertaPorDictarUnToqueEnElCampoAbreElTeclado», «trasUnAvisoConLaHojaAbiertaPorDictarUnToqueEnElCampoAbreElTeclado» y «escribirEnMitadDelTextoConservaElCursor»;
  - `PopupAccessibilityTest`, `IdentityShadowsTest` y `DockKeyboardTest`, con `SpeechGatewayRule`, adaptadas a la ventana del lápiz con «Dictar»;
  - `FontScaleTest`, con `SpeechGatewayRule` y el servicio disponible: la ventana del lápiz con «Dictar» y, en su caso de Ajustes, la tarjeta «Voz», al 130 % y al 200 % (H-77). La hoja durante la escucha y los dos diálogos, con el `font_scale` real del sistema, van en `TranslatorVoiceTest` y `TranslatorVoicePermissionTest` (D-18, H-66, H-68);
  - `SettingsTest`, con `launchApp`, y `MainActivityMockTest`, con `SpeechGatewayRule`, de la 005, con la tarjeta «Voz»; `SettingsTestSupportTest`, de la 005, con los cuatro tipos que sustituye la 006 (H-67);
  - `LegalDocumentTest`, de la 005, con la referencia regenerada y la fecha nueva;
  - `IntentExternalAppLauncherTest`, de la 005, con `AppSettings`.
- **Tiempos (RNF-002, H-57).** Los casos de tiempo de `TranslatorVoiceTest` solo cuentan en el moto g84 (con `assumeTrue` sobre `Build.MODEL` y su motivo; en los emuladores se ejecutan sin la cota). Miden con `millisBetweenNodes`, que se amplía para sondear también las raíces de Compose de las demás ventanas, las de `WindowInspector.getGlobalWindowViews()` (desde la API 29), porque el campo y «Preparando…» están en la ventana de la hoja, que no cuelga de `activity.window.decorView`. No esperan al reposo de Compose, que incluye las transiciones internas de Material. Cada medida empieza en una marca de `SystemClock.elapsedRealtime()` tomada en el hilo principal, en el mismo `Runnable` que entrega lo que se mide: el toque, despachado a la vista raíz de la ventana de la hoja en el centro de su «Dictar», o el parcial, con `fake.emit`. Termina en el primer sondeo que ve «Preparando…» o el texto en el campo. Para eso `CatalogTestSupport` gana `millisUntilNode(start, until)`, una variante de `millisBetweenNodes` (H-97). Descartan un primer dictado como calentamiento y comparan con la cota la mediana de cinco medidas, como la 003.
- **Manual y fuera de la suite:** `VoicePermissionManualTest` (`-Pandroid.testInstrumentationRunnerArguments.permissionExploration=true`), con el diálogo real del sistema (D-18).

Se pasan en el moto g84 (tres botones) y en `maki_x86_64_api36` (gestos); `FontScaleTest` y los casos de letra grande de `TranslatorVoiceTest` y `TranslatorVoicePermissionTest`, también en `maki_x86_64_55in`; y `TranslatorVoicePermissionTest`, `TranslatorKeyboardTest` y `MakiComponentsTest`, también en `maki_x86_64_api26`. Ahora no se pueden lanzar: se pasan al cerrar [B1] (las del adaptador), [B3] y [B4].

**Servicios de cada dispositivo (H-59).** Al cerrar [B1], con los dispositivos libres, se listan los servicios de reconocimiento del moto g84 y de cada AVD (`adb shell cmd package query-services -a android.speech.RecognitionService`, o `dumpsys package` si esa versión no tiene el comando) y se anotan aquí. De esa lista sale:

- el dispositivo sin servicio, que es el que la dé vacía (lo esperable es `maki_x86_64_api26`, una imagen sin la app de Google): en él se certifica que no hay «Dictar» ni tarjeta. Si todos lo tienen, la única evidencia del caso negativo de RF-001 y RF-012 es la prueba con el puerto falso, y así se escribe en la certificación;
- en Android 8 a 10 sin servicio, «No volver a preguntar» se certifica con `VoicePermissionManualTest`;
- desactivar la app de Google en el moto g84 puede no quitar el servicio, porque el sistema reasigna `voice_recognition_service` a otro disponible (por ejemplo `com.google.android.tts`). Ese paso es de exploración: se anota qué servicio toma el relevo y, si no se reasigna, el paso 15 de D-03. RF-001 (vuelta a primer plano) y RF-026 se certifican quitando el servicio desde el ordenador, sin sacar la app del primer plano para RF-026: `adb shell pm disable-user --user 0 <paquete del servicio>` o, si el sistema le da el relevo a otro, `adb shell settings put secure voice_recognition_service <otro>`; después, `adb shell pm enable <paquete>` y el valor anterior (H-84). Si ningún dispositivo lo permite, su evidencia es la prueba con el puerto falso, y así se escribe.
- **moto g84 (2026-10-23, T17 y T25):** `voice_recognition_service` es `com.google.android.tts/com.google.android.apps.speech.tts.googletts.service.GoogleTTSRecognitionService` (`googletts.google-speech-apk_20260914.02_p2.986315744`), y también está `com.google.android.as/…AiAiSpeechRecognitionService` (`V.41.playstore.oemfull.843410720`). Con `com.google.android.tts` desactivado, el sistema reasigna `voice_recognition_service` a `com.google.android.as`, `isRecognitionAvailable` sigue verdadero y el servicio nuevo da el 12 tras listo; al reactivarlo no vuelve solo, así que la certificación de RF-001 y RF-026 en el moto anota el valor de antes y lo restaura con `settings put secure voice_recognition_service`. Los AVD quedan para cuando estén libres (T17).
- **maki_x86_64_55in (2026-10-23, T17, parte):** Android 16 (API 36); `query-services` da dos servicios, `com.google.android.as/…AiAiSpeechRecognitionService` y `com.google.android.tts/…GoogleTTSRecognitionService`, y `voice_recognition_service` es el de `com.google.android.tts` ([t17-servicios-maki_x86_64_55in.txt](evidencia/t17-servicios-maki_x86_64_55in.txt)). Faltan `maki_x86_64_api36` y `maki_x86_64_api26`, y con ellos saber si algún Android 8 a 10 trae servicio.

**De extremo a extremo y manual (certificación; moto g84 con `mockDevDebug` y `unityDevDebug`, y los AVD según la lista de arriba; Firebase con `google-services.json`):**

- **Dictado real:**
  - dictar con la hoja cerrada y abierta, con la opción activa y desactivada, con el motor cargando y con Lucía signando otra frase;
  - más de 30 s, con el final en menos de 1 s tras los 30 s, y un texto que pase de 300 caracteres;
  - «Terminar» con habla a medias antes de 5 s, con el final en menos de 1 s; «Cancelar»; y «Cancelar» y «Dictar» seguidos;
  - números («20») y puntuación.
- **Permiso.** Cada secuencia empieza desde el estado inicial del permiso, porque `pm revoke` quita el permiso pero no las marcas `USER_SET` y `USER_FIXED`, de las que dependen la explicación posible y el diálogo del sistema (H-93). En la API 30 o más: `adb shell pm revoke com.makisimi.app.dev android.permission.RECORD_AUDIO` y `adb shell pm clear-permission-flags com.makisimi.app.dev android.permission.RECORD_AUDIO user-set user-fixed` (si una imagen no tiene el comando, desinstalar e instalar). En `maki_x86_64_api26`: desinstalar e instalar. Antes de empezar, `adb shell dumpsys package com.makisimi.app.dev` confirma que `RECORD_AUDIO` no está concedido ni lleva esas marcas. Las secuencias, en este orden y cada una tras el reinicio:
  1. el diálogo del sistema y la primera denegación; volver a tocar «Dictar» y ver la explicación;
  2. dos denegaciones (Android 11 o más) y «Abrir ajustes»; elegir «Preguntar siempre» en la ficha y volver;
  3. un doble toque en «Continuar», que da una sola petición (H-96); conceder en el diálogo y que la escucha empiece sola, sin que el teclado vuelva al devolver el foco a la hoja;
  4. denegar dos veces y conceder en los ajustes; volver y dictar sin explicación;
  5. «Solo esta vez»;
  6. cerrar el diálogo tocando fuera, una vez y dos veces seguidas;
  7. con el diálogo del sistema abierto, `adb shell run-as com.makisimi.app.dev kill <pid>`, conceder y anotar si la respuesta llega y si la escucha empieza (H-100);
  8. en Android 8 a 10, «No volver a preguntar» con `VoicePermissionManualTest`.
- **Interrupciones:** Inicio, pantalla apagada, cerrar la hoja, una llamada en pantalla completa y `adb shell am kill` tras empezar a dictar. El indicador del micrófono se apaga en cada caso. Una llamada en aviso emergente no para la escucha (no hay `ON_STOP`): se anota lo que hace el servicio.
- **Servicio:**
  - modo avión (P9: «Dictar» visible, resultado según el servicio);
  - el dictado de Gboard abierto, otra app grabando, una alarma, el interruptor de privacidad del micrófono y auriculares Bluetooth si hay unos a mano;
  - el servicio quitado desde el ordenador, como dice «Servicios de cada dispositivo»: con la app en segundo plano y vuelta (RF-001), y con la app en primer plano antes de tocar «Dictar» (RF-026) (H-84);
  - el micrófono quitado al servicio con el de Maki Simi concedido: su aviso, sin «Abrir ajustes» (A-23, H-90);
  - sin «Dictar» ni tarjeta en el dispositivo sin servicio.
- **Accesibilidad:** TalkBack en la hoja durante la escucha con los dos «Dictar», con la opción activa y desactivada (con TalkBack el resultado queda siempre en la hoja, A-24); los dos diálogos, con «Abrir ajustes» anunciado como abrir los ajustes del teléfono (H-76); la tarjeta «Voz», con su nombre, su texto de apoyo y su estado (H-77); enfocar y pulsar «Terminar» durante la escucha y anotar si su nombre entra en el resultado (H-91); antes de cerrar [B4], a la velocidad por defecto y en las dos entradas, si TalkBack sigue hablando al abrirse el micrófono, si lee el cambio del estado y si «Dictado terminado» se oye, que fijan la espera de A-11 y el anuncio (H-92); «Quitar animaciones»; la letra al 200 % en el moto g84.
- **Pantallas:** capturas claras y oscuras de la ventana del lápiz con «Dictar», la hoja preparando, escuchando y al terminar, la explicación encima de la hoja abierta con el flotante, los dos diálogos y Ajustes con la tarjeta «Voz», para David (A-04).
- **Analítica:** DebugView con `voice_input_finished` (cada resultado posible que se pueda provocar) y `setting_changed` con `voice_auto_translate`; `translation_requested` con `source` `voice`; sin la analítica, ningún evento.
- **Manifiesto fusionado de release:** `RECORD_AUDIO`, el micrófono con `required="false"` y la consulta de `RecognitionService`, con `grep` frente a la lista de `docs/firebase.md`.
- **Política:** la copia en modo avión con la fecha nueva y lo que pasa con lo dictado (apartados 3 y 4); si David ya publicó, la página subida es `docs/privacidad/<fecha nueva>.html`.
- **Comprobaciones:** `./gradlew lint detekt`, `python tools/check_design_tokens.py`, `python tools/check_forbidden_imports.py`, `python tools/check_versions.py`, `python tools/check_remote_config.py`, `python tools/check_licenses.py` (sin librerías nuevas; las dos fechas de la política), `python scripts/export_privacy_policy.py` (la referencia al día), `python .claude/skills/android-architecture/scripts/audit_modules.py .` (módulo nuevo), `python .claude/skills/android-security/scripts/audit_security.py .` (manifiesto) y `python .claude/skills/sdd-workflow/scripts/validate.py`.

Sin apaisado (constitución §2).

## 10. Cumplimiento de la constitución

| Principio | Cómo lo cumple este plan |
|-----------|--------------------------|
| P1 | El puerto, sus eventos, sus fallos, el idioma y los tipos de la analítica viven en `:core:model`, sin `Locale` ni `Intent`. `DictateUseCase`, `DictationText`, `MicrophoneDenialMemory` y los casos de uso son Kotlin puro en `:feature:translate:domain` y `:feature:settings:domain`, con el tiempo de un `TimeSource` inyectado y pruebas JVM. `android.speech` solo aparece en `:core:speech` |
| P2 | `:core:speech` es un adaptador que solo depende de `:core:model` y `:core:common`. El traductor y Ajustes no se conocen: Ajustes tiene sus propias copias de los casos de uso de la opción y de la bandera, con los mismos nombres. «Abrir ajustes» usa el puerto de la 005, y `:app` cablea `speechModule`. `audit_modules.py` se pasa con el módulo nuevo |
| P3 | Ningún `com.unity3d` nuevo. La voz no depende del motor: `speechModule` entra en los dos flavors, y todas las instrumentadas corren en `mock` con el puerto falso. La certificación dicta también con `unityDevDebug` |
| P4 | `VoiceUi` inmutable dentro de `TranslateUiState`, con la fase como tipo sellado en el que solo `Idle` lleva un diálogo y solo `Listening` lo oído, y la hoja como `ComposerVisibility`, que dice qué pide el campo sin guardar un evento como estado (H-40). Intents nuevos en el `when` de `onIntent`. Los avisos son tipos (`TranslateNotice.Voice`), y pedir el permiso y anunciar son efectos. El ViewModel solo recibe casos de uso (`TranslateUseCases` y `DictationUseCases`, todos con `invoke`, H-82) y crea el controlador con ellos. En Ajustes, `SettingsPreferencesUi.Loading` dura hasta saber si se ofrece la voz, y `Loaded` la lleva como nula, sin un estado parcial (H-83). La Route lleva el permiso, TalkBack y el ciclo de vida; la Screen sigue sin estado, con vistas previas de cada fase y de cada diálogo |
| P5 | Solo componentes `Maki*`: `MakiFloatingButton`, `MakiIconButton`, `MakiButton`, `MakiConfirmDialog`, `MakiSwitchRow`, `MakiCard` y los nuevos `MakiListeningIndicator` y `MakiAnnouncer`. El icono `mic`, el token `MakiMotion.pulse` y la etiqueta de confirmar de `MakiConfirmDialog` entran en el sistema de diseño con sus pruebas y en `docs/diseno.md`; el tamaño del anunciador es una constante privada de su archivo (H-76, H-88). Los textos van en `strings.xml`, los botones tienen nombre y miden al menos 48 dp. `check_design_tokens.py` en cada tarea |
| P6 | El puerto nunca lanza: los errores del servicio son `SpeechFailure` y los esperados dan avisos tipados. El adaptador captura solo las tres excepciones esperadas en cada llamada al reconocedor, también al soltarlo, las registra y no las relanza (H-39). `callbackFlow` y `channelFlow` relanzan la cancelación. Solo lo inesperado va a `AppLogger`, sin texto. La escritura de la opción no lanza y devuelve `AppResult<Unit, PreferenceWriteFailure>`, como las de Ajustes de la 005 (H-21), y su fallo es `SettingSaveResult.Failed` |
| P7 | Ninguna dependencia ni versión nueva: `SpeechRecognizer`, `AccessibilityManager`, el lanzador de resultados, `LocalActivity`, `LifecycleEventEffect` y `TimeSource` vienen del SDK, de Activity Compose 1.13, de Lifecycle 2.11 y de la biblioteca estándar. `:feature:translate:presentation` declara `androidx-activity-compose`, que ya está en el catálogo y le llegaba de forma transitiva (H-47). `:core:speech` aplica `makisimi.android.library` y solo declara `namespace` y dependencias. `check_versions.py` y la verificación de dependencias no cambian |
| P8 | Con el parche 1.1.2 (D-17, en `docs/constitution.md`), que solo añade la excepción del audio del dictado y cuya confirmación explícita por David es condición para empezar [B1] (H-85): `RECORD_AUDIO` se pide en contexto, al tocar «Dictar» con una explicación, nunca al arrancar. La única consulta nueva de `<queries>` es la del servicio, y está justificada; el micrófono no es una característica obligatoria. La app no usa `AudioRecord` ni `MediaRecorder`, ignora el audio de `onBufferReceived` y no pide el audio al servicio, con una lista cerrada de extras; `check_forbidden_imports.py` lo vigila en todo el código de producción. La analítica solo recibe `duration_range`, una longitud en el tiempo en tres tramos, `result`, una categoría cerrada sin contenido, como `source`, `origin` y `environment`, y el ajuste; nada registra lo dictado, tampoco la exploración (D-14, H-79). La política dice qué pasa con lo dictado sin prometer que no se guarda en ningún servidor, y cuenta los dictados y la opción (D-16, H-81). `audit_security.py` al cerrar [B1] y en la certificación, y revisión con `grep` del manifiesto fusionado |
| P9 | La bandera `feature_voice_input` ya tiene su valor por defecto y se aplica en el arranque. No hay claves nuevas. Los 30 s son un requisito de la spec (A-03), no configuración. La certificación incluye el modo avión |
| P10 | §12 y el parche de la constitución entraron en `spec.md` y en `docs/constitution.md` antes de la segunda ronda de la puerta 2, y A-21 a A-25 después, por la delegación de David y con su aprobación del 2026-10-24 (cabecera, H-37); este plan, aprobado por la misma delegación tras la segunda ronda (§11). Las enmiendas de 005 RF-019 y A-15 y de 002 RNF-002 viajan en el commit del código (§12.10, H-75). Las revisiones de 002 D-09, D-12, D-15 y D-19, de 004 D-10 y D-18, de 005 D-01, D-05, D-10, D-18, D-20 y §3, y de 012 D-04, D-10 y D-12 se anotan en sus planes en la T02 de la 006, con la 004 y la 005 ya cerradas (H-86). Las tareas van con la prueba primero. Conventional Commits con `build:`, `feat(model)`, `feat(speech)`, `feat(translate)`, `feat(settings)`, `feat(designsystem)`, `feat(app)`, `refactor(translate)` (D-04), `test(app)`, `docs(constitution)` y `docs(specs)` |

## 11. Auditoría de consistencia

<!-- La rellena la auditoría (puerta 2). El plan no se aprueba sin «APROBADA». -->

**Historial.** Primera ronda (2026-10-22, tres enfoques independientes sobre la versión 1: cobertura y pruebas (L1), arquitectura y simplicidad (L2), y fallos en la ejecución (L3)): RECHAZADA con 46 hallazgos, 2 bloqueantes, 20 mayores y 24 menores.

- **Numeración.** Van de H-20 a H-65, porque H-01 a H-19 son los de la auditoría de la spec (§12.11). Entre paréntesis va el identificador de cada enfoque.
- **Los bloqueantes.** Son dos: la política apoyada en el registro de huellas que la versión 3 de la 005 quitó (H-20), resuelto en esta versión; y el plan escrito contra una spec y una constitución que aún no tienen sus cambios (H-37), que se cierra fuera del plan con el commit de la cabecera y repitiendo la auditoría.
- **Duplicados.** Siete repiten otro hallazgo: H-38 y H-49 repiten H-22; H-48 repite H-31; H-56 repite H-25; H-58 repite H-27; H-60 repite H-36; y H-61 repite H-26. Se resuelven juntos H-32 y H-52, H-42 y H-64, y H-29 y H-63.
- **Descartes.** Ningún hallazgo se descarta entero. H-45 se descarta en su propuesta principal: la exploración sigue siendo requisito de [B2], porque H-50 y H-51 muestran que lo que encuentre puede cambiar el dominio y las aclaraciones; se aplican sus otras dos propuestas. Se descartan, con su motivo, alternativas concretas: un `Channel` o un `MutableSharedFlow` con búfer por escucha (H-22), medir el tiempo de la respuesta para distinguir un cierre (opción (a) de H-24), leer la explicación real con `assumeTrue` (H-25), ampliar `MakiButton` y `MakiConfirmDialog` (H-30), reutilizar el reconocedor en el respaldo (H-32), un contador de texto externo (H-35), un efecto de foco que aplique la Route (H-40), la redacción amplia del parche como enmienda menor (H-41), que «Terminar» herede la identidad del nodo de «Dictar» (H-53), pedir sin la explicación tras abrir los ajustes (H-54), el percentil 95 de RNF-002 (H-57), empezar la escucha sin un toque tras la muerte del proceso (H-62) y una comprobación automática de los permisos del manifiesto fusionado (H-64).
- **Cambios de la spec.** Quince hallazgos cambian el texto propuesto en §12, por delegación de David y con su aprobación del 2026-10-24: H-20 (A-07 y RNF-004), H-24 y H-54 (A-10, RF-016 y §6), H-32 y H-52 (A-12 y A-13), H-34 (A-08 y §6), H-41 (§12.9), H-42 y H-64 (RNF-001, A-07 y A-17), H-44 (A-14), H-51 (A-12), H-53 (A-11, A-15 y RNF-003), H-55 (A-16 y §6), H-57 (RNF-002) y H-62 (A-10 y §6). Están en §12.11.
- **Estado.** Todos quedan resueltos en esta versión 2 salvo H-37, que se cierra al llevar §12 y el parche a `spec.md` y a la constitución, y al repetir la auditoría en la segunda ronda. H-37 quedó cerrado el 2026-10-22: §12.1 a §12.8 están en `spec.md` (Aprobado) y el parche 1.1.2 en `docs/constitution.md`, por delegación de David y con su aprobación del 2026-10-24; la segunda ronda revisa los textos aplicados.

Segunda ronda (2026-10-22, tres enfoques independientes sobre la versión 2, ya con la spec y la constitución enmendadas: cobertura y pruebas (L1), arquitectura y simplicidad (L2), y fallos en la ejecución (L3)): 35 hallazgos, ninguno bloqueante, 9 mayores y 26 menores, en H-66 a H-100.

- **Duplicados.** H-94 repite H-66, H-95 repite H-71 y la primera parte de H-99 repite H-89. H-91 y H-92 se resuelven juntos, porque deciden entre los dos qué hace la app con TalkBack.
- **Simplificaciones.** Salen `MicrophonePermissionPolicy`, `MicrophonePermissionUseCase` y la llamada a `settingsOpened()` del controlador (H-82); el token `MakiSizes.announcer` (H-88); la delegación de la sobrecarga de `String` del campo (H-74); `voiceOffered` de Ajustes (H-83); `ComponentActivity` en la exploración (H-89); y la pantalla dividida de la certificación (H-84).
- **Descartes.** Ningún hallazgo se descarta entero. Se descartan, con su motivo, alternativas concretas que algunos proponían: dar a «Terminar» el foco con TalkBack (opción (a) de H-91), contar la espera desde la animación de la hoja (H-92), no emitir los avisos del traductor durante el dictado (H-70), ocultar el contador (H-72), juntar en una actualización el estado de la voz y el resultado (H-71), que la sobrecarga de `String` delegue en la nueva (H-74), dejar que el texto del diálogo diga a dónde lleva «Abrir ajustes» (H-76), una enmienda de la lista de P8 (H-79), `offered: Boolean?` en el traductor (H-83), `RequestMultiplePermissions` (H-96), el fake con el permiso como función (H-99), el aviso genérico para el servicio sin permiso (H-90), dejar el apartado 3 de la política como está (H-81) y medir los parciales desde el anterior (H-97).
- **Cambios de la spec.** Seis hallazgos cambian `spec.md`, por delegación de David y con su aprobación del 2026-10-24: H-81 (A-21, A-07 y RNF-004), H-87 (A-22 y A-07), H-90 (A-23, A-13 y un caso límite de §6), H-91 (A-24, RF-006 con un escenario nuevo, RF-017 y A-15), y H-70 y H-92 (A-25, A-11, A-15, RNF-003 y un caso límite de §6). H-75 enmienda 002 RNF-002, que viaja con el código (§12.10). H-100 puede cambiar A-10 y §6 tras la certificación, con su regla escrita.
- **Estado.** Los 35 quedan resueltos en esta versión 3. Sin ningún bloqueante abierto, la auditoría queda APROBADA y el plan, aprobado bajo la delegación de David del 2026-10-22 y con su aprobación del 2026-10-24.

| Hallazgo | Gravedad | Resolución |
|----------|----------|------------|
| H-20 (L1-01) Los documentos y RNF-004 se apoyan en `scripts/privacy_policy_versions.txt`, `--register` y la huella, que la versión 3 de la 005 quitó; la prueba citada no existirá y, al cambiar la política, fallarían `LegalDocumentTest`, `test_export_privacy_policy.py` y `check_licenses.py` | Bloqueante | Resuelto con la propuesta: D-16 sigue 005 D-04 v3. Cambian las dos fechas, ISO y legible; `export_privacy_policy.py` sin opciones reescribe `app/src/androidTest/assets/legal/privacy_policy.txt`, que entra en el árbol de [B5]; las pruebas de RNF-004 son `LegalDocumentTest.losTextosLegalesSonIgualesASusReferencias`, «test_la_referencia_de_las_pruebas_del_telefono_esta_al_dia» y `check_licenses.py`. Si la versión de la 005 ya está publicada, la fecha nueva es obligatoria, y `--publish` lo hace David al publicar. Salen del diseño todas las menciones al registro, a `--register` y a la huella (cabecera, §2, §3, §4, §6, D-16, §8, §9); solo quedan como descarte en D-16 y en esta tabla. A-07 y RNF-004 dicen que la página se publica con el bundle de tienda que la lleva (§12) |
| H-21 (L1-02) `setVoiceAutoTranslate` devuelve `Unit` y el caso de uso relee, el patrón que 005 v3 descartó; releer puede dar «guardado» en falso con la lectura fallida | Mayor | Resuelto con la propuesta: `setVoiceAutoTranslate` devuelve `AppResult<Unit, PreferenceWriteFailure>`; `SetVoiceAutoTranslateUseCase` da `Unchanged`, `Saved` (y registra) con `Success` o `Failed` sin registrar con `Failure`; el fake con `failWrites` devuelve `Failure(Storage)`; `DataStoreUserPreferencesRepositoryTest` gana «una escritura fallida de la opción devuelve el fallo y no lanza». Se anota «Revisada por la 006» bajo 004 D-18 (cabecera, §3, §5, §6, D-15, §9, §10) |
| H-22 (L1-03) `finishSignals.tryEmit` sobre un `MutableSharedFlow` sin búfer devuelve falso con la escucha recogiendo: «Terminar» y los 30 s nunca llegan a `stopListening()`, la gracia lo disimula y ninguna prueba lo ve; el KDoc promete cancelar la escucha anterior sin diseño | Mayor | Resuelto con la simplificación de H-38: el adaptador guarda la escucha en curso en `ActiveRecognition` (pura, con `ActiveRecognitionTest`) y `finishListening()` pasa a `suspend` con `withContext(dispatchers.main)`, sin flujo intermedio que pierda la señal ni suscripción tardía. El KDoc dice que quien llama garantiza una escucha a la vez. La exploración y la certificación tienen un paso obligatorio: «Terminar» antes de 5 s y el final en menos de 1 s; el resultado va a D-03 (D-02, D-03, §4, §5, §8, §9). Descartado el `Channel(CONFLATED)` o el `MutableSharedFlow(extraBufferCapacity = 1)` por escucha: más fontanería que guardar la escucha en curso |
| H-23 (L1-04) Las pruebas existentes que se adaptan (`MainActivityMockTest`, `PopupAccessibilityTest`, `IdentityShadowsTest`, `DockKeyboardTest`, `TranslatorKeyboardTest`, `FontScaleTest`) corren con el adaptador real, así que «Dictar» y la tarjeta dependen del dispositivo; D-18 no sustituye `AnalyticsTracker` | Mayor | Resuelto con la propuesta: D-18 decide que toda instrumentada que mira la voz fija el puerto, con `launchApp(overrides)` en las que lanzan la Activity en cada caso y con `SpeechGatewayRule` (`@get:Rule(order = 0)`, antes de la regla de la Activity) en las que siguen con `createAndroidComposeRule`, nombradas una por una. `AnalyticsTracker` entra en las sustituciones junto con `SpeechRecognitionGateway` y `AppConfigRepository`. El servicio real solo se certifica a mano (§3, §4, §9) |
| H-24 (L1-05) Con la regla de D-05, cerrar dos veces el diálogo del sistema sin responder da `DeniedPermanently`, aunque el sistema lo seguiría mostrando, contra el caso límite y A-10 propuestos | Mayor | Resuelto con la opción (b), por delegación de David y con su aprobación del 2026-10-24: se acepta y se dice. A-10 y el caso límite de §6 dicen que, con otra negativa ya vista en el proceso, un cierre sin responder se trata como definitiva; la tabla de D-05 gana la fila; `MicrophonePermissionPolicyTest` gana «cerrar el diálogo dos veces seguidas sin responder es definitiva»; la fila de §8 dice el impacto real. Lo suaviza H-54: «Abrir ajustes» deja volver a preguntar. Descartada la opción (a), medir cuánto tarda la respuesta: un umbral que calibrar en cada teléfono para un caso raro que ya tiene salida |
| H-25 (L1-06) Las instrumentadas del permiso leen el `shouldShowRequestPermissionRationale` real, que depende del historial del permiso en el paquete que David certifica a mano | Mayor | Resuelto con la primera propuesta: la Route lee la explicación posible de `LocalMicrophoneRationale`, que `VoiceTestSupport` sustituye junto al registro de resultados falso; `TranslatorVoicePermissionTest` fija «antes» y «después» y prueba cada fila de la tabla de D-05 (D-05, D-18, §3, §4, §5). Descartado leer la explicación real con `assumeTrue` en `@Before`: se saltarían las pruebas justo en el teléfono que David certifica |
| H-26 (L1-07) La denegación vista vive en el ViewModel, que se pierde al salir con Atrás del destino de inicio aunque el proceso siga | Menor | Resuelto con la primera propuesta: `MicrophoneDenialMemory`, un `single` de `translateDomainModule` que dura lo que el proceso, usado por el controlador a través de `MicrophonePermissionUseCase` (sustituye a `CheckMicrophonePermissionUseCase`). `TranslateDomainModuleTest` y `MicrophonePermissionUseCaseTest` comprueban que dos casos de uso la comparten; `VoiceTestSupport` pone una nueva en cada caso (D-05, D-18, §3, §5, §6) |
| H-27 (L1-08) «cambiarElModoOscuroDuranteLaEscuchaNoLaInterrumpe» usa `cmd uimode night` y una restauración de 005 D-20 que la versión 3 de la 005 quitó | Menor | Resuelto con la propuesta: simula el cambio con `UiModeManager.setApplicationNightMode(MODE_NIGHT_YES)`, como `UiModeTest`, con `assumeTrue` de la API 31 y su motivo, y `resetSettings()` lo devuelve a `MODE_NIGHT_AUTO` (D-18, §4, §8) |
| H-28 (L1-09) `resetSettings()` de la 005 no devuelve «Traducir al terminar de dictar» a su estado inicial, y una prueba que la lea fallaría según el orden | Menor | Resuelto con la primera propuesta: `SettingsTestSupport.resetSettings()` devuelve `voice_auto_translate` a verdadero en `@Before` y en `@After`; entra en el árbol de §3, en D-18 y en la fila de §8 |
| H-29 (L1-10) No se dice cuándo es falso `showKeyboardOnFocus`; si lo es siempre, tras «Ahora no» o un aviso con la hoja abierta por el flotante el primer toque solo enfoca | Menor | Resuelto con la propuesta: solo es falso mientras se atiende la petición de foco de un resultado (`Open(Quiet)`), y vuelve a verdadero con el campo enfocado. `TranslatorKeyboardTest` gana «trasAhoraNoConLaHojaAbiertaPorDictarUnToqueEnElCampoAbreElTeclado» y el mismo caso tras un aviso, también en `maki_x86_64_api26`; `MakiComponentsTest`, que devolverlo a verdadero con el campo enfocado no abre el teclado (D-10, §4, §9). Junto con H-63 |
| H-30 (L1-11) `MakiButton` no tiene `contentDescription` y `MakiConfirmDialog` no tiene `modifier`, y el árbol de [B3] no amplía ninguno | Menor | Resuelto con la segunda opción: `DictationBar` pone los nombres con `Modifier.semantics { contentDescription = … }`, y las pruebas buscan los diálogos por su título; salen `VOICE_RATIONALE` y `VOICE_DENIED` (§2, §3, §5, D-11). Descartado ampliar los dos componentes: un cambio del sistema de diseño para un solo uso, como ya descartó la 005 con `MakiButton` (005 H-24) |
| H-31 (L1-12) Con el «Dictar» flotante, la hoja y la explicación aparecen en el mismo fotograma, y no se dice qué ventana queda encima; `performClick` no lo vería | Menor | Resuelto con la propuesta: `VoiceDialogs` se compone en `TranslateScreen` después de `ComposerSheet`; en el caso del flotante, «Continuar» y «Ahora no» se pulsan con `tapOnScreen`, y la certificación lo captura (D-07, §4, §5, §8) |
| H-32 (L1-13) Recrear el reconocedor en el acto (respaldo de idioma, «Cancelar» y «Dictar») suele dar `ERROR_RECOGNIZER_BUSY` o `ERROR_CLIENT`; no se dice qué hace un rechazo de idioma tardío | Menor | Resuelto: un `MicrophoneBusy` o un `Unexpected` del servicio antes de estar listo se reintenta una sola vez por dictado a los 300 ms, con su caso en `DictateUseCaseTest` y anotado en A-13; la exploración incluye un respaldo forzado y «Cancelar» y «Dictar» seguidos; fila de riesgo en §8. El rechazo tardío: antes de cualquier parcial con texto, repite y vuelve a `Preparing`; después, `Failed(LanguageRejected)`, con sus casos (D-03, D-19, §4, §5, A-12, A-13). Descartado reutilizar el mismo reconocedor: un reconocedor vivo entre dos flujos, y no cubre «Cancelar» y «Dictar». Junto con H-52 |
| H-33 (L1-14) Con un recorte, TalkBack oiría el aviso `Trimmed` y además «Dictado terminado» | Menor | Resuelto con la propuesta: `AnnounceDictationFinished` solo se emite sin aviso del recorte; `TranslateViewModelVoiceTest` gana «un dictado recortado anuncia solo el aviso del recorte» (§3, §4, §5, D-11) |
| H-34 (L1-15) `DictationText.compose` recibe el máximo remoto, así que recortaría un borrador restaurado que ya lo supera, contra la regla de la 002 | Menor | Resuelto con la primera propuesta: el techo es el de `changeText`, `maxOf(maxChars, draft.length)`, y `Composed` lleva el techo para el aviso; `DictationTextTest` gana «con el borrador por encima del máximo el techo es el borrador y lo dictado no cabe». A-08 y el caso límite de §6 lo dicen (D-08, §4, §5, §12) |
| H-35 (L1-16) `TranslateInput` toma como texto de fuera cualquier diferencia, así que un estado que llega un fotograma tarde mueve el cursor o pierde una letra | Menor | Resuelto con la primera propuesta: el campo solo reacciona cuando cambia el texto que llega, y uno igual al último que mandó es el eco de lo escrito y conserva la selección; `TranslatorKeyboardTest` gana «escribirEnMitadDelTextoConservaElCursor» (D-10, §5, §9). Descartado el contador de texto externo en el ViewModel: otra pieza de estado para lo que el campo ya sabe |
| H-36 (L1-17) «irAOtraSeccionDuranteLaEscuchaLaCancela» pasaría por cerrar la hoja, cuyo velo tapa la píldora, y no prueba el `ON_STOP` | Menor | Resuelto con la propuesta: sale la prueba. El `ON_STOP` lo cubre «pasarASegundoPlanoDuranteLaEscuchaLaCancela», y la fila de RF-009 y D-12 dicen que cambiar de sección exige cerrar antes la hoja (§4, D-12) |
| H-37 (L2-01) La puerta 2 no puede aprobar: `spec.md` sigue en Borrador sin RF-012 a RF-026, RNF-004 ni A-04 a A-19; el parche de P8 no está en la constitución y, sin él, D-02 y D-17 incumplen P8; §12 duplica la spec | Bloqueante | Aceptado; se cierra fuera del plan. La cabecera fija la secuencia: un commit `docs(specs)` con §12 en `spec.md` («Aprobado» por delegación de David, con su aprobación del 2026-10-24) y el parche de P8, con la redacción de H-41, en `docs/constitution.md`; §12 se sustituye por una línea que remite a `spec.md`, conservando §12.11 como registro; después, `validate.py --feature 006` con el plan provisionalmente en Aprobado y la segunda ronda de la puerta 2 sobre los textos aplicados. Esta revisión solo cambia el plan. **Cerrado el 2026-10-22:** §12.1 a §12.8 entraron en `spec.md`, con `> **Estado:** Aprobado`, y el parche 1.1.2 en `docs/constitution.md`; §12.1 a §12.9 quedan como una nota que remite a ellos, y se conservan §12.10 y §12.11. La revisión de la puerta 1 añadió A-20 (RF-022 con la excepción de A-10 y §6) y partió el escenario de RF-018. `validate.py` con el plan provisionalmente en Aprobado da solo el error esperado. Quedan el commit y la segunda ronda |
| H-38 (L2-02) El mismo `tryEmit` sin búfer, y el KDoc que promete cancelar la escucha anterior | Mayor | Duplicado de H-22, resuelto allí con esta propuesta: la escucha en curso guardada y `finishListening()` `suspend` en el hilo principal; el KDoc dice «quien llama garantiza una escucha a la vez». El paso «Terminar entrega el final» entra en la exploración y en la certificación |
| H-39 (L2-03) `stopListening()`, `cancel()` y `destroy()` no están protegidos; `destroy()` lanza `Service not registered` en algunos teléfonos y cerraría la app desde `awaitClose` | Mayor | Resuelto con la propuesta: cada llamada al reconocedor captura las tres excepciones esperadas, las registra con `AppLogger.error(COMPONENT, "stop", "cancel" o "destroy", e)` y no las relanza; `destroy()` va en un `finally`. D-02 y la fila de §8 lo recogen (§5, §10) |
| H-40 (L2-04) `VoiceUi` admite combinaciones imposibles; `fieldFocusRequest` es un evento guardado como estado que se repite al volver a crear la hoja; `composerFocusOnOpen` solo tiene sentido con la hoja abierta | Mayor | Resuelto: `DictationUi` sellado (`Idle(dialog)`, `Preparing`, `Listening(heard)`) con `offered` aparte, y `isDictating` y `fieldDisplay` derivados de él; `composerOpen` y el foco al abrir se unen en `ComposerVisibility` (`Closed` u `Open(FieldFocus)`), con `composerOpen` derivado para no tocar las pruebas de la 002; el foco sin teclado es `Open(Quiet)`, que el campo consume con `FieldFocusHandled` y que cerrar la hoja descarta (§5, D-07, D-10, §10). Descartado el efecto de una sola vez aplicado por la Route con su `FocusRequester`: sin prueba JVM, y la Route no ve cuándo el campo quedó enfocado |
| H-41 (L2-05) El parche dice «nunca sale del dispositivo por obra de la app» para las tres fuentes: debilita la garantía del texto escrito y fotografiado, que no lo necesitan, y no es una aclaración | Mayor | Resuelto con la propuesta: la regla del texto queda absoluta y se añade una excepción única, acotada al audio del dictado; con ese alcance, la clasificación como parche se sostiene. El registro de enmiendas y D-17 lo dicen, y encabeza la lista de revisión explícita de David en la cabecera (§12.9, D-17, §10). Descartada la redacción amplia como enmienda menor (1.2.0) |
| H-42 (L2-06) Sin `uses-feature` con `required="false"`, Play dejaría de ofrecer la app a dispositivos sin micrófono; el formulario de seguridad de los datos no tiene respuestas escritas | Menor | Resuelto con la propuesta: `<uses-feature android:name="android.hardware.microphone" android:required="false" />` en el manifiesto de `:core:speech`, en la revisión del manifiesto fusionado y en `docs/firebase.md`, que deja escritas las respuestas del formulario y que `RECORD_AUDIO` y la consulta no piden el formulario de declaración de permisos (la tarea lo confirma con la política de Play vigente). RNF-001 y A-17 lo dicen (§5, §6, D-02, D-16, §8, §12). Junto con H-64 |
| H-43 (L2-07) `onBufferReceived` no se nombra ni se prueba; la lista de extras prohibidos no incluye `GET_AUDIO` ni `GET_AUDIO_FORMAT`; la regla del script se salta con un comodín o con el nombre completo; la verificación de P8 dice «en cualquier sitio» | Menor | Resuelto con la propuesta: D-02 dice que `onBufferReceived` se ignora y no se copia, con «unBufferDeAudioNoProduceEvento»; `RecognizerIntentsTest` comprueba una lista cerrada de cinco extras; el script busca `android.media.AudioRecord` y `android.media.MediaRecorder` en cualquier línea que no sea un comentario, además de `import android.media.*`, y `android.speech` también con el nombre completo, con sus casos; la verificación de P8 dice «en el código de producción de `app/`, `core/` y `feature/`» (§4, §5, D-17, §9, §12.9) |
| H-44 (L2-08) Cuatro taxonomías paralelas (`SpeechFailure` con 16 casos, `DictationProblem`, `VoiceNotice`, `VoiceInputResult`) para una sola tabla | Menor | Resuelto con la propuesta: `SpeechFailure` se reduce a las categorías de A-13 (`Network`, `NotResponding`, `MicrophoneBusy`, `NoMatch`, `LanguageRejected`, `PermissionMissing`, `ServiceMissing`, `Unexpected(code)`), las agrupa `SpeechErrorCodes`, sale `DictationProblem` y `DictationEnd.Failed` lleva el `SpeechFailure`; quedan dos mapeos, aviso y analítica. Los códigos inesperados los registra el dominio al terminar, así que uno que el reintento supera no se registra; A-14 lo dice (D-01, D-03, D-14, §4, §5) |
| H-45 (L2-09) `SpeechExplorationTest` es código permanente para calibrar dos constantes una vez, bloquea [B2] y no prohíbe registrar el texto | Menor | Descartado en su propuesta principal, quitar la exploración como requisito de [B2]: H-50 y H-51 muestran que lo que encuentre (los códigos en modo avión, el orden del rechazo del idioma, el error 8 al recrear) cambia el dominio y las aclaraciones, y descubrirlo en [B4] obligaría a rehacer [B2]. Se aplican sus otras dos propuestas: `AGENTS.md` dice cómo se lanza, y D-03 y D-18 dicen que solo registra tiempos y códigos, nunca el texto |
| H-46 (L2-10) La regla «bandera y servicio» tiene dos nombres (`CheckVoiceInputUseCase`, `IsVoiceInputOfferedUseCase`) y el adaptador se nombra por la plataforma | Menor | Resuelto con la propuesta: la copia de Ajustes se llama también `CheckVoiceInputUseCase`, en su paquete y con los mismos casos de prueba, y D-13 lo dice; el adaptador pasa a `SystemSpeechRecognitionGateway` (§1, §3, §4, §5, D-02, D-13) |
| H-47 (L2-11) La Route usa `rememberLauncherForActivityResult`, `RequestPermission` y `LocalActivity`, de `activity-compose`, que el módulo solo recibe de forma transitiva | Menor | Resuelto con la propuesta: `feature/translate/presentation/build.gradle.kts` [B4] declara `implementation(libs.androidx.activity.compose)`, que ya está en el catálogo; no es una dependencia nueva ni toca P7, y `audit_modules.py` no cambia (§2, §3, §10) |
| H-48 (L2-12) No se dice dónde se compone `VoiceDialogs` respecto a `ComposerSheet` | Menor | Duplicado de H-31, resuelto allí; la certificación captura la explicación encima de la hoja abierta con el flotante y sin permiso |
| H-49 (L3-01) El mismo `tryEmit`; se pide sacar la fontanería a una clase pura y una cota de menos de 1 s | Mayor | Duplicado de H-22, resuelto allí: `ActiveRecognition` es la clase pura con prueba JVM, y la exploración y la certificación exigen el final en menos de 1 s tras «Terminar», no a los 5 s de la gracia |
| H-50 (L3-02) La exploración corre sin Activity en primer plano: con el micrófono «solo mientras se usa» y la comprobación del `AttributionSource`, daría el error 9 o silencio, y no hay campo para el dictado de Gboard | Mayor | Resuelto con la propuesta: `SpeechExplorationTest` lanza y mantiene reanudada `ExplorationActivity`, una `ComponentActivity` con un `EditText` declarada en el manifiesto de `androidTest` de `:core:speech`, abierta con `ActivityScenario`; crea la escucha desde su hilo principal y su primera comprobación es `onReadyForSpeech` sin el error 9 (D-18, §3, §6, §9) |
| H-51 (L3-03) La exploración solo puede cambiar los dos plazos de 5 s; faltan casos que cambian A-11 a A-13 y una regla para cuando no coincidan | Mayor | Resuelto con la propuesta: D-03 enumera el guion de diez pasos, que incluye (a) a (f), «Terminar» antes de 5 s, «Cancelar» y «Dictar» seguidos y el interruptor de privacidad; la regla: si un código o un orden contradice A-11, A-12 o A-13, la tabla y la aclaración cambian antes de [B2], con su caso en `DictateUseCaseTest`, por delegación de David y con su aprobación del 2026-10-24. El servicio y su versión van a D-03 y a `verification.md`. Para (d), D-19 y A-12 fijan la vuelta a `Preparing` y los 30 s de nuevo con el segundo listo (D-03, D-19, §9, §12) |
| H-52 (L3-04) Recrear el reconocedor tras `destroy()` da 8 o 5, con avisos falsos | Mayor | Resuelto junto con H-32, con la segunda opción: el reintento único de un «ocupado» o un inesperado antes de estar listo, con su caso en `DictateUseCaseTest` con el reloj virtual, y «Cancelar y Dictar en el acto» y el respaldo forzado en la exploración y en la certificación. Descartada la primera opción, reutilizar la instancia durante el respaldo |
| H-53 (L3-05) Con TalkBack, el «Dictar» de la hoja desaparece y TalkBack lee otro nodo al abrir el micrófono; el anunciador sin tamaño no llega al árbol de accesibilidad; con la traducción automática la hoja, y su anunciador, se cierran | Mayor | Resuelto: D-11 decide, no como plan B, que con TalkBack activo (`isTouchExplorationEnabled`, que lee la Route y manda con `ScreenReaderChanged`) la escucha se pide 700 ms después de mostrar «Preparando…», en las dos entradas, y A-11 y A-15 lo dicen; `MakiAnnouncer` entra en el sistema de diseño con su token de tamaño y vive en la pantalla; `MakiComponentsTest` comprueba que el nodo está en el árbol con límites no vacíos; la certificación con TalkBack cubre los dos «Dictar» y la opción activa y desactivada. Descartado que «Terminar» herede la identidad del nodo de «Dictar» o mover el foco de TalkBack al estado: son dos componentes, y Compose no tiene una forma pública de mover ese foco. Queda en §8 el riesgo de la región viva bajo la hoja modal, con su mitigación |
| H-54 (L3-06) Con la definitiva recordada, tras elegir «Preguntar siempre» en la ficha la app enseña «Abrir ajustes» en bucle mientras vive el proceso | Mayor | Resuelto: cuando «Abrir ajustes» abre la ficha, `MicrophonePermissionUseCase.settingsOpened()` olvida la definitiva conocida, no la negativa; el siguiente toque sigue RF-002 y la regla vuelve a clasificar la respuesta. A-10 y RF-016 lo dicen, con un escenario nuevo; casos en `DictationControllerTest` y `TranslatorVoicePermissionTest`, y certificación en el moto g84 (D-05, D-06, §4, §12). Descartado pedir sin la explicación, como proponía: RF-002 la pide siempre que no haya una definitiva conocida |
| H-55 (L3-07) Falta el interruptor de privacidad del micrófono de Android 12: su diálogo solo pausa la app y el servicio graba silencio | Mayor | Resuelto con la propuesta: el caso entra en §6 y en A-16 (se acepta lo que informe el servicio, el borrador no cambia y, tras desbloquear, el usuario vuelve a tocar «Dictar»); la exploración mide qué entrega y si avisa de listo; si no avisa, el no fatal del plazo de listo se acepta por escrito en §8; se certifica en el moto g84 (D-03, D-12, §4, §9, §12) |
| H-56 (L3-08) Las pruebas del permiso dependen de la explicación real y del historial del paquete en el teléfono | Mayor | Duplicado de H-25, resuelto allí con la costura `LocalMicrophoneRationale` |
| H-57 (L3-09) `millisBetweenNodes` no ve la ventana de la hoja; medir esperando al reposo infla la medida; el percentil 95 de 20 medidas en depuración es inestable | Mayor | Resuelto: `millisBetweenNodes` sondea también las raíces de las demás ventanas (`WindowInspector.getGlobalWindowViews()`, desde la API 29) sin esperar al reposo; se descarta un dictado de calentamiento y se compara la mediana de cinco medidas, como la 003. RNF-002 pasa a decir «en la mediana» (§3, §4, §8, §9, §12). Descartado el percentil 95 con un margen |
| H-58 (L3-10) `cmd uimode night` contradice 005 D-20 y dejaría cambiado el moto g84 | Mayor | Duplicado de H-27, resuelto allí; la fila de riesgo de §8 se corrige |
| H-59 (L3-11) Varios pasos de la certificación podrían no poder hacerse: «No volver a preguntar» sin servicio en `maki_x86_64_api26`, el AVD sin servicio sin nombre, desactivar Google puede no quitar el servicio, y faltan la llamada en aviso, el teclado que vuelve y la escucha que empieza sola | Mayor | Resuelto con la propuesta: al cerrar [B1] se listan los servicios de cada dispositivo y se anotan en §9; el dispositivo sin servicio es el que dé la lista vacía o, si no hay, la evidencia es el puerto falso; `VoicePermissionManualTest`, fuera de la suite, con el puerto falso disponible y el registro real, para Android 8 a 10; «desactivar Google» pasa a exploración, anotando qué servicio toma el relevo; la certificación gana la llamada en aviso emergente, el teclado al devolver el foco a la hoja y la escucha que empieza sola (D-18, §3, §8, §9) |
| H-60 (L3-12) La misma prueba de cambiar de sección, y el `LifecycleEventEffect` que puede desecharse antes del `ON_STOP` al salir de la sección | Menor | Duplicado de H-36 en la prueba, resuelto allí. Se aplica su complemento: la Route manda también `ScreenStopped` en el `onDispose` de un `DisposableEffect`, sin dejar el `ON_STOP` del segundo plano, y D-12 lo precisa (§3, §5) |
| H-61 (L3-13) La memoria de la denegación se pierde con más frecuencia de la que dice el plan | Menor | Duplicado de H-26, resuelto allí con `MicrophoneDenialMemory` |
| H-62 (L3-14) Si el proceso muere con el diálogo del sistema abierto, la respuesta llega a un controlador sin dictado pendiente y no se dice qué hace con `Granted` | Menor | Resuelto con la segunda opción, por delegación de David y con su aprobación del 2026-10-24: la respuesta se clasifica y se recuerda, una negativa avisa como siempre, y `Granted` no empieza nada; el usuario vuelve a tocar «Dictar». Caso en `DictationControllerTest`; A-10 y §6 lo dicen (D-05, §4, §5, §8, §12). Descartado empezar con el `fieldText` y el `maxChars` actuales: un micrófono que se abre sin un toque en una pantalla reconstruida |
| H-63 (L3-15) El plan B no cubre que `showKeyboardOnFocus = false` impida el teclado del lápiz; `fieldFocusRequest` se repite; las aserciones negativas pasan sin esperar | Menor | Resuelto con la propuesta, junto con H-29 y H-40: `showKeyboardOnFocus` solo es falso mientras se atiende un resultado, y los casos del lápiz de `TranslatorKeyboardTest` son puerta de [B3] en los tres dispositivos; el foco sin teclado se consume (`FieldFocusHandled`); las aserciones negativas del teclado esperan un tiempo fijo después de un control positivo en el mismo dispositivo (D-10, §3, §8) |
| H-64 (L3-16) A-17 atribuye a `audit_security.py` la revisión de los permisos, que solo mira los componentes exportados; falta `uses-feature` | Menor | Resuelto: el `uses-feature`, junto con H-42; A-17 y RNF-001 dicen lo que es, una revisión con `grep` del manifiesto fusionado frente a la lista de `docs/firebase.md` (§4, §12). Descartada la comprobación automática: necesitaría el manifiesto fusionado de un build y es una revisión de una vez por publicación |
| H-65 (L3-17) `KoinGraphTest` no extiende a los puertos nuevos la comprobación de 005 D-20, y la 005 descartó sustituir `SignAvatarGateway` en `launchApp` | Menor | Resuelto con la propuesta: la comprobación gana `SpeechRecognitionGateway`, `AppConfigRepository`, `AnalyticsTracker` y `MicrophoneDenialMemory`; el motor se sustituye con el patrón de `CatalogEngineStatesTest`, con su monitor, volviendo a cargar `engineAvailabilityModule` en `@After`, no con `launchApp` (D-18, §2, §3, §9) |
| H-66 (L1-01) `MicrophoneDenialMemory` solo es nueva con `launchApp`: las clases con `SpeechGatewayRule` comparten la del proceso, `FontScaleTest` no llega al diálogo de la denegación definitiva sin el registro y la explicación falsos, y deja la definitiva conocida a `TranslatorKeyboardTest`, que pasa o falla según el orden | Mayor | Resuelto con la propuesta y con el precedente de 005 H-78: `SpeechGatewayRule` pone también una `MicrophoneDenialMemory` nueva en cada prueba y vuelve a declarar la original al terminar; los dos diálogos al 200 % pasan de `FontScaleTest` a `TranslatorVoicePermissionTest`, que lanza con `launchApp`, el registro y la explicación falsos y el `font_scale` real de `SettingsTestSupport`; `TranslatorKeyboardTest` comprueba en `@Before` que su memoria está vacía (D-18, §3, §4, §9). Descartado componer los diálogos en `FontScaleTest` con su `setContent` y la memoria marcada a mano: `remember` es interna del dominio |
| H-67 (L1-02) 005 D-20 fija `launchApp` con una lista cerrada de tres puertos; la 006 da por hecho que restaura cuatro más, y sin eso el fake de voz, la bandera y la analítica falsa se quedan en el grafo para las clases siguientes | Mayor | Resuelto con la propuesta: la fila de `SettingsTestSupport.kt` [B4] dice que `launchApp` guarda y vuelve a declarar cualquier tipo que sustituya; se anota como revisión de 005 D-20 en la cabecera, y en su plan en la T02 (H-86); `SettingsTestSupportTest` («trasRestaurarElGrafoVuelveALasInstanciasOriginales») lo comprueba también con `AnalyticsTracker`, `SpeechRecognitionGateway`, `AppConfigRepository` y `MicrophoneDenialMemory` (D-18, §3, §9) |
| H-68 (L1-03) La hoja es una ventana propia, que no recibe `LocalDensity`: con `showAtFontScale`, el estado, «Terminar» y «Cancelar» se maquetarían al 100 % y la prueba de RNF-003 no podría fallar | Mayor | Resuelto con la propuesta: la hoja durante la escucha se prueba con el `font_scale` real a 1,3 y a 2,0 en `TranslatorVoiceTest`, puesto antes de `launchApp` (o con `recreate()`, como `al200LaVelocidad125YLosFlotantesNoDesbordanNiSeSuperponen`), y antes de medir comprueba que el `layoutInput.density.fontScale` del estado es la escala pedida; también en `maki_x86_64_55in` (D-18, §3, §4, §9) |
| H-69 (L1-04) Con `Arrangement.SpaceBetween` y sin voz, «Traducir» saltaría al principio de la fila | Menor | Resuelto con la propuesta: `Arrangement.End` y, con la voz ofrecida, «Dictar» seguido de `Spacer(Modifier.weight(1f))`; `TranslateScreenTest` gana «sinVozTraducirSigueAlFinalDeLaFila», que compara límites (D-07, §3, §5, §9) |
| H-70 (L1-05) D-11 dice que no se muestra ningún aviso mientras se dicta, pero nada lo hace: un aviso de la frase que suena se leería con el micrófono abierto | Menor | Resuelto con la propuesta de retenerlos, por delegación de David y con su aprobación del 2026-10-24: mientras `isDictating`, `notify` retiene el último aviso del traductor y la recogida de `state` lo emite al volver a `Idle`; `TranslateViewModelVoiceTest` gana «un aviso del motor durante la escucha no se muestra hasta terminar»; A-25 y RNF-003 lo dicen (D-04, D-11, §4, §5). Descartado no emitirlos: el usuario no sabría que la frase que sonaba falló |
| H-71 (L1-06) `readOnly` no impide el foco, y el estado y el resultado llegan por dos recogidas: el campo enfocado puede pasar a editable con el teclado permitido | Menor | Resuelto con la primera propuesta y lo que añade H-95: mientras se dicta, el campo no puede tener el foco (`focusProperties { canFocus = false }`); `Quiet` solo se atiende sin dictado; `FieldFocusHandled` se manda también si el campo ya tenía el foco; `TranslatorKeyboardTest` gana «tocarElCampoDuranteLaEscuchaYTerminarNoAbreElTeclado», en la puerta de [B4] y en `maki_x86_64_api26` (D-10, §4, §5, §8, §9). Descartado aplicar `Idle` y `Open(Quiet)` en una sola actualización: el estado de la voz llega por otra recogida, y con el campo sin foco el orden deja de importar |
| H-72 (L1-07) Durante la escucha el campo muestra el borrador y el parcial, pero el contador cuenta solo el borrador | Menor | Resuelto: `charCount` cuenta `fieldDisplay`, así que el contador dice lo que se ve; `TranslateScreenTest` lo comprueba con un parcial (D-10, §4, §5). Descartado ocultarlo: va dentro del campo, que ya se oculta a la accesibilidad mientras se dicta |
| H-73 (L1-08) No se dice si el canal de «Terminar» es de cada dictado: uno tardío terminaría el siguiente | Menor | Resuelto con la propuesta: el controlador crea un canal por dictado y lo cierra al terminar, y `DictateUseCase` descarta las peticiones anteriores a `Listening`; casos «un Terminar tardío no termina el dictado siguiente» (`DictationControllerTest`) y «una petición de terminar antes de Escuchando se descarta» (`DictateUseCaseTest`) (D-04, §3, §4, §5, §8) |
| H-74 (L1-09) Si la sobrecarga de `String` delega en la nueva, tiene que conservar la selección y la composición de la búsqueda del catálogo, y ninguna prueba lo mira | Menor | Resuelto con la primera opción: la sobrecarga de `String` no cambia, sigue llamando a la de Material y comparte con la nueva solo el estilo. La puerta de [B3] son los casos de `MakiComponentsTest`, y los del lápiz de `TranslatorKeyboardTest` pasan a la de [B4], cuando `TranslateInput` cambia de sobrecarga (D-10, §3, §5, §8) |
| H-75 (L1-10) 002 RNF-002 es un requisito de la spec de la 002, y `PhraseStrip(announce = !isDictating)` deja de cumplirlo mientras se dicta, aunque el plan dice que solo cambian dos textos de la 005 | Menor | Resuelto con la primera propuesta: §12.10 gana la enmienda de 002 RNF-002 («salvo mientras se dicta, spec 006, RNF-003»), que viaja con el código (P10); la cabecera, el árbol de §3 y §10 lo dicen |
| H-76 (L1-11) «Abrir ajustes» abre otra app y 005 RNF-001 pide que lo diga, pero `MakiConfirmDialog` no tiene `onClickLabel`; además se confunde con la sección Ajustes | Menor | Resuelto con la primera opción: `MakiConfirmDialog` gana `confirmClickLabel`, opcional y nulo por defecto (revisa 004 D-10, como la 005 con `MakiNavigationRow`), y «Abrir ajustes» se anuncia con «abrir los ajustes del teléfono»; `MakiComponentsTest` y `TranslatorVoicePermissionTest` («abrirAjustesSeAnunciaComoAbrirLosAjustesDelTelefono») lo comprueban, y la certificación con TalkBack lo oye (D-06, D-11, §3, §4, §5, §9). Descartado confiar en el texto del diálogo: TalkBack lee el botón solo al llegar a él |
| H-77 (L1-12) Ninguna prueba ni paso de la certificación mira la tarjeta «Voz» con letra grande ni lo que TalkBack anuncia de ella | Menor | Resuelto con la propuesta: el caso de Ajustes de `FontScaleTest` corre con `SpeechGatewayRule` y el servicio disponible y comprueba la tarjeta entera al 130 % y al 200 %; `SettingsTest` gana «elInterruptorDeLaVozSeAnunciaConSuNombreSuTextoDeApoyoYSuEstado»; la certificación con TalkBack lee su nombre, su texto de apoyo y su estado (§3, §4, §9) |
| H-78 (L1-13) Ninguna prueba compara los textos exactos de RF-002, RF-016 y RF-012, y no hay caso para el texto sin señas con la traducción automática (A-09) | Menor | Resuelto con la propuesta: «sinPermisoDictarMuestraLaExplicacionConContinuarYAhoraNo», «unaSegundaDenegacionAbreElDialogoDeAjustesYElSiguienteToqueLoRepite» y «laTarjetaVozVaEntreAvatarYPrivacidadConLaOpcionActivada» comparan el texto entero; `TranslateViewModelVoiceTest` gana «con la opción activa y sin señas avisa No hay señas y la hoja queda abierta con el texto» (§4) |
| H-79 (L1-14) P8 limita la analítica a longitudes, identificadores de seña, categorías y ajustes, y `voice_input_finished` envía `duration_range` y `result` sin que §10 lo explique | Menor | Resuelto con la primera propuesta: D-14 y la fila P8 de §10 explican que `duration_range` es una longitud en el tiempo, en tramos, y `result` una categoría cerrada sin contenido, como `source`, `origin` y `environment`. Descartado proponer ahora una enmienda de la lista: los precedentes ya la leen así, y David puede pedirla al revisar el parche 1.1.2 |
| H-80 (L1-15) Varias referencias siguen apuntando a «la spec propuesta en §12», que ya solo remite a `spec.md` | Menor | Resuelto: §4, D-05 y D-17 citan `spec.md` (A-10, §6, RF-016, RF-022) y la constitución, y §10 también |
| H-81 (L2-01) El apartado 3 de la política de la 005 dice que lo que se dicta «no se guarda en ningún servidor», falso con el dictado real, y contradiría al 4; la respuesta del formulario de Play sobre el audio no se contrasta con su fuente | Mayor | Resuelto con la propuesta, por delegación de David y con su aprobación del 2026-10-24: A-21 enmienda A-07 y RNF-004; D-16 reescribe también el apartado 3 («Lo que escribes o fotografías…; lo que dictas lo reconoce el servicio de voz del teléfono…»), y el 4 dice que el proveedor puede guardar el audio según la cuenta; `LegalDocumentTest` comprueba las frases nuevas; la respuesta del formulario sobre el audio se contrasta con la definición de «recogida» de la ayuda de Play y la fuente se cita en el commit (D-16, §3, §4, §10). Descartado dejar el apartado 3 porque dice «hacia Maki Simi»: su «ningún servidor» no está acotado |
| H-82 (L2-02) `MicrophonePermissionUseCase` no tiene `invoke`, el permiso se reparte en cinco tipos, el controlador debe acordarse de `settingsOpened()` y el módulo recibe su primer single con estado sin decirlo | Menor | Resuelto con la propuesta: `CheckMicrophoneUseCase` y `AnswerMicrophonePermissionUseCase`, con `invoke`; la regla de D-05 es una función privada de este último, y sus casos pasan a su prueba; `OpenAppSettingsUseCase` recibe la memoria y olvida la definitiva al abrirse la ficha, así que `settingsOpened()` sale del controlador; `DictationUseCases` pasa a seis campos; el KDoc de `translateDomainModule` y `docs/arquitectura.md` nombran la memoria que dura lo que el proceso (§1, §3, §4, §5, D-05, D-06, §9, §10) |
| H-83 (L2-03) `voiceOffered = false` confunde «aún no se sabe» con «no se ofrece»: Ajustes compone cuatro tarjetas y mete después «Voz»; en el traductor, «Dictar» aparece tarde | Menor | Resuelto con la propuesta en Ajustes: `Loading` dura hasta la primera lectura y la primera comprobación de la voz, y `Loaded.voiceAutoTranslate` es `Boolean?`, nulo sin voz; sale `voiceOffered`; `SettingsViewModelTest` gana el caso (D-15, §3, §4, §5). En el traductor se acepta por escrito la aparición tardía: la columna crece hacia arriba y el lápiz no se mueve, y las pruebas de la ventana esperan al nodo `DICTATE` (D-07). Descartados `offered: Boolean?` en el traductor, que pintaría lo mismo en los dos casos, y un `VoiceOptionUi` sellado, un tipo más para lo que dice un nulo |
| H-84 (L2-04) La certificación de RF-026 en pantalla dividida pondría la app en una disposición apaisada, que la constitución, §2, no admite | Menor | Resuelto con la propuesta: el servicio se quita desde el ordenador (`pm disable-user --user 0 <paquete>`, o `settings put secure voice_recognition_service`) sin sacar la app del primer plano, y se restaura después; igual para RF-001 con la app en segundo plano; «pantalla dividida» sale de §9 (§4, §9) |
| H-85 (L2-05) Si David rechaza el parche 1.1.2, el código de [B1] incumpliría P8 y habría que deshacerlo | Menor | Resuelto con la propuesta: «Depende de» pone primero su confirmación explícita del parche y de la redacción de la política antes de [B1]; si la rechaza, la 006 vuelve a la puerta 1 (cabecera, D-17, §10) |
| H-86 (L2-06) Escribir ya «Revisada por la 006» en los planes de la 004 y la 005, por implementar y uno de ellos en aprobación, mezcla piezas de la 006 en sus tareas | Menor | Resuelto con la propuesta: las anotaciones pasan a la T01 de la 006 (`docs(specs)`), con la 004 y la 005 certificadas; hasta entonces, la lista de la cabecera es la constancia (cabecera, §3, D-15, §8, §10) |
| H-87 (L2-07) A-07 dice que se enmienda 005 RF-003, y §12.10, que cambia 005 A-15 | Menor | Resuelto con la propuesta: A-22 corrige A-07 («005 A-15, que RF-003 cita sin repetirla»), y D-16 lo dice igual |
| H-88 (L2-08) `MakiSizes.announcer` es un token público para un valor que solo usa `MakiAnnouncer` | Menor | Resuelto con la propuesta: una constante privada en `MakiAnnouncer.kt`; `MakiSizes` no cambia y `MakiTokensTest` solo gana `MakiMotion.pulse`, que se queda (§2, §3, §5, D-11, §10) |
| H-89 (L2-09) `ExplorationActivity` como `ComponentActivity` necesita `androidx.activity`, que las dependencias instrumentadas de `:core:database` no traen | Menor | Resuelto con la primera opción: `android.app.Activity`, con el `EditText` y el botón creados en código (§3, D-18) |
| H-90 (L3-01) El error 9 llega también cuando el permiso que falta es el del servicio: «Sin micrófono…» en bucle con la ficha de Maki Simi concedida, y la exploración lo atribuiría a otra causa | Mayor | Resuelto con la propuesta, por delegación de David y con su aprobación del 2026-10-24, antes de [B2]: con `PermissionMissing` y `CheckMicrophoneUseCase` en `Listen`, el aviso es `ServiceMicrophoneDenied` («El servicio de voz del teléfono no tiene permiso para usar el micrófono»), sin recordarlo como una negativa y con `error_permission`; A-23 y A-13 lo dicen; `DictationControllerTest` gana el caso; el guion de D-03 gana el paso del micrófono quitado al servicio, y la certificación lo repite en el moto g84 (D-03, D-05, §4, §5, §8, §9). Descartados el aviso genérico, cuyo «Inténtalo de nuevo» no sirve, y clasificarlo en el adaptador |
| H-91 (L3-02) Con TalkBack, el campo no se lee durante la escucha y para pulsar «Terminar» hay que enfocarlo: TalkBack lo lee con el micrófono abierto, entra en el resultado y la traducción automática lo signa sin revisión | Mayor | Resuelto con la opción (b), por delegación de David y con su aprobación del 2026-10-24: con TalkBack activo, el resultado no se traduce solo y queda en el campo para oírlo y corregirlo; A-24 lo decide, y RF-006 (con un escenario nuevo), RF-017 y A-15 lo dicen; `DictationControllerTest` gana el caso; la exploración (el botón de `ExplorationActivity`) y la certificación enfocan y pulsan «Terminar» y anotan si su nombre entra en el resultado (D-03, D-11, §4, §8, §9). Descartada la opción (a): «Terminar» está deshabilitado en «Preparando…», y que TalkBack siga al foco de entrada de un botón de Compose no está garantizado |
| H-92 (L3-03) Nada mide la espera de 700 ms; el cambio del estado enfocado se vuelve a leer con el micrófono abierto; «Dictado terminado» puede perderse si TalkBack calla mientras detecta una grabación | Mayor | Resuelto con la propuesta, por delegación de David y con su aprobación del 2026-10-24: el estado se lee «Dictado en curso» en las dos fases, con el texto visible distinto; antes de cerrar [B4], una comprobación con TalkBack a la velocidad por defecto y en las dos entradas mira si TalkBack sigue hablando al abrirse el micrófono, si lee el cambio del estado y si el anuncio se oye: si habla, la espera pasa a la duración medida con un margen; si el anuncio se pierde por la grabación, se pone 500 ms después de `Ended`. A-25 lo decide, y A-11, A-15 y RNF-003 lo dicen (D-11, §3, §4, §5, §8, §9). Descartado contar la espera desde el fin de la animación de la hoja: no cubre la otra entrada |
| H-93 (L3-04) `pm revoke` no borra las marcas `USER_SET` y `USER_FIXED`: las secuencias del permiso no se repiten desde el estado inicial, y D-05 afirma que `connectedAndroidTest` las conserva | Mayor | Resuelto con la propuesta: §9 y `AGENTS.md` dicen cómo se vuelve al estado inicial (API 30 o más: `pm revoke` y `pm clear-permission-flags … user-set user-fixed`; `maki_x86_64_api26`: desinstalar e instalar), comprobado con `dumpsys package` antes de cada secuencia, y §9 ordena las secuencias; D-05 deja de afirmar que se conservan las marcas, y la primera tarea de [B4] comprueba si `connectedAndroidTest` desinstala la app (D-05, D-18, §3, §8, §9) |
| H-94 (L3-05) `FontScaleTest` no puede llegar al diálogo de la denegación definitiva, y las clases con la regla comparten la memoria del proceso | Mayor | Duplicado de H-66, resuelto allí con su segunda propuesta (el caso pasa a `TranslatorVoicePermissionTest`, con `launchApp` y el `font_scale` real) y con la memoria vacía comprobada en `TranslatorKeyboardTest` |
| H-95 (L3-06) El campo tocado durante la escucha queda enfocado: `FieldFocusHandled` no llega y el teclado puede abrirse entre dos fotogramas | Menor | Duplicado de H-71, resuelto allí; se aplica también su tercera propuesta: `FieldFocusHandled` se manda si el campo ya tenía el foco |
| H-96 (L3-07) Un doble toque en «Continuar» lanza dos peticiones; la segunda vuelve en el acto vacía y se clasifica como negativa | Menor | Resuelto con las dos primeras propuestas: `confirmRationale` solo actúa con la explicación abierta, con «dos Continuar seguidos piden el permiso una sola vez» en `DictationControllerTest`, y la Route guarda con `rememberSaveable` que hay una petición en curso e ignora otro efecto (D-05, §3, §4, §5, §6, §8, §9). Descartado `RequestMultiplePermissions`: con la guardia no hay dos peticiones a la vez |
| H-97 (L3-08) `millisBetweenNodes` mide entre dos nodos, y ni el toque ni el parcial lo son | Menor | Resuelto con la primera propuesta: `millisUntilNode(start, until)` toma el inicio como una marca en el hilo principal, en el mismo `Runnable` que despacha el toque a la vista raíz de la ventana de la hoja o que llama a `fake.emit`, y sondea el final en las raíces de todas las ventanas (§3, §4, §9). Descartado medir los parciales desde el campo con el parcial anterior: incluiría el tiempo de la prueba entre dos `emit` |
| H-98 (L3-09) Al guion le faltan la cola inestable de los parciales, el sin coincidencia en falso tras listo, el final tardío con red lenta y el servicio desactivado sin reasignar | Menor | Resuelto con la propuesta: el guion de D-03 gana los pasos 13 a 15, con solo los nombres de las claves del `Bundle` y las longitudes en el 13, y la misma regla: si contradicen A-11 a A-13 o RF-025, cambian antes de [B2] con su caso en `DictateUseCaseTest` (D-03, §4, §8) |
| H-99 (L3-10) `ExplorationActivity` no compila con las dependencias dichas, y el fake no puede leer el permiso real en cada toque | Menor | (1) Duplicado de H-89, resuelto allí. (2) Resuelto con la segunda opción: `VoiceTestSupport` gana `RealPermissionSpeechGateway`, que delega en el fake con `by` y lee el permiso con `checkSelfPermission`, solo para `VoicePermissionManualTest` (§3, §5, D-18). Descartado cambiar `permissionGranted` a una función en el fake de todas las pruebas |
| H-100 (L3-11) El tercer escenario de RF-022 no tiene evidencia y quizá no ocurra así: con el proceso muerto, el sistema puede descartar la respuesta | Menor | Resuelto con la propuesta: la certificación lo intenta una vez con `adb shell run-as com.makisimi.app.dev kill <pid>` y el diálogo abierto, y anota si la respuesta llega y si la escucha empieza; si no llega, A-10 y §6 pasan a «la respuesta se pierde», por delegación de David y con su aprobación del 2026-10-24; si no se puede provocar, se escribe que solo lo prueba la JVM (D-05, §4, §8, §9). El escenario de RF-022 se cumple en los dos casos |

**Resultado:** APROBADA (segunda ronda, sin bloqueantes; sus 35 hallazgos, de H-66 a H-100, resueltos en la versión 3; la primera ronda la rechazó con dos bloqueantes, H-20, resuelto en la versión 2, y H-37, cerrado al aplicar §12 y el parche)
**Fecha:** 2026-10-22 (aprobada por delegación de David, con su aprobación del 2026-10-24)

| Comprobación | Resultado | Observaciones |
|--------------|-----------|---------------|
| Cada requisito de spec.md tiene diseño y prueba | Sí | RF-001 a RF-026 y RNF-001 a RNF-004 tienen componente y prueba nombrada en §4, igual que los casos límite de §6, con A-21 a A-25. La segunda ronda vio pruebas que no podían fallar o que dependían del orden de las clases (H-66, H-67, H-68), textos que ninguna prueba comparaba (H-78), medidas sin un inicio definido (H-97) y casos sin evidencia (H-77, H-100); están en la versión 3. `validate.py --feature 006` sin errores con el plan aprobado |
| Nada del plan excede el alcance de spec.md | Sí | Lo nuevo de la versión 3 son reglas que `spec.md` recoge ahora (A-21 a A-25: el apartado 3 de la política, el servicio sin permiso, TalkBack sin traducción automática, los avisos que esperan y el estado que se lee igual), pruebas, pasos de la exploración y de la certificación, y la etiqueta opcional de `MakiConfirmDialog`, que pide 005 RNF-001; ninguna función nueva. El plan quita piezas: `MicrophonePermissionPolicy`, `MicrophonePermissionUseCase`, `MakiSizes.announcer`, `voiceOffered` y la delegación de la sobrecarga de `String` |
| Ningún principio de la constitución se incumple | Sí | P8: el parche 1.1.2 está en la constitución y su confirmación explícita es condición para empezar [B1] (H-85); la política deja de prometer que lo dictado no se guarda en ningún servidor (H-81); `duration_range` y `result` encajan en la lista de la analítica (H-79). P4: Ajustes no tiene un estado parcial con la voz por saber (H-83), y los casos de uso del permiso tienen `invoke`, como pide `AGENTS.md` (H-82). §2: la certificación no pone la app en pantalla dividida (H-84). §10, principio a principio |
| El stack usado está autorizado | Sí | Sin dependencias nuevas: `ExplorationActivity` es una `android.app.Activity` (H-89); `pm clear-permission-flags`, `pm disable-user` y `run-as` son comandos del sistema para la certificación. Sin mocks, UiAutomator ni `GrantPermissionRule` |
| Se reutiliza lo existente; no hay abstracciones duplicadas | Sí | El permiso son tres casos de uso con `invoke` sobre la misma memoria (H-82); `launchApp` de la 005 restaura cualquier tipo (H-67); el ajuste del `font_scale` real de la 005 sirve a la hoja y a los diálogos (H-68); `CheckMicrophoneUseCase` decide también de quién es el error 9 (H-90); sin un token para un valor privado (H-88) |
| Cada caso límite y cada RNF tiene respuesta | Sí | Cada riesgo de §8 tiene mitigación y prueba o comprobación. Quedan medidas que fijan un valor antes de cerrar un bloque, cada una con su regla escrita: la exploración de [B1] (D-03, con los pasos nuevos de H-90, H-91 y H-98), la espera de TalkBack y el anuncio final antes de cerrar [B4] (H-92), `showKeyboardOnFocus` (plan B de §8) y la muerte del proceso con el diálogo abierto (H-100) |

## 12. Cambios propuestos a la spec

### 12.1 a 12.9 Aplicados a la spec y a la constitución

Se aplicaron el 2026-10-22, por la delegación de David y con su aprobación del 2026-10-24: §12.1 a §12.8 están en `spec.md`, que pasa a `> **Estado:** Aprobado`, y el parche de §12.9, en `docs/constitution.md` (versión 1.1.2). Desde entonces la verdad es `spec.md`, y las referencias de este plan a esos apartados se leen allí: §12.1, la cabecera; §12.2, §1; §12.3, §4 (RF-001 a RF-026); §12.4, §5 (RNF-001 a RNF-004); §12.5, §6; §12.6, §7; §12.7, la historia de cada requisito; §12.8, §8 (A-04 a A-19); y §12.9, P8 y el registro de enmiendas de la constitución.

La revisión de la puerta 1 sobre los textos aplicados hizo dos ajustes, también por delegación de David y con su aprobación del 2026-10-24: RF-022 recoge, con un escenario nuevo y A-20, la excepción que ya decían A-10 y §6 (si el sistema cierra la app con el diálogo del permiso abierto, concederlo no empieza la escucha; H-62), y el escenario de RF-018 se parte en dos, porque tenía dos «Cuando». Ninguno cambia el diseño: las pruebas de RF-018 y de H-62 ya están en §4.

Tras la segunda ronda de la puerta 2, por la misma delegación y con su aprobación del 2026-10-24, entraron en `spec.md` A-21 a A-25 con los textos que cambian: A-07 y RNF-004 (el apartado 3 de la política y lo que el proveedor puede guardar, A-21, H-81; la referencia a 005 A-15, A-22, H-87); A-13 (el servicio sin permiso de micrófono, A-23, H-90); RF-006, con un escenario nuevo, RF-017 y A-15 (con TalkBack el resultado no se traduce solo, A-24, H-91); A-11, A-15 y RNF-003 (los avisos esperan, el estado se lee igual en las dos fases y la espera de TalkBack se mide, A-25, H-70, H-92); la línea «Aprobada» de la cabecera; y dos casos límite de §6.

Quedan aquí §12.10, que viaja con el código (P10), y §12.11, el registro de los hallazgos que la spec cita.

### 12.10 Enmiendas a las specs de la 005 y la 002 (en el commit del código, P10)

- **005 RF-019, Requisito:** «El sistema DEBE mostrar en Ajustes el título «Ajustes» y, en este orden: la tarjeta «Apariencia» con el tema (Claro, Oscuro y Sistema); la tarjeta «Avatar» de RF-009; la tarjeta «Voz» de la spec 006, cuando la entrada por voz está disponible; la tarjeta «Privacidad» de RF-002 y RF-003; y la tarjeta «Acerca de», que muestra el logo, «Maki Simi <versión> (<código>)» y «Catálogo <versión> · señas pendientes de validar con hablantes de LSP» y abre la pantalla «Acerca de» (A-04).»
- **005 RF-019, primer escenario:**

```gherkin
Escenario: RF-019 — abrir Ajustes
  Dado la app 1.0.0 (1) con el catálogo guardado dbc15dc9 y la entrada por voz disponible
  Cuando el usuario toca Ajustes en la píldora
  Entonces ve «Ajustes» y, en este orden, «Apariencia», «Avatar», «Voz», «Privacidad» y la tarjeta «Acerca de» con «Maki Simi 1.0.0 (1)» y «Catálogo dbc15dc9 · señas pendientes de validar con hablantes de LSP»
```

- **005 A-15, Explicación:** «(traducciones, señas reproducidas, búsquedas y ajustes)» pasa a «(traducciones, señas reproducidas, búsquedas, dictados y ajustes)». 005 RF-003 la cita sin repetirla, así que su texto no cambia.
- **002 RNF-002:** «un lector de pantalla anuncia la palabra en curso (región viva sin texto visible)» pasa a «un lector de pantalla anuncia la palabra en curso (región viva sin texto visible), salvo mientras se dicta (spec 006, RNF-003)» (H-75).

La 007 no se toca: su A-03 la revisa su propia spec (A-18).

### 12.11 Hallazgos de la auditoría de la spec

Sus resoluciones están en `spec.md` desde el 2026-10-22 (§12.1 a §12.9). Se conserva como registro: es el único sitio del plan que describe H-01 a H-19, y las aclaraciones de la spec los citan.

| Hallazgo | Gravedad | Resolución en la spec |
|----------|----------|-----------------------|
| H-01: el campo solo existe en la hoja de escritura; RF-001 no se puede cumplir y 002 A-16 ya fija el botón sobre el lápiz | Bloqueante | A-04; RF-001 reescrito con cinco escenarios; RF-015 y RF-019 nuevos |
| H-02: RF-005 y RF-006 dependen de una opción de Ajustes que ningún requisito crea; 005 RF-019 fija cuatro tarjetas | Bloqueante | A-05; RF-012, RF-013 y RF-014 nuevos; enmienda de 005 RF-019 (§12.10) |
| H-03: el caso de la rotación y «la pantalla se recrea» no existen en una app solo vertical que no se recrea; faltan las interrupciones reales | Bloqueante | A-16; RF-009 reescrito con tres escenarios; se quita el caso de la rotación; casos de la muerte del proceso y del modo oscuro |
| H-04: con el servicio del sistema el audio puede salir del teléfono, contra la letra de P8, y la explicación promete lo que la app no puede garantizar | Bloqueante | A-06; parche 1.1.2 de la constitución (§12.9); RF-002 con el texto nuevo; RNF-001 reescrito; §7 |
| H-05: la política de la 005 no cuenta el evento de dictado, la opción ni el micrófono | Mayor | A-07; RNF-004 nuevo; enmienda de 005 A-15 |
| H-06: los tramos se solapan, no se dice qué se mide ni dónde se registra el tipo de error; faltan el nombre del evento y sus parámetros | Mayor | A-14; RF-011 reescrito con su esquema de escenario y el de «Cancelar» |
| H-07: no se dice si el dictado sustituye el borrador, qué pasa con el límite ni qué fuente lleva un dictado editado | Mayor | A-08; RF-004 y RF-005 reescritos; RF-023 nuevo; RF-006 con la fuente |
| H-08: RF-005 contradice 002 A-12 y no trata el motor sin listo, la espera ni el texto sin señas | Mayor | A-09; RF-005 queda en el campo; RF-017 y RF-018 nuevos |
| H-09: Android no informa de la denegación definitiva; faltan «Ahora no», la escucha tras conceder, «Solo esta vez» y la vuelta de los ajustes; un aviso que caduca no sirve para «Abrir ajustes» | Mayor | A-10; RF-002 y RF-003 reescritos; RF-016 y RF-022 nuevos, con escenarios por versión de Android |
| H-10: «Escuchando…» antes de que el servicio esté listo, sin parciales, RNF-002 sin método, los 30 s sin dueño, sin salida con ruido y un final vacío que tira lo ya visto | Mayor | A-11; RF-019, RF-020, RF-024 y RF-025 nuevos; RNF-002 reescrito |
| H-11: antes de Android 12 el servicio no informa del idioma; «español genérico» sin definir; RF-010 con tres obligaciones | Mayor | A-12; RF-010 reescrito; RF-021 nuevo |
| H-12: los errores de RF-008 no son los del servicio y su escenario no depende de la app | Mayor | A-13; RF-008 reescrito con su esquema de escenario; caso límite del micrófono en uso |
| H-13: con TalkBack, anunciar el estado lo transcribe el propio reconocedor; faltan nombres, letra grande y «Quitar animaciones» | Mayor | A-15; RNF-003 reescrito |
| H-14: la 007 piensa reutilizar una opción que solo habla de dictar y se oculta sin voz | Mayor | A-18; §7 |
| H-15: sin `<queries>` no hay servicio desde Android 11; no se dice cuándo se comprueba; el caso de la bandera no es exacto | Mayor | A-17; RF-001 con sus escenarios negativos y de vuelta a primer plano; RF-026 nuevo; caso de la bandera reescrito |
| H-16: faltan casos límite que cambian el diseño o las pruebas | Mayor | A-16; §6 reescrito |
| H-17: HU-01, HU-03 y HU-04 sin requisito No deseado; los errores cuelgan de una historia P3 | Mayor | A-19; historias de §12.7 |
| H-18: requisitos con varias obligaciones y escenarios solo positivos | Menor | A-19; requisitos partidos (§12.3) |
| H-19: «Fuera de alcance» incompleto | Menor | §12.6 |

De la primera ronda de la puerta 2 (§11), que cambiaron el texto propuesto respecto a la versión 1 del plan:

| Hallazgo | Gravedad | Resolución en la spec |
|----------|----------|-----------------------|
| H-20: la política se apoyaba en el registro de huellas que la versión 3 de la 005 quitó | Bloqueante | A-07 y RNF-004: la fecha nueva, en sus dos formas, y la página publicada con el bundle de tienda que la lleva (005 A-20) |
| H-24: dos cierres sin responder del diálogo del sistema daban una definitiva sin decirlo | Mayor | A-10 y el caso límite de §6: se trata como definitiva y se dice |
| H-32 (con H-52): recrear el reconocedor en el acto da «ocupado» o un error del cliente; el rechazo de idioma tardío no tenía regla | Menor | A-13: un reintento antes de estar listo; A-12: el rechazo tardío |
| H-34: el dictado recortaba un borrador que la 002 conserva | Menor | A-08 y el caso límite de §6: el techo de la 002 |
| H-41: el parche de P8 debilitaba la garantía del texto | Mayor | §12.9: una excepción acotada al audio del dictado |
| H-42 (con H-64): el micrófono obligatorio en Play; A-17 atribuía la revisión del manifiesto a `audit_security.py` | Menor | RNF-001, A-07 y A-17: la característica no obligatoria y la revisión con `grep` |
| H-44: el registro de lo inesperado que el reintento supera | Menor | A-14: qué se registra con el reintento |
| H-51: el orden del listo y del rechazo del idioma | Mayor | A-12: la vuelta a «Preparando…» y los 30 s de nuevo |
| H-53: TalkBack lee el cambio de foco con el micrófono ya abierto | Mayor | A-11, A-15 y RNF-003: la espera de 700 ms con TalkBack |
| H-54: tras «Preguntar siempre», «Abrir ajustes» en bucle mientras vive el proceso | Mayor | A-10 y RF-016, con un escenario nuevo, y un caso límite de §6 |
| H-55: el interruptor de privacidad del micrófono | Mayor | A-16 y un caso límite de §6 |
| H-57: el percentil 95 de RNF-002, inestable por diseño | Mayor | RNF-002: la mediana de cinco medidas tras una de calentamiento |
| H-62: la respuesta del permiso tras la muerte del proceso | Menor | A-10 y un caso límite de §6 |

De la segunda ronda de la puerta 2 (§11), que cambiaron `spec.md` como A-21 a A-25:

| Hallazgo | Gravedad | Resolución en la spec |
|----------|----------|-----------------------|
| H-81: el apartado 3 de la política prometía que lo dictado no se guarda en ningún servidor | Mayor | A-21; A-07 y RNF-004 |
| H-87: A-07 decía que se enmendaba 005 RF-003 | Menor | A-22; A-07 |
| H-90: el error 9 con el permiso de Maki Simi concedido es el del servicio | Mayor | A-23; A-13 y un caso límite de §6 |
| H-91: con TalkBack, lo que dice al pulsar «Terminar» entra en el resultado y se signa sin revisión | Mayor | A-24; RF-006, con un escenario nuevo, RF-017 y A-15 |
| H-70 y H-92: los avisos durante el dictado, el estado enfocado que se vuelve a leer y la espera de TalkBack sin medir | Menor y mayor | A-25; A-11, A-15, RNF-003 y un caso límite de §6 |

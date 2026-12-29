# Tareas 010: Primer arranque

> **Estado:** Aprobado
> **Aprobado:** 2026-10-24, por delegación de David Bernardo, con su aprobación del 2026-10-24.
> **Plan:** [plan.md](plan.md) · **Especificación:** [spec.md](spec.md)
> **Orden:** la hoja de ruta implementa la 007, la 008 y la 009 antes; la T01 lo comprueba y se para si la 007 no está (A-07). Las rutas `…/model/`, `…/datastore/`, `…/testing/`, `…/designsystem/`, `…/launch-domain/`, `…/launch/` (presentación), `…/settings/`, `…/app/` y `…/androidTest/` abrevian `core/model/src/main/kotlin/com/makisimi/core/model/`, `core/datastore/src/main/kotlin/com/makisimi/core/datastore/`, `core/testing/src/main/kotlin/com/makisimi/core/testing/`, `core/designsystem/src/main/kotlin/com/makisimi/core/designsystem/`, `feature/launch/domain/src/main/kotlin/com/makisimi/feature/launch/domain/`, `feature/launch/presentation/src/main/kotlin/com/makisimi/feature/launch/presentation/`, `feature/settings/presentation/src/main/kotlin/com/makisimi/feature/settings/presentation/`, `app/src/main/kotlin/com/makisimi/app/` y `app/src/androidTest/kotlin/com/makisimi/app/`; `-test` tras el módulo es su `src/test`. Cada tarea termina con `python tools/check_design_tokens.py` y `python tools/check_forbidden_imports.py` sin hallazgos, y cada fase con `./gradlew test lint detekt` en verde, commit y `git push origin develop` (P10).

## Fase 1: Puerta de entrada de la 010 y la preferencia

Al cerrar: la 007 está comprobada, los planes revisados llevan su nota, el puerto sabe si la introducción se completó, DataStore lo guarda y lo infiere para las instalaciones anteriores, y el fake lo imita. Nada cambia para el usuario.

- [x] **T01** Comprobar que la 007, la 008 y la 009 están implementadas y los nombres que la 010 toma de ellas
  - Requisitos: P10, A-07, D-02, D-10
  - Archivos: `specs/010-primer-arranque/evidencia.md` (nuevo: la base de la 010 y la salida de las comprobaciones), `specs/010-primer-arranque/evidencia/t01-nombres.txt` (nuevo: un nombre por línea), `specs/010-primer-arranque/plan.md` (si algo cambió)
  - Hecho cuando: `python .claude/skills/sdd-workflow/scripts/status.py` muestra la 007, la 008 y la 009 cerradas; `git grep -qw "imageInputEnabled" -- feature/translate && echo OK` imprime `OK` (el traductor ofrece la imagen); `while read -r n; do git grep --untracked -qwF -e "$n" -- app core feature || echo "FALTA $n"; done < specs/010-primer-arranque/evidencia/t01-nombres.txt` no imprime nada para los nombres de plan §2 (`holdsSplash`, `ResolveStartupUseCase`, `StartupGate`, `ApplyAnalyticsConsentUseCase`, `writeWithResult`, `PreferenceCodecs`, `navigateInSettings`, `onlyIfCurrent`, `AboutUiEffect`, `rememberDockVisible`, `strokeThin`, `SettingsTestSupport`, `PortOverrides`, `resetSettings`, `SpeechGatewayRule`, `GraphReplacements`, `MakiAnnouncer`, `MakiNavigationRow`, `isAvailable`, `voiceInputEnabled`); `git grep -n "booleanPreferencesKey\|stringPreferencesKey\|intPreferencesKey" -- core/datastore/src/main` lista las claves de DataStore y `evidencia.md` apunta cuáles escribe el usuario y cuáles la vía del motor, incluidas las que hayan añadido la 007, la 008 y la 009 (la lista `USER_WRITTEN_KEYS` de la T04 sale de ahí). Si algo falta o cambió, la tarea se para, se ajustan plan §2, §3 y §5, el ajuste pasa la puerta 2 por delegación de David, con su aprobación del 2026-10-24, y queda en la cabecera del plan antes de la T02. `validate.py --feature 010` sin errores; commit `docs(specs)`
  - Nota (2026-10-24): la 007, la 008 y la 009 están implementadas en la rama (todas sus tareas escritas) pero `status.py` las muestra en «implementar», no «cerradas», porque sus comprobaciones con Gradle y en el teléfono quedan para la máquina de David; por su decisión («implementa todo hasta la 010»), la 010 las da por implementadas. Lo demás, verificado aquí (`evidencia.md`): nombres, `imageInputEnabled`, claves de DataStore y `validate.py`. Pendiente de ejecutar «python .claude/skills/sdd-workflow/scripts/status.py» con las tres cerradas en la máquina de David.
  - Hecho (2026-10-24) con una salvedad: los nombres de plan §2 están todos (el bucle no imprime nada) y `imageInputEnabled` también; la 007, la 008 y la 009 tienen todo su código en git y en verde, pero `status.py` aún no las muestra cerradas porque les quedan sus comprobaciones en dispositivo, movidas a su última fase el mismo día.

- [x] **T02** Anotar «Revisada por la 010» en los planes de la 001, la 004, la 005 y la 012
  - Requisitos: P10, D-01, D-03, D-06
  - Archivos: `specs/001-cimientos-del-proyecto/plan.md`, `specs/004-avatar-y-apariencia/plan.md`, `specs/005-ajustes-y-acerca-de/plan.md`, `specs/012-identidad-visual/plan.md`
  - Hecho cuando: el plan de la 001 lleva la nota bajo la puerta de arranque (`ResolveStartupUseCase`, `StartupGate` y `LaunchUiState` ganan la introducción, 010 D-01); el de la 004, bajo D-06 (`holdsSplash` espera también con `Onboarding`); el de la 005, bajo D-02 y D-03 (`IntroductionRoute` en `SettingsGraph`), D-18 (la fila «Ver introducción», 010 D-06) y D-20 (`FirstRunRule`, 010 D-10); el de la 012, bajo D-09 (la píldora oculta en la introducción, 010 D-03). `grep -c "Revisada por la 010"` da 1, 1, 4 y 1; `git diff --stat HEAD -- . ':!specs/010-primer-arranque'` solo muestra esos cuatro `plan.md`; `validate.py` sin errores nuevos; commit `docs(specs)`
  - Nota (2026-10-24): verificado aquí: los cuatro planes llevan su nota (1, 1, 4 y 1), el diff fuera de la 010 solo los toca y `validate.py` no da errores.

- [x] **T03** Declarar el estado de la introducción en el puerto de preferencias y en su fake
  - Requisitos: RF-001, D-02, D-11, P1, P6
  - Archivos: `…/model/preferences/OnboardingStatus.kt` (nuevo), `…/model/preferences/UserPreferencesRepository.kt` (`onboarding`, `setOnboardingCompleted`), `…/testing/FakeUserPreferencesRepository.kt` (`onboardingState`, `initialOnboarding = Completed`), `…/testing-test/FakesTest.kt`
  - Hecho cuando: `./gradlew :core:testing:test --tests "*FakesTest*"` pasa con «el fake arranca con la introducción completada y la deja pendiente si se pide» y «con failWrites marcar la introducción devuelve el fallo y no cambia»; `setOnboardingCompleted()` del fake pasa por `writeWithResult` (cuenta en `writeCount` y respeta `holdWrites`); `./gradlew :core:datastore:compileDebugKotlin` falla solo por el método sin implementar, que resuelve la T04
  - Nota (2026-10-24): verificado aquí con el build auxiliar: `run.sh :core:testing:test :core:model:test` pasa con «el fake arranca con la introducción completada y la deja pendiente si se pide» y «con failWrites marcar la introducción devuelve el fallo y no cambia». Pendiente de ejecutar «./gradlew :core:testing:test --tests "*FakesTest*"» en la máquina de David.

- [x] **T04** Guardar `onboarding_completed` e inferir lo heredado de las claves que solo escribe el usuario
  - Requisitos: RF-001, D-02, P6, P8
  - Archivos: `…/datastore/PreferenceCodecs.kt` (`decodeOnboarding`), `…/datastore/DataStoreUserPreferencesRepository.kt` (`ONBOARDING_COMPLETED`, `USER_WRITTEN_KEYS`, `onboarding`, `setOnboardingCompleted`), `core/datastore/src/test/.../PreferenceCodecsTest.kt`, `core/datastore/src/test/.../DataStoreUserPreferencesRepositoryTest.kt`
  - Hecho cuando: `./gradlew :core:datastore:testDebugUnitTest` pasa con «sin la clave y sin preferencias del usuario la introducción está pendiente», «sin la clave y con el tema guardado la introducción es heredada», «sin la clave y solo con el brillo guardado sigue pendiente», «la clave guardada manda sobre las demás preferencias» y «una escritura fallida de la marca devuelve el fallo y no lanza» (con un `DataStore` que lanza `IOException`, `FakeAppLogger` recibe el error sin valores); `USER_WRITTEN_KEYS` es la lista apuntada en la T01 y el KDoc dice por qué el brillo, la vida en reposo y el modo no cuentan (004 D-03); el flujo lleva `distinctUntilChanged`
  - Nota (2026-10-24): código y pruebas escritos (`decodeOnboarding`, `ONBOARDING_COMPLETED`, `USER_WRITTEN_KEYS`, `onboarding` con `distinctUntilChanged`, `setOnboardingCompleted`, y las cinco pruebas más la de `PreferenceCodecsTest`); `:core:datastore` es Android y el build auxiliar no alcanza AndroidX. Pendiente de ejecutar «./gradlew :core:datastore:testDebugUnitTest» en la máquina de David.

- [x] **T05** Cerrar la fase con la suite en verde
  - Requisitos: RF-001, D-02, D-11
  - Archivos: las pruebas existentes que hayan roto el puerto (solo construcción de fakes, nunca aserciones)
  - Hecho cuando: `./gradlew test lint detekt` termina sin errores; `./gradlew :app:compileMockDevDebugKotlin :app:compileMockDevDebugAndroidTestKotlin` termina sin errores; `validate.py --feature 010` sin errores; la implementación se detiene con la evidencia de la fase hasta el visto bueno
  - Nota (2026-10-24): `run.sh test` (toda la suite JVM del build auxiliar) en verde, `audit_modules.py`, `check_design_tokens.py`, `check_forbidden_imports.py` y `validate.py --feature 010` sin errores. Pendiente de ejecutar «./gradlew test lint detekt» y «./gradlew :app:compileMockDevDebugKotlin :app:compileMockDevDebugAndroidTestKotlin» en la máquina de David.

## Fase 2: La puerta decide y el dominio de la introducción

Al cerrar: la puerta distingue actualización, introducción pendiente y lista, convierte lo heredado en completado una vez, el splash espera igual con la introducción, y los dos casos de uso de la pantalla están probados. La app sigue arrancando en el traductor porque nadie compone todavía la introducción.

- [x] **T06** Hacer que la puerta devuelva `Onboarding` y marque lo heredado una sola vez
  - Requisitos: RF-001, D-01, D-02
  - Archivos: `…/launch-domain/StartupGate.kt`, `…/launch-domain/ResolveStartupUseCase.kt`, `…/launch-domain/LaunchDomainModule.kt`, `feature/launch/domain/src/test/.../ResolveStartupUseCaseTest.kt`
  - Hecho cuando: `./gradlew :feature:launch:domain:test --tests "*ResolveStartupUseCaseTest*"` pasa con «con la introducción pendiente la puerta es Onboarding», «heredada da Ready y la marca completada una vez» (`writeCount` sube 1 y `onboardingState` queda `Completed`), «la actualización obligatoria gana a la introducción pendiente» y «completada da Ready sin escribir», además de las cuatro existentes
  - Nota (2026-10-24): verificado aquí con `run.sh :feature:launch:domain:test` (`ResolveStartupUseCaseTest`, 9 pruebas: las cuatro existentes y «con la introducción pendiente la puerta es Onboarding», «heredada da Ready y la marca completada una vez», «heredada con la escritura fallida da Ready igual», «la actualización obligatoria gana a la introducción pendiente» y «completada da Ready sin escribir»). Pendiente de ejecutar «./gradlew :feature:launch:domain:test --tests "*ResolveStartupUseCaseTest*"» en la máquina de David.

- [x] **T07** [P] Decidir qué vías de entrada nombra la página «cómo se usa»
  - Requisitos: RF-002, D-08, A-07, P9
  - Archivos: `…/launch-domain/IntroductionInputs.kt` (nuevo), `…/launch-domain/ResolveIntroductionInputsUseCase.kt` (nuevo), `feature/launch/domain/src/test/.../ResolveIntroductionInputsUseCaseTest.kt` (nueva)
  - Hecho cuando: `./gradlew :feature:launch:domain:test --tests "*ResolveIntroductionInputsUseCaseTest*"` pasa con «con las dos banderas y servicio de voz se ofrecen la voz y la imagen», «con la bandera de voz apagada o sin servicio no se ofrece la voz» (los dos casos) y «con la bandera de imagen apagada no se ofrece la imagen»; con la bandera de voz apagada no se pregunta al servicio (`FakeSpeechRecognitionGateway` no anota la consulta)
  - Nota (2026-10-24): verificado aquí con `run.sh :feature:launch:domain:test` (`ResolveIntroductionInputsUseCaseTest`, 4 pruebas; con la bandera apagada el reconocedor no recibe la consulta). Pendiente de ejecutar «./gradlew :feature:launch:domain:test --tests "*ResolveIntroductionInputsUseCaseTest*"» en la máquina de David.

- [x] **T08** [P] Completar la introducción: el consentimiento primero y la marca después
  - Requisitos: RF-003, RF-004, D-09, P6
  - Archivos: `…/launch-domain/AnalyticsDecision.kt` (nuevo: `AnalyticsDecision` y `OnboardingCompletion`), `…/launch-domain/CompleteOnboardingUseCase.kt` (nuevo), `feature/launch/domain/src/test/.../CompleteOnboardingUseCaseTest.kt` (nueva)
  - Hecho cuando: `./gradlew :feature:launch:domain:test --tests "*CompleteOnboardingUseCaseTest*"` pasa con «aceptar guarda el consentimiento concedido y la marca», «ahora no guarda el consentimiento denegado y la marca», «si el consentimiento no se guarda responde ConsentNotSaved y no toca la marca» y «si la marca no se guarda responde Completed igual»; el caso de uso no recibe `AnalyticsTracker`
  - Nota (2026-10-24): verificado aquí con `run.sh :feature:launch:domain:test` (`CompleteOnboardingUseCaseTest`, 4 pruebas; el caso de uso solo recibe el puerto de preferencias). Pendiente de ejecutar «./gradlew :feature:launch:domain:test --tests "*CompleteOnboardingUseCaseTest*"» en la máquina de David.

- [x] **T09** Llevar la puerta `Onboarding` al estado de la pantalla de arranque y retener el splash con ella
  - Requisitos: RF-001, RF-005, D-01
  - Archivos: `…/launch/LaunchContract.kt` (`Gate.Onboarding`, `holdsSplash`), `…/launch/LaunchViewModel.kt`, `…/launch/LaunchContent.kt`, `…/launch-domain/LaunchDomainModule.kt` (los dos casos de uso nuevos), `feature/launch/presentation/src/test/.../LaunchViewModelTest.kt`, `…/androidTest/LaunchContentTest.kt`
  - Hecho cuando: `./gradlew :feature:launch:presentation:testDebugUnitTest --tests "*LaunchViewModelTest*"` pasa con «con la introducción pendiente la puerta es Onboarding y el splash espera al fondo y al tema» y «con la introducción pendiente no se registra la apertura», además de las existentes; escrita antes y vista fallar, «conLaIntroduccionPendienteElContenidoSeComponeConElFondoLeido» pasa en `LaunchContentTest` (moto g84); `./gradlew :app:testMockDevDebugUnitTest --tests "*KoinGraphTest*"` pasa (los dos `factoryOf` nuevos resuelven)
  - Nota (2026-10-24): código y pruebas escritos; `LaunchViewModelTest` (17 pruebas, con «con la introducción pendiente la puerta es Onboarding y el splash espera al fondo y al tema», «con la introducción pendiente no se registra la apertura» y la de `holdsSplash` ampliada) verificado aquí con `run.sh :feature:launch:logic:test` (la lógica de la puerta sin Compose). Pendiente de ejecutar «./gradlew :feature:launch:presentation:testDebugUnitTest --tests "*LaunchViewModelTest*"», «./gradlew :app:testMockDevDebugUnitTest --tests "*KoinGraphTest*"» y `LaunchContentTest` («conLaIntroduccionPendienteElContenidoSeComponeConElFondoLeido») en el moto g84, en la máquina de David.

## Fase 3: El sistema de diseño

Al cerrar: el indicador de páginas, las tres ilustraciones y el tamaño nuevo existen, se prueban en claro y en oscuro y están documentados.

- [x] **T11** Añadir `MakiPageIndicator` y el tamaño `illustrationLarge`
  - Requisitos: RF-002, RNF-001, D-07, P5
  - Archivos: `…/designsystem/theme/Tokens.kt` (`illustrationLarge`), `…/designsystem/components/MakiPageIndicator.kt` (nuevo), `…/androidTest/MakiComponentsTest.kt`
  - Hecho cuando: escrita antes y vista fallar, «elIndicadorDePaginasMarcaLaActualYAnunciaSuDescripcion» pasa en el moto g84: tres puntos en `extendedShapes.pill`, el actual en `primary` y los otros en `outline`, el nodo fusionado con la descripción que recibe («Página 2 de 3») y alto mínimo `sizes.iconMedium`; `./gradlew :core:designsystem:testDebugUnitTest` pasa; la vista previa `MakiPageIndicatorPreview` existe con `@MakiPreviews`
  - Nota (2026-10-24): código y prueba escritos (`illustrationLarge` 200 dp, `MakiPageIndicator` con su vista previa, «elIndicadorDePaginasMarcaLaActualYAnunciaSuDescripcion» en `MakiComponentsTest`); `:core:designsystem` es Compose y no compila aquí. `check_design_tokens.py` sin hallazgos. Pendiente de ejecutar «./gradlew :core:designsystem:testDebugUnitTest» y `MakiComponentsTest` en el moto g84 en la máquina de David.

- [x] **T12** [P] Dibujar las tres ilustraciones con los papeles del tema
  - Requisitos: RF-002, RF-008, D-07, P5
  - Archivos: `…/designsystem/components/MakiIllustration.kt` (nuevo: `MakiIllustrationKind` y el `Canvas` de cada una: el avatar que signa con un bocadillo de texto, las tres vías de entrada (teclado, micrófono, cámara) y una mano con una marca de revisión pendiente), `…/androidTest/MakiComponentsTest.kt`
  - Hecho cuando: escrita antes y vista fallar, «laIlustracionCambiaDeColoresConElTema» pasa en el moto g84: capturada con `captureToImage` en claro y en oscuro, los píxeles del trazo principal coinciden con `primary` de cada tema y ninguna ilustración tiene `contentDescription` ni nodo de semántica; `python tools/check_design_tokens.py` sin hallazgos (el `Canvas` vive en `core/designsystem/`); las tres vistas previas existen
  - Nota (2026-10-24): código y prueba escritos (`MakiIllustration` con `Translate`, `Inputs` y `Validation` en `Canvas`, sin semántica, con su vista previa; «laIlustracionCambiaDeColoresConElTema» captura cada dibujo en claro y en oscuro). `check_design_tokens.py` sin hallazgos. Pendiente de ejecutar `MakiComponentsTest` en el moto g84 en la máquina de David.

- [x] **T13** Documentar los componentes nuevos y cerrar la fase
  - Requisitos: RNF-001, D-07, P5
  - Archivos: `docs/diseno.md` («Componentes»: las dos filas nuevas; «Usar `MakiTheme`»: `illustrationLarge`)
  - Hecho cuando: `docs/diseno.md` describe `MakiPageIndicator` y `MakiIllustration` con cuándo se usan y que la ilustración es decorativa; `./gradlew test lint detekt` termina sin errores; `MakiComponentsTest` pasa en el moto g84; `validate.py --feature 010` sin errores; la implementación se detiene hasta el visto bueno
  - Nota (2026-10-24): `docs/diseno.md` lleva las dos filas de componentes y la de `illustrationLarge`; `validate.py --feature 010` sin errores. Pendiente de ejecutar «./gradlew test lint detekt» y `MakiComponentsTest` en el moto g84 en la máquina de David.

## Fase 4: La pantalla de la introducción en la JVM

Al cerrar: el contrato, el ViewModel con sus dos modos, la pantalla y la Route existen y están probados en la JVM, los textos cumplen las 60 palabras y el grafo de Koin resuelve el ViewModel con su modo. Nadie la navega todavía.

- [x] **T14** Escribir el contrato, el modo, los textos y la elección del título de la página «cómo se usa»
  - Requisitos: RF-002, RF-003, RF-004, RF-008, D-05, D-08, A-10
  - Archivos: `…/launch/onboarding/OnboardingMode.kt` (nuevo), `…/launch/onboarding/OnboardingContract.kt` (nuevo), `…/launch/onboarding/IntroductionTexts.kt` (nuevo), `…/launch/onboarding/OnboardingTestTags.kt` (nuevo), `feature/launch/presentation/src/main/res/values/strings.xml` (los recursos `onboarding_*` de plan §3), `feature/launch/presentation/src/test/.../onboarding/IntroductionTextsTest.kt` (nueva)
  - Hecho cuando: `./gradlew :feature:launch:presentation:testDebugUnitTest --tests "*IntroductionTextsTest*"` pasa con «el título de la página de uso sigue a las vías ofrecidas» (las cuatro combinaciones y nulo, que da solo teclado); `OnboardingUiState` es `@Immutable`, `OnboardingPage` sellado y `nextLabelIsDone` solo verdadero en repaso y tercera página; el texto de analítica termina con la frase de Ajustes › Privacidad (RF-004) y `./gradlew :feature:launch:presentation:lintDebug` no da `HardcodedText` ni `MissingTranslation`
  - Nota (2026-10-24): verificado aquí con `run.sh :feature:launch:logic:test` (`IntroductionTextsTest`, 2: «el título de la página de uso sigue a las vías ofrecidas» con las cuatro combinaciones y nulo, y el estado con `nextLabelIsDone`). Ajuste de D-08: `IntroductionTexts.howToUseTitle` devuelve un `HowToUseTitle` puro y `howToUseTitleRes` (en `OnboardingPageContent.kt`) lo traduce al recurso, para probarlo sin `R`. Pendiente de ejecutar «./gradlew :feature:launch:presentation:testDebugUnitTest --tests "*IntroductionTextsTest*"» y «./gradlew :feature:launch:presentation:lintDebug» en la máquina de David.

- [x] **T15** Contar las palabras de cada página en una prueba
  - Requisitos: RF-008, D-08
  - Archivos: `feature/launch/presentation/src/test/.../onboarding/OnboardingWordCountTest.kt` (nueva)
  - Hecho cuando: `./gradlew :feature:launch:presentation:testDebugUnitTest --tests "*OnboardingWordCountTest*"` pasa con «ninguna página de la introducción supera las 60 palabras»: lee `src/main/res/values/strings.xml`, forma las páginas (título más texto; la página 2 con cada una de sus cuatro variantes de título; la de analítica) y falla nombrando la página y su recuento si alguna supera 60; se enseña su rojo con un texto de 61 palabras antes de dejar los definitivos
  - Nota (2026-10-24): verificado aquí con `run.sh :feature:launch:logic:test` (`OnboardingWordCountTest`, 2): vista en rojo con 61 palabras añadidas a la página 3 («páginas con más de 60 palabras: {page3=89}») y en verde con los textos definitivos (`evidencia.md`). Pendiente de ejecutar «./gradlew :feature:launch:presentation:testDebugUnitTest --tests "*OnboardingWordCountTest*"» en la máquina de David.

- [x] **T16** Mover la página con «Siguiente», «Saltar», Atrás y el deslizamiento, en los dos modos
  - Requisitos: RF-002, RF-003, RF-006, RF-007, D-04, D-05, A-08
  - Archivos: `…/launch/onboarding/OnboardingViewModel.kt` (nuevo), `feature/launch/presentation/src/test/.../onboarding/OnboardingViewModelTest.kt` (nueva)
  - Hecho cuando: `./gradlew :feature:launch:presentation:testDebugUnitTest --tests "*OnboardingViewModelTest*"` pasa con «Siguiente avanza de la página 1 a la 3 y después a la analítica», «Saltar lleva a la analítica», «en repaso Siguiente en la tercera página y Saltar terminan sin pasar por la analítica», «Atrás en la analítica vuelve a la tercera página», «Atrás en la primera página no cambia nada», «el deslizamiento asentado fija la página» y «la página vive en el ViewModel y un ViewModel nuevo empieza en la primera»; el ViewModel recibe el modo, los dos casos de uso y nada más (sin `SavedStateHandle`, D-04); las entradas ofrecidas llegan al estado en la creación
  - Nota (2026-10-24): verificado aquí con `run.sh :feature:launch:logic:test` (`OnboardingViewModelTest`, las nueve pruebas de las páginas). Pendiente de ejecutar «./gradlew :feature:launch:presentation:testDebugUnitTest --tests "*OnboardingViewModelTest*"» en la máquina de David.

- [x] **T17** Decidir la analítica: aceptar, ahora no, el guardado en curso y el aviso si no se guarda
  - Requisitos: RF-003, RF-004, RF-005, D-09
  - Archivos: `…/launch/onboarding/OnboardingViewModel.kt`, `feature/launch/presentation/src/test/.../onboarding/OnboardingViewModelTest.kt`
  - Hecho cuando: la misma prueba pasa además con «aceptar completa y emite Finished», «ahora no completa y emite Finished», «si el consentimiento no se guarda avisa y se queda en la analítica» (`SaveFailed`, `saving` vuelve a falso) y «un segundo toque mientras se guarda se ignora» (con `holdWrites`, una sola escritura); el constructor no admite `AnalyticsTracker` y `FakeAnalyticsTracker.events` queda vacío en todas las pruebas
  - Nota (2026-10-24): verificado aquí con `run.sh :feature:launch:logic:test` (`OnboardingViewModelTest`, 14 en total con las cinco de la decisión; el constructor no admite `AnalyticsTracker` y el fake queda sin eventos). Pendiente de ejecutar el mismo comando de la T16 en la máquina de David.

- [x] **T18** Componer la pantalla: el pager, el indicador, los botones y la página de analítica, con sus vistas previas
  - Requisitos: RF-002, RF-003, RF-004, RF-008, RNF-001, RNF-002, D-05, D-07, P5
  - Archivos: `…/launch/onboarding/OnboardingScreen.kt` (nuevo), `…/launch/onboarding/OnboardingPageContent.kt` (nuevo)
  - Hecho cuando: `./gradlew :feature:launch:presentation:assembleDebug` compila; la pantalla compone un `HorizontalPager` con `OnboardingTestTags.page(n)` en cada página, `MakiPageIndicator` con «Página n de 3», «Saltar» (`Text`) y «Siguiente» o «Listo» (`Primary`) en `Intro`, y en `Analytics` la ilustración, el título, el texto y «Aceptar» y «Ahora no» como `MakiButton(Secondary)` en un `FlowRow`; cada página es una `Column` con `verticalScroll` y la ilustración con `contentDescription = null`; existen las vistas previas de las tres páginas, de la analítica y del repaso con `@MakiPreviews`; `python tools/check_design_tokens.py` sin hallazgos
  - Nota (2026-10-24): código escrito sin compilar (`OnboardingScreen` con pager, indicador, botones, la página de analítica con `FlowRow` y cinco vistas previas; `OnboardingPageContent` desplazable con la ilustración sin semántica); cada `R.string` usado existe y ninguno sobra (`comm`); `check_design_tokens.py` sin hallazgos. Pendiente de ejecutar «./gradlew :feature:launch:presentation:assembleDebug» en la máquina de David.

- [x] **T19** Escribir la Route: estado, efectos, Atrás, el pager sincronizado y el anuncio de la página
  - Requisitos: RF-003, RF-007, RNF-001, D-05, A-08
  - Archivos: `…/launch/onboarding/OnboardingRoute.kt` (nuevo), `…/launch/LaunchModule.kt` (`viewModelOf(::OnboardingViewModel)`), `app/src/test/.../KoinGraphTest.kt` (`OnboardingMode` en `handBuilt` y «el grafo resuelve la introducción con su modo por parámetro»)
  - Hecho cuando: la Route recoge el estado con el ciclo de vida, `ObserveEffects` traduce `Finished` a `onFinished` y `SaveFailed` al aviso `onboarding_save_failed` en su `MakiSnackbarHost`, `BackHandler(enabled = page != Intro(0))` manda `BackPressed`, `LaunchedEffect(page)` anima el pager cuando difiere y `snapshotFlow { settledPage }` manda `PageSettled`, y `MakiAnnouncer` recibe «Página n de 3» al cambiar la página y el título en la analítica; `./gradlew :app:testMockDevDebugUnitTest --tests "*KoinGraphTest*"` pasa con la prueba nueva, que crea el ViewModel con `parametersOf(OnboardingMode.Review)`
  - Nota (2026-10-24): código escrito sin compilar (`OnboardingRoute`, `launchModule` con `viewModelOf(::OnboardingViewModel)`, `OnboardingMode` en `handBuilt` y «el grafo resuelve la introducción con su modo por parámetro» en `KoinGraphTest`). Pendiente de ejecutar «./gradlew :app:testMockDevDebugUnitTest --tests "*KoinGraphTest*"» en la máquina de David.

- [x] **T20** Probar la cadena del consentimiento desde la introducción
  - Requisitos: RF-003, RF-004, RF-005, D-09, P8
  - Archivos: `app/src/test/kotlin/com/makisimi/app/OnboardingConsentChainTest.kt` (nueva)
  - Hecho cuando: `./gradlew :app:testMockDevDebugUnitTest --tests "*OnboardingConsentChainTest*"` pasa con «recorrer las páginas no enciende la recogida ni registra eventos», «aceptar en la introducción enciende la recogida» y «ahora no deja la recogida apagada y no registra nada»: `OnboardingViewModel`, `CompleteOnboardingUseCase` y `ApplyAnalyticsConsentUseCase` reales sobre `FakeUserPreferencesRepository(initialOnboarding = Pending)` y `FakeAnalyticsTracker`, como `ConsentChainTest`
  - Nota (2026-10-24): verificado aquí con `run.sh :feature:launch:logic:test` (`OnboardingConsentChainTest`, 3, compilada desde `app/src/test` con los dobles de `androidx.lifecycle`). Pendiente de ejecutar «./gradlew :app:testMockDevDebugUnitTest --tests "*OnboardingConsentChainTest*"» en la máquina de David.

- [x] **T21** Cerrar la fase con la suite en verde
  - Requisitos: RF-002, RF-003, RF-004, RF-005, RF-006, RF-007, RF-008, D-05, D-08, D-09
  - Archivos: —
  - Hecho cuando: `./gradlew test lint detekt` termina sin errores; `./gradlew :app:assembleMockDevDebug` compila; `validate.py --feature 010` sin errores; la implementación se detiene hasta el visto bueno
  - Nota (2026-10-24): `run.sh test` en verde y las comprobaciones Python sin errores. Pendiente de ejecutar «./gradlew test lint detekt» y «./gradlew :app:assembleMockDevDebug» en la máquina de David.

## Fase 5: La introducción en la app

Al cerrar: la primera apertura muestra la introducción sin píldora y termina en el traductor, «Acerca de» la repasa sin analítica, las pruebas existentes la dan por completada y la política nombra la marca. Es la fase que el usuario ve.

- [x] **T24** Probar el primer arranque: la introducción, el recorrido, la analítica y el traductor
  - Requisitos: RF-001, RF-002, RF-003, RF-004, RNF-002, RNF-003
  - Archivos: `…/androidTest/OnboardingTest.kt` (nueva, con `launchApp(PortOverrides().onboardingPending())`)
  - Hecho cuando: escritas antes y vistas fallar, pasan en el moto g84 «laPrimeraAperturaMuestraLaIntroduccionSinPildora», «conLaIntroduccionCompletadaSeAbreElTraductor», «siguienteDosVecesLlegaALaTerceraPaginaConElIndicadorEn3De3», «deslizarCambiaDePaginaYElIndicadorLaSigue», «saltarLlevaALaAnalitica», «aceptarGuardaElConsentimientoYAbreElTraductor» (el fake queda `Granted` y `Completed`), «ahoraNoAbreElTraductorConLaAnaliticaApagada» (`Denied`, y Ajustes muestra «Compartir estadísticas de uso» desactivado), «losDosBotonesDeLaAnaliticaTienenElMismoEstilo» y «elMotorLlegaAListoMientrasLaIntroduccionEstaAbierta» (el `SignAvatarGateway` del grafo pasa a `ready` con `OnboardingTestTags.SCREEN` en pantalla)
  - Nota (2026-10-24): pruebas escritas en `OnboardingTest` (las nueve, con `launchApp(PortOverrides(config, speech).onboardingPending())`); sin ejecutar: Compose. Pendiente de ejecutar `OnboardingTest` en el moto g84 en la máquina de David.

- [x] **T25** Probar Atrás, la recreación y el relanzamiento con la introducción pendiente
  - Requisitos: RF-007, A-08, D-04
  - Archivos: `…/androidTest/OnboardingTest.kt`
  - Hecho cuando: pasan en el moto g84 «atrasEnLaAnaliticaVuelveALaTerceraPagina», «atrasEnLaSegundaPaginaVuelveALaPrimera», «recrearLaActivityConservaLaPagina» (`scenario.recreate()` en la página 2) y «relanzarLaAppConLaIntroduccionPendienteEmpiezaEnLaPrimeraPagina» (`relaunch()` en la página 2 con el fake aún `Pending`); «atrasEnLaPrimeraPaginaCierraLaApp» comprueba con `Espresso.pressBackUnconditionally()` que la Activity termina
  - Nota (2026-10-24): pruebas escritas en `OnboardingTest` (las cinco: Atrás en la analítica y en la segunda página, Atrás en la primera cierra la app con `pressBackUnconditionally`, `recreate()` y `relaunch()`). Pendiente de ejecutar `OnboardingTest` en el moto g84 en la máquina de David.

- [x] **T26** Añadir «Ver introducción» a «Acerca de» y el repaso dentro de Ajustes (enmienda de 005 A-04)
  - Requisitos: RF-006, D-06, P2
  - Archivos: `…/settings/about/AboutContract.kt`, `…/settings/about/AboutViewModel.kt`, `…/settings/about/AboutAppRoute.kt` (`onOpenIntroduction`), `…/settings/about/AboutAppScreen.kt` (la fila), `feature/settings/presentation/src/main/res/values/strings.xml` (`about_introduction`), `feature/settings/presentation/src/test/.../about/AboutViewModelTest.kt`, `…/app/navigation/Routes.kt` (`IntroductionRoute`), `…/app/navigation/MainNavHost.kt`, `specs/005-ajustes-y-acerca-de/spec.md` (A-04)
  - Hecho cuando: `./gradlew :feature:settings:presentation:testDebugUnitTest --tests "*AboutViewModelTest*"` pasa con «Ver introducción emite OpenIntroduction»; la fila es la primera de «Más», sin `onClickLabel`; `IntroductionRoute` compone `OnboardingRoute(mode = Review, onFinished = { onlyIfCurrent(entry) { popBackStack() } })`; 005 A-04 nombra la fila y viaja en el mismo commit (P10); `./gradlew :app:assembleMockDevDebug` compila
  - Nota (2026-10-24): código escrito (`IntroductionClicked`, `OpenIntroduction`, `onOpenIntroduction`, la fila primera de «Contacto y legal» con `SettingsTestTags.ABOUT_INTRODUCTION`, `about_introduction`, `IntroductionRoute` en `SettingsGraph`) y la enmienda de 005 A-04 en su `spec.md`; «Ver introducción emite OpenIntroduction» escrita en `AboutViewModelTest`, sin ejecutar (`:feature:settings:presentation` es Android). Pendiente de ejecutar «./gradlew :feature:settings:presentation:testDebugUnitTest --tests "*AboutViewModelTest*"» y «./gradlew :app:assembleMockDevDebug» en la máquina de David.

- [x] **T27** Nombrar la marca de la introducción en la política (apartado 9) con fecha nueva
  - Requisitos: RNF-002, D-02, P8
  - Archivos: `feature/settings/presentation/src/main/res/values/legal_privacy_policy.xml` (apartado 9, `legal_policy_date` y `legal_policy_date_label`), `app/src/androidTest/assets/legal/privacy_policy.txt` (lo reescribe el script), `…/androidTest/LegalDocumentTest.kt`
  - Hecho cuando: el apartado 9 dice que también se guarda si ya viste la introducción, y las dos fechas son la del día del cambio, iguales entre sí; `python scripts/export_privacy_policy.py` reescribe la referencia y termina con 0 o con 2 solo por el correo marcador de prod; «losTextosLegalesSonIgualesASusReferencias» pasa en el moto g84; `python tools/check_licenses.py` y `python -m unittest discover -s tools/tests -p "test_export_privacy_policy.py"` terminan con 0; `git status --short docs/privacidad` no muestra nada
  - Nota (2026-10-24): verificado aquí: el apartado 9 nombra «si ya viste la introducción», las dos fechas son `2026-10-24` (las puso la 007 ese mismo día, así que no cambian), `python scripts/export_privacy_policy.py` reescribió `privacy_policy.txt` y terminó con 2 solo por el correo marcador, `python tools/check_licenses.py` y la prueba del script terminan con 0, y `docs/privacidad` no cambia. Pendiente de ejecutar `LegalDocumentTest` («losTextosLegalesSonIgualesASusReferencias») en el moto g84 en la máquina de David.

- [x] **T28** Probar el repaso desde «Acerca de» y las vías de entrada apagadas
  - Requisitos: RF-006, RF-008, A-07, A-08
  - Archivos: `…/androidTest/OnboardingTest.kt`, `…/androidTest/AboutTest.kt`
  - Hecho cuando: pasan en el moto g84 «verIntroduccionDesdeAcercaDeRecorreTresPaginasYVuelveSinPreguntar» (la píldora oculta durante el repaso y de vuelta en «Acerca de», el fake sigue sin consentimiento), «atrasEnLaPrimeraPaginaDelRepasoVuelveAAcercaDe», «conLaVozApagadaLaPaginaDeUsoNoNombraElDictado» (con `FakeAppConfigRepository(voiceInputEnabled = false)` o `FakeSpeechRecognitionGateway(available = false)`) y «lasIlustracionesNoTienenDescripcionYLosBotonesTienenNombre»
  - Nota (2026-10-24): pruebas escritas (`OnboardingTest`: el repaso desde «Acerca de», Atrás en su primera página, la voz apagada y las ilustraciones sin descripción; `AboutTest`: «verIntroduccionEsLaPrimeraFilaDeContactoYLegalYAbreLaIntroduccion»). Pendiente de ejecutarlas en el moto g84 en la máquina de David.

- [x] **T29** Probar la letra al 200 % y el anuncio de la página
  - Requisitos: RNF-001
  - Archivos: `…/androidTest/FontScaleTest.kt`, `…/androidTest/OnboardingTest.kt`
  - Hecho cuando: pasan en el moto g84 «laIntroduccionSeLeeEnteraAl200PorCiento» (con `LocalDensity` al 200 %, los textos de las cuatro páginas se muestran enteros y los dos botones de la analítica no se solapan, con la ilustración en pantalla o desplazada) y «elIndicadorAnunciaLaPagina» (el nodo de `MakiAnnouncer` tiene «Página 2 de 3» tras «Siguiente»)
  - Nota (2026-10-24): pruebas escritas (`FontScaleTest`: «laIntroduccionSeLeeEnteraAl200PorCiento», de pantalla con cada estado al 200 %; `OnboardingTest`: «elIndicadorAnunciaLaPagina»). Pendiente de ejecutarlas en el moto g84 en la máquina de David.

## Fase 6: Documentación y comprobaciones en el teléfono

Al cerrar: la arquitectura, Firebase y AGENTS.md cuentan la introducción; las comprobaciones manuales de plan §9 están hechas en el moto g84 y la funcionalidad queda cerrada.

- [x] **T31** [P] Documentar la introducción en la arquitectura, Firebase y los comandos
  - Requisitos: RF-001, RF-005, D-01, D-02, D-03, D-10, P8
  - Archivos: `docs/arquitectura.md` (tabla de módulos, «Arranque», «Ajustes»: la fila y el párrafo «Para la 010» pasa a describir lo hecho), `docs/firebase.md` (nada nuevo se registra; la introducción no registra eventos), `AGENTS.md` («Comandos»: `adb shell pm clear com.makisimi.app.dev` para un primer arranque limpio)
  - Hecho cuando: `docs/arquitectura.md` describe `OnboardingStatus` con lo heredado, la puerta `Onboarding`, el destino raíz y el de Ajustes, la píldora oculta y `FirstRunRule`; `AGENTS.md` sigue por debajo de 150 líneas; `validate.py` no da avisos nuevos
  - Nota (2026-10-24): verificado aquí: `docs/arquitectura.md` (tabla de módulos, «Arranque» con la introducción, «Ajustes» con la fila y la copia de seguridad, el bloque de Koin), `docs/firebase.md` (la introducción no registra nada) y `AGENTS.md` (`pm clear`, 71 líneas) escritos; `validate.py` sin avisos nuevos.

## Fase 7: Comprobaciones en dispositivo pendientes

Movidas aquí el 2026-10-24 para cerrar primero el código: son las tareas que solo reúnen evidencia a mano en el teléfono o necesitan dispositivos que no se han ejecutado (`maki_x86_64_55in` recién creado, TalkBack, el cronómetro, DebugView, la instalación limpia y la actualización, y las capturas). Conservan su id y su texto; las partes que pedían el moto g84 ya pasaron: la suite instrumentada de la app 494 de 496 (dos saltadas por su `assume`), con `OnboardingTest`, `AboutTest`, `FontScaleTest`, `MakiComponentsTest`, `LaunchContentTest` y `LegalDocumentTest` en verde.

- [x] **T10** Cerrar la fase con la suite en verde
  - Requisitos: RF-001, RF-003, RF-004, D-01, D-02, D-09
  - Archivos: —
  - Hecho cuando: `./gradlew test lint detekt` termina sin errores; `./gradlew :app:installMockDevDebug` y abrir la app en el moto g84 (con sus preferencias de siempre) sigue abriendo el traductor, y `adb shell pm clear com.makisimi.app.dev` seguido de abrir la app también lo abre (nadie compone aún la introducción; la puerta dice `Onboarding` y `LaunchContent` compone el contenido igual): las dos comprobaciones quedan en `evidencia.md`; `validate.py --feature 010` sin errores; la implementación se detiene hasta el visto bueno
  - Nota (2026-10-24): `run.sh test` en verde y las comprobaciones Python sin errores. Pendiente de ejecutar «./gradlew test lint detekt» y la comprobación en el moto g84 (`:app:installMockDevDebug`, abrir con las preferencias de siempre y tras `adb shell pm clear com.makisimi.app.dev`: las dos abren el traductor mientras nadie compone la introducción) en la máquina de David.
  - Movida (2026-10-24): `./gradlew test lint detekt` y `validate.py` pasan; faltan las dos aperturas a mano en el moto g84. Desde la fase 5 la segunda ya no abre el traductor sino la introducción (es lo que comprueba la T22), así que basta con anotar la primera: con las preferencias de siempre la app abre el traductor.
  - Hecha (2026-10-24): `./gradlew test lint detekt` y `validate.py` pasan. En el moto, la app abrió la introducción porque las pruebas la habían reinstalado, así que no tenía las preferencias de siempre. El caso del usuario que ya existía lo cubre la actualización de la T33: sin introducción y con «Oscuro» y «Privacidad» como estaban (`evidencia.md`).

- [x] **T22** Arrancar el gráfico en la introducción, ocultar la píldora y terminar en el traductor
  - Requisitos: RF-001, RF-003, RF-004, RNF-003, D-03
  - Archivos: `…/app/navigation/Routes.kt` (`OnboardingRoute`), `…/app/navigation/MainNavHost.kt` (`startDestination`, el destino), `…/app/navigation/NavigationActions.kt` (`finishOnboarding`), `…/app/ui/MainScaffold.kt` (`firstRun`, píldora oculta), `…/app/MainActivity.kt`
  - Hecho cuando: `./gradlew :app:assembleMockDevDebug` compila; `MainScaffold` fija el destino inicial una vez con `remember`, no compone `MakiDock` mientras el destino actual es `OnboardingRoute` o `IntroductionRoute`, y `finishOnboarding()` navega a `TranslatorRoute()` con `popUpTo<OnboardingRoute> { inclusive = true }`; en el moto g84, tras `adb shell pm clear com.makisimi.app.dev`, la app abre la introducción sin píldora y «Aceptar» en la analítica abre el traductor con el avatar ya listo (captura en `evidencia.md`)
  - Nota (2026-10-24): código escrito sin compilar: `FirstRunRoute` (el destino raíz se llama así y no `OnboardingRoute`, para no chocar con el composable de la feature en `MainNavHost`; ajuste de D-03 anotado en el plan), `MainNavHost(startDestination)`, `finishOnboarding()`, `MainScaffold(firstRun)` con la píldora oculta en `FirstRunRoute` e `IntroductionRoute`, y `MainActivity` leyendo la puerta. Pendiente de ejecutar «./gradlew :app:assembleMockDevDebug» y la comprobación en el moto g84 tras `adb shell pm clear com.makisimi.app.dev` (captura) en la máquina de David.
  - Movida (2026-10-24): compila y `OnboardingTest` pasa en el moto g84; falta, a mano, `adb shell pm clear com.makisimi.app.dev`, abrir la introducción sin píldora y «Aceptar» hasta el traductor con el avatar listo, con la captura en `evidencia.md`.
  - Hecha (2026-10-24): en el moto g84, tras la reinstalación, la introducción sale sin píldora, y «Saltar» y «Aceptar» llevan al traductor con el avatar en reposo (`evidencia/t22-traductor-tras-aceptar-moto_g84.png` y la grabación `t22-t33-…`).

- [x] **T23** Dar por completada la introducción en las pruebas instrumentadas existentes
  - Requisitos: D-10
  - Archivos: `…/androidTest/OnboardingTestSupport.kt` (nuevo: `FirstRunRule` y `PortOverrides.onboardingPending()`), `…/androidTest/SettingsTestSupport.kt` (`resetSettings()` y `launchApp` escriben la marca), las clases que lanzan `MainActivity` sin pasar por `launchApp` ni `resetSettings` (`FirstRunRule(completed = true)` con `order = 0`)
  - Hecho cuando: `for f in $(grep -ln "MainActivity" app/src/androidTest/kotlin/com/makisimi/app/*Test.kt); do grep -q "FirstRunRule\|launchApp\|resetSettings" "$f" || echo "SIN MARCA $f"; done` no imprime nada; en un emulador recién creado (`maki_x86_64_55in` con `adb shell pm clear`), `./gradlew :app:connectedMockDevDebugAndroidTest` termina en verde, y la salida queda en `evidencia.md`
  - Nota (2026-10-24): código escrito (`OnboardingTestSupport.kt` con `FirstRunRule`, `markOnboardingCompleted`, `onboardingPending()` y las esperas; `resetSettings()` y `launchApp` escriben la marca; `FirstRunRule(order = 0)` en las 15 clases que no pasaban por ninguno de los dos). El bucle no imprime nada (verificado aquí). Pendiente de ejecutar «./gradlew :app:connectedMockDevDebugAndroidTest» en `maki_x86_64_55in` recién creado en la máquina de David.
  - Movida (2026-10-24): el bucle no imprime nada y la suite entera pasa en el moto g84 (494 de 496, dos saltadas por su `assume`); falta la pasada en `maki_x86_64_55in` recién creado con `adb shell pm clear`.
  - Intento (2026-10-24): en `maki_x86_64_55in` recién borrado y tras `pm clear`, la suite da 491 de 498, con 1 saltada por su `assume`. Pasan todas las clases de la marca de la introducción, pero fallan 6 pruebas que esperan el teclado en pantalla: Gboard solo muestra su barra de teclado físico. El emulador se cayó dos veces y se dejó de usar, así que la tarea sigue abierta (`evidencia.md`).
  - Hecha (2026-10-24): el bucle no imprime nada en las 33 clases. Por decisión de David, en el S24 limpio en lugar de `maki_x86_64_55in`, la suite da 499 de 500 con 1 saltada por su `assume`, tras el arreglo de prueba `d9ca5166` (`evidencia/t23-t32-suite-s24-limpio.txt`).

- [x] **T30** Cerrar la fase con la suite en verde
  - Requisitos: RF-001, RF-002, RF-003, RF-004, RF-006, RF-007, RNF-001, RNF-003, D-03, D-06, D-10
  - Archivos: —
  - Hecho cuando: `./gradlew test lint detekt` termina sin errores; `./gradlew :app:connectedMockDevDebugAndroidTest` termina en verde en el moto g84; `python .claude/skills/android-architecture/scripts/audit_modules.py .` y `python .claude/skills/android-security/scripts/audit_security.py .` sin errores; `validate.py --feature 010` sin errores; la implementación se detiene con capturas claras y oscuras de las cuatro páginas en `evidencia.md` hasta el visto bueno
  - Nota (2026-10-24): `run.sh test` en verde; `audit_modules.py`, `audit_security.py` y las comprobaciones Python sin errores; `validate.py --feature 010` sin errores. Pendiente de ejecutar «./gradlew test lint detekt», «./gradlew :app:connectedMockDevDebugAndroidTest» en el moto g84 y las capturas claras y oscuras de las cuatro páginas en la máquina de David.
  - Movida (2026-10-24): `./gradlew test lint detekt`, la suite en el moto g84, `audit_modules.py`, `audit_security.py` y `validate.py` ya pasan; faltan las capturas claras y oscuras de las cuatro páginas en `evidencia.md`.
  - Hecha (2026-10-24): las capturas claras y oscuras de las cuatro páginas están en `evidencia.md`. Lo demás del «Hecho cuando» pasa: la suite en el moto g84, `./gradlew test lint detekt`, las dos auditorías y `validate.py`.

- [x] **T32** [P] Comprobar que ninguna instrumentada lanza la app sin dar por completada la introducción
  - Requisitos: D-10
  - Archivos: `specs/010-primer-arranque/evidencia.md`
  - Hecho cuando: el bucle de la T23 no imprime nada tras las fases 5 y 6, y `./gradlew :app:connectedMockDevDebugAndroidTest` termina en verde en `maki_x86_64_55in` recién creado; la salida queda en `evidencia.md`
  - Nota (2026-10-24): el bucle de la T23 no imprime nada tras las fases 5 y 6 (verificado aquí, `evidencia.md`). Pendiente de ejecutar «./gradlew :app:connectedMockDevDebugAndroidTest» en `maki_x86_64_55in` recién creado en la máquina de David.
  - Movida (2026-10-24): el bucle de la T23 no imprime nada; falta la suite en `maki_x86_64_55in` recién creado.
  - Intento (2026-10-24): es la misma pasada que la de la T23, con 491 de 498 y 6 fallos de teclado del emulador. Sigue abierta (`evidencia.md`).
  - Hecha (2026-10-24): es la misma pasada de la T23 en el S24 limpio: el bucle no imprime nada, el resultado es 499 de 500 y ninguna clase ve la introducción por error (`evidencia.md`).

- [x] **T33** Hacer las comprobaciones manuales en el moto g84
  - Requisitos: RF-001, RF-005, RF-008, RNF-001, P9
  - Archivos: `specs/010-primer-arranque/evidencia.md`
  - Hecho cuando: `evidencia.md` recoge, con fecha y resultado, las siete comprobaciones de plan §9: instalación limpia (introducción, «Aceptar», traductor; cerrar y abrir sin introducción), actualización desde la versión anterior con «Oscuro» elegido (sin introducción, «Privacidad» desactivado), modo avión, letra al 200 % y TalkBack («Página n de 3» y los nombres de los botones), el cronómetro por debajo de 30 s, DebugView con `unityDevDebug` sin «Logging event» hasta «Aceptar», y las capturas claras y oscuras
  - Nota (2026-10-24): las siete comprobaciones de plan §9 necesitan el moto g84: quedan listadas en `evidencia.md` para la máquina de David (instalación limpia, actualización desde la versión anterior con «Oscuro», modo avión, letra al 200 % y TalkBack, el cronómetro, DebugView con `unityDevDebug` y las capturas).
  - Movida (2026-10-24): las siete comprobaciones de plan §9 son a mano en el moto g84.
  - Hecha (2026-10-24): `evidencia.md` recoge con fecha y resultado las siete comprobaciones de plan §9, hechas con David en el moto g84. TalkBack dice «1 de 4 elementos» en lugar de «Página n de 3», y queda como hallazgo en A-18.

- [x] **T34** Cerrar la funcionalidad con la suite completa
  - Requisitos: RF-001, RF-002, RF-003, RF-004, RF-005, RF-006, RF-007, RF-008, RNF-001, RNF-002, RNF-003
  - Archivos: `specs/010-primer-arranque/tasks.md`
  - Hecho cuando: `./gradlew test lint detekt` termina sin errores; `./gradlew :app:connectedMockDevDebugAndroidTest` en verde en el moto g84; `python tools/check_versions.py`, `python tools/check_design_tokens.py`, `python tools/check_forbidden_imports.py`, `python tools/check_remote_config.py` y `python tools/check_licenses.py` terminan con 0; `python .claude/skills/sdd-workflow/scripts/validate.py` sin errores; `git log origin/develop..develop` vacío; todas las tareas marcadas
  - Nota (2026-10-24): `run.sh test` en verde, `check_versions.py`, `check_design_tokens.py`, `check_forbidden_imports.py`, `check_remote_config.py`, `check_licenses.py` y `validate.py` con 0 (verificado aquí). Pendiente de ejecutar «./gradlew test lint detekt» y «./gradlew :app:connectedMockDevDebugAndroidTest» en el moto g84, marcar las tareas por fases y `git push origin develop` en la máquina de David.
  - Movida (2026-10-24): espera a las tareas de esta fase; lo demás de su «Hecho cuando» ya pasa.
  - Hecha (2026-10-24): `./gradlew test lint detekt` en verde, las comprobaciones Python con 0, `validate.py` sin errores y la suite en el moto g84 en verde; todas las tareas marcadas y subidas a `origin/develop`.

## Fase 8: Las decisiones de David del 2026-10-24

Al cerrar: TalkBack ya no anuncia el carrusel como lista y solo el indicador da la página (A-21), y la página de la analítica tiene su propia ilustración (A-22). Decididas por David Bernardo el 2026-10-24.

- [x] **T35** Quitar al carrusel su información de colección
  - Requisitos: RNF-001, A-18, A-21, D-05
  - Archivos: `…/launch/onboarding/OnboardingScreen.kt` (`withoutCollectionInfo()` en el pager), `…/androidTest/OnboardingTest.kt` («elCarruselNoSeAnunciaComoListaYSoloElIndicadorDaLaPagina»)
  - Hecho cuando: ningún nodo de la introducción, ni de Compose ni del árbol de accesibilidad de Android, tiene `CollectionInfo` ni `CollectionItemInfo`; el indicador dice «Página 1 de 3» y `PageRight` pasa a la página 2; `OnboardingTest` y `FontScaleTest` pasan en el moto g84; con TalkBack, el primer anuncio ya no dice «En un carrusel horizontal» (`evidencia.md`); `./gradlew test lint detekt` en verde
  - Hecha (2026-10-24): `OnboardingTest` (20), `FontScaleTest` (23) y `MakiComponentsTest` (57) pasan en el moto g84, 100 de 100. Con TalkBack y «Mostrar respuesta hablada», el primer anuncio pasa de «Hola, soy Maki Simi. Encabezado. En un carrusel horizontal» a «Hola, soy Maki Simi. Encabezado» (`evidencia.md`).

- [x] **T36** Dibujar la ilustración de la página de la analítica
  - Requisitos: RF-002, A-12, A-19, A-22, D-07
  - Archivos: `…/designsystem/components/MakiIllustration.kt` (`MakiIllustrationKind.Analytics`, `drawAnalytics` y la vista previa de los cuatro), `…/launch/onboarding/OnboardingScreen.kt` (la página de la analítica la usa), `…/androidTest/MakiComponentsTest.kt` («laIlustracionCambiaDeColoresConElTema» con los cuatro y sin repetidos), `docs/diseno.md`
  - Hecho cuando: «laIlustracionCambiaDeColoresConElTema» pasa en el moto g84 con los cuatro dibujos en claro y en oscuro, su tamaño en píxeles y ninguno igual a otro; `python tools/check_design_tokens.py` sin hallazgos; las capturas clara y oscura de la página 4 en el moto g84 están en `evidencia.md`; `./gradlew test lint detekt` en verde
  - Hecha (2026-10-24): la prueba pasa en el moto g84 y las capturas de la página 4 están en `evidencia/a22-pagina4-claro-moto_g84.png` y `evidencia/a22-pagina4-oscuro-moto_g84.png`.

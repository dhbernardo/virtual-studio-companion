# Constitución del Proyecto: GeoNote Cam

Este documento establece los principios innegociables, estándares de calidad arquitectónica y leyes fundamentales del proyecto **GeoNote Cam** (aplicación Android nativa para captura fotográfica con estampado de marcas de agua y metadatos contextuales). Cualquier propuesta técnica, diseño de arquitectura o generación de código realizada por desarrolladores o agentes de Inteligencia Artificial debe someterse estrictamente a estas reglas.

---

## Principios Innegociables

### Principio 1: Arquitectura Limpia Multimódulo y Puertos y Adaptadores (Clean Architecture Estricta)
El núcleo de dominio y las reglas de negocio de GeoNote Cam deben residir estrictamente aislados de frameworks, SDKs de plataforma, UI y mecanismos de entrada/salida.
- **Aislamiento de Dominio:** Los módulos de dominio (`feature:*:domain`, `:core:model`) son módulos de Kotlin puro o JVM sin dependencias de `android.*`, `androidx.camera.*`, Google Play Services ni bibliotecas de UI.
- **Inversión de Dependencias (Puertos y Adaptadores):** Todo acceso a hardware (cámara, sensores de orientación, GPS), almacenamiento (MediaStore API, DataStore Proto), servicios del sistema o servicios móviles de plataforma (Google Mobile Services / Firebase y Huawei Mobile Services / AppGallery Connect) se define exclusivamente mediante interfaces abstractas (**Puertos**) y Value Objects dentro del módulo de dominio transversal (`:core:model` en Kotlin puro JVM). Las implementaciones concretas (**Adaptadores**) se encapsulan en módulos periféricos de infraestructura (`:core:camera`, `:core:location`, `:core:datastore`, `:core:watermark`, `:core:storage`, `:core:telemetry`), los cuales implementan dichos puertos dependiendo estrictamente de `:core:model` (nunca a la inversa).
- **Dirección de Dependencias:** Las dependencias apuntan siempre hacia adentro (UI / Adaptadores $\rightarrow$ Casos de Uso $\rightarrow$ Dominio). La UI nunca interactúa directamente con adaptadores de infraestructura sin pasar por el puerto/repositorio correspondiente. Los módulos `:core:*` de infraestructura nunca dependen de módulos `:feature:*`.

### Principio 2: Desarrollo Guiado por Especificación (SDD Obligatorio y Anti-Spec Drift)
Ningún archivo de código fuente de producción será creado, modificado o refactorizado sin contar previamente con una especificación activa aprobada en el directorio `specs/`.
- **Estructura Canónica:** Cada funcionalidad debe organizarse bajo `specs/NNN-<nombre-feature>/` conteniendo la tríada obligatoria:
  1. `spec.md`: Requisitos funcionales en sintaxis formal **EARS** y criterios de aceptación en formato **Gherkin**.
  2. `plan.md`: Diseño técnico, topología de componentes, puertos, contratos abstractos y trade-offs justificados.
  3. `tasks.md`: Desglose secuencial de tareas atómicas TDD (<30 minutos por tarea) con criterios observables `Hecho cuando:`.
- **Prohibición de Spec Drift:** Cualquier cambio en el alcance, diseño o requerimiento funcional debe actualizar primero la especificación (`spec.md` y `plan.md`) antes de tocar el código de producción.

### Principio 3: Mentalidad de Verificación y TDD con Evidencia Empírica
Sustituimos la confianza ciega por la evidencia empírica verificable. La calidad y las pruebas se diseñan y ejecutan como parte inherente del desarrollo.
- **Ciclo Red-Green-Refactor:** Para cada caso de uso, repositorio o motor de cálculo, se redacta primero la prueba unitaria que valida el comportamiento esperado antes de escribir la implementación.
- **Fakes sobre Mocks Complejos:** Se prioriza el diseño de *Test Doubles / In-Memory Fakes* en `:core:testing` sobre frameworks de mocking reflexivo pesado, asegurando pruebas deterministas, rápidas y desacopladas de detalles de implementación.
- **Burden of Proof:** Ninguna tarea de `tasks.md` se da por cerrada sin ejecutar los tests unitarios (`./gradlew testDebugUnitTest`) y adjuntar la evidencia explícita de su ejecución exitosa.

### Principio 4: Resiliencia, Degradación Agraciada y Procesamiento Asíncrono Seguro
El sistema debe ser tolerante a fallos de hardware, conectividad y almacenamiento sin bloquear jamás el hilo principal (UI Thread).
- **Procesamiento en Segundo Plano:** El renderizado y quemado de marcas de agua sobre bitmaps (`android.graphics.Canvas` y `Paint`), la geocodificación inversa y la compresión/escritura en MediaStore deben ejecutarse estrictamente en `Dispatchers.Default` o `Dispatchers.IO`. El hilo principal queda reservado para la reactividad de la interfaz.
- **Gestión Eficiente de Memoria de Bitmaps (Android Vitals):** Toda decodificación y renderizado de imágenes para componentes gráficos de UI (como miniaturas de cámara o visores de galería) debe implementar obligatoriamente submuestreo determinista (`inJustDecodeBounds = true` y cálculo de `inSampleSize` de acuerdo a las dimensiones reales del contenedor o resolución de pantalla). Queda terminantemente prohibido decodificar fotografías de alta resolución de cámara a memoria completa (*full-res*) para elementos de interfaz de menor tamaño, previniendo picos excesivos de RAM y errores de memoria (*OutOfMemoryError*).
- **Estrategia Resiliente de Ubicación y Geocodificación:** La resolución de coordenadas debe operar con degradación en cascada según el entorno de ejecución: Google Fused Location (en GMS), Huawei Location Kit (en HMS) y fallback final resiliente a `android.location.LocationManager` nativo de AOSP. Si `Geocoder` no responde o no hay red, la marca de agua degrada graciosamente estampando coordenadas crudas (Latitud/Longitud y altitud), sin emitir excepciones no controladas ni ralentizar la captura.
- **Almacenamiento Confiable con Fallback:** El guardado principal debe dirigirse a MediaStore API en la carpeta propia de la app (`DCIM/GeoNoteCam` por defecto o `Pictures/GeoNoteCam`, enmienda de la spec 017 según la decisión Q-03 del plan 2.0). Si MediaStore falla o el almacenamiento compartido no está disponible, el sistema debe redirigir el guardado al almacenamiento privado (`context.getExternalFilesDir(Environment.DIRECTORY_PICTURES)`).
- **Errores Tipados:** Toda operación propensa a fallos debe modelarse mediante tipos seguros de retorno (`Result<T>` o jerarquías de errores selladas `sealed interface`).

### Principio 5: Cero Textos y Literales en Crudo (No Hardcoded Strings / i18n Centralizada)
Queda terminantemente prohibido escribir cadenas de texto o constantes de interfaz directamente en el código de producción.
- **Recursos Centralizados:** Todo texto, mensaje de error, etiqueta de control o contenido informativo debe residir en `res/values/strings.xml` con soporte multilingüe completo desde el día cero (Español como idioma base e Inglés como alternativa internacional).
- **Consistencia en Composables:** Los componentes Jetpack Compose deben consumir strings únicamente mediante `stringResource(id = ...)` o identificadores de recursos provistos por el estado de UI.

### Principio 6: Inyección de Dependencias Limpia y Declarativa con Koin DSL
El cableado y la provisión de dependencias se gestiona exclusivamente con **Koin** mediante Kotlin DSL puro.
- **Cero Procesamiento de Anotaciones para DI:** Prohibido el uso de procesadores de anotaciones en tiempo de compilación (kapt/ksp) para inyección de dependencias (prohibido Dagger/Hilt).
- **Módulos Explícitos por Capa y Proveedor:** Cada módulo del proyecto define su propio `Module` de Koin con constructores explícitos (`singleOf`, `viewModelOf`, `factoryOf`), proveyendo dinámicamente o por variante los adaptadores adecuados de servicios móviles (GMS o HMS) y unificándose en el Application Composition Root (`app/`).

### Principio 7: Rendimiento de UI, Rotación Fluida y Gestión de Ciclo de Vida
La experiencia del usuario debe ser fluida, responsiva y respetuosa con los recursos del dispositivo.
- **Rotación Dinámica sin Recreación:** La rotación de los controles de la cámara (0°, 90°, 180°, 270°) debe sincronizarse con el sensor de orientación física mediante transformaciones reactivas de Compose, **sin recrear la Activity** y sin reiniciar el pipeline de `CameraX`.
- **Previsualización de Marca de Agua de Cero Coste:** La previsualización de la marca de agua en el visor en vivo debe ejecutarse como un overlay composable reactivo sobre el `PreviewView`, compartiendo el mismo estado de dominio que el motor de quemado, sin consumir ciclos de CPU/GPU en análisis de frames continuos.
- **Ciclo de Vida y Permisos Contextuales:** Los recursos de cámara y GPS deben vincularse estrictamente al ciclo de vida (`LifecycleOwner`) para evitar fugas de memoria o drenaje de batería. Los permisos se solicitan Just-In-Time con diálogo explicativo de fallback hacia Ajustes del Sistema si son denegados permanentemente.

### Principio 8: Catálogo Centralizado, Convention Plugins y Licenciamiento Permisivo
El repositorio debe mantenerse modular, escalable, con dependencias unificadas y sin deuda técnica oculta.
- **Gradle Version Catalogs (`libs.versions.toml`):** Todas las dependencias, plugins (incluyendo Google Services, Firebase, Huawei AppGallery Connect y HMS Core) y versiones se declaran en una única fuente de verdad.
- **Convention Plugins (`build-logic`):** La lógica de compilación común (Android application, Android library, Compose, Koin, Flavors) se estandariza mediante plugins propios en Kotlin DSL dentro de `build-logic`.
- **YAGNI y Licencias:** Solo se incorporan dependencias justificadas con licencias permisivas (Apache 2.0, MIT, BSD) y SDKs oficiales de plataforma. Quedan prohibidas dependencias con licencias copyleft restrictivas (GPLv3 / AGPL) que comprometan el código fuente.

### Principio 9: Gobernanza, Trazabilidad Git y Resolución de Conflictos
Esta Constitución tiene precedencia absoluta sobre cualquier preferencia personal o convención ad-hoc.
- **Conventional Commits:** Todos los commits deben seguir el estándar [Conventional Commits v1.0.0](https://www.conventionalcommits.org/en/v1.0.0/) en imperativo e inglés (`feat`, `fix`, `test`, `refactor`, `build`, `ci`), asociando el scope al módulo correspondiente (`camera`, `watermark`, `location`, `settings`, `telemetry`, `core`).
- **Resolución de Conflictos:** Si cualquier requerimiento o solicitud contradice uno de estos 10 principios, el desarrollador o agente **DEBE detenerse de inmediato**, advertir el conflicto y esperar una enmienda formal.
- **Control de Enmiendas:** Cualquier modificación o agregado a esta Constitución requiere aprobación explícita y registro en la sección de metadatos de gobernanza.

### Principio 10: Observabilidad Desacoplada, Paridad de Ecosistemas Móviles (GMS/HMS) y CI/CD Seguro
La telemetría, el control de errores, la configuración remota y la entrega de software deben operar bajo rigurosos estándares de seguridad y desacoplamiento multi-ecosistema.
- **Aislamiento de Telemetría y Configuración:** El dominio y la UI consumen analítica, reporte de errores y feature flags exclusivamente mediante los puertos abstractos `AnalyticsTracker`, `CrashReporter` y `RemoteConfigRepository` de `:core:model`. Los SDKs de Firebase y de Huawei AppGallery Connect quedan confinados exclusivamente a los adaptadores de infraestructura en `:core:telemetry`.
- **Inyección Directa y Cero Casos de Uso Pasamanos:** `AnalyticsTracker` y `CrashReporter` son aspectos transversales de infraestructura y diagnóstico. Se inyectan directamente en Casos de Uso y ViewModels donde se originan las acciones o fallos; queda prohibida la creación de casos de uso pasamanos anémicos (`TrackEventUseCase`, `RecordExceptionUseCase`).
- **Segregación Modular de Telemetría y Vistas de Pantalla:** `:core:model` provee exclusivamente los puertos y extensiones genéricas transversales (`trackScreenView`). Cada módulo feature (`:feature:camera`, `:feature:settings`, `:feature:gallery`) es propietario de sus propios eventos de presentación e interacción. Las tres pantallas de la aplicación (`CameraScreen`, `SettingsScreen`, `PhotoPreviewScreen`) deben registrar obligatoriamente su evento de vista (`screen_view`).
- **Encapsulamiento Tipado de Telemetría por Feature (Anti-God Companion):** Los eventos de presentación de cada módulo feature deben encapsularse mediante funciones de extensión tipadas (`AnalyticsTracker.track*`) en un archivo dedicado de telemetría (`telemetry/*Analytics.kt`). Los strings y parámetros de analítica deben ser estrictamente `private const val` a nivel de archivo. Queda prohibido declarar diccionarios de strings analíticos en `companion object` de los ViewModels.
- **Trazabilidad y Reporte Obligatorio de Fallos:** Cualquier fallo controlado de caso de uso (`AppResult.Error`), error de I/O, error de sensor o degradación a fallback (almacenamiento privado, omisión de GPS) debe registrarse activamente mediante `CrashReporter` (`recordException` o `log`) para garantizar observabilidad proactiva en producción.
- **Gestión Segura de Secretos y Cero Credenciales en Git:** Queda terminantemente prohibido incluir archivos `google-services.json`, `agconnect-services.json`, keystores (`.jks`), credenciales o claves privadas en el repositorio. Toda credencial sensible debe gestionarse mediante secretos cifrados en GitHub Actions (`BASE64`).
- **Optimización y Empaquetado de Producción (R8 Full Mode):** Las compilaciones de release deben aplicar optimizaciones agresivas mediante R8 Full Mode (`android.enableR8.fullMode=true`), ofuscación de código y reducción de recursos (`isShrinkResources = true`), emitiendo y preservando el archivo de mapeo (`mapping.txt`) para su verificación y desofuscación en Google Play Console y Huawei AppGallery.
- **Despliegue Multi-Ambiente y Multi-Ecosistema:** Los ambientes (`dev`, `qa`, `prod`) y servicios móviles (`gms`, `hms`) deben estructurarse mediante dimensiones de Product Flavors. El empaquetado de producción para Google Play (`prodGmsRelease`) y Huawei AppGallery (`prodHmsRelease`) y su despliegue automatizado quedan estrictamente condicionados a la ejecución exitosa del 100% de la suite de pruebas unitarias (`testDebugUnitTest`) y verificaciones de estilo (`ktlintCheck`).

---

## Metadatos de Gobernanza
- **Proyecto:** GeoNote Cam (Android)
- **Versión:** 1.4.0
- **Ratificado el:** 2026-09-27
- **Última modificación:** 2026-10-08
- **Estado:** Ratificado con Enmienda de Optimización de Memoria de Bitmaps (Android Vitals) y R8 Full Mode

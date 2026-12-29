# 📐 GeoNote Cam: Arquitectura de Software y Guía Técnica

Bienvenido a la documentación técnica oficial de **GeoNote Cam** (by **Oqaris**). Este documento detalla la arquitectura de software, patrones de diseño, estructura modular, decisiones técnicas, Modelo C4 y flujos de ejecución que gobiernan el desarrollo y la evolución de la aplicación.

---

## 📑 Tabla de Contenidos
1. [Visión General del Producto y Propósito](#-1-visión-general-del-producto-y-propósito)
2. [Patrones Arquitectónicos Fundamentales](#-2-patrones-arquitectónicos-fundamentales)
   - [Clean Architecture (Puertos y Adaptadores)](#clean-architecture-puertos-y-adaptadores)
   - [MVVM Reactivo y Flujo Unidireccional (UDF)](#mvvm-reactivo-y-flujo-unidireccional-udf)
3. [Arquitectura del Sistema: Modelo C4](#-3-arquitectura-del-sistema-modelo-c4)
   - [Nivel 1: Contexto del Sistema (System Context)](#nivel-1-contexto-del-sistema-system-context)
   - [Nivel 2: Contenedores (Containers)](#nivel-2-contenedores-containers)
   - [Nivel 3: Componentes (Components)](#nivel-3-componentes-components)
   - [Nivel 4: Código (Code)](#nivel-4-código-code)
4. [Topología Multimódulo y Grafo de Dependencias](#-4-topología-multimódulo-y-grafo-de-dependencias)
   - [Estructura del Proyecto y Carpetas](#estructura-del-proyecto-y-carpetas)
   - [Convention Plugins (`build-logic`)](#convention-plugins-build-logic)
5. [Flujo de Ejecución: Captura, Estampado y Persistencia](#-5-flujo-de-ejecución-captura-estampado-y-persistencia)
6. [Inmersión Técnica por Capas y Módulos](#-6-inmersión-técnica-por-capas-y-módulos)
   - [Dominio Puro (`:core:model`)](#dominio-puro-coremodel)
   - [Motor de Cámara y Sensores (`:core:camera`)](#motor-de-cámara-y-sensores-corecamera)
   - [Motor de Marca de Agua Vectorial (`:core:watermark`)](#motor-de-marca-de-agua-vectorial-corewatermark)
   - [Geolocalización Resiliente (`:core:location`)](#geolocalización-resiliente-corelocation)
   - [Persistencia Tipada (`:core:datastore`)](#persistencia-tipada-coredatastore)
   - [Almacenamiento y EXIF (`:core:storage`)](#almacenamiento-y-exif-corestorage)
   - [Observabilidad y Configuración Remota (`:core:telemetry`)](#observabilidad-y-configuración-remota-coretelemetry)
   - [Design System y Diseño Adaptativo (`:core:designsystem`)](#design-system-y-diseño-adaptativo-coredesignsystem)
7. [Estrategia Multi-Ambiente (Product Flavors & Signing)](#-7-estrategia-multi-ambiente-product-flavors--signing)
8. [Gobernanza de Calidad: SDD, TDD y CI/CD](#-8-gobernanza-de-calidad-sdd-tdd-y-cicd)

---

## 🎯 1. Visión General del Producto y Propósito

**GeoNote Cam** es una aplicación nativa Android de grado industrial diseñada para operadores de campo, ingenieros civiles, supervisores de obras, peritos de seguros, inspectores técnicos, transportistas y personal de seguridad que necesitan capturar **evidencia fotográfica inmutable y contextualizada**.

La aplicación captura fotografías de alta resolución e incrusta de forma matricial y permanente sobre los píxeles de la imagen metadatos verificables:
- **Fecha y Hora:** Formato personalizable con zona horaria del sistema.
- **Dirección Postal:** Resuelta en tiempo real mediante geocodificación inversa.
- **Coordenadas GPS:** Latitud y longitud con hasta 5 decimales de precisión.
- **Altitud:** Elevación sobre el nivel del mar en metros.
- **Notas de Campo:** Comentarios u observaciones personalizadas del operador.

---

## 🏛️ 2. Patrones Arquitectónicos Fundamentales

### Clean Architecture (Puertos y Adaptadores)

La aplicación sigue estrictamente **Clean Architecture** (Arquitectura Hexagonal). La regla central es la **Regla de Dependencia**: las dependencias de código solo pueden apuntar **hacia adentro**, hacia las políticas de negocio de alto nivel.

<p align="center">
  <img src="../images/clean_architecture_circles.png" alt="Clean Architecture GeoNote Cam" width="95%"/>
</p>

> ✏️ **Diagrama Editable en Draw.io:** [geonotecam_architecture_all.drawio](../diagrams/geonotecam_architecture_all.drawio) *(Pestaña 1: Clean Architecture Canónica • Editable en [app.diagrams.net](https://app.diagrams.net/))*.

```mermaid
graph TD
    subgraph Drivers["Frameworks & Drivers (Exterior)"]
        UI["Jetpack Compose UI"]
        CamDriver["CameraX Hardware"]
        GPSDriver["Location Providers (Fused GMS / HMS / AOSP)"]
        CloudDriver["Cloud Telemetry (Firebase BoM / Huawei AGC)"]
        FSDriver["Android MediaStore / FileSystem"]
        KoinDriver["Koin Inyección de Dependencias"]
    end

    subgraph Adapters["Interface Adapters"]
        VM["ViewModels (StateFlow)"]
        CamRepoImpl["CameraRepositoryImpl"]
        LocRepoImpl["LocationRepositoryImpl"]
        WatermarkImpl["DefaultWatermarkEngine"]
        StorageImpl["PhotoStorageRepositoryImpl"]
        TeleImpl["Telemetry Adapters (Firebase / HMS)"]
    end

    subgraph UseCases["Application / Use Cases"]
        CaptureUC["CaptureAndSavePhotoUseCase"]
        SwitchCamUC["SwitchCameraUseCase"]
        FlashUC["SetFlashModeUseCase"]
        UpdateConfigUC["UpdateWatermarkConfigUseCase"]
    end

    subgraph Domain["Core Domain (:core:model - 100% JVM Puro)"]
        Entities["WatermarkConfig, CapturedPhoto, LocationCoordinates"]
        Ports["CameraRepository, LocationRepository, WatermarkEngine, PhotoStorageRepository, AnalyticsTracker, CrashReporter"]
    end

    UI --> VM
    VM --> CaptureUC
    VM --> SwitchCamUC
    VM --> UpdateConfigUC

    CaptureUC --> Ports
    SwitchCamUC --> Ports
    UpdateConfigUC --> Ports

    CamRepoImpl -.-> Ports
    LocRepoImpl -.-> Ports
    WatermarkImpl -.-> Ports
    StorageImpl -.-> Ports
    TeleImpl -.-> Ports

    CamDriver --> CamRepoImpl
    GPSDriver --> LocRepoImpl
    CloudDriver --> TeleImpl
    FSDriver --> StorageImpl
```

#### Ventajas del Aislamiento de Dominio:
1. **Independencia del Framework:** El núcleo de negocio en `:core:model` no importa paquetes `android.*`, `androidx.*`, ni dependencias de terceros.
2. **Testabilidad Máxima:** Todos los puertos cuentan con implementaciones de prueba en memoria (Fakes en `:core:testing`), permitiendo ejecutar cientos de pruebas unitarias en segundos sin emuladores ni Robolectric.
3. **Mantenibilidad:** Si se reemplaza CameraX o Firebase en el futuro, el dominio y los casos de uso permanecen 100% intactos.

---

### MVVM Reactivo y Flujo Unidireccional (UDF)

La interfaz de usuario está construida con **Jetpack Compose** bajo el patrón **MVI / MVVM Unidireccional (UDF)**:

```mermaid
sequenceDiagram
    autonumber
    actor Usuario
    participant View as Composable (CameraScreen)
    participant VM as CameraViewModel
    participant UC as CaptureAndSavePhotoUseCase
    participant State as StateFlow<CameraUiState>

    Usuario->>View: Toca Botón Disparador (Shutter)
    View->>VM: onCaptureClicked()
    Note over VM: Emite isCapturing = true en StateFlow
    VM->>State: update { it.copy(isCapturing = true) }
    State-->>View: Recomposición reactiva (Muestra spinner en botón)
    VM->>UC: invoke()
    UC-->>VM: AppResult.Success(SavedPhoto)
    VM->>State: update { it.copy(isCapturing = false, lastSavedPhoto = photo) }
    State-->>View: Actualiza miniatura y oculta spinner
```

- **Estado Inmutable:** Toda la pantalla se modela a través de un único `data class UiState` inmutable expuesto como `StateFlow`.
- **Eventos Claros:** La vista no ejecuta lógica de negocio; solo despacha intents/eventos al ViewModel (`onCaptureClicked()`, `onSwitchLens()`, `onToggleFlash()`, `onSetZoomRatio()`).
- **Ciclo de Vida Consciente:** La vista consume el estado mediante `collectAsStateWithLifecycle()` respetando el ciclo de vida de Android.

---

## 🏗️ 3. Arquitectura del Sistema: Modelo C4

El **Modelo C4** (Contexto, Contenedores, Componentes y Código) proporciona una visión arquitectónica en cuatro niveles de granularidad progresiva:

### Nivel 1: Contexto del Sistema (System Context)
Muestra cómo interactúa **GeoNote Cam** con sus usuarios y con los sistemas periféricos y servicios externos:

```mermaid
graph TD
    User["👤 Operador / Inspector de Campo<br><i>[Persona]</i><br>Captura fotografías de evidencia en sitio"]
    
    App["📱 GeoNote Cam<br><i>[Sistema Software / App Android]</i><br>Captura fotos y estampa metadatos GPS, fecha/hora y notas"]

    GPS["🛰️ Constelación Satelital GPS / GNSS<br><i>[Sistema Externo]</i><br>Provee señales satelitales de geolocalización"]
    LocationServices["🌐 Servicios de Ubicación (GMS / HMS / AOSP)<br><i>[API / Sistema Externo]</i><br>Provee ubicación fused (Google / Huawei) y AOSP nativo"]
    MediaStore["📁 Android MediaStore / DCIM<br><i>[Almacenamiento del SO]</i><br>Catálogo público de medios y galería del sistema"]
    CloudTelemetry["☁️ Servicios Cloud de Telemetría (Firebase / Huawei AGC)<br><i>[SaaS Externo]</i><br>Analytics, Crash Reporting y Remote Config"]

    User -->|Opera cámara y configura notas| App
    GPS -->|Señales de radio| App
    App -->|Consulta coordenadas y direcciones| LocationServices
    App -->|Guarda fotos estampadas con EXIF| MediaStore
    App -->|Transmite eventos y parámetros remotos| CloudTelemetry
```

---

### Nivel 2: Contenedores (Containers)
Desglosa los límites ejecutables y de almacenamiento de la solución:

```mermaid
graph TD
    subgraph Device["Dispositivo Móvil Android"]
        AndroidApp["📱 GeoNote Cam APK/AAB<br><i>[Contenedor: Android / Kotlin]</i><br>Ejecuta la UI Compose, orquestación de captura y motor de quemado"]
        ProtoStore["💾 Proto DataStore<br><i>[Contenedor: Archivo Local .pb]</i><br>Almacena WatermarkPreferences tipado y cifrado"]
        MediaStoreFS["🗄️ DCIM/Camera Storage<br><i>[Contenedor: FileSystem / MediaStore]</i><br>Fotografías JPEG estampadas de alta resolución con metadatos EXIF"]
        SensorsHardware["📷 Hardware de Sensores<br><i>[Cámara, Acelerómetro, Magnetómetro]</i>"]
    end

    subgraph Cloud["Servicios Cloud (Google Cloud / Firebase & Huawei AGC)"]
        FBAnalytics["📊 Analytics Cloud<br><i>[Firebase Analytics / HiAnalytics]</i><br>Métricas de uso y eventos de negocio"]
        FBCrash["💥 Crash Reporting Cloud<br><i>[Firebase Crashlytics / AGC Crash]</i><br>Monitoreo de estabilidad y crash reports"]
        FBRC["⚙️ Remote Config Cloud<br><i>[Firebase Remote Config / AGC Config]</i><br>Feature flags y parámetros de configuración en vivo"]
    end

    SensorsHardware -->|Frames y orientación física| AndroidApp
    AndroidApp -->|Lecturas reactivas y escrituras transaccionales| ProtoStore
    AndroidApp -->|Escritura de fotos con EXIF| MediaStoreFS
    AndroidApp -->|Eventos de telemetría| FBAnalytics
    AndroidApp -->|Reportes de excepciones no fatales| FBCrash
    AndroidApp -->|Polling y fetch de configuración en caliente| FBRC
```

---

### Nivel 3: Componentes (Components)
Muestra los componentes internos de la aplicación organizados por capas de Clean Architecture:

```mermaid
graph TD
    subgraph UIComponent["Capa de Presentación (Jetpack Compose)"]
        CamScreen["CameraScreen Composable"]
        CamVM["CameraViewModel"]
        CamState["CameraUiState"]
    end

    subgraph DomainComponent["Capa de Dominio (:core:model & feature:camera:domain)"]
        Orchestrator["CaptureAndSavePhotoUseCase"]
        SwitchLensUC["SwitchCameraUseCase"]
        SetFlashUC["SetFlashModeUseCase"]
        PortsDefinition["Puertos Abstractos:<br>CameraRepository, LocationRepository,<br>WatermarkEngine, PhotoStorageRepository"]
    end

    subgraph InfraComponent["Capa de Infraestructura y Adaptadores (:core:*)"]
        CameraAdapter["CameraXManager & CameraRepositoryImpl"]
        LocAdapter["Location Adapters: Fused GMS / HMS / AOSP & LocationRepositoryImpl"]
        WatermarkAdapter["CanvasWatermarkRenderer & DefaultWatermarkEngine"]
        StorageAdapter["MediaStorePhotoStorageRepositoryImpl"]
        TelemetryAdapter["Telemetry Adapters: Firebase / HMS & RemoteConfigRepositoryImpl"]
    end

    CamScreen -->|Dispara eventos| CamVM
    CamVM -->|Expone StateFlow| CamState
    CamVM -->|Invoca| Orchestrator
    CamVM -->|Invoca| SwitchLensUC
    CamVM -->|Invoca| SetFlashUC

    Orchestrator -->|Depende de| PortsDefinition
    SwitchLensUC -->|Depende de| PortsDefinition
    SetFlashUC -->|Depende de| PortsDefinition

    CameraAdapter -.->|Implementa| PortsDefinition
    LocAdapter -.->|Implementa| PortsDefinition
    WatermarkAdapter -.->|Implementa| PortsDefinition
    StorageAdapter -.->|Implementa| PortsDefinition
    TelemetryAdapter -.->|Implementa| PortsDefinition
```

---

### Nivel 4: Código (Code)
Interacción a nivel de clases e interfaces en la operación crítica `CaptureAndSavePhotoUseCase`:

```mermaid
classDiagram
    class CaptureAndSavePhotoUseCase {
        -cameraRepository: CameraRepository
        -locationRepository: LocationRepository
        -settingsRepository: SettingsRepository
        -watermarkEngine: WatermarkEngine
        -storageRepository: PhotoStorageRepository
        -analyticsTracker: AnalyticsTracker
        -dispatchers: CoroutineDispatchers
        +invoke(): AppResult~SavedPhoto~
    }

    class CameraRepository {
        <<interface>>
        +capturePhoto(): AppResult~CapturedPhoto~
        +switchCamera(targetLens): AppResult~LensFacing~
        +setFlashMode(targetFlash): AppResult~FlashMode~
        +setZoomRatio(ratio): AppResult~Unit~
    }

    class WatermarkEngine {
        <<interface>>
        +renderWatermark(photo, metadata, config): AppResult~WatermarkedPhoto~
    }

    class LocationRepository {
        <<interface>>
        +getCurrentCoordinates(): AppResult~LocationCoordinates~
        +resolveAddress(coords): AppResult~LocationAddress~
        +isLocationServicesEnabled(): Boolean
    }

    class PhotoStorageRepository {
        <<interface>>
        +savePhoto(photo, metadata): AppResult~SavedPhoto~
    }

    CaptureAndSavePhotoUseCase ..> CameraRepository
    CaptureAndSavePhotoUseCase ..> WatermarkEngine
    CaptureAndSavePhotoUseCase ..> LocationRepository
    CaptureAndSavePhotoUseCase ..> PhotoStorageRepository
```

---

## 📦 4. Topología Multimódulo y Grafo de Dependencias

El proyecto está organizado en **11 módulos** altamente cohesionados y desacoplados para optimizar el tiempo de compilación y permitir trabajo en paralelo.

<p align="center">
  <img src="../images/multimodule_layers.png" alt="Multi-module Architecture GeoNote Cam" width="95%"/>
</p>

> ✏️ **Diagrama Editable en Draw.io:** [geonotecam_architecture_all.drawio](../diagrams/geonotecam_architecture_all.drawio) *(Pestaña 2: Topología Multimódulo • Editable en [app.diagrams.net](https://app.diagrams.net/))*.

#### Desglose de Capas y Responsabilidades Modulares
- **1. Nivel Orquestador (`:app` - Composition Root):**
  - **Inicialización Unificada con Koin DSL:** Punto único de inyección de dependencias (`appModule`, `cameraModule`, `settingsModule`, `galleryModule`, `coreModules`).
  - **Navegación Central (`MainActivity` & `NavHost`):** Define el grafo de pantallas Compose desacopladas.
  - **Dimensiones de Sabores:** Dos dimensiones ortogonales configuradas en `build-logic`: `environment` (`dev`, `qa`, `prod`) y `services` (`gms`, `hms`), generando 6 variantes combinadas para Google Play Store (`prodGmsRelease`) y Huawei AppGallery (`prodHmsRelease`).
- **2. Nivel de Características (`:feature:*`):**
  - `:feature:camera`: Captura fotográfica, controles de cámara, visor en vivo y orquestador `CaptureAndSavePhotoUseCase`.
  - `:feature:settings`: Configuración visual de la marca de agua, preferencias y mutaciones reactivas.
  - `:feature:gallery`: Previsualización inmersiva, ficha de metadatos y eliminación segura de fotos.
  - **Regla de Aislamiento:** Las features **nunca se conocen ni dependen entre sí**; solo conocen a `:core:model` y sus adaptadores inyectados.
- **3. Nivel de Dominio Universal e Infraestructura (`:core:*`):**
  - **`:core:model` (Corazón del Sistema):** 100% Kotlin JVM puro (sin Android SDK). Contiene todas las entidades de negocio (`CapturedPhoto`, `WatermarkConfig`, `LocationCoordinates`) y los puertos abstractos (`CameraRepository`, `LocationRepository`, `WatermarkEngine`, `PhotoStorageRepository`, `AnalyticsTracker`).
  - **Adaptadores de Hardware:** `:core:camera` (CameraX), `:core:location` (Cascada Fused GMS $\rightarrow$ Fused HMS $\rightarrow$ AOSP + Geocoder), `:core:watermark` (Canvas/Paint sobre Bitmap), `:core:storage` (MediaStore Scoped Storage + EXIF).
  - **Persistencia y Cloud:** `:core:datastore` (Proto DataStore con esquemas `.proto`), `:core:telemetry` (Soporte Dual: Firebase Analytics/Crashlytics/Remote Config en GMS y Huawei HiAnalytics/AGC Crash & Remote Config en HMS).
  - **Diseño y Base Transversal:** `:core:designsystem` (Tokens Material 3, `GeoNoteCamTheme`), `:core:ui` (componentes transversales), `:core:common` (`AppResult<T>`, Dispatchers) y `:core:testing` (Fakes de todos los puertos).
- **4. Nivel de Gobierno y Convenciones (`build-logic`):**
  - Plugins Gradle reutilizables en Kotlin DSL (`geonotecam.android.application`, `geonotecam.android.feature`, `geonotecam.android.library`, `geonotecam.android.library.services`, `geonotecam.android.library.compose`, `geonotecam.jvm.library`) que estandarizan compilación, linter ktlint y dependencias.

### Estructura del Proyecto y Carpetas

```text
geonotecam/
├── build-logic/                    # Convention Plugins Gradle en Kotlin DSL (geonotecam.android.*)
│   └── convention/
│       ├── build.gradle.kts
│       └── src/main/kotlin/
│           ├── AndroidApplicationConventionPlugin.kt
│           ├── AndroidApplicationComposeConventionPlugin.kt
│           ├── AndroidLibraryConventionPlugin.kt
│           ├── AndroidLibraryServicesConventionPlugin.kt
│           ├── AndroidLibraryComposeConventionPlugin.kt
│           ├── AndroidFeatureConventionPlugin.kt
│           ├── AndroidKoinConventionPlugin.kt
│           └── extensions/
├── app/                            # Composition Root (GeoNoteCamApplication, MainActivity, NavGraph, Koin)
│   └── src/main/kotlin/com/oqaris/geonotecam/app/
├── core/
│   ├── model/                      # Entidades, Value Objects y TODOS los Puertos (100% JVM puro)
│   │   └── src/main/kotlin/com/oqaris/geonotecam/core/model/
│   ├── common/                     # AppResult, CoroutineDispatchers, Extensiones utilitarias
│   ├── designsystem/               # Tokens M3, GeoNoteCamTheme, tipografía y componentes UI
│   ├── camera/                     # Adaptador CameraX y sensor físico de orientación
│   ├── watermark/                  # Adaptador Canvas y Paint sobre Bitmaps en segundo plano
│   ├── location/                   # Adaptador Cascada Fused GMS / Fused HMS / AOSP + Geocoder
│   ├── datastore/                  # Adaptador Jetpack Proto DataStore (.proto schemas)
│   ├── storage/                    # Adaptador MediaStore (DCIM/Camera) y metadatos EXIF
│   ├── telemetry/                  # Adaptadores Telemetría Dual GMS (Firebase) y HMS (Huawei AGC)
│   └── testing/                    # Test Doubles en memoria (Fakes) y Dispatchers de prueba
├── feature/
│   ├── settings/                   # Preferencias de marca de agua
│   │   ├── domain/                 # GetWatermarkConfigUseCase, UpdateWatermarkConfigUseCase
│   │   └── presentation/           # SettingsScreen, SettingsViewModel, SettingsUiState
│   ├── camera/                     # Visor en vivo, controles reactivos y captura
│   │   ├── domain/                 # CaptureAndSavePhotoUseCase, SwitchCameraUseCase, SetFlashModeUseCase
│   │   └── presentation/           # CameraScreen, CameraViewModel, CameraUiState
│   └── gallery/                    # Previsualización inmersiva, ficha técnica y borrado
│       ├── domain/                 # GetPhotoDetailsUseCase, DeletePhotoUseCase
│       └── presentation/           # PhotoPreviewScreen, PhotoPreviewViewModel, PhotoPreviewUiState
├── .github/workflows/              # Pipelines automatizados CI/CD (ci, release-qa, release-prod, release-huawei)
├── specs/                          # Especificaciones formales SDD numeradas secuencialmente (001 a 009)
└── docs/
    ├── architecture/               # Guía técnica profunda y especificaciones de diseño
    ├── images/                     # Infografías arquitectónicas y diagramas de flujo
    └── constitution.md             # Constitución del Proyecto (10 principios innegociables)
```

---

## ⚡ 5. Flujo de Ejecución: Captura, Estampado y Persistencia

El caso de uso orquestador `CaptureAndSavePhotoUseCase` ejecuta una secuencia concurrente y resiliente de 5 etapas:

<p align="center">
  <img src="../images/photo_pipeline_flow.png" alt="Pipeline de Captura y Estampado GeoNote Cam" width="100%"/>
</p>

> ✏️ **Diagrama Editable en Draw.io:** [geonotecam_architecture_all.drawio](../diagrams/geonotecam_architecture_all.drawio) *(Pestaña 3: Pipeline Asíncrono de Captura • Editable en [app.diagrams.net](https://app.diagrams.net/))*.

```mermaid
sequenceDiagram
    autonumber
    actor Usuario
    participant Screen as CameraScreen
    participant VM as CameraViewModel
    participant UC as CaptureAndSavePhotoUseCase
    participant CamRepo as CameraRepository (CameraX)
    participant LocRepo as LocationRepository (GPS)
    participant Engine as WatermarkEngine (Canvas)
    participant Storage as PhotoStorageRepository (MediaStore)
    participant Telemetry as AnalyticsTracker

    Usuario->>Screen: Tap Disparador
    Screen->>VM: onCaptureClicked()
    VM->>UC: invoke()
    
    par Captura de Fotografía y Sensores
        UC->>CamRepo: capturePhoto()
        CamRepo-->>UC: CapturedPhoto (JPEG Bytes, Width, Height)
    and Obtención de Coordenadas y Orientación
        UC->>LocRepo: getCurrentCoordinates()
        LocRepo-->>UC: LocationCoordinates (Lat, Lon, Alt)
    end

    opt Si hay red y la dirección postal está habilitada
        UC->>LocRepo: resolveAddress(coordinates)
        LocRepo-->>UC: LocationAddress (Calle, Ciudad, País)
    end

    Note over UC,Engine: En Dispatchers.Default (No bloquea UI)
    UC->>Engine: renderWatermark(photo, metadata, config)
    Engine-->>UC: WatermarkedPhoto (JPEG procesado)

    Note over UC,Storage: En Dispatchers.IO
    UC->>Storage: savePhoto(watermarkedPhoto, metadata)
    Storage-->>UC: SavedPhoto (Content Uri, File Path)

    UC->>Telemetry: trackPhotoCaptured(metadata)
    UC-->>VM: AppResult.Success(SavedPhoto)
    VM-->>Screen: Actualiza UI con la nueva miniatura
```

---

## 🔍 6. Inmersión Técnica por Capas y Módulos

### Dominio Puro (`:core:model`)
- **100% JVM Kotlin puro:** No depende del runtime de Android ni de bibliotecas de terceros.
- **Entidades Inmutables:** `WatermarkConfig`, `LocationCoordinates`, `LocationAddress`, `CameraOrientation`, `WatermarkPosition`, `CapturedPhoto`, `WatermarkedPhoto`, `SavedPhoto`, `RemoteAppConfig`.
- **Puertos de Abstracción:**
  - `CameraRepository`: Control de captura, lentes, flash y zoom.
  - `OrientationSensorPort`: Emisión reactiva del ángulo físico del dispositivo (0°, 90°, 180°, 270°).
  - `LocationRepository`: Obtención de coordenadas y geocodificación inversa.
  - `WatermarkEngine`: Motor de renderizado de marcas de agua sobre mapa de bits.
  - `SettingsRepository`: Lectura y escritura reactiva de preferencias.
  - `PhotoStorageRepository`: Escritura en almacenamiento público/privado y EXIF.
  - `AnalyticsTracker`, `CrashReporter`, `RemoteConfigRepository`: Observabilidad desacoplada.

### Motor de Cámara y Sensores (`:core:camera`)
- **CameraX 1.4+:** Implementa `Preview` e `ImageCapture` optimizados con `CAPTURE_MODE_MINIMIZE_LATENCY`.
- **Rotación sin Recreación:** Los controles y el visor rotan fluidamente usando el sensor acelerómetro/magnetómetro físico sin reiniciar la `Activity` ni cortar el preview de video.
- **Sincronización Bidireccional:** El estado de hardware (lente frontal/trasera, flash apagado/encendido/auto/torch) se refleja de forma estricta y sincronizada en el estado de la UI.
- **Screen Flash para Cámara Frontal:** Overlay composable con fondo blanco y brillo máximo al capturar con lente frontal en condiciones de baja luminosidad.

### Motor de Marca de Agua Vectorial (`:core:watermark`)
- **Renderizado Gráfico con `Canvas` y `Paint`:** Procesa la imagen en `Dispatchers.Default` para evitar tirones de frames (*jank*) en la interfaz.
- **Escalado Proporcional Dinámico:** La tipografía y el contenedor del watermark se calculan en base a la densidad de píxeles y dimensiones reales de la foto capturada (12 MP, 48 MP, etc.).
- **Matemática de Rotación y Alineación (`WatermarkLayoutMath`):** Permite rotar el layout en ángulos ortogonales (0°, 90°, 180°, 270°) y reposicionar el anclaje perceptual en las esquinas de la imagen sin recortar los bordes.

### Geolocalización Resiliente (`:core:location`)
- **Arquitectura en Cascada Resiliente (`LocationRepositoryImpl`):** Consulta en orden determinista:
  1. `FusedLocationProviderClient` (Google Play Services en sabor GMS).
  2. `FusedLocationProviderClient` de Huawei (Location Kit en sabor HMS).
  3. `LocationManager` nativo de Android (AOSP) como fallback universal sin servicios móviles.
- **Geocodificación con Fallback Silencioso:** Si el servicio `android.location.Geocoder` falla o el dispositivo está fuera de línea, la aplicación no lanza una excepción; degrada automáticamente a coordenadas numéricas (Latitud y Longitud) y altitud.
- **Detección de GPS Apagado:** Si el hardware de ubicación está apagado, se presenta un diálogo contextual hacia `Settings.ACTION_LOCATION_SOURCE_SETTINGS` con opción de continuar sin GPS, detectando automáticamente la reactivación al regresar en `ON_RESUME`.

### Persistencia Tipada (`:core:datastore`)
- **Jetpack Proto DataStore:** Esquema tipado definido en [watermark_preferences.proto](../../core/datastore/src/main/proto/watermark_preferences.proto).
- **Inmutabilidad y Concurrencia:** Garantiza lecturas reactivas seguras mediante Kotlin `Flow` y mutaciones transaccionales sin riesgo de corrupción de datos.

### Almacenamiento y EXIF (`:core:storage`)
- **Scoped Storage & MediaStore API:** Registro público de imágenes en `DCIM/Camera` o `Pictures/GeoNoteCam`.
- **Inyección de Metadatos EXIF:** Escribe etiquetas estándar EXIF (`TAG_GPS_LATITUDE`, `TAG_GPS_LONGITUDE`, `TAG_GPS_ALTITUDE`, `TAG_DATETIME_ORIGINAL`) en el archivo físico.
- **Fallback a Almacenamiento Privado:** Si MediaStore falla por falta de espacio o restricciones de sistema, guarda automáticamente en `context.getExternalFilesDir()` y notifica al reportero de fallos.

### Observabilidad y Configuración Remota (`:core:telemetry`)
- **Soporte Dual Desacoplado (GMS & HMS):**
  - **GMS:** `FirebaseAnalytics`, `FirebaseCrashlytics`, `FirebaseRemoteConfig`.
  - **HMS:** `HiAnalytics`, `AGConnectCrash`, `AGConnectConfig`.
- **Repositorio Centralizado (`RemoteConfigRepositoryImpl`):** Gestiona la reactividad con `MutableStateFlow`, valores por defecto tipados (`RemoteConfigDefaults`) y manejo de excepciones de dominio con `TelemetryException`. Consume la abstracción `RemoteConfigDataSource` implementada por `FirebaseRemoteConfigDataSource` o `HmsRemoteConfigDataSource`.
- **Cero Casos de Uso Pasamanos:** `AnalyticsTracker` y `CrashReporter` se inyectan directamente en ViewModels y Casos de Uso que ejecutan operaciones críticas.
- **Segregación Tipada por Módulo:** Cada feature define sus propios eventos en extensiones tipadas (`telemetry/CameraAnalytics.kt`, `telemetry/SettingsAnalytics.kt`, `telemetry/PhotoPreviewAnalytics.kt`).

### Design System y Diseño Adaptativo (`:core:designsystem`)
- **Material Design 3:** Tokens de color claro/oscuro, soporte de Dynamic Color en Android 12+.
- **Diseño Adaptativo con `WindowWidthSizeClass`:** Ajusta automáticamente márgenes, tamaños de botón y disposiciones para teléfonos compactos, dispositivos plegables (*foldables*) y tabletas (*expanded*).

---

## 🏷️ 7. Estrategia Multi-Ambiente (Product Flavors & Signing)

El proyecto cuenta con dos dimensiones ortogonales configuradas en `build-logic`:
- **`environment`:** `dev`, `qa`, `prod`.
- **`services`:** `gms` (Google Mobile Services), `hms` (Huawei Mobile Services).

| Variante | Application ID | Nombre Visible | Propósito | Configuración Cloud |
| :--- | :--- | :--- | :--- | :--- |
| **`devGmsDebug`** | `com.oqaris.geonotecam.dev` | GeoNote Cam (Dev) | Desarrollo diario Google / Emulador | `app/src/dev/google-services.json` |
| **`devHmsDebug`** | `com.oqaris.geonotecam.dev` | GeoNote Cam (Dev) | Desarrollo diario Huawei / Dispositivo HMS | `app/src/dev/agconnect-services.json` |
| **`qaGmsRelease`** | `com.oqaris.geonotecam.qa` | GeoNote Cam (QA) | Pruebas de regresión interna Google | `app/src/qa/google-services.json` |
| **`qaHmsRelease`** | `com.oqaris.geonotecam.qa` | GeoNote Cam (QA) | Pruebas de regresión interna Huawei | `app/src/qa/agconnect-services.json` |
| **`prodGmsRelease`**| `com.oqaris.geonotecam` | GeoNote Cam | Release oficial para Google Play Store | `app/src/prod/google-services.json` |
| **`prodHmsRelease`**| `com.oqaris.geonotecam` | GeoNote Cam | Release oficial para Huawei AppGallery | `app/src/prod/agconnect-services.json` |

### Firma Segura y Cero Secretos en Git
- Las credenciales de firma (`release.keystore`, contraseñas y claves de alias) y los archivos de producción `google-services.json` y `agconnect-services.json` **no se almacenan en el repositorio**.
- Se inyectan en tiempo de ejecución en los runners de GitHub Actions mediante secretos cifrados en formato Base64.

---

## 🛡️ 8. Gobernanza de Calidad: SDD, TDD y CI/CD

### Desarrollo Guiado por Especificación (SDD)
El proyecto implementa el ciclo estricto **Spec-Driven Development**:
1. **Especificación Formal (`specs/NNN-<feature>/spec.md`):** Requisitos funcionales en sintaxis **EARS** (*Easy Approach to Requirements Syntax*) y criterios de aceptación en formato **Gherkin** (*Given-When-Then*).
2. **Plan Técnico (`plan.md`):** Diseño de interfaces, DTOs y alternativas descartadas.
3. **Tareas Atómicas TDD (`tasks.md`):** Tareas individuales menores a 30 minutos con criterio verificable `"Hecho cuando:"`.

### Suite de Comandos de Verificación
```powershell
# Ejecutar la suite completa de pruebas unitarias
./gradlew testDebugUnitTest

# Compilar desarrollo para ambos ecosistemas
./gradlew assembleDevGmsDebug assembleDevHmsDebug

# Verificación de linter y formato de código (ktlint)
./gradlew ktlintCheck
./gradlew ktlintFormat

# Auditoría de cumplimiento SDD
python .agents/skills/sdd-workflow/scripts/validate_sdd.py
python .agents/skills/sdd-workflow/scripts/status_sdd.py
```

### Pipelines CI/CD (GitHub Actions)
- **`ci.yml`:** Se ejecuta en cada Push y Pull Request hacia `main`/`develop`. Ejecuta `ktlintCheck`, compila y corre el 100% de los tests unitarios (`testDebugUnitTest`), y ensambla ambos APKs de desarrollo (`assembleDevGmsDebug assembleDevHmsDebug`).
- **`release-qa.yml`:** Compila los APKs de QA firmados para Google y Huawei (`assembleQaGmsRelease assembleQaHmsRelease`) y genera artefactos descargables.
- **`release-prod.yml`:** Compila el Android App Bundle de producción (`bundleProdGmsRelease`), valida tests y publica automáticamente en Google Play Store vía la **Google Play Developer API**.
- **`release-huawei.yml`:** Compila el APK y AAB de producción para Huawei (`assembleProdHmsRelease bundleProdHmsRelease`), valida tests y exporta artefactos para **Huawei AppGallery**.

---

## 🏆 9. Modelo de Calidad del Software (Norma ISO/IEC 25010)

La arquitectura de **GeoNote Cam** satisface formalmente las 8 características de calidad de producto de software definidas por la norma internacional **ISO/IEC 25010**:

| Característica ISO/IEC 25010 | Subcaracterísticas Clave | Implementación en GeoNote Cam |
| :--- | :--- | :--- |
| **1. Adecuación Funcional** | Completitud, corrección y pertinencia funcional | Captura fotográfica con estampado de fecha/hora, dirección geocodificada, coordenadas GPS desglosadas, altitud y notas personalizadas. |
| **2. Eficiencia de Desempeño** | Comportamiento temporal y uso de recursos | **Cero bloqueo en UI:** Hilo principal a 60/120 FPS fluidos; procesamiento gráfico matricial en `Dispatchers.Default`; I/O, geocodificación y MediaStore en `Dispatchers.IO`. |
| **3. Compatibilidad** | Coexistencia e interoperabilidad | Soporte desde `minSdk 26` (Android 8.0) hasta `targetSdk 36` (Android 16), coexistiendo armónicamente con servicios de hardware (CameraX), Google Play Services (GMS) y Huawei Mobile Services (HMS). |
| **4. Usabilidad** | Operabilidad, estética de UI y protección contra errores | Material Design 3 con temas Claro/Oscuro/Sistema, feedback háptico en captura y rotación física ininterrumpida de controles (0°, 90°, 180°, 270°). |
| **5. Fiabilidad** | Disponibilidad, tolerancia a fallos y recuperabilidad | **Resiliencia extrema:** Degradación silenciosa a Lat/Lon si el Geocoder falla o está offline; fallback automático a almacenamiento privado si MediaStore no responde; captura de crashes vía Crash Reporter (Firebase Crashlytics en GMS / AGC Crash en HMS). |
| **6. Seguridad** | Integridad, confidencialidad y no repudio | Estampado matricial indeleble sobre los píxeles del Bitmap en segundo plano (imposible de manipular mediante edición de metadatos superficiales). Cero secretos en repositorios (inyección Base64 en CI/CD). |
| **7. Mantenibilidad** | Modularidad, reusabilidad, analizabilidad, modificabilidad y testabilidad | **Clean Architecture con 11 módulos Gradle:** Dominio puro en `:core:model` (100% JVM sin Android SDK); inversión de dependencias con Puertos abstractos y Koin DSL; plugins de convención reutilizables (incluyendo `geonotecam.android.library.services`); 100% de tests unitarios pasando en verde con Fakes en memoria y Turbine. |
| **8. Portabilidad** | Adaptabilidad y facilidad de instalación | `WatermarkLayoutMath` vectorial que escala dinámicamente según la resolución física del sensor (12 MP, 48 MP, 108 MP) y distribución modular en AAB optimizado por R8 para Google Play Store y Huawei AppGallery. |


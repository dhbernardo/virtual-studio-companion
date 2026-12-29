# Plan Técnico: 002-cloud-telemetry-remote-config

## 1. Arquitectura y Árbol de Componentes Multi-Ecosistema

El módulo `:core:telemetry` se configura como una biblioteca Android (`geonotecam.android.library`) que actúa como **Adaptador de Infraestructura Periférico**. Implementa los puertos abstractos definidos en `:core:model` (`AnalyticsTracker`, `CrashReporter` y `RemoteConfigRepository`) segregando los ecosistemas Google (GMS) y Huawei (HMS) mediante la dimensión de flavor `services` (`gms` y `hms`).

```text
core/
├── model/src/main/kotlin/com/oqaris/geonotecam/core/model/
│   └── TelemetryError.kt                                     # TelemetryError + TelemetryException
└── telemetry/
    ├── build.gradle.kts                                      # Flavor dimension 'services': gms & hms
    └── src/
        ├── main/
        │   ├── AndroidManifest.xml                           # Descriptor del módulo
        │   └── kotlin/com/oqaris/geonotecam/core/telemetry/  # Código agnóstico común (DRY y Clean Architecture)
        │       ├── config/
        │       │   ├── RemoteConfigDefaults.kt               # Claves y valores default in-memory compartidos
        │       │   ├── RemoteConfigDataSource.kt             # Puerto de infraestructura para los sabores
        │       │   └── RemoteConfigRepositoryImpl.kt         # Repositorio único con StateFlow y RemoteAppConfig
        │       └── util/
        │           └── TelemetryExtensions.kt                # Mapeo Map<String, Any> a Bundle de Android
        ├── gms/
        │   └── kotlin/com/oqaris/geonotecam/core/telemetry/  # Exclusivo GMS (Firebase)
        │       ├── analytics/
        │       │   ├── FirebaseAnalyticsTracker.kt           # AnalyticsTracker sobre FirebaseAnalyticsClient
        │       │   └── client/
        │       │       ├── FirebaseAnalyticsClient.kt        # Interfaz de abstracción para testing JVM
        │       │       └── DefaultFirebaseAnalyticsClient.kt # Delegado a FirebaseAnalytics real
        │       ├── crashlytics/
        │       │   ├── FirebaseCrashReporter.kt              # CrashReporter sobre FirebaseCrashClient
        │       │   └── client/
        │       │       ├── FirebaseCrashClient.kt            # Interfaz de abstracción para testing JVM
        │       │       └── DefaultFirebaseCrashClient.kt     # Delegado a FirebaseCrashlytics real
        │       ├── config/
        │       │   ├── FirebaseRemoteConfigDataSource.kt     # Implementación de RemoteConfigDataSource para GMS
        │       │   └── client/
        │       │       ├── FirebaseRemoteConfigClient.kt     # Interfaz de abstracción para testing JVM
        │       │       └── DefaultFirebaseRemoteConfigClient.kt # Delegado a FirebaseRemoteConfig real
        │       └── di/
        │           └── TelemetryModule.kt                    # telemetryModule de Koin para GMS
        ├── hms/
        │   └── kotlin/com/oqaris/geonotecam/core/telemetry/  # Exclusivo HMS (Huawei AGC / HiAnalytics)
        │       ├── analytics/
        │       │   ├── HmsAnalyticsTracker.kt                # AnalyticsTracker sobre HiAnalyticsClient
        │       │   └── client/
        │       │       ├── HiAnalyticsClient.kt              # Interfaz de abstracción para testing JVM
        │       │       └── DefaultHiAnalyticsClient.kt       # Delegado a HiAnalyticsInstance real
        │       ├── crashlytics/
        │       │   ├── HmsCrashReporter.kt                   # CrashReporter sobre AgcCrashClient
        │       │   └── client/
        │       │       ├── AgcCrashClient.kt                 # Interfaz de abstracción para testing JVM
        │       │       └── DefaultAgcCrashClient.kt          # Delegado a AGConnectCrash real
        │       ├── config/
        │       │   ├── HmsRemoteConfigDataSource.kt          # Implementación de RemoteConfigDataSource para HMS
        │       │   └── client/
        │       │       ├── AgcRemoteConfigClient.kt          # Interfaz de abstracción para testing JVM
        │       │       └── DefaultAgcRemoteConfigClient.kt   # Delegado a AGConnectConfig real
        │       └── di/
        │           └── TelemetryModule.kt                    # telemetryModule de Koin para HMS
        └── test/kotlin/com/oqaris/geonotecam/core/telemetry/
            ├── config/
            │   └── RemoteConfigRepositoryImplTest.kt
            └── util/
                └── TelemetryExtensionsTest.kt
        ├── testGms/kotlin/com/oqaris/geonotecam/core/telemetry/
        │   ├── analytics/
        │   │   └── FirebaseAnalyticsTrackerTest.kt
        │   ├── crashlytics/
        │   │   └── FirebaseCrashReporterTest.kt
        │   ├── config/
        │   │   └── FirebaseRemoteConfigDataSourceTest.kt
        │   └── di/
        │       └── GmsTelemetryModuleTest.kt
        └── testHms/kotlin/com/oqaris/geonotecam/core/telemetry/
            ├── analytics/
            │   └── HmsAnalyticsTrackerTest.kt
            ├── crashlytics/
            │   └── HmsCrashReporterTest.kt
            ├── config/
            │   └── HmsRemoteConfigDataSourceTest.kt
            └── di/
                └── HmsTelemetryModuleTest.kt
```

---

## 2. Mapeo de Componentes y Cobertura de Requisitos

| Componente | Capa Arquitectónica | Requisitos Cubiertos | Responsabilidad Principal |
|---|---|---|---|
| `RemoteConfigDefaults.kt` | Común (`src/main`) | `RF-005`, `RF-013` | Única fuente de verdad para claves y valores por defecto de Remote Config. |
| `RemoteConfigDataSource.kt` | Común (`src/main`) | `RF-015` | Puerto de infraestructura que desacopla el repositorio de la tecnología de nube. |
| `RemoteConfigRepositoryImpl.kt` | Común (`src/main`) | `RF-004`, `RF-005`, `RF-007`, `RF-012`, `RF-015`, `RF-016` | Gestión única de StateFlow, mapeo a RemoteAppConfig, coerción y manejo de TelemetryException. |
| `TelemetryExtensions.kt` | Común (`src/main`) | `RF-002`, `RF-010`, `RF-013` | Extensión `Map<String, Any>.toBundle()` compartida y probada unitariamente. |
| `FirebaseAnalyticsTracker.kt` | Infraestructura (GMS) | `RF-001`, `RF-002`, `RF-014` | Adaptador AnalyticsTracker sobre `FirebaseAnalyticsClient`. |
| `FirebaseAnalyticsClient.kt` / `DefaultFirebaseAnalyticsClient.kt` | Infraestructura (GMS `client/`) | `RF-014` | Contrato e implementación de delegación a `FirebaseAnalytics` en archivos dedicados. |
| `FirebaseCrashReporter.kt` | Infraestructura (GMS) | `RF-001`, `RF-003`, `RF-014` | Adaptador CrashReporter sobre `FirebaseCrashClient`. |
| `FirebaseCrashClient.kt` / `DefaultFirebaseCrashClient.kt` | Infraestructura (GMS `client/`) | `RF-014` | Contrato e implementación de delegación a `FirebaseCrashlytics` en archivos dedicados. |
| `FirebaseRemoteConfigDataSource.kt` | Infraestructura (GMS) | `RF-004`, `RF-014`, `RF-015` | Adaptador `RemoteConfigDataSource` sobre `FirebaseRemoteConfigClient`. |
| `FirebaseRemoteConfigClient.kt` / `DefaultFirebaseRemoteConfigClient.kt` | Infraestructura (GMS `client/`) | `RF-014` | Contrato e implementación de delegación a `FirebaseRemoteConfig` en archivos dedicados. |
| `HmsAnalyticsTracker.kt` | Infraestructura (HMS) | `RF-001`, `RF-010`, `RF-013` | Adaptador AnalyticsTracker sobre `HiAnalyticsClient`. |
| `HiAnalyticsClient.kt` / `DefaultHiAnalyticsClient.kt` | Infraestructura (HMS `client/`) | `RF-010`, `RF-013` | Contrato e implementación de delegación a `HiAnalyticsInstance` en archivos dedicados. |
| `HmsCrashReporter.kt` | Infraestructura (HMS) | `RF-001`, `RF-011`, `RF-013` | Adaptador CrashReporter sobre `AgcCrashClient`. |
| `AgcCrashClient.kt` / `DefaultAgcCrashClient.kt` | Infraestructura (HMS `client/`) | `RF-011`, `RF-013` | Contrato e implementación de delegación a `AGConnectCrash` en archivos dedicados. |
| `HmsRemoteConfigDataSource.kt` | Infraestructura (HMS) | `RF-012`, `RF-013`, `RF-015` | Adaptador `RemoteConfigDataSource` sobre `AgcRemoteConfigClient`. |
| `AgcRemoteConfigClient.kt` / `DefaultAgcRemoteConfigClient.kt` | Infraestructura (HMS `client/`) | `RF-012`, `RF-013` | Contrato e implementación de delegación a `AGConnectConfig` en archivos dedicados. |
| `TelemetryModule.kt` (GMS / HMS) | Inyección de Dependencias | `RF-008`, `RF-014`, `RF-015` | Registro homogéneo de clientes, RemoteConfigDataSource y RemoteConfigRepositoryImpl. |
| `app/src/<flavor>/google-services.json` | Configuración GMS | `RF-006` | Aislamiento de datos de Firebase entre `dev`, `qa` y `prod`. |
| `app/src/<flavor>/agconnect-services.json` | Configuración HMS | `RF-006` | Aislamiento de datos de AppGallery Connect entre `dev`, `qa` y `prod`. |

---

## 3. Contratos de Implementación e Interfaces

### Adaptadores HMS

#### Adaptador de Analítica HMS (`HmsAnalyticsTracker.kt`)
```kotlin
package com.oqaris.geonotecam.core.telemetry.analytics

import android.os.Bundle
import com.huawei.hms.analytics.HiAnalyticsInstance
import com.oqaris.geonotecam.core.model.repository.AnalyticsTracker

class HmsAnalyticsTracker(
    private val hiAnalytics: HiAnalyticsInstance
) : AnalyticsTracker {

    override fun trackEvent(name: String, params: Map<String, Any>) {
        val bundle = Bundle().apply {
            params.forEach { (key, value) ->
                when (value) {
                    is String -> putString(key, value)
                    is Int -> putInt(key, value)
                    is Long -> putLong(key, value)
                    is Double -> putDouble(key, value)
                    is Boolean -> putBoolean(key, value)
                    else -> putString(key, value.toString())
                }
            }
        }
        hiAnalytics.onEvent(name, bundle)
    }

    override fun setUserProperty(name: String, value: String) {
        hiAnalytics.setUserProfile(name, value)
    }
}
```

#### Adaptador de Crash Reporting HMS (`HmsCrashReporter.kt`)
```kotlin
package com.oqaris.geonotecam.core.telemetry.crashlytics

import com.huawei.agconnect.crash.AGConnectCrash
import com.oqaris.geonotecam.core.model.repository.CrashReporter

class HmsCrashReporter(
    private val agcCrash: AGConnectCrash
) : CrashReporter {

    override fun recordException(throwable: Throwable, message: String?) {
        message?.let { agcCrash.log(it) }
        agcCrash.recordException(throwable)
    }

    override fun setCustomKey(key: String, value: String) {
        agcCrash.setCustomKey(key, value)
    }

    override fun log(message: String) {
        agcCrash.log(message)
    }
}
```

#### Adaptador de Configuración Remota HMS (`HmsRemoteConfigRepository.kt`)
```kotlin
package com.oqaris.geonotecam.core.telemetry.config

import com.huawei.agconnect.remoteconfig.AGConnectConfig
import com.oqaris.geonotecam.core.common.result.AppResult
import com.oqaris.geonotecam.core.model.RemoteAppConfig
import com.oqaris.geonotecam.core.model.repository.RemoteConfigRepository
import kotlinx.coroutines.flow.Flow
import kotlinx.coroutines.flow.MutableStateFlow
import kotlinx.coroutines.flow.asStateFlow
import kotlinx.coroutines.tasks.await

class HmsRemoteConfigRepository(
    private val agcConfig: AGConnectConfig
) : RemoteConfigRepository {

    private val _configFlow = MutableStateFlow(buildCurrentConfig())

    override suspend fun fetchAndActivate(): AppResult<Boolean> {
        return try {
            val snapshot = agcConfig.fetch(0).await()
            agcConfig.apply(snapshot)
            _configFlow.value = buildCurrentConfig()
            AppResult.Success(true)
        } catch (e: Exception) {
            AppResult.Error(e, "Error al sincronizar Huawei Remote Config")
        }
    }

    override fun getRemoteConfig(): RemoteAppConfig = _configFlow.value

    override fun observeRemoteConfig(): Flow<RemoteAppConfig> = _configFlow.asStateFlow()

    private fun buildCurrentConfig(): RemoteAppConfig {
        return RemoteAppConfig(
            isAltitudeEnabledDefault = agcConfig.getValueAsBoolean(KEY_IS_ALTITUDE_DEFAULT) ?: true,
            maxCustomNoteLength = (agcConfig.getValueAsLong(KEY_MAX_NOTE_LENGTH)?.toInt() ?: 100).coerceAtLeast(10),
            defaultCustomNote = agcConfig.getValueAsString(KEY_DEFAULT_NOTE) ?: "",
            minSupportedVersionCode = agcConfig.getValueAsLong(KEY_MIN_VERSION)?.toInt() ?: 1,
            isHighAccuracyLocationEnabled = agcConfig.getValueAsBoolean(KEY_HIGH_ACCURACY_LOCATION) ?: true
        )
    }

    companion object {
        const val KEY_IS_ALTITUDE_DEFAULT = "is_altitude_enabled_default"
        const val KEY_MAX_NOTE_LENGTH = "max_custom_note_length"
        const val KEY_DEFAULT_NOTE = "default_custom_note"
        const val KEY_MIN_VERSION = "min_supported_version_code"
        const val KEY_HIGH_ACCURACY_LOCATION = "is_high_accuracy_location_enabled"
    }
}
```

---

## 4. Decisiones de Diseño y Alternativas Descartadas

### Decisión 1: Segregación por SourceSets `src/gms` y `src/hms`
- **Opción elegida:** Utilizar la dimensión Gradle `services` con `gms` y `hms` para separar el código y las dependencias de Google y Huawei.
- **Alternativa descartada:** Incluir todas las dependencias juntas en `main` y usar `Class.forName()` o verificaciones de runtime.
- **Justificación técnica:** 
  1. Reduce drásticamente el tamaño del binario final eliminando SDKs innecesarios.
  2. Evita colisiones de dependencias entre Google Play Services y Huawei Mobile Services.
  3. Mantiene la arquitectura limpia y tipada sin reflexión en tiempo de ejecución.
- **Alineación con la Constitución:** Cumple con el Principio 8 (Convention Plugins y Catálogo Centralizado) y Principio 10 (Paridad de Ecosistemas Móviles).

### Decisión 2: Idénticas Claves y Tipos de Remote Config
- **Opción elegida:** Mantener exactamente las mismas claves de Remote Config (`is_altitude_enabled_default`, `max_custom_note_length`, etc.) en Firebase y en AppGallery Connect.
- **Alternativa descartada:** Usar prefijos diferentes (`hms_` vs `gms_`).
- **Justificación técnica:** Permite que los equipos de producto y soporte manejen una sola documentación operativa para ambas plataformas.
- **Alineación con la Constitución:** Cumple con el Principio 10 (Paridad de Ecosistemas Móviles).

### Decisión 3: DRY en `src/main` y Principio de Un Tipo por Archivo en Clientes HMS
- **Opción elegida:** Centralizar constantes de configuración y valores por defecto (`RemoteConfigDefaults.kt`) junto con la extensión de serialización a `Bundle` (`TelemetryExtensions.kt`) en `src/main`. Extraer las interfaces y envoltorios de clientes de Huawei (`client/HiAnalyticsClient.kt`, `client/DefaultHiAnalyticsClient.kt`, etc.) en archivos Kotlin individuales.
- **Alternativa descartada:** Duplicar mapas y constantes en cada flavor y mantener múltiples clases e interfaces apiñadas dentro del mismo archivo adaptador (`HmsCrashReporter.kt`, etc.).
- **Justificación técnica:** 
  1. Elimina duplicación propensa a divergencias en nombres de claves o defaults de negocio.
  2. Cumple el principio de responsabilidad única (SRP) y facilita pruebas unitarias aisladas sin dependencias de SDK de terceros.
  3. Mejora la mantenibilidad y legibilidad del código para herramientas de análisis estático y desarrolladores.
- **Alineación con la Constitución:** Cumple con el Principio 1 (Clean Architecture), Principio 2 (DRY) y Principio 3 (TDD).

### Decisión 4: Paridad Simétrica GMS/HMS, Centralización de Repositorio en `src/main` y Tipado con `TelemetryException`
- **Opción elegida:** 
  1. Centralizar `RemoteConfigRepositoryImpl` en `src/main` desacoplado a través del puerto `RemoteConfigDataSource`.
  2. Implementar envoltorios en `src/gms/.../client/` (`FirebaseAnalyticsClient`, `FirebaseCrashClient`, `FirebaseRemoteConfigClient`) replicando la paridad alcanzada en `src/hms`.
  3. Definir `TelemetryException` en `:core:model` para envolver fallos sin strings literales en los adaptadores.
- **Alternativa descartada:** Mantener implementaciones separadas y duplicadas de `RemoteConfigRepository` en cada sabor, inyectar SDKs crudos de Firebase en GMS y emitir cadenas de error hardcodeadas en español.
- **Justificación técnica:** 
  1. Reduce la duplicación de código en un 90% para la gestión de estado de Remote Config.
  2. Permite testear toda la lógica reactiva en la JVM una sola vez en `src/test/`.
  3. Unifica la convención arquitectónica entre `:core:location` y `:core:telemetry`.
- **Alineación con la Constitución:** Cumple con el Principio 1 (Clean Architecture), Principio 2 (Cero Strings Quemados), Principio 4 (Resiliencia Total) y Principio 10 (Paridad de Ecosistemas).

---

## 5. Estrategia de Pruebas (Test Strategy)

### Pruebas Unitarias en JVM
- **Objetivo:** Validar la transformación de mapas a Bundles en `HmsAnalyticsTracker`, el registro de excepciones y claves en `HmsCrashReporter`, y el mapeo seguro de tipos en `HmsRemoteConfigRepository`.
- **Mocks / Test Doubles:** Mockk para simular las llamadas a `HiAnalyticsInstance`, `AGConnectCrash` y `AGConnectConfig`.
- **Comando:** `./gradlew :core:telemetry:testDebugUnitTest`

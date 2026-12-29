# Plan Técnico: 004-location-geocoding

## 1. Arquitectura y Árbol de Componentes Multi-Proveedor Segregado por Flavors

La funcionalidad sigue estrictamente la arquitectura hexagonal de **Puertos y Adaptadores (Clean Architecture)** y el principio de **Segregación de Flavors (Principio 8 y Principio 10)**.

El contrato del puerto (`LocationRepository`) y los modelos de datos residen en `:core:model` (módulo JVM puro), mientras que el adaptador de infraestructura `:core:location` implementa la dimensión de flavor `services` (`gms` y `hms`):

```text
geonotecam/
├── core/
│   ├── model/src/main/kotlin/com/oqaris/geonotecam/core/model/
│   │   ├── LocationCoordinates.kt                    [Modelo inmutable: lat, lon, altitud, precisión]
│   │   ├── LocationAddress.kt                        [Modelo inmutable: calle, ciudad, país, formattedAddress, isFallback]
│   │   └── LocationError.kt                          [Jerarquía sellada de errores: GpsDisabled, PermissionDenied]
│   ├── location/                                     [:core:location - Adaptador Multi-Proveedor & Geocoder]
│   │   ├── build.gradle.kts                          [flavorDimensions += "services", gmsImplementation, hmsImplementation]
│   │   └── src/
│   │       ├── main/kotlin/com/oqaris/geonotecam/core/location/
│   │       │   ├── repository/
│   │       │   │   └── LocationRepositoryImpl.kt     [Implementación orquestadora del puerto: primary + fallback]
│   │       │   ├── datasource/
│   │       │   │   ├── LocationDataSource.kt         [Contrato interno de fuente de coordenadas]
│   │       │   │   ├── NativeLocationDataSource.kt   [Fallback nativo AOSP LocationManager]
│   │       │   │   ├── GeocoderDataSource.kt         [Adaptador de android.location.Geocoder en Dispatchers.IO]
│   │       │   │   └── LocationAddressCache.kt       [Caché en memoria por proximidad Haversine 50m y TTL 5min]
│   │       │   └── util/
│   │       │       └── LocationFormatter.kt          [Formateo de coordenadas decimales a grados cardinales con i18n]
│   │       ├── gms/kotlin/com/oqaris/geonotecam/core/location/
│   │       │   ├── datasource/
│   │       │   │   ├── FusedLocationDataSource.kt    [Adaptador Google FusedLocationProviderClient (GMS)]
│   │       │   │   └── client/
│   │       │   │       ├── GmsLocationClient.kt      [Contrato de abstracción para testing JVM]
│   │       │   │       └── DefaultGmsLocationClient.kt [Implementación delegada a FusedLocationProviderClient]
│   │       │   └── di/
│   │       │       └── LocationModule.kt             [Módulo Koin GMS: primary = FusedLocation, fallback = Native]
│   │       ├── hms/kotlin/com/oqaris/geonotecam/core/location/
│   │       │   ├── datasource/
│   │       │   │   ├── HmsLocationDataSource.kt      [Adaptador Huawei FusedLocationProviderClient (HMS)]
│   │       │   │   └── client/
│   │       │   │       ├── HmsLocationClient.kt      [Contrato de abstracción para testing JVM]
│   │       │   │       └── DefaultHmsLocationClient.kt [Implementación delegada a Huawei FusedLocationProviderClient]
│   │       │   └── di/
│   │       │       └── LocationModule.kt             [Módulo Koin HMS: primary = HmsLocation, fallback = Native]
│   │       ├── test/kotlin/com/oqaris/geonotecam/core/location/
│   │       │   ├── LocationAddressCacheTest.kt
│   │       │   ├── LocationFormatterTest.kt
│   │       │   ├── datasource/
│   │       │   │   └── NativeLocationDataSourceTest.kt
│   │       │   └── repository/
│   │       │       └── LocationRepositoryImplTest.kt
│   │       ├── testGms/kotlin/com/oqaris/geonotecam/core/location/
│   │       │   ├── datasource/
│   │       │   │   └── FusedLocationDataSourceTest.kt
│   │       │   └── di/
│   │       │       └── GmsLocationModuleTest.kt
│   │       └── testHms/kotlin/com/oqaris/geonotecam/core/location/
│   │           ├── datasource/
│   │           │   └── HmsLocationDataSourceTest.kt
│   │           └── di/
│   │               └── HmsLocationModuleTest.kt
│   └── testing/src/main/kotlin/com/oqaris/geonotecam/core/testing/
│       └── fakes/
│           └── FakeLocationRepository.kt             [Fake en memoria para pruebas de otras especificaciones]
```

---

## 2. Mapeo de Componentes y Cobertura de Requisitos

| Componente / Archivo | Capa Arquitectónica | Requisitos Cubiertos | Responsabilidad Principal |
|---|---|---|---|
| `LocationRepository.kt` | Dominio / Puerto | `RF-001`, `RF-002`, `RF-007` | Define el contrato abstracto para la obtención de coordenadas y resolución de direcciones. |
| `LocationDataSource.kt` | Infraestructura / Contrato (`main`) | `RF-001`, `RF-008`, `RF-009` | Interfaz interna desacoplada para proveedores de coordenadas (`observeCoordinates`, `getCurrentCoordinates`, `isLocationEnabled`). |
| `NativeLocationDataSource.kt` | Infraestructura / Fallback (`main`) | `RF-009`, `RF-010` | Interactúa exclusivamente con `android.location.LocationManager` del sistema operativo (GPS / Network). |
| `FusedLocationDataSource.kt` | Infraestructura / Adaptador (`gms`) | `RF-001`, `RF-010` | Interactúa con `com.google.android.gms.location.FusedLocationProviderClient`. Solo presente en GMS. |
| `HmsLocationDataSource.kt` | Infraestructura / Adaptador (`hms`) | `RF-008`, `RF-010` | Interactúa con `com.huawei.hms.location.FusedLocationProviderClient`. Solo presente en HMS. |
| `GeocoderDataSource.kt` | Infraestructura / Adaptador (`main`) | `RF-002`, `RF-003` | Ejecuta la geocodificación inversa con `android.location.Geocoder` en `Dispatchers.IO`. |
| `LocationAddressCache.kt` | Infraestructura / Cache (`main`) | `RF-004` | Almacena direcciones previas y calcula proximidad geográfica (Haversine 50m, TTL 5min). |
| `LocationFormatter.kt` | Infraestructura / Util (`main`) | `RF-003` | Convierte coordenadas numéricas a texto legible en grados cardinales con soporte bilingüe. |
| `LocationRepositoryImpl.kt` | Infraestructura / Repositorio (`main`) | `RF-001`, `RF-002`, `RF-003`, `RF-004`, `RF-006`, `RF-008`, `RF-009`, `RF-010` | Orquesta la fuente primaria y la fuente de fallback (AOSP), gestiona caché y degradaciones sin conocer clases concretas. |
| `LocationModule.kt` (GMS / HMS) | Inyección de Dependencias | `RF-007`, `RF-010` | Provee la instancia adecuada de Koin según el sabor activo (`FusedLocation` en GMS, `HmsLocation` en HMS). |

---

## 3. Contratos de Comunicación e Interfaces

### Contrato Interno `LocationDataSource` (`src/main`)
```kotlin
package com.oqaris.geonotecam.core.location.datasource

import com.oqaris.geonotecam.core.common.result.AppResult
import com.oqaris.geonotecam.core.model.LocationCoordinates
import kotlinx.coroutines.flow.Flow

interface LocationDataSource {
    fun observeCoordinates(): Flow<LocationCoordinates>
    suspend fun getCurrentCoordinates(): AppResult<LocationCoordinates>
    fun isLocationEnabled(): Boolean
}
```

### Contrato del Repositorio Orquestador (`LocationRepositoryImpl.kt` en `src/main`)
```kotlin
class LocationRepositoryImpl(
    private val primaryLocationDataSource: LocationDataSource,
    private val fallbackLocationDataSource: LocationDataSource? = null,
    private val geocoderDataSource: GeocoderDataSource,
    private val addressCache: LocationAddressCache,
    private val dispatchers: CoroutineDispatchers,
    private val localeProvider: () -> Locale = Locale::getDefault,
) : LocationRepository
```

---

## 4. Decisiones de Diseño y Alternativas Descartadas

### Decisión 1: Segregación Estricta por SourceSets y Zero-Bloat en Binarios
- **Opción elegida:** Utilizar la dimensión Gradle `services` con `gms` y `hms` en `:core:location` para aislar `play-services-location` en `src/gms` y `huawei-location` en `src/hms`.
- **Alternativa descartada:** Colocar ambas dependencias en `src/main` y verificar en runtime.
- **Justificación técnica:** 
  1. **Zero Bloat:** El APK para Google Play Store no contiene ningún byte de Huawei SDK, y el APK para Huawei no contiene Google Play Services.
  2. **Eliminación de Objetos Dummy:** Elimina completamente los parches de "Silent Failure" donde se creaban clientes dummies que tragaban `Throwable`.
  3. **Inversión Pura de Dependencias:** `LocationRepositoryImpl` no conoce clases concretas de ningún proveedor propietario.
- **Alineación con la Constitución:** Cumple con el Principio 1 (Puertos y Adaptadores), Principio 8 (Convention Plugins y Catálogo Centralizado) y Principio 10 (Paridad de Ecosistemas Móviles).

### Decisión 2: Fallback Transparente a `NativeLocationDataSource` (AOSP)
- **Opción elegida:** En cada flavor, Koin inyecta el proveedor nativo del ecosistema como primario (`FusedLocation` o `HmsLocation`) y `NativeLocationDataSource` (`LocationManager` de Android) como secundario de respaldo.
- **Alternativa descartada:** Depender únicamente del proveedor del ecosistema sin respaldo del chip GPS nativo.
- **Justificación técnica:** Asegura que si los servicios de Google o Huawei fallan o están desactualizados en el dispositivo, la cámara sigue obteniendo coordenadas directamente del sistema operativo.
- **Alineación con la Constitución:** Cumple con el Principio 4 (Resiliencia Total).

### Decisión 3: Segregación de Wrappers y Clientes de Ubicación en el Subpaquete `client/`
- **Opción elegida:** Extraer `GmsLocationClient` y `DefaultGmsLocationClient` en archivos individuales dentro de `datasource/client/` en `src/gms`, y `HmsLocationClient` y `DefaultHmsLocationClient` en `datasource/client/` en `src/hms`.
- **Alternativa descartada:** Mantener las interfaces y clientes apiñados dentro del mismo archivo de `FusedLocationDataSource.kt` y `HmsLocationDataSource.kt`.
- **Justificación técnica:** 
  1. Garantiza simetría estructural con el módulo `:core:telemetry` (donde los clientes residen en `client/`).
  2. Cumple con el principio de responsabilidad única (SRP) y alta cohesión (1 tipo por archivo).
  3. Facilita la legibilidad y mantenimiento del código y pruebas unitarias aisladas.
- **Alineación con la Constitución:** Cumple con el Principio 1 (Clean Architecture) y RNF-005 (Alta Cohesión).

---

## 5. Estrategia de Pruebas (Test Strategy)

### Pruebas Unitarias
- `NativeLocationDataSourceTest` (`main`): Verifica el registro de `LocationListener` sobre `LocationManager` y el despacho de coordenadas.
- `FusedLocationDataSourceTest` (`gms`): Verifica la integración con Google Fused Location.
- `HmsLocationDataSourceTest` (`hms`): Verifica la integración con Huawei Location Kit sin hacks de dummy.
- `LocationRepositoryImplTest` (`main`): Verifica la orquestación pura: éxito con primaria, delegación a secundaria ante fallos, y degradación ante excepciones del Geocoder.
- **Comando de ejecución:**
  ```powershell
  ./gradlew :core:location:testDebugUnitTest
  ```

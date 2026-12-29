# Desglose de Tareas: 004-location-geocoding

> **Instrucciones para el Agente:**
> 1. Implementa **una sola tarea a la vez** respetando el orden secuencial de dependencias.
> 2. Aplica **TDD estricto**: redacta primero la prueba que falle (Red) antes de escribir el código de producción (Green).
> 3. Marca con `[x]` el checkbox **únicamente** cuando se cumpla la condición exacta descrita en `Hecho cuando:`.
> 4. **Pausa obligatoria:** Muestra la evidencia de los tests ejecutados y detente para confirmación del usuario antes de iniciar la siguiente tarea.

---

## Fase 1: Modelos de Dominio en `:core:model` y Puerto en `:core:location` (TDD)

- [x] **T01: Incorporación y validación de `LocationError`, `LocationAddress` y contrato `LocationRepository` en `:core:model`**  
  *Requisitos cubiertos:* `RF-001`, `RF-002`, `RF-003`, `RF-007`, Principio 1 (Aislamiento Estricto de Dominio)  
  *Hecho cuando:* Se ejecute `./gradlew :core:model:test` validando la inmutabilidad de `LocationAddress` con `isFallback` y `LocationError`, y se verifique el puerto abstracto `LocationRepository` en `:core:model` sin dependencias de Android.  
  *Archivos afectados:* `core/model/src/main/kotlin/com/oqaris/geonotecam/core/model/LocationError.kt`, `core/model/src/main/kotlin/com/oqaris/geonotecam/core/model/LocationAddress.kt`, `core/model/src/main/kotlin/com/oqaris/geonotecam/core/model/repository/LocationRepository.kt`, `core/model/src/test/kotlin/com/oqaris/geonotecam/core/model/LocationModelTest.kt`

---

## Fase 2: Configuración del Módulo `:core:location` y Utilidades Puras

- [x] **T02: Configuración del módulo Android Library `:core:location`**  
  *Requisitos cubiertos:* `RF-001`, Principio 6 (Dependencias mínimas y Koin DSL)  
  *Hecho cuando:* Se incluya `:core:location` en `settings.gradle.kts` con el plugin de convención `geonotecam.android.library` y dependencias de Google Play Services Location, y `./gradlew :core:location:assembleDebug` compile exitosamente.  
  *Archivos afectados:* `settings.gradle.kts`, `core/location/build.gradle.kts`, `core/location/src/main/AndroidManifest.xml`

- [x] **T03: Implementación con TDD del formateador cardinal de coordenadas `LocationFormatter`**  
  *Requisitos cubiertos:* `RF-003` (Degradación Resiliente a Coordenadas)  
  *Hecho cuando:* Se ejecute `./gradlew :core:location:testDebugUnitTest --tests "com.oqaris.geonotecam.core.location.LocationFormatterTest"` pasando en verde con pruebas de conversión decimal a grados cardinales (ej. `-12.0464` a `12.0464° S`).  
  *Archivos afectados:* `core/location/src/main/kotlin/com/oqaris/geonotecam/core/location/util/LocationFormatter.kt`, `core/location/src/test/kotlin/com/oqaris/geonotecam/core/location/LocationFormatterTest.kt`

---

## Fase 3: Algoritmos de Caché y Proximidad Geográfica

- [x] **T04: Implementación con TDD de la memoria caché de direcciones `LocationAddressCache`**  
  *Requisitos cubiertos:* `RF-004` (Caché por Proximidad 50 m y TTL 5 min)  
  *Hecho cuando:* Se ejecute `./gradlew :core:location:testDebugUnitTest --tests "com.oqaris.geonotecam.core.location.LocationAddressCacheTest"` pasando al 100% en verde con aserciones de cálculo de distancia Haversine, aciertos de caché por cercanía y desalojo por tiempo de vida.  
  *Archivos afectados:* `core/location/src/main/kotlin/com/oqaris/geonotecam/core/location/datasource/LocationAddressCache.kt`, `core/location/src/test/kotlin/com/oqaris/geonotecam/core/location/LocationAddressCacheTest.kt`

---

## Fase 4: Fuentes de Datos y Adaptador con Resiliencia (Fallback)

- [x] **T05: Implementación de las fuentes de datos `FusedLocationDataSource` y `GeocoderDataSource`**  
  *Requisitos cubiertos:* `RF-001`, `RF-002`, `RNF-001`, `RNF-002` (Ejecución en `Dispatchers.IO`)  
  *Hecho cuando:* Se compilen las clases interactuando con `FusedLocationProviderClient` y `android.location.Geocoder` ejecutando en `Dispatchers.IO`, y `./gradlew :core:location:assembleDebug` compile sin advertencias.  
  *Archivos afectados:* `core/location/src/main/kotlin/com/oqaris/geonotecam/core/location/datasource/FusedLocationDataSource.kt`, `core/location/src/main/kotlin/com/oqaris/geonotecam/core/location/datasource/GeocoderDataSource.kt`

- [x] **T06: Implementación con TDD de `LocationRepositoryImpl` con orquestación y degradación resiliente**  
  *Requisitos cubiertos:* `RF-001`, `RF-002`, `RF-003`, `RF-006`, Principio 4 (Resiliencia en Geocodificación)  
  *Hecho cuando:* Se ejecute `./gradlew :core:location:testDebugUnitTest --tests "com.oqaris.geonotecam.core.location.LocationRepositoryImplTest"` pasando en verde comprobando que ante una excepción simulada del Geocoder, el repositorio devuelve exitosamente un `LocationAddress` con `isFallback = true` y las coordenadas formateadas.  
  *Archivos afectados:* `core/location/src/main/kotlin/com/oqaris/geonotecam/core/location/repository/LocationRepositoryImpl.kt`, `core/location/src/test/kotlin/com/oqaris/geonotecam/core/location/LocationRepositoryImplTest.kt`

---

## Fase 5: Testing Fakes, Módulo Koin y Cierre de Especificación

- [x] **T07: Implementación de `FakeLocationRepository` en `:core:testing`**  
  *Requisitos cubiertos:* Principio 2 (TDD), Principio 7 (Puertos y Adaptadores)  
  *Hecho cuando:* Se ejecute `./gradlew :core:testing:test` pasando en verde con pruebas unitarias sobre `FakeLocationRepository` para asegurar que simula adecuadamente coordenadas y direcciones en memoria.  
  *Archivos afectados:* `core/testing/src/main/kotlin/com/oqaris/geonotecam/core/testing/fakes/FakeLocationRepository.kt`, `core/testing/src/test/kotlin/com/oqaris/geonotecam/core/testing/fakes/FakeLocationRepositoryTest.kt`

- [x] **T08: Configuración del módulo Koin `LocationModule.kt` y Auditoría de Calidad**  
  *Requisitos cubiertos:* Principio 6 (Koin DSL Puro), Principio 9 (Pipeline CI y Calidad)  
  *Hecho cuando:* Se ejecute `./gradlew :core:location:testDebugUnitTest`, `./gradlew ktlintCheck` pase limpio sin errores de formato y `python .agents/skills/sdd-workflow/scripts/validate_sdd.py` valide la especificación.  
  *Archivos afectados:* `core/location/src/main/kotlin/com/oqaris/geonotecam/core/location/di/LocationModule.kt`, `core/location/src/test/kotlin/com/oqaris/geonotecam/core/location/LocationModuleTest.kt`

---

## Fase 6: Soporte Multi-Proveedor Segregado por Flavors (GMS / HMS / AOSP)

- [x] **T09: Extracción del contrato interno `LocationDataSource` e implementación de `NativeLocationDataSource` (AOSP) en `src/main`**  
  *Requisitos cubiertos:* `RF-009`, Principio 4 (Resiliencia en Geocodificación)  
  *Hecho cuando:* Se defina `LocationDataSource.kt`, se implemente con TDD `NativeLocationDataSource.kt` utilizando `LocationManager`, y `./gradlew :core:location:testDebugUnitTest --tests "com.oqaris.geonotecam.core.location.datasource.NativeLocationDataSourceTest"` pase al 100% en verde.  
  *Archivos afectados:* `core/location/src/main/kotlin/com/oqaris/geonotecam/core/location/datasource/LocationDataSource.kt`, `core/location/src/main/kotlin/com/oqaris/geonotecam/core/location/datasource/NativeLocationDataSource.kt`, `core/location/src/test/kotlin/com/oqaris/geonotecam/core/location/datasource/NativeLocationDataSourceTest.kt`

- [x] **T10: Configuración de flavors `services` en `:core:location` y segregación limpia de `FusedLocationDataSource` (GMS) y `HmsLocationDataSource` (HMS)**  
  *Requisitos cubiertos:* `RF-008`, `RF-010`, Principio 8 (Convention Plugins), Principio 10 (Paridad de Ecosistemas Móviles)  
  *Hecho cuando:* Se declare `flavorDimensions += "services"` en `core/location/build.gradle.kts`, `FusedLocationDataSource.kt` resida en `src/gms`, `HmsLocationDataSource.kt` resida en `src/hms` (sin dummies que silencien excepciones), y ambos compilen y pasen sus respectivos tests unitarios en `./gradlew :core:location:testDebugUnitTest`.  
  *Archivos afectados:* `core/location/build.gradle.kts`, `core/location/src/gms/kotlin/com/oqaris/geonotecam/core/location/datasource/FusedLocationDataSource.kt`, `core/location/src/hms/kotlin/com/oqaris/geonotecam/core/location/datasource/HmsLocationDataSource.kt`

- [x] **T11: Refactorización DIP de `LocationRepositoryImpl` e inyección de `LocationModule` por Flavor (GMS y HMS)**  
  *Requisitos cubiertos:* `RF-001`, `RF-007`, `RF-010`, Principio 1 (Clean Architecture), Principio 6 (Koin DSL Puro)  
  *Hecho cuando:* `LocationRepositoryImpl` dependa únicamente de `LocationDataSource` (`primary` y `fallback`), `LocationModule.kt` en `src/gms` inyecte `FusedLocation` + `Native`, `LocationModule.kt` en `src/hms` inyecte `HmsLocation` + `Native`, y `./gradlew :core:location:testDebugUnitTest` y `./gradlew ktlintCheck` pasen con 0 errores.  
  *Archivos afectados:* `core/location/src/main/kotlin/com/oqaris/geonotecam/core/location/repository/LocationRepositoryImpl.kt`, `core/location/src/gms/kotlin/com/oqaris/geonotecam/core/location/di/LocationModule.kt`, `core/location/src/hms/kotlin/com/oqaris/geonotecam/core/location/di/LocationModule.kt`, `core/location/src/test/kotlin/com/oqaris/geonotecam/core/location/repository/LocationRepositoryImplTest.kt`

---

## Fase 7: Simetría Modular y Segregación de Wrappers de Clientes en client/

- [x] **T12: Segregación Estricta de Wrappers de Clientes de Ubicación en el Subpaquete `client/` (GMS y HMS)**  
  *Requisitos cubiertos:* `RF-010`, `RF-011`, Principio 1 (Clean Architecture), RNF-005 (Alta Cohesión)  
  *Hecho cuando:* `GmsLocationClient.kt`, `DefaultGmsLocationClient.kt`, `HmsLocationClient.kt` y `DefaultHmsLocationClient.kt` se ubiquen en archivos dedicados dentro del subpaquete `datasource/client/` en `src/gms` y `src/hms`, `FusedLocationDataSource.kt` y `HmsLocationDataSource.kt` contengan únicamente su respectiva clase DataSource, y `./gradlew :core:location:testDebugUnitTest` y `./gradlew :core:location:ktlintCheck` pasen con 0 errores.  
  *Archivos afectados:* `core/location/src/gms/kotlin/com/oqaris/geonotecam/core/location/datasource/client/GmsLocationClient.kt`, `core/location/src/gms/kotlin/com/oqaris/geonotecam/core/location/datasource/client/DefaultGmsLocationClient.kt`, `core/location/src/gms/kotlin/com/oqaris/geonotecam/core/location/datasource/FusedLocationDataSource.kt`, `core/location/src/hms/kotlin/com/oqaris/geonotecam/core/location/datasource/client/HmsLocationClient.kt`, `core/location/src/hms/kotlin/com/oqaris/geonotecam/core/location/datasource/client/DefaultHmsLocationClient.kt`, `core/location/src/hms/kotlin/com/oqaris/geonotecam/core/location/datasource/HmsLocationDataSource.kt`, `core/location/src/gms/kotlin/com/oqaris/geonotecam/core/location/di/LocationModule.kt`, `core/location/src/hms/kotlin/com/oqaris/geonotecam/core/location/di/LocationModule.kt`, `core/location/src/testGms/kotlin/com/oqaris/geonotecam/core/location/datasource/FusedLocationDataSourceTest.kt`, `core/location/src/testHms/kotlin/com/oqaris/geonotecam/core/location/datasource/HmsLocationDataSourceTest.kt`, `core/location/src/testGms/kotlin/com/oqaris/geonotecam/core/location/di/GmsLocationModuleTest.kt`, `core/location/src/testHms/kotlin/com/oqaris/geonotecam/core/location/di/HmsLocationModuleTest.kt`

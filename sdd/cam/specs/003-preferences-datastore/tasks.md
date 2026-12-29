# Desglose de Tareas: 003-preferences-datastore

> **Instrucciones para el Agente:**
> 1. Implementa **una sola tarea a la vez** respetando el orden secuencial de dependencias.
> 2. Aplica **TDD estricto**: redacta primero la prueba que falle (Red) antes de escribir el código de producción (Green).
> 3. Marca con `[x]` el checkbox **únicamente** cuando se cumpla la condición exacta descrita en `Hecho cuando:`.
> 4. **Pausa obligatoria:** Muestra la evidencia de los tests ejecutados y detente para confirmación del usuario antes de iniciar la siguiente tarea.

---

## Fase 1: Puerto de Configuración en `:core:model` (TDD)

- [x] **T01: Incorporación y validación del puerto abstracto `SettingsRepository` en `:core:model`**  
  *Requisitos cubiertos:* `RF-001`, `RF-002`, `RF-007`, Principio 1 (Aislamiento Estricto de Dominio)  
  *Hecho cuando:* Se verifique el contrato abstracto `SettingsRepository` en `com.oqaris.geonotecam.core.model.repository` operando exclusivamente con `WatermarkConfig` de `:core:model` y sin dependencias de frameworks en la interfaz.  
  *Archivos afectados:* `core/model/src/main/kotlin/com/oqaris/geonotecam/core/model/repository/SettingsRepository.kt`

---

## Fase 2: Adaptador Jetpack Proto DataStore en `:core:datastore`

- [x] **T02: Configuración del módulo Android Library `:core:datastore` y esquema `.proto`**  
  *Requisitos cubiertos:* `RF-001`, Principio 6 (Koin DSL y Dependencias Mínimas)  
  *Hecho cuando:* Se cree `watermark_preferences.proto`, se configure `:core:datastore` en `settings.gradle.kts` con el plugin de Protobuf y `./gradlew :core:datastore:assembleDebug` compile exitosamente generando las clases de Protobuf.  
  *Archivos afectados:* `settings.gradle.kts`, `core/datastore/build.gradle.kts`, `core/datastore/src/main/proto/watermark_preferences.proto`

- [x] **T03: Implementación con TDD de `WatermarkPreferencesSerializer` y `WatermarkPreferencesMapper`**  
  *Requisitos cubiertos:* `RF-001`, `RF-006` (Manejo de Corrupción)  
  *Hecho cuando:* Se ejecute `./gradlew :core:datastore:testDebugUnitTest --tests "com.oqaris.geonotecam.core.datastore.WatermarkPreferencesSerializerTest"` pasando en verde con pruebas de serialización binaria y recuperación transparente ante bytes corruptos.  
  *Archivos afectados:* `core/datastore/src/main/kotlin/com/oqaris/geonotecam/core/datastore/serializer/WatermarkPreferencesSerializer.kt`, `core/datastore/src/main/kotlin/com/oqaris/geonotecam/core/datastore/mapper/WatermarkPreferencesMapper.kt`, `core/datastore/src/test/kotlin/com/oqaris/geonotecam/core/datastore/WatermarkPreferencesSerializerTest.kt`

- [x] **T04: Implementación con TDD de `SettingsRepositoryImpl` y módulo Koin `DataStoreModule`**  
  *Requisitos cubiertos:* `RF-001`, `RF-002`, `RF-003`, Principio 4 (No-Blocking UI)  
  *Hecho cuando:* Se ejecute `./gradlew :core:datastore:testDebugUnitTest --tests "com.oqaris.geonotecam.core.datastore.SettingsRepositoryImplTest"` pasando en verde comprobando lecturas reactivas vía `Flow` y mutaciones atómicas en `Dispatchers.IO`.  
  *Archivos afectados:* `core/datastore/src/main/kotlin/com/oqaris/geonotecam/core/datastore/repository/SettingsRepositoryImpl.kt`, `core/datastore/src/main/kotlin/com/oqaris/geonotecam/core/datastore/di/DataStoreModule.kt`, `core/datastore/src/test/kotlin/com/oqaris/geonotecam/core/datastore/SettingsRepositoryImplTest.kt`

---

## Fase 3: Casos de Uso en `:feature:settings:domain` (JVM Puro)

- [x] **T05: Configuración de `:feature:settings:domain` e implementación de Casos de Uso con TDD**  
  *Requisitos cubiertos:* `RF-002`, `RF-003`, `RF-005`, Principio 1 (Aislamiento de Dominio)  
  *Hecho cuando:* Se incluya `:feature:settings:domain` en `settings.gradle.kts` con `geonotecam.jvm.library` y `./gradlew :feature:settings:domain:test` pase al 100% en verde con `UpdateWatermarkConfigUseCaseTest` y `ResetWatermarkConfigUseCaseTest`.  
  *Archivos afectados:* `settings.gradle.kts`, `feature/settings/domain/build.gradle.kts`, `feature/settings/domain/src/main/kotlin/com/oqaris/geonotecam/feature/settings/domain/usecase/...`, `feature/settings/domain/src/main/kotlin/com/oqaris/geonotecam/feature/settings/domain/di/SettingsDomainModule.kt`, `feature/settings/domain/src/test/kotlin/...`

---

## Fase 4: Presentación Compose en `:feature:settings:presentation`

- [x] **T06: Implementación con TDD de `SettingsViewModel` y `SettingsUiState` (Turbine)**  
  *Requisitos cubiertos:* `RF-002`, `RF-003`, `RF-005`, Principio 2 (TDD)  
  *Hecho cuando:* Se incluya `:feature:settings:presentation` en `settings.gradle.kts` con `geonotecam.android.feature` y `./gradlew :feature:settings:presentation:testDebugUnitTest` pase en verde validando auto-save y debounce de nota personalizada con Turbine.  
  *Archivos afectados:* `settings.gradle.kts`, `feature/settings/presentation/build.gradle.kts`, `feature/settings/presentation/src/main/kotlin/com/oqaris/geonotecam/feature/settings/presentation/SettingsViewModel.kt`, `feature/settings/presentation/src/main/kotlin/com/oqaris/geonotecam/feature/settings/presentation/SettingsUiState.kt`, `feature/settings/presentation/src/test/kotlin/.../SettingsViewModelTest.kt`

- [x] **T07: Implementación de Composables (`SettingsScreen`, `VisibleFieldsSection`, `FormatAndPositionSection`, `CustomNoteSection`, `ResetConfirmDialog`)**  
  *Requisitos cubiertos:* `RF-004`, `RF-005`, Principio 5 (Cero Strings Quemados)  
  *Hecho cuando:* Se ejecute `./gradlew :feature:settings:presentation:assembleDebug` y `./gradlew ktlintCheck` sin errores de compilación ni strings literales quemados en código.  
  *Archivos afectados:* `feature/settings/presentation/src/main/kotlin/com/oqaris/geonotecam/feature/settings/presentation/components/...`, `feature/settings/presentation/src/main/kotlin/com/oqaris/geonotecam/feature/settings/presentation/SettingsScreen.kt`, `feature/settings/presentation/src/main/kotlin/com/oqaris/geonotecam/feature/settings/presentation/di/SettingsPresentationModule.kt`

---

## Fase 5: Testing Fakes, Integración y Cierre de Especificación

- [x] **T08: Implementación de `FakeSettingsRepository` en `:core:testing` y Auditoría de Calidad**  
  *Requisitos cubiertos:* Principio 2 (TDD), Principio 6 (Koin DSL Puro), Principio 9 (Pipeline CI y Calidad)  
  *Hecho cuando:* Se ejecute `./gradlew :core:testing:test` pasando en verde, `./gradlew ktlintCheck` pase limpio y `python .agents/skills/sdd-workflow/scripts/validate_sdd.py` certifique el 100% de la especificación.  
  *Archivos afectados:* `core/testing/src/main/kotlin/com/oqaris/geonotecam/core/testing/fakes/FakeSettingsRepository.kt`, `core/testing/src/test/kotlin/com/oqaris/geonotecam/core/testing/fakes/FakeSettingsRepositoryTest.kt`

---

## Fase 6: Integración Dinámica con Remote Config (`ObserveRemoteConfigUseCase`)

- [x] **T09: Implementación TDD de `ObserveRemoteConfigUseCase` en `:feature:settings:domain`**  
  *Requisitos cubiertos:* `RF-004`, Principio 1 (Puertos y Adaptadores), Principio 3 (TDD)  
  *Hecho cuando:* Se cree `ObserveRemoteConfigUseCase.kt` consumiendo el puerto `RemoteConfigRepository`, se registre en `SettingsDomainModule.kt` y la prueba unitaria `ObserveRemoteConfigUseCaseTest.kt` pase al 100% en verde con `./gradlew :feature:settings:domain:test`.  
  *Archivos afectados:* `feature/settings/domain/src/main/kotlin/com/oqaris/geonotecam/feature/settings/domain/usecase/ObserveRemoteConfigUseCase.kt`, `feature/settings/domain/src/main/kotlin/com/oqaris/geonotecam/feature/settings/domain/di/SettingsDomainModule.kt`, `feature/settings/domain/src/test/kotlin/com/oqaris/geonotecam/feature/settings/domain/ObserveRemoteConfigUseCaseTest.kt`

- [x] **T10: Integración de `ObserveRemoteConfigUseCase` en `SettingsViewModel` y actualización dinámica de UI**  
  *Requisitos cubiertos:* `RF-004`, Principio 7 (Consistencia de UI)  
  *Hecho cuando:* `SettingsUiState` contenga `maxNoteLength: Int`, `SettingsViewModel` observe `ObserveRemoteConfigUseCase` para limitar dinámicamente el texto de la nota, `CustomNoteSection` y `SettingsScreen` utilicen `state.maxNoteLength`, y `./gradlew :feature:settings:presentation:testDebugUnitTest ktlintCheck` pase exitosamente al 100%.  
  *Archivos afectados:* `feature/settings/presentation/src/main/kotlin/com/oqaris/geonotecam/feature/settings/presentation/SettingsUiState.kt`, `feature/settings/presentation/src/main/kotlin/com/oqaris/geonotecam/feature/settings/presentation/SettingsViewModel.kt`, `feature/settings/presentation/src/main/kotlin/com/oqaris/geonotecam/feature/settings/presentation/components/CustomNoteSection.kt`, `feature/settings/presentation/src/test/kotlin/com/oqaris/geonotecam/feature/settings/presentation/SettingsViewModelTest.kt`

---

## Fase 7: Observabilidad Integral y Telemetría de Ajustes

- [x] **T11: Inyección de `AnalyticsTracker` y `CrashReporter` en `SettingsViewModel` y cobertura TDD de telemetría de UI**  
  *Requisitos cubiertos:* `RF-008`, Principio 10 (Observabilidad Desacoplada y Registro de Pantallas)  
  *Hecho cuando:* `SettingsViewModel` inyecte `AnalyticsTracker` y `CrashReporter`, registre `trackScreenView("settings")` al inicializarse, registre eventos `setting_toggled` al conmutar opciones, registre `settings_reset` al confirmar reseteo, reporte errores a `CrashReporter`, y `./gradlew :feature:settings:presentation:testDebugUnitTest ktlintCheck` pase al 100% en verde.  
  *Archivos afectados:* `feature/settings/presentation/src/main/kotlin/com/oqaris/geonotecam/feature/settings/presentation/SettingsViewModel.kt`, `feature/settings/presentation/src/main/kotlin/com/oqaris/geonotecam/feature/settings/presentation/di/SettingsPresentationModule.kt`, `feature/settings/presentation/src/test/kotlin/com/oqaris/geonotecam/feature/settings/presentation/SettingsViewModelTest.kt`



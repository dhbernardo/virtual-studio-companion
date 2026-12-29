# Plan Técnico: 003-preferences-datastore

## 1. Arquitectura y Árbol de Componentes

La funcionalidad sigue estrictamente la arquitectura hexagonal de **Puertos y Adaptadores (Clean Architecture)** descrita en la [Constitución](../../docs/constitution.md) y en [AGENTS.md](../../AGENTS.md). 

El contrato del puerto (`SettingsRepository`) reside en `:core:model` (módulo JVM puro), la serialización tipada con Proto DataStore reside en `:core:datastore`, los casos de uso en `feature:settings:domain` (JVM puro), y la interfaz gráfica en `feature:settings:presentation` (Android Feature Compose):

```text
geonotecam/
├── core/
│   ├── model/src/main/kotlin/com/oqaris/geonotecam/core/model/
│   │   ├── WatermarkConfig.kt                        [Modelo inmutable de configuración]
│   │   └── WatermarkPosition.kt                      [Enum de esquinas: BOTTOM_LEFT, etc.]
│   ├── datastore/                                    [:core:datastore - Adaptador Jetpack Proto DataStore]
│   │   ├── build.gradle.kts                          [Plugin com.google.protobuf, geonotecam.android.library, Koin]
│   │   └── src/
│   │       ├── main/
│   │       │   ├── proto/
│   │       │   │   └── watermark_preferences.proto   [Esquema tipado Protocol Buffers v3]
│   │       │   └── kotlin/com/oqaris/geonotecam/core/datastore/
│   │       │       ├── repository/
│   │       │       │   └── SettingsRepositoryImpl.kt [Implementación del puerto SettingsRepository de :core:model]
│   │       │       ├── serializer/
│   │       │       │   └── WatermarkPreferencesSerializer.kt [Serializer con CorruptionHandler]
│   │       │       ├── mapper/
│   │       │       │   └── WatermarkPreferencesMapper.kt     [Mapeo Proto <-> WatermarkConfig]
│   │       │       └── di/
│   │       │           └── DataStoreModule.kt                [Módulo Koin DSL]
│   │       └── test/kotlin/com/oqaris/geonotecam/core/datastore/
│   │           ├── WatermarkPreferencesSerializerTest.kt     [Pruebas de serialización y manejo de corrupción]
│   │           └── SettingsRepositoryImplTest.kt             [Pruebas de lectura reactiva y escritura atómica]
│   └── testing/src/main/kotlin/com/oqaris/geonotecam/core/testing/
│       └── fakes/
│           └── FakeSettingsRepository.kt             [Fake en memoria para pruebas de ViewModels y usecases]
├── feature/
│   └── settings/
│       ├── domain/                                   [:feature:settings:domain - Módulo JVM Puro]
│       │   ├── build.gradle.kts                      [geonotecam.jvm.library]
│       │   └── src/
│       │       ├── main/kotlin/com/oqaris/geonotecam/feature/settings/domain/
│       │       │   ├── usecase/
│       │       │   │   ├── GetWatermarkConfigUseCase.kt      [Observador reactivo del Flow de config]
│       │       │   │   ├── UpdateWatermarkConfigUseCase.kt   [Actualización atómica de configuración]
│       │       │   │   └── ResetWatermarkConfigUseCase.kt    [Restablecimiento a valores de fábrica]
│       │       │   └── di/SettingsDomainModule.kt            [Módulo Koin DSL]
│       │       └── test/kotlin/com/oqaris/geonotecam/feature/settings/domain/
│       │           ├── GetWatermarkConfigUseCaseTest.kt
│       │           ├── UpdateWatermarkConfigUseCaseTest.kt
│       │           └── ResetWatermarkConfigUseCaseTest.kt
│       └── presentation/                             [:feature:settings:presentation - Android Feature Compose]
│           ├── build.gradle.kts                      [geonotecam.android.feature]
│           └── src/
│               ├── main/kotlin/com/oqaris/geonotecam/feature/settings/presentation/
│               │   ├── SettingsViewModel.kt          [Orquestador MVI/MVVM exponiendo StateFlow<SettingsUiState>]
│               │   ├── SettingsUiState.kt            [Estado inmutable con debounce en campo de texto]
│               │   ├── SettingsScreen.kt             [Scaffold M3 con TopAppBar y navegación hacia atrás]
│               │   ├── components/
│               │   │   ├── VisibleFieldsSection.kt   [Switches de Fecha, Dirección, GPS, Altitud y Nota]
│               │   │   ├── FormatAndPositionSection.kt [Selectores Dropdown de formato y posición]
│               │   │   ├── CustomNoteSection.kt      [OutlinedTextField con contador de caracteres]
│               │   │   └── ResetConfirmDialog.kt     [Diálogo modal de confirmación de fábrica]
│               │   └── di/SettingsPresentationModule.kt [Módulo Koin DSL con viewModelOf]
│               └── test/kotlin/com/oqaris/geonotecam/feature/settings/presentation/
│                   └── SettingsViewModelTest.kt      [Pruebas reactivas con Turbine y MainDispatcherRule]
```

---

## 2. Mapeo de Componentes y Cobertura de Requisitos

| Componente / Archivo | Capa Arquitectónica | Requisitos Cubiertos | Responsabilidad Principal |
|---|---|---|---|
| `core:model/.../SettingsRepository.kt` | Dominio / Puerto | `RF-001`, `RF-002`, `RF-007` | Contrato abstracto para observar y actualizar la configuración sin acoplamiento a DataStore. |
| `core:datastore/.../watermark_preferences.proto` | Infraestructura / Esquema | `RF-001` | Esquema formal Protocol Buffers v3 que define la estructura tipada de persistencia. |
| `core:datastore/.../WatermarkPreferencesSerializer.kt` | Infraestructura / Adaptador | `RF-001`, `RF-006` | Serializa/deserializa streams de bytes e implementa el `CorruptionHandler` resiliente. |
| `core:datastore/.../SettingsRepositoryImpl.kt` | Infraestructura / Repositorio | `RF-001`, `RF-002`, `RF-003` | Implementa `SettingsRepository` ejecutando mutaciones atómicas en `Dispatchers.IO`. |
| `feature:settings:domain/.../GetWatermarkConfigUseCase.kt` | Dominio / Caso de Uso | `RF-002` | Retorna el flujo continuo `Flow<WatermarkConfig>` hacia los consumidores. |
| `feature:settings:domain/.../UpdateWatermarkConfigUseCase.kt` | Dominio / Caso de Uso | `RF-003` | Valida y persiste mutaciones de configuración. |
| `feature:settings:domain/.../ResetWatermarkConfigUseCase.kt` | Dominio / Caso de Uso | `RF-005` | Restablece las preferencias a los valores por defecto. |
| `feature:settings:presentation/.../SettingsViewModel.kt` | Presentación / ViewModel | `RF-002` a `RF-005` | Gestiona el estado de UI, aplica debounce de 300 ms al campo de texto y despacha mutaciones. |
| `feature:settings:presentation/.../SettingsScreen.kt` | Presentación / UI | `RF-004`, `RF-005` | Renderiza la pantalla Compose con Material Design 3, grupos temáticos y diálogo de restablecer. |
| `core:testing/.../FakeSettingsRepository.kt` | Testing / Fakes | `RF-002`, `RF-007` | Implementación en memoria para pruebas de la cámara y de la propia pantalla de ajustes. |

---

## 3. Contratos de Comunicación e Interfaces (Puertos y DTOs)

### Contrato del Puerto de Configuración (Definido en `:core:model`)
```kotlin
package com.oqaris.geonotecam.core.model.repository

import com.oqaris.geonotecam.core.common.result.AppResult
import com.oqaris.geonotecam.core.model.WatermarkConfig
import kotlinx.coroutines.flow.Flow

interface SettingsRepository {
    /**
     * Emite continuamente la configuración actual de la marca de agua.
     */
    fun observeWatermarkConfig(): Flow<WatermarkConfig>

    /**
     * Obtiene de forma puntual la configuración actual almacenada.
     */
    suspend fun getWatermarkConfig(): AppResult<WatermarkConfig>

    /**
     * Persiste atómicamente la nueva configuración en almacenamiento seguro.
     */
    suspend fun updateWatermarkConfig(config: WatermarkConfig): AppResult<Unit>

    /**
     * Restablece todas las preferencias a sus valores predeterminados de fábrica.
     */
    suspend fun resetToDefaults(): AppResult<Unit>
}
```

### Esquema Protocol Buffers (`watermark_preferences.proto`)
```protobuf
syntax = "proto3";

option java_package = "com.oqaris.geonotecam.core.datastore";
option java_multiple_files = true;

message WatermarkPreferences {
    bool is_date_time_enabled = 1;
    string date_format_pattern = 2;
    bool is_location_enabled = 3;
    bool is_coordinates_enabled = 4;
    bool is_note_enabled = 5;
    string custom_note = 6;
    string position = 7;
    bool live_preview_enabled = 8;
    bool is_altitude_enabled = 9;
}
```

---

## 4. Decisiones de Diseño y Alternativas Descartadas

### Decisión 1: Jetpack Proto DataStore vs. SharedPreferences o Preferences DataStore
- **Opción elegida:** Proto DataStore con esquemas `.proto` tipados.
- **Alternativa descartada:** SharedPreferences tradicionales o Preferences DataStore (clave-valor genérico).
- **Justificación técnica:** 
  1. SharedPreferences sufre de bloqueos en hilo principal (`apply()` / `commit()`), parseo síncrono al iniciar y falta de seguridad de tipos en tiempo de compilación.
  2. Preferences DataStore carece de esquema y depende de strings como claves de acceso (`stringPreferencesKey("note")`), lo que permite errores en tiempo de ejecución.
  3. Proto DataStore garantiza verificación estricta de tipos, serialización binaria ultrarrápida y transacciones atómicas seguras.
- **Alineación con la Constitución:** Cumple con el Principio 6 (Koin DSL y Dependencias Modernas) y Principio 4 (No-Blocking UI).

### Decisión 2: Auto-Save Reactivo con Debounce vs. Botón Explícito de Guardar
- **Opción elegida:** Guardado automático instantáneo al accionar switches o selectores, y debounce de 300 ms en el campo de texto de la nota personalizada.
- **Alternativa descartada:** Requerir al usuario pulsar un botón "Guardar Cambios".
- **Justificación técnica:** En aplicaciones móviles modernas (especialmente en Android con Material 3), obligar al usuario a buscar un botón de guardar genera frustración y pérdida accidental de cambios si el usuario presiona "Atrás". El auto-save reactivo persiste al instante sin fricción.
- **Alineación con la Constitución:** Cumple con el Principio 4 (Experiencia Fluida y Reactiva).

### Decisión 3: CorruptionHandler Regenerador vs. Crash de Aplicación
- **Opción elegida:** Configurar `CorruptionHandler` para atrapar `CorruptionException` y retornar inmediatamente `WatermarkPreferences.getDefaultInstance()`.
- **Alternativa descartada:** Permitir que la excepción suba o borrar la base de datos sin control.
- **Justificación técnica:** Previene que un archivo corrupto por apagón abrupto del dispositivo inutilice la aplicación de forma permanente.
- **Alineación con la Constitución:** Cumple con el Principio 4 (Resiliencia Total del Sistema).

### Decisión 4: Consumo Dinámico de Longitud Máxima de Nota vía ObserveRemoteConfigUseCase
- **Opción elegida:** Implementar `ObserveRemoteConfigUseCase` en `feature:settings:domain` consumiendo el puerto `RemoteConfigRepository` de `:core:model`. En `SettingsViewModel`, observar reactivamente la configuración remota para actualizar `maxNoteLength` en `SettingsUiState` (con fallback de 100 caracteres) y truncar el input del usuario dinámicamente.
- **Alternativa descartada:** Mantener una constante rígida `const val MAX_NOTE_LENGTH = 100` en el ViewModel ignorando la clave remota de Firebase.
- **Justificación técnica:** Cumple con la intención arquitectónica definida en `specs/002-cloud-telemetry-remote-config` (`RF-005` y `HU-03`), permitiendo que el equipo de operaciones extienda o restrinja la longitud de la nota desde Firebase Console en caliente, preservando el aislamiento estricto de dominio (la capa de presentación solo interactúa con el caso de uso y modelos puros).
- **Alineación con la Constitución:** Cumple con el Principio 1 (Puertos y Adaptadores) y Principio 7 (Consistencia y Rendimiento de UI).

### Decisión 5: Inyección Directa de `AnalyticsTracker` y `CrashReporter` en `SettingsViewModel`
- **Opción elegida:** Inyectar directamente los puertos `AnalyticsTracker` y `CrashReporter` en `SettingsViewModel` para registrar `screen_view` ("settings"), `setting_toggled`, `settings_reset`, y reportar excepciones no fatales de persistencia.
- **Alternativa descartada:** Crear casos de uso intermediarios para telemetría.
- **Justificación técnica:** El ViewModel es el dueño del ciclo de vida y los eventos de interacción de la pantalla de ajustes. Inyectar directamente los puertos desacoplados de `:core:model` respeta Clean Architecture y evita indirecciones innecesarias.
- **Alineación con la Constitución:** Cumple con el Principio 10 (Observabilidad Desacoplada e Inyección Directa).

### Decisión 6: Extensiones Tipadas de Telemetría (`SettingsAnalytics.kt`) y Eliminación de Companion Object
- **Opción elegida:** Encapsular las constantes de Firebase (`private const val`) y las funciones de tracking en `telemetry/SettingsAnalytics.kt` con el enum tipado `SettingAnalyticsKey`. Declarar el debounce técnico como `private const val NOTE_DEBOUNCE_MILLIS` a nivel de archivo y unificar el default de longitud máxima consumiendo `RemoteAppConfig.DEFAULT_MAX_CUSTOM_NOTE_LENGTH`.
- **Alternativa descartada:** Declarar un `companion object` con decenas de constantes públicas en `SettingsViewModel`.
- **Justificación técnica:**
  1. Evita el anti-patrón *God Companion Object*.
  2. Elimina la duplicación de la regla de negocio de longitud de nota (DRY).
  3. Previene *Primitive Obsession* al sustituir strings libres por un enum tipado.
- **Alineación con la Constitución:** Cumple con el Principio 10 (Encapsulamiento Tipado de Telemetría) y Principio 8 (Código Limpio y Mantenibilidad).

---

## 5. Estrategia de Pruebas (Test Strategy)

### Pruebas Unitarias (TDD Puro)
- **Objetivo:** Validar la serialización/deserialización binaria de Protobuf, el mapeo de DTOs, la lógica de los casos de uso y la emisión de estados de UI en `SettingsViewModel`.
- **Archivos de prueba:**
  - `core/datastore/src/test/kotlin/com/oqaris/geonotecam/core/datastore/WatermarkPreferencesSerializerTest.kt`
  - `core/datastore/src/test/kotlin/com/oqaris/geonotecam/core/datastore/WatermarkPreferencesMapperTest.kt`
  - `feature/settings/domain/src/test/kotlin/com/oqaris/geonotecam/feature/settings/domain/UpdateWatermarkConfigUseCaseTest.kt`
  - `feature/settings/presentation/src/test/kotlin/com/oqaris/geonotecam/feature/settings/presentation/SettingsViewModelTest.kt`
  - `core/testing/src/test/kotlin/com/oqaris/geonotecam/core/testing/fakes/FakeSettingsRepositoryTest.kt`
- **Comando de ejecución:**
  ```powershell
  .\gradlew.bat testDevDebugUnitTest
  ```

### Matriz de Verificación de Requisitos
- `RF-001` (Persistencia Proto) cubierto por: `WatermarkPreferencesSerializerTest.writeTo_and_readFrom_preservesData`
- `RF-002` (Flujo Reactivo) cubierto por: `SettingsViewModelTest.init_observesConfigAndEmitsInitialState`
- `RF-003` (Guardado Reactivo) cubierto por: `SettingsViewModelTest.onToggleCoordinates_updatesRepositoryImmediately`
- `RF-004` (SettingsScreen) cubierto por: `SettingsViewModelTest.state_reflectsUpdatedCustomNote`
- `RF-005` (Restablecimiento de Fábrica) cubierto por: `SettingsViewModelTest.onResetConfirm_resetsAllFieldsToDefaults`
- `RF-006` (Manejo de Corrupción) cubierto por: `WatermarkPreferencesSerializerTest.readFrom_corruptedBytes_returnsDefaultInstance`
- `RF-007` (Aislamiento de Dominio) cubierto por: `ModelImmutabilityTest` en `:core:model` y `:feature:settings:domain`.

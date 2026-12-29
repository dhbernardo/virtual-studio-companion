# Desglose de Tareas: 005-watermark-engine

> **Instrucciones para el Agente:**
> 1. Implementa **una sola tarea a la vez** respetando el orden secuencial de dependencias.
> 2. Aplica **TDD estricto**: redacta primero la prueba que falle (Red) antes de escribir el código de producción (Green).
> 3. Marca con `[x]` el checkbox **únicamente** cuando se cumpla la condición exacta descrita en `Hecho cuando:`.
> 4. **Pausa obligatoria:** Muestra la evidencia de los tests ejecutados y detente para confirmación del usuario antes de iniciar la siguiente tarea.

---

## Fase 1: Modelos en `:core:model` y Puerto en `:core:watermark` (TDD)

- [x] **T01: Incorporación y validación de `WatermarkedPhoto`, `WatermarkPosition`, `WatermarkError` y el puerto `WatermarkEngine` en `:core:model`**  
  *Requisitos cubiertos:* `RF-001`, `RF-005`, `RF-007`, `RF-008`, Principio 1 (Aislamiento Estricto de Dominio)  
  *Hecho cuando:* Se ejecute `./gradlew :core:model:test` validando la inmutabilidad de los modelos y el contrato abstracto `WatermarkEngine` en `com.oqaris.geonotecam.core.model.repository`.  
  *Archivos afectados:* `core/model/src/main/kotlin/com/oqaris/geonotecam/core/model/WatermarkedPhoto.kt`, `core/model/src/main/kotlin/com/oqaris/geonotecam/core/model/WatermarkPosition.kt`, `core/model/src/main/kotlin/com/oqaris/geonotecam/core/model/WatermarkError.kt`, `core/model/src/main/kotlin/com/oqaris/geonotecam/core/model/repository/WatermarkEngine.kt`, `core/model/src/test/kotlin/com/oqaris/geonotecam/core/model/WatermarkModelTest.kt`

---

## Fase 2: Configuración del Módulo `:core:watermark` y Utilidades de Cálculo

- [x] **T02: Configuración del módulo Android Library `:core:watermark`**  
  *Requisitos cubiertos:* `RF-001`, Principio 6 (Koin DSL y Dependencias Mínimas)  
  *Hecho cuando:* Se incluya `:core:watermark` en `settings.gradle.kts` con el plugin de convención `geonotecam.android.library` y dependencias de testing, y `./gradlew :core:watermark:assembleDebug` compile exitosamente.  
  *Archivos afectados:* `settings.gradle.kts`, `core/watermark/build.gradle.kts`, `core/watermark/src/main/AndroidManifest.xml`

- [x] **T03: Implementación con TDD del calculador de escalado proporcional `WatermarkScaleCalculator`**  
  *Requisitos cubiertos:* `RF-002` (Escalado Tipográfico Invariable ante Rotación)  
  *Hecho cuando:* Se ejecute `./gradlew :core:watermark:testDebugUnitTest --tests "com.oqaris.geonotecam.core.watermark.WatermarkScaleCalculatorTest"` pasando en verde con pruebas de cálculo de factor basado en `min(width, height) / 1080f` para orientaciones vertical y horizontal idénticas.  
  *Archivos afectados:* `core/watermark/src/main/kotlin/com/oqaris/geonotecam/core/watermark/renderer/WatermarkScaleCalculator.kt`, `core/watermark/src/test/kotlin/com/oqaris/geonotecam/core/watermark/WatermarkScaleCalculatorTest.kt`

- [x] **T04: Implementación con TDD del organizador de texto y formateador de altitud `TextLayoutHelper`**  
  *Requisitos cubiertos:* `RF-003` (Estampado Condicional de Metadatos con Altitud), Casos Límite (Altitud Nula y Notas Largas)  
  *Hecho cuando:* Se ejecute `./gradlew :core:watermark:testDebugUnitTest --tests "com.oqaris.geonotecam.core.watermark.TextLayoutHelperTest"` pasando en verde comprobando inclusión de altitud formateada cuando `isAltitudeEnabled = true` y omisión limpia cuando es nula o está desactivada.  
  *Archivos afectados:* `core/watermark/src/main/kotlin/com/oqaris/geonotecam/core/watermark/renderer/TextLayoutHelper.kt`, `core/watermark/src/test/kotlin/com/oqaris/geonotecam/core/watermark/TextLayoutHelperTest.kt`

---

## Fase 3: Renderizado Gráfico Vectorial (`CanvasWatermarkRenderer`)

- [x] **T05: Implementación con TDD del renderizador vectorial `CanvasWatermarkRenderer`**  
  *Requisitos cubiertos:* `RF-004` (Estilo Visual Tarjeta Redondeada y Sombra), `RF-005` (Posicionamiento en Esquinas)  
  *Hecho cuando:* Se ejecute `./gradlew :core:watermark:testDebugUnitTest --tests "com.oqaris.geonotecam.core.watermark.CanvasWatermarkRendererTest"` pasando en verde comprobando el cálculo de coordenadas de esquinas y el dibujo de la tarjeta con esquinas redondeadas.  
  *Archivos afectados:* `core/watermark/src/main/kotlin/com/oqaris/geonotecam/core/watermark/renderer/CanvasWatermarkRenderer.kt`, `core/watermark/src/test/kotlin/com/oqaris/geonotecam/core/watermark/CanvasWatermarkRendererTest.kt`

---

## Fase 4: Motor de Marca de Agua Completo (`DefaultWatermarkEngine`)

- [x] **T06: Implementación con TDD de `DefaultWatermarkEngine` en `Dispatchers.Default`**  
  *Requisitos cubiertos:* `RF-001`, `RF-006`, `RF-007`, Principio 4 (No-Blocking UI y Eficiencia de Memoria)  
  *Hecho cuando:* Se ejecute `./gradlew :core:watermark:testDebugUnitTest --tests "com.oqaris.geonotecam.core.watermark.DefaultWatermarkEngineTest"` pasando en verde comprobando la decodificación de bitmap, renderizado vectorial, compresión JPEG al 95% y manejo seguro de excepciones `OutOfMemoryError`.  
  *Archivos afectados:* `core/watermark/src/main/kotlin/com/oqaris/geonotecam/core/watermark/engine/DefaultWatermarkEngine.kt`, `core/watermark/src/test/kotlin/com/oqaris/geonotecam/core/watermark/DefaultWatermarkEngineTest.kt`

---

## Fase 5: Testing Fakes, Módulo Koin y Cierre de Especificación

- [x] **T07: Implementación de `FakeWatermarkEngine` en `:core:testing`**  
  *Requisitos cubiertos:* Principio 2 (TDD), Principio 7 (Puertos y Adaptadores)  
  *Hecho cuando:* Se ejecute `./gradlew :core:testing:test` pasando en verde con pruebas unitarias sobre `FakeWatermarkEngine` para certificar que simula adecuadamente el estampado en memoria sin llamar a Android Graphics.  
  *Archivos afectados:* `core/testing/src/main/kotlin/com/oqaris/geonotecam/core/testing/fakes/FakeWatermarkEngine.kt`, `core/testing/src/test/kotlin/com/oqaris/geonotecam/core/testing/fakes/FakeWatermarkEngineTest.kt`

- [x] **T08: Configuración del módulo Koin `WatermarkModule.kt` y Auditoría de Calidad**  
  *Requisitos cubiertos:* Principio 6 (Koin DSL Puro), Principio 9 (Pipeline CI y Calidad)  
  *Hecho cuando:* Se ejecute `./gradlew :core:watermark:testDebugUnitTest`, `./gradlew ktlintCheck` pase limpio sin errores de formato y `python .agents/skills/sdd-workflow/scripts/validate_sdd.py` valide la especificación.  
  *Archivos afectados:* `core/watermark/src/main/kotlin/com/oqaris/geonotecam/core/watermark/di/WatermarkModule.kt`, `core/watermark/src/test/kotlin/com/oqaris/geonotecam/core/watermark/WatermarkModuleTest.kt`

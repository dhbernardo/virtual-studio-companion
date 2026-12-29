# Plan Técnico: 005-watermark-engine

## 1. Arquitectura y Árbol de Componentes

La funcionalidad sigue estrictamente la arquitectura hexagonal de **Puertos y Adaptadores (Clean Architecture)** descrita en la [Constitución](../../docs/constitution.md) y en [AGENTS.md](../../AGENTS.md). 

El contrato del puerto (`WatermarkEngine`) y los modelos de datos residen en `:core:model` (módulo JVM puro), mientras que el adaptador de renderizado gráfico de bajo nivel reside en `:core:watermark`:

```text
geonotecam/
├── core/
│   ├── model/src/main/kotlin/com/oqaris/geonotecam/core/model/
│   │   ├── WatermarkedPhoto.kt                       [DTO inmutable de imagen estampada con ByteArray]
│   │   ├── WatermarkPosition.kt                      [Enum de posiciones: BOTTOM_LEFT, BOTTOM_RIGHT, etc.]
│   │   ├── WatermarkError.kt                         [Jerarquía sellada de errores: OutOfMemory, DecodeFailed]
│   │   ├── WatermarkConfig.kt                        [Flags de visualización, posición, formato de fecha y nota]
│   │   └── WatermarkMetadata.kt                      [Datos contextuales de fecha, GPS, dirección y nota]
│   ├── watermark/                                    [:core:watermark - Adaptador Canvas/Paint sobre Bitmap]
│   │   ├── build.gradle.kts                          [geonotecam.android.library, geonotecam.android.koin]
│   │   └── src/
│   │       ├── main/kotlin/com/oqaris/geonotecam/core/watermark/
│   │       │   ├── engine/
│   │       │   │   └── DefaultWatermarkEngine.kt     [Implementación del puerto WatermarkEngine de :core:model]
│   │       │   ├── renderer/
│   │       │   │   ├── CanvasWatermarkRenderer.kt    [Dibujo de tarjeta, sombra, texto y esquinas redondeadas]
│   │       │   │   ├── WatermarkScaleCalculator.kt   [Cálculo de escalado proporcional según ancho de foto]
│   │       │   │   └── TextLayoutHelper.kt           [Cálculo de saltos de línea y formateo de párrafos]
│   │       │   └── di/
│   │       │       └── WatermarkModule.kt            [Módulo Koin DSL para inyección de dependencias]
│   │       └── test/kotlin/com/oqaris/geonotecam/core/watermark/
│   │           ├── WatermarkScaleCalculatorTest.kt   [Pruebas de escalado proporcional para múltiples resoluciones]
│   │           ├── TextLayoutHelperTest.kt           [Pruebas de saltos de línea y truncamiento seguro]
│   │           └── DefaultWatermarkEngineTest.kt     [Pruebas de ciclo completo de estampado y compresión]
│   └── testing/src/main/kotlin/com/oqaris/geonotecam/core/testing/
│       └── fakes/
│           └── FakeWatermarkEngine.kt                [Fake en memoria para pruebas de otras especificaciones]
```

---

## 2. Mapeo de Componentes y Cobertura de Requisitos

| Componente / Archivo | Capa Arquitectónica | Requisitos Cubiertos | Responsabilidad Principal |
|---|---|---|---|
| `core:model/.../WatermarkEngine.kt` | Dominio / Puerto | `RF-001`, `RF-008` | Contrato abstracto para estampar marcas de agua sin acoplamiento a Android Graphics. |
| `core:model/.../WatermarkedPhoto.kt` | Dominio / Modelo | `RF-001` | DTO inmutable que contiene el `ByteArray` final comprimido en JPEG y dimensiones. |
| `core:model/.../WatermarkPosition.kt` | Dominio / Modelo | `RF-005` | Enumerado con las esquinas soportadas para la ubicación de la marca de agua. |
| `core:model/.../WatermarkError.kt` | Dominio / Modelo | `RF-007` | Modela fallos tipados durante la decodificación, dibujo o falta de memoria (`OutOfMemory`). |
| `core:watermark/.../DefaultWatermarkEngine.kt` | Infraestructura / Adaptador | `RF-001`, `RF-006`, `RF-007` | Orquesta la decodificación del bitmap, rotación EXIF, renderizado en `Dispatchers.Default` y compresión JPEG. |
| `core:watermark/.../CanvasWatermarkRenderer.kt` | Infraestructura / Render | `RF-001`, `RF-003`, `RF-004`, `RF-005` | Dibuja la tarjeta semi-transparente con esquinas redondeadas y los textos con sombra sobre el `Canvas`. |
| `core:watermark/.../WatermarkScaleCalculator.kt` | Infraestructura / Util | `RF-002` | Calcula el factor de escala tipográfica dinámico en función del ancho del lienzo respecto a 1080 px. |
| `core:watermark/.../TextLayoutHelper.kt` | Infraestructura / Util | `RF-003` | Distribuye el texto, gestiona notas largas con saltos de línea y formatea fecha y ubicación. |
| `core:testing/.../FakeWatermarkEngine.kt` | Testing / Fakes | `RF-001`, `RF-008` | Fake en memoria que simula el estampado retornando un byte array ficticio para pruebas unitarias. |

---

## 3. Contratos de Comunicación e Interfaces (Puertos y DTOs)

### Contrato del Puerto del Motor de Marca de Agua (Definido en `:core:model`)
```kotlin
package com.oqaris.geonotecam.core.model.repository

import com.oqaris.geonotecam.core.common.result.AppResult
import com.oqaris.geonotecam.core.model.CapturedPhoto
import com.oqaris.geonotecam.core.model.WatermarkConfig
import com.oqaris.geonotecam.core.model.WatermarkError
import com.oqaris.geonotecam.core.model.WatermarkMetadata
import com.oqaris.geonotecam.core.model.WatermarkedPhoto

interface WatermarkEngine {
    /**
     * Aplica el estampado vectorial de metadatos sobre la fotografía capturada.
     * Se ejecuta en un hilo de cómputo en segundo plano (Dispatchers.Default).
     */
    suspend fun applyWatermark(
        photo: CapturedPhoto,
        metadata: WatermarkMetadata,
        config: WatermarkConfig
    ): AppResult<WatermarkedPhoto>
}
```

### Contrato de Modelos y DTOs (`:core:model`)
```kotlin
package com.oqaris.geonotecam.core.model

data class WatermarkedPhoto(
    val bytes: ByteArray,
    val width: Int,
    val height: Int,
    val timestamp: Long
) {
    override fun equals(other: Any?): Boolean {
        if (this === other) return true
        if (javaClass != other?.javaClass) return false
        other as WatermarkedPhoto
        return bytes.contentEquals(other.bytes) &&
            width == other.width &&
            height == other.height &&
            timestamp == other.timestamp
    }

    override fun hashCode(): Int {
        var result = bytes.contentHashCode()
        result = 31 * result + width
        result = 31 * result + height
        result = 31 * result + timestamp.hashCode()
        return result
    }
}

enum class WatermarkPosition {
    BOTTOM_LEFT,
    BOTTOM_RIGHT,
    TOP_LEFT,
    TOP_RIGHT
}

sealed interface WatermarkError {
    data object OutOfMemory : WatermarkError
    data object DecodeFailed : WatermarkError
    data object CompressionFailed : WatermarkError
    data class RenderFailed(val message: String) : WatermarkError
}
```

---

## 4. Decisiones de Diseño y Alternativas Descartadas

### Decisión 1: Escalado Dinámico Proporcional Invariable ante Rotación vs. Píxeles Fijos
- **Opción elegida:** Calcular dinámicamente el factor de escala: `scaleFactor = min(imageWidth, imageHeight) / 1080f`.
- **Alternativa descartada:** Usar tamaños fijos en píxeles (ej. `textSize = 40px`) o basarse únicamente en `imageWidth`.
- **Justificación técnica:** 
  1. Basar el factor en `min(imageWidth, imageHeight)` (lado menor de la imagen) garantiza que la marca de agua conserve exactamente la misma proporción visual sin importar si el usuario sostiene el teléfono en vertical (*portrait*) o en horizontal (*landscape*), eliminando saltos abruptos de escala.
  2. Frente a sensores de alta resolución (ej. 48 MP o superior), el factor escala la tipografía, márgenes y sombras armónicamente respecto a una resolución base de 1080p.
- **Alineación con la Constitución:** Cumple con el Principio 4 (Calidad de Renderizado Vectorial y Matricial) y Principio 7 (Rotación Coherente).

### Decisión 2: Tarjeta con Fondo Semi-Transparente y Sombra vs. Texto Plano
- **Opción elegida:** Dibujar un rectángulo redondeado con `Paint` en modo color `#80000000` (50% de opacidad negra) y aplicar `Paint.setShadowLayer` al texto blanco.
- **Alternativa descartada:** Dibujar texto plano directamente sobre la foto.
- **Justificación técnica:** El texto plano se vuelve ilegible si la escena tiene fondo del mismo color (ej. texto blanco sobre nubes o nieve, texto negro sobre sombras). La tarjeta semi-transparente garantiza un contraste superior al 7:1 en cualquier condición lumínica sin tapar por completo la fotografía.
- **Alineación con la Constitución:** Cumple con el Principio 4 (Estética Profesional y Legibilidad).

### Decisión 3: Entrega Inmutable en `ByteArray` JPEG vs. Retención de `Bitmap`
- **Opción elegida:** Comprimir el bitmap resultante a `ByteArray` JPEG (calidad 95%) y reciclar inmediatamente el `Bitmap` nativo.
- **Alternativa descartada:** Pasar el objeto `android.graphics.Bitmap` entre capas.
- **Justificación técnica:** Los bitmaps en Android residen en memoria nativa y consumen decenas de megabytes cada uno. Retener múltiples instancias de bitmaps entre use cases y repositorios es la principal causa de fallos por `OutOfMemoryError`. Un buffer comprimido en JPEG reduce el consumo de memoria en más del 80% y queda listo para el almacenamiento final en disco.
- **Alineación con la Constitución:** Cumple con el Principio 4 (No-Blocking UI y Eficiencia de Memoria).

---

## 5. Estrategia de Pruebas (Test Strategy)

### Pruebas Unitarias (TDD Puro)
- **Objetivo:** Validar los cálculos matemáticos de escala proporcional, partición de textos largos en líneas, omisión de campos no configurados y manejo de errores sin requerir dispositivos físicos.
- **Archivos de prueba:**
  - `core/watermark/src/test/kotlin/com/oqaris/geonotecam/core/watermark/WatermarkScaleCalculatorTest.kt`
  - `core/watermark/src/test/kotlin/com/oqaris/geonotecam/core/watermark/TextLayoutHelperTest.kt`
  - `core/watermark/src/test/kotlin/com/oqaris/geonotecam/core/watermark/DefaultWatermarkEngineTest.kt`
  - `core/testing/src/test/kotlin/com/oqaris/geonotecam/core/testing/fakes/FakeWatermarkEngineTest.kt`
- **Comando de ejecución:**
  ```powershell
  .\gradlew.bat :core:watermark:testDebugUnitTest :core:testing:test
  ```

### Matriz de Verificación de Requisitos
- `RF-001` (Renderizado Canvas) cubierto por: `DefaultWatermarkEngineTest.applyWatermark_success_returnsCompressedJpeg`
- `RF-002` (Escalado Proporcional) cubierto por: `WatermarkScaleCalculatorTest.calculateScaleFactor_scalesProportionallyTo1080p`
- `RF-003` (Estampado Condicional) cubierto por: `TextLayoutHelperTest.buildLines_whenLocationDisabled_omitsAddressAndCoordinates`
- `RF-004` (Estilo Visual Tarjeta) cubierto por: `CanvasWatermarkRendererTest.drawBadge_drawsRoundRectWithShadow`
- `RF-005` (Posicionamiento) cubierto por: `CanvasWatermarkRendererTest.calculateCoordinates_positionsInCornerCorrectly`
- `RF-006` (Rotación Física) cubierto por: `DefaultWatermarkEngineTest.applyWatermark_withRotation_alignsCorrectly`
- `RF-007` (Manejo de OutOfMemory) cubierto por: `DefaultWatermarkEngineTest.applyWatermark_whenOom_returnsOutOfMemoryError`
- `RF-008` (Aislamiento de Dominio) cubierto por: `ModelImmutabilityTest` en `:core:model` (cero imports de Android Graphics).

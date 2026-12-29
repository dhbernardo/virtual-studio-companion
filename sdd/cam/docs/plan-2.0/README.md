# GeoNote Cam 2.0 · Plan de rediseño y nuevas funcionalidades

> **Estado:** Alcance decidido el 2026-10-25 · **Siguiente etapa:** redactar y aprobar las specs `010` a `018` (SDD) antes de tocar código.
> **Artifact interactivo (mockups, tokens y decisiones):** https://claude.ai/artifact/Ebj7BPacoVgAK6ApqanGQ5
> **Fuente de verdad en el repositorio:** este documento, [`features.md`](features.md) (detalle por funcionalidad) y [`decisions.json`](decisions.json) (legible por máquina).

Este documento existe para continuar el trabajo en cualquier sesión (local o remota en claude.ai/code) sin depender de la conversación original. Resume lo que se diagnosticó en el código de la versión 1.0.2, la dirección visual elegida, las 44 funcionalidades propuestas con su decisión, el encaje en la arquitectura de puertos y adaptadores, y el orden de especificaciones.

---

## 1. Cómo continuar (para la persona y para el agente)

1. Leer, en este orden: [`AGENTS.md`](../../AGENTS.md), [`docs/constitution.md`](../constitution.md), este README, [`features.md`](features.md) y [`decisions.json`](decisions.json).
2. Comprobar el estado del flujo SDD:
   ```powershell
   python .agents/skills/sdd-workflow/scripts/status.py
   ```
   Las specs `001` a `009` ya están implementadas y cerradas (todas sus tareas marcadas); el script las muestra en «aclarar» solo porque les falta la cabecera `> **Estado:** Aprobado` del formato nuevo. No se re-trabajan.
3. Crear la primera spec nueva y rellenarla a partir de las decisiones de este plan:
   ```powershell
   python .agents/skills/sdd-workflow/scripts/new_spec.py "design-system-2"
   python .agents/skills/sdd-workflow/scripts/validate.py --feature 010
   ```
   Orden previsto: `010` → `011` → `012` → `013` → `014` → `015` → `016` → `017` → `018` (tabla en la sección 7). Una spec a la vez: spec.md (puerta 1) → plan.md (puerta 2) → tasks.md → implementación TDD tarea por tarea con evidencia.
4. Reglas que no se saltan: sin spec aprobada no hay código de producción; dominio sin Android; cero strings quemados (ES + EN); todo periférico por puerto con su Fake en `:core:testing`; Koin DSL; telemetría por feature; tests en verde y `ktlintCheck` antes de cerrar cada tarea.
5. Si una decisión cambia, se actualiza primero `decisions.json` y este README (y la spec afectada), después el código. El artifact es la vista cómoda de las mismas decisiones; si se cambia algo allí, hay que reflejarlo aquí.

---

## 2. Diagnóstico de la versión actual (1.0.2)

Ordenado por impacto. Las rutas son las del código leído el 2026-10-24.

| # | Hallazgo | Dónde | Impacto |
|---|---|---|---|
| 1 | **El visor no muestra lo que se guarda.** `PreviewView` usa `FILL_CENTER` a pantalla completa (≈20:9) mientras `ImageCapture` sale en 4:3 por defecto. No hay `ViewPort` compartido. En pantalla se ve un recorte alto y estrecho; el archivo es más ancho y «más corto». | `core/camera/.../CameraXManager.kt`, `feature/camera/.../components/CameraViewfinder.kt` | Alto |
| 2 | **Material You pisa la marca.** `GeoNoteCamTheme(dynamicColor = true)`: en Android 12+ la app toma los colores del fondo de pantalla; el ámbar de `Color.kt` nunca se ve. | `core/designsystem/.../theme/Theme.kt` | Alto |
| 3 | **La previsualización de la marca no es fiel.** Overlay Compose a 12sp con padding propio vs. motor Canvas a 24px × escala. | `WatermarkOverlayPreview.kt` vs `core/watermark/.../CanvasWatermarkRenderer.kt` | Medio |
| 4 | **Tope de resolución en 4096 px.** `MAX_DIMENSION_LIMIT = 4096` submuestrea sensores de 50 MP a la cuarta parte de los píxeles. | `core/watermark/.../DefaultWatermarkEngine.kt` | Medio |
| 5 | **Zoom ciego al hardware.** Límite fijo 8x, sin leer `ZoomState`, sin 0.5x, solo presets 1x/2x y pellizco. | `CameraViewModel.kt` | Medio |
| 6 | **Faltan controles de cámara.** Sin enfoque táctil, exposición, bloqueo AE/AF, cuadrícula, nivel, temporizador ni disparo por volumen. | `feature/camera` | Medio |
| 7 | **Marca de agua de un solo estilo.** Tarjeta negra, 4 esquinas, 3 formatos de fecha, coordenadas solo decimales, altitud solo en metros; etiquetas «GPS:», «Alt:», «Lat/Lon» fijas en código. | `core/model/WatermarkConfig.kt`, `TextLayoutHelper.kt` | Bajo |
| 8 | **Galería mínima y ficha incompleta.** Solo la última foto; la ficha no muestra dirección ni nota porque no se escriben en EXIF; fotos mezcladas en `DCIM/Camera`. | `core/storage/...` | Bajo |
| 9 | **Navegación y ajustes planos.** `when` manual en `MainActivity`; Ajustes es una columna con scroll sin vista previa ni ajustes de cámara. | `app/MainActivity.kt`, `feature/settings/.../SettingsScreen.kt` | Bajo |

---

## 3. Decisiones tomadas (preguntas Q-01 a Q-17)

| ID | Pregunta | Decisión | ¿Recomendada? |
|---|---|---|---|
| Q-01 | Dirección visual del Design System 2.0 | Expedición: grafito profundo + naranja señal, Archivo + IBM Plex Mono | Sí |
| Q-02 | Color dinámico (Material You) | Apagado por defecto, activable en General | Sí |
| Q-03 | Carpeta de guardado | DCIM/GeoNoteCam | Sí |
| Q-04 | Relación de aspecto por defecto | 4:3 | Sí |
| Q-05 | ¿Guardar también una copia original sin marca? | No | Sí |
| Q-06 | Tope de resolución de 4096 px | Quitarlo con guardas de memoria | Sí |
| Q-07 | Navegación | Navigation Compose con rutas tipadas | Sí |
| Q-08 | Perfiles de marca | Hasta 5 perfiles | Sí |
| Q-09 | Importar fotos existentes para estamparlas | Sí, en 2.0 (P2) | Sí |
| Q-10 | Logo de empresa en la marca | Sí (P2) | Sí |
| Q-11 | Miniatura de mapa en la marca | Descartar | No (eligió otra opción) |
| Q-12 | Formatos de coordenadas | DD + DMS + DDM + UTM | Sí |
| Q-13 | Tipografías | Empaquetar las fuentes de la dirección elegida (OFL, ~300 KB) | Sí |
| Q-14 | Estrategia de lanzamiento | Todo en 2.0.0 | No (eligió otra opción) |
| Q-15 | Idiomas | Mantener español e inglés | Sí |
| Q-16 | HDR / Noche por extensiones de CameraX | Evaluar en 2.1 | Sí |
| Q-17 | Icono de la app y gráfico de tienda | Conservar el pin con lente y recolorearlo con la dirección elegida | Sí |


Implicaciones directas:

- **Lanzamiento único 2.0.0** con las cuatro fases (no hay 2.1 intermedio). La beta interna se hace tras la fase 3.
- **F-14** queda reducida a la selfie espejada; HDR/Noche por `camera-extensions` se evalúa después del 2.0.
- **F-25** (mapa en la marca) y **F-43** (pruebas de UI en emulador) quedan fuera del alcance: deben aparecer en «Fuera de alcance» de las specs `015` y `011` respectivamente.

---

## 4. Design System 2.0 · dirección «Expedición»

Instrumento de campo: grafito profundo, naranja señal de alta visibilidad bajo el sol, datos en monoespaciada, controles grandes y rectos (usables con guantes). La cámara es siempre oscura; Ajustes y Galería siguen el tema del usuario (claro / oscuro / sistema). Color dinámico apagado por defecto (Q-02), activable en Ajustes > General.

### Tokens de color

| Token (M3) | Oscuro (cámara y tema oscuro) | Claro | Uso |
|---|---|---|---|
| background | `#0F1214` | `#F5F6F7` | Fondo de pantalla |
| surface | `#1A1F23` | `#FFFFFF` | Tarjetas, hojas inferiores |
| surfaceVariant | `#262C31` | `#E9ECEF` | Chips inactivos, pistas de deslizadores |
| onSurface | `#F2F4F5` | `#15181B` | Texto principal |
| onSurfaceVariant | `#9BA4AC` | `#5B6670` | Texto secundario, iconos inactivos |
| primary (acento) | `#FF7A1A` | `#E8640F` | Chips activos, disparador, anillo de enfoque, deslizadores |
| onPrimary | `#1A0E00` | `#FFFFFF` | Texto sobre acento |
| secondary (info) | `#5FB6FF` | `#1F6FD0` | Datos informativos, punto de flash del icono |
| tertiary (éxito) | `#4FD18B` | `#1F8F5A` | Nivel de horizonte nivelado, confirmaciones |
| warning (extensión) | `#E0B04C` | `#C27A00` | Avisos (no es un slot M3: se expone en `GeoNoteCamColors`) |
| error | `#F07B6C` | `#C8402F` | Errores, acciones destructivas |
| outline | `rgba(255,255,255,.14)` | `#D5DAE0` | Bordes de chips y filas |
| overlay (cámara) | `rgba(20,24,28,.78)` | — | Fondo de chips sobre el visor |

Los semánticos (éxito, aviso, error) se mantienen separados del acento. Se definen en `Color.kt` como esquemas `lightColorScheme` / `darkColorScheme` propios; los que no tienen slot M3 van en una clase `GeoNoteCamColors` expuesta por `CompositionLocal`.

### Tipografía, forma y espaciado

- **Archivo** (400, 500, 600, 700, 800) para toda la interfaz; **IBM Plex Mono** (400, 500, 600) para coordenadas, hora, altitud y rumbo. Ambas con licencia OFL, empaquetadas en `core/designsystem/src/main/res/font` (sin descarga, igual en GMS y HMS, Q-13).
- Escala: display 36sp/800 · headline 28sp/700 · title 22sp/700 · body 16sp/500 · label 12sp/700 mayúsculas con tracking 0.1em · data 14sp mono.
- Radios: base 10 dp, chips 8 dp, hojas inferiores y diálogos 16 dp, disparador circular. Espaciado 4/8/12/16/24/32 dp. Objetivo táctil mínimo 48 dp; disparador 76 dp.

### Componentes nuevos en `core/designsystem`

`GeoNoteCamChip` (filtro/selector), `GeoNoteCamSegmented`, `GeoNoteCamSlider` (horizontal y vertical), `GeoNoteCamSettingsRow` (icono + título + subtítulo + control), `GeoNoteCamSectionHeader`, `GeoNoteCamBottomSheet`, `GeoNoteCamZoomDial`, `FocusRing`, `WatermarkPreviewCard`. Se mantienen y re-estilizan `GeoNoteCamShutterButton`, `GeoNoteCamCircleIconButton`, `GeoNoteCamSectionCard`, `GeoNoteCamAlertDialog`, `GeoNoteCamTopAppBar`. Todos reciben los textos por parámetro y tienen `@Preview` claro y oscuro.

### Icono y gráfico de tienda (Q-17)

Se conserva el pin con lente (`app/src/prod/res/drawable/ic_launcher_foreground.xml`) y se recolorea: fondo `#0F1214`, pin `#FF7A1A`, bisel y lente `#262C31`, pupila `#0F1214` con anillo `#FF7A1A`, punto de flash `#5FB6FF`, retícula blanca. Se regeneran las tres capas del icono adaptativo (fondo, primer plano, monocromo), la pantalla de inicio y el gráfico de tienda 1024×500 con capturas de la interfaz nueva. Los sabores `dev` y `qa` conservan un distintivo propio.

---

## 5. Épicas y catálogo de funcionalidades

- **E1 · Design System 2.0.** Identidad visual nueva aplicada con tokens y componentes compartidos.
- **E2 · Cámara: encuadre y captura.** Lo que pediste: relaciones de aspecto fieles, enfoque, brillo, cuadrícula, zoom mejor y más.
- **E3 · Marca de agua: estilo, campos y formatos.** De un estilo fijo a plantillas, formatos de coordenadas, unidades, campos nuevos y logo.
- **E4 · Notas, perfiles y productividad.** Trabajar más rápido en campo sin abrir Ajustes.
- **E5 · Galería e importación.** Ver, buscar y compartir las fotos de la app; estampar fotos existentes.
- **E6 · Ajustes y preferencias.** Ajustes con vista previa en vivo, pestañas y preferencias de cámara y generales.
- **E7 · Arquitectura, calidad y entrega.** Cimientos para que todo lo anterior entre limpio y se pueda probar.

Resultado de la decisión: **41 aceptadas**, **1 a modificar**, **2 rechazadas**. El detalle (por qué, cómo encaja, riesgos) está en [`features.md`](features.md).

| ID | Épica | Funcionalidad | Prio. | Esf. | Decisión | Spec | Nota |
|---|---|---|---|---|---|---|---|
| F-01 | E1 | Tokens y tema 2.0 (color propio, fuentes, formas) | P1 | M | Aceptada | `010-design-system-2` |  |
| F-02 | E1 | Biblioteca de componentes nuevos | P1 | M | Aceptada | `010-design-system-2` |  |
| F-03 | E1 | Tema claro / oscuro / sistema elegible; cámara siempre oscura | P2 | S | Aceptada | `010-design-system-2` |  |
| F-04 | E1 | Interruptor «Usar colores del sistema (Material You)» apagado por defecto | P2 | S | Aceptada | `010-design-system-2` | Material You apagado por defecto (Q-02). |
| F-05 | E2 | Relación de aspecto 4:3 · 16:9 · 1:1 · Full con visor fiel (WYSIWYG) | P1 | L | Aceptada | `012-camera-aspect-ratio-wysiwyg` | Relación por defecto 4:3 (Q-04). |
| F-06 | E2 | Enfoque táctil con anillo y bloqueo AE/AF | P1 | M | Aceptada | `013-camera-focus-exposure-zoom` |  |
| F-07 | E2 | Compensación de exposición (subir/bajar brillo) | P1 | M | Aceptada | `013-camera-focus-exposure-zoom` |  |
| F-08 | E2 | Cuadrículas de composición | P1 | S | Aceptada | `014-camera-composition-aids` |  |
| F-09 | E2 | Nivel de horizonte | P2 | M | Aceptada | `014-camera-composition-aids` |  |
| F-10 | E2 | Dial de zoom con rango real del dispositivo y 0.5x | P1 | M | Aceptada | `013-camera-focus-exposure-zoom` |  |
| F-11 | E2 | Temporizador 3 s / 10 s con cuenta regresiva | P2 | S | Aceptada | `014-camera-composition-aids` |  |
| F-12 | E2 | Disparo con botones de volumen, háptica y sonido de obturador | P2 | S | Aceptada | `014-camera-composition-aids` |  |
| F-13 | E2 | Resolución máxima real y calidad JPEG elegible | P1 | M | Aceptada | `012-camera-aspect-ratio-wysiwyg` | Quitar el tope de 4096 px con guardas de memoria (Q-06). |
| F-14 | E2 | Selfie espejada opcional y HDR / Noche por extensiones | P3 | M | Modificar | `014-camera-composition-aids` | Solo selfie espejada en 2.0. HDR/Noche por extensiones se evalúa en 2.1 (Q-16). |
| F-15 | E3 | Plantillas de marca: Clásica, Banda, Mínima, Etiqueta | P1 | L | Aceptada | `015-watermark-styles-fields-formats` |  |
| F-16 | E3 | Vista previa fiel: visor y Ajustes usan la misma spec que el motor | P1 | M | Aceptada | `012-camera-aspect-ratio-wysiwyg` |  |
| F-17 | E3 | Seis posiciones y margen configurable | P2 | S | Aceptada | `015-watermark-styles-fields-formats` |  |
| F-18 | E3 | Formatos de coordenadas: DD · DMS · DDM · UTM | P1 | M | Aceptada | `015-watermark-styles-fields-formats` | DD + DMS + DDM + UTM (Q-12). |
| F-19 | E3 | Fecha ampliada (presets, patrón propio, 12/24 h, zona horaria) y altitud en m / ft | P1 | S | Aceptada | `015-watermark-styles-fields-formats` |  |
| F-20 | E3 | Formato de dirección | P2 | S | Aceptada | `015-watermark-styles-fields-formats` |  |
| F-21 | E3 | Campos nuevos: rumbo (brújula), precisión GPS, proyecto, autor, contador, zona horaria | P1 | M | Aceptada | `015-watermark-styles-fields-formats` |  |
| F-22 | E3 | Logo de empresa en la marca | P2 | M | Aceptada | `015-watermark-styles-fields-formats` | Logo de empresa confirmado (Q-10). |
| F-23 | E3 | Etiquetas localizables y orden de campos arrastrable | P2 | S | Aceptada | `015-watermark-styles-fields-formats` |  |
| F-24 | E3 | Escribir dirección, nota, proyecto y rumbo en EXIF | P1 | S | Aceptada | `015-watermark-styles-fields-formats` |  |
| F-25 | E3 | Miniatura de mapa dentro de la marca | P3 | L | Rechazada | — | Descartado: miniatura de mapa fuera del producto (Q-11). |
| F-26 | E4 | Nota rápida desde la cámara | P1 | S | Aceptada | `016-settings-redesign-notes-profiles` |  |
| F-27 | E4 | Notas recientes y favoritas | P2 | S | Aceptada | `016-settings-redesign-notes-profiles` |  |
| F-28 | E4 | Perfiles de marca con cambio rápido | P2 | L | Aceptada | `016-settings-redesign-notes-profiles` | Hasta 5 perfiles (Q-08). |
| F-29 | E4 | Contador de fotos por proyecto | P3 | S | Aceptada | `016-settings-redesign-notes-profiles` |  |
| F-30 | E5 | Carpeta propia DCIM/GeoNoteCam | P1 | S | Aceptada | `017-gallery-grid-details-sharing` | Carpeta DCIM/GeoNoteCam (Q-03). |
| F-31 | E5 | Galería de la app: rejilla por día, selección múltiple, compartir y borrar en lote | P2 | M | Aceptada | `017-gallery-grid-details-sharing` |  |
| F-32 | E5 | Visor con deslizamiento entre fotos | P2 | S | Aceptada | `017-gallery-grid-details-sharing` |  |
| F-33 | E5 | Ficha completa: dirección, nota, abrir en mapa, copiar coordenadas | P1 | S | Aceptada | `017-gallery-grid-details-sharing` |  |
| F-34 | E5 | Compartir sin ubicación (privacidad) | P2 | S | Aceptada | `017-gallery-grid-details-sharing` |  |
| F-35 | E5 | Estampar una foto existente (importar de la galería) | P2 | L | Aceptada | `018-stamp-existing-photo` | Importar fotos existentes en 2.0 (Q-09). |
| F-36 | E6 | Ajustes rediseñados: vista previa fija y pestañas | P1 | M | Aceptada | `016-settings-redesign-notes-profiles` |  |
| F-37 | E6 | Pestaña Cámara | P1 | S | Aceptada | `016-settings-redesign-notes-profiles` |  |
| F-38 | E6 | Pestaña General | P2 | S | Aceptada | `016-settings-redesign-notes-profiles` |  |
| F-39 | E7 | Navigation Compose con rutas tipadas | P1 | M | Aceptada | `011-app-navigation-preferences-v2` | Navigation Compose con rutas tipadas (Q-07). |
| F-40 | E7 | Esquema de preferencias v2 con migración | P1 | M | Aceptada | `011-app-navigation-preferences-v2` |  |
| F-41 | E7 | Puertos nuevos, modelos puros y fakes | P1 | M | Aceptada | `011-app-navigation-preferences-v2` |  |
| F-42 | E7 | Telemetría y Remote Config para 2.0 | P1 | S | Aceptada | `011-app-navigation-preferences-v2` |  |
| F-43 | E7 | Pruebas de UI Compose en emulador para flujos críticos | P3 | M | Rechazada | — | No ahora; revisar tras el lanzamiento 2.0. |
| F-44 | E7 | Versión 2.0.0, notas de lanzamiento, capturas y privacidad | P1 | S | Aceptada | `018-stamp-existing-photo` | Todo en 2.0.0, sin lanzamiento 2.1 intermedio (Q-14). Icono recoloreado (Q-17). |


---

## 6. Encaje en la arquitectura

### Pipeline de captura WYSIWYG (F-05 + F-16)

1. **ViewPort compartido:** `Preview` e `ImageCapture` reciben la misma relación (4:3, 16:9, 1:1, Full) con `UseCaseGroup` + `ViewPort` y `ResolutionSelector`.
2. **Visor letterbox:** el `PreviewView` se ajusta (`FIT_CENTER`) dentro de un contenedor con esa proporción: lo que se ve es la foto.
3. **Overlay desde la spec:** `WatermarkLayoutSpec` (Kotlin puro) dibuja la marca en Compose exactamente donde quedará.
4. **`CapturedPhoto` + `cropRect`:** el adaptador entrega bytes y el rectángulo de recorte del ViewPort (datos puros).
5. **Motor:** `DefaultWatermarkEngine` recorta por `cropRect`, rota, calcula la misma spec y dibuja con Canvas.
6. **Storage + EXIF v2:** MediaStore en `DCIM/GeoNoteCam` con fecha, GPS, rumbo, dirección y nota en EXIF.

### Puertos y modelos (`:core:model`, JVM puro)

| Puerto / modelo | Cambio | Funcionalidades |
|---|---|---|
| `CameraRepository` | + `setAspectRatio`, `focusAt(xNorm, yNorm, lock)`, `setExposureCompensation`, `observeZoomState`, `observeExposureState` | F-05 F-06 F-07 F-10 |
| `DeviceSensorPort` | Nuevo. Absorbe `OrientationSensorPort`; añade `observeTilt` y `observeHeading` | F-09 F-21 |
| `CameraPreferencesRepository` | Nuevo. Preferencias de cámara (ratio, cuadrícula, temporizador, calidad, carpeta…) | F-37 F-08 F-13 F-30 |
| `SettingsRepository` | + perfiles (`observeProfiles`, `setActiveProfile`, `upsert`, `delete`), máximo 5 | F-28 |
| `PhotoStorageRepository` | + `listPhotos`, `readPhoto`, `createShareCopy`; `PhotoDetailInfo` completo | F-31 F-33 F-34 F-35 |
| `LogoRepository` | Nuevo. Guardar, leer y borrar el logo | F-22 |
| `WatermarkEngine` | Misma firma; config con plantilla y estilo; respeta `cropRect` y logo | F-15 F-16 F-22 |
| Modelos nuevos | `AspectRatioMode`, `GridMode`, `WatermarkTemplate`, `WatermarkStyle`, `WatermarkLayoutSpec`, `CoordinateFormat`, `UnitSystem`, `AddressFormat`, `TiltReading`, `HeadingReading`, `ZoomState`, `ExposureState`, `WatermarkProfile`, `WatermarkLabels` | E2 E3 E4 |

### Módulos afectados

| Módulo | Qué cambia |
|---|---|
| `core:designsystem` | Tokens 2.0, fuentes, 9 componentes nuevos, tema sin color dinámico por defecto |
| `core:camera` | ViewPort/ResolutionSelector, FocusMetering, exposición, ZoomState, sensores (inclinación, rumbo), sonido de obturador |
| `core:watermark` | Renderers por plantilla, recorte por cropRect, logo, escala por memoria disponible, etiquetas inyectadas |
| `core:storage` | Carpeta propia, listado paginado, lectura para importar, copia sin GPS, EXIF ampliado |
| `core:datastore` | Proto v2 (`WatermarkPreferences` v2, `CameraPreferences`, `AppPreferences`), migración desde v1 con test sobre un `.pb` real, mappers |
| `core:telemetry` | Flags nuevos en `RemoteAppConfig` (GMS y HMS); `docs/remote_config_template.json` |
| `core:testing` | Un Fake por puerto nuevo o ampliado |
| `feature:camera` | Selector de ratio, enfoque/exposición, cuadrícula, nivel, dial de zoom, temporizador, nota rápida, perfiles |
| `feature:settings` | Pestañas (Campos · Estilo · Cámara · General), vista previa fija, casos de uso nuevos |
| `feature:gallery` | Rejilla, pager, ficha completa, importar y estampar, compartir sin ubicación |
| `app` | Navigation Compose con rutas tipadas, tema por preferencia, teclas de volumen, versión 2.0.0 |

### Dependencias nuevas permitidas

`androidx.navigation:navigation-compose` 2.8+ y `kotlinx-serialization` (rutas tipadas) · fuentes OFL empaquetadas. `camera-extensions` **no** entra en 2.0 (Q-16). Sin Room, sin librerías de imágenes, sin mapas. Todas Apache 2.0 u OFL, registradas en `gradle/libs.versions.toml`.

### Telemetría y Remote Config

Eventos por feature en `telemetry/*Analytics.kt`: `aspect_ratio_changed`, `focus_tapped`, `exposure_changed`, `grid_mode_changed`, `level_toggled`, `timer_used`, `template_selected`, `profile_switched`, `note_quick_edited`, `photo_imported`, `shared_without_location`, `logo_set`. Flags en `RemoteAppConfig`: `isLogoEnabled`, `isImportEnabled`, `enabledTemplates`, `isHdrEnabled` (apagado), `maxProfiles` (5). Propiedad de usuario `design_direction = expedition`.

---

## 7. Secuencia de specs y fases

| Spec | Nombre | Funcionalidades | Fase | Esfuerzo |
|---|---|---|---|---|
| 010 | `010-design-system-2` | F-01 F-02 F-03 F-04 | 1 | M |
| 011 | `011-app-navigation-preferences-v2` | F-39 F-40 F-41 F-42 | 1 | M |
| 012 | `012-camera-aspect-ratio-wysiwyg` | F-05 F-13 F-16 | 2 | L |
| 013 | `013-camera-focus-exposure-zoom` | F-06 F-07 F-10 | 2 | M |
| 014 | `014-camera-composition-aids` | F-08 F-09 F-11 F-12 F-14 | 2 | M |
| 015 | `015-watermark-styles-fields-formats` | F-15 F-17 F-18 F-19 F-20 F-21 F-22 F-23 F-24 | 3 | L |
| 016 | `016-settings-redesign-notes-profiles` | F-26 F-27 F-28 F-29 F-36 F-37 F-38 | 3 | L |
| 017 | `017-gallery-grid-details-sharing` | F-30 F-31 F-32 F-33 F-34 | 4 | M |
| 018 | `018-stamp-existing-photo` | F-35 F-44 | 4 | M |


- **Fase 0 · Decisiones:** hecha (este documento).
- **Fase 1 · Cimientos (2–3 semanas):** `010` y `011`. Resultado: la app con el estilo nuevo y las mismas funciones; navegación tipada, preferencias v2, puertos y fakes listos.
- **Fase 2 · Cámara pro (3–4 semanas):** `012`, `013`, `014`. `F-30` (carpeta propia) se adelanta aquí porque condiciona dónde caen las fotos nuevas.
- **Fase 3 · Marca y ajustes (3–4 semanas):** `015`, `016`. Beta interna de 2.0.
- **Fase 4 · Galería e importación (2–3 semanas):** `017`, `018`. Lanzamiento **2.0.0** en Google Play y AppGallery con las cuatro fases (Q-14). Después: evaluar HDR/Noche (2.1).

Cada spec declara en «Fuera de alcance» lo rechazado que le toque (F-25 en `015`, F-43 en `011`, mapa y HDR donde corresponda).

---

## 8. Referencias de la competencia usadas al proponer

Fichas públicas de Timestamp Camera (formatos, fuentes, logo, mapa, brújula, altitud), GPS Map Camera (plantillas, mapa, clima, brújula, estampar fotos de galería) y Solocator (rumbo, UTM/MGRS, proyecto y autor, galería propia con búsqueda, copia original). Sirvieron para fijar la paridad mínima (plantillas, logo, importación, rumbo, UTM) y los diferenciadores (encuadre WYSIWYG con la marca, perfiles, compartir sin ubicación, vista previa fiel).

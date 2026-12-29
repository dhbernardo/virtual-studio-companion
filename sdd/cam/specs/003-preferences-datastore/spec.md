# Especificación: 003-preferences-datastore

## 1. Resumen Ejecutivo y Contexto
La funcionalidad **003-preferences-datastore** provee la capa de configuración y persistencia de preferencias de usuario de **GeoNote Cam**, asegurando que las elecciones de personalización de la marca de agua (campos visibles, nota personalizada, formato de fecha y posición en pantalla) se conserven de manera segura, transaccional y fuertemente tipada.

Implementa **Jetpack Proto DataStore** en `:core:datastore` con esquemas Protocol Buffers (`.proto`), garantizando lecturas reactivas asíncronas vía Kotlin `Flow` e inmunidad a problemas de concurrencia e inconsistencia de tipos presentes en las tradicionales SharedPreferences. Además, ofrece la interfaz gráfica de usuario `SettingsScreen` en `feature:settings:presentation`, construida en Jetpack Compose con Material Design 3 y cero strings quemados, permitiendo una experiencia de configuración fluida con guardado reactivo instantáneo.

### Usuarios y Actores
- **Fotógrafo / Usuario en Terreno:** Ajusta qué metadatos desea que aparezcan en sus fotografías (ej. activar solo coordenadas y fecha, o agregar una nota fija de inspección como "Auditoría Obra 42").
- **Visor de Cámara y Motor de Marca de Agua (Consumidores Internos):** Observan reactivamente el flujo de `WatermarkConfig` para actualizar la previsualización del overlay en tiempo real y el renderizado final sobre el Bitmap.

### Historias de Usuario
- **HU-01:** Como usuario en terreno, quiero activar o desactivar la fecha, dirección o coordenadas GPS con un simple switch, para estampar únicamente la información relevante para mi tarea.
- **HU-02:** Como usuario en terreno, quiero escribir una nota personalizada que se guarde automáticamente y aparezca en todas las fotos que capture.
- **HU-03:** Como usuario, quiero elegir el formato de fecha y la esquina de la foto donde se posicionará la marca de agua, para adaptarla a los requerimientos de mis reportes.
- **HU-04:** Como usuario, quiero poder restablecer toda la configuración a los valores de fábrica si deseo volver al estado original.

---

## 2. Requisitos Funcionales (EARS + Criterios de Aceptación)

### RF-001: Persistencia Tipada con Proto DataStore
- **Tipo EARS:** State-driven
- **Definición:** MIENTRAS la aplicación esté en uso, el sistema DEBE almacenar y recuperar las preferencias de la marca de agua utilizando Jetpack Proto DataStore basado en un esquema Protocol Buffers (`watermark_preferences.proto`) tipado y libre de strings arbitrarios de claves.
- **Criterios de Aceptación (Gherkin):**
  - **DADO QUE** se inicia la aplicación por primera vez
  - **CUANDO** se lee la configuración de preferencias
  - **ENTONCES** debe retornar la configuración por defecto con todos los campos activos (`isDateTimeEnabled = true`, `isLocationEnabled = true`, `isCoordinatesEnabled = true`, `isAltitudeEnabled = true`, `isNoteEnabled = true`, posición `BOTTOM_LEFT`)
  - **Y** las lecturas deben ser no bloqueantes y ejecutadas en hilos de I/O.

### RF-002: Emisión Reactiva de Preferencias (Flow)
- **Tipo EARS:** Ubiquitous
- **Definición:** El sistema DEBE exponer un flujo continuo `Flow<WatermarkConfig>` desde el repositorio hacia la arquitectura, emitiendo el valor actual al suscribirse y cada vez que ocurra una mutación en disco.
- **Criterios de Aceptación (Gherkin):**
  - **DADO QUE** la pantalla de cámara y la pantalla de ajustes están suscritas a `observeWatermarkConfig()`
  - **CUANDO** el usuario modifica un ajuste en la pantalla de configuración
  - **ENTONCES** el nuevo valor debe propagarse reactivamente en tiempo real a todos los observadores en menos de 50 ms.

### RF-003: Guardado Reactivo Instantáneo (Auto-Save)
- **Tipo EARS:** Event-driven
- **Definición:** CUANDO el usuario interactúe con un control (conmutar un switch, cambiar un selector o escribir en el campo de nota), el sistema DEBE persistir la mutación de forma atómica en Proto DataStore en segundo plano (`Dispatchers.IO`) sin requerir botones de guardado manual.
- **Criterios de Aceptación (Gherkin):**
  - **DADO QUE** el usuario está en la pantalla de ajustes
  - **CUANDO** conmuta el switch de "Coordenadas GPS" o "Altitud"
  - **ENTONCES** la preferencia debe persistirse inmediatamente en disco
  - **Y** si la aplicación se reinicia, el estado debe conservarse actualizado.

### RF-004: Pantalla de Ajustes con Material Design 3 (SettingsScreen)
- **Tipo EARS:** State-driven
- **Definición:** MIENTRAS el usuario esté en la pantalla de ajustes, el sistema DEBE presentar los controles organizados en tarjetas temáticas M3:
  1. *Campos Visibles:* Switches con iconos para Fecha/Hora, Dirección, Coordenadas, Altitud y Nota.
  2. *Formato y Posición:* Selector de formato de fecha (`yyyy-MM-dd HH:mm:ss`, `dd/MM/yyyy hh:mm a`, `MM/dd/yyyy HH:mm`) y selector de posición (`BOTTOM_LEFT`, `BOTTOM_RIGHT`, `TOP_LEFT`, `TOP_RIGHT`).
  3. *Nota Personalizada:* Campo de texto editable con contador de caracteres dinámico gobernado por la longitud máxima de `RemoteConfigRepository` (default: 100 caracteres).
- **Criterios de Aceptación (Gherkin):**
  - **DADO QUE** el usuario ingresa a `SettingsScreen`
  - **CUANDO** visualiza las opciones
  - **ENTONCES** todos los textos deben provenir de `strings.xml` (soporte bilingüe ES/EN) sin literales quemados
  - **Y** los controles deben reflejar el estado actual emitido por `SettingsViewModel`.
  - **DADO QUE** `RemoteConfigRepository` emite una configuración con `maxCustomNoteLength`
  - **CUANDO** se renderiza el campo de nota personalizada en `SettingsScreen`
  - **ENTONCES** el contador de caracteres y el límite de truncado deben ajustarse reactivamente al valor de `maxCustomNoteLength`
  - **Y** al pulsar el botón de retorno de la barra superior o presionar el botón físico/gesto de atrás del sistema Android (`BackHandler`), el sistema debe retornar a la pantalla previa sin salir de la aplicación.

### RF-005: Restablecimiento de Configuración de Fábrica
- **Tipo EARS:** Event-driven
- **Definición:** CUANDO el usuario presione el botón de "Restablecer valores predeterminados", el sistema DEBE desplegar un diálogo de confirmación y, si es aceptado, sobreescribir la configuración de Proto DataStore con los valores originales de fábrica.
- **Criterios de Aceptación (Gherkin):**
  - **DADO QUE** el usuario tiene opciones modificadas y una nota personalizada guardada
  - **CUANDO** pulsa restablecer y confirma en el diálogo
  - **ENTONCES** todos los switches deben volver a estar activos, la nota debe quedar vacía y la posición restablecerse a `BOTTOM_LEFT`.

### RF-006: Manejo de Corrupción de Datos (CorruptionHandler)
- **Tipo EARS:** Unwanted event
- **Definición:** SI el archivo en disco de DataStore sufre corrupción de bytes (`CorruptionException`), ENTONCES el sistema DEBE capturar la excepción mediante un `CorruptionHandler` configurado y regenerar el esquema con los valores predeterminados sin lanzar crash.
- **Criterios de Aceptación (Gherkin):**
  - **DADO QUE** el archivo en disco contiene bytes corruptos o incompletos
  - **CUANDO** DataStore intenta deserializar el archivo
  - **ENTONCES** debe activar el `CorruptionHandler`
  - **Y** retornar `WatermarkPreferences.getDefaultInstance()` permitiendo que la aplicación continúe funcionando normalmente.

### RF-007: Aislamiento Estricto de Dominio e Implementación de Adaptador `SettingsRepository`
- **Tipo EARS:** Ubiquitous
- **Definición:** El sistema DEBE implementar en `:core:datastore` la interfaz abstracta `SettingsRepository` (definida en el módulo puro `:core:model`), utilizando exclusivamente el modelo inmutable `WatermarkConfig` de `:core:model` y sin que ninguna clase generada por Protobuf ni dependencias de `androidx.datastore.*` contaminen los casos de uso ni la capa de dominio.
- **Criterios de Aceptación (Gherkin):**
  - **DADO QUE** se compila el módulo de dominio
  - **CUANDO** se analiza el código fuente
  - **ENTONCES** no debe existir ninguna referencia a clases `.proto` ni a DataStore
  - **Y** la serialización debe estar totalmente encapsulada en el adaptador `:core:datastore`.

### RF-008: Observabilidad y Telemetría de Ajustes
- **Tipo EARS:** Event-driven
- **Definición:** CUANDO se acceda a la pantalla de ajustes (`SettingsScreen`), el sistema DEBE registrar el evento de vista de pantalla (`screen_view` con `screen_name = "settings"`). CUANDO el usuario conmute cualquier switch de metadatos o modifique el formato/posición, el sistema DEBE registrar el evento `setting_toggled` con `setting_key` y `setting_value`. CUANDO el usuario confirme el restablecimiento a valores de fábrica, el sistema DEBE registrar `settings_reset`. SI ocurre un error no fatal en actualización de ajustes, el sistema DEBE reportar la excepción a `CrashReporter.recordException`.
- **Criterios de Aceptación (Gherkin):**
  - **DADO QUE** `SettingsViewModel` se inicializa
  - **CUANDO** se expone el estado inicial
  - **ENTONCES** debe registrar `screen_view` con `screen_name = "settings"` en `AnalyticsTracker`.
  - **DADO QUE** el usuario modifica un ajuste (fecha/hora, ubicación, coordenadas, altitud, nota, formato o posición)
  - **CUANDO** se actualiza la configuración
  - **ENTONCES** debe registrar `setting_toggled` en `AnalyticsTracker` con la clave del ajuste y su valor.
  - **DADO QUE** el usuario confirma el diálogo de reseteo
  - **CUANDO** se restablecen los ajustes
  - **ENTONCES** debe registrar `settings_reset` en `AnalyticsTracker`.
  - **DADO QUE** ocurre un fallo no fatal al actualizar o reiniciar ajustes
  - **CUANDO** se detecta una excepción
  - **ENTONCES** debe reportarse a `CrashReporter.recordException`.

---

## 3. Requisitos No Funcionales (RNF)

- **RNF-001 (Consistencia Transaccional ACID):** La persistencia con DataStore debe ser atómica; ante un cierre inesperado del proceso durante la escritura, el archivo no debe quedar en estado intermedio inconsistente.
- **RNF-002 (Cero Bloqueo de UI):** Todas las lecturas y escrituras deben ejecutarse en `Dispatchers.IO`. Prohibido el uso de `runBlocking` en hilos de UI.
- **RNF-003 (Cero Strings Quemados):** Todos los títulos, descripciones, opciones de desplegables y botones deben estar definidos en `res/values/strings.xml` y `res/values-en/strings.xml`.

---

## 4. Casos Límite (Edge Cases)

- **Nota personalizada con espacios en blanco o saltos de línea repetidos:** El guardado debe aplicar `.trim()` al inicio y final pero respetar saltos de línea intermedios.
- **Desactivación de todos los campos visibles:** Si el usuario desactiva todos los switches, la marca de agua no debe estampar texto pero tampoco debe arrojar excepciones.
- **Concurrencia de modificaciones rápidas:** Si el usuario teclea rápidamente en el campo de texto de la nota, las escrituras deben utilizar un debounce leve (300 ms) para evitar escrituras en disco en cada letra pulsada.

---

## 5. Fuera de Alcance (No-Go Zones)

- **NO se incluye:** Sincronización de preferencias en la nube (Google Drive o cuenta de usuario).
- **NO se incluye:** Múltiples perfiles o plantillas guardadas de marcas de agua (ej. "Perfil Trabajo" vs "Perfil Personal").
- **NO se incluye:** Selección de fuentes tipográficas externas TTF/OTF descargables desde internet.

---

## 6. Criterios de Finalización (Definition of Done)

- [ ] Esquema `watermark_preferences.proto` y serializador `WatermarkPreferencesSerializer` implementados en `:core:datastore`.
- [ ] Puerto `SettingsRepository` implementado con lectura reactiva (`Flow<WatermarkConfig>`) y escritura atómica.
- [ ] Casos de uso (`GetWatermarkConfigUseCase`, `UpdateWatermarkConfigUseCase`, `ResetWatermarkConfigUseCase`) testeados unitariamente con fakes al 100%.
- [ ] `SettingsViewModel` testeado con `Turbine` y `MainDispatcherRule`.
- [ ] `SettingsScreen` implementada en Compose con cero strings quemados y soporte bilingüe (ES/EN).
- [ ] `FakeSettingsRepository` creado en `:core:testing`.
- [ ] Suite de pruebas unitarias (`./gradlew testDevDebugUnitTest`) pasando en verde.
- [ ] Verificación de linter (`./gradlew ktlintCheck`) limpia.

---

## 7. Registro de Dudas y Aclaraciones

| ID | Pregunta / Decisión | Alternativa Seleccionada | Justificación |
|---|---|---|---|
| A-01 | ¿Qué opciones configurar en SettingsScreen? | **Switches de campos, nota con TextField, formato de fecha y posición en esquinas**. | Cubre todas las necesidades de personalización requeridas para peritajes e inspecciones en terreno. |
| A-02 | ¿Cómo persistir las modificaciones? | **Guardado reactivo instantáneo (Auto-save) en Dispatchers.IO**. | Brinda una experiencia de usuario moderna y sin fricciones, eliminando el riesgo de perder cambios. |
| A-03 | ¿Incluir restablecer a valores por defecto? | **Sí, botón con diálogo de confirmación**. | Permite al usuario regresar a la configuración segura de fábrica con un solo toque. |

# Especificación: 006-photo-storage

## 1. Resumen Ejecutivo y Contexto
La funcionalidad **006-photo-storage** es la encargada de la persistencia física en disco y registro en la galería del sistema de las fotografías estampadas producidas por **GeoNote Cam**. Asegura que cada imagen procesada (`WatermarkedPhoto`) sea registrada en la galería pública del dispositivo dentro del directorio estándar `DCIM/Camera` mediante la **MediaStore API** de Android moderna (compatible con Scoped Storage en Android 10+ / API 29+), permitiendo al usuario acceder a sus fotografías desde Google Fotos o cualquier visor del sistema.

Asimismo, esta funcionalidad es responsable de incrustar metadatos estándar **EXIF** en las cabeceras del archivo JPEG (fecha/hora, coordenadas GPS y marca de software "GeoNote Cam") y de implementar un **mecanismo de fallback transparente**: si la inserción en MediaStore falla por cualquier motivo (ej. base de datos de MediaStore bloqueada, almacenamiento externo no disponible o denegación de permisos en Android 8/9), la foto se resguarda inmediatamente en el almacenamiento privado de la aplicación (`context.getExternalFilesDir`), garantizando que la evidencia visual jamás se pierda.

### Usuarios y Actores
- **Fotógrafo / Usuario en Terreno:** Confía en que sus fotos queden guardadas inmediatamente en su galería fotográfica estándar junto a las capturas de la cámara del sistema.
- **Caso de Uso de Captura y Procesamiento (Consumidor Interno):** Orquesta el flujo entregando `WatermarkedPhoto` y `WatermarkMetadata` y recibiendo un `SavedPhoto` con la URI pública o privada.

### Historias de Usuario
- **HU-01:** Como usuario, quiero que mis fotos con marca de agua se guarden en la carpeta `DCIM/Camera` de mi galería, para encontrarlas fácilmente junto a mis fotos habituales.
- **HU-02:** Como usuario, quiero que la foto guardada contenga metadatos EXIF con la fecha y coordenadas GPS, para que plataformas como Google Fotos las ubiquen en el mapa.
- **HU-03:** Como usuario en condiciones adversas de almacenamiento, quiero que si la galería del sistema falla, la foto se guarde en almacenamiento seguro de la app sin perderse.

---

## 2. Requisitos Funcionales (EARS + Criterios de Aceptación)

### RF-001: Persistencia en MediaStore API (`DCIM/Camera`)
- **Tipo EARS:** Event-driven
- **Definición:** CUANDO se solicite guardar una fotografía estampada, en dispositivos con Android 8.0 a 9.0 (API 26 a 28) el sistema DEBE verificar el permiso `WRITE_EXTERNAL_STORAGE` (solicitándolo Just-In-Time si no fue otorgado previamente) y, si está concedido o si el dispositivo corre Android 10+ (API 29+ con Scoped Storage), DEBE registrar la imagen en la colección pública `MediaStore.Images.Media.EXTERNAL_CONTENT_URI` en la ruta relativa `DCIM/Camera`, asignando `MIME_TYPE = "image/jpeg"` y un nombre de archivo normalizado con timestamp (ej. `IMG_YYYYMMDD_HHMMSS.jpg`).
- **Criterios de Aceptación (Gherkin):**
  - **DADO QUE** se recibe un `WatermarkedPhoto` válido
  - **CUANDO** se invoca el guardado en el repositorio de almacenamiento
  - **ENTONCES** debe insertarse un registro en MediaStore en la carpeta `DCIM/Camera`
  - **Y** retornar un `AppResult.Success(SavedPhoto)` con la URI de contenido de la foto y `isPrivateFallback = false`.

### RF-002: Incrustación de Metadatos EXIF Estándar en Cabecera JPEG (con Altitud)
- **Tipo EARS:** Event-driven
- **Definición:** CUANDO se escriba el archivo JPEG, el sistema DEBE escribir mediante `ExifInterface` las etiquetas EXIF: fecha y hora original (`TAG_DATETIME_ORIGINAL`), coordenadas GPS con referencias cardinales (`TAG_GPS_LATITUDE`, `TAG_GPS_LONGITUDE`, `TAG_GPS_LATITUDE_REF`, `TAG_GPS_LONGITUDE_REF`), altitud y su referencia (`TAG_GPS_ALTITUDE`, `TAG_GPS_ALTITUDE_REF`) si existen en los metadatos, y la etiqueta de software (`TAG_SOFTWARE = "GeoNote Cam"`).
- **Criterios de Aceptación (Gherkin):**
  - **DADO QUE** la foto cuenta con metadatos de coordenadas GPS válidas (con altitud) y timestamp
  - **CUANDO** se completa la escritura del archivo
  - **ENTONCES** el archivo JPEG debe contener las etiquetas EXIF de latitud, longitud, altitud y fecha correctamente formateadas
  - **Y** la etiqueta `TAG_SOFTWARE` debe contener el valor `"GeoNote Cam"`.

### RF-003: Degradación Resiliente (Fallback) a Almacenamiento Privado
- **Tipo EARS:** Unwanted event
- **Definición:** SI la inserción en MediaStore arroja una excepción (`IOException`, fallo de ContentResolver) o el usuario deniega el permiso de almacenamiento en API 26-28, ENTONCES el sistema DEBE capturar el error y escribir de forma transparente el archivo en el directorio privado de la aplicación (`context.getExternalFilesDir(Environment.DIRECTORY_PICTURES)`), retornando la URI/File con `isPrivateFallback = true`.
- **Criterios de Aceptación (Gherkin):**
  - **DADO QUE** ocurre un error simulado o real al acceder a MediaStore o falta permiso en Android 8/9
  - **CUANDO** se ejecuta el caso de uso de guardado
  - **ENTONCES** el sistema no debe arrojar una excepción no controlada
  - **Y** debe resguardar el archivo JPEG en el almacenamiento privado de la app
  - **Y** retornar `AppResult.Success(SavedPhoto)` con `isPrivateFallback = true`.

### RF-004: Control de Estado Pendiente (`IS_PENDING`) en Android 10+
- **Tipo EARS:** State-driven
- **Definición:** MIENTRAS el flujo de bytes de la imagen se esté escribiendo en el `OutputStream` de MediaStore en dispositivos con API 29 o superior, el sistema DEBE configurar la columna `IS_PENDING = 1`, y actualizarla a `IS_PENDING = 0` únicamente tras vaciar y cerrar exitosamente el stream.
- **Criterios de Aceptación (Gherkin):**
  - **DADO QUE** el dispositivo ejecuta Android 10 (API 29) o superior
  - **CUANDO** se inicia la inserción del archivo
  - **ENTONCES** el registro debe crearse con `IS_PENDING = 1`
  - **Y** tras completar la escritura y los metadatos EXIF, debe actualizarse a `IS_PENDING = 0`.

### RF-005: Operaciones de I/O No Bloqueantes en `Dispatchers.IO`
- **Tipo EARS:** Ubiquitous
- **Definición:** El sistema DEBE ejecutar todas las operaciones de acceso a disco, escritura de streams, consultas a `ContentResolver` y manipulación de EXIF estrictamente en `Dispatchers.IO`, garantizando cero impacto en la fluidez de la interfaz de usuario.
- **Criterios de Aceptación (Gherkin):**
  - **DADO QUE** se ejecuta el guardado de una foto de alta resolución
  - **CUANDO** se analiza el hilo de ejecución
  - **ENTONCES** jamás debe invocarse ninguna llamada de I/O en `Dispatchers.Main`.

### RF-006: Aislamiento Estricto de Dominio e Implementación de Adaptador `PhotoStorageRepository`
- **Tipo EARS:** Ubiquitous
- **Definición:** El sistema DEBE implementar en `:core:storage` el contrato abstracto `PhotoStorageRepository` (definido previamente en `:core:model`), confinando todas las clases de Android (`ContentResolver`, `Uri`, `ExifInterface`, `MediaStore`) al módulo `:core:storage`.
- **Criterios de Aceptación (Gherkin):**
  - **DADO QUE** se compila el módulo de dominio
  - **CUANDO** se verifica el contrato de almacenamiento
  - **ENTONCES** no debe existir ninguna dependencia de paquetes `android.provider.MediaStore` ni `android.content.*` en los casos de uso.

### RF-007: Eliminación Física y Lectura de Detalles de Foto
- **Tipo EARS:** Event-driven
- **Definición:** CUANDO se invoque la eliminación o consulta de ficha técnica de una fotografía persistida, el sistema DEBE ejecutar la operación en `Dispatchers.IO`: eliminando el archivo y el registro de MediaStore (o del almacenamiento privado) para `deletePhoto`, y extrayendo metadatos EXIF, dimensiones y peso en disco para construir `PhotoDetailInfo` en `getPhotoDetails`.
- **Criterios de Aceptación (Gherkin):**
  - **DADO QUE** existe una foto guardada en disco
  - **CUANDO** se invoca `getPhotoDetails(uri)`
  - **ENTONCES** debe retornar un `AppResult.Success(PhotoDetailInfo)` con fecha, dimensiones, peso formateado y metadatos EXIF
  - **Y** al invocar `deletePhoto(uri)`, debe eliminar el archivo físico y retornar `AppResult.Success(Unit)`.

---

## 3. Requisitos No Funcionales (RNF)

- **RNF-001 (Latencia de Guardado):** El guardado en disco y cierre de stream no debe superar los 350 ms para fotos de hasta 16 MB en memoria flash interna.
- **RNF-002 (Integridad de Archivo):** Si la escritura se interrumpe abruptamente (batería agotada o cierre forzado), el registro incompleto en MediaStore debe ser eliminado para no dejar archivos corruptos de 0 bytes.
- **RNF-003 (Compatibilidad de Versiones):** Soporte total desde `minSdk = 26` (Android 8.0) hasta `targetSdk = 35` (Android 15), aplicando Scoped Storage condicional a partir de API 29.

---

## 4. Casos Límite (Edge Cases)

- **Espacio insuficiente en disco:** Si el dispositivo carece de espacio (`ENOSPC`), el repositorio debe capturar la excepción y emitir un `StorageError.DiskFull` tipado informando al usuario.
- **Dispositivo conectado por MTP a una PC durante el guardado:** MediaStore debe registrar la foto sin bloqueos por concurrencia.
- **Metadatos GPS ausentes:** Si la foto no cuenta con coordenadas GPS, las etiquetas EXIF de GPS deben omitirse limpiamente sin arrojar `IllegalArgumentException`.

---

## 5. Fuera de Alcance (No-Go Zones)

- **NO se incluye:** Subida de fotos a servicios de almacenamiento en la nube (AWS S3, Firebase Storage, Google Drive).
- **NO se incluye:** Encriptación de archivos en disco (AES).
- **NO se incluye:** Gestión o eliminación masiva de fotos desde la galería.

---

## 6. Criterios de Finalización (Definition of Done)

- [ ] Contrato `PhotoStorageRepository` y DTOs `SavedPhoto` y `StorageError` incorporados en `:core:model`.
- [ ] Módulo `:core:storage` implementado con soporte de MediaStore (`DCIM/Camera`) y fallback resiliente a `getExternalFilesDir`.
- [ ] Escritor de metadatos EXIF implementado con `androidx.exifinterface`.
- [ ] Pruebas unitarias con stubs/fakes comprobando guardado exitoso y degradación resiliente ante `IOException`.
- [ ] `FakePhotoStorageRepository` creado en `:core:testing`.
- [ ] Suite de pruebas unitarias (`testDevDebugUnitTest`) pasando en verde.
- [ ] Verificación de linter (`ktlintCheck`) limpia.

---

## 7. Registro de Dudas y Aclaraciones

| ID | Pregunta / Decisión | Alternativa Seleccionada | Justificación |
|---|---|---|---|
| A-01 | ¿Dónde almacenar en la galería pública? | **Carpeta `DCIM/Camera`**. | Agrupa las fotos con la cámara nativa del teléfono, ofreciendo máxima accesibilidad al usuario en su carrete principal. |
| A-02 | ¿Escribir metadatos EXIF estándar? | **Sí, cabeceras completas (Fecha, GPS, GeoNote Cam)**. | Permite que visores externos y Google Fotos reconozcan la ubicación en el mapa y la fecha real de captura. |
| A-03 | ¿Mecanismo de fallback ante fallas? | **Sí, guardado transparente en almacenamiento privado**. | Garantiza resiliencia absoluta: la foto capturada jamás se pierde ante errores de base de datos de MediaStore. |

# Especificación: 004-location-geocoding

## 1. Resumen Ejecutivo y Contexto
La funcionalidad **004-location-geocoding** proporciona el subsistema de geolocalización y resolución de direcciones postales de **GeoNote Cam**, permitiendo vincular de manera fidedigna la ubicación geográfica del usuario a cada fotografía capturada.

Para garantizar **Paridad de Ecosistemas Móviles y Máxima Resiliencia (Principio 10 y Principio 4)**, GeoNote Cam implementa soporte multi-proveedor:
1. **Google Mobile Services (GMS):** A través de `com.google.android.gms.location.FusedLocationProviderClient`.
2. **Huawei Mobile Services (HMS):** A través de `com.huawei.hms.location.FusedLocationProviderClient` (Huawei Location Kit).
3. **Fallback Nativo AOSP:** A través de `android.location.LocationManager` del sistema operativo Android para dispositivos sin GMS ni HMS o cuando los proveedores de alta precisión no estén disponibles.

La característica fundamental de este módulo es su **resiliencia total ante fallos**: si el dispositivo pierde la conexión a internet, se encuentra en modo avión, o el servicio del `Geocoder` nativo falla, el sistema se degrada automáticamente a la representación decimal de coordenadas GPS (Latitud/Longitud), garantizando que la cámara siempre cuente con información geográfica para el estampado de marcas de agua. Adicionalmente, implementa una caché en memoria por proximidad geográfica para mitigar el consumo de batería y optimizar tiempos de respuesta.

### Usuarios y Actores
- **Fotógrafo / Inspector en Terreno:** Requiere registrar de forma fehaciente dónde se tomó cada fotografía (ej. auditorías, obras, peritajes, inspecciones de campo).
- **Subsistema de Marca de Agua (Consumidor Interno):** Consume reactivamente `LocationCoordinates` y `LocationAddress` para el renderizado del overlay en vivo y el estampado del Bitmap final.

### Historias de Usuario
- **HU-01:** Como usuario en terreno, quiero que la cámara detecte automáticamente mi ubicación y resuelva mi dirección postal en tiempo real en cualquier dispositivo Android (Google, Huawei o AOSP puro), para que aparezca estampada en mi fotografía sin escribirla manualmente.
- **HU-02:** Como usuario en zona rural o sin cobertura, quiero que si no hay internet o falla la geocodificación, la app estampe mis coordenadas GPS exactas (Lat/Lon) sin detenerse ni mostrar errores molestos.
- **HU-03:** Como usuario cuidadoso de la batería, quiero que el sistema optimice la obtención de GPS y no consulte repetidamente la misma dirección si no me he movido del lugar.

---

## 2. Requisitos Funcionales (EARS + Criterios de Aceptación)

### RF-001: Obtención Reactiva de Coordenadas GPS (Fused Location en GMS)
- **Tipo EARS:** State-driven
- **Definición:** MIENTRAS los permisos de ubicación estén otorgados y se ejecute en un entorno GMS, el sistema DEBE emitir un flujo continuo (`Flow<LocationCoordinates>`) mediante Google `FusedLocationProviderClient` con intervalo de muestreo de 10 segundos o desplazamiento mínimo de 5 metros, inicializando inmediatamente con la última ubicación conocida (`getLastLocation`).
- **Criterios de Aceptación (Gherkin):**
  - **DADO QUE** los permisos de ubicación están otorgados en un dispositivo GMS
  - **CUANDO** se inicia la observación del repositorio de ubicación
  - **ENTONCES** debe emitirse inmediatamente la última ubicación conocida si está disponible
  - **Y** emitir actualizaciones subsiguientes cuando el usuario se desplace más de 5 metros o transcurran 10 segundos
  - **Y** las coordenadas deben contener latitud, longitud, altitud y precisión en metros.

### RF-002: Geocodificación Inversa Resiliente de Direcciones
- **Tipo EARS:** Event-driven
- **Definición:** CUANDO se reciba una coordenada geográfica válida, el sistema DEBE resolver la dirección postal correspondiente (`LocationAddress`) mediante `android.location.Geocoder` ejecutado en un hilo de fondo (`Dispatchers.IO`).
- **Criterios de Aceptación (Gherkin):**
  - **DADO QUE** se recibe una coordenada válida (ej. Latitud -12.0464, Longitud -77.0428)
  - **CUANDO** el caso de uso solicita la geocodificación
  - **ENTONCES** debe retornar un objeto `LocationAddress` con calle, distrito/localidad, región, país y dirección formateada legible
  - **Y** la resolución debe ejecutarse sin bloquear el hilo principal de la interfaz (`Dispatchers.IO`).

### RF-003: Degradación Resiliente (Fallback) a Coordenadas GPS
- **Tipo EARS:** Unwanted event
- **Definición:** SI el servicio `Geocoder` no responde, arroja `IOException` o el dispositivo carece de conexión a internet, ENTONCES el sistema DEBE degradar de forma transparente retornando un `LocationAddress` con la representación textual formateada de Latitud y Longitud como dirección visible (ej. `"12.0464° S, 77.0428° O"` en español o `"12.0464° S, 77.0428° W"` en inglés), utilizando sufijos cardinales localizados desde recursos (`strings.xml`) sin lanzar excepciones no controladas.
- **Criterios de Aceptación (Gherkin):**
  - **DADO QUE** el dispositivo no tiene acceso a internet o el backend del `Geocoder` falla
  - **CUANDO** se intenta resolver la dirección de las coordenadas actuales
  - **ENTONCES** el sistema no debe fallar ni arrojar excepciones
  - **Y** debe devolver un `LocationAddress` cuyo campo `formattedAddress` contenga las coordenadas formateadas en grados cardinales respetando el idioma activo
  - **Y** el campo `isFallback` debe ser `true`.

### RF-004: Caché de Direcciones por Proximidad Geográfica y Expiración
- **Tipo EARS:** State-driven
- **Definición:** MIENTRAS se solicite la dirección de coordenadas ubicadas dentro de un radio de 50 metros respecto a una consulta previa y dentro de una ventana temporal inferior a 5 minutos, el sistema DEBE entregar la dirección almacenada en memoria caché sin invocar al `Geocoder` del sistema operativo.
- **Criterios de Aceptación (Gherkin):**
  - **DADO QUE** se resolvió previamente una dirección para las coordenadas A
  - **CUANDO** se solicita la dirección para una coordenada B distante a 20 metros de A dentro de los primeros 5 minutos
  - **ENTONCES** debe devolverse inmediatamente la dirección almacenada en memoria caché
  - **Y** el servicio del `Geocoder` del sistema no debe ser invocado.

### RF-005: Gestión de Permisos de Ubicación Just-In-Time
- **Tipo EARS:** Event-driven
- **Definición:** CUANDO se requiera acceder a la ubicación por primera vez, el sistema DEBE mostrar un diálogo explicativo previo (Rationale Dialog) informando la necesidad de estampar la dirección en las fotos antes de invocar los permisos del sistema (`ACCESS_FINE_LOCATION` y `ACCESS_COARSE_LOCATION`), y si el usuario deniega permanentemente, permitir continuar la captura sin datos de ubicación.
- **Criterios de Aceptación (Gherkin):**
  - **DADO QUE** los permisos de ubicación no han sido otorgados
  - **CUANDO** el usuario abre la pantalla de cámara
  - **ENTONCES** se debe mostrar un diálogo explicativo con textos de `strings.xml`
  - **Y** si el usuario acepta, se solicitan los permisos nativos del sistema
  - **Y** si el usuario deniega, la cámara opera normalmente estampando solo fecha/hora y notas sin bloquear la toma de fotos.

### RF-006: Manejo de Hardware de Ubicación Desactivado (GPS Apagado)
- **Tipo EARS:** Unwanted event
- **Definición:** SI el interruptor de servicios de ubicación del sistema (GPS) se encuentra desactivado, ENTONCES el sistema DEBE emitir un estado de error tipado (`LocationError.GpsDisabled`) y mostrar un diálogo informativo con opción a encenderlo, permitiendo capturar fotos sin datos GPS si el usuario decide ignorarlo.
- **Criterios de Aceptación (Gherkin):**
  - **DADO QUE** el usuario tiene el GPS apagado en la barra de ajustes de Android
  - **CUANDO** la aplicación intenta iniciar el rastreo de ubicación
  - **ENTONCES** el repositorio debe emitir `AppResult.Error(LocationError.GpsDisabled)`
  - **Y** la interfaz debe ofrecer un aviso para activar el GPS sin impedir el funcionamiento del visor de cámara.

### RF-007: Aislamiento Estricto de Dominio e Implementación de Adaptador `LocationRepository`
- **Tipo EARS:** Ubiquitous
- **Definición:** El sistema DEBE implementar en `:core:location` el contrato abstracto de acceso a ubicación (`LocationRepository`), definido en `:core:model`, garantizando que ninguna dependencia de Google Play Services, Huawei HMS o `android.location` contamine la lógica de negocio ni los casos de uso.
- **Criterios de Aceptación (Gherkin):**
  - **DADO QUE** un caso de uso consume la ubicación
  - **CUANDO** se compila el módulo de dominio
  - **ENTONCES** no debe existir ninguna referencia a clases de proveedores periféricos
  - **Y** la implementación del adaptador en `:core:location` debe ser intercambiable mediante inyección de dependencias con Koin.

### RF-008: Obtención Reactiva de Coordenadas en HMS (`HmsLocationDataSource`)
- **Tipo EARS:** State-driven
- **Definición:** MIENTRAS se compile y ejecute la variante HMS y los permisos estén otorgados, el sistema DEBE emitir actualizaciones de coordenadas continuas mediante `com.huawei.hms.location.FusedLocationProviderClient` de Huawei Location Kit con intervalo de 10 segundos o 5 metros.
- **Criterios de Aceptación (Gherkin):**
  - **DADO QUE** se ejecuta en un dispositivo Huawei con servicios HMS
  - **CUANDO** se inicia la observación de coordenadas
  - **ENTONCES** `HmsLocationDataSource` debe suscribirse a `com.huawei.hms.location.LocationCallback`
  - **Y** transformar cada `com.huawei.hms.location.LocationResult` al modelo inmutable `LocationCoordinates`.

### RF-009: Fallback Resiliente a `android.location.LocationManager` (AOSP)
- **Tipo EARS:** Unwanted event
- **Definición:** SI el dispositivo no cuenta con Google Play Services ni Huawei Mobile Services disponibles, ENTONCES el sistema DEBE degradar a `NativeLocationDataSource` utilizando el proveedor `android.location.LocationManager` estándar de Android para emitir coordenadas GPS sin interrumpir el funcionamiento de la aplicación.
- **Criterios de Aceptación (Gherkin):**
  - **DADO QUE** un dispositivo carece de servicios de Google y Huawei (dispositivo AOSP puro)
  - **CUANDO** se solicita la observación o lectura de ubicación
  - **ENTONCES** `NativeLocationDataSource` debe registrar un `LocationListener` sobre `LocationManager.GPS_PROVIDER` y `NETWORK_PROVIDER`
  - **Y** emitir coordenadas válidas hacia el `LocationRepository`.

### RF-010: Segregación Estricta de Dependencias y Código por Flavor en Ubicación
- **Tipo EARS:** State-driven
- **Definición:** MIENTRAS se compile una variante de servicios específica (`gms` o `hms`), el módulo `:core:location` DEBE incluir exclusivamente las dependencias del SDK correspondiente (`play-services-location` en GMS y `huawei-location` en HMS) mediante sourceSets segregados (`src/gms` y `src/hms`), asegurando que ningún binario contenga clases ni dependencias del ecosistema opuesto, y manteniendo `NativeLocationDataSource` (AOSP) en `src/main` como fallback común.
- **Criterios de Aceptación (Gherkin):**
  - **DADO QUE** se compila una variante GMS (`devGmsDebug`, `prodGmsRelease`)
  - **CUANDO** se analiza el grafo de dependencias y el APK generado
  - **ENTONCES** no debe existir ninguna dependencia de Huawei Location Kit
  - **Y** la fuente primaria debe ser `FusedLocationDataSource` (GMS) con fallback a `NativeLocationDataSource` (AOSP)
  - **Y DADO QUE** se compila una variante HMS (`devHmsDebug`, `prodHmsRelease`)
  - **CUANDO** se analiza el grafo de dependencias y el APK generado
  - **ENTONCES** no debe existir ninguna dependencia de Google Play Services Location
  - **Y** la fuente primaria debe ser `HmsLocationDataSource` (HMS) con fallback a `NativeLocationDataSource` (AOSP).

### RF-011: Segregación Estricta de Wrappers de Clientes en el Subpaquete 'client/'
- **Tipo EARS:** Ubiquitous
- **Definición:** El módulo `:core:location` DEBE estructurar los clientes nativos y sus contratos de abstracción (`GmsLocationClient`, `DefaultGmsLocationClient`, `HmsLocationClient`, `DefaultHmsLocationClient`) en archivos Kotlin dedicados dentro de sus respectivos subpaquetes `client/`, asegurando una sola clase/interfaz pública por archivo y garantizando simetría arquitectónica con `:core:telemetry`.
- **Criterios de Aceptación (Gherkin):**
  - **DADO QUE** se inspecciona el sourceSet `src/gms` de `:core:location`
  - **CUANDO** se analiza `FusedLocationDataSource.kt`
  - **ENTONCES** solo debe contener la clase `FusedLocationDataSource`
  - **Y** `GmsLocationClient` y `DefaultGmsLocationClient` deben residir en archivos dedicados dentro del subpaquete `datasource/client/`
  - **Y DADO QUE** se inspecciona el sourceSet `src/hms` de `:core:location`
  - **CUANDO** se analiza `HmsLocationDataSource.kt`
  - **ENTONCES** solo debe contener la clase `HmsLocationDataSource`
  - **Y** `HmsLocationClient` y `DefaultHmsLocationClient` deben residir en archivos dedicados dentro del subpaquete `datasource/client/`.

---

## 3. Requisitos No Funcionales (RNF)

- **RNF-001 (Consumo Energético Óptimo):** El proveedor de ubicación debe detener activamente las solicitudes de actualización (`removeLocationUpdates`) cuando la pantalla o la aplicación pasen a estado de pausa (`onPause` / `onStop`).
- **RNF-002 (Cero Bloqueo de UI):** La geocodificación inversa debe ejecutarse exclusivamente en `Dispatchers.IO` con un timeout máximo de 3000 ms antes de disparar la degradación a coordenadas.
- **RNF-003 (Precisión de Coordenadas):** La solicitud de ubicación debe configurar alta precisión con fallback a balanceada.
- **RNF-004 (Soporte Multi-Idioma en Direcciones):** El `Geocoder` debe consultar las direcciones utilizando el `Locale` del sistema configurado por el usuario.
- **RNF-005 (Alta Cohesión y Simetría Modular):** Cada archivo fuente de Kotlin en `:core:location` debe contener una única clase o interfaz, manteniendo idéntica convención estructural que `:core:telemetry` para facilitar la navegación, el mantenimiento y los tests en JVM.

---

## 4. Casos Límite (Edge Cases)

- **Altitud o precisión nula:** Algunos proveedores GPS no entregan altitud o precisión; el modelo `LocationCoordinates` debe soportar `altitude = null` y `accuracyMeters = null` sin fallar.
- **Dirección postal con campos nulos:** El Geocoder puede retornar `Address` con calle o distrito ausente; el formateador debe concatenar únicamente los campos no nulos y no vacíos.
- **Coordenadas en los polos o meridianos extremos:** Soporte de latitudes entre -90.0 y +90.0 y longitudes entre -180.0 y +180.0.
- **Dispositivo sin servicios de Google Play (Huawei / AOSP Puro):** Resuelto mediante `HmsLocationDataSource` y `NativeLocationDataSource`.
- **Transición rápida a segundo plano:** Si el usuario cierra la app mientras el Geocoder resuelve la dirección, la corrutina debe cancelarse limpiamente sin fugas de contexto.

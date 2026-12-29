# Especificación 018: Estampar una foto existente y lanzamiento 1.0.3

> **Estado:** Aprobado
> **Creada:** 2026-10-25 · **Carpeta:** `specs/018-stamp-existing-photo/`
> **Aprobación:** por delegación expresa del propietario del producto (sesión del 2026-10-25). Origen: `docs/plan-2.0/README.md` (épicas E5 y E7), funcionalidades F-35 (Q-09: importar en 2.0) y F-44 (Q-14: todo en 2.0.0; Q-17: icono recoloreado).

## 1. Contexto y objetivo

Solo se puede estampar la marca al tomar la foto con la app. Muchos usuarios tienen fotos tomadas con la cámara del sistema (o recibidas) que necesitan como evidencia con fecha, ubicación y nota. Además, 2.0 reúne nueve specs y necesita versión mayor, notas de lanzamiento, política de privacidad actualizada (brújula, importación, logo, compartir sin ubicación) y el icono con la paleta Expedición.

Cuando esta funcionalidad esté hecha, el usuario podrá elegir una foto de su galería, ver la marca del perfil activo sobre ella usando los datos de la propia foto (EXIF) o los actuales, y guardar una copia estampada sin modificar el original. La app se publicará como 1.0.3 con sus notas y política actualizadas.

## 2. Actores

- **Técnico de campo:** estampa fotos tomadas con otra cámara.
- **Supervisor:** recibe fotos y las documenta con su perfil.
- **Responsable de publicación:** genera la versión 1.0.3 para Google Play y AppGallery.

## 3. Historias de usuario

- **HU-01 (P2):** Como técnico, quiero estampar una foto que ya tengo, para usarla como evidencia con la misma marca que las demás.
- **HU-02 (P2):** Como usuario, quiero elegir si se usan los datos de la foto o los actuales y ver claramente de dónde sale cada dato, para no estampar datos engañosos.
- **HU-03 (P1):** Como responsable de publicación, quiero la versión 1.0.3 con notas, política de privacidad e icono actualizados, para publicar el rediseño.

## 4. Requisitos funcionales

### RF-001: Importar una foto

- **Historia:** HU-01
- **Patrón EARS:** Evento
- **Requisito:** CUANDO el usuario toca «Estampar foto existente» en la galería y elige una imagen, el sistema DEBE abrir una pantalla de confirmación con la imagen y la marca del perfil activo dibujada encima tal como quedará.

```gherkin
Escenario: RF-001 — elegir una foto
  Dado que el usuario está en la galería
  Cuando toca «Estampar foto existente» y elige «IMG_2024.jpg»
  Entonces ve la foto con la marca del perfil activo encima
```

### RF-002: Importación desactivada en remoto

- **Historia:** HU-01
- **Patrón EARS:** Estado
- **Requisito:** MIENTRAS la configuración remota desactive la importación, el sistema NO DEBE mostrar la acción «Estampar foto existente».

```gherkin
Escenario: RF-002 — flag remoto apagado
  Dado que la configuración remota tiene la importación desactivada
  Cuando el usuario abre la galería
  Entonces no ve la acción «Estampar foto existente»
```

### RF-003: Origen de los datos

- **Historia:** HU-02
- **Patrón EARS:** Evento
- **Requisito:** CUANDO el usuario elige el origen «Datos de la foto» o «Datos actuales», el sistema DEBE usar respectivamente la fecha y la ubicación guardadas en la foto o la hora y la ubicación actuales, e indicar el origen de cada dato; por defecto DEBE elegir «Datos de la foto» si la foto tiene fecha o ubicación.

```gherkin
Escenario: RF-003 — foto con GPS
  Dado una foto con fecha 2024-03-10 09:15 y coordenadas en EXIF
  Cuando se abre la confirmación
  Entonces el origen elegido es «Datos de la foto»
  Y la marca muestra 2024-03-10 09:15 y esas coordenadas
```

### RF-004: Datos que faltan en la foto

- **Historia:** HU-02
- **Patrón EARS:** No deseado
- **Requisito:** SI con el origen «Datos de la foto» falta la fecha o la ubicación, ENTONCES el sistema DEBE usar la hora actual o estampar sin ubicación, y DEBE avisarlo junto al dato afectado.

```gherkin
Escenario: RF-004 — foto sin GPS
  Dado una foto con fecha pero sin coordenadas
  Cuando el origen es «Datos de la foto»
  Entonces la marca no tiene ubicación
  Y aparece el aviso «La foto no tiene ubicación»

Escenario: RF-004 — ubicación retirada por el selector de fotos (A-05)
  Dado una foto con coordenadas en EXIF elegida con el selector de fotos del sistema
  Cuando el origen es «Datos de la foto»
  Entonces la marca no tiene ubicación, porque Android entrega la copia sin GPS
  Y aparece el aviso «La foto no tiene ubicación»
  Y el usuario puede elegir «Datos actuales» para estampar la ubicación actual
```

### RF-005: Guardar una copia estampada

- **Historia:** HU-01
- **Patrón EARS:** Evento
- **Requisito:** CUANDO el usuario confirma, el sistema DEBE estampar la marca del perfil activo con los datos elegidos, guardar una copia nueva en la carpeta propia (con esos datos en EXIF), no modificar el original y abrir la copia en el visor.

```gherkin
Escenario: RF-005 — copia guardada
  Dado la confirmación de «IMG_2024.jpg» con «Datos de la foto»
  Cuando el usuario toca «Guardar copia»
  Entonces aparece una foto nueva en DCIM/GeoNoteCam con la marca
  Y «IMG_2024.jpg» sigue sin cambios
```

### RF-006: Imagen ilegible

- **Historia:** HU-01
- **Patrón EARS:** No deseado
- **Requisito:** SI la imagen elegida no se puede leer o decodificar, ENTONCES el sistema DEBE informarlo, no guardar nada y registrar el error.

```gherkin
Escenario: RF-006 — archivo dañado
  Dado un archivo de imagen dañado
  Cuando el usuario lo elige
  Entonces aparece «No se pudo abrir la imagen»
  Y no se guarda ninguna copia
```

### RF-007: Analítica de importación

- **Historia:** HU-01
- **Patrón EARS:** Evento
- **Requisito:** CUANDO se guarda una copia estampada, el sistema DEBE registrar «photo_imported» con «data_source» (`photo` o `current`).

```gherkin
Escenario: RF-007 — registro
  Dado el origen «Datos actuales»
  Cuando se guarda la copia
  Entonces se registra «photo_imported» con «data_source» = «current»
```

### RF-008: Versión 1.0.3

- **Historia:** HU-03
- **Patrón EARS:** Ubicuo
- **Requisito:** El sistema DEBE publicarse con `versionName` 1.0.3 (A-06) y un `versionCode` mayor que el de la versión 1.0.2 en todos los sabores.

```gherkin
Escenario: RF-008 — versión en Ajustes
  Dado la compilación de producción
  Cuando el usuario abre Ajustes > General > Acerca de
  Entonces ve la versión «1.0.3»
```

### RF-009: Notas de lanzamiento

- **Historia:** HU-03
- **Patrón EARS:** Ubicuo
- **Requisito:** El sistema DEBE incluir notas de lanzamiento de 1.0.3 en español e inglés de 500 caracteres como máximo cada una, para Google Play y AppGallery.

```gherkin
Escenario: RF-009 — notas en la tienda
  Dado el flujo de publicación de la versión 1.0.3
  Cuando se suben las notas
  Entonces cada idioma tiene como máximo 500 caracteres
```

### RF-010: Política de privacidad actualizada

- **Historia:** HU-03
- **Patrón EARS:** Ubicuo
- **Requisito:** El sistema DEBE publicar una política de privacidad que describa el uso de los sensores de orientación (brújula y nivel), la importación de fotos, el logo guardado en el dispositivo, las copias para compartir sin ubicación y la carpeta de guardado.

```gherkin
Escenario: RF-010 — revisión de la política
  Dado la política de privacidad de 1.0.3
  Cuando se revisa su contenido
  Entonces describe brújula, importación de fotos, logo, compartir sin ubicación y carpeta DCIM/GeoNoteCam
```

### RF-011: Icono recoloreado

- **Historia:** HU-03
- **Patrón EARS:** Ubicuo
- **Requisito:** El sistema DEBE entregar el icono adaptativo de producción (fondo, primer plano y monocromo) recoloreado con la paleta Expedición, conservando el pin con lente.

```gherkin
Escenario: RF-011 — icono en el lanzador
  Dado la compilación de producción con los recursos de marca actualizados
  Cuando el usuario ve el icono en el lanzador
  Entonces el pin es naranja señal sobre fondo grafito
```

## 5. Requisitos no funcionales

- **RNF-001 (Memoria):** la vista previa decodifica la imagen submuestreada a la pantalla; el estampado usa las guardas de memoria del motor (spec 012).
- **RNF-002 (Privacidad):** la imagen elegida se lee solo con el permiso temporal del selector de fotos (sin permiso de almacenamiento) y nunca sale del dispositivo. El selector retira la ubicación EXIF de la copia que entrega y la app no solicita `ACCESS_MEDIA_LOCATION`, así que «Datos de la foto» aporta fecha pero nunca ubicación en Android 10+ (A-05).
- **RNF-003 (Fidelidad):** la vista previa usa el mismo contenido y la misma spec de layout que el motor.

## 6. Casos límite

- Foto con orientación EXIF (90°/270°): se estampa en la orientación correcta.
- Fecha EXIF con desplazamiento horario (`OffsetTimeOriginal`): se respeta; sin desplazamiento se interpreta en la zona del dispositivo.
- PNG, WebP o HEIF (Android 9+): se guardan como JPEG estampado.
- «Datos actuales» sin permiso de ubicación o con GPS apagado: se estampa sin ubicación con aviso.
- Importar varias veces la misma foto: cada vez se guarda una copia nueva (con contador si está activo).
- El contador del perfil avanza con las copias importadas igual que con las capturas.

## 7. Fuera de alcance

- Importar varias fotos a la vez.
- Editar la fecha o las coordenadas a mano.
- Capturas de tienda y gráfico 1024×500 (se generan a partir de la app instalada; ver notas de validación).
- Pruebas de UI en emulador (F-43, rechazada para 2.0).

## 8. Aclaraciones

| ID | Pregunta | Decisión | Fecha |
|----|----------|----------|-------|
| A-01 | ¿Desde dónde se importa? | Acción en la barra superior de la galería; selector de fotos del sistema (`PickVisualMedia`, solo imágenes). | 2026-10-25 |
| A-02 | ¿Se reutiliza el caso de uso de captura? | No: `StampExistingPhotoUseCase` en `:feature:gallery:domain` con su propio flujo (sin cámara, rumbo ni espejo); comparte puertos y modelos puros. | 2026-10-25 |
| A-03 | ¿Cómo se entrega el icono si los recursos de producción están en el submódulo de marca? | Los vectores recoloreados se entregan en `docs/plan-2.0/branding/` listos para copiar al submódulo `app/src/prod/res` (sin acceso desde esta sesión). | 2026-10-25 |
| A-04 | ¿Qué `versionCode`? | 5 (la 1.0.2 es 4). | 2026-10-25 |
| A-06 | ¿Con qué número se publica? | 1.0.3, no 2.x: el propietario prefiere subir solo un número tras la 1.0.2. Las etiquetas de publicación pasan a ser `v1.0.3` y `huawei-v1.0.3`. | 2026-10-26 |
| A-05 | ¿Se pide `ACCESS_MEDIA_LOCATION` para leer el GPS de la foto elegida? | No. El selector de fotos retira la ubicación por privacidad; se acepta: «Datos de la foto» aporta solo la fecha y quien necesite ubicación elige «Datos actuales». Sin permiso nuevo ni cambios en la política de privacidad. Decidido por el propietario tras la validación local. | 2026-10-26 |

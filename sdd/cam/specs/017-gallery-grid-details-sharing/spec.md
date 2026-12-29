# Especificación 017: Galería propia, ficha completa y compartir sin ubicación

> **Estado:** Aprobado
> **Creada:** 2026-10-25 · **Carpeta:** `specs/017-gallery-grid-details-sharing/`
> **Aprobación:** por delegación expresa del propietario del producto (sesión del 2026-10-25). Origen: `docs/plan-2.0/README.md` (épica E5), funcionalidades F-30 (Q-03: DCIM/GeoNoteCam), F-31, F-32, F-33 y F-34.

## 1. Contexto y objetivo

Las fotos se guardan en `DCIM/Camera`, mezcladas con las de la cámara del sistema, y la app solo deja ver la última foto. La ficha no muestra dirección, nota ni proyecto (aunque desde la spec 015 se escriben en EXIF/XMP), no se puede abrir la ubicación en un mapa ni copiar coordenadas, y al compartir siempre viajan las coordenadas GPS.

Cuando esta funcionalidad esté hecha, las fotos se guardarán en `DCIM/GeoNoteCam` (o `Pictures/GeoNoteCam`), habrá una galería propia en rejilla agrupada por día con selección múltiple para compartir y eliminar, un visor que pasa de una foto a otra deslizando, una ficha completa con «Abrir en mapa» y «Copiar coordenadas», y la opción de compartir una copia sin datos de ubicación manteniendo la marca visible.

## 2. Actores

- **Técnico de campo:** revisa, comparte y elimina las fotos del día.
- **Supervisor:** recibe fotos y abre su ubicación en un mapa.
- **Usuario preocupado por la privacidad:** comparte sin coordenadas ocultas.

## 3. Historias de usuario

- **HU-01 (P1):** Como usuario, quiero que las fotos de la app estén en su propia carpeta, para encontrarlas sin mezclarlas con otras.
- **HU-02 (P2):** Como técnico, quiero una galería por días con selección múltiple, para compartir o borrar varias fotos a la vez.
- **HU-03 (P2):** Como usuario, quiero deslizar entre fotos en el visor, para revisarlas sin volver a la rejilla.
- **HU-04 (P1):** Como supervisor, quiero la ficha completa con mapa y copia de coordenadas, para ubicar y documentar la evidencia.
- **HU-05 (P2):** Como usuario, quiero compartir sin ubicación, para proteger mi privacidad sin perder la marca visible.

## 4. Requisitos funcionales

### RF-001: Carpeta propia

- **Historia:** HU-01
- **Patrón EARS:** Evento
- **Requisito:** CUANDO se guarda una foto, el sistema DEBE guardarla en la carpeta elegida en Ajustes > Cámara (`DCIM/GeoNoteCam` por defecto o `Pictures/GeoNoteCam`) y, si no puede, DEBE usar el almacenamiento privado como hasta ahora.

```gherkin
Escenario: RF-001 — carpeta por defecto
  Dado que la carpeta de guardado es la predeterminada
  Cuando se captura una foto
  Entonces la foto aparece en DCIM/GeoNoteCam en la galería del sistema
```

### RF-002: Galería por días

- **Historia:** HU-02
- **Patrón EARS:** Evento
- **Requisito:** CUANDO el usuario abre la galería, el sistema DEBE mostrar las fotos de la app (carpetas propias y almacenamiento privado) en una rejilla agrupada por día, de la más reciente a la más antigua, con miniaturas de 128 px como máximo.

```gherkin
Escenario: RF-002 — dos días
  Dado 3 fotos de hoy y 2 de ayer
  Cuando el usuario abre la galería
  Entonces ve el encabezado «Hoy» con 3 fotos y debajo «Ayer» con 2
```

### RF-003: Carga por páginas

- **Historia:** HU-02
- **Patrón EARS:** Evento
- **Requisito:** CUANDO el usuario se acerca al final de la rejilla, el sistema DEBE cargar la siguiente página de 60 fotos hasta agotarlas.

```gherkin
Escenario: RF-003 — 130 fotos
  Dado 130 fotos de la app
  Cuando el usuario desplaza la galería hasta el final
  Entonces se muestran las 130 fotos en tres cargas
```

### RF-004: Galería vacía

- **Historia:** HU-02
- **Patrón EARS:** No deseado
- **Requisito:** SI no hay fotos de la app, ENTONCES el sistema DEBE mostrar un mensaje con un botón para volver a la cámara.

```gherkin
Escenario: RF-004 — primera vez
  Dado que el usuario aún no tomó fotos
  Cuando abre la galería
  Entonces ve «Aún no hay fotos» y el botón «Ir a la cámara»
```

### RF-005: Selección múltiple

- **Historia:** HU-02
- **Patrón EARS:** Evento
- **Requisito:** CUANDO el usuario mantiene pulsada una foto, el sistema DEBE entrar en modo selección, permitir marcar más fotos y ofrecer compartir las seleccionadas o eliminarlas tras confirmar.

```gherkin
Escenario: RF-005 — borrar tres fotos
  Dado que el usuario seleccionó 3 fotos
  Cuando toca «Eliminar» y confirma
  Entonces las 3 fotos desaparecen de la galería
```

### RF-006: Borrado con consentimiento del sistema

- **Historia:** HU-02
- **Patrón EARS:** No deseado
- **Requisito:** SI Android exige confirmación para borrar alguna foto (fotos de la app tras reinstalarla, Android 11+), ENTONCES el sistema DEBE pedirla con el diálogo del sistema y solo DEBE quitarlas de la galería si el usuario acepta.

```gherkin
Escenario: RF-006 — usuario rechaza
  Dado una foto que requiere confirmación del sistema
  Cuando el usuario la elimina y rechaza el diálogo del sistema
  Entonces la foto sigue en la galería
```

### RF-007: Visor con deslizamiento

- **Historia:** HU-03
- **Patrón EARS:** Evento
- **Requisito:** CUANDO el usuario abre una foto desde la galería o desde la miniatura de la cámara y desliza horizontalmente, el sistema DEBE mostrar la foto anterior o siguiente en el orden de la galería, cargando solo la foto visible y sus vecinas.

```gherkin
Escenario: RF-007 — siguiente foto
  Dado que el usuario ve la segunda foto más reciente
  Cuando desliza hacia la izquierda
  Entonces ve la tercera foto más reciente
```

### RF-008: Ficha completa

- **Historia:** HU-04
- **Patrón EARS:** Evento
- **Requisito:** CUANDO el usuario abre la ficha de una foto, el sistema DEBE mostrar fecha, dirección, nota, proyecto, autor, coordenadas en el formato del perfil activo, altitud, rumbo, dimensiones y tamaño, omitiendo los que no existan.

```gherkin
Escenario: RF-008 — ficha con proyecto
  Dado una foto con dirección, nota «Fisura», proyecto «Puente» y rumbo 214°
  Cuando el usuario abre la ficha
  Entonces ve la dirección, «Fisura», «Puente» y «214° SO»
```

### RF-009: Abrir en mapa

- **Historia:** HU-04
- **Patrón EARS:** Evento
- **Requisito:** CUANDO el usuario toca «Abrir en mapa» en una foto con coordenadas, el sistema DEBE abrir la ubicación en la app de mapas elegida por el usuario (intent `geo:`) y, si no hay ninguna, DEBE avisarlo.

```gherkin
Escenario: RF-009 — sin app de mapas
  Dado un teléfono sin aplicaciones de mapas
  Cuando el usuario toca «Abrir en mapa»
  Entonces aparece el aviso «No hay una app de mapas instalada»
```

### RF-010: Copiar coordenadas

- **Historia:** HU-04
- **Patrón EARS:** Evento
- **Requisito:** CUANDO el usuario toca «Copiar coordenadas», el sistema DEBE copiarlas al portapapeles en el formato del perfil activo y confirmarlo.

```gherkin
Escenario: RF-010 — UTM
  Dado que el perfil activo usa UTM y la foto fue tomada en -12.0464, -77.0428
  Cuando el usuario toca «Copiar coordenadas»
  Entonces el portapapeles contiene «18L 277617 E 8667488 N»
```

### RF-011: Compartir sin ubicación

- **Historia:** HU-05
- **Patrón EARS:** Opcional
- **Requisito:** DONDE «Quitar ubicación» esté activado al compartir (valor inicial según Ajustes > General), el sistema DEBE compartir copias temporales sin coordenadas, altitud, rumbo ni dirección en sus metadatos, con la marca visible intacta, y DEBE borrar las copias temporales anteriores.

```gherkin
Escenario: RF-011 — compartir por WhatsApp sin GPS
  Dado que «Quitar ubicación» está activado
  Cuando el usuario comparte una foto
  Entonces la copia enviada no tiene etiquetas GPS ni dirección
  Y la foto original conserva sus metadatos
```

### RF-012: Analítica de galería

- **Historia:** HU-02
- **Patrón EARS:** Evento
- **Requisito:** CUANDO el usuario abre la galería, comparte, elimina, abre el mapa o copia coordenadas, el sistema DEBE registrar «screen_view» (galería), «photos_shared» (con «count» y «without_location»), «photos_deleted» (con «count»), «map_opened» o «coordinates_copied».

```gherkin
Escenario: RF-012 — compartir dos fotos sin ubicación
  Dado 2 fotos seleccionadas y «Quitar ubicación» activado
  Cuando el usuario las comparte
  Entonces se registra «photos_shared» con «count» = «2» y «without_location» = «true»
```

## 5. Requisitos no funcionales

- **RNF-001 (Memoria):** miniaturas submuestreadas a ≤ 128 px con caché en memoria acotada; el visor decodifica a la resolución de pantalla (constitución, Android Vitals).
- **RNF-002 (Rendimiento):** la consulta de MediaStore y la lectura de EXIF se hacen en `Dispatchers.IO`; la rejilla usa una lista perezosa.
- **RNF-003 (Privacidad):** las copias para compartir viven en `cacheDir/share` y se exponen solo con `FileProvider` y permiso temporal de lectura.
- **RNF-004 (Compatibilidad):** Android 8–9 guarda en la carpeta propia si se concede el permiso de almacenamiento (pedido junto con la cámara); si no, usa el almacenamiento privado, que también aparece en la galería.

## 6. Casos límite

- Fotos antiguas en `DCIM/Camera`: no aparecen en la galería de la app (siguen en la del sistema).
- Foto borrada fuera de la app mientras la galería está abierta: desaparece al volver a cargar; si estaba abierta en el visor se muestra el error de carga.
- Foto sin coordenadas: la ficha oculta «Abrir en mapa» y «Copiar coordenadas».
- Compartir más de 100 fotos a la vez: se limita a 100 con aviso.
- Abrir el visor desde la cámara con una foto que no está en la galería (p. ej. carpeta cambiada): se muestra solo esa foto.
- Cambio de carpeta en Ajustes: las fotos nuevas van a la carpeta nueva; la galería muestra ambas carpetas propias.

## 7. Fuera de alcance

- Búsqueda por texto o por mapa en la galería.
- Editar o recortar fotos.
- Mover fotos antiguas de `DCIM/Camera` a la carpeta propia.
- Estampar fotos existentes: especificación 018.

## 8. Aclaraciones

| ID | Pregunta | Decisión | Fecha |
|----|----------|----------|-------|
| A-01 | ¿Dónde se elige la carpeta? | En Ajustes > Cámara (segmentado `DCIM/GeoNoteCam` · `Pictures/GeoNoteCam`); se completa la pestaña de la spec 016. | 2026-10-25 |
| A-02 | ¿Qué se quita al compartir sin ubicación? | Etiquetas GPS (coordenadas, altitud, rumbo), ImageDescription (dirección) y los campos de dirección del XMP; se conservan fecha, nota, autor y proyecto. | 2026-10-25 |
| A-03 | ¿Quién construye el diálogo de consentimiento de borrado? | La pantalla con `MediaStore.createDeleteRequest`; el adaptador de almacenamiento indica qué fotos lo requieren. | 2026-10-25 |
| A-04 | ¿Se modifica la constitución? | Sí: P4 pasa a citar `DCIM/GeoNoteCam` o `Pictures/GeoNoteCam` como destino principal (Q-03). | 2026-10-25 |

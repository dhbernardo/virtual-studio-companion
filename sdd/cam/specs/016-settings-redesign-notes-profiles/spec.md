# Especificación 016: Ajustes rediseñados, notas rápidas y perfiles

> **Estado:** Aprobado
> **Creada:** 2026-10-25 · **Carpeta:** `specs/016-settings-redesign-notes-profiles/`
> **Aprobación:** por delegación expresa del propietario del producto (sesión del 2026-10-25). Origen: `docs/plan-2.0/README.md` (épicas E4 y E6), funcionalidades F-26, F-27, F-28 (Q-08: hasta 5 perfiles), F-29, F-36, F-37 y F-38.

## 1. Contexto y objetivo

Ajustes es una única columna larga: la vista previa de la marca se pierde al desplazarse, no hay pestañas y faltan las preferencias de cámara y generales que ya existen en datos (spec 011). En campo, cambiar la nota obliga a salir del visor y no hay forma de alternar entre configuraciones (obra, personal, auditoría) sin reconfigurar todo.

Cuando esta funcionalidad esté hecha, Ajustes tendrá la vista previa fija arriba y pestañas Campos · Estilo · Cámara · General; el usuario podrá escribir o elegir una nota (recientes y fijadas) desde la cámara, tener hasta 5 perfiles de marca con nombre y cambiar de perfil desde el visor, ver y reiniciar el contador de fotos (que también da nombre al archivo), y configurar la cámara, el tema, los colores del sistema, el idioma y la privacidad.

## 2. Actores

- **Técnico de campo:** cambia la nota y el perfil sin salir de la cámara.
- **Supervisor con varias obras:** mantiene un perfil por proyecto con su contador.
- **Usuario general:** ajusta tema, idioma y opciones de cámara.

## 3. Historias de usuario

- **HU-01 (P1):** Como usuario, quiero Ajustes con pestañas y la vista previa siempre visible, para encontrar rápido cada opción y ver el resultado al instante.
- **HU-02 (P1):** Como técnico, quiero escribir la nota desde la cámara, para no salir del visor.
- **HU-03 (P2):** Como técnico, quiero mis notas recientes y fijadas a un toque, para no reescribirlas.
- **HU-04 (P2):** Como supervisor, quiero perfiles de marca con nombre y cambiar entre ellos desde la cámara, para alternar obras sin reconfigurar.
- **HU-05 (P3):** Como supervisor, quiero ver y reiniciar el contador del perfil y que numere los archivos, para ordenar informes.
- **HU-06 (P1):** Como usuario, quiero configurar la cámara desde Ajustes, para dejar mis valores por defecto.
- **HU-07 (P2):** Como usuario, quiero elegir tema, colores del sistema, idioma y privacidad, y consultar la versión y las licencias.

## 4. Requisitos funcionales

### RF-001: Pestañas de Ajustes

> **Superado por la 021:** sin pestañas, sección como destino de navegación.

- **Historia:** HU-01
- **Patrón EARS:** Evento
- **Requisito:** CUANDO el usuario abre Ajustes o toca una pestaña (Campos, Estilo, Cámara, General), el sistema DEBE mostrar solo las opciones de esa pestaña y recordar la pestaña pedida por la navegación.

```gherkin
Escenario: RF-001 — pestaña Cámara
  Dado que el usuario está en Ajustes
  Cuando toca la pestaña «Cámara»
  Entonces ve las opciones de cámara y no las de la marca
```

### RF-002: Vista previa fija

- **Historia:** HU-01
- **Patrón EARS:** Estado
- **Requisito:** MIENTRAS el usuario esté en las pestañas Campos o Estilo, el sistema DEBE mostrar la vista previa de la marca fija sobre el contenido desplazable y DEBE actualizarla con cada cambio.

```gherkin
Escenario: RF-002 — cambio de plantilla con la lista desplazada
  Dado que el usuario desplazó la pestaña Estilo hasta el final
  Cuando cambia la plantilla a «Banda»
  Entonces la vista previa sigue visible arriba y muestra la banda
```

### RF-003: Nota rápida desde la cámara

- **Historia:** HU-02
- **Patrón EARS:** Evento
- **Requisito:** CUANDO el usuario toca el chip «Nota» del visor, escribe una nota y la guarda, el sistema DEBE aplicarla al perfil activo sin salir de la cámara, respetando el límite de caracteres de la configuración remota.

```gherkin
Escenario: RF-003 — nota desde el visor
  Dado que el usuario está en la cámara
  Cuando toca «Nota», escribe «Inspección bloque B» y toca «Guardar»
  Entonces la hoja se cierra
  Y la marca del visor muestra «Inspección bloque B»
```

### RF-004: Notas recientes

- **Historia:** HU-03
- **Patrón EARS:** Evento
- **Requisito:** CUANDO se guarda una nota no vacía, el sistema DEBE añadirla al inicio de las notas recientes sin duplicados y conservar como máximo 10.

```gherkin
Escenario: RF-004 — undécima nota
  Dado que hay 10 notas recientes
  Cuando el usuario guarda una nota nueva
  Entonces la nueva queda la primera y la más antigua desaparece
```

### RF-005: Notas fijadas

- **Historia:** HU-03
- **Patrón EARS:** Evento
- **Requisito:** CUANDO el usuario fija o desfija una nota, o toca una nota reciente o fijada, el sistema DEBE mostrar las fijadas antes que las recientes y, al tocarla, DEBE aplicarla al perfil activo.

```gherkin
Escenario: RF-005 — aplicar una nota fijada
  Dado que «Muestreo» está fijada
  Cuando el usuario la toca en la hoja de notas
  Entonces la nota del perfil activo pasa a «Muestreo»
```

### RF-006: Gestión de perfiles

- **Historia:** HU-04
- **Patrón EARS:** Evento
- **Requisito:** CUANDO el usuario crea, renombra o elimina un perfil en Ajustes, el sistema DEBE crear el nuevo perfil como copia del activo con el nombre dado, guardar el nombre nuevo o eliminarlo, manteniendo siempre al menos un perfil.

```gherkin
Escenario: RF-006 — perfil nuevo
  Dado que el perfil activo es «Obra Norte»
  Cuando el usuario crea el perfil «Auditoría»
  Entonces «Auditoría» existe con la misma configuración que «Obra Norte»
  Y pasa a ser el perfil activo
```

### RF-007: Límite de perfiles

- **Historia:** HU-04
- **Patrón EARS:** No deseado
- **Requisito:** SI ya existen tantos perfiles como el límite (el menor entre 5 y el valor remoto), ENTONCES el sistema DEBE impedir crear otro e informarlo.

```gherkin
Escenario: RF-007 — sexto perfil
  Dado que existen 5 perfiles
  Cuando el usuario intenta crear otro
  Entonces la opción está deshabilitada con el aviso «Máximo de perfiles alcanzado»
```

### RF-008: Cambio de perfil en la cámara

- **Historia:** HU-04
- **Patrón EARS:** Evento
- **Requisito:** CUANDO el usuario toca el chip del perfil en el visor y elige otro perfil, el sistema DEBE activarlo y la marca, el contador y las opciones de la marca DEBEN pasar a ser las de ese perfil.

```gherkin
Escenario: RF-008 — de «Obra Norte» a «Personal»
  Dado los perfiles «Obra Norte» (con logo) y «Personal» (sin logo)
  Cuando el usuario elige «Personal» en el visor
  Entonces la marca del visor deja de mostrar el logo
```

### RF-009: Eliminar el perfil activo

- **Historia:** HU-04
- **Patrón EARS:** No deseado
- **Requisito:** SI el usuario elimina el perfil activo, ENTONCES el sistema DEBE activar el primer perfil restante; y SI es el único perfil, ENTONCES DEBE impedir eliminarlo.

```gherkin
Escenario: RF-009 — eliminar el activo
  Dado los perfiles «A» (activo) y «B»
  Cuando el usuario elimina «A»
  Entonces «B» pasa a ser el perfil activo
```

### RF-010: Contador visible y reiniciable

- **Historia:** HU-05
- **Patrón EARS:** Evento
- **Requisito:** CUANDO el usuario abre la pestaña Campos o confirma «Reiniciar contador», el sistema DEBE mostrar el valor actual del contador del perfil activo o ponerlo a cero tras la confirmación.

```gherkin
Escenario: RF-010 — reinicio
  Dado que el contador del perfil vale 37
  Cuando el usuario confirma «Reiniciar contador»
  Entonces la siguiente foto lleva «#0001»
```

### RF-011: Nombre de archivo con contador

- **Historia:** HU-05
- **Patrón EARS:** Opcional
- **Requisito:** DONDE el contador esté activo, el sistema DEBE nombrar el archivo como `IMG_<PROYECTO>_<NNN>.jpg` (proyecto en mayúsculas sin acentos ni espacios, máx. 20 caracteres) o `IMG_<NNN>.jpg` sin proyecto; sin contador DEBE mantener `IMG_aaaammdd_hhmmss.jpg`.

```gherkin
Escenario: RF-011 — proyecto con acentos
  Dado el contador activo con valor 22 y el proyecto «Unheval Pabellón 2»
  Cuando se captura una foto
  Entonces el archivo se llama «IMG_UNHEVAL_PABELLON_2_023.jpg»
```

### RF-012: Pestaña Cámara

- **Historia:** HU-06
- **Patrón EARS:** Evento
- **Requisito:** CUANDO el usuario cambia en la pestaña Cámara la relación de aspecto, la cuadrícula, el nivel, el temporizador, el disparo con volumen, el sonido, la háptica, la selfie espejada, la resolución o la calidad JPEG, el sistema DEBE guardarlo y aplicarlo en la cámara.

```gherkin
Escenario: RF-012 — calidad máxima
  Dado que el usuario está en la pestaña Cámara
  Cuando elige calidad JPEG «Máxima»
  Entonces las fotos siguientes se comprimen con calidad 97
```

### RF-013: Tema y colores del sistema

- **Historia:** HU-07
- **Patrón EARS:** Evento
- **Requisito:** CUANDO el usuario elige el tema (Sistema, Claro, Oscuro) o activa los colores del sistema, el sistema DEBE aplicarlo al instante en Ajustes y Galería; el interruptor de colores del sistema solo DEBE mostrarse en Android 12 o superior.

```gherkin
Escenario: RF-013 — tema oscuro
  Dado que el teléfono está en modo claro
  Cuando el usuario elige el tema «Oscuro»
  Entonces Ajustes se muestra en oscuro sin reiniciar la app
```

### RF-014: Idioma de la app

- **Historia:** HU-07
- **Patrón EARS:** Opcional
- **Requisito:** DONDE el sistema sea Android 13 o superior, el sistema DEBE permitir elegir el idioma de la app (Sistema, Español, English) y aplicarlo; en versiones anteriores la opción NO DEBE mostrarse.

```gherkin
Escenario: RF-014 — inglés en Android 14
  Dado un teléfono en español con Android 14
  Cuando el usuario elige «English»
  Entonces la app se muestra en inglés
```

### RF-015: Compartir sin ubicación por defecto

- **Historia:** HU-07
- **Patrón EARS:** Evento
- **Requisito:** CUANDO el usuario activa «Compartir sin ubicación por defecto», el sistema DEBE guardarlo para que la acción de compartir de la galería lo use como valor inicial.

```gherkin
Escenario: RF-015 — preferencia de privacidad
  Dado que el usuario activa «Compartir sin ubicación por defecto»
  Cuando vuelve a abrir Ajustes
  Entonces la opción sigue activada
```

### RF-016: Acerca de

- **Historia:** HU-07
- **Patrón EARS:** Evento
- **Requisito:** CUANDO el usuario abre «Acerca de» en la pestaña General, el sistema DEBE mostrar la versión de la app, un enlace a la política de privacidad y las licencias de las fuentes incluidas.

```gherkin
Escenario: RF-016 — licencias
  Dado que el usuario está en la pestaña General
  Cuando toca «Licencias de fuentes»
  Entonces ve el texto de la licencia SIL Open Font License de Archivo e IBM Plex Mono
```

### RF-017: Analítica

> **Superado solo en lo relativo a «settings_tab_selected»**, sustituido por `settings_section_opened` (los demás eventos siguen vigentes; la 020 (requisito 23) los conserva).

- **Historia:** HU-04
- **Patrón EARS:** Evento
- **Requisito:** CUANDO el usuario guarda una nota rápida, crea o cambia de perfil o selecciona una pestaña de Ajustes, el sistema DEBE registrar «quick_note_saved», «profile_created», «profile_switched» o «settings_tab_selected» (con «tab»).

```gherkin
Escenario: RF-017 — cambio de perfil registrado
  Dado dos perfiles
  Cuando el usuario cambia de perfil en el visor
  Entonces se registra «profile_switched»
```

## 5. Requisitos no funcionales

- **RNF-001 (Rendimiento):** cada pestaña usa una lista perezosa; cambiar de pestaña no recompone las demás.
- **RNF-002 (Accesibilidad):** pestañas, chips y filas con descripción y área táctil de 48 dp; las hojas inferiores se cierran con «Atrás».
- **RNF-003 (Datos):** perfiles, notas y contador se guardan en el archivo de preferencias de marca existente sin cambios de esquema (campos 11–14 de la spec 011).

## 6. Casos límite

- Nombre de perfil vacío: se usa «Predeterminado» (texto localizado) solo para el perfil inicial; al crear o renombrar se exige un nombre de 1 a 24 caracteres.
- Nombre repetido: se permite (los perfiles se identifican por id).
- Nota con espacios: se recorta; vacía borra la nota sin añadir a recientes.
- Fijar más de 10 notas: se rechaza la undécima fijada con aviso.
- Límite remoto menor que los perfiles existentes: no se borran; solo se impide crear más.
- Contador en 999: el siguiente archivo es `IMG_…_1000.jpg` (mínimo 3 dígitos).
- Idioma elegido en Android 13 y luego actualización del sistema: se respeta lo que guarde el sistema (`LocaleManager`).

## 7. Fuera de alcance

- Carpeta de guardado (DCIM/GeoNoteCam) y su opción en la pestaña Cámara: especificación 017.
- Uso de «Compartir sin ubicación» al compartir: especificación 017.
- Unidades y formato de coordenadas globales: siguen siendo por perfil (spec 015).
- Sincronización de perfiles entre dispositivos o exportación.

## 8. Aclaraciones

| ID | Pregunta | Decisión | Fecha |
|----|----------|----------|-------|
| A-01 | ¿Puertos nuevos o ampliar SettingsRepository? | Puertos nuevos `WatermarkProfileRepository` y `NoteHistoryRepository`, implementados sobre el mismo DataStore. | 2026-10-25 |
| A-02 | ¿Dónde se muestra el selector de perfil en Ajustes? | Sobre las pestañas, visible en Campos y Estilo (las pestañas que dependen del perfil). | 2026-10-25 |
| A-03 | ¿Cómo se aplica el idioma? | `LocaleManager.setApplicationLocales` (Android 13+) mediante un puerto con adaptador en la app; `locales_config.xml` declara es y en. | 2026-10-25 |
| A-04 | ¿Las notas recientes son por perfil? | No, son globales (como en el esquema de la spec 011). | 2026-10-25 |
| A-05 | ¿La vista previa fija aparece en Cámara y General? | No: esas pestañas no afectan a la marca; así ganan espacio. | 2026-10-25 |
| A-06 | ¿Cómo se ven los Ajustes en horizontal y en pantallas bajas? | En horizontal (ancho mayor que alto), Campos y Estilo usan dos columnas: a la izquierda el selector de perfil y la vista previa con todo el alto; a la derecha las pestañas y las opciones. Cámara y General ocupan todo el ancho. En vertical la vista previa fija mide como máximo 220 dp y se ajusta a ese alto sin desbordarse sobre el selector de perfil. Decidido con el propietario tras la validación local en un moto g84. | 2026-10-25 |
| A-07 | ¿Se conserva la pestaña al girar el teléfono? | Sí: `SettingsRoute.tab` solo se aplica al abrir la pantalla; tras recrear la Activity se mantiene la pestaña elegida. **Superado por la 021: sin pestañas, sección como destino de navegación.** | 2026-10-25 |

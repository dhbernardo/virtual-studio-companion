# Especificación 021: Centro de ajustes por secciones

> **Estado:** Aprobado
> **Creada:** 2026-10-26 · **Carpeta:** `specs/021-settings-hub-sections/`
> **Origen:** rediseño 2.1 «Expedición, segunda pasada» (`docs/plan-2.0/redesign-2.1/`), opción **A · Centro por secciones** elegida por el propietario el 2026-10-26 (lienzos `AjustesA.dc.html` y `AjustesACampos.dc.html`). La opción B (`AjustesB.dc.html`, pestañas con iconos) queda descartada. Usa los componentes compartidos de la especificación 019.

## 1. Contexto y objetivo

Ajustes es hoy una sola pantalla con cuatro pestañas (Campos, Estilo, Cámara, General). Cada pestaña es una lista larga: para saber cómo está configurada la app hay que entrar en cada una y recorrerla, la vista previa de la marca ocupa la parte alta de dos pestañas y las opciones de Campos conservan el aspecto genérico de la plataforma, distinto del resto de la app.

Cuando esta funcionalidad esté hecha, Ajustes será un **centro por secciones**: una cabecera «Ajustes», una tarjeta oscura con la vista previa de la marca, el perfil activo y la acción «Editar marca», y debajo tres grupos de filas («Marca de agua», «Cámara», «General») con un icono, un título y un resumen de una línea del valor actual. Cada fila abre una subpantalla con las mismas opciones que existen hoy; Campos y Estilo mantienen la vista previa fija y las píldoras de perfil, y los campos visibles y adicionales de Campos adoptan las filas, baldosas e interruptores propios del lienzo. En horizontal el centro y esas dos subpantallas se muestran en dos columnas. Ninguna opción desaparece: solo cambia de sitio o de aspecto.

## 2. Actores

- **Técnico de campo:** quiere comprobar de un vistazo qué campos, estilo y perfil están activos antes de salir a fotografiar.
- **Supervisor con varias obras:** cambia de perfil y revisa el contador y el nombre de archivo que recibirán las fotos.
- **Usuario general:** ajusta cámara, tema, idioma y privacidad y consulta la versión.
- **Propietario del producto:** necesita saber qué secciones se abren para priorizar mejoras.

## 3. Historias de usuario

- **HU-01 (P1):** Como usuario, quiero un centro de Ajustes que resuma en una línea el valor actual de cada grupo de opciones, para saber cómo está configurada la app sin entrar en cada pantalla.
- **HU-02 (P1):** Como usuario, quiero abrir cada grupo en su propia subpantalla y volver al centro con «Atrás», para llegar a cualquier opción en dos toques como máximo.
- **HU-03 (P1):** Como técnico, quiero ver la vista previa de la marca y el perfil activo arriba del centro y en Campos y Estilo, para comprobar el resultado mientras ajusto.
- **HU-04 (P2):** Como usuario, quiero que el centro y las subpantallas se adapten al modo horizontal, para usar Ajustes con el teléfono apaisado.
- **HU-05 (P2):** Como usuario, quiero que las opciones de Campos tengan el mismo aspecto que el resto de la app (baldosas de icono e interruptores propios), para una interfaz coherente.
- **HU-06 (P3):** Como propietario del producto, quiero saber qué secciones abren los usuarios, para priorizar mejoras.

## 4. Requisitos funcionales

### RF-001: Centro de ajustes con tres grupos

- **Historia:** HU-01
- **Patrón EARS:** Evento
- **Requisito:** CUANDO el usuario abre Ajustes desde la cámara, el sistema DEBE mostrar el centro con la cabecera «Ajustes», la tarjeta de la marca y tres grupos de filas: «Marca de agua» (Campos, Estilo, Perfiles, Contador y nombre de archivo), «Cámara» (Captura, Disparo, Carpeta de guardado) y «General» (Apariencia, Idioma y privacidad, Acerca de), cada fila con una baldosa de icono, su título y un resumen de una línea.

```gherkin
Escenario: RF-001 — abrir el centro
  Dado que el usuario está en la cámara
  Cuando toca «Ajustes»
  Entonces ve la cabecera «Ajustes», la tarjeta de la marca y los grupos «Marca de agua», «Cámara» y «General»
  Y los grupos contienen 4, 3 y 3 filas respectivamente, cada una con icono, título y resumen
```

### RF-002: Tarjeta de la marca

- **Historia:** HU-03
- **Patrón EARS:** Estado
- **Requisito:** MIENTRAS el centro esté visible, el sistema DEBE mostrar en la tarjeta la vista previa de la marca con la configuración del perfil activo y datos de ejemplo, una píldora con el icono de perfil en color de acento, el nombre del perfil activo («Predeterminado» si no tiene nombre) y una flecha hacia abajo, y la acción «Editar marca» con el icono de lápiz (como en el lienzo).

```gherkin
Escenario: RF-002 — tarjeta con el perfil activo
  Dado que el perfil activo es «Obra Norte» con la plantilla «Banda»
  Cuando el usuario abre el centro
  Entonces la tarjeta muestra la marca con la plantilla «Banda» sobre una imagen de ejemplo
  Y la píldora dice «Obra Norte», con el icono de perfil a la izquierda y la flecha a la derecha
  Y se ve la acción «Editar marca» con el icono de lápiz
```

### RF-003: Reglas de los resúmenes

- **Historia:** HU-01
- **Patrón EARS:** Universal
- **Requisito:** El sistema DEBE componer el resumen de cada fila a partir de los valores actuales según la tabla «Resúmenes», uniendo las partes con « · », recortando con puntos suspensivos lo que no quepa en una línea y mostrando en tipografía de datos (monoespaciada) los resúmenes que son un dato (nombre de archivo y carpeta).

**Tabla «Resúmenes»**

| Fila | Partes del resumen |
|------|--------------------|
| Campos | Nombres de los campos cuyo interruptor está activado, en el orden de la marca (Fecha y hora, Dirección, Coordenadas, Altitud, Rumbo, Precisión GPS, Proyecto, Autor, Contador, Nota); el rumbo solo cuenta si el dispositivo tiene brújula. Sin ninguno: «Ningún campo activo». |
| Estilo | Plantilla (Clásica, Banda, Mínima, Etiqueta) · tamaño (Pequeña, Mediana, Grande, Muy grande) · «Fondo al N %». |
| Perfiles | Nombres de los perfiles («Predeterminado» para el que no tiene nombre) · «N de M perfiles» (M = límite vigente). |
| Contador y nombre de archivo | Con el contador activo: el nombre que recibirá la siguiente foto con la regla vigente (p. ej. «IMG_PUENTE_013.jpg» con contador en 12 y proyecto «Puente»; sin proyecto activo, «IMG_013.jpg»), en tipografía de datos. Apagado: «Contador apagado» · «Nombre por fecha y hora». |
| Captura | Relación (4:3, 16:9, 1:1, Full) · cuadrícula (Tercios, Áurea, Diagonales, Cruz o «Sin cuadrícula») · nivel y temporizador: si ambos están apagados, «Nivel y temporizador apagados»; si no, «Nivel activado/apagado» · «Temporizador 3 s/10 s/apagado». La resolución y la calidad JPEG no se resumen (se ven dentro de Captura, A-02). |
| Disparo | Ayudas activas entre «Botones de volumen», «Sonido», «Vibración» y «Selfies espejadas». Sin ninguna: «Sin ayudas de disparo activas». |
| Carpeta de guardado | Carpeta (DCIM/GeoNoteCam o Pictures/GeoNoteCam), en tipografía de datos. |
| Apariencia | «Tema del sistema/claro/oscuro» · «Colores del sistema activados/apagados» (esta parte solo en Android 12 o superior). |
| Idioma y privacidad | Idioma (Sistema, Español, English; solo en Android 13 o superior) · «Compartir sin ubicación» o «Compartir con ubicación». |
| Acerca de | Versión de la app (sin resumen si no se conoce). |

```gherkin
Escenario esquema: RF-003 — resumen de una fila
  Dado los valores <valores>
  Cuando el usuario abre el centro
  Entonces la fila <fila> muestra el resumen «<resumen>»

  Ejemplos:
    | fila                         | valores                                                      | resumen                                                   |
    | Estilo                       | plantilla Clásica, tamaño M, opacidad del fondo 50           | Clásica · Mediana · Fondo al 50 %                         |
    | Campos                       | activos fecha, dirección y nota; el resto apagado            | Fecha y hora · Dirección · Nota                           |
    | Campos                       | todos los campos apagados                                    | Ningún campo activo                                       |
    | Perfiles                     | perfiles «Predeterminado» y «Obra Norte», límite 5           | Predeterminado · Obra Norte · 2 de 5 perfiles             |
    | Contador y nombre de archivo | contador activo en 12, proyecto activo «Puente»              | IMG_PUENTE_013.jpg                                        |
    | Contador y nombre de archivo | contador apagado                                             | Contador apagado · Nombre por fecha y hora                |
    | Captura                      | 4:3, cuadrícula Tercios, nivel apagado, temporizador apagado | 4:3 · Tercios · Nivel y temporizador apagados             |
    | Captura                      | 16:9, sin cuadrícula, nivel activado, temporizador 3 s       | 16:9 · Sin cuadrícula · Nivel activado · Temporizador 3 s |
    | Disparo                      | volumen, sonido y vibración activos; espejo apagado          | Botones de volumen · Sonido · Vibración                   |
    | Carpeta de guardado          | DCIM/GeoNoteCam                                              | DCIM/GeoNoteCam                                           |
    | Apariencia                   | tema del sistema, colores del sistema apagados, Android 14   | Tema del sistema · Colores del sistema apagados           |
    | Idioma y privacidad          | Español, compartir sin ubicación apagado, Android 14         | Español · Compartir con ubicación                         |
    | Acerca de                    | versión 1.0.3                                                | 1.0.3                                                     |
```

### RF-004: Resúmenes y vista previa al día

- **Historia:** HU-01
- **Patrón EARS:** Compuesto
- **Requisito:** MIENTRAS el centro esté visible, CUANDO cambia cualquier valor (al volver de una subpantalla o al cambiar de perfil), el sistema DEBE mostrar los resúmenes y la vista previa recalculados sin que el usuario tenga que reabrir el centro.

```gherkin
Escenario: RF-004 — volver tras cambiar la plantilla
  Dado que la fila «Estilo» dice «Clásica · Mediana · Fondo al 50 %»
  Cuando el usuario abre «Estilo», elige la plantilla «Banda» y vuelve con «Atrás»
  Entonces la fila «Estilo» dice «Banda · Mediana · Fondo al 50 %»
  Y la vista previa de la tarjeta muestra la banda
```

### RF-005: Abrir una sección

- **Historia:** HU-02
- **Patrón EARS:** Evento
- **Requisito:** CUANDO el usuario toca una fila, la píldora del perfil (abre «Perfiles») o «Editar marca» (abre «Campos»), el sistema DEBE abrir la subpantalla correspondiente con una cabecera de una sola fila que muestre el botón «Atrás» y, a su derecha, el nombre del grupo en mayúsculas sobre el título de la sección (como en el lienzo; en adelante «Grupo › Sección»), y con las opciones de la tabla «Contenido de las secciones», con los mismos controles y efectos que tienen hoy.

**Tabla «Contenido de las secciones»**

| Sección | Opciones (todas existentes hoy) |
|---------|---------------------------------|
| Campos | Campos visibles (fecha y hora, dirección, coordenadas, altitud, nota) y campos adicionales (rumbo, precisión GPS, proyecto, autor, contador de fotos) como dos listas con el mismo aspecto (RF-013), nota personalizada, orden de los campos y «Restablecer valores predeterminados». |
| Estilo | Estilo de la marca (plantilla, tamaño, opacidad, colores, iconos, margen), posición, formatos (coordenadas, fecha y hora, reloj, zona horaria, unidades, dirección) y logo (si la configuración remota lo permite). |
| Perfiles | Selector de perfiles con gestión (ver RF-009). |
| Contador y nombre de archivo | Contador del perfil activo (ver RF-010). |
| Captura | Relación de aspecto, resolución, calidad JPEG, cuadrícula, nivel de horizonte y temporizador (A-02). |
| Disparo | Disparo con volumen, sonido de obturador, vibración y selfies espejadas. |
| Carpeta de guardado | Carpeta de guardado (DCIM/GeoNoteCam o Pictures/GeoNoteCam). |
| Apariencia | Tema y colores del sistema (Android 12 o superior). |
| Idioma y privacidad | Idioma de la app (Android 13 o superior) y «Compartir sin ubicación por defecto». |
| Acerca de | Versión, política de privacidad y licencias de fuentes. |

```gherkin
Escenario: RF-005 — abrir Captura
  Dado que el usuario está en el centro
  Cuando toca la fila «Captura»
  Entonces ve la cabecera «Cámara › Captura»: «CÁMARA» sobre «Captura», a la derecha de «Atrás», en una sola fila
  Y ve los selectores de relación de aspecto, resolución, calidad JPEG, cuadrícula, nivel y temporizador

Escenario: RF-005 — una opción sigue teniendo el mismo efecto
  Dado que el usuario está en «Captura»
  Cuando elige calidad JPEG «Máxima»
  Entonces las fotos siguientes se comprimen con calidad 97, como fija la especificación 016

Escenario: RF-005 — «Editar marca» abre Campos
  Dado que el usuario está en el centro
  Cuando toca «Editar marca» en la tarjeta
  Entonces ve la subpantalla «Marca de agua › Campos»
```

### RF-006: Volver al centro desde una subpantalla

- **Historia:** HU-02
- **Patrón EARS:** Evento
- **Requisito:** CUANDO el usuario pulsa «Atrás» (botón de la cabecera, botón del sistema o gesto) en una subpantalla, el sistema DEBE volver al centro conservando los cambios hechos.

```gherkin
Escenario: RF-006 — atrás desde Disparo
  Dado que el usuario desactivó «Sonido de obturador» en «Disparo»
  Cuando pulsa «Atrás»
  Entonces vuelve al centro
  Y la fila «Disparo» ya no menciona «Sonido»
```

### RF-007: Volver a la cámara desde el centro

- **Historia:** HU-02
- **Patrón EARS:** Evento
- **Requisito:** CUANDO el usuario pulsa «Atrás» en el centro, el sistema DEBE volver a la cámara.

```gherkin
Escenario: RF-007 — atrás desde el centro
  Dado que el usuario abrió Ajustes desde la cámara y está en el centro
  Cuando pulsa «Atrás»
  Entonces vuelve a la cámara
```

### RF-008: Vista previa y píldoras fijas en Campos y Estilo

- **Historia:** HU-03
- **Patrón EARS:** Estado
- **Requisito:** MIENTRAS el usuario esté en «Campos» o «Estilo», el sistema DEBE mantener fijas sobre la lista desplazable, en este orden, la vista previa de la marca y, debajo, las píldoras de perfil (una por perfil, la activa resaltada con el icono de perfil, y «Nuevo» para crear; sin el menú de gestión, que vive en «Perfiles», A-17), y DEBE actualizar la vista previa con cada cambio.

```gherkin
Escenario: RF-008 — cambiar el tamaño con la lista desplazada
  Dado que el usuario desplazó «Estilo» hasta el final
  Cuando cambia el tamaño a «L»
  Entonces la vista previa sigue visible arriba y muestra el texto más grande
  Y las píldoras de perfil siguen visibles debajo de la vista previa y sobre la lista
```

### RF-009: Sección Perfiles

- **Historia:** HU-03
- **Patrón EARS:** Evento
- **Requisito:** CUANDO el usuario abre «Perfiles», el sistema DEBE mostrar los perfiles como píldoras (la activa resaltada con el icono de perfil), la píldora «Nuevo» para crear (siempre tocable; con el límite alcanzado, el intento produce el aviso de RF-018), el menú con renombrar y eliminar y el texto «N de M perfiles», con las reglas de perfiles de la especificación 016 sin cambios.

```gherkin
Escenario: RF-009 — activar otro perfil
  Dado los perfiles «Predeterminado» (activo) y «Obra Norte»
  Cuando el usuario abre «Perfiles» y toca «Obra Norte»
  Entonces «Obra Norte» queda resaltado como activo
  Y al volver al centro la píldora de la tarjeta dice «Obra Norte»
```

### RF-010: Sección Contador y nombre de archivo

- **Historia:** HU-01
- **Patrón EARS:** Evento
- **Requisito:** CUANDO el usuario abre «Contador y nombre de archivo», el sistema DEBE mostrar el valor del contador del perfil activo («Siguiente foto: #NNNN»), la acción «Reiniciar contador» con confirmación y el nombre que recibirá la siguiente foto (en tipografía de datos).

```gherkin
Escenario: RF-010 — contador en 12 con proyecto
  Dado el contador del perfil activo en 12, el contador activo y el proyecto activo «Puente»
  Cuando el usuario abre «Contador y nombre de archivo»
  Entonces ve «Siguiente foto: #0013»
  Y ve el nombre «IMG_PUENTE_013.jpg»
  Y ve la acción «Reiniciar contador»
```

### RF-011: Contador apagado

- **Historia:** HU-01
- **Patrón EARS:** No deseado
- **Requisito:** SI el contador de fotos está apagado, ENTONCES el sistema DEBE indicar en «Contador y nombre de archivo» que el nombre se forma con la fecha y la hora y que el contador se activa en «Campos › Campos adicionales», sin ocultar el valor ni el reinicio.

```gherkin
Escenario: RF-011 — contador apagado
  Dado que el contador de fotos está apagado y vale 12
  Cuando el usuario abre «Contador y nombre de archivo»
  Entonces ve «Siguiente foto: #0013»
  Y ve «Nombre por fecha y hora» con la indicación de activar el contador en «Campos › Campos adicionales»
```

### RF-012: Disposición en horizontal

- **Historia:** HU-04
- **Patrón EARS:** Estado
- **Requisito:** MIENTRAS el ancho de la pantalla sea mayor que el alto, el sistema DEBE mostrar el centro en dos columnas (tarjeta de la marca a la izquierda, grupos desplazables a la derecha) y «Campos» y «Estilo» con la vista previa y las píldoras a la izquierda y la lista a la derecha; las demás subpantallas DEBEN ocupar todo el ancho.

```gherkin
Escenario: RF-012 — centro apaisado
  Dado que el usuario está en el centro
  Cuando gira el teléfono a horizontal
  Entonces la tarjeta de la marca queda a la izquierda ocupando todo el alto
  Y los tres grupos quedan a la derecha y se desplazan sin tapar la tarjeta

Escenario: RF-012 — Campos apaisado
  Dado que el usuario está en «Campos»
  Cuando gira el teléfono a horizontal
  Entonces la vista previa y las píldoras quedan a la izquierda y la lista de opciones a la derecha
```

### RF-013: Campos con el aspecto del sistema de diseño

- **Historia:** HU-05
- **Patrón EARS:** Universal
- **Requisito:** El sistema DEBE mostrar los campos visibles (fecha y hora, dirección, coordenadas, altitud, nota) y los campos adicionales (rumbo, precisión GPS, proyecto, autor, contador de fotos) como dos listas de filas con el mismo aspecto, cada fila con baldosa de icono en color de acento si el campo está activo y apagada si no, e interruptor propio que conmuta al tocar cualquier punto de la fila; DEBE mostrar a la derecha de la etiqueta «Campos visibles» la acción de texto «Reordenar», que desplaza la lista hasta la sección «Orden de los campos» (A-15); y DEBE mostrar la nota personalizada y la posición de la marca con el grupo y la etiqueta del sistema de diseño; todo conservando su comportamiento actual (campos de texto de proyecto y autor bajo su fila, texto de ayuda del contador, rumbo deshabilitado sin brújula; campos de texto y desplegable con el aspecto de A-18).

```gherkin
Escenario: RF-013 — apagar Coordenadas
  Dado que «Coordenadas» está activo con la baldosa en acento
  Cuando el usuario apaga su interruptor
  Entonces la baldosa pasa a apagada y el interruptor a desactivado
  Y la marca de las fotos siguientes no lleva coordenadas

Escenario: RF-013 — activar Proyecto desde el título de la fila
  Dado que «Proyecto» está apagado en «Campos adicionales»
  Cuando el usuario toca el título de la fila
  Entonces el interruptor pasa a activado y la baldosa a acento
  Y aparece el campo de texto del nombre del proyecto bajo la fila, como hoy

Escenario: RF-013 — rumbo sin brújula
  Dado un dispositivo sin brújula
  Cuando el usuario abre «Campos»
  Entonces la fila «Rumbo» se muestra deshabilitada, con la baldosa apagada y el resumen «No disponible en este dispositivo»
  Y tocarla no cambia nada

Escenario: RF-013 — «Reordenar» desde Campos visibles
  Dado que el usuario está al principio de «Campos», con la etiqueta «CAMPOS VISIBLES» a la izquierda y «Reordenar» a su derecha en color de acento
  Cuando toca «Reordenar»
  Entonces la lista se desplaza hasta la sección «Orden de los campos»
  Y el orden de los campos sigue siendo el mismo hasta que el usuario mueva alguno
```

### RF-014: Sección conservada al girar

- **Historia:** HU-04
- **Patrón EARS:** Compuesto
- **Requisito:** MIENTRAS el usuario esté en una subpantalla, CUANDO gira el teléfono, el sistema DEBE seguir mostrando la misma subpantalla con los cambios hechos, sin volver al centro.

```gherkin
Escenario: RF-014 — girar en Apariencia
  Dado que el usuario está en «Apariencia» y acaba de elegir el tema «Oscuro»
  Cuando gira el teléfono
  Entonces sigue en «Apariencia» con el tema «Oscuro» seleccionado
```

### RF-015: Analítica de secciones

- **Historia:** HU-06
- **Patrón EARS:** Evento
- **Requisito:** CUANDO se abre una sección desde el centro (fila, píldora del perfil o «Editar marca»), el sistema DEBE registrar «settings_section_opened» con «section» igual a `fields`, `style`, `profiles`, `counter`, `capture`, `shutter`, `saving`, `appearance`, `language_privacy` o `about`; este evento sustituye a «settings_tab_selected» (RF-017 de la especificación 016), que deja de emitirse.

```gherkin
Escenario: RF-015 — abrir Captura registrado
  Dado que el usuario está en el centro
  Cuando toca la fila «Captura»
  Entonces se registra «settings_section_opened» con «section» = «capture»
  Y no se registra «settings_tab_selected»
```

### RF-016: Vista de pantalla una vez por visita

- **Historia:** HU-06
- **Patrón EARS:** Universal
- **Requisito:** El sistema DEBE registrar la vista de pantalla de Ajustes («screen_view» con «settings») una sola vez por visita al centro, y NO DEBE repetirla al entrar en cada subpantalla.

```gherkin
Escenario: RF-016 — una visita, tres secciones
  Dado que el usuario abre Ajustes desde la cámara
  Cuando abre «Campos», vuelve, abre «Estilo», vuelve y abre «Captura»
  Entonces «screen_view» de Ajustes se registró una sola vez
```

### RF-017: Clave de sección desconocida

- **Historia:** HU-02
- **Patrón EARS:** No deseado
- **Requisito:** SI al restaurar la navegación la clave de sección guardada no corresponde a ninguna sección (por ejemplo, tras una actualización que la retiró), ENTONCES el sistema DEBE mostrar la subpantalla «Campos» en su lugar.

```gherkin
Escenario: RF-017 — clave retirada
  Dado un estado de navegación guardado con la clave de sección «quality», que ya no existe
  Cuando la app restaura esa pantalla
  Entonces muestra «Marca de agua › Campos»
```

### RF-018: Avisos en la pantalla visible

- **Historia:** HU-02
- **Patrón EARS:** No deseado
- **Requisito:** SI una operación falla o se rechaza (límite de perfiles, último perfil, nombre no válido, logo no utilizable, patrón de fecha no válido), ENTONCES el sistema DEBE mostrar el aviso correspondiente en la pantalla en la que esté el usuario (centro o subpantalla), con los mismos textos que hoy.

```gherkin
Escenario: RF-018 — sexto perfil desde Perfiles
  Dado que existen 5 perfiles y el límite es 5
  Cuando el usuario toca «Nuevo» en «Perfiles», escribe «Obra Sur» y confirma
  Entonces ve el aviso «Máximo de perfiles alcanzado» en «Perfiles»
  Y siguen existiendo 5 perfiles
```

### RF-019: Toque repetido en una fila

- **Historia:** HU-02
- **Patrón EARS:** No deseado
- **Requisito:** SI el usuario toca dos veces seguidas la misma fila antes de que se abra la subpantalla, ENTONCES el sistema DEBE abrirla una sola vez, de modo que un único «Atrás» vuelva al centro.

```gherkin
Escenario: RF-019 — doble toque en Estilo
  Dado que el usuario está en el centro
  Cuando toca dos veces seguidas la fila «Estilo»
  Entonces ve «Estilo» una sola vez
  Y un solo «Atrás» lo devuelve al centro
```

## 5. Requisitos no funcionales

- **RNF-001 (Accesibilidad):** cada fila del centro mide 56 dp de alto y es tocable en toda su superficie; píldoras, botones, la acción «Reordenar» y la acción «Atrás» ofrecen 48 dp de área táctil; el lector de pantalla lee título y resumen de cada fila del centro como un solo elemento, cada fila con interruptor de Campos como un solo elemento que anuncia su título y su estado (activado/desactivado) y conmuta al tocar cualquier punto, la píldora del perfil como «Perfil de marca: X. Toca para cambiar» y el botón «Atrás» como «Volver a la cámara» (centro) o «Volver a Ajustes» (subpantalla).
- **RNF-002 (Rendimiento):** los resúmenes se calculan con una función pura, sin acceso a disco ni red, en el hilo principal y en menos de 1 ms para las 10 filas; abrir el centro no decodifica ninguna imagen salvo el logo (≤ 256 px, como hoy); las subpantallas siguen usando listas perezosas.
- **RNF-003 (Adaptación):** en vertical la tarjeta de la marca y la vista previa fija de Campos/Estilo tienen proporción 9:4 del ancho disponible (≈ 2,25:1: 160 dp de alto con 358 dp de ancho, como el lienzo) y el centro se desplaza sin recortes en 360×640 dp; en horizontal la columna de la tarjeta ocupa el 40 % del ancho y la de los grupos el 60 %.
- **RNF-004 (Datos):** no cambia ningún esquema de preferencias ni se pierde ningún valor guardado por las especificaciones 011, 015, 016 y 017.
- **RNF-005 (Idiomas):** todo texto nuevo existe en español e inglés.

## 6. Casos límite

- Perfiles todavía no cargados al abrir el centro: la píldora muestra «Predeterminado» y la fila Perfiles «0 de 5 perfiles» hasta que llegan los datos (menos de un segundo).
- Perfil sin nombre: se muestra «Predeterminado» (texto localizado) en la píldora y en los resúmenes.
- Nombres de perfil, proyecto o nota largos: una línea con puntos suspensivos; el texto completo se ve en la subpantalla.
- Proyecto activo con nombre vacío: el nombre de archivo es «IMG_013.jpg»; proyecto escrito pero desactivado: no aparece en el nombre (misma regla que al capturar).
- Contador en 999: el resumen muestra «IMG_1000.jpg» (mínimo 3 dígitos, como la especificación 016).
- Rumbo activado en un dispositivo sin brújula: no cuenta como campo activo en el resumen de Campos y su fila se muestra deshabilitada (RF-013).
- Logo desactivado por la configuración remota: Estilo no muestra la sección de logo (como hoy) y el resumen no cambia.
- Android 11 o anterior: Apariencia no muestra ni resume los colores del sistema; Android 12: Idioma y privacidad no muestra ni resume el idioma.
- Versión no disponible: la fila Acerca de no muestra resumen.
- Diálogo abierto (restablecer, reiniciar contador, crear, renombrar o eliminar perfil) y «Atrás»: se cierra el diálogo primero, como hoy.
- Nota escrita en Campos y salida de Ajustes antes de 300 ms: igual que hoy, se guarda mientras Ajustes siga abierto (centro o subpantalla); si se sale de Ajustes antes de ese plazo, lo no guardado se pierde (comportamiento vigente de la especificación 016).
- Girar en el centro: se conserva el centro; la posición de desplazamiento puede reiniciarse al cambiar entre una y dos columnas (la tarjeta cambia de sitio).
- Cambio de perfil desde «Perfiles» o desde las píldoras de Campos/Estilo: al volver, la tarjeta y los resúmenes son los del nuevo perfil.
- Abrir Ajustes dos veces seguidas desde la cámara: una sola instancia del centro.
- Límite remoto de perfiles menor que los existentes: el resumen muestra «N de M perfiles» con M el límite vigente aunque N sea mayor; no se borra ninguno.
- «Nuevo» con el límite de perfiles alcanzado: la píldora sigue tocable; al confirmar el nombre se muestra «Máximo de perfiles alcanzado» y no se crea nada (RF-009, RF-018).

## 7. Fuera de alcance

- Opción B «Pestañas con iconos» (`AjustesB.dc.html`): descartada por el propietario.
- Cambiar el contenido, el orden interno o el comportamiento de las opciones de cada sección (campos, formatos, estilo, logo, cámara, general): especificaciones 015, 016 y 017. La resolución y la calidad JPEG cambian de sitio (a «Captura», A-02) sin cambiar de comportamiento.
- Lógica de perfiles, notas rápidas y contador (especificaciones 015 y 016): aquí solo cambian de sitio o de aspecto.
- Definición de los componentes compartidos (interruptor, baldosa, fila, grupo, píldora, cabecera): especificación 019.
- La fila «Nota» con resumen «toca para editar» (fila con interruptor y acción propia) y la fusión de campos visibles y adicionales en una sola lista que dibuja el lienzo de Campos: se cubren con la sección existente «Nota personalizada» y con las dos listas actuales (A-15). El enlace «Reordenar» sí se adopta (RF-013), pero solo desplaza la lista hasta la sección existente «Orden de los campos»: no hay un reordenado nuevo.
- Controles propios para los campos de texto, los menús desplegables y los botones de texto de los diálogos: siguen siendo los de la plataforma con los colores y la forma del tema (A-18) hasta que la especificación 019 los ofrezca.
- Cámara inmersiva con carril lateral (020) y galería (022); la vista previa en vivo de la cámara se deja como está.
- Búsqueda dentro de Ajustes y enlaces profundos a una sección desde fuera de la app.
- Limpieza de los textos heredados de Ajustes que la app conserva duplicados fuera de esta pantalla (se hará en una tarea aparte; ver el plan).
- Pruebas de interfaz instrumentadas (F-43, rechazada para 2.0).

## 8. Aclaraciones

| ID | Pregunta | Decisión | Fecha |
|----|----------|----------|-------|
| A-01 | ¿Qué abre la píldora del perfil activo de la tarjeta? | La subpantalla «Perfiles» (la misma que la fila), no una hoja aparte: un solo lugar para gestionar perfiles. | 2026-10-26 |
| A-02 | ¿Cómo se llama la tercera fila de «Cámara»? El lienzo la nombra «Carpeta de guardado» con la carpeta como único resumen. | Se respeta el lienzo: «Carpeta de guardado», con la carpeta como único resumen en tipografía de datos; su subpantalla contiene solo el selector de carpeta. La resolución y la calidad JPEG (016, RF-012) deben seguir existiendo: pasan a «Captura», junto a la relación de aspecto, sin cambiar de comportamiento; el resumen de Captura sigue siendo el del lienzo (sin resolución ni JPEG). Alternativa descartada (decidida por el redactor en la primera versión y retirada tras la revisión de fidelidad): «Guardado y calidad» con resumen «DCIM/GeoNoteCam · Resolución máxima · JPEG alta», que cambiaba un texto dado por el propietario y mezclaba un dato con texto en una misma línea. | 2026-10-26 |
| A-03 | ¿Qué contiene «Idioma y privacidad»? | El idioma (hoy en Apariencia) y «Compartir sin ubicación por defecto»; Apariencia conserva tema y colores del sistema. Cambio de sitio, no de comportamiento. | 2026-10-26 |
| A-04 | ¿Dónde queda el interruptor «Contador de fotos»? | Sigue en Campos › Campos adicionales (en el lienzo, «Número de foto»); la subpantalla Contador muestra valor, reinicio y nombre de archivo y, si el contador está apagado, indica dónde activarlo. No se duplica el interruptor. | 2026-10-26 |
| A-05 | ¿Formato del nombre de archivo del resumen? El lienzo muestra «IMG_PUENTE_0012.jpg». | Se respeta la regla vigente (016, RF-011: mínimo 3 dígitos) y se muestra el nombre de la siguiente foto: con contador en 12 y proyecto «Puente», «IMG_PUENTE_013.jpg». La regla se comparte con el guardado (una sola fuente), sin duplicarla en Ajustes. | 2026-10-26 |
| A-06 | ¿Cómo quedan las pestañas y la aclaración A-07 de la 016 («la pestaña se conserva al girar»)? | Desaparecen las pestañas; A-07 deja de aplicar: la sección abierta es un destino propio de la navegación y se conserva al girar sin guardar ningún índice (RF-014); la cámara abre siempre el centro. A-02, A-05 y A-06 de la 016 se mantienen en espíritu (vista previa y perfiles solo en Campos y Estilo; dos columnas en horizontal). La 016 y las notas de implementación se anotan al cerrar esta funcionalidad: RF-001 y A-07 superados; RF-017 superado solo en lo relativo a «settings_tab_selected» (los demás eventos, «quick_note_saved», «profile_created» y «profile_switched», siguen vigentes; la 020 RF-023 los conserva). | 2026-10-26 |
| A-07 | ¿Resúmenes con conjunciones, como «Fecha, dirección y nota activos», «Predeterminado y Obra Norte · hasta 5» y «Botones de volumen, sonido y vibración» del lienzo? | Las partes se unen con « · » en ambos idiomas (como ya hacen las filas Estilo, Captura y Apariencia del lienzo); así se evitan reglas gramaticales (último separador, concordancia de «activos», nombres en minúscula) distintas en español e inglés. Ejemplos: «Fecha y hora · Dirección · Nota», «Predeterminado · Obra Norte · 2 de 5 perfiles», «Botones de volumen · Sonido · Vibración». Decisión del redactor por delegación; si el propietario prefiere el lienzo literal, la alternativa está acotada: un último separador (« y » / « and »), nombres cortos en minúscula por campo, «%1$s activos» / «%1$s on» y «hasta %1$d» / «up to %1$d», sin cambiar nada más. | 2026-10-26 |
| A-08 | ¿Dónde queda «Restablecer valores predeterminados»? | Al final de «Campos», como hoy. | 2026-10-26 |
| A-09 | ¿La cabecera de subpantalla lleva el grupo encima del título, junto al botón «Atrás», como en el lienzo? | Sí: la etiqueta del grupo («MARCA DE AGUA») va sobre el título («Campos»), a la derecha del botón «Atrás», en la fila de 44 dp de la cabecera compartida de la 019, que ofrece exactamente esa etiqueta superior opcional (019, RF-011, escenario «subpantalla con etiqueta superior»). Misma disposición que el lienzo. | 2026-10-26 |
| A-10 | ¿Resúmenes de nombre de archivo y carpeta en tipografía de datos (Plex Mono)? | Sí, en firme: la fila compartida de la 019 admite un resumen en tipografía de datos. Lo usan las filas «Contador y nombre de archivo» y «Carpeta de guardado» del centro y la fila «Nombre del próximo archivo» de la subpantalla Contador (RF-003, RF-010). | 2026-10-26 |
| A-11 | Pruebas al final por decisión del propietario. | Las pruebas unitarias (resúmenes, rutas, ViewModel, sección) se escriben en la última fase «Pruebas y cierre»; cada tarea de implementación cierra con la compilación del módulo y la verificación de estilo. | 2026-10-26 |
| A-12 | ¿Las subpantallas registran su propia vista de pantalla? | No: forman parte de Ajustes; «screen_view» se registra una vez por visita (RF-016) y cada apertura de sección se mide con «settings_section_opened» (RF-015). | 2026-10-26 |
| A-13 | ¿Qué ocurre con una clave de sección desconocida? | Se muestra «Campos» (RF-017), el mismo respaldo que hoy aplica el índice de pestaña fuera de rango. | 2026-10-26 |
| A-14 | ¿Qué proporción tienen la tarjeta del centro y la vista previa de Campos y Estilo? El lienzo dibuja 358×160 dp en el centro (≈ 2,24:1) y 358×150 dp en Campos (≈ 2,39:1). | En vertical, proporción 9:4 del ancho (≈ 2,25:1: 159 dp con 358 dp de ancho), la misma en la tarjeta y en Campos/Estilo; es la del lienzo del centro y queda a 9 dp de la de Campos. Se descartan 16:9 (201 dp de alto, un 25 % más que el lienzo: empuja los grupos hacia abajo) y un alto fijo (en tabletas y apaisado produciría una banda desproporcionada). En horizontal se conserva la columna a toda altura de la 016 (3:4). | 2026-10-26 |
| A-15 | El lienzo de Campos dibuja una sola lista de nueve filas, el enlace «Reordenar» junto a «Campos visibles», la fila «Nota» con resumen «Obra Puente Norte · toca para editar» y no dibuja «Precisión GPS». ¿Se adopta tal cual? | Se adopta el aspecto de fila (baldosa por estado, interruptor propio, 56 dp) en las dos listas, «Campos visibles» y «Campos adicionales», que conservan la estructura de la 015 (dos listas: la posición de «Rumbo» en la segunda, los campos de texto de proyecto y autor bajo su fila y el texto de ayuda del contador). «Reordenar» se adopta con la acción de texto de la etiqueta de sección de la 019 (`SectionLabelAction`, 019 RF-010 y A-15): con el texto «Reordenar» del lienzo, desplaza la lista hasta la sección existente «Orden de los campos», que se conserva tal cual (no hay reordenado nuevo; componer con lo existente, alcance fijado por el propietario). La fila «Nota» con «toca para editar» no se compone: sería el modo «interruptor con acción propia» de la fila de la 019 (019 RF-004, dos nodos accesibles) y en Campos todas las filas con interruptor conmutan al tocar cualquier punto (un solo nodo, RNF-001); la nota se edita en «Nota personalizada», así que la 019 puede anotar ese modo como sin consumidor en 2.1. «Precisión GPS» se mantiene aunque el lienzo no la dibuje (ninguna opción desaparece). | 2026-10-26 |
| A-16 | El lienzo del centro muestra solo dos filas en «General» (Apariencia, Idioma y privacidad). ¿De dónde sale «Acerca de»? | Se añade como tercera fila de «General» porque sus opciones de la 016 (versión, política de privacidad, licencias de fuentes) no pueden desaparecer y no caben en las otras dos filas. Misma baldosa en tinte de éxito que el resto del grupo. | 2026-10-26 |
| A-17 | Píldoras de perfil: ¿en qué orden respecto a la vista previa, con qué icono y dónde queda el menú de gestión («⋮», crear/renombrar/eliminar)? | Orden del lienzo: vista previa arriba y píldoras debajo. La píldora activa lleva el icono de perfil (el mismo que la píldora de la tarjeta y que la píldora de contexto de la cámara 020). El menú «⋮» solo se muestra en «Perfiles» (RF-009); en Campos y Estilo solo píldoras y «Nuevo», como en el lienzo. «Nuevo» permanece tocable aunque el límite esté alcanzado: abre el diálogo de nombre y, al confirmar, el aviso «Máximo de perfiles alcanzado» llega como hoy (RF-018), así el escenario de la 016 sigue siendo comprobable. | 2026-10-26 |
| A-18 | La 019 deja fuera de su catálogo los campos de texto, los menús desplegables y los botones de texto de los diálogos y dice que la 021 decidirá sobre ellos. ¿Qué aspecto tienen en Ajustes? | Los campos de texto (nota, proyecto, autor y nombre de perfil en sus diálogos), el desplegable de posición y los botones de texto de los diálogos siguen siendo los de Material 3 con los tokens del tema (borde de contorno, acento al enfocar, forma de botón), como la 020 A-13, hasta que la 019 ofrezca controles propios. Los desplegables y botones de texto de Estilo (formatos, logo) pertenecen a secciones que no se tocan y quedan bajo la misma excepción. Son las únicas piezas de la plataforma por defecto que quedan en Ajustes y se registran como excepción a «controles propios». | 2026-10-26 |
| A-19 | Revisión en dispositivo: en horizontal la píldora del perfil y «Editar marca» se anclaban a la columna del 40 % y no a la tarjeta 3:4, sobresalían de ella y tapaban la marca; en un teléfono estrecho (columna de unos 257 dp) «Editar marca» tapaba la mitad de la marca aunque quedara dentro. ¿Dónde van en el centro apaisado (RF-002, RF-012)? | La píldora y el botón se anclan siempre a la propia tarjeta. En vertical no cambia nada. En horizontal «Editar marca» va bajo la tarjeta, centrado con ella, y la tarjeta se encoge en alto lo justo para dejarle sitio: la columna sigue ocupando todo el alto y el botón ya no tapa la marca. | 2026-10-26 |

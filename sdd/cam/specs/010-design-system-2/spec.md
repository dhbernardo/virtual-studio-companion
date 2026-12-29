# Especificación 010: Design System 2.0 «Expedición»

> **Estado:** Aprobado
> **Creada:** 2026-10-25 · **Carpeta:** `specs/010-design-system-2/`
> **Aprobación:** por delegación expresa del propietario del producto (sesión del 2026-10-25: «tú lo apruebas y resuelves las dudas con la mejor alternativa»). Origen: `docs/plan-2.0/README.md` §4, funcionalidades F-01, F-02, F-03 y F-04.

## 1. Contexto y objetivo

En la versión 1.0.2 la aplicación nunca se ve como fue diseñada: en Android 12+ el color dinámico del sistema sustituye la paleta de la marca por los colores del fondo de pantalla, las fuentes son las del sistema y cada pantalla repite estilos a mano. Esto resta identidad en tienda y legibilidad en campo (sol directo, guantes).

Cuando esta funcionalidad esté hecha, la aplicación tendrá una identidad propia («Expedición»: grafito profundo, naranja señal y datos en monoespaciada) aplicada por defecto, un tema claro / oscuro / del sistema elegible, una cámara siempre oscura y una biblioteca de piezas visuales reutilizables que desbloquean las pantallas de las especificaciones 012 a 018.

## 2. Actores

- **Técnico de campo:** fotografía evidencias al aire libre; necesita contraste alto bajo el sol y controles grandes.
- **Usuario que personaliza su teléfono:** quiere que la app combine con su fondo de pantalla (Material You).
- **Equipo de desarrollo:** construye pantallas nuevas sin repetir estilos.

## 3. Historias de usuario

- **HU-01 (P1):** Como técnico de campo, quiero que la app use siempre su paleta de alto contraste, para leer los controles bajo el sol.
- **HU-02 (P1):** Como equipo de desarrollo, quiero una biblioteca de componentes con los tokens de la marca, para construir las pantallas nuevas sin estilos a mano.
- **HU-03 (P2):** Como usuario, quiero elegir tema claro, oscuro o el del sistema, para usar la app con la apariencia que prefiero, manteniendo la cámara siempre oscura.
- **HU-04 (P2):** Como usuario que personaliza su teléfono, quiero poder activar los colores del sistema, para que la app combine con mi fondo de pantalla.

## 4. Requisitos funcionales

### RF-001: Paleta propia por defecto

- **Historia:** HU-01
- **Patrón EARS:** Universal
- **Requisito:** El sistema DEBE pintar la interfaz con la paleta «Expedición» (claro y oscuro) definida en el plan 2.0 mientras los colores del sistema estén desactivados, que es el valor por defecto.

```gherkin
Escenario: RF-001 — paleta propia en un Android 14 recién instalado
  Dado que la app está recién instalada en un teléfono con Android 14 y fondo de pantalla azul
  Cuando se abre la pantalla de Ajustes con tema oscuro
  Entonces el fondo es grafito #0F1214
  Y el color de acento es naranja señal #FF7A1A
```

### RF-002: Tipografía empaquetada

- **Historia:** HU-01
- **Patrón EARS:** Universal
- **Requisito:** El sistema DEBE mostrar los textos de interfaz con Archivo y los datos (coordenadas, hora, altitud, rumbo) con IBM Plex Mono, ambas incluidas en la app, sin descargarlas en tiempo de ejecución.

```gherkin
Escenario: RF-002 — fuentes disponibles sin red en un teléfono Huawei
  Dado un teléfono Huawei sin servicios de Google y sin conexión
  Cuando se abre la app
  Entonces los títulos usan Archivo y las coordenadas usan IBM Plex Mono
```

### RF-003: Escala tipográfica, formas y espaciado

- **Historia:** HU-02
- **Patrón EARS:** Universal
- **Requisito:** El sistema DEBE exponer los tokens de la escala tipográfica (display 36, headline 28, title 22, body 16, label 12 en mayúsculas, data 14 mono), de forma (base 10 dp, chips 8 dp, hojas y diálogos 16 dp) y de espaciado (4, 8, 12, 16, 24, 32 dp) con objetivo táctil mínimo de 48 dp y disparador de 76 dp.

```gherkin
Escenario: RF-003 — tokens consultables
  Dado el módulo de sistema de diseño
  Cuando una pantalla consulta el radio de un chip y el tamaño del disparador
  Entonces obtiene 8 dp y 76 dp respectivamente
```

### RF-004: Colores semánticos separados del acento

- **Historia:** HU-02
- **Patrón EARS:** Universal
- **Requisito:** El sistema DEBE ofrecer los colores semánticos de éxito, aviso, información, error y el fondo translúcido de controles sobre el visor como tokens propios, distintos del color de acento.

```gherkin
Escenario: RF-004 — aviso distinto del acento
  Dado el tema oscuro
  Cuando un componente pide el color de aviso
  Entonces recibe #E0B04C, distinto del acento #FF7A1A
```

### RF-005: Tema claro, oscuro o del sistema

- **Historia:** HU-03
- **Patrón EARS:** Estado
- **Requisito:** MIENTRAS la preferencia de tema sea «claro», «oscuro» o «sistema», el sistema DEBE aplicar respectivamente el esquema claro, el oscuro o el que indique el modo oscuro del dispositivo en Ajustes y Galería.

```gherkin
Escenario esquema: RF-005 — resolución del tema
  Dado que la preferencia de tema es <preferencia>
  Y el dispositivo está en modo oscuro <modo_sistema>
  Cuando se dibuja la pantalla de Ajustes
  Entonces se usa el esquema <esquema>

  Ejemplos:
    | preferencia | modo_sistema | esquema |
    | claro       | sí           | claro   |
    | oscuro      | no           | oscuro  |
    | sistema     | sí           | oscuro  |
    | sistema     | no           | claro   |
```

### RF-006: Cámara siempre oscura

- **Historia:** HU-03
- **Patrón EARS:** Estado
- **Requisito:** MIENTRAS se muestre la cámara o el visor de fotos, el sistema DEBE usar el esquema oscuro aunque la preferencia de tema sea «claro».

```gherkin
Escenario: RF-006 — cámara oscura con tema claro
  Dado que la preferencia de tema es «claro»
  Cuando se abre la cámara
  Entonces los controles se dibujan sobre fondo grafito con el esquema oscuro
```

### RF-007: Colores del sistema opcionales

- **Historia:** HU-04
- **Patrón EARS:** Opcional
- **Requisito:** DONDE el usuario haya activado «Usar colores del sistema» y el dispositivo tenga Android 12 o superior, el sistema DEBE usar el esquema de color dinámico derivado del fondo de pantalla.

```gherkin
Escenario: RF-007 — Material You activado en Android 13
  Dado que «Usar colores del sistema» está activado en un Android 13
  Cuando se abre Ajustes
  Entonces el acento proviene del fondo de pantalla y no es #FF7A1A
```

### RF-008: Colores del sistema en Android anterior a 12

- **Historia:** HU-04
- **Patrón EARS:** No deseado
- **Requisito:** SI «Usar colores del sistema» está activado en un dispositivo con Android 11 o anterior, ENTONCES el sistema DEBE usar la paleta propia sin mostrar ningún error.

```gherkin
Escenario: RF-008 — Android 10 con colores del sistema activados
  Dado que «Usar colores del sistema» está activado en un Android 10
  Cuando se abre Ajustes
  Entonces se usa la paleta «Expedición»
  Y no aparece ningún mensaje de error
```

### RF-009: Biblioteca de componentes nuevos

- **Historia:** HU-02
- **Patrón EARS:** Universal
- **Requisito:** El sistema DEBE proveer los componentes chip, selector segmentado, deslizador horizontal y vertical, fila de ajustes, cabecera de sección, hoja inferior, dial de zoom, anillo de enfoque y tarjeta de vista previa de marca, todos con los textos recibidos por parámetro.

```gherkin
Escenario: RF-009 — chip seleccionado con texto externo
  Dado un chip con el texto «4:3» recibido por parámetro
  Cuando se marca como seleccionado
  Entonces se dibuja con fondo de acento y texto «4:3» sobre acento
```

### RF-010: Componentes existentes re-estilizados

- **Historia:** HU-02
- **Patrón EARS:** Universal
- **Requisito:** El sistema DEBE aplicar los tokens 2.0 al disparador, al botón circular, a la tarjeta de sección, al diálogo de alerta y a la barra superior existentes sin cambiar sus parámetros públicos.

```gherkin
Escenario: RF-010 — disparador con anillo de acento
  Dado el disparador en reposo
  Cuando se dibuja en la cámara
  Entonces tiene 76 dp de diámetro y anillo exterior de color acento
```

### RF-011: Valores fuera de rango en controles continuos

- **Historia:** HU-02
- **Patrón EARS:** No deseado
- **Requisito:** SI un deslizador o el dial de zoom recibe un valor fuera de su rango, ENTONCES el sistema DEBE mostrarlo acotado al extremo más cercano del rango.

```gherkin
Escenario: RF-011 — zoom por encima del máximo
  Dado un dial de zoom con rango de 0.6x a 10x
  Cuando recibe el valor 15x
  Entonces el indicador se muestra en 10x
```

## 5. Requisitos no funcionales

- **RNF-001 (Tamaño):** las fuentes empaquetadas no añaden más de 800 KB al APK.
- **RNF-002 (Accesibilidad):** todo componente interactivo nuevo ofrece un área táctil de al menos 48 × 48 dp.
- **RNF-003 (Mantenibilidad):** cada componente nuevo tiene vista previa en tema claro y oscuro.

## 6. Casos límite

- Preferencia de tema desconocida o ausente: se trata como «sistema».
- Colores del sistema activados en Android < 12: paleta propia (RF-008).
- Fuente no cargable por un fallo del sistema: el texto se dibuja con la fuente por defecto del sistema, sin cierre de la app.
- Texto muy largo en un chip o en una fila de ajustes: se recorta con puntos suspensivos sin desbordar.
- Deslizador con rango vacío (mínimo igual a máximo): se muestra deshabilitado en la posición mínima.

## 7. Fuera de alcance

- Guardar la preferencia de tema y de colores del sistema: se entrega en la especificación 011 (preferencias v2).
- El interruptor de tema y de colores del sistema en Ajustes > General: se entrega en la especificación 016.
- El cálculo de la marca de agua que se pinta dentro de la tarjeta de vista previa: especificación 012 (vista previa fiel) y 015 (plantillas).
- Recolorear el icono y el gráfico de tienda (Q-17): especificación 018.
- Pruebas de interfaz en emulador (F-43, rechazada).

## 8. Aclaraciones

| ID | Pregunta | Decisión | Fecha |
|----|----------|----------|-------|
| A-01 | ¿Dónde vive el modo de tema para que lo compartan preferencias, app y sistema de diseño? | En el modelo de dominio puro como `ThemeMode` (SISTEMA, CLARO, OSCURO); el sistema de diseño lo recibe por parámetro. | 2026-10-25 |
| A-02 | ¿Se subconjunta IBM Plex Mono para ahorrar tamaño? | No: su licencia OFL reserva el nombre «Plex» y un subconjunto sería versión modificada. Se empaqueta completa (≈170 KB por peso); Archivo (sin nombre reservado) sí se subconjunta a latín. Total ≈ 700 KB (RNF-001). | 2026-10-25 |
| A-03 | ¿Qué fuente usa la marca de agua estampada en la foto? | No cambia en esta especificación; la fidelidad visor-foto se resuelve en 012. | 2026-10-25 |
| A-04 | ¿La cámara oscura se fuerza por pantalla o globalmente? | Por pantalla, con un envoltorio que impone el esquema oscuro conservando la preferencia de colores del sistema. | 2026-10-25 |

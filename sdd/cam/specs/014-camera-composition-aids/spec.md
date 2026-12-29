# Especificación 014: Ayudas de composición y disparo

> **Estado:** Aprobado
> **Creada:** 2026-10-25 · **Carpeta:** `specs/014-camera-composition-aids/`
> **Aprobación:** por delegación expresa del propietario del producto (sesión del 2026-10-25). Origen: `docs/plan-2.0/README.md` §2 (hallazgo 6), funcionalidades F-08, F-09, F-11, F-12 y F-14 (modificada por Q-16: solo selfie espejada).

## 1. Contexto y objetivo

La cámara no ofrece cuadrículas de composición, nivel de horizonte, temporizador ni disparo con los botones de volumen, y la selfie se guarda sin espejar aunque el visor la muestra espejada. En obra civil, fachadas y evidencia fotográfica, un horizonte torcido o una foto movida restan valor al registro.

Cuando esta funcionalidad esté hecha, el usuario podrá activar una guía de composición, un nivel que se pone verde al nivelar el teléfono, un temporizador de 3 o 10 segundos, disparar con el volumen (con háptica y sonido configurables, respetando el sonido obligatorio del sistema) y guardar la selfie espejada si lo prefiere.

## 2. Actores

- **Técnico de campo:** fotografía fachadas, estructuras y equipos; necesita encuadres rectos y estables.
- **Usuario con guantes o una sola mano:** dispara con los botones físicos.
- **Usuario de selfies de equipo:** usa temporizador y cámara frontal.

## 3. Historias de usuario

- **HU-01 (P1):** Como técnico de campo, quiero una cuadrícula de composición sobre el visor, para encuadrar con criterio.
- **HU-02 (P2):** Como técnico de campo, quiero un nivel de horizonte, para que las fachadas y estructuras salgan rectas.
- **HU-03 (P2):** Como usuario, quiero un temporizador de 3 o 10 segundos, para fotos de grupo o sin trepidación.
- **HU-04 (P2):** Como usuario con guantes, quiero disparar con los botones de volumen y sentir la confirmación, para no mirar la pantalla.
- **HU-05 (P3):** Como usuario de selfies, quiero guardar la foto frontal espejada, para que coincida con lo que vi.

## 4. Requisitos funcionales

### RF-001: Selección de cuadrícula

- **Historia:** HU-01
- **Patrón EARS:** Evento
- **Requisito:** CUANDO el usuario pulsa el botón de cuadrícula, el sistema DEBE pasar a la siguiente guía (ninguna, tercios, proporción áurea, diagonales, cruz central) y recordarla entre sesiones.

```gherkin
Escenario: RF-001 — de ninguna a tercios
  Dado que la cuadrícula es «ninguna»
  Cuando el usuario pulsa el botón de cuadrícula
  Entonces se dibuja la cuadrícula de tercios
  Y al reabrir la app sigue la cuadrícula de tercios
```

### RF-002: Cuadrícula sobre el encuadre

- **Historia:** HU-01
- **Patrón EARS:** Estado
- **Requisito:** MIENTRAS haya una guía activa, el sistema DEBE dibujarla solo dentro del área del encuadre que se guardará.

```gherkin
Escenario: RF-002 — tercios en 1:1
  Dado que la relación es 1:1 y la guía es «tercios»
  Cuando se muestra el visor
  Entonces las líneas dividen el cuadrado en 3 × 3 partes iguales y no entran en las bandas negras
```

### RF-003: Nivel de horizonte

- **Historia:** HU-02
- **Patrón EARS:** Estado
- **Requisito:** MIENTRAS el nivel esté activado, el sistema DEBE mostrar una línea de horizonte con los grados de inclinación respecto al vertical u horizontal más cercano, y DEBE pintarla de verde cuando la inclinación sea de 1° o menos.

```gherkin
Escenario: RF-003 — teléfono nivelado
  Dado que el nivel está activado
  Cuando el teléfono está inclinado 0.5°
  Entonces la línea es verde y muestra «0.5°»
```

### RF-004: Sensor de inclinación no disponible

- **Historia:** HU-02
- **Patrón EARS:** No deseado
- **Requisito:** SI el dispositivo no tiene sensor para medir la inclinación, ENTONCES el sistema DEBE ocultar el nivel e informar una vez de que no está disponible.

```gherkin
Escenario: RF-004 — sin acelerómetro
  Dado un dispositivo sin sensor de gravedad ni acelerómetro
  Cuando el usuario activa el nivel
  Entonces el nivel no se dibuja
  Y aparece el mensaje «Nivel no disponible en este dispositivo»
```

### RF-005: Sensor solo con la cámara visible

- **Historia:** HU-02
- **Patrón EARS:** Estado
- **Requisito:** MIENTRAS la cámara no esté visible o el nivel esté desactivado, el sistema DEBE mantener desregistrado el sensor de inclinación.

```gherkin
Escenario: RF-005 — app en segundo plano
  Dado que el nivel está activado
  Cuando el usuario envía la app a segundo plano
  Entonces el sensor de inclinación deja de escucharse
```

### RF-006: Temporizador

- **Historia:** HU-03
- **Patrón EARS:** Evento
- **Requisito:** CUANDO el usuario dispara con el temporizador en 3 o 10 segundos, el sistema DEBE mostrar una cuenta regresiva en el visor y capturar al llegar a cero.

```gherkin
Escenario: RF-006 — temporizador de 3 s
  Dado que el temporizador está en 3 s
  Cuando el usuario pulsa el disparador
  Entonces el visor muestra 3, 2 y 1 a intervalos de un segundo
  Y la foto se captura al terminar la cuenta
```

### RF-007: Cancelar la cuenta regresiva

- **Historia:** HU-03
- **Patrón EARS:** Evento
- **Requisito:** CUANDO el usuario pulsa el disparador durante la cuenta regresiva, el sistema DEBE cancelarla sin capturar.

```gherkin
Escenario: RF-007 — cancelación
  Dado que la cuenta regresiva de 10 s va por 6
  Cuando el usuario pulsa el disparador
  Entonces la cuenta desaparece
  Y no se captura ninguna foto
```

### RF-008: Disparo con volumen

- **Historia:** HU-04
- **Patrón EARS:** Compuesto
- **Requisito:** MIENTRAS la cámara esté visible y el disparo con volumen esté activado, CUANDO el usuario pulsa subir o bajar volumen, el sistema DEBE disparar como si pulsara el disparador (respetando el temporizador).

```gherkin
Escenario: RF-008 — disparo con guantes
  Dado que la cámara está visible y el disparo con volumen activado
  Cuando el usuario pulsa «bajar volumen»
  Entonces se captura una foto
  Y el volumen del teléfono no cambia
```

### RF-009: Volumen normal fuera de la cámara

- **Historia:** HU-04
- **Patrón EARS:** Estado
- **Requisito:** MIENTRAS la cámara no esté visible o el disparo con volumen esté desactivado, el sistema DEBE dejar que los botones de volumen cambien el volumen del teléfono.

```gherkin
Escenario: RF-009 — en Ajustes
  Dado que el usuario está en Ajustes
  Cuando pulsa «subir volumen»
  Entonces cambia el volumen del teléfono
  Y no se captura ninguna foto
```

### RF-010: Háptica de confirmación

- **Historia:** HU-04
- **Patrón EARS:** Opcional
- **Requisito:** DONDE la háptica esté activada, el sistema DEBE vibrar brevemente al iniciar cada captura.

```gherkin
Escenario: RF-010 — vibración al disparar
  Dado que la háptica está activada
  Cuando se inicia una captura
  Entonces el teléfono vibra brevemente
```

### RF-011: Sonido de obturador

- **Historia:** HU-04
- **Patrón EARS:** Opcional
- **Requisito:** DONDE el sonido de obturador esté activado, el sistema DEBE reproducir el sonido del obturador del sistema al capturar.

```gherkin
Escenario: RF-011 — sonido activado
  Dado que el sonido de obturador está activado
  Cuando se captura una foto
  Entonces suena el obturador del sistema
```

### RF-012: Sonido obligatorio

- **Historia:** HU-04
- **Patrón EARS:** No deseado
- **Requisito:** SI el sistema indica que el sonido de obturador es obligatorio en la región, ENTONCES el sistema DEBE reproducirlo aunque el usuario lo haya desactivado.

```gherkin
Escenario: RF-012 — país con sonido obligatorio
  Dado un teléfono configurado en un país donde el sonido de obturador es obligatorio
  Y el sonido está desactivado en la app
  Cuando se captura una foto
  Entonces suena el obturador del sistema
```

### RF-013: Selfie espejada

- **Historia:** HU-05
- **Patrón EARS:** Opcional
- **Requisito:** DONDE la selfie espejada esté activada, el sistema DEBE guardar las fotos de la cámara frontal espejadas horizontalmente, como se ven en el visor, con la marca de agua legible.

```gherkin
Escenario: RF-013 — selfie con texto en la camiseta
  Dado que la selfie espejada está activada y la cámara es la frontal
  Cuando el usuario captura
  Entonces la foto guardada está espejada como en el visor
  Y la marca de agua se lee de izquierda a derecha
```

### RF-014: Analítica de ayudas

- **Historia:** HU-01
- **Patrón EARS:** Evento
- **Requisito:** CUANDO el usuario cambia la cuadrícula, activa o desactiva el nivel o captura con temporizador, el sistema DEBE registrar respectivamente «grid_mode_changed», «level_toggled» y «timer_used».

```gherkin
Escenario: RF-014 — temporizador registrado
  Dado que el temporizador está en 10 s
  Cuando se captura al final de la cuenta
  Entonces se registra «timer_used» con «seconds» = «10»
```

## 5. Requisitos no funcionales

- **RNF-001 (Batería):** el sensor de inclinación se registra con frecuencia de interfaz (`SENSOR_DELAY_UI`) y solo mientras se cumple RF-005.
- **RNF-002 (Rendimiento):** las guías se dibujan sin análisis de fotogramas y solo se recalculan al cambiar de tamaño o de guía.
- **RNF-003 (Accesibilidad):** los botones de cuadrícula, nivel y temporizador tienen descripción y área táctil de 48 dp.

## 6. Casos límite

- Teléfono plano (mirando al suelo o al cielo): el nivel se muestra atenuado sin marcar «nivelado».
- Mantener pulsado el botón de volumen: una sola captura (se ignoran repeticiones).
- Volumen pulsado durante una captura en curso: se ignora.
- Temporizador con la app enviada a segundo plano: la cuenta se cancela.
- Cambio de lente durante la cuenta regresiva: la cuenta se cancela.
- Selfie espejada con la cámara trasera: no se espeja.

## 7. Fuera de alcance

- HDR y modo noche por extensiones de CameraX (Q-16): evaluación posterior a 2.0.
- Configurar estas opciones desde Ajustes > Cámara: especificación 016 (aquí se usan y se cambian desde el visor las que tienen botón: cuadrícula, nivel y temporizador).
- Disparo por gesto, por voz o con mando Bluetooth.
- Ráfaga e intervalómetro.

## 8. Aclaraciones

| ID | Pregunta | Decisión | Fecha |
|----|----------|----------|-------|
| A-01 | ¿Qué es «cuadrado con diagonales»? | Las dos diagonales del encuadre (guía «diagonales»). | 2026-10-25 |
| A-02 | ¿Cómo llega la pulsación de volumen a la cámara sin acoplar la Activity a la feature? | Un despachador en memoria (Koin `single`) que la cámara activa mientras está visible y que `MainActivity` consulta en `onKeyDown`. | 2026-10-25 |
| A-03 | ¿Dónde se espeja? | En el motor, tras rotar y antes de estampar, para que la marca no quede invertida. | 2026-10-25 |
| A-04 | ¿Tolerancia de «nivelado»? | 1° respecto al vertical u horizontal más cercano. | 2026-10-25 |
| A-05 | ¿Cuándo vibra? | Al iniciar la captura (pulsación aceptada), no al terminar el guardado. | 2026-10-25 |

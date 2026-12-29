# Especificación 013: Enfoque táctil, exposición y dial de zoom

> **Estado:** Aprobado
> **Creada:** 2026-10-25 · **Carpeta:** `specs/013-camera-focus-exposure-zoom/`
> **Aprobación:** por delegación expresa del propietario del producto (sesión del 2026-10-25). Origen: `docs/plan-2.0/README.md` §2 (hallazgos 5 y 6), funcionalidades F-06, F-07 y F-10.

## 1. Contexto y objetivo

La cámara 1.0.2 no permite tocar para enfocar ni ajustar el brillo, y el zoom tiene un límite fijo de 8x con solo dos accesos (1x y 2x): miente en teléfonos de 3x y limita a los de 30x, y no ofrece el gran angular (0.5x) aunque el teléfono lo tenga. En inspecciones (grietas, etiquetas, instrumentos) el enfoque automático «respira» y las fotos en interiores o a contraluz salen oscuras.

Cuando esta funcionalidad esté hecha, el usuario tocará el visor para enfocar y medir la exposición en ese punto (y mantendrá pulsado para bloquear enfoque y exposición), subirá o bajará el brillo con un deslizador vertical que muestra EV, y hará zoom con un dial que recorre el rango real del dispositivo con accesos directos calculados (0.5x si existe, 1x, 2x, 5x, 10x).

## 2. Actores

- **Técnico de campo:** fotografía detalles pequeños y necesita control del enfoque y del brillo.
- **Usuario general:** quiere un zoom cómodo y fiel a su teléfono.

## 3. Historias de usuario

- **HU-01 (P1):** Como técnico de campo, quiero tocar un punto del visor para enfocarlo, para que el detalle importante salga nítido.
- **HU-02 (P1):** Como técnico de campo, quiero bloquear el enfoque y la exposición manteniendo pulsado, para que la cámara no cambie mientras encuadro.
- **HU-03 (P1):** Como usuario, quiero subir o bajar el brillo de la foto, para corregir interiores oscuros y contraluces sin flash.
- **HU-04 (P1):** Como usuario, quiero un zoom que use el rango real de mi teléfono, incluido el gran angular, para encuadrar mejor.

## 4. Requisitos funcionales

### RF-001: Toque para enfocar

- **Historia:** HU-01
- **Patrón EARS:** Evento
- **Requisito:** CUANDO el usuario toca un punto del visor, el sistema DEBE enfocar y medir la exposición en ese punto y mostrar un anillo de enfoque en él.

```gherkin
Escenario: RF-001 — tocar una etiqueta
  Dado que la cámara está activa
  Cuando el usuario toca el punto situado al 30 % del ancho y 60 % del alto del visor
  Entonces la cámara enfoca y mide en ese punto
  Y aparece el anillo de enfoque en ese punto
```

### RF-002: Fin automático del enfoque puntual

- **Historia:** HU-01
- **Patrón EARS:** Evento
- **Requisito:** CUANDO pasan 5 segundos desde un toque de enfoque sin bloqueo, el sistema DEBE volver al enfoque automático continuo y ocultar el anillo.

```gherkin
Escenario: RF-002 — vuelta al autoenfoque
  Dado que el usuario tocó para enfocar sin mantener pulsado
  Cuando pasan 5 segundos
  Entonces la cámara vuelve al enfoque continuo
  Y el anillo desaparece
```

### RF-003: Bloqueo AE/AF

- **Historia:** HU-02
- **Patrón EARS:** Evento
- **Requisito:** CUANDO el usuario mantiene pulsado un punto del visor, el sistema DEBE fijar el enfoque y la exposición en ese punto hasta que el usuario toque de nuevo y DEBE indicar que están bloqueados.

```gherkin
Escenario: RF-003 — bloquear para fotografiar un instrumento
  Dado que la cámara está activa
  Cuando el usuario mantiene pulsado sobre un manómetro
  Entonces el enfoque y la exposición quedan fijos
  Y aparece la indicación «AE/AF bloqueado»
  Y al tocar otro punto el bloqueo se libera
```

### RF-004: Enfoque no soportado

- **Historia:** HU-01
- **Patrón EARS:** No deseado
- **Requisito:** SI el dispositivo no puede enfocar o medir en el punto tocado, ENTONCES el sistema DEBE ocultar el anillo sin mostrar un error, registrar el fallo y seguir con el enfoque automático.

```gherkin
Escenario: RF-004 — dispositivo sin medición puntual
  Dado un dispositivo que no admite medición por punto
  Cuando el usuario toca el visor
  Entonces el anillo desaparece sin mensaje de error
  Y el fallo queda registrado en el reporte de errores
```

### RF-005: Compensación de exposición

- **Historia:** HU-03
- **Patrón EARS:** Evento
- **Requisito:** CUANDO el usuario mueve el deslizador de brillo, el sistema DEBE aplicar la compensación de exposición correspondiente dentro del rango del dispositivo y mostrar su valor en EV.

```gherkin
Escenario: RF-005 — subir un paso en un dispositivo de 1/6 EV
  Dado un dispositivo con rango de −12 a +12 pasos de 1/6 EV
  Cuando el usuario sube el brillo 4 pasos
  Entonces la exposición aplicada es el índice 4
  Y el deslizador muestra «+0.7 EV»
```

### RF-006: Exposición reiniciada al cambiar de lente

- **Historia:** HU-03
- **Patrón EARS:** Evento
- **Requisito:** CUANDO el usuario cambia entre la cámara trasera y la frontal, el sistema DEBE reiniciar la compensación de exposición a 0 EV.

```gherkin
Escenario: RF-006 — cambio a selfie
  Dado que la exposición está en +1.0 EV con la cámara trasera
  Cuando el usuario cambia a la cámara frontal
  Entonces la exposición es 0 EV
```

### RF-007: Exposición no soportada

- **Historia:** HU-03
- **Patrón EARS:** No deseado
- **Requisito:** SI el dispositivo no admite compensación de exposición, ENTONCES el sistema DEBE ocultar el deslizador de brillo.

```gherkin
Escenario: RF-007 — sin compensación
  Dado un dispositivo cuyo rango de exposición es 0..0
  Cuando el usuario toca para enfocar
  Entonces no aparece el deslizador de brillo
```

### RF-008: Rango real de zoom

- **Historia:** HU-04
- **Patrón EARS:** Universal
- **Requisito:** El sistema DEBE limitar el zoom (pellizco y dial) al rango mínimo y máximo que informa la cámara activa.

```gherkin
Escenario: RF-008 — teléfono de 0.6x a 10x
  Dado una cámara con zoom de 0.6x a 10x
  Cuando el usuario pellizca hasta superar 10x
  Entonces el zoom se queda en 10x
```

### RF-009: Accesos directos de zoom calculados

- **Historia:** HU-04
- **Patrón EARS:** Universal
- **Requisito:** El sistema DEBE ofrecer como accesos directos el zoom mínimo si es menor que 1x, 1x, los valores 2x, 5x y 10x que no superen el máximo de la cámara y, si el máximo está entre 6x y 10x (sin llegar a 10x), ese máximo redondeado hacia abajo (A-05).

```gherkin
Escenario esquema: RF-009 — accesos según el teléfono
  Dado una cámara con zoom de <minimo> a <maximo>
  Cuando se muestra el dial de zoom
  Entonces los accesos directos son <accesos>

  Ejemplos:
    | minimo | maximo | accesos                |
    | 0.5    | 30     | 0.5, 1, 2, 5, 10       |
    | 1      | 8      | 1, 2, 5, 8             |
    | 1      | 5      | 1, 2, 5                |
    | 0.6    | 3      | 0.6, 1, 2              |
    | 1      | 1      | 1                      |
```

### RF-010: Dial de zoom continuo

- **Historia:** HU-04
- **Patrón EARS:** Evento
- **Requisito:** CUANDO el usuario arrastra el dial o toca un acceso directo, el sistema DEBE aplicar ese zoom y mostrar el valor actual con una cifra decimal.

```gherkin
Escenario: RF-010 — acceso directo 2x
  Dado una cámara con zoom de 0.5x a 30x
  Cuando el usuario toca el acceso «2x»
  Entonces el zoom aplicado es 2.0x
  Y el dial muestra «2.0x»
```

### RF-011: Analítica de enfoque y exposición

- **Historia:** HU-01
- **Patrón EARS:** Evento
- **Requisito:** CUANDO el usuario toca para enfocar o cambia la exposición, el sistema DEBE registrar respectivamente «focus_tapped» (con si quedó bloqueado) y «exposure_changed» (con el valor en EV).

```gherkin
Escenario: RF-011 — bloqueo registrado
  Dado que la cámara está activa
  Cuando el usuario mantiene pulsado para bloquear
  Entonces se registra «focus_tapped» con «locked» = «true»
```

## 5. Requisitos no funcionales

- **RNF-001 (Rendimiento):** el anillo aparece en menos de 100 ms desde el toque, sin esperar al resultado del enfoque.
- **RNF-002 (Accesibilidad):** el deslizador de brillo y el dial tienen descripción para lectores de pantalla y área táctil de 48 dp.
- **RNF-003 (Rendimiento):** el estado de zoom y exposición se observa sin análisis de fotogramas.

## 6. Casos límite

- Toque fuera del área del encuadre (bandas negras): se ignora.
- Toques muy rápidos: el último toque cancela el anterior.
- Cámara aún no vinculada: el toque se ignora sin error.
- Exposición por encima o por debajo del rango: se acota.
- Cambio de lente: el zoom pasa al de la nueva cámara (1x) y la exposición a 0 EV.
- Rango de zoom degenerado (mínimo = máximo): solo el acceso 1x y el dial inmóvil.

## 7. Fuera de alcance

- Enfoque manual por distancia y balance de blancos manual.
- HDR y modo noche (Q-16, evaluación posterior a 2.0).
- Cambio explícito entre lentes físicas (ultra gran angular / teleobjetivo) fuera del zoom lógico de CameraX.
- Cuadrículas, nivel, temporizador y disparo con volumen: especificación 014.

## 8. Aclaraciones

| ID | Pregunta | Decisión | Fecha |
|----|----------|----------|-------|
| A-01 | ¿Coordenadas del toque en el dominio? | Normalizadas 0..1 respecto al área del encuadre; el adaptador las convierte con el `MeteringPointFactory` del visor. | 2026-10-25 |
| A-02 | ¿Cuándo se ve el deslizador de brillo? | Junto al anillo mientras está visible y siempre que haya bloqueo; con el bloqueo, el valor se conserva. | 2026-10-25 |
| A-03 | ¿Qué valor muestra el acceso mínimo? | El mínimo real con un decimal («0.5x», «0.6x»). | 2026-10-25 |
| A-04 | ¿Duración visible del anillo sin bloqueo? | 5 segundos, igual que la auto-cancelación de la medición. | 2026-10-25 |
| A-05 | ¿Qué acceso largo ofrece un teléfono que no llega a 10x? | Su máximo (p. ej. «8x» en el moto g84, cuyas cámaras públicas van de 1x a 8x). El 0.6x depende de que el fabricante exponga el gran angular a otras apps: el S24 Ultra lo hace y el moto g84 no. Pedido del propietario el 2026-10-26. | 2026-10-26 |

# Especificación 011: Consola del avatar

> **Estado:** Borrador
> **Creada:** 2026-10-18 · **Carpeta:** `specs/011-consola-del-avatar/`

## 1. Contexto y objetivo

Depurar la comunicación con el motor hoy exige leer logcat. Esta funcionalidad añade, solo en la variante `dev`, una consola accesible con una pulsación larga sobre la insignia de entorno: muestra el estado del motor en vivo, el registro de eventos recibidos, permite enviar cualquier orden cruda del contrato de la API v2 (incluidas las que ninguna pantalla usa, como `SetReceiverClass` o `GetStatus`), ver las banderas remotas vigentes y forzarlas en local, forzar un fallo para probar los informes y copiar el registro. En `qa` y `prod` el código de la consola no existe en el paquete.

## 2. Actores

- **Desarrollador/a:** depura el puente con el motor y la configuración remota.
- **Motor del avatar:** recibe órdenes crudas y emite eventos.

## 3. Historias de usuario

- **HU-01 (P1):** Como desarrollador/a, quiero ver el estado del motor en vivo, para saber qué cree la app que está pasando.
- **HU-02 (P1):** Como desarrollador/a, quiero ver el registro de eventos que llegan del motor, para diagnosticar una secuencia.
- **HU-03 (P1):** Como desarrollador/a, quiero enviar cualquier orden cruda con su argumento, para probar el motor sin pasar por una pantalla.
- **HU-04 (P2):** Como desarrollador/a, quiero ver las banderas remotas vigentes y forzarlas en local, para probar una funcionalidad apagada.
- **HU-05 (P2):** Como desarrollador/a, quiero forzar un fallo y ver la información de la app y de Firebase, para validar los informes.
- **HU-06 (P3):** Como desarrollador/a, quiero copiar o compartir el registro, para adjuntarlo a un reporte.

## 4. Requisitos funcionales

### RF-001: Solo en la variante de desarrollo

- **Historia:** HU-01
- **Patrón EARS:** Opcional
- **Requisito:** DONDE la app es la variante `dev`, el sistema DEBE abrir la consola con una pulsación larga sobre la insignia de entorno; en `qa` y `prod` el código de la consola no DEBE formar parte del paquete.

```gherkin
Escenario: RF-001 — abrir la consola en dev
  Dado la variante dev con la insignia visible
  Cuando el desarrollador mantiene pulsada la insignia
  Entonces se abre la consola del avatar
```

### RF-002: Estado en vivo

- **Historia:** HU-01
- **Patrón EARS:** Universal
- **Requisito:** El sistema DEBE mostrar, actualizado al instante, si el motor está listo, el estado de reproducción con el texto y el tramo en curso, el avatar, la velocidad, el encuadre, el fondo, la versión del catálogo y el número de textos en cola, más el motor (real o simulado).

```gherkin
Escenario: RF-002 — ver una reproducción
  Dado que el motor reproduce «Hola» con el tramo 0 a 4
  Cuando el desarrollador mira el panel de estado
  Entonces lee «reproduciendo», el texto «Hola», el tramo 0-4 «hola» y la velocidad actual
```

### RF-003: Registro de eventos

- **Historia:** HU-02
- **Patrón EARS:** Evento
- **Requisito:** CUANDO llega un evento del motor, el sistema DEBE añadirlo al registro con hora, tipo y contenido legible (recortado a 2 KB), conservar los últimos 500, permitir filtrar por tipo y vaciarlo.

```gherkin
Escenario: RF-003 — filtrar por span
  Dado un registro con eventos analysis, started, span y completed
  Cuando el desarrollador filtra por «span»
  Entonces ve solo los eventos span con su hora y su contenido
```

### RF-004: Orden cruda

- **Historia:** HU-03
- **Patrón EARS:** Evento
- **Requisito:** CUANDO el desarrollador elige una orden de la lista completa del contrato (Play, PlayAppend, PlaySpan, Pause, Resume, Stop, Replay, Analyze, SetSpeed, SetAvatar, GetAvatars, GetCatalogVersion, GetCatalog, SetFraming, SetBackground, SetIdleMotion, SetFrameRates, SetBrightness, SetReceiverClass, GetStatus), escribe el argumento y pulsa «Enviar», el sistema DEBE enviarla al motor tal cual y anotarla en el registro.

```gherkin
Escenario: RF-004 — enviar GetStatus
  Dado la consola abierta con el motor listo
  Cuando el desarrollador elige «GetStatus» y pulsa «Enviar»
  Entonces el registro muestra la orden enviada y, a continuación, el evento status recibido
```

### RF-005: Banderas remotas y forzado local

- **Historia:** HU-04
- **Patrón EARS:** Evento
- **Requisito:** El sistema DEBE listar cada clave de configuración remota con su valor vigente y su origen (remoto, por defecto o forzado) y, CUANDO el desarrollador fuerza un valor, DEBE aplicarlo en el siguiente arranque por encima del remoto hasta que lo quite.

```gherkin
Escenario: RF-005 — forzar la práctica
  Dado que feature_practice vale falso por defecto
  Cuando el desarrollador la fuerza a verdadero y reinicia la app
  Entonces la sección Práctica aparece y la consola muestra «forzado» como origen
```

### RF-006: Forzar un fallo

- **Historia:** HU-05
- **Patrón EARS:** Evento
- **Requisito:** CUANDO el desarrollador pulsa «Forzar fallo» y confirma, el sistema DEBE provocar un fallo no controlado para que el informe llegue en el siguiente arranque.

```gherkin
Escenario: RF-006 — probar Crashlytics
  Dado la consola abierta
  Cuando el desarrollador pulsa «Forzar fallo» y confirma
  Entonces la app se cierra y, al reabrirla, el informe aparece en la consola de fallos con entorno dev
```

### RF-007: Información de la app

- **Historia:** HU-05
- **Patrón EARS:** Universal
- **Requisito:** El sistema DEBE mostrar la versión y el código de versión, el entorno, el motor, si Firebase está configurado, el estado del consentimiento de analítica, el intervalo de configuración remota y la hora de la última obtención.

```gherkin
Escenario: RF-007 — ver la ficha
  Dado la variante dev sin google-services.json
  Cuando el desarrollador abre la pestaña «App»
  Entonces lee «Firebase: no configurado» y «Analítica: sin decidir»
```

### RF-008: Copiar o compartir el registro

- **Historia:** HU-06
- **Patrón EARS:** Evento
- **Requisito:** CUANDO el desarrollador pulsa «Copiar» o «Compartir», el sistema DEBE entregar el registro filtrado como texto plano al portapapeles o al selector del sistema.

```gherkin
Escenario: RF-008 — compartir
  Dado un registro con 40 eventos filtrados por «error»
  Cuando el desarrollador pulsa «Compartir»
  Entonces el selector del sistema recibe un texto con esos 40 eventos
```

### RF-009: Acciones de mantenimiento

- **Historia:** HU-05
- **Patrón EARS:** Evento
- **Requisito:** CUANDO el desarrollador pulsa «Repetir introducción» o «Borrar datos locales» y confirma, el sistema DEBE restablecer la marca de introducción o borrar preferencias, historial y favoritos, respectivamente.

```gherkin
Escenario: RF-009 — repetir la introducción
  Dado que la introducción estaba completada
  Cuando el desarrollador pulsa «Repetir introducción» y reinicia la app
  Entonces la introducción vuelve a mostrarse
```

### RF-010: Orden rechazada por el motor

- **Historia:** HU-03
- **Patrón EARS:** No deseado
- **Requisito:** SI el motor responde con un error a una orden cruda, ENTONCES el sistema DEBE mostrar el código y el mensaje en el registro junto a la orden, sin cambiar el estado mostrado ni cerrar la consola.

```gherkin
Escenario: RF-010 — velocidad inválida desde la consola
  Dado la consola abierta con el motor listo a velocidad 1
  Cuando el desarrollador envía «SetSpeed» con el argumento «9»
  Entonces el registro muestra la orden y el error INVALID_VALUE con su mensaje
  Y el panel de estado sigue mostrando velocidad 1
```

## 5. Requisitos no funcionales

- **RNF-001 (Seguridad):** la consola y su puerto de órdenes crudas no existen en `qa` ni en `prod` (ausentes del paquete, no solo ocultos).
- **RNF-002 (Rendimiento):** el registro no retiene más de 500 eventos ni más de 1 MB de texto.
- **RNF-003 (Privacidad):** el registro puede contener texto del usuario de prueba; por eso la consola es solo de desarrollo y nunca envía nada a analítica.

## 6. Casos límite

- Evento de catálogo de 300 KB: se registra recortado a 2 KB con el tamaño original indicado.
- Orden con argumento inválido: el motor responde error y el registro lo muestra; la consola no valida.
- Forzado de una bandera que ya no existe en el código: se muestra como «sin uso» y se puede quitar.
- Consola abierta mientras el avatar signa: el estado se actualiza sin interrumpir.
- Motor simulado: todas las órdenes se aceptan según su tabla; `SetReceiverClass` se anota como sin efecto.

## 7. Fuera de alcance

- Consola en `qa` (la constitución la limita a `dev`).
- Envío remoto de registros o telemetría de depuración.
- Edición de la configuración remota en la consola de Firebase desde la app.
- Perfilado de rendimiento o de memoria.
- Inspección de la base de datos.

## 8. Aclaraciones

| ID | Pregunta | Decisión | Fecha |
|----|----------|----------|-------|
| A-01 | ¿Entrada a la consola? | Pulsación larga sobre la insignia de entorno, solo en `dev`. | 2026-10-18 |
| A-02 | ¿El forzado de banderas sobrevive a reinicios? | Sí, hasta que se quite; se guarda en preferencias de desarrollo que no existen en otras variantes. | 2026-10-18 |
| A-03 | ¿Cómo envía órdenes crudas sin romper el puerto tipado? | Con un puerto de depuración aparte, implementado por ambos adaptadores, que solo la variante `dev` registra. | 2026-10-18 |

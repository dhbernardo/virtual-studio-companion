# Especificación 001: Cimientos del proyecto

> **Estado:** Aprobado
> **Creada:** 2026-10-18 · **Carpeta:** `specs/001-cimientos-del-proyecto/`

<!-- Qué y por qué. Nada de cómo: sin nombres de clases, tablas, librerías ni endpoints. -->

## 1. Contexto y objetivo

Hoy el repositorio solo tiene la constitución y las guías. El avatar de señas existe como módulo exportado desde Unity (Rimaq, API v2) y una app de prueba suelta que demuestra que la integración funciona. Esta funcionalidad levanta la app Maki Simi sobre la que se construirán el traductor, el catálogo y el resto de la hoja de ruta: la app se instala en tres entornos que conviven en el mismo teléfono, arranca con el tema de la marca en claro y oscuro, muestra al avatar (el real, o uno simulado para trabajar sin Unity), informa de fallos, mide el uso solo con consentimiento y lee su configuración remota con valores por defecto para funcionar sin red.

Cuando esté hecha, una persona del equipo podrá clonar el repositorio, compilar la variante simulada sin instalar Unity, ver la pantalla principal con el avatar de sustitución y las secciones de la app, y una funcionalidad nueva solo tendrá que añadir su dominio, sus pantallas y su adaptador. Las comprobaciones de la constitución (módulos, seguridad, tokens de diseño, claves remotas, formato de commits) existen y fallan ante una violación.

## 2. Actores

- **Usuario:** persona que abre Maki Simi en su teléfono para traducir o consultar señas. En esta funcionalidad solo ve la pantalla principal con el avatar y la navegación.
- **Desarrollador/a:** miembro del equipo (persona o agente) que compila, ejecuta las pruebas, trae el módulo Unity y añade funcionalidades.
- **QA:** prueba las variantes dev y qa en dispositivos reales; necesita distinguirlas y saber qué versión y qué motor tiene delante.
- **Responsable del producto:** opera la consola de Firebase: lee informes de fallos y métricas, y cambia banderas y límites remotos.
- **Motor del avatar:** sistema externo. El módulo Unity que recibe órdenes y emite eventos (`ready`, `analysis`, `started`, `span`, `completed`, `error`…), o su sustituto simulado.

## 3. Historias de usuario

<!-- Prioridad: P1 imprescindible, P2 importante, P3 deseable. Se implementa en ese orden. -->

- **HU-01 (P1):** Como usuario, quiero abrir Maki Simi y ver al avatar en reposo listo para recibir texto, para saber que la app funciona antes de usar el traductor.
- **HU-02 (P1):** Como usuario, quiero que la app siga el modo claro u oscuro de mi teléfono con los colores de Maki Simi, para leer cómodo a cualquier hora.
- **HU-03 (P1):** Como desarrollador/a, quiero compilar y ejecutar la app con un motor simulado, para trabajar en la interfaz y las pruebas sin exportar desde Unity ni cargar cientos de MB.
- **HU-04 (P1):** Como QA, quiero instalar las variantes dev, qa y prod en el mismo teléfono y distinguirlas a simple vista, para probar sin pisar la de producción.
- **HU-05 (P1):** Como desarrollador/a, quiero que la arquitectura quede montada y vigilada por comprobaciones automáticas, para que cada funcionalidad nueva solo añada su dominio, sus pantallas y su adaptador sin romper las reglas.
- **HU-06 (P2):** Como desarrollador/a, quiero traer el módulo exportado por Unity con un solo comando y que la variante con el motor real arranque con el avatar, para integrar cada exportación sin pasos manuales.
- **HU-07 (P2):** Como responsable del producto, quiero recibir los informes de fallos de cada entorno con su versión, para priorizar correcciones.
- **HU-08 (P2):** Como responsable del producto, quiero medir el uso de la app solo cuando el usuario lo consiente y sin datos personales, para mejorar el producto respetando la privacidad.
- **HU-09 (P2):** Como responsable del producto, quiero activar o desactivar funcionalidades, cambiar límites y exigir una versión mínima desde la consola, para reaccionar sin publicar una versión nueva.

## 4. Requisitos funcionales

<!-- Cada requisito: una frase EARS con «el sistema DEBE» y al menos un escenario Gherkin que lo demuestre. -->

### RF-001: Arranque con el avatar listo

- **Historia:** HU-01
- **Patrón EARS:** Evento
- **Requisito:** CUANDO el usuario abre la app, el sistema DEBE mostrar la pantalla principal con la superficie del avatar en su parte superior y, al recibir el aviso de listo del motor, el avatar en reposo dibujado sobre el fondo de la app, sin fondo propio del motor.

```gherkin
Escenario: RF-001 — primer arranque con el motor listo
  Dado que la app está instalada y el motor del avatar tarda 3 s en avisar que está listo
  Cuando el usuario abre la app
  Entonces ve la pantalla principal con la superficie del avatar en la parte superior
  Y a los 3 s ve al avatar en reposo sobre el fondo de la app
```

### RF-002: Indicador mientras el motor carga

- **Historia:** HU-01
- **Patrón EARS:** Estado
- **Requisito:** MIENTRAS el motor del avatar no haya avisado que está listo, el sistema DEBE mostrar un indicador de carga sobre la superficie del avatar.

```gherkin
Escenario: RF-002 — el indicador desaparece al llegar el aviso de listo
  Dado que la app acaba de abrirse y el motor aún no ha avisado que está listo
  Cuando pasan 2 s sin aviso
  Entonces la superficie del avatar muestra un indicador de carga
  Y cuando llega el aviso de listo el indicador desaparece y se ve al avatar
```

### RF-003: Motor sin respuesta o con error al arrancar

- **Historia:** HU-01
- **Patrón EARS:** No deseado
- **Requisito:** SI el motor no avisa que está listo en 15 s desde que se mostró la pantalla principal, o avisa de un error al arrancar, ENTONCES el sistema DEBE mostrar en la superficie del avatar un estado de error con la acción «Reintentar», que vuelve a pedir su estado al motor.

```gherkin
Escenario: RF-003 — 15 s sin aviso de listo
  Dado que la app se abrió hace 15 s y el motor no ha avisado que está listo
  Cuando se cumple el plazo
  Entonces la superficie del avatar muestra un estado de error con la acción «Reintentar»

Escenario: RF-003 — reintentar recupera al avatar
  Dado que la superficie del avatar muestra el estado de error
  Cuando el usuario toca «Reintentar» y el motor responde que está listo
  Entonces el estado de error desaparece y se ve al avatar en reposo
```

### RF-004: Pausa en segundo plano

- **Historia:** HU-01
- **Patrón EARS:** Evento
- **Requisito:** CUANDO la app pasa a segundo plano, el sistema DEBE detener el dibujado del avatar hasta que vuelva al primer plano, sin perder el estado del motor.

```gherkin
Escenario: RF-004 — volver del segundo plano
  Dado que la app está en primer plano con el avatar en reposo
  Cuando el usuario la envía a segundo plano durante 30 s y vuelve
  Entonces durante esos 30 s el avatar no se dibuja
  Y al volver se ve el mismo avatar en reposo sin volver a cargar el motor
```

### RF-005: Rotación sin recargar el motor

- **Historia:** HU-01
- **Patrón EARS:** Evento
- **Requisito:** CUANDO el dispositivo rota o cambia su configuración de pantalla, el sistema DEBE conservar la superficie del avatar y el estado del motor sin recargarlo.

```gherkin
Escenario: RF-005 — rotar durante la carga
  Dado que la app está abierta en vertical y el motor aún carga
  Cuando el usuario gira el teléfono a apaisado
  Entonces la superficie del avatar sigue en pantalla con su indicador de carga
  Y el motor avisa que está listo una sola vez
```

### RF-006: Tema de Maki Simi según el modo del dispositivo

- **Historia:** HU-02
- **Patrón EARS:** Universal
- **Requisito:** El sistema DEBE pintar toda la interfaz con el tema de Maki Simi (paleta turquesa y naranja, tipografía y formas propias) en su variante clara u oscura según el modo del dispositivo, y seguir el cambio de modo sin reiniciar.

```gherkin
Escenario: RF-006 — cambio a modo oscuro en caliente
  Dado que la app está abierta y el dispositivo está en modo claro
  Cuando el usuario activa el modo oscuro desde los ajustes rápidos y vuelve a la app
  Entonces en menos de 1 s toda la interfaz se muestra con la variante oscura del tema
  Y el avatar sigue en el mismo estado
```

### RF-007: Preferencia de tema guardada

- **Historia:** HU-02
- **Patrón EARS:** Opcional
- **Requisito:** DONDE existe una preferencia de tema guardada por el usuario (claro, oscuro o sistema), el sistema DEBE aplicarla por encima del modo del dispositivo.

```gherkin
Escenario: RF-007 — preferencia clara con el dispositivo en oscuro
  Dado que el usuario guardó la preferencia de tema «claro»
  Y el dispositivo está en modo oscuro
  Cuando abre la app
  Entonces la interfaz se muestra con la variante clara del tema
```

### RF-008: Motor simulado equivalente al real

- **Historia:** HU-03
- **Patrón EARS:** Opcional
- **Requisito:** DONDE la app se compiló con el motor simulado, el sistema DEBE avisar que está listo en menos de 1 s, mostrar un avatar de sustitución con la marca «Simulado» y responder a cada orden con los mismos eventos y en el mismo orden que el motor real (análisis, inicio, un tramo por palabra con seña o por letra deletreada, fin), con una duración de 0,5 s por seña a velocidad 1.

```gherkin
Escenario: RF-008 — reproducir una frase con el motor simulado
  Dado que la app se compiló con el motor simulado y está lista
  Y la palabra «hola» tiene seña y «david» no
  Cuando se ordena reproducir «hola david» a velocidad 1
  Entonces el motor emite análisis con «hola» como seña y «david» como deletreo de 5 letras
  Y emite inicio con 6 señas, un tramo por «hola» y uno por cada letra d, a, v, i, d, y fin
  Y la reproducción dura 3 s
```

### RF-009: Errores del motor simulado iguales a los del real

- **Historia:** HU-03
- **Patrón EARS:** No deseado
- **Requisito:** SI el motor simulado recibe una orden inválida (texto vacío, velocidad fuera de 0,5 a 2,0, encuadre desconocido o avatar inexistente), ENTONCES el sistema DEBE responder con el mismo código de error que el motor real (`EMPTY_TEXT`, `INVALID_VALUE`, `AVATAR_NOT_FOUND`) y conservar el estado anterior.

```gherkin
Escenario: RF-009 — velocidad fuera de rango
  Dado que el motor simulado está listo con velocidad 1
  Cuando se ordena velocidad 3,0
  Entonces responde con el error INVALID_VALUE
  Y la velocidad sigue siendo 1
```

### RF-010: Tres entornos que conviven

- **Historia:** HU-04
- **Patrón EARS:** Universal
- **Requisito:** El sistema DEBE instalarse como tres aplicaciones distintas, dev, qa y prod, con identificador, nombre («Maki Simi Dev», «Maki Simi QA», «Maki Simi») e ícono distinguibles, que convivan en el mismo dispositivo con datos separados.

```gherkin
Escenario: RF-010 — dev y prod en el mismo teléfono
  Dado que el teléfono tiene instaladas las variantes dev y prod
  Cuando el usuario abre el cajón de aplicaciones
  Entonces ve dos íconos distintos con los nombres «Maki Simi Dev» y «Maki Simi»
  Y borrar los datos de «Maki Simi Dev» no cambia nada en «Maki Simi»
```

### RF-011: Marca de entorno en dev y qa

- **Historia:** HU-04
- **Patrón EARS:** Opcional
- **Requisito:** DONDE la app es la variante dev o qa, el sistema DEBE mostrar de forma permanente y discreta el entorno, el motor (real o simulado) y la versión (nombre y código) dentro de la app.

```gherkin
Escenario esquema: RF-011 — marca según la variante
  Dado que la app instalada es la variante <variante> con el motor <motor> y la versión 1.0.0 (3)
  Cuando el usuario abre la app
  Entonces <resultado>

  Ejemplos:
    | variante | motor    | resultado                                                     |
    | dev      | simulado | ve la marca «dev · simulado · 1.0.0 (3)»                      |
    | qa       | real     | ve la marca «qa · real · 1.0.0 (3)»                           |
    | prod     | real     | no ve ninguna marca de entorno, motor ni versión              |
```

### RF-012: Compilación y pruebas en un clon limpio sin Unity

- **Historia:** HU-05
- **Patrón EARS:** Universal
- **Requisito:** El sistema DEBE permitir que, en un repositorio recién clonado sin el módulo Unity, los comandos de pruebas, de lint y de compilación de la variante simulada de desarrollo terminen sin errores.

```gherkin
Escenario: RF-012 — clon limpio
  Dado un clon del repositorio sin la carpeta del módulo Unity
  Cuando el desarrollador ejecuta las pruebas, el lint y la compilación de la variante simulada de desarrollo
  Entonces los tres comandos terminan con éxito
  Y el paquete resultante se instala y abre mostrando el avatar simulado
```

### RF-013: Las comprobaciones de la constitución fallan ante una violación

- **Historia:** HU-05
- **Patrón EARS:** No deseado
- **Requisito:** SI el código viola una regla comprobable de la constitución, ENTONCES la comprobación correspondiente DEBE terminar con error indicando el archivo y la regla incumplida.

```gherkin
Escenario esquema: RF-013 — una violación por regla
  Dado el proyecto en verde
  Cuando se introduce <violación> y se ejecuta la comprobación correspondiente
  Entonces la comprobación termina con error y nombra el archivo y la regla

  Ejemplos:
    | violación                                                                 |
    | una feature que depende de otra feature                                   |
    | un import del motor Unity fuera de su adaptador                           |
    | un color escrito a mano en una pantalla                                   |
    | una clave de configuración remota leída sin valor por defecto local       |
    | un mensaje de commit que no sigue el formato convencional                 |
    | una versión de librería escrita fuera del catálogo de versiones           |
```

### RF-014: Sincronizar el módulo exportado por Unity

- **Historia:** HU-06
- **Patrón EARS:** Evento
- **Requisito:** CUANDO el desarrollador ejecuta el comando de sincronización indicando la carpeta de una exportación de Unity, el sistema DEBE reemplazar entero el módulo local por el exportado, conservando solo la caché de compilación nativa.

```gherkin
Escenario: RF-014 — reemplazar una exportación anterior
  Dado que el repositorio tiene un módulo Unity de una exportación anterior con su caché de compilación nativa
  Y existe una exportación nueva en otra carpeta
  Cuando el desarrollador ejecuta el comando de sincronización con esa carpeta
  Entonces el módulo local queda idéntico al exportado salvo la carpeta de caché
  Y los archivos que solo existían en el módulo anterior desaparecen
```

### RF-015: Variante real sin el módulo

- **Historia:** HU-06
- **Patrón EARS:** No deseado
- **Requisito:** SI se compila una variante con el motor real sin la carpeta del módulo exportado, ENTONCES el sistema DEBE detener la compilación al configurar el proyecto con un mensaje que nombre el comando de sincronización.

```gherkin
Escenario: RF-015 — compilar con el motor real sin módulo
  Dado un clon del repositorio sin la carpeta del módulo Unity
  Cuando el desarrollador compila la variante con el motor real
  Entonces la compilación falla al configurar el proyecto
  Y el mensaje de error dice qué comando trae el módulo
```

### RF-016: Arranque con el motor real

- **Historia:** HU-06
- **Patrón EARS:** Opcional
- **Requisito:** DONDE la app se compiló con el motor real, el sistema DEBE mostrar al avatar predeterminado (Lucía) en reposo y con fondo transparente en menos de 8 s desde el arranque en un teléfono de gama media.

```gherkin
Escenario: RF-016 — avatar real en un teléfono de gama media
  Dado que la app se compiló con el motor real y está instalada en un Motorola con Android 15
  Cuando el usuario la abre
  Entonces en menos de 8 s ve a Lucía en reposo
  Y detrás del avatar se ve el fondo de la app, no un fondo gris
```

### RF-017: Informe de fallos no controlados

- **Historia:** HU-07
- **Patrón EARS:** Evento
- **Requisito:** CUANDO la app sufre un fallo no controlado, el sistema DEBE enviar el informe al servicio de fallos en el siguiente arranque, etiquetado con el entorno, el motor, la versión y el modelo del dispositivo, y sin texto del usuario ni identificadores personales.

```gherkin
Escenario: RF-017 — fallo forzado en dev
  Dado que la variante dev con motor simulado está abierta
  Cuando se provoca un fallo no controlado y el usuario vuelve a abrir la app
  Entonces el informe aparece en la consola del servicio de fallos con entorno «dev», motor «simulado», la versión y el modelo
  Y el informe no contiene ningún texto escrito por el usuario
```

### RF-018: Errores inesperados capturados

- **Historia:** HU-07
- **Patrón EARS:** Evento
- **Requisito:** CUANDO un componente captura un error inesperado que no es un fallo esperable de la operación, el sistema DEBE registrarlo como error no fatal con el nombre del componente y de la operación, sin datos personales ni texto del usuario.

```gherkin
Escenario: RF-018 — evento malformado del motor
  Dado que la app está abierta con el motor listo
  Cuando el motor envía un evento que no se puede interpretar
  Entonces la app sigue funcionando
  Y se registra un error no fatal con el componente del avatar y el tipo del evento, sin su contenido
```

### RF-019: Analítica desactivada sin consentimiento

- **Historia:** HU-08
- **Patrón EARS:** Estado
- **Requisito:** MIENTRAS el consentimiento de analítica no esté concedido (y en el primer arranque no lo está: la analítica es opt-in), el sistema DEBE mantener desactivada la recogida de analítica y no enviar ningún evento ni propiedad de usuario.

```gherkin
Escenario: RF-019 — primer arranque sin consentimiento
  Dado que la app se instala por primera vez y el usuario nunca ha respondido sobre la analítica
  Cuando abre la app y la usa durante 5 minutos
  Entonces no se envía ningún evento ni propiedad de usuario al servicio de analítica
  Y los informes de fallos siguen activos
```

### RF-020: Evento de apertura

- **Historia:** HU-08
- **Patrón EARS:** Evento
- **Requisito:** CUANDO la app arranca con la analítica activa, el sistema DEBE registrar un evento de apertura con el entorno, el motor y el tema efectivo como parámetros, sin identificadores personales.

```gherkin
Escenario: RF-020 — apertura con analítica activa
  Dado que el consentimiento de analítica está concedido
  Y la app es la variante qa con motor real y tema oscuro
  Cuando el usuario abre la app
  Entonces se registra un evento de apertura con entorno «qa», motor «real» y tema «oscuro»
  Y el evento no lleva nombre, correo, teléfono ni texto del usuario
```

### RF-021: Cambio de consentimiento sin reiniciar

- **Historia:** HU-08
- **Patrón EARS:** Evento
- **Requisito:** CUANDO el consentimiento de analítica cambia, el sistema DEBE aplicar el nuevo estado de inmediato: al concederlo registra desde el siguiente evento, y al retirarlo deja de registrar y borra los datos de analítica guardados en el dispositivo.

```gherkin
Escenario: RF-021 — retirar el consentimiento
  Dado que el consentimiento de analítica está concedido y la app abierta
  Cuando el usuario lo retira
  Entonces el siguiente evento de la app no se envía
  Y el identificador de analítica del dispositivo queda borrado
```

### RF-022: Valores por defecto locales de la configuración remota

- **Historia:** HU-09
- **Patrón EARS:** Universal
- **Requisito:** El sistema DEBE arrancar y funcionar sin red con un valor por defecto local para cada bandera y límite remoto que lee, como mínimo: versión mínima admitida (1), banderas de entrada por voz (activa), entrada por imagen (activa) y práctica (inactiva).

```gherkin
Escenario: RF-022 — primer arranque en modo avión
  Dado que la app se instala por primera vez y el teléfono está en modo avión
  Cuando el usuario la abre
  Entonces la app arranca y muestra la pantalla principal
  Y las banderas valen voz activa, imagen activa, práctica inactiva y versión mínima 1
```

### RF-023: Obtención remota según el entorno

- **Historia:** HU-09
- **Patrón EARS:** Evento
- **Requisito:** CUANDO la app arranca con red y ha pasado el intervalo mínimo del entorno desde la última obtención (dev: sin espera; qa: 5 minutos; prod: 12 horas), el sistema DEBE descargar la configuración remota y dejarla lista para aplicarse en el siguiente arranque.

```gherkin
Escenario: RF-023 — un cambio de bandera llega al siguiente arranque
  Dado que la variante prod obtuvo la configuración hace 13 horas con práctica inactiva
  Y en la consola la práctica se puso activa
  Cuando el usuario abre la app con red
  Entonces en ese arranque la práctica sigue inactiva
  Y en el siguiente arranque la práctica está activa
```

### RF-024: Fallo de la obtención remota

- **Historia:** HU-09
- **Patrón EARS:** No deseado
- **Requisito:** SI la obtención de la configuración remota falla (sin red, tiempo de espera agotado o error del servicio), ENTONCES el sistema DEBE continuar con los últimos valores aplicados o los por defecto, sin mostrar ningún aviso al usuario.

```gherkin
Escenario: RF-024 — servicio remoto caído
  Dado que la última configuración aplicada tiene práctica activa
  Y el servicio de configuración remota responde con error
  Cuando el usuario abre la app
  Entonces la práctica sigue activa
  Y el usuario no ve ningún mensaje de error
```

### RF-025: Actualización obligatoria

- **Historia:** HU-09
- **Patrón EARS:** No deseado
- **Requisito:** SI la versión mínima admitida de la configuración aplicada es mayor que el código de versión instalado, ENTONCES el sistema DEBE mostrar, antes de la pantalla principal, una pantalla que explique que hace falta actualizar, con un botón que abra la ficha de la app en la tienda, y que no permita continuar.

```gherkin
Escenario: RF-025 — versión instalada por debajo de la mínima
  Dado que la app instalada tiene el código de versión 3
  Y la configuración aplicada exige la versión mínima 4
  Cuando el usuario abre la app
  Entonces ve la pantalla de actualización obligatoria en lugar de la principal
  Y al tocar «Actualizar» se abre la ficha de Maki Simi en la tienda
```

### RF-026: Valor remoto inválido

- **Historia:** HU-09
- **Patrón EARS:** No deseado
- **Requisito:** SI un valor remoto no cumple su formato o su rango (versión mínima no numérica o negativa, bandera que no es verdadero ni falso), ENTONCES el sistema DEBE ignorarlo, usar el valor por defecto local y registrar un error no fatal con el nombre de la clave.

```gherkin
Escenario: RF-026 — versión mínima no numérica
  Dado que la configuración remota trae la versión mínima «cuatro»
  Cuando la app la aplica
  Entonces la versión mínima efectiva es 1
  Y se registra un error no fatal con la clave de la versión mínima
```

## 5. Requisitos no funcionales

- **RNF-001 (Rendimiento):** con el motor simulado, la pantalla principal es visible en menos de 2 s desde el toque en el ícono en un teléfono de gama media; con el motor real, la pantalla principal es visible en menos de 2 s y el avatar en menos de 8 s (RF-016).
- **RNF-002 (Privacidad):** ningún evento de analítica, informe de fallos ni error no fatal contiene texto del usuario, nombre, correo, teléfono ni imagen; la lista de eventos y parámetros permitidos está escrita y se revisa en la certificación.
- **RNF-003 (Compatibilidad):** la app funciona en Android 8.0 (API 26) a Android 17 (API 37) en dispositivos arm64; la variante simulada funciona además en el emulador x86_64.
- **RNF-004 (Accesibilidad):** la pantalla principal se lee completa con la fuente del sistema al 200 % sin texto cortado; un lector de pantalla anuncia las secciones de la navegación y el estado del avatar (cargando, listo, error).
- **RNF-005 (Tamaño):** el paquete de la variante simulada de desarrollo pesa menos de 25 MB; el paquete de tienda con el motor real para arm64 pesa menos de 70 MB descargados.
- **RNF-006 (Pruebas):** toda la lógica de arranque (consentimiento, tema, versión mínima, estado del motor, motor simulado) tiene pruebas que corren sin dispositivo, y la suite completa termina en menos de 3 minutos en un portátil de desarrollo.

## 6. Casos límite

- Sin red en el primer arranque: valores por defecto (RF-022), sin aviso (RF-024).
- Versión mínima igual al código instalado: no bloquea; solo bloquea si es estrictamente mayor (RF-025).
- Versión mínima que baja después de haber bloqueado: al siguiente arranque con la configuración nueva aplicada, la app vuelve a abrir con normalidad.
- Valor remoto inválido junto a otros válidos: se ignora solo el inválido (RF-026).
- Cambio de modo del sistema mientras el avatar se dibuja: la interfaz cambia de tema y el avatar no se interrumpe (RF-006).
- Orden enviada al motor (real o simulado) antes de que avise que está listo: se guarda y se envía al llegar el aviso, nunca se pierde ni produce el error «no listo».
- Proceso de la app terminado por el sistema en segundo plano y restaurado: la app vuelve a arrancar entera; el motor se carga de nuevo y se vuelve a pedir su estado.
- Rotación repetida durante la carga del motor: el aviso de listo llega una sola vez (RF-005).
- Dos variantes abiertas en el mismo teléfono (dev y prod): cada una tiene su motor, sus datos y su configuración remota; no comparten nada.
- Consentimiento retirado mientras hay eventos pendientes de envío: los pendientes se descartan junto con los datos de analítica (RF-021).
- Dispositivo sin tienda de aplicaciones (RF-025): el botón «Actualizar» abre la ficha en el navegador.
- Exportación de Unity sin la carpeta de módulo esperada: el comando de sincronización falla sin tocar el módulo local y dice qué carpeta esperaba.

## 7. Fuera de alcance

- Traducir texto, controles de reproducción, velocidad, sombreado de palabras y análisis previo: especificación 002 (traductor).
- Catálogo de señas, su búsqueda y la sincronización de la versión del catálogo con el motor, incluida la copia del `catalog.json` empaquetado: especificación 003.
- Pantallas de ajustes para cambiar tema, consentimiento de analítica, avatar, encuadre o batería: especificaciones 004 y 005. Aquí solo existe la lectura de la preferencia de tema y del consentimiento.
- Entrada por voz y por imagen, historial, favoritos, práctica, primer arranque y consola del avatar: especificaciones 006 a 011. Aquí solo existen sus banderas remotas con valor por defecto.
- Pipeline de integración continua en un servidor remoto: las comprobaciones existen como comandos locales y gancho de commit; el pipeline llega cuando el repositorio tenga remoto.
- Firma de release, clave de subida y publicación en la tienda.
- Localización a otros idiomas: la interfaz va en español.
- Migración de datos desde versiones anteriores: no las hay.
- Cambios en el proyecto Unity (exportador, API): se piden en el repositorio del motor Rimaq (Rimaq); aquí solo se consume el módulo exportado.

## 8. Aclaraciones

<!-- Preguntas resueltas durante la clarificación. Mientras quede una abierta, la especificación no se aprueba. -->

| ID | Pregunta | Decisión | Fecha |
|----|----------|----------|-------|
| A-01 | ¿Tema por defecto? | El del sistema; una preferencia guardada por el usuario (desde la especificación 005) manda sobre él. | 2026-10-18 |
| A-02 | ¿Identificadores y nombres de las variantes? | prod `com.makisimi.app` «Maki Simi»; dev `com.makisimi.app.dev` «Maki Simi Dev»; qa `com.makisimi.app.qa` «Maki Simi QA». El ícono de dev y qa lleva una cinta con el entorno. | 2026-10-18 |
| A-03 | ¿Intervalos de la configuración remota y cuándo se aplica? | dev sin espera, qa 5 minutos, prod 12 horas; lo descargado se aplica en el siguiente arranque para que las banderas no cambien a mitad de uso. | 2026-10-18 |
| A-04 | ¿Arquitecturas de CPU? | Motor real: arm64-v8a (x86_64 solo si la exportación lo incluye, para el emulador). Motor simulado: todas. | 2026-10-18 |
| A-05 | ¿Qué muestra el avatar simulado? | Una silueta ilustrada con la marca «Simulado» y, mientras reproduce, la glosa o la letra en curso como texto; respeta velocidad, encuadre y fondo como datos visibles. | 2026-10-18 |
| A-06 | ¿Orientación? | Vertical y apaisado; la superficie del avatar se conserva en la rotación (RF-005). | 2026-10-18 |
| A-07 | ¿Organización de Firebase? | Un solo proyecto con una app por entorno (decisión de la constitución del 2026-10-18). | 2026-10-18 |
| A-12 | Corrección del 2026-10-19, tras el cierre de 002 (la detectó David en el moto g84): mientras el escenario estaba en «cargando» con el motor real, el hueco de la superficie se veía negro y, tras el primer fotograma, con el fondo propio del motor, porque el color del tema solo le llega al quedar listo (002, D-21). ¿Cambia RF-002 o RF-016? | No: RF-002 y RF-016 se cumplen tal como están escritos; el indicador de carga y el estado de error se muestran sobre el fondo de la app. `StageScreen` cubre la superficie con un velo del color de fondo del tema mientras el estado no es «listo» y lo desvanece entonces (T43; `StageScreenTest`). | 2026-10-19 |
| A-13 | Nota del 2026-10-19 (003, A-09 y A-10): con la superficie de Unity de nuevo encima de la ventana y fondo transparente, el hueco deja de verse negro mientras carga y el velo de A-12 deja de hacer falta; la 003 lo retira al implementar el único anfitrión del avatar. | 2026-10-19 |
| A-08 | ¿Valor inicial del consentimiento de analítica? | Opt-in: desactivada hasta que el usuario la acepte (se le pregunta en el primer arranque, especificación 010, y se cambia en ajustes, especificación 005). Los informes de fallos no dependen del consentimiento porque no llevan datos personales. | 2026-10-18 |
| A-09 | Enmienda del 2026-10-19 por la 002 (A-17, D-21): el requisito de RF-016 «con fondo transparente» describía la técnica, no el resultado. Desde la 002 la superficie de Unity va bajo la ventana y el escenario pide al motor pintar su fondo con el color de fondo del tema; lo que ve el usuario (el fondo de la app detrás del avatar, nunca gris) no cambia. | 2026-10-19 |
| A-10 | Enmienda del 2026-10-19 por la 002 (T28): con una hoja modal encima, la Activity pierde el foco de ventana y Unity pausaba el reproductor, con lo que el avatar dejaba de verse bajo el velo. `UnityPlayerHolder` ya solo reenvía a Unity la recuperación del foco; en segundo plano lo sigue pausando `onPause` (RF-004 no cambia). | 2026-10-19 |
| A-11 | ¿Qué ajustes del módulo Unity dependen de la app anfitriona (barras del sistema, categoría y clase receptora)? Enmienda del 2026-10-19 por la 002 (T28 y certificación): el módulo exportado arrancaba a pantalla completa y marcado como juego, lo que ocultaba la barra de navegación del sistema, y su escena buscaba la clase receptora `com.bernardo.talk.SignAvatarReceiver`. | Rimaq desactiva «Start in fullscreen» e «Is Game» desde el propio exportador (commits b54528d y 4543ab8: el editor conserva en memoria los ajustes del proyecto, así que cambiar solo `ProjectSettings.asset` no bastó) y la escena apunta a `com.makisimi.app.SignAvatarReceiver` (886e271). La app retira los puentes de receptor por entorno, `ReceiverClassTest` exige la clase fija en toda variante `unity*` y `scripts/sync_unity.py` avisa si una exportación aún nombra la clase anterior. La barra de estado sigue oculta con el motor real: el módulo pide solo `NavigationBars` en el meta-dato `unity.requested-visible-insets` (`androidRequestedVisibleInsets` del proyecto Unity, que el exportador no fuerza); se decide en 004 (H-10b; certificación de 002, H-14). | 2026-10-19 |
| A-12 | Enmienda del 2026-10-20 por la 003 (A-17, constitución 1.1.0): la app es solo vertical. ¿Sigue vigente RF-005? | Sí, como requisito de cambio de configuración: la Activity ya no gira (`screenOrientation="portrait"` en el manifiesto; el reproductor de Unity pedía lo mismo), pero idioma, tema, tamaño de letra y densidad siguen llegando por `configChanges` sin recrearla ni recargar el motor. `RotationTest` pasa a llamarse `ConfigurationChangeTest` y provoca un cambio de tamaño de letra del sistema en lugar del giro. Aprobada por David el 2026-10-20. | 2026-10-20 |

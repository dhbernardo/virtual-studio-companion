# Pendientes

Lo que queda por decidir, revisar o completar antes de dar por terminado el desarrollo. Se actualiza al cerrar cada
funcionalidad; cuando un punto se resuelve, se borra de aquí y la decisión queda en el `spec.md` o el `plan.md` que
corresponda.

> **Actualizado:** 2026-10-24, con la 001 a la 010 y la 012 cerradas. La 007 a la 010 se cerraron con las comprobaciones
> hechas con David en el moto g84 (ver el `evidencia.md` de cada una).
> El mismo día David aprobó todo lo decidido por su delegación y respondió a las preguntas abiertas.

## Valores y tareas de David

- **Al publicar el bundle,** `python scripts/export_privacy_policy.py --publish` guarda la versión con su fecha en
  `docs/privacidad/`; si el `.md` cambió, se pega en el gist como revisión nueva.
- **Rellenar el formulario de seguridad de los datos de Google Play (006 D-16)** al subir la app a Play Console, con
  las respuestas preparadas en `docs/play-seguridad-de-los-datos.md`.

- **Revisar la redacción de las cuatro páginas de la introducción** y la de la página de analítica (010,
  `feature/launch/presentation/src/main/res/values/strings.xml`).

## Preguntas abiertas

- **009 A-14, las vistas previas oscuras:** `@MakiPreviews` usa `showBackground = true`, y en Android Studio las vistas
  previas «Oscuro» de todo el proyecto salen con fondo blanco. A la app no le afecta.
- **El color de la familia de la categoría** no llega ni a la escena de la pregunta de la práctica (009) ni al chip de
  una seña favorita (008), porque la tabla de familias vive en el catálogo (P2). Si David lo quiere, la tabla tendría
  que mudarse a `:core:designsystem`.
- **El orden de lectura de las líneas (007)** de ML Kit se fija por posición (centro vertical y después borde
  izquierdo), no por el orden de los bloques: comprobar con un menú a dos columnas si conviene otro criterio.

## Comprobaciones de la 007 a la 010 hechas con salvedades

- **007 T41:** el tiempo de reconocimiento se midió con `mockDevDebug` y no con `unityDevDebug` (es el mismo adaptador).
  Con TalkBack, el contador de la hoja no se anotó aparte. Las capturas claras y oscuras son del S24, no del moto.
- **010 T23 y T32:** la suite corrió en el S24 limpio y no en `maki_x86_64_55in`, por decisión de David.
- **010 T10:** en el moto, la app abrió la introducción porque las pruebas la habían reinstalado. El caso del usuario
  que ya existía lo cubre la actualización de la T33.
- **008 T48:** la apertura en frío de Guardado queda por medir en una variante release.
- **009 A-16 (T48):** el solape de Pausar y Detener que se vio en el S24 no se reprodujo en el moto g84, ni a 384 dp
  (`wm size 1080x2340`, `wm density 450`) ni con el código anterior. La columna ya no aprieta los botones y
  `TranslateScreenTest` lo comprueba con poco alto. Conviene repetir `PracticeDockTest` y `FontScaleTest` en el S24.

## Comprobaciones cerradas por decisión de David, sin evidencia en dispositivo

Se cerraron para no frenar el desarrollo. Conviene hacerlas antes de publicar:

- **004:** T81 (el recorrido con TalkBack) y T82.
- **006:**
  - T167: dictar con el avatar real antes de que esté listo y mientras signa;
  - T170, la parte de la llamada entrante;
  - T129 y T151: los recorridos con TalkBack, incluido si el nombre de «Terminar» entra en el resultado y la espera
    de 700 ms antes de abrir el micrófono (A-11 y A-25), que no se midió;
  - T153: las capturas en claro y en oscuro, que faltan también para las pantallas sin boceto (A-04) y la esquina de
    la tarjeta «Voz» (D-15);
  - T171: el dictado con la variante release y R8.
- **006, emuladores y S24:** las suites en `maki_x86_64_55in`, `maki_x86_64_api26` y `maki_x86_64_api36` (o el S24),
  incluida la secuencia 8 del permiso en Android 8 a 10 (T149). La evidencia en dispositivo es la del moto g84.

## Defectos conocidos

- **La insignia del entorno tapa los títulos largos** en los flavors `dev` y `qa`.
- **El deslizador de brillo con el foco de teclado queda medio tapado** bajo la píldora (004; es un punto de diseño de
  la 012).

## Restos de la certificación retirada

- **La verificación de P9** en la constitución (línea 112) aún dice «la certificación de cada funcionalidad incluye
  arrancar en modo avión». Quitarlo es una enmienda.
- **Los documentos de la 004 a la 006** conservan menciones a la certificación: los nombres de las fases, la «puerta 3»
  de los planes y la condición de entrada «cerrada (7/7)». No bloquean nada.

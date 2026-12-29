# Especificación 011: Navegación tipada, preferencias v2, puertos y telemetría 2.0

> **Estado:** Aprobado
> **Creada:** 2026-10-25 · **Carpeta:** `specs/011-app-navigation-preferences-v2/`
> **Aprobación:** por delegación expresa del propietario del producto (sesión del 2026-10-25). Origen: `docs/plan-2.0/README.md` §6, funcionalidades F-39, F-40, F-41 y F-42.

## 1. Contexto y objetivo

La versión 1.0.2 navega con un `when` manual sin pila real: no hay argumentos tipados y cada pantalla nueva complica el retroceso. Las preferencias guardan una única configuración de marca de agua en un esquema plano que no admite estilos, perfiles, ajustes de cámara ni ajustes generales. La configuración remota solo conoce cinco valores y la orientación del teléfono se obtiene por un puerto que no admite más sensores.

Cuando esta funcionalidad esté hecha, la app tendrá navegación con pila y argumentos tipados, un esquema de preferencias v2 (marca por perfiles, cámara y general) que **conserva la configuración de los usuarios actuales** al actualizar, un puerto de sensores ampliable, el tema elegido aplicado desde preferencias y los interruptores remotos de 2.0. Es la base sobre la que se construyen las especificaciones 012 a 018.

## 2. Actores

- **Usuario actual (1.x):** actualiza la app y espera no perder su configuración.
- **Usuario nuevo:** instala 2.0 y espera valores por defecto sensatos.
- **Equipo de producto:** activa o desactiva funciones en producción sin publicar una versión.

## 3. Historias de usuario

- **HU-01 (P1):** Como usuario, quiero que «Atrás» me devuelva a la pantalla anterior conservando su estado, para moverme por la app sin perder lo que estaba haciendo.
- **HU-02 (P1):** Como usuario actual, quiero conservar mi configuración de marca de agua al actualizar a 2.0, para no tener que configurarla otra vez.
- **HU-03 (P1):** Como usuario, quiero que la app recuerde mis ajustes de cámara y generales entre sesiones, para no repetirlos cada vez.
- **HU-04 (P1):** Como equipo de producto, quiero interruptores remotos para las funciones nuevas, para apagarlas si fallan en producción.
- **HU-05 (P2):** Como usuario, quiero que el tema que elijo se aplique al instante, para ver el cambio sin reiniciar la app.

## 4. Requisitos funcionales

### RF-001: Pila de navegación

- **Historia:** HU-01
- **Patrón EARS:** Evento
- **Requisito:** CUANDO el usuario pulsa «Atrás» en Ajustes o en el visor de una foto abiertos desde la cámara, el sistema DEBE volver a la cámara conservando el estado de la cámara.

```gherkin
Escenario: RF-001 — volver de Ajustes a la cámara
  Dado que el usuario está en la cámara con zoom 2x
  Y abre Ajustes
  Cuando pulsa «Atrás»
  Entonces vuelve a la cámara
  Y el zoom sigue en 2x
```

### RF-002: Visor con la foto indicada

- **Historia:** HU-01
- **Patrón EARS:** Evento
- **Requisito:** CUANDO el usuario abre el visor desde la miniatura de la última foto, el sistema DEBE mostrar exactamente esa foto.

```gherkin
Escenario: RF-002 — visor de la última foto
  Dado que la última foto guardada es «content://media/external/images/media/42»
  Cuando el usuario toca la miniatura
  Entonces el visor muestra la foto «content://media/external/images/media/42»
```

### RF-003: Foto inexistente en el visor

- **Historia:** HU-01
- **Patrón EARS:** No deseado
- **Requisito:** SI la foto pedida al visor ya no existe, ENTONCES el sistema DEBE mostrar un mensaje de error y permitir volver a la cámara sin cerrarse.

```gherkin
Escenario: RF-003 — foto borrada desde otra app
  Dado que la foto «content://media/external/images/media/42» fue borrada desde la galería del sistema
  Cuando el usuario abre el visor con esa foto
  Entonces ve el mensaje «No se pudo cargar la fotografía»
  Y al pulsar «Atrás» vuelve a la cámara
```

### RF-004: Migración de la configuración 1.x

- **Historia:** HU-02
- **Patrón EARS:** Evento
- **Requisito:** CUANDO la app arranca por primera vez tras actualizar desde una versión 1.x, el sistema DEBE trasladar todos los valores de marca de agua guardados (campos visibles, formato de fecha, posición, nota y vista previa) al perfil predeterminado.

```gherkin
Escenario: RF-004 — actualización conservando la configuración
  Dado un usuario de 1.0.2 con formato «dd/MM/yyyy hh:mm a», posición superior derecha, nota «Obra Norte» y coordenadas desactivadas
  Cuando actualiza a 2.0 y abre la app
  Entonces el perfil activo tiene formato «dd/MM/yyyy hh:mm a», posición superior derecha, nota «Obra Norte» y coordenadas desactivadas
```

### RF-005: Instalación nueva

- **Historia:** HU-02
- **Patrón EARS:** Universal
- **Requisito:** El sistema DEBE crear en una instalación nueva un único perfil de marca predeterminado con todos los campos visibles, posición inferior izquierda y nota vacía.

```gherkin
Escenario: RF-005 — primer arranque
  Dado que la app se instala por primera vez
  Cuando se abre
  Entonces existe un solo perfil, que es el activo
  Y muestra fecha, dirección, coordenadas, altitud y nota en la esquina inferior izquierda
```

### RF-006: Preferencias corruptas

- **Historia:** HU-02
- **Patrón EARS:** No deseado
- **Requisito:** SI un archivo de preferencias no se puede leer por estar corrupto, ENTONCES el sistema DEBE restaurar los valores por defecto de ese archivo y seguir funcionando.

```gherkin
Escenario: RF-006 — archivo dañado
  Dado que el archivo de preferencias de cámara está dañado
  Cuando la app arranca
  Entonces la relación de aspecto vuelve a 4:3
  Y la app no se cierra
```

### RF-007: Preferencias de cámara persistentes

- **Historia:** HU-03
- **Patrón EARS:** Universal
- **Requisito:** El sistema DEBE conservar entre sesiones la relación de aspecto, la cuadrícula, el nivel, el temporizador, el disparo con volumen, el sonido, la háptica, la selfie espejada, la resolución, la calidad JPEG y la carpeta de guardado, con los valores por defecto 4:3, sin cuadrícula, nivel apagado, sin temporizador, volumen activado, sonido activado, háptica activada, espejo apagado, resolución máxima, calidad 92 y DCIM/GeoNoteCam.

```gherkin
Escenario: RF-007 — la relación de aspecto se recuerda
  Dado que el usuario elige la relación 16:9
  Cuando cierra la app y la vuelve a abrir
  Entonces la relación de aspecto es 16:9
```

### RF-008: Preferencias generales persistentes

- **Historia:** HU-03
- **Patrón EARS:** Universal
- **Requisito:** El sistema DEBE conservar entre sesiones el tema (por defecto «sistema»), el uso de colores del sistema (por defecto desactivado) y compartir sin ubicación por defecto (por defecto desactivado).

```gherkin
Escenario: RF-008 — valores generales por defecto
  Dado una instalación nueva
  Cuando se leen las preferencias generales
  Entonces el tema es «sistema», los colores del sistema están desactivados y compartir sin ubicación está desactivado
```

### RF-009: Valores guardados desconocidos

- **Historia:** HU-03
- **Patrón EARS:** No deseado
- **Requisito:** SI un valor guardado no corresponde a ninguna opción conocida, ENTONCES el sistema DEBE usar el valor por defecto de ese ajuste sin alterar los demás.

```gherkin
Escenario: RF-009 — opción desconocida
  Dado que la cuadrícula guardada es «HEXAGONAL» y la relación es 1:1
  Cuando se leen las preferencias de cámara
  Entonces la cuadrícula es «ninguna»
  Y la relación sigue siendo 1:1
```

### RF-010: Tema aplicado al instante

- **Historia:** HU-05
- **Patrón EARS:** Evento
- **Requisito:** CUANDO cambia la preferencia de tema o de colores del sistema, el sistema DEBE aplicar el nuevo aspecto a las pantallas abiertas sin reiniciar la app.

```gherkin
Escenario: RF-010 — paso a tema oscuro
  Dado que el tema es «claro» y Ajustes está abierto
  Cuando la preferencia cambia a «oscuro»
  Entonces Ajustes se redibuja con el esquema oscuro sin reiniciarse
```

### RF-011: Orientación física por el puerto de sensores

- **Historia:** HU-01
- **Patrón EARS:** Estado
- **Requisito:** MIENTRAS la cámara esté visible, el sistema DEBE seguir rotando los controles según la orientación física del teléfono, obtenida del puerto único de sensores del dispositivo.

```gherkin
Escenario: RF-011 — controles en horizontal
  Dado que la cámara está visible en vertical
  Cuando el usuario gira el teléfono 90° a la izquierda
  Entonces los controles giran para leerse en horizontal sin recrear la pantalla
```

### RF-012: Interruptores remotos de 2.0

- **Historia:** HU-04
- **Patrón EARS:** Universal
- **Requisito:** El sistema DEBE leer de la configuración remota los interruptores de logo, importación, plantillas habilitadas, HDR y número máximo de perfiles, con los valores por defecto activado, activado, las cuatro plantillas, desactivado y 5.

```gherkin
Escenario: RF-012 — valores remotos aplicados
  Dado que la configuración remota publica «is_import_enabled» = false
  Cuando la app la descarga y la activa
  Entonces el interruptor de importación queda desactivado
```

### RF-013: Configuración remota no disponible

- **Historia:** HU-04
- **Patrón EARS:** No deseado
- **Requisito:** SI la configuración remota no se puede descargar, ENTONCES el sistema DEBE usar los valores por defecto locales de todos los interruptores.

```gherkin
Escenario: RF-013 — sin red en el primer arranque
  Dado que el teléfono no tiene conexión en el primer arranque
  Cuando la app intenta descargar la configuración remota
  Entonces el logo y la importación están activados, HDR desactivado y el máximo de perfiles es 5
```

### RF-014: Lista de plantillas remota inválida

- **Historia:** HU-04
- **Patrón EARS:** No deseado
- **Requisito:** SI la lista remota de plantillas habilitadas contiene nombres desconocidos o queda vacía, ENTONCES el sistema DEBE ignorar los desconocidos y, si no queda ninguno válido, habilitar las cuatro plantillas.

```gherkin
Escenario: RF-014 — lista con un nombre desconocido
  Dado que la configuración remota publica «enabled_templates» = «BAND,HOLOGRAM»
  Cuando la app la aplica
  Entonces solo la plantilla Banda está habilitada
```

### RF-015: Número máximo de perfiles acotado

- **Historia:** HU-04
- **Patrón EARS:** No deseado
- **Requisito:** SI la configuración remota publica un máximo de perfiles menor que 1 o mayor que 5, ENTONCES el sistema DEBE acotarlo al intervalo de 1 a 5.

```gherkin
Escenario: RF-015 — máximo remoto excesivo
  Dado que la configuración remota publica «max_profiles» = 50
  Cuando la app la aplica
  Entonces el máximo de perfiles es 5
```

### RF-016: Dirección de diseño en la analítica

- **Historia:** HU-04
- **Patrón EARS:** Evento
- **Requisito:** CUANDO la app se inicia, el sistema DEBE registrar la propiedad de usuario «design_direction» con el valor «expedition».

```gherkin
Escenario: RF-016 — propiedad de usuario
  Dado que la app se inicia
  Cuando termina la inicialización
  Entonces la analítica tiene la propiedad «design_direction» = «expedition»
```

## 5. Requisitos no funcionales

- **RNF-001 (Compatibilidad de datos):** la migración se valida con un archivo de preferencias real de 1.x incluido en las pruebas; ningún número de campo existente se reutiliza.
- **RNF-002 (Rendimiento):** la lectura de preferencias se hace fuera del hilo principal.
- **RNF-003 (Licencias):** las dependencias nuevas (navegación y serialización) son Apache 2.0.

## 6. Casos límite

- Archivo de preferencias 1.x vacío: se trata como instalación nueva (RF-005).
- Archivo 1.x con valores que proto3 omite por ser falsos (campos desactivados): se migran como desactivados.
- La migración se interrumpe a mitad (la app se mata): se repite en el siguiente arranque porque la versión de esquema solo se escribe al final, de forma atómica.
- Perfil activo inexistente en la lista (dato inconsistente): se usa el primer perfil; si no hay perfiles, se crea el predeterminado.
- Navegación rápida repetida (doble toque en Ajustes): no se apila dos veces la misma pantalla.
- Configuración remota con «max_profiles» no numérico: se usa el valor por defecto 5.

## 7. Fuera de alcance

- Pruebas de interfaz Compose en emulador (F-43): rechazada, se revisará tras el lanzamiento 2.0.
- Gestión de perfiles (crear, renombrar, cambiar, borrar) y notas recientes: especificación 016; aquí solo se prepara el almacenamiento.
- Usar las preferencias de cámara en la captura (relación, cuadrícula, temporizador…): especificaciones 012, 013 y 014.
- Ampliaciones de puertos de cámara, almacenamiento, logo y sensores de inclinación y rumbo: llegan con la especificación de la funcionalidad que las usa (012–018).
- Eventos de analítica de cada funcionalidad: se definen en la especificación de cada una.
- Enlaces profundos (deep links).
- Pantallas de Ajustes rediseñadas: especificación 016.

## 8. Aclaraciones

| ID | Pregunta | Decisión | Fecha |
|----|----------|----------|-------|
| A-01 | ¿El README pide definir aquí todas las ampliaciones de puertos (enfoque, zoom, listado de fotos, logo…)? | No: se definen aquí solo el puerto de sensores, los de preferencias y los modelos que estos usan. Cada ampliación entra con la spec que la implementa, para no dejar métodos sin adaptador real. | 2026-10-25 |
| A-02 | ¿Unidades y formato de coordenadas son ajustes generales o de cada perfil? | De cada perfil de marca (spec 015); la ficha y «copiar coordenadas» usan los del perfil activo. Así hay una sola fuente de verdad. | 2026-10-25 |
| A-03 | ¿Cómo se migra sin perder datos si proto3 omite los valores falsos? | El esquema v2 añade una versión de esquema; si vale 0 (archivo 1.x), una migración copia los campos 1–9 al perfil predeterminado y escribe la versión 2 en la misma transacción. | 2026-10-25 |
| A-04 | Nombre del perfil predeterminado | Se guarda vacío y la interfaz muestra el texto localizado «Predeterminado» / «Default». | 2026-10-25 |
| A-05 | Opciones de carpeta de guardado | DCIM/GeoNoteCam (por defecto, Q-03) y Pictures/GeoNoteCam. | 2026-10-25 |
| A-06 | Calidad JPEG por defecto | 92 (opciones 85 · 92 · 97 del plan). | 2026-10-25 |

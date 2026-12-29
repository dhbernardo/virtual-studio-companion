# Etapas 1 y 2: Especificar y aclarar (`spec.md`)

## Contenido

- [Qué es](#qué-es)
- [Etapa 1: especificar](#etapa-1-especificar)
- [Historias de usuario](#historias-de-usuario)
- [Requisitos con sintaxis EARS](#requisitos-con-sintaxis-ears)
- [Escenarios Gherkin](#escenarios-gherkin)
- [Requisitos no funcionales](#requisitos-no-funcionales)
- [Casos límite](#casos-límite)
- [Fuera de alcance](#fuera-de-alcance)
- [Etapa 2: aclarar (puerta 1)](#etapa-2-aclarar-puerta-1)
- [Ejemplo completo](#ejemplo-completo)
- [Errores frecuentes](#errores-frecuentes)

---

## Qué es

`spec.md` describe **qué** debe hacer el sistema y **por qué**, desde fuera: lo que un usuario o un sistema externo puede observar. No dice cómo se construye.

Prueba rápida: si una frase nombra una clase, una tabla, una librería, un endpoint o un framework, pertenece a `plan.md`.

Es un contrato: lo que esté aquí se construye y se prueba; lo que no esté, no se construye.

## Etapa 1: especificar

1. **Requisito**: constitución aprobada. Leerla: marca el alcance del producto y los principios que la funcionalidad debe respetar.
2. **Crear la carpeta**:
   ```bash
   python .claude/skills/sdd-workflow/scripts/new_spec.py "nombre corto de la funcionalidad"
   ```
3. **Entender la petición.** Leer especificaciones anteriores relacionadas y el código existente que toque. Identificar actores, objetivo, flujo principal, errores posibles y límites.
4. **Redactar `spec.md`** rellenando la plantilla. Lo que no se sepa **no se inventa**: se marca `[ACLARAR: pregunta concreta]` en el punto exacto.
5. **Validar**: `python .claude/skills/sdd-workflow/scripts/validate.py --feature NNN`.
6. Pasar a la etapa 2.

## Historias de usuario

```markdown
- **HU-01 (P1):** Como cliente, quiero cancelar un pedido que aún no se ha enviado, para no pagar algo que ya no necesito.
```

- Formato: *Como [actor], quiero [acción], para [beneficio]*. El beneficio es obligatorio: explica el porqué.
- **Prioridad**: P1 imprescindible (sin ella la funcionalidad no sirve), P2 importante, P3 deseable. Se planifica e implementa en ese orden, y las P1 solas deben formar algo utilizable.
- Cada historia se desarrolla en uno o más requisitos.

## Requisitos con sintaxis EARS

Cada requisito es una frase con una estructura fija y el verbo **DEBE**. Las palabras clave van en mayúsculas.

| Patrón | Plantilla | Cuándo |
|--------|-----------|--------|
| **Universal** | El sistema DEBE *respuesta*. | Siempre es cierto, sin condición |
| **Evento** | CUANDO *evento*, el sistema DEBE *respuesta*. | Reacción a algo que ocurre |
| **Estado** | MIENTRAS *estado*, el sistema DEBE *respuesta*. | Vale durante una situación |
| **No deseado** | SI *condición anómala*, ENTONCES el sistema DEBE *respuesta*. | Errores, fallos, entradas inválidas |
| **Opcional** | DONDE *característica presente*, el sistema DEBE *respuesta*. | Solo si existe una capacidad o configuración |
| **Compuesto** | MIENTRAS *estado*, CUANDO *evento*, el sistema DEBE *respuesta*. | Combinación de los anteriores |

Formato en `spec.md` (lo leen los scripts):

````markdown
### RF-003: Cancelación de un pedido pendiente

- **Historia:** HU-01
- **Patrón EARS:** Evento
- **Requisito:** CUANDO el cliente solicita cancelar un pedido en estado pendiente o pagado, el sistema DEBE marcarlo como cancelado y liberar las unidades reservadas.

```gherkin
Escenario: RF-003 — cancelar un pedido pendiente
  Dado que el cliente tiene un pedido pendiente con 2 unidades reservadas
  Cuando solicita cancelarlo
  Entonces el pedido queda en estado cancelado
  Y las 2 unidades vuelven a estar disponibles
```
````

Reglas:

- **Una sola obligación por requisito.** Si lleva una "y" que une dos comportamientos, son dos requisitos.
- **Respuesta observable**: algo que se puede comprobar desde fuera. "Gestionar correctamente", "de forma eficiente" o "fácil de usar" no son comprobables.
- **Sin términos vagos**: rápido, adecuado, varios, etc., normalmente. Poner el número o la condición.
- **Voz activa y sujeto claro**: "el sistema DEBE", no "se deberá poder".
- **Vocabulario del negocio**, el mismo término para lo mismo en todo el documento.
- **Sin diseño**: ni pantallas concretas ni tecnología.
- **Por cada camino feliz, sus caminos de error**: al menos un requisito de patrón *No deseado* por historia.
- Numeración `RF-001`, `RF-002`... Un requisito eliminado no cede su número.

## Escenarios Gherkin

Cada requisito lleva al menos un escenario que lo demuestra. Es un ejemplo concreto que pasa o no pasa, y será la base de una prueba.

```gherkin
Escenario: RF-004 — no se puede cancelar un pedido enviado
  Dado que el cliente tiene un pedido en estado enviado
  Cuando solicita cancelarlo
  Entonces el sistema rechaza la solicitud indicando que el pedido ya fue enviado
  Y el pedido sigue en estado enviado
```

- **Dado** (situación inicial), **Cuando** (una sola acción o evento), **Entonces** (resultado observable); **Y** para añadir condiciones.
- **Valores concretos**: "2 unidades", "5 intentos", no "algunas" ni "varios".
- **Un comportamiento por escenario.** Varios `Cuando` son varios escenarios.
- **Declarativo**: describe la intención ("solicita cancelarlo"), no clics ni campos.
- El nombre empieza por el identificador del requisito: `Escenario: RF-004 — caso`.
- Para el mismo comportamiento con varios datos, `Esquema del escenario` con una tabla de `Ejemplos`.
- Un escenario comprueba también lo que **no** debe cambiar tras un rechazo.

## Requisitos no funcionales

Solo los que aplican, y siempre medibles.

| Débil | Medible |
|-------|---------|
| "Debe ser rápido" | "RNF-001 (Rendimiento): el listado responde en menos de 500 ms en el percentil 95 con 10 000 pedidos" |
| "Debe ser seguro" | "RNF-002 (Seguridad): solo el dueño del pedido puede cancelarlo; cualquier otro usuario recibe la misma respuesta que si no existiera" |
| "Debe aguantar carga" | "RNF-003 (Concurrencia): dos cancelaciones simultáneas del mismo pedido liberan el stock una sola vez" |

Categorías habituales: rendimiento, seguridad, privacidad, concurrencia, disponibilidad, accesibilidad, compatibilidad, auditoría. Los que la constitución ya impone a todo el proyecto no se repiten.

## Casos límite

Recorrer esta lista y escribir qué debe pasar en cada caso que aplique. Los que cambian el comportamiento se convierten en requisitos.

- Entrada vacía, nula o ausente.
- Valores en el límite: cero, uno, el máximo, uno más que el máximo.
- Duplicados y repetición de la misma operación (doble envío).
- Dos operaciones simultáneas sobre lo mismo.
- El recurso no existe, o existe y es de otro usuario.
- Estados en los que la operación no tiene sentido.
- Falla o tarda una dependencia externa.
- La operación se interrumpe a medias.
- Datos muy grandes o con caracteres inesperados.
- Fechas: zonas horarias, cambios de día, plazos que vencen justo ahora.
- Permisos: sin sesión, sin el permiso necesario.

## Fuera de alcance

Lista explícita de lo que **no** se construye en esta funcionalidad, aunque parezca relacionado. Es obligatoria y no puede estar vacía.

Los agentes tienden a ampliar el alcance por iniciativa propia; esta sección es el freno. Escribir justo lo que alguien podría dar por incluido:

```markdown
## 7. Fuera de alcance

- Reembolso del importe: se trata en la especificación de pagos.
- Cancelación parcial de líneas de un pedido.
- Cancelación por parte de un administrador.
- Notificación por correo al cancelar.
```

## Etapa 2: aclarar (puerta 1)

Antes de diseñar nada, la especificación se interroga como lo haría alguien de pruebas cuyo trabajo es encontrar huecos.

1. **Revisar** `spec.md` buscando:
   - Marcadores `[ACLARAR]` y `[COMPLETAR]`.
   - Términos vagos o que cambian de significado.
   - Requisitos sin escenario, o escenarios que no demuestran su requisito.
   - Historias sin caminos de error.
   - Casos límite de la lista sin respuesta.
   - Contradicciones entre requisitos, o con la constitución o con otra especificación.
   - Decisiones que afectan a datos, dinero, seguridad o permisos y están implícitas.
   - Cosas que deberían estar en «Fuera de alcance».
2. **Preguntar** según "Cómo preguntar" del SKILL.md: por rondas cortas, de opción múltiple, con recomendación. Primero lo que más cambiaría el diseño.
3. **Registrar** cada respuesta en la tabla «Aclaraciones» (`A-01`...) con su fecha, y **reescribir el requisito afectado**: la tabla es el historial; la verdad queda en los requisitos.
4. **Repetir** hasta que no quede ninguna pregunta cuya respuesta cambiaría el diseño o las pruebas.
5. **Validar** con `validate.py --feature NNN`: sin errores y sin marcadores pendientes.
6. **Pedir la aprobación.** Presentar un resumen (historias, número de requisitos, fuera de alcance, decisiones tomadas) y esperar el visto bueno explícito. Entonces cambiar la cabecera a `> **Estado:** Aprobado`.

**La puerta 1 no se cruza con preguntas abiertas.** Si la persona no puede responder algo todavía, o se saca del alcance de forma explícita, o la especificación sigue en borrador.

Lo que el agente puede decidir solo (anotándolo como aclaración): detalles con un valor por defecto obvio y de bajo impacto. Lo que no: reglas de negocio, permisos, dinero, datos personales, plazos, límites.

## Ejemplo completo

````markdown
# Especificación 004: Cancelar pedido

> **Estado:** Aprobado
> **Creada:** 2026-03-01 · **Carpeta:** `specs/004-cancelar-pedido/`

## 1. Contexto y objetivo

Hoy un cliente que se equivoca al comprar debe escribir a soporte. Con esta funcionalidad podrá cancelar por sí mismo mientras el pedido no se haya enviado.

## 2. Actores

- **Cliente:** persona con cuenta que ha realizado el pedido.

## 3. Historias de usuario

- **HU-01 (P1):** Como cliente, quiero cancelar un pedido que aún no se ha enviado, para no recibir algo que ya no necesito.

## 4. Requisitos funcionales

### RF-001: Cancelación de un pedido cancelable

- **Historia:** HU-01
- **Patrón EARS:** Evento
- **Requisito:** CUANDO el cliente solicita cancelar un pedido propio en estado pendiente o pagado, el sistema DEBE marcarlo como cancelado y liberar las unidades reservadas.

```gherkin
Escenario: RF-001 — cancelar un pedido pendiente
  Dado que el cliente tiene un pedido pendiente con 2 unidades reservadas
  Cuando solicita cancelarlo
  Entonces el pedido queda en estado cancelado
  Y las 2 unidades vuelven a estar disponibles
```

### RF-002: Rechazo de la cancelación de un pedido enviado

- **Historia:** HU-01
- **Patrón EARS:** No deseado
- **Requisito:** SI el pedido está en estado enviado o cancelado, ENTONCES el sistema DEBE rechazar la cancelación indicando el estado actual y no modificar el pedido.

```gherkin
Escenario: RF-002 — pedido ya enviado
  Dado que el cliente tiene un pedido en estado enviado
  Cuando solicita cancelarlo
  Entonces el sistema rechaza la solicitud indicando que ya fue enviado
  Y el pedido sigue en estado enviado
```

### RF-003: Protección de pedidos ajenos

- **Historia:** HU-01
- **Patrón EARS:** No deseado
- **Requisito:** SI el pedido no pertenece al cliente que solicita la cancelación, ENTONCES el sistema DEBE responder igual que si el pedido no existiera.

```gherkin
Escenario: RF-003 — pedido de otro cliente
  Dado que existe un pedido pendiente de otro cliente
  Cuando el cliente solicita cancelarlo
  Entonces el sistema responde que el pedido no existe
  Y el pedido sigue en estado pendiente
```

## 5. Requisitos no funcionales

- **RNF-001 (Concurrencia):** dos solicitudes simultáneas de cancelación del mismo pedido liberan el stock una sola vez.

## 6. Casos límite

- Cancelar dos veces seguidas: la segunda se rechaza por RF-002.
- Pedido que pasa a enviado mientras se cancela: prevalece el envío y se rechaza la cancelación.

## 7. Fuera de alcance

- Reembolso del importe pagado.
- Cancelación parcial de líneas.
- Cancelación por un administrador.

## 8. Aclaraciones

| ID | Pregunta | Decisión | Fecha |
|----|----------|----------|-------|
| A-01 | ¿Se puede cancelar un pedido ya pagado? | Sí, mientras no esté enviado | 2026-03-01 |
| A-02 | ¿Qué ve un cliente que intenta cancelar un pedido ajeno? | Lo mismo que si no existiera | 2026-03-01 |
````

## Errores frecuentes

| Error | Consecuencia | Solución |
|-------|--------------|----------|
| Describir la solución ("añadir un endpoint", "una tabla") | El diseño queda decidido sin discutirse | Solo comportamiento observable |
| Requisito con dos obligaciones | No se sabe cuál falla | Dividirlo |
| "Debería", "podría", "se intentará" | No es un compromiso | DEBE |
| Escenario abstracto ("con datos válidos") | No se puede convertir en prueba | Valores concretos |
| Solo el camino feliz | Los errores se improvisan al implementar | Requisitos de patrón *No deseado* |
| «Fuera de alcance» vacío | El alcance crece sin control | Listar lo que alguien daría por incluido |
| Rellenar huecos con suposiciones | La especificación parece completa y no lo es | `[ACLARAR: ...]` y preguntar |
| Responder una aclaración sin tocar el requisito | La tabla dice una cosa y el requisito otra | Reescribir el requisito |
| Aprobar con preguntas abiertas | El problema reaparece en la implementación, más caro | La puerta 1 no se cruza |
| Especificación enorme | Imposible de revisar e implementar de una vez | Dividir en varias funcionalidades por historias |

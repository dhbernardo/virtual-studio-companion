# Etapa 5: Desglosar (`tasks.md`)

## Qué es

`tasks.md` convierte el plan en una lista ordenada de tareas pequeñas, cada una con una condición de terminado que se puede comprobar. Es lo que se ejecuta en la implementación.

Tareas pequeñas y verificables mantienen el trabajo revisable: cada cambio de código responde a una instrucción concreta, y nadie tiene que entender mil líneas de golpe.

## Proceso

1. **Requisito**: `plan.md` en estado Aprobado (puerta 2 superada).
2. **Descomponer** el diseño del plan en tareas, agrupadas en fases.
3. **Comprobar** cobertura y tamaño (ver abajo).
4. **Validar**: `python .claude/skills/sdd-workflow/scripts/validate.py --feature NNN`.
5. **Pedir la aprobación** mostrando las fases, el número de tareas y dónde se detendrá la implementación. Con el visto bueno, `> **Estado:** Aprobado`.

## Formato de una tarea

Los scripts leen este formato: no cambiarlo.

```markdown
- [ ] **T03** [P] Liberar el stock reservado al cancelar
  - Requisitos: RF-001, RNF-001
  - Archivos: `src/catalog/domain/product.ts`, `src/catalog/domain/product.spec.ts`
  - Hecho cuando: `npm test -- product` pasa, incluida la prueba «libera las unidades una sola vez»
```

| Parte | Regla |
|-------|-------|
| `- [ ]` | Casilla. Se marca `[x]` solo cuando se cumple «Hecho cuando» |
| `**T03**` | Identificador único y correlativo en toda la funcionalidad. No se renumera |
| `[P]` | Opcional. La tarea no depende de otras de su fase y puede hacerse en paralelo |
| Título | Empieza por un verbo y describe el resultado |
| `Requisitos:` | Los `RF` / `RNF` que cubre. Las tareas de preparación citan el principio o la decisión que las motiva |
| `Archivos:` | Los que se crean o modifican, incluido el de pruebas |
| `Hecho cuando:` | Condición binaria. Obligatoria |

## Hecho cuando

La condición es binaria y comprobable **ejecutando algo**: se cumple o no, sin opiniones.

| Débil | Comprobable |
|-------|-------------|
| "El código está implementado" | "`npm test -- order` pasa con las pruebas de cancelación" |
| "Funciona correctamente" | "La prueba «rechaza un pedido enviado» pasa y el pedido sigue en estado enviado" |
| "Revisado" | "`npm run lint` y `npx tsc --noEmit` terminan sin errores" |
| "La migración está lista" | "La migración se aplica y se revierte sin errores sobre una base de datos vacía" |

- Cita el comando exacto del proyecto (los de `AGENTS.md`).
- Cuando la tarea añade comportamiento, nombra la prueba que lo demuestra.
- No depende de una comprobación manual, salvo que no exista alternativa; en ese caso describe exactamente qué mirar.

## Tamaño

Cada tarea cabe en **menos de 30 minutos** de trabajo, con su prueba incluida.

Señales de que una tarea es demasiado grande: toca más de tres o cuatro archivos de producción, su título lleva una "y", necesita más de una prueba nueva de comportamientos distintos, o su «Hecho cuando» tiene varias condiciones sin relación. Dividirla.

Demasiado pequeña: no deja nada comprobable por sí sola (crear un archivo vacío). Fusionarla con la siguiente.

## Fases

Las tareas se agrupan en secciones `## Fase N: nombre`. **La implementación se detiene al final de cada fase** para mostrar evidencia y esperar el visto bueno, así que una fase debe terminar en un punto donde tenga sentido revisar: todo compila, las pruebas pasan, y lo hecho es coherente por sí solo.

Orden habitual, de dentro hacia fuera:

1. **Preparación** (solo si hace falta): dependencias autorizadas, configuración, esqueleto de módulos.
2. **Dominio**: tipos, reglas y sus pruebas. Sin infraestructura.
3. **Casos de uso / lógica de aplicación**, con dobles en memoria.
4. **Adaptadores**: persistencia, servicios externos, migraciones.
5. **Entrada**: API, interfaz, comandos, y su cableado.
6. **Integración y cierre**: pruebas de extremo a extremo de los escenarios, lint, documentación.

Adaptar los nombres y el número de fases al proyecto y a su arquitectura. Dos reglas:

- **Orden por prioridad**: lo necesario para las historias P1 antes que lo de P2 y P3, de modo que al acabar una fase intermedia ya haya algo útil.
- **Entre 3 y 8 tareas por fase.** Una fase de una sola tarea se fusiona; una de quince, se divide.

## Dependencias y paralelismo

- Dentro de una fase, las tareas van en orden de dependencia.
- `[P]` marca las que no dependen de ninguna otra **de su fase** y no tocan los mismos archivos que otra tarea paralela. Varias personas o agentes pueden hacerlas a la vez sin conflictos.
- Ante la duda, no marcar `[P]`.
- Una tarea nunca depende de otra de una fase posterior.

## Pruebas primero

Cada tarea que añade comportamiento incluye su prueba, que se escribe antes que el código (ver [06-implement.md](06-implement.md)). No hay una fase final de "escribir las pruebas".

- Los escenarios Gherkin de `spec.md` se reparten entre las tareas: cada escenario acaba siendo, al menos, una prueba.
- La última fase incluye las pruebas de extremo a extremo que recorren los escenarios completos.

## Comprobaciones antes de aprobar

- [ ] Cada `RF` de `spec.md` aparece en `Requisitos:` de al menos una tarea (lo verifica `validate.py`).
- [ ] Cada `RNF` y cada mitigación de riesgo del plan tiene una tarea.
- [ ] Cada escenario Gherkin tiene una tarea cuya prueba lo cubre.
- [ ] Toda tarea tiene «Hecho cuando» binario.
- [ ] Ninguna tarea supera los 30 minutos.
- [ ] Ninguna tarea construye algo que no esté en el plan.
- [ ] Cada fase termina en un estado coherente y revisable.
- [ ] Existe una tarea final que ejecuta la suite completa y el lint.

## Ejemplo

```markdown
# Tareas 004: Cancelar pedido

> **Estado:** Aprobado
> **Plan:** [plan.md](plan.md) · **Especificación:** [spec.md](spec.md)

## Fase 1: Dominio

- [ ] **T01** Añadir la cancelación al agregado Order
  - Requisitos: RF-001, RF-002
  - Archivos: `src/orders/domain/order.ts`, `src/orders/domain/order.spec.ts`
  - Hecho cuando: `npm test -- order` pasa con las pruebas «cancela un pedido pendiente» y «no cancela un pedido enviado»

- [ ] **T02** [P] Liberar unidades reservadas en Product
  - Requisitos: RF-001
  - Archivos: `src/catalog/domain/product.ts`, `src/catalog/domain/product.spec.ts`
  - Hecho cuando: `npm test -- product` pasa con la prueba «devuelve las unidades al stock»

## Fase 2: Caso de uso

- [ ] **T03** Crear el caso de uso de cancelación
  - Requisitos: RF-001, RF-003
  - Archivos: `src/orders/application/cancel-order.ts`, `src/orders/application/cancel-order.spec.ts`
  - Hecho cuando: `npm test -- cancel-order` pasa, incluida «responde como inexistente ante un pedido ajeno»

## Fase 3: Persistencia y API

- [ ] **T04** Hacer atómica la transición de estado en el repositorio
  - Requisitos: RNF-001
  - Archivos: `src/orders/adapters/driven/typeorm-order-repository.ts`
  - Hecho cuando: la prueba de integración «dos cancelaciones simultáneas liberan el stock una vez» pasa

- [ ] **T05** Exponer la cancelación en la API
  - Requisitos: RF-001, RF-002, RF-003
  - Archivos: `src/orders/adapters/driving/orders.controller.ts`
  - Hecho cuando: las pruebas de extremo a extremo de los tres escenarios pasan

- [ ] **T06** Verificar la funcionalidad completa
  - Requisitos: RF-001, RF-002, RF-003, RNF-001
  - Archivos: —
  - Hecho cuando: `npm test`, `npm run test:e2e` y `npm run lint` terminan sin errores
```

## Errores frecuentes

| Error | Consecuencia | Solución |
|-------|--------------|----------|
| Tareas grandes ("implementar el módulo") | Nada revisable ni verificable | Dividir hasta menos de 30 minutos |
| «Hecho cuando» subjetivo | La tarea se marca hecha sin estarlo | Comando y prueba concretos |
| Pruebas en una fase final | Se pierde el TDD y aparecen huecos | La prueba va en la misma tarea |
| Requisito sin tarea | Se queda sin implementar | Trazabilidad con `validate.py` |
| Tareas que el plan no pide | Alcance inflado | Borrarlas, o actualizar plan y especificación |
| Fases que terminan con el código roto | No hay punto de revisión | Cada fase acaba en verde |
| `[P]` en tareas que tocan el mismo archivo | Conflictos al integrar | Quitar `[P]` |
| Renumerar al insertar | Se pierden las referencias | Añadir con el siguiente número libre |

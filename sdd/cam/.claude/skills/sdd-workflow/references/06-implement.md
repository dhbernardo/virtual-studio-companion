# Etapa 6: Implementar

## Qué es

Ejecutar `tasks.md` fase a fase, con pruebas primero, mostrando evidencia real y deteniéndose al final de cada fase para que la persona revise.

## Antes de empezar

1. **Requisito**: `tasks.md` en estado Aprobado. Si no, volver a la etapa 5.
2. Ejecutar `python .claude/skills/sdd-workflow/scripts/status.py --feature NNN`: indica la fase pendiente y sus tareas.
3. Leer `spec.md`, `plan.md` y `tasks.md` de la funcionalidad, y la constitución. No trabajar de memoria de la conversación: los archivos son la verdad.
4. Comprobar que la suite está en verde **antes** de tocar nada. Si no lo está, decirlo y resolverlo primero: no se construye sobre pruebas rotas.

## Ciclo de una fase

Trabajar **solo la siguiente fase pendiente**. Dentro de ella, tarea a tarea, en orden:

1. **Leer la tarea**: título, requisitos, archivos y «Hecho cuando». Releer en `spec.md` los requisitos y escenarios que cita.
2. **Rojo**: escribir la prueba que demuestra el comportamiento y ejecutarla. Debe **fallar**, y por el motivo esperado (falta el comportamiento, no un error de sintaxis).
3. **Verde**: escribir el código mínimo para que pase. Solo lo que pide la tarea.
4. **Refactorizar**: mejorar nombres y estructura con las pruebas en verde.
5. **Comprobar «Hecho cuando»**: ejecutar el comando indicado. Si no se cumple, la tarea no está hecha.
6. **Marcar** `- [x]` en `tasks.md`. Solo entonces.
7. Pasar a la siguiente tarea de la fase.

Las tareas `[P]` de una fase pueden hacerse en cualquier orden entre sí, o repartirse entre subagentes si no comparten archivos.

## Al terminar la fase: parar

Cuando todas las tareas de la fase están marcadas:

1. Ejecutar la **suite completa** y el lint del proyecto (los comandos de `AGENTS.md`), no solo las pruebas de la fase.
2. Ejecutar `validate.py --feature NNN`.
3. **Presentar la evidencia y detenerse**:

```markdown
## Fase 2 completada: Caso de uso

| Tarea | Hecho cuando | Resultado |
|-------|--------------|-----------|
| T03 Crear el caso de uso de cancelación | `npm test -- cancel-order` | 6 pruebas, 6 pasan |

**Suite completa:** `npm test` → 148 pruebas, 148 pasan
**Lint y tipos:** `npm run lint` → sin errores

**Archivos modificados:** `src/orders/application/cancel-order.ts` (nuevo), `src/orders/application/cancel-order.spec.ts` (nuevo)

**Desviaciones respecto al plan:** ninguna.

**Siguiente:** Fase 3, Persistencia y API (T04, T05, T06). ¿Continúo?
```

4. **Esperar el visto bueno** antes de empezar la siguiente fase. No encadenar fases por iniciativa propia.

Tras la última fase no hay más etapas: con todas las tareas marcadas, la funcionalidad queda **cerrada** y `status.py` la muestra así.

La evidencia es la **salida real** de los comandos ejecutados en este momento: números de pruebas, errores si los hay. Nunca "debería pasar" ni un resultado recordado de antes.

## Qué hacer cuando algo no encaja

| Situación | Acción |
|-----------|--------|
| La prueba no falla en la fase roja | La prueba no comprueba lo que debe, o el comportamiento ya existía. Corregir la prueba o revisar la tarea |
| «Hecho cuando» no se puede cumplir tal como está escrito | Parar y decirlo. No marcar la tarea ni reinterpretar la condición |
| Una prueba existente se rompe | Es una regresión: arreglar el código, no la prueba. Si la prueba era la equivocada, decirlo antes de tocarla |
| Hace falta algo que el plan no previó (otro archivo, otra dependencia) | Parar: es un cambio de plan. Ver «Gestión de cambios» |
| El requisito resulta ambiguo o contradictorio | Parar y preguntar. No decidir en el código |
| La tarea es mucho más grande de lo previsto | Parar y proponer dividirla en `tasks.md` |
| Se detecta un problema ajeno a la funcionalidad | Anotarlo y comunicarlo; no arreglarlo de paso |
| Una dependencia no figura en el stack autorizado | No instalarla: requiere una enmienda a la constitución |

Prohibido para "hacer que pase": desactivar o borrar pruebas, relajar una aserción, capturar un error para silenciarlo, saltarse el lint, o marcar una tarea sin cumplir su condición.

## Gestión de cambios

Durante la implementación aparecen restricciones no previstas, y la persona puede pedir cambios. Si el código cambia sin que cambie la especificación, esta deja de ser la fuente de verdad y todo lo que venga después se construye sobre un documento falso.

**Regla: ningún cambio de regla de negocio, contrato o alcance toca el código antes que los documentos.**

Procedimiento, tanto si el cambio lo pide la persona como si lo descubre el agente:

1. **Parar** la implementación.
2. **Clasificar** el cambio:

| Qué cambia | Documentos que se actualizan | Aprobación |
|------------|------------------------------|------------|
| Un requisito, un escenario, el alcance | `spec.md`, y después `plan.md` y `tasks.md` | Puerta 1 de nuevo para lo cambiado; luego puerta 2 |
| El diseño, un contrato, el modelo de datos (el comportamiento no cambia) | `plan.md` y `tasks.md` | Puerta 2 de nuevo |
| Solo el reparto u orden del trabajo | `tasks.md` | Visto bueno de la persona |
| Un detalle interno que no afecta a ningún documento | Ninguno | Ninguna |

3. **Editar primero los documentos** y mostrar el cambio (qué requisito, qué decía, qué dice). En `spec.md`, añadir una fila a «Aclaraciones» con la decisión y la fecha.
4. **Esperar la aprobación** que corresponda.
5. **Ajustar `tasks.md`**: las tareas nuevas se añaden con el siguiente número libre; las ya hechas que quedan invalidadas se desmarcan y se explica por qué.
6. **Reanudar** la implementación.

El cambio de los documentos y el del código viajan **en el mismo commit** (o en la misma petición de integración): así el repositorio nunca queda con una especificación que no describe su código.

Un requisito que se elimina no se borra sin más: su identificador queda sin usar y la aclaración explica por qué se retiró.

## Commits

- Seguir las convenciones de commits del proyecto si existen.
- Un commit por tarea o por fase, con la referencia a la funcionalidad y a las tareas: `feat(orders): cancelar pedido pendiente (004, T01-T02)`.
- Incluir en el mismo commit el `tasks.md` actualizado y, si los hubo, los cambios de `spec.md` y `plan.md`.
- No hacer commit ni push sin que la persona lo pida, salvo que el proyecto indique otra cosa (en este proyecto, la constitución P10 pide push a `develop` después de cada tarea o fase).

## Retomar el trabajo

Al volver a una funcionalidad a medias (otra sesión, otro agente):

1. `status.py --feature NNN` para saber la fase y la tarea siguientes.
2. Leer los tres documentos.
3. Ejecutar la suite para confirmar que lo marcado como hecho sigue en verde.
4. Continuar por la primera tarea sin marcar.

`tasks.md` es el único registro del avance: por eso se marca cada tarea en cuanto se cumple, no al final.

## Errores frecuentes

| Error | Consecuencia | Solución |
|-------|--------------|----------|
| Código antes que la prueba | La prueba se adapta al código, no al requisito | Rojo, verde, refactorizar |
| Prueba que nunca falló | No demuestra nada | Verla fallar por el motivo correcto |
| Marcar `[x]` sin ejecutar «Hecho cuando» | Avance ficticio | Ejecutar y mostrar la salida |
| Encadenar varias fases sin parar | Errores acumulados y revisión imposible | Parar al final de cada fase |
| Evidencia inventada o resumida de memoria | Se pierde la confianza | Salida real del comando |
| Añadir mejoras no pedidas | Alcance inflado y código sin especificar | Solo la tarea |
| Cambiar el comportamiento sin tocar `spec.md` | La especificación deja de ser verdad | Documentos primero |
| Arreglar una prueba rota relajándola | Regresión oculta | Corregir el código |
| Ejecutar solo las pruebas de la tarea al cerrar la fase | Regresiones en otras partes | Suite completa y lint |
| Seguir pese a una ambigüedad | Se implementa una suposición | Parar y preguntar |

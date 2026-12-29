# Etapas 3 y 4: Planificar y auditar (`plan.md`)

## Qué es

`plan.md` traduce el **qué** de `spec.md` al **cómo**: diseño, contratos, datos, riesgos y pruebas, dentro de lo que la constitución permite. Sigue sin haber código de producción: solo diseño.

Separar los dos documentos evita que el agente adivine la arquitectura mientras lee requisitos, y deja el diseño a la vista para discutirlo antes de que sea caro cambiarlo.

## Etapa 3: planificar

1. **Requisito**: `spec.md` en estado Aprobado. Si no lo está, volver a la puerta 1.
2. **Leer** la constitución (principios y stack autorizado) y `spec.md` completa.
3. **Inspeccionar el código existente** (obligatorio si el proyecto ya tiene código; ver abajo).
4. **Diseñar** y rellenar `plan.md`, sección a sección.
5. **Validar**: `python .claude/skills/sdd-workflow/scripts/validate.py --feature NNN`.
6. Pasar a la etapa 4.

Si al diseñar aparece un hueco o una contradicción en `spec.md`, **no** se resuelve en el plan: se vuelve a la especificación, se aclara con la persona y se aprueba de nuevo.

## Inspeccionar antes de diseñar

Un agente sin visión del código tiende a reescribir patrones que ya existen o a traer librerías redundantes. Antes de proponer nada, localizar los **componentes canónicos**:

- Cómo se estructura una funcionalidad parecida ya hecha (carpetas, capas, nombres).
- Tipos y utilidades compartidos: resultado o errores, identificadores, dinero, fechas.
- Cómo se inyectan dependencias y se cablean módulos.
- Cómo se accede a datos, a la red, a la configuración.
- Cómo se prueban piezas similares y con qué ayudas (fakes, constructores de datos).
- Convenciones de API, de errores y de registro.

El resultado se escribe en la sección **«Componentes existentes a reutilizar»**. El plan debe usar esos componentes; crear una abstracción paralela a una existente exige justificarlo como decisión (`D-NN`).

En un proyecto vacío, la sección dice "Proyecto nuevo: nada que reutilizar" y el diseño fija los patrones que seguirán las siguientes funcionalidades.

Si el repositorio tiene skills o documentos de arquitectura para su stack, el plan los sigue.

## Secciones

| Sección | Contenido |
|---------|-----------|
| 1. Resumen del enfoque | La idea central, en un párrafo |
| 2. Componentes existentes a reutilizar | Resultado de la inspección: qué se reutiliza y dónde está |
| 3. Diseño | Árbol de archivos que se crean o modifican, y la responsabilidad de cada pieza |
| 4. Trazabilidad | Tabla: cada `RF` con los componentes que lo implementan y la prueba que lo demuestra |
| 5. Contratos | Interfaces, firmas, formas de petición y respuesta, eventos. Sin implementación |
| 6. Modelo de datos | Entidades, campos, restricciones, índices, migraciones |
| 7. Decisiones | `D-01`...: lo elegido, lo descartado y el motivo |
| 8. Riesgos | Qué puede salir mal técnicamente y cómo se mitiga |
| 9. Estrategia de pruebas | Qué se prueba en cada nivel y con qué comando |
| 10. Cumplimiento de la constitución | Tabla: cada principio y cómo lo cumple el plan |
| 11. Auditoría de consistencia | La rellena la etapa 4 |

### Trazabilidad

Cada requisito de `spec.md` debe aparecer, con dónde se implementa y qué prueba lo demuestra. `validate.py` falla si falta alguno o si el plan cita un requisito inexistente.

```markdown
| Requisito | Componentes que lo implementan | Prueba que lo demuestra |
|-----------|--------------------------------|-------------------------|
| RF-001 | `Order.cancel()`, `cancel-order` (caso de uso) | `order.spec`: cancela un pedido pendiente |
| RF-002 | `Order.cancel()` | `order.spec`: no cancela un pedido enviado |
| RF-003 | `cancel-order` (caso de uso) | `cancel-order.spec`: pedido de otro cliente |
```

Los `RNF` y los casos límite también deben tener respuesta en el diseño o en los riesgos.

### Contratos

Lo justo para que dos personas (o dos agentes) puedan trabajar a ambos lados sin hablarse: nombres, parámetros, tipos, errores posibles. En el lenguaje del proyecto, sin cuerpos de función.

### Decisiones

```markdown
### D-01: Bloqueo para liberar el stock

- **Elegido:** actualización condicionada al estado del pedido en una sola sentencia.
- **Descartado:** bloqueo pesimista de la fila. Más simple de razonar, pero retiene la conexión.
- **Motivo:** cumple RNF-001 sin bloqueos largos.
```

Registrar las decisiones que alguien podría cuestionar dentro de seis meses. Lo que viene dado por la constitución o por un patrón existente no es una decisión.

### Riesgos

Riesgos técnicos concretos de este diseño, con mitigación accionable.

| Riesgo | Impacto | Mitigación |
|--------|---------|------------|
| Dos cancelaciones simultáneas liberan el stock dos veces | Stock inflado | Transición condicionada al estado; prueba de concurrencia |
| La migración bloquea una tabla grande | Caída durante el despliegue | Índice creado en una migración aparte, fuera de horas punta |

"Puede haber errores" no es un riesgo. Un riesgo sin mitigación es una decisión pendiente.

## Etapa 4: auditar (puerta 2)

Auditoría cruzada de `constitution.md`, `spec.md` y `plan.md`. Detiene los defectos antes de que se conviertan en código.

Hacerla como un revisor que **busca motivos para rechazar**, no como el autor que confirma su trabajo. Releer los tres documentos desde cero.

| Comprobación | Pregunta |
|--------------|----------|
| Cobertura | ¿Cada `RF`, cada `RNF` y cada caso límite tiene diseño y prueba? |
| Alcance | ¿Hay algo en el plan que `spec.md` no pide, o que está en «Fuera de alcance»? |
| Constitución | ¿Algún principio se incumple? Recorrerlos uno a uno, con su «Verificación» |
| Stack | ¿Toda tecnología y dependencia usada está autorizada? |
| Reutilización | ¿Se usan los componentes existentes? ¿Se duplica alguna abstracción? |
| Coherencia interna | ¿Coinciden los nombres y contratos entre secciones? ¿La estrategia de pruebas cubre la tabla de trazabilidad? |
| Viabilidad | ¿Cada riesgo tiene mitigación? ¿Queda alguna decisión abierta? |
| Fidelidad | ¿El plan resuelve el problema descrito en el contexto de `spec.md`, no otro parecido? |

Procedimiento:

1. Ejecutar `validate.py --feature NNN` (comprueba la parte mecánica de la cobertura).
2. Recorrer la tabla y anotar cada hallazgo con su ubicación.
3. Clasificar: **bloqueante** (incumple la constitución, deja un requisito sin cubrir, excede el alcance) o **menor** (redacción, detalle que falta).
4. **Si hay algún bloqueante, la auditoría falla**: `**Resultado:** RECHAZADA`, se corrige el plan (o se vuelve a la especificación si el problema está allí) y se audita de nuevo.
5. Sin bloqueantes: rellenar la tabla de la sección 11 y poner `**Resultado:** APROBADA` con la fecha.
6. **Pedir la aprobación** de la persona presentando: enfoque, decisiones, riesgos y resultado de la auditoría. Con su visto bueno, `> **Estado:** Aprobado`.

`validate.py` no acepta un plan aprobado sin `**Resultado:** APROBADA`.

Un conflicto con la constitución no se resuelve "interpretándola": o cambia el plan, o la persona decide proponer una enmienda (ver [01-constitution.md](01-constitution.md)).

Si el entorno permite lanzar un subagente o una sesión nueva, la auditoría gana en rigor cuando la hace alguien que solo recibe los tres documentos, sin la conversación en la que se escribió el plan.

## Errores frecuentes

| Error | Consecuencia | Solución |
|-------|--------------|----------|
| Planificar sobre una especificación en borrador | Se diseña sobre arena | Puerta 1 primero |
| Escribir código de producción en el plan | Se salta la descomposición y el TDD | Solo contratos y diseño |
| No mirar el código existente | Patrones duplicados y librerías redundantes | Inspección obligatoria |
| Trazabilidad incompleta | Requisitos que nadie implementa | Una fila por requisito |
| Añadir funciones "ya que estamos" | Alcance inflado | Solo lo que pide `spec.md` |
| Resolver ambigüedades de la especificación en el plan | La especificación deja de ser la verdad | Volver a `spec.md` |
| Auditoría complaciente del propio autor | Los defectos pasan | Revisar buscando rechazar; mejor con contexto aislado |
| Aprobar con hallazgos bloqueantes "para luego" | Se implementa algo que hay que rehacer | La puerta 2 detiene |
| Riesgos genéricos | No previenen nada | Riesgo concreto y mitigación accionable |

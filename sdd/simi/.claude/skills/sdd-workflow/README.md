# SDD Workflow

Guía de uso del skill de **desarrollo guiado por especificaciones** (Spec-Driven Development, SDD). Este documento es para personas; el agente lee [SKILL.md](SKILL.md).

## Qué problema resuelve

Pedirle código a un agente conversando, sin más, funciona para prototipos. En un proyecto real produce código que nadie pidió exactamente así, decisiones que se pierden al cerrar el chat y regresiones difíciles de rastrear.

Con SDD, antes de escribir código se escribe **qué** se quiere y **por qué**, en archivos Markdown dentro del repositorio. El agente trabaja contra esos archivos, y cada paso se detiene en una puerta que tú apruebas.

| | Conversando sin más | Con SDD |
|---|---------------------|---------|
| Punto de partida | Un mensaje en el chat | Una especificación escrita y versionada |
| Contexto | Se pierde al cerrar la sesión | Vive en el repositorio |
| Repetibilidad | Baja: cada intento sale distinto | Alta: mismas reglas, mismas pruebas |
| Tu papel | Corregir lo que sale | Decidir qué se construye y aprobarlo |

## Qué archivos genera

```text
tu-proyecto/
├── AGENTS.md                # Lo que cualquier agente debe saber: stack, comandos, límites
├── CLAUDE.md                # Una línea que importa AGENTS.md
├── docs/
│   └── constitution.md      # Las reglas del proyecto que no se negocian
└── specs/
    └── 001-nombre/          # Una carpeta por funcionalidad
        ├── spec.md          # Qué y por qué
        ├── plan.md          # Cómo
        └── tasks.md         # En qué orden
```

| Archivo | Responde a | Lo decide |
|---------|------------|-----------|
| `constitution.md` | ¿Qué reglas cumple todo en este proyecto? | El equipo, una vez |
| `AGENTS.md` | ¿Cómo se trabaja en este repositorio? | Se deduce del repositorio; tú confirmas |
| `spec.md` | ¿Qué debe hacer esta funcionalidad y qué no? | Tú, con ayuda del agente |
| `plan.md` | ¿Cómo se va a construir? | El agente propone; tú apruebas |
| `tasks.md` | ¿En qué pasos pequeños? | El agente propone; tú apruebas |

## El flujo

```text
        UNA VEZ POR PROYECTO
   ┌──────────────────────────────┐
   │ 0a. Constitución             │──► tú apruebas
   │ 0b. AGENTS.md                │──► tú confirmas los comandos
   └──────────────────────────────┘

        POR CADA FUNCIONALIDAD
   ┌──────────────────────────────┐
   │ 1. Especificar   → spec.md   │
   │ 2. Aclarar                   │──► PUERTA 1: ninguna pregunta abierta
   │ 3. Planificar    → plan.md   │
   │ 4. Auditar                   │──► PUERTA 2: el plan cumple spec y constitución
   │ 5. Desglosar     → tasks.md  │──► tú apruebas las tareas
   │ 6. Implementar   → código    │──► pausa con evidencia tras CADA FASE
   │                              │──► cerrada al marcar la última tarea
   └──────────────────────────────┘
```

Una **puerta** es un punto donde el trabajo se detiene hasta cumplir una condición. Si no se cumple, se corrige el documento; no se sigue adelante.

## Empezar

### Proyecto nuevo

1. Describe el producto y pide la constitución:
   > Vamos a empezar un proyecto: [descripción]. Crea la constitución.

   El agente te hará unas pocas preguntas de opción múltiple y redactará `docs/constitution.md`. Léela y apruébala.
2. Pide el `AGENTS.md`:
   > Crea el AGENTS.md.
3. Empieza la primera funcionalidad (ver abajo).

### Proyecto que ya tiene código

Igual, pero el agente primero lee el código: la constitución describe lo que el proyecto **ya cumple**, y lo que aún no cumple te lo presenta aparte como propuesta.

> Este proyecto ya existe. Lee el código y propón la constitución y el AGENTS.md.

### Una funcionalidad

| Paso | Qué le dices | Qué obtienes | Qué haces tú |
|------|--------------|--------------|--------------|
| 1 | "Quiero una funcionalidad para [X]" | Carpeta `specs/NNN-x/` y `spec.md` en borrador | Leer |
| 2 | (el agente pregunta) | Preguntas de opción múltiple sobre huecos y casos límite | Responder; aprobar la especificación |
| 3 | "Genera el plan" | `plan.md` con diseño, contratos, riesgos | Leer |
| 4 | (auditoría) | Resultado de la auditoría del plan | Aprobar el plan |
| 5 | "Genera las tareas" | `tasks.md` con tareas agrupadas en fases | Aprobar |
| 6 | "Implementa" / "continúa" | Una fase implementada, con la salida de las pruebas | Revisar y decir "continúa" |

No hace falta recordar comandos: el agente sabe en qué etapa está cada cosa. Si te pierdes, pregunta **"¿cómo vamos?"**.

## Qué contiene cada documento

### Constitución

Misión, alcance, stack autorizado y entre 5 y 10 principios. Cada principio tiene tres partes:

```markdown
### P1 — Dominio aislado de la infraestructura

- **Regla:** El código de dominio no importa frameworks ni clientes de base de datos.
- **Motivo:** Las reglas de negocio se prueban sin infraestructura.
- **Verificación:** La regla de lint de imports falla en CI ante un import prohibido.
```

Si un principio no se puede verificar, no es un principio: es un deseo.

### AGENTS.md

Corto a propósito: **entre 30 y 60 líneas, nunca más de 150**. Se carga en cada petición al agente, así que cada línea de más cuesta atención y dinero en todas las tareas. Contiene comandos exactos y límites concretos; el detalle va en `docs/` y se enlaza.

### spec.md

- **Historias de usuario** con prioridad: `HU-01 (P1): Como..., quiero..., para...`
- **Requisitos** con una sintaxis fija (EARS) y el verbo DEBE:

  | Patrón | Forma |
  |--------|-------|
  | Universal | El sistema DEBE ... |
  | Evento | CUANDO ..., el sistema DEBE ... |
  | Estado | MIENTRAS ..., el sistema DEBE ... |
  | No deseado | SI ..., ENTONCES el sistema DEBE ... |
  | Opcional | DONDE ..., el sistema DEBE ... |

- **Un escenario por requisito** (Gherkin), que acabará siendo una prueba:

  ```gherkin
  Escenario: RF-002 — pedido ya enviado
    Dado que el cliente tiene un pedido en estado enviado
    Cuando solicita cancelarlo
    Entonces el sistema rechaza la solicitud indicando que ya fue enviado
    Y el pedido sigue en estado enviado
  ```

- **Fuera de alcance**: lo que no se construye. Es obligatorio: los agentes tienden a añadir cosas por su cuenta.

No habla de tecnología. Si nombra una tabla, una clase o un endpoint, eso va en el plan.

### plan.md

Diseño, contratos, modelo de datos, decisiones con sus alternativas descartadas, riesgos con mitigación, estrategia de pruebas, y una tabla que enlaza cada requisito con el código que lo implementará y la prueba que lo demostrará. Termina con la auditoría que comprueba que no contradice ni a la especificación ni a la constitución.

### tasks.md

Tareas de menos de 30 minutos, agrupadas en fases:

```markdown
## Fase 1: Dominio

- [ ] **T01** Añadir la cancelación al agregado Order
  - Requisitos: RF-001, RF-002
  - Archivos: `src/orders/domain/order.ts`, `src/orders/domain/order.spec.ts`
  - Hecho cuando: `npm test -- order` pasa con las pruebas de cancelación
```

«Hecho cuando» es una condición que se comprueba ejecutando algo. `[P]` marca las tareas que pueden hacerse en paralelo.

## Cómo se implementa

- **Pruebas primero**: para cada tarea, el agente escribe la prueba, la ve fallar, escribe el código mínimo y la ve pasar.
- **Una fase cada vez**: al terminar una fase de `tasks.md`, el agente ejecuta toda la suite, te muestra la salida real y **se detiene**. Sigue cuando dices "continúa".
- **Evidencia**: una tarea se marca hecha solo cuando su «Hecho cuando» se cumple y se ve el resultado del comando.

## Si cambia un requisito

Dilo tal cual:

> Cambia el requisito RF-002: ahora también se puede cancelar un pedido enviado si no han pasado 24 horas.

El agente **no toca el código primero**. Actualiza `spec.md`, te muestra el cambio, ajusta `plan.md` y `tasks.md` si hace falta, y después implementa. El cambio de los documentos y el del código van en el mismo commit, para que la especificación siga describiendo lo que hay.

## ¿Siempre hace falta todo esto?

No.

| Cambio | Qué hacer |
|--------|-----------|
| Una errata, un texto, un margen, renombrar algo dentro de un archivo | Pídelo directamente, sin especificación |
| Un endpoint, una pantalla, un cambio en datos, en reglas de negocio o en un contrato | Flujo completo |
| Un error en algo ya especificado | Se corrige contra la especificación existente |

En caso de duda, flujo completo.

## Varios proyectos en un mismo repositorio

Por defecto el skill asume **un proyecto por repositorio**, y así funciona sin configurar nada. Si tu repositorio contiene varios (una API y su cliente, varios servicios), hay un modo opcional que se activa añadiendo una tabla a la constitución:

```markdown
## Proyectos

| Proyecto | Carpeta | Depende de |
|----------|---------|------------|
| api | `services/api` | — |
| web | `apps/web` | api |
```

Los nombres y las carpetas son los tuyos: el skill no espera ninguno en concreto. Con esa tabla:

| Qué | Cómo queda |
|-----|------------|
| Constitución y `specs/` | Siguen en la raíz, una sola vez: una funcionalidad puede cruzar proyectos |
| `AGENTS.md` | El de la raíz pasa a ser un índice, y cada carpeta declarada tiene el suyo con sus comandos |
| `spec.md` | No cambia: describe lo que ve el usuario, sin nombrar proyectos |
| `plan.md` | Dice qué proyectos afecta, el diseño de cada uno y, una sola vez, los contratos entre ellos |
| `tasks.md` | Cada fase es de un solo proyecto (`## Fase 1: api — Dominio`), y va antes el proyecto del que otros dependen |

`status.py` muestra el avance por proyecto y `validate.py` comprueba todo lo anterior. Sin la tabla, ninguna de estas reglas se aplica. Detalle en [references/08-monorepo.md](references/08-monorepo.md).

## Scripts

El agente los usa por su cuenta, pero puedes ejecutarlos tú. Solo necesitan Python 3. Desde la raíz del proyecto:

```bash
# ¿En qué etapa está cada funcionalidad y qué toca ahora?
python .claude/skills/sdd-workflow/scripts/status.py

# Crear la carpeta de una funcionalidad nueva, con el siguiente número
python .claude/skills/sdd-workflow/scripts/new_spec.py "cancelar pedido"

# Comprobar que los documentos tienen el formato correcto y son coherentes entre sí
python .claude/skills/sdd-workflow/scripts/validate.py
```

Ejemplo de `status.py`:

```text
Base del proyecto
  docs/constitution.md : presente
  AGENTS.md            : presente

Funcionalidades

  001-crear-pedido
    Etapa     : cerrada (6/6)
    Tareas    : 6/6
    Acción    : Nada pendiente

  002-cancelar-pedido
    Etapa     : implementar (5/7)
    Tareas    : 2/6
    Fase      : 2 - Caso de uso (pendientes: T03)
    Siguiente : T03 Crear el caso de uso de cancelación
    Acción    : Implementar la fase 2: Caso de uso
```

Qué comprueba `validate.py`:

| Documento | Comprobaciones |
|-----------|----------------|
| Constitución | Existe; tiene misión, stack y principios; cada principio dice cómo se verifica |
| `AGENTS.md` | Existe; no supera las 150 líneas; tiene comandos exactos y límites; `CLAUDE.md` lo importa |
| `spec.md` | Historias con prioridad; cada requisito usa DEBE y tiene un escenario con «Cuando» y «Entonces»; «Fuera de alcance» no está vacío; no se aprueba con preguntas abiertas |
| `plan.md` | Cubre todos los requisitos y no cita ninguno inexistente; tiene riesgos, pruebas y cumplimiento de la constitución; no se aprueba sin auditoría aprobada |
| `tasks.md` | Cada tarea tiene «Hecho cuando»; todos los requisitos están cubiertos; las fases se completan en orden |
| Orden | No hay un plan aprobado sobre una especificación en borrador, ni tareas hechas sin aprobar |
| Varios proyectos (solo si se declaran) | Carpetas y `AGENTS.md` de cada proyecto; proyectos afectados y contratos en el plan; un proyecto por fase |

Sale con código 1 si hay errores, así que sirve en CI o en un gancho de Git. Opciones: `--feature 002` para una sola funcionalidad, `--strict` para tratar los avisos como errores, `--json`.

Comprueba la **forma**, no si el contenido es bueno: de eso se encargan las puertas y tu revisión.

## Convenciones

| Elemento | Formato | Ejemplo |
|----------|---------|---------|
| Carpeta | `specs/NNN-nombre/` | `specs/004-cancelar-pedido/` |
| Historia de usuario | `HU-NN (P1\|P2\|P3)` | `HU-01 (P1)` |
| Requisito funcional | `RF-NNN` | `RF-002` |
| Requisito no funcional | `RNF-NNN (categoría)` | `RNF-001 (Concurrencia)` |
| Aclaración | `A-NN` | `A-03` |
| Decisión de diseño | `D-NN` | `D-01` |
| Tarea | `TNN` | `T05` |
| Principio | `PN` | `P3` |
| Hallazgo | `H-NN` | `H-02` |
| Estado de un documento | `> **Estado:** Borrador` o `Aprobado` | |

- Los identificadores no se reutilizan ni se renumeran.
- `[ACLARAR: pregunta]` marca una duda abierta; `[COMPLETAR: ...]`, un hueco de la plantilla. Ningún documento se aprueba con alguno dentro.
- Solo una persona cambia un documento a «Aprobado».

## Contenido del skill

```text
sdd-workflow/
├── SKILL.md                       # Mapa del flujo para el agente
├── README.md                      # Este documento
├── references/                    # Una guía por etapa
│   ├── 01-constitution.md
│   ├── 02-agents-md.md
│   ├── 03-spec.md
│   ├── 04-plan.md
│   ├── 05-tasks.md
│   ├── 06-implement.md
│   └── 08-monorepo.md             # Opcional: varios proyectos en un repositorio
├── templates/                     # Esqueletos de cada documento
│   ├── constitution.template.md
│   ├── agents.template.md
│   ├── spec.template.md
│   ├── plan.template.md
│   └── tasks.template.md
└── scripts/
    ├── new_spec.py
    ├── status.py
    ├── validate.py
    ├── sdd_common.py              # Lectura compartida de los documentos
    └── sdd_projects.py            # Comprobaciones del modo de varios proyectos
```

Para cambiar cómo se comporta una etapa, edita su guía en `references/`. Si cambias el formato de una plantilla (encabezados de requisitos, formato de tarea, línea de estado), ajusta también `sdd_common.py`, `sdd_projects.py` y `validate.py`, que lo leen.

## Preguntas frecuentes

**¿Puedo saltarme la aclaración si tengo prisa?**
Es la etapa que más tiempo ahorra: una pregunta sin resolver reaparece durante la implementación, cuando arreglarla cuesta más. Si algo no se puede decidir todavía, sácalo del alcance de forma explícita.

**El agente quiere seguir con la siguiente fase sin parar.**
No debería: la regla es detenerse al final de cada fase. Recuérdaselo ("para al terminar la fase").

**El plan contradice la constitución y creo que la constitución está mal.**
Entonces se enmienda la constitución, de forma explícita: se cambia el principio, sube la versión y se anota el motivo. No se hace una excepción silenciosa en un plan.

**¿Qué pasa si descubro algo a mitad de la implementación?**
Se para, se actualiza el documento que corresponda (`spec.md` si cambia el comportamiento, `plan.md` si cambia el diseño), lo apruebas y se continúa.

**¿Cuándo está terminada una funcionalidad?**
Cuando todas las tareas de `tasks.md` están marcadas: la última fase cierra con la suite completa en verde. No hay una certificación aparte.

**¿Sirve con cualquier lenguaje o framework?**
Sí. El skill no asume ninguno: el stack se define en la constitución y los comandos en `AGENTS.md`.

**Mi repositorio tiene backend, web y app. ¿Dónde van los archivos?**
La constitución y `specs/` en la raíz, y un `AGENTS.md` en cada proyecto. Ver «Varios proyectos en un mismo repositorio».

**¿Y con otros agentes de código?**
`AGENTS.md` es un estándar que leen la mayoría. Las guías y plantillas son Markdown, y los scripts, Python: no dependen de ninguna herramienta concreta.

**`AGENTS.md` dice "NUNCA hagas X". ¿Eso lo impide?**
No. Es una guía: un agente puede pasarla por alto. Lo que no puede ocurrir se impide con controles que se ejecutan: ganchos de Git, CI, permisos.

## Glosario

| Término | Significado |
|---------|-------------|
| SDD | Desarrollo guiado por especificaciones |
| EARS | Sintaxis sencilla para escribir requisitos sin ambigüedad |
| Gherkin | Formato Dado / Cuando / Entonces para describir ejemplos comprobables |
| TDD | Escribir la prueba antes que el código |
| Puerta | Punto del flujo que no se cruza sin cumplir una condición |
| Trazabilidad | Poder seguir un requisito hasta el código y la prueba que lo cumplen |
| Deriva de la especificación | Cuando el código cambia y la especificación no, y deja de describir el sistema |
| Fuera de alcance | Lo que explícitamente no se construye |

---
name: sdd-workflow
description: Desarrollo guiado por especificaciones (Spec-Driven Development) de principio a fin - crea y mantiene la constitución del proyecto (docs/constitution.md), el archivo AGENTS.md, y por cada funcionalidad su especificación con requisitos EARS y escenarios Gherkin (spec.md), su plan técnico (plan.md) y sus tareas (tasks.md); después guía la implementación con TDD hasta marcar la última tarea, que cierra la funcionalidad. Usar cuando se pida crear o actualizar la constitución, AGENTS.md o una especificación, planificar o desglosar una funcionalidad, implementar la siguiente fase de tareas, cerrar una funcionalidad, cambiar un requisito ya especificado, o saber en qué punto del flujo está el proyecto.
---

# Desarrollo guiado por especificaciones (SDD)

La especificación escrita, versionada en el repositorio, es la fuente de verdad. El código es su consecuencia. Una persona decide el **qué** y el **porqué**; el agente ejecuta el **cómo** dentro de esos límites y demuestra con pruebas que lo cumplió.

Este archivo es el mapa. Cada etapa tiene su guía en `references/`: **leer la guía de la etapa antes de trabajar en ella**.

## Artefactos

```text
<raíz del proyecto>/
├── AGENTS.md                    # Contexto operativo: stack, comandos exactos, límites. Corto
├── CLAUDE.md                    # Una línea: @AGENTS.md (para los agentes que no leen AGENTS.md solos)
├── docs/
│   └── constitution.md          # Ley del proyecto: misión, stack autorizado, principios innegociables
└── specs/
    └── 001-nombre-corto/        # Una carpeta numerada por funcionalidad
        ├── spec.md              # Qué y por qué: historias, requisitos EARS, escenarios Gherkin
        ├── plan.md              # Cómo: diseño, contratos, riesgos, auditoría
        └── tasks.md             # En qué orden: tareas de menos de 30 minutos, agrupadas en fases
```

**Repositorio con varios proyectos** (por ejemplo una API y su cliente): los artefactos siguen en la raíz, y además cada proyecto tiene su `AGENTS.md`. Es un modo opcional que se activa declarando `## Proyectos` en la constitución; si `status.py` muestra «Proyectos declarados», leer también [08-monorepo.md](references/08-monorepo.md) antes de cada etapa. Sin esa sección, ignorarlo.

## Primer paso: saber dónde estamos

```bash
python .claude/skills/sdd-workflow/scripts/status.py
```

Dice si falta la base (constitución, `AGENTS.md`), en qué etapa está cada funcionalidad y cuál es la siguiente acción. Ejecutarlo al empezar cualquier trabajo con este skill, y de nuevo tras cada etapa.

## Etapas

| # | Etapa | Entrada | Salida | Puerta para avanzar | Guía |
|---|-------|---------|--------|---------------------|------|
| 0a | Constitución | Idea del producto y decisiones del equipo | `docs/constitution.md` | Aprobación explícita de la persona | [01-constitution.md](references/01-constitution.md) |
| 0b | AGENTS.md | Constitución y repositorio | `AGENTS.md`, `CLAUDE.md` | Comandos confirmados | [02-agents-md.md](references/02-agents-md.md) |
| 1 | Especificar | Petición de una funcionalidad | `spec.md` en borrador | | [03-spec.md](references/03-spec.md) |
| 2 | Aclarar | `spec.md` en borrador | `spec.md` aprobada | **Puerta 1**: ninguna pregunta abierta | [03-spec.md](references/03-spec.md) |
| 3 | Planificar | `spec.md` aprobada, constitución, código existente | `plan.md` en borrador | | [04-plan.md](references/04-plan.md) |
| 4 | Auditar | Constitución, `spec.md`, `plan.md` | `plan.md` aprobado | **Puerta 2**: auditoría de consistencia aprobada | [04-plan.md](references/04-plan.md) |
| 5 | Desglosar | `plan.md` aprobado | `tasks.md` aprobado | Cada requisito cubierto por una tarea | [05-tasks.md](references/05-tasks.md) |
| 6 | Implementar | `tasks.md` aprobado | Código y pruebas | Pausa y evidencia al final de **cada fase** de `tasks.md` | [06-implement.md](references/06-implement.md) |

Las etapas 0a y 0b se hacen una vez por proyecto; de la 1 a la 6, una vez por funcionalidad. La funcionalidad queda **cerrada** cuando están marcadas todas las tareas de `tasks.md`: no hay una etapa de certificación aparte.

Cada artefacto lleva en su cabecera `> **Estado:** Borrador` o `> **Estado:** Aprobado`. **Solo la persona aprueba**: el agente propone el cambio de estado y lo aplica cuando recibe el visto bueno.

## Reglas que no se saltan

1. **Sin especificación aprobada no hay código de producción.** Ni "para ir adelantando".
2. **Las etapas van en orden.** No se planifica sobre una `spec.md` en borrador ni se implementa sobre un `tasks.md` sin aprobar.
3. **Las puertas detienen.** Si una puerta no se cumple, se corrige el artefacto; no se sigue adelante "con una nota".
4. **La constitución manda.** Si una petición o un plan la contradice, se dice y se para. Cambiarla es una enmienda explícita, nunca un efecto colateral.
5. **Primero la especificación, después el código.** Un cambio de requisito, de contrato o de regla de negocio se escribe antes en `spec.md` (y en `plan.md` si afecta al diseño), y viaja en el mismo commit que el código.
6. **Evidencia, no afirmaciones.** Una tarea está hecha cuando su «Hecho cuando» se cumple y se muestra la salida real del comando.
7. **Preguntar antes que suponer.** Lo ambiguo se marca `[ACLARAR: pregunta]` y se resuelve con la persona. El agente no rellena huecos con suposiciones silenciosas.
8. **El alcance no crece solo.** Lo que no está en `spec.md`, o está en «Fuera de alcance», no se construye.

## Cómo preguntar

- Preguntas de opción múltiple, pocas por ronda (cuatro como mucho), cada una con la opción recomendada marcada y su motivo.
- Solo lo que cambia el resultado. Lo que tiene un valor por defecto razonable se decide, se anota en «Aclaraciones» y se sigue.
- Antes de preguntar, mirar el repositorio: no preguntar lo que ya está escrito en el código, la constitución o la especificación.

## Cuánta ceremonia

| Cambio | Flujo |
|--------|-------|
| Erratas, textos, estilos, renombrar dentro de un archivo, refactorización interna sin cambio de comportamiento | **Ligero**: hacerlo directamente, con sus pruebas en verde |
| Nuevo endpoint, pantalla o comando; cambio en datos persistidos, contratos públicos, reglas de negocio o flujos de usuario | **Completo**: etapas 1 a 6 |
| Corrección de un error de comportamiento ya especificado | Corregir contra la `spec.md` existente; si la especificación era la equivocada, actualizarla primero |

En caso de duda, flujo completo. Si un cambio ligero resulta tocar dominio, contratos o datos, parar y abrir una especificación.

## Situaciones habituales

| La persona dice | Hacer |
|-----------------|-------|
| "Empecemos el proyecto" / "crea la constitución" | Etapa 0a |
| "Crea el AGENTS.md" | Etapa 0b (requiere constitución) |
| "Quiero una funcionalidad para X" | `new_spec.py`, y etapa 1 |
| "Genera el plan" / "las tareas" | La etapa que corresponda, **si la anterior está aprobada**; si no, decirlo |
| "Implementa" / "continúa" | Etapa 6: la siguiente fase pendiente de `tasks.md` |
| "Cambia el requisito X" / "añade Y" a algo ya especificado | Gestión de cambios, en [06-implement.md](references/06-implement.md) |
| "¿Cómo vamos?" | `status.py` |
| "Cierra la funcionalidad" | Terminar la etapa 6: la última fase de `tasks.md`, con su suite completa |
| Proyecto con código y sin artefactos SDD | Etapas 0a y 0b a partir del código existente, en sus guías |
| El repositorio tiene varios proyectos, o se añade un segundo | [08-monorepo.md](references/08-monorepo.md) |

## Scripts

Desde la raíz del proyecto. Solo necesitan Python 3.

| Comando | Para qué |
|---------|----------|
| `python .claude/skills/sdd-workflow/scripts/status.py` | Etapa y siguiente acción de cada funcionalidad. `--feature 002`, `--json` |
| `python .claude/skills/sdd-workflow/scripts/new_spec.py "<nombre>"` | Crea `specs/NNN-nombre/` con las tres plantillas y el siguiente número |
| `python .claude/skills/sdd-workflow/scripts/validate.py` | Comprueba formato y coherencia de todos los artefactos. Sale con código 1 si hay errores. `--feature 002`, `--strict`, `--json` |

`validate.py` se ejecuta antes de pedir cada aprobación y al cerrar cada fase. Comprueba la forma (secciones, sintaxis EARS, escenarios, trazabilidad entre requisitos, plan y tareas, orden de las etapas); no juzga si el contenido es bueno: eso es de las puertas.

Si el skill está instalado en otra ruta, ajustar el prefijo de los comandos.

## Plantillas

En `templates/`. Las de `spec`, `plan` y `tasks` las copia `new_spec.py`; las demás se copian al crear el artefacto.

Los textos `[COMPLETAR: ...]` son huecos por rellenar y los `[ACLARAR: ...]`, preguntas abiertas. Ningún artefacto se aprueba con alguno dentro.

## Convenciones

| Elemento | Formato |
|----------|---------|
| Carpeta de funcionalidad | `specs/NNN-nombre-en-kebab-case/` |
| Historia de usuario | `HU-01 (P1)`: prioridad P1, P2 o P3 |
| Requisito funcional | `### RF-001: nombre`, con «el sistema DEBE» |
| Requisito no funcional | `RNF-001 (categoría)` |
| Escenario | Bloque `gherkin` dentro de su requisito: `Escenario: RF-001 — caso` |
| Aclaración | `A-01` |
| Decisión de diseño | `D-01` |
| Tarea | `- [ ] **T01** [P] título`, con `Requisitos:`, `Archivos:` y `Hecho cuando:` |
| Principio de la constitución | `### P1 — título` |
| Hallazgo de auditoría | `H-01` |

Los identificadores no se reutilizan ni se renumeran: un requisito eliminado deja su número sin usar.

Documentación para personas: [README.md](README.md).

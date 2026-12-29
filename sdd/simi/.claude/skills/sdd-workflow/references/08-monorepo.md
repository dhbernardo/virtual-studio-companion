# Varios proyectos en un repositorio (opcional)

## Qué es

Un modo para repositorios que contienen más de un proyecto desplegable o con stack propio: por ejemplo una API y su cliente, varios servicios, o una biblioteca y la aplicación que la usa.

**Se activa solo si la constitución tiene la sección `## Proyectos`.** Sin ella, nada de esta guía se aplica y el flujo es el de siempre. No hay nombres de proyecto fijos: los que existen son los que declara esa tabla.

## Cuándo usarlo

| Situación | Modo |
|-----------|------|
| Un solo proyecto, aunque tenga muchos módulos o capas | Normal: **no** declarar «Proyectos» |
| Varias carpetas con comandos, stack o despliegue distintos | Varios proyectos |
| Proyectos que no comparten ni funcionalidades ni reglas | Mejor repositorios separados, cada uno con su SDD |

## Dónde va cada archivo

```text
<raíz del repositorio>/
├── AGENTS.md                # Índice: qué proyectos hay, flujo SDD, límites comunes
├── CLAUDE.md                # @AGENTS.md
├── docs/
│   └── constitution.md      # Una sola, con la sección «Proyectos»
├── specs/                   # Una sola carpeta: una funcionalidad puede cruzar proyectos
│   └── 001-nombre/
│       ├── spec.md
│       ├── plan.md
│       └── tasks.md
├── <carpeta-proyecto-a>/
│   └── AGENTS.md            # Stack, comandos y límites de ese proyecto
└── <carpeta-proyecto-b>/
    └── AGENTS.md
```

- **Una constitución y una carpeta `specs/`, en la raíz.** Un requisito describe lo que ve el usuario, y eso suele atravesar proyectos: partirlo por carpetas rompe la trazabilidad.
- **Un `AGENTS.md` por proyecto**, además del de la raíz, porque los comandos y los límites sí son distintos en cada uno.
- Los scripts se ejecutan siempre desde la raíz.

## Constitución

Añadir la sección, sin número, después del stack:

```markdown
## Proyectos

| Proyecto | Carpeta | Depende de |
|----------|---------|------------|
| api | `services/api` | — |
| web | `apps/web` | api |
| worker | `services/worker` | api |
```

- **Proyecto**: nombre corto, sin espacios. Es el que se usa en planes y fases.
- **Carpeta**: ruta desde la raíz. Debe existir.
- **Depende de**: proyectos de los que consume un contrato, separados por comas; `—` si ninguno. Fija el orden de implementación.

El **stack autorizado** lleva una fila por proyecto (o una columna «Proyecto»).

Un principio vale para todos salvo que diga lo contrario con una cuarta línea:

```markdown
### P4 — Sin lógica de negocio en la interfaz

- **Regla:** Las reglas de negocio viven en la API; el cliente solo las muestra.
- **Motivo:** Una sola implementación de cada regla.
- **Verificación:** Revisión en la auditoría del plan.
- **Aplica a:** web
```

Añadir, quitar o renombrar un proyecto es una enmienda a la constitución.

## AGENTS.md

**El de la raíz** es un índice y sigue siendo corto:

- Qué es el producto, y la tabla de proyectos con el enlace a su `AGENTS.md`.
- «Comandos»: los que se ejecutan desde la raíz (los scripts de este skill y, si existen, los que actúan sobre todo el repositorio).
- «Flujo de trabajo» y «Límites» comunes a todos.
- La instrucción: «Antes de tocar un proyecto, lee el `AGENTS.md` de su carpeta».

**El de cada proyecto** usa la misma plantilla ([agents.template.md](../templates/agents.template.md)) con su stack, sus comandos exactos (indicando desde qué carpeta se ejecutan) y sus límites. No repite lo que ya dice el de la raíz.

## spec.md

**No cambia.** Describe el comportamiento que ve el usuario y no nombra proyectos: decidir qué proyecto hace qué es diseño, y va en el plan.

## plan.md

Además de las secciones habituales:

1. **`## Proyectos afectados`**, antes de la sección 1: qué proyectos toca la funcionalidad y qué cambia en cada uno. Una funcionalidad puede afectar a uno solo.
2. **`## Contratos entre proyectos`**, si afecta a más de uno: lo que un proyecto expone y otro consume (endpoints, eventos, tipos compartidos), escrito **una sola vez**. Es la referencia para ambos lados; ninguno la reinterpreta.
3. **Diseño por proyecto**: la sección 3 se divide en una subsección `### nombre-del-proyecto` por cada proyecto afectado.
4. **Trazabilidad** con una columna «Proyecto»: un requisito que cruza proyectos tiene una fila por cada uno.

```markdown
## Proyectos afectados

| Proyecto | Qué cambia en él |
|----------|------------------|
| api | Nuevo endpoint de cancelación |
| web | Botón «Cancelar» en el detalle del pedido |

## Contratos entre proyectos

`POST /orders/{id}/cancel` → `204` sin cuerpo · `409 ORDER_NOT_CANCELLABLE` · `404 ORDER_NOT_FOUND`

## 3. Diseño

### api

...

### web

...
```

La auditoría (puerta 2) añade dos comprobaciones: cada lado de un contrato tiene diseño y prueba, y los principios con «Aplica a» se revisan solo contra sus proyectos.

## tasks.md

- **Cada fase es de un único proyecto y lo nombra primero**: `## Fase 1: api — Dominio`.
- **Orden por dependencia**: las fases de un proyecto van después de las de los proyectos de los que depende. Así el contrato existe y está probado antes de que alguien lo consuma.
- «Hecho cuando» usa el comando del proyecto de esa fase, tal como figura en su `AGENTS.md`.
- Una tarea no toca archivos de dos proyectos. Si lo necesita, son dos tareas en dos fases.

```markdown
## Fase 1: api — Dominio y caso de uso

- [ ] **T01** Regla de cancelación en el agregado
  - Requisitos: RF-001, RF-002
  - Archivos: `services/api/src/orders/domain/order.ts`
  - Hecho cuando: `npm test -- order` pasa (en `services/api`)

## Fase 2: api — Endpoint

- [ ] **T02** Endpoint de cancelación
  - Requisitos: RF-001
  - Archivos: `services/api/src/orders/orders.controller.ts`
  - Hecho cuando: `npm run test:e2e -- cancel` pasa (en `services/api`)

## Fase 3: web — Pantalla

- [ ] **T03** Botón «Cancelar» en el detalle
  - Requisitos: RF-001, RF-002
  - Archivos: `apps/web/src/app/orders/order-detail.ts`
  - Hecho cuando: `npm test -- order-detail` pasa (en `apps/web`)
```

## Implementar

Igual que en [06-implement.md](06-implement.md), con dos añadidos:

- Al empezar una fase, **leer el `AGENTS.md` del proyecto de esa fase** y ejecutar los comandos desde su carpeta.
- Si al implementar hay que cambiar algo de «Contratos entre proyectos», es un cambio de plan: parar, actualizar `plan.md`, pedir aprobación y revisar las fases de los proyectos que consumen ese contrato.

La pausa al final de cada fase no cambia.

## Cerrar la funcionalidad

La funcionalidad queda cerrada al marcar su última tarea, como en el modo normal. La última fase, además:

- Ejecuta la suite y el lint en **cada** proyecto afectado, con un resultado por proyecto en su evidencia.
- Comprueba de punta a punta los contratos entre proyectos al menos una vez (prueba de extremo a extremo o de contrato), no solo con dobles en cada lado.
- Cada requisito tiene **al menos una prueba en cada proyecto afectado que participa en él**, nombrada en el plan y escrita por alguna tarea.

## Qué comprueban los scripts

`status.py` muestra los proyectos declarados y, por funcionalidad, el avance de cada uno:

```text
Proyectos declarados
  api          services/api/
  web          apps/web/ (depende de: api)

Funcionalidades

  004-cancelar-pedido
    Etapa     : implementar (5/7)
    Tareas    : 2/3
    Proyectos : api 2/2 · web 0/1
    Fase      : 3 - web — Pantalla (pendientes: T03)
```

`validate.py` añade, solo en este modo:

| Sobre | Comprobación | Si falla |
|-------|--------------|----------|
| Constitución | Ningún proyecto repetido; «Depende de» y «Aplica a» citan proyectos declarados | Error |
| Carpetas | Cada carpeta declarada existe y tiene un `AGENTS.md` con comandos exactos y sin huecos | Error |
| `plan.md` aprobado | «Proyectos afectados» nombra proyectos declarados; hay una subsección `### proyecto` por cada uno; «Contratos entre proyectos» si son varios | Error |
| `tasks.md` aprobado | Cada fase empieza por un proyecto declarado y afectado según el plan | Error |
| `tasks.md` aprobado | Un proyecto afectado sin ninguna fase; fases de un proyecto antes de terminar las de uno del que depende | Aviso |

El orden por dependencia es un aviso y no un error porque a veces conviene intercalar (por ejemplo, una fase de cliente contra un contrato ya publicado mientras la API sigue con otra parte). Si se intercala, decir por qué en `tasks.md`.

## Pasar de un proyecto a varios

1. Enmendar la constitución: añadir «Proyectos» y repartir el stack por proyecto (versión menor).
2. Crear el `AGENTS.md` de cada carpeta y reducir el de la raíz a índice.
3. Las funcionalidades ya **cerradas** no se tocan. Las que estén en curso con `plan.md` o `tasks.md` aprobados necesitan «Proyectos afectados» y el nombre del proyecto en cada fase: `validate.py` lo señalará.

## Errores frecuentes

| Error | Consecuencia | Solución |
|-------|--------------|----------|
| Una carpeta `specs/` por proyecto | El mismo requisito queda partido y sin trazabilidad | Una sola en la raíz |
| Declarar «Proyectos» con un solo proyecto | Ceremonia sin beneficio | Modo normal |
| Nombrar proyectos en `spec.md` | La especificación se llena de diseño | Proyectos solo desde el plan |
| Escribir el contrato en el diseño de cada lado | Dos versiones que divergen | Una vez, en «Contratos entre proyectos» |
| Fases que mezclan proyectos | No se sabe qué comandos ejecutar ni qué revisar en la pausa | Una fase, un proyecto |
| Implementar el cliente antes que el contrato | Se programa contra supuestos | Orden por «Depende de» |
| Copiar los comandos de todos en el `AGENTS.md` raíz | Archivo largo y desactualizado | Raíz como índice; detalle en cada carpeta |
| Cerrar con las pruebas de un solo lado | El requisito puede fallar en el otro | Una prueba por proyecto afectado |

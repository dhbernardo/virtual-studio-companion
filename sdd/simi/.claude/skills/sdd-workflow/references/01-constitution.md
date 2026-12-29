# Etapa 0a: Constitución (`docs/constitution.md`)

## Qué es

La ley del proyecto: pocos principios, estables y verificables, que toda especificación, plan y línea de código debe cumplir. Se consulta al especificar, al planificar y al auditar. Cambia poco y solo por acuerdo explícito.

| | Constitución | AGENTS.md |
|---|--------------|-----------|
| Naturaleza | Normas que no se negocian | Contexto operativo del día a día |
| Contenido | Misión, stack autorizado, principios | Comandos, límites, punteros |
| Cambia | Rara vez, por enmienda | Cuando cambian herramientas o scripts |
| Se lee | Al especificar, planificar y auditar | En cada sesión, automáticamente |

No es un manual de estilo ni una lista de buenas prácticas. Lo que ya impone un linter no necesita un principio.

## Proceso

1. **Reunir contexto.** Leer lo que haya: descripción del producto, documentos, código, archivos de configuración (`package.json`, `build.gradle.kts`, `pyproject.toml`...). En un proyecto con código, deducir el stack y los patrones reales antes de preguntar nada.
2. **Preguntar solo lo que falta**, según "Cómo preguntar" del SKILL.md. Suele hacer falta: misión y usuarios, límites de alcance, stack, y qué reglas considera el equipo innegociables.
3. **Redactar** a partir de [templates/constitution.template.md](../templates/constitution.template.md).
4. **Validar**: `python .claude/skills/sdd-workflow/scripts/validate.py`.
5. **Presentar y esperar aprobación.** Mostrar el documento y pedir el visto bueno explícito. No continuar con `AGENTS.md` ni con especificaciones hasta tenerlo.

## Secciones

| Sección | Contenido |
|---------|-----------|
| 1. Misión | Qué problema resuelve, para quién, por qué importa. De 2 a 4 frases |
| 2. Alcance | Qué hace el producto y, sobre todo, qué **no** hace |
| 3. Stack autorizado | Lenguajes, frameworks, persistencia, pruebas, con versiones. Lo que no figura, no se usa sin enmienda |
| 4. Principios innegociables | Entre 5 y 10. Ver abajo |
| 5. Hoja de ruta | Fases del producto y qué funcionalidades entran en cada una |
| 6. Gobernanza | Quién aprueba una enmienda y el registro de enmiendas |

Si el repositorio contiene varios proyectos con stack o comandos propios, preguntarlo aquí y añadir la sección opcional «Proyectos»: ver [08-monorepo.md](08-monorepo.md). Con un solo proyecto, no añadirla.

## Cómo se escribe un principio

Formato obligatorio (lo comprueba `validate.py`):

```markdown
### P1 — Dominio aislado de la infraestructura

- **Regla:** El código de `domain/` y `application/` no importa frameworks, ORMs ni clientes de red.
- **Motivo:** Las reglas de negocio se prueban sin levantar infraestructura y sobreviven a un cambio de tecnología.
- **Verificación:** La regla de lint de imports restringidos falla en CI ante un import prohibido.
```

Un buen principio es:

- **Concreto**: dice qué se hace o qué no, no "código limpio" ni "buenas prácticas".
- **Verificable**: existe un comando, una prueba, una regla de lint o una revisión definida que detecta su incumplimiento. Si no se puede comprobar, es un deseo.
- **Estable**: seguirá siendo cierto dentro de un año.
- **Con consecuencias**: obliga a descartar alguna solución que de otro modo sería tentadora.

| Débil | Fuerte |
|-------|--------|
| "Escribir código mantenible" | "Ninguna función de dominio lee el reloj ni genera identificadores: los recibe por parámetro. Verificación: regla de lint que prohíbe `Date.now` en `domain/`" |
| "Manejar bien los errores" | "Prohibido capturar un error sin registrarlo o relanzarlo. Verificación: regla de lint contra bloques `catch` vacíos" |
| "Tener buenas pruebas" | "Toda regla de negocio tiene una prueba unitaria que falla si la regla se rompe. Verificación: el plan nombra la prueba de cada requisito y una tarea la escribe antes del código" |
| "Cuidar la seguridad" | "Ningún secreto en el repositorio: llegan por variables de entorno validadas al arrancar. Verificación: escáner de secretos en CI" |

## De dónde salen los principios

Elegir, con el equipo, los que de verdad apliquen. Áreas habituales:

- **Arquitectura**: qué capas existen y qué puede importar cada una.
- **Flujo de trabajo**: todo cambio de comportamiento parte de una especificación aprobada.
- **Pruebas**: qué debe tener prueba y de qué tipo; pruebas antes que el código.
- **Errores y observabilidad**: nada de fallos silenciosos; qué se registra siempre.
- **Datos**: cómo se representan dinero, fechas e identificadores; migraciones.
- **Seguridad y privacidad**: secretos, datos personales, validación de entrada.
- **Dependencias**: criterio para añadir una; licencias admitidas.
- **Contratos**: versionado y compatibilidad de las interfaces públicas.
- **Rendimiento o accesibilidad**: solo si hay un objetivo medible.

Si el repositorio tiene skills o documentos de arquitectura para su stack, la constitución fija la **decisión** (qué arquitectura, qué reglas son innegociables) y remite a ellos para el detalle, sin copiarlos.

Más de 10 principios dejan de recordarse: fusionar o bajar a documentación los menos importantes.

## Proyecto con código existente

1. Inspeccionar el código: estructura de carpetas, dependencias, patrones repetidos, cómo se prueban las cosas.
2. Redactar la constitución describiendo **lo que el proyecto ya cumple** y el equipo quiere conservar.
3. Lo que el equipo quiere que sea ley pero el código aún no cumple se presenta aparte, como propuesta: adoptarlo implica deuda que hay que planificar. No escribir como principio vigente algo que el código incumple hoy sin decirlo.

## Enmiendas

Cambiar la constitución es un acto deliberado:

1. Señalar qué principio o sección cambia y por qué.
2. Esperar la aprobación de quien indique la sección de gobernanza.
3. Subir la versión (mayor si se elimina o redefine un principio; menor si se añade; parche para redacción) y anotar la enmienda en el registro.
4. Revisar las especificaciones abiertas: un plan aprobado bajo la versión anterior puede necesitar otra auditoría.

Si durante cualquier etapa una petición choca con un principio, **no** se modifica la constitución sobre la marcha: se expone el conflicto y la persona decide entre ajustar la petición o proponer una enmienda.

## Errores frecuentes

| Error | Consecuencia | Solución |
|-------|--------------|----------|
| Principios genéricos copiados de una plantilla | Nadie los aplica | Derivarlos del proyecto y del equipo |
| Principio sin verificación | No se puede auditar | Añadir el comando o la revisión que lo comprueba |
| Demasiados principios | Se ignoran | Entre 5 y 10 |
| Repetir comandos y rutas | Duplica `AGENTS.md` y se desincroniza | Eso va en `AGENTS.md` |
| Describir aspiraciones como hechos | Las auditorías fallan desde el primer día | Separar lo vigente de lo propuesto |
| Cambiarla sin registro | Se pierde por qué existe cada regla | Enmienda con versión y motivo |
| Aprobarla el agente | No hay acuerdo real | Aprobación explícita de la persona |

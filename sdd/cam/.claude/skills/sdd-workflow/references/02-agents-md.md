# Etapa 0b: `AGENTS.md`

## Qué es

La guía de entrada para cualquier agente de código que abra el repositorio: lo que necesita saber y **no puede deducir con fiabilidad leyendo el código**. Es un estándar abierto que la mayoría de los agentes cargan solos al empezar.

Se carga en **cada** petición de la sesión. Cada línea cuesta atención en todas las tareas, tenga o no que ver con ellas.

## Presupuesto de instrucciones

Un modelo sigue con fiabilidad un número limitado de instrucciones, del orden de 150 a 200 en los mejores casos y menos en modelos pequeños. Un archivo largo y genérico no mejora los resultados: encarece cada petición y añade pasos innecesarios.

- **Objetivo: entre 30 y 60 líneas. Máximo: 150.** `validate.py` avisa por encima de 150.
- Lo que más ayuda: **comandos exactos** y **límites concretos**.
- Lo que no ayuda: descripciones largas de la arquitectura, principios genéricos, texto generado en bloque por una herramienta.

Prueba para cada línea: *si la borro, ¿el agente cometería un error que hoy no comete?* Si no, sobra.

## Proceso

1. **Requisito**: constitución aprobada.
2. **Detectar, no inventar.** Leer `package.json`, `Makefile`, `build.gradle.kts`, `pyproject.toml`, la configuración de CI y los scripts. Los comandos se copian de ahí.
3. **Comprobar los comandos** ejecutándolos cuando sea seguro (pruebas, lint, compilación). Uno que no se pudo comprobar se dice.
4. **Redactar** a partir de [templates/agents.template.md](../templates/agents.template.md), borrando lo que no aplique.
5. **Crear `CLAUDE.md`** con la importación (ver abajo), si no existe.
6. **Validar**: `python .claude/skills/sdd-workflow/scripts/validate.py`.
7. **Pedir confirmación** de comandos y límites.

## Secciones

| Sección | Contenido | Obligatoria |
|---------|-----------|-------------|
| Título y descripción | Qué es el proyecto, en una o dos frases | Sí |
| Stack | Lenguaje, framework, datos, gestor de paquetes, con versiones relevantes | Sí |
| Comandos | Instalar, ejecutar, probar, probar un solo archivo, lint, compilar. Exactos, entre comillas invertidas | Sí |
| Flujo de trabajo | Dónde está la constitución y que los cambios de comportamiento parten de `specs/` | Sí |
| Límites | Lo que nunca se hace: archivos generados, migraciones aplicadas, secretos, dependencias no autorizadas | Sí |
| Convenciones | Solo lo que no se ve en el código ni lo impone el linter; lo demás, enlazado | Según haga falta |
| Antes de terminar | Los dos o tres comandos que deben pasar | Sí |

## Débil frente a fuerte

```markdown
<!-- DÉBIL: no cambia el comportamiento del agente -->
- Escribe código limpio y mantenible siguiendo las mejores prácticas.
- Maneja los errores adecuadamente.
- Ejecuta las pruebas cuando termines.
```

```markdown
<!-- FUERTE: ejecutable y con límites claros -->
## Comandos
- Pruebas: `npm test`
- Una sola prueba: `npm test -- src/orders/place-order.spec.ts`
- Lint y tipos: `npm run lint && npx tsc --noEmit`

## Límites
- NUNCA edites a mano `src/generated/` ni las migraciones ya aplicadas en `src/migrations/`.
- NUNCA añadas una dependencia sin pedirlo: el stack autorizado está en `docs/constitution.md`.

## Convenciones
- Exportaciones con nombre; sin `export default`.
- Para el diseño de la API, ver `docs/api.md`.
```

## Divulgación progresiva

El archivo raíz es un índice corto. El detalle vive en otros documentos que se leen solo cuando hacen falta.

```text
/
├── AGENTS.md                 # Stack, comandos, límites, punteros
├── docs/
│   ├── constitution.md
│   ├── testing.md            # Convenciones de pruebas
│   └── api.md                # Diseño de la API
└── packages/
    ├── api/AGENTS.md         # Lo que solo aplica al backend
    └── web/AGENTS.md         # Lo que solo aplica al frontend
```

- Un enlace por tema: `Para X, ver docs/X.md`. Sin copiar su contenido.
- En un monorepo, un `AGENTS.md` por paquete con sus comandos y reglas propias. El más cercano al archivo que se edita prevalece sobre el de la raíz, así que no hace falta repetir lo general.
- Los principios se quedan en la constitución: `AGENTS.md` enlaza a ella, no la resume.

## Compatibilidad entre agentes

No todos los agentes buscan el mismo archivo. Para que todos lean lo mismo, hay **un solo contenido**, en `AGENTS.md`, y los demás archivos lo importan.

`CLAUDE.md` en la raíz, con una sola línea:

```markdown
@AGENTS.md
```

- Algunos agentes solo cargan `AGENTS.md` si no existe su propio archivo de instrucciones. Con la importación, lo leen igualmente.
- **Importar, no enlazar simbólicamente**: en Windows, Git suele descargar un enlace simbólico como un archivo de texto con la ruta, y el agente leería esa ruta en lugar de las instrucciones.
- **Archivos locales personales** (como `CLAUDE.local.md`, fuera del repositorio): en algunos agentes su sola presencia desactiva la lectura automática de `AGENTS.md`. Con un `CLAUDE.md` que lo importa, el problema desaparece. `validate.py` avisa si detecta el caso.
- Algunos agentes limitan el tamaño total de los archivos de instrucciones que combinan (decenas de kilobytes): otra razón para la brevedad.

## Guía, no barrera

`AGENTS.md` orienta el comportamiento; no impide nada.

- Un agente puede pasar por alto una instrucción, y un `AGENTS.md` ajeno (de una dependencia o de un repositorio clonado) puede contener instrucciones maliciosas.
- Lo que no puede ocurrir se impide con mecanismos que se ejecutan: ganchos de Git (lint y pruebas antes del commit), CI que bloquea la integración, permisos del entorno, ejecución aislada.
- Regla práctica: todo "NUNCA" importante de `AGENTS.md` debería tener detrás un control automático. Si no lo tiene, anotarlo como pendiente.
- No pegar en `AGENTS.md` contenido de fuentes externas sin revisarlo.

## Mantenimiento

- Se actualiza en el mismo cambio que modifica un comando, un script o una carpeta mencionada.
- Cuando el agente repite un error, antes de añadir una línea preguntarse si lo resolvería un control automático o un documento enlazado.
- Revisarlo de vez en cuando para **quitar**: las instrucciones que ya no previenen ningún error solo consumen presupuesto.

## Errores frecuentes

| Error | Consecuencia | Solución |
|-------|--------------|----------|
| Archivo de cientos de líneas | Más coste, más pasos, peor atención a lo importante | Menos de 150; detalle en `docs/` |
| Comandos descritos en prosa | El agente adivina | Comando exacto entre comillas invertidas |
| Comandos inventados | Fallan al primer uso | Copiarlos de la configuración y ejecutarlos |
| Copiar la constitución dentro | Dos fuentes que divergen | Enlazarla |
| Describir la arquitectura al detalle | No mejora el resultado | Un puntero a la documentación |
| Generarlo automáticamente y no revisarlo | Texto genérico que empeora los resultados | Escribir solo lo específico del proyecto |
| Enlace simbólico entre archivos de instrucciones | Se rompe en Windows | Importación `@AGENTS.md` |
| Tratarlo como control de seguridad | Falsa sensación de protección | Ganchos, CI y permisos |
